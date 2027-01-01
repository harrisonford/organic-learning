// Event-driven spiking network, parameters of Shiu et al. 2024 (mV from rest, ms).
// One call advances one world by `steps` of dt. The graph is shared, the state is not.
//
// Every cell does the operations of the plain loop (all cells, one step after another), in the same order, and the spikes come out in the same order. What is saved:
// - Only the cells that hold something are visited. In the fly at work two thirds are at rest. A cell leaves when what it holds is under TINY, which added to the smallest synapse
//   (.275 mV) changes no bit of it, and comes back with its next input.
// - A spike arrives `slots` steps after it leaves, so what arrives in the next `slots` steps is known beforehand: a block of cells goes through all of them while it is in fast memory.
#include <cstdint>
#include <cmath>
#include <cstring>
#include <algorithm>
#include <vector>
#ifdef __AVX2__
#include <immintrin.h>
#endif
enum { B=1024 };
static const float TINY=1e-20f;
struct Late { int at; float w; };
struct Shot { int at; bool own; };
// v, g, hold: the cells that hold something, packed. who: which cell each is; at: where each cell is, or -1
struct World { int n, slots, now, m; float *v,*g; int16_t *hold; int *who,*at,*ring,*fill; uint64_t s;
    std::vector<std::vector<Late>> in; std::vector<std::vector<Shot>> shot; std::vector<std::vector<int>> out, kept; };
static inline uint64_t nextu(uint64_t &s){ s^=s<<13; s^=s>>7; s^=s<<17; return s; }
static inline int wake(World*w,int i){ int p=w->at[i]; if(p<0){ p=w->at[i]=w->m++; w->who[p]=i; w->v[p]=w->g[p]=0; w->hold[p]=0; } return p; }
// one step of m cells; true if any reaches the threshold. hold is never negative. The arrays are zero past their end, to go in groups of 16
static inline bool pass(float*__restrict v,float*__restrict g,int16_t*__restrict hold,int m,float a,float b,float c){
#ifdef __AVX2__
    const __m256 A=_mm256_set1_ps(a), D=_mm256_set1_ps(b), C=_mm256_set1_ps(c), L=_mm256_set1_ps(7.f); const __m256i one=_mm256_set1_epi16(1), none=_mm256_setzero_si256();
    __m256 any=_mm256_setzero_ps();
    for(int i=0;i<m;i+=16){
        const __m256i h=_mm256_loadu_si256((__m256i*)(hold+i)), open=_mm256_cmpeq_epi16(h,none);
        const __m256 g0=_mm256_loadu_ps(g+i), g1=_mm256_loadu_ps(g+i+8);
        const __m256 v0=_mm256_and_ps(_mm256_castsi256_ps(_mm256_cvtepi16_epi32(_mm256_castsi256_si128(open))),_mm256_fmadd_ps(A,_mm256_loadu_ps(v+i),_mm256_mul_ps(C,g0)));
        const __m256 v1=_mm256_and_ps(_mm256_castsi256_ps(_mm256_cvtepi16_epi32(_mm256_extracti128_si256(open,1))),_mm256_fmadd_ps(A,_mm256_loadu_ps(v+i+8),_mm256_mul_ps(C,g1)));
        any=_mm256_or_ps(any,_mm256_or_ps(_mm256_cmp_ps(v0,L,_CMP_GE_OQ),_mm256_cmp_ps(v1,L,_CMP_GE_OQ)));
        _mm256_storeu_ps(v+i,v0); _mm256_storeu_ps(v+i+8,v1);
        _mm256_storeu_ps(g+i,_mm256_mul_ps(g0,D)); _mm256_storeu_ps(g+i+8,_mm256_mul_ps(g1,D));
        _mm256_storeu_si256((__m256i*)(hold+i),_mm256_subs_epu16(h,one));
    }
    return _mm256_movemask_ps(any)!=0;
#else
    float top=0;
    for(int i=0;i<m;i++){ float open=hold[i]<=0?1.f:0.f; v[i]=open*(a*v[i]+c*g[i]); g[i]*=b; hold[i]-=(hold[i]>0); top=std::max(top,v[i]); }
    return top>=7.f;
#endif
}
extern "C" {
World* born(int n,int slots,uint64_t seed){
    World*w=new World; w->n=n; w->slots=slots; w->now=w->m=0;
    w->v=new float[n+16](); w->g=new float[n+16](); w->hold=new int16_t[n+16](); w->who=new int[n]; w->at=new int[n]; std::fill_n(w->at,n,-1);
    w->ring=new int[(size_t)slots*n]; w->fill=new int[slots]();
    const size_t blocks=(n+B-1)/B; w->in.resize(blocks*slots); w->shot.resize(blocks*slots); w->out.resize(slots); w->kept.resize(blocks);
    w->s=seed*0x9E3779B97F4A7C15ULL+1234567; for(int i=0;i<20;i++) nextu(w->s); return w; }
void gone(World*w){ delete[]w->v; delete[]w->g; delete[]w->hold; delete[]w->who; delete[]w->at; delete[]w->ring; delete[]w->fill; delete w; }
void rest(World*w){ memset(w->v,0,4*w->m); memset(w->g,0,4*w->m); memset(w->hold,0,2*w->m); for(int p=0;p<w->m;p++) w->at[w->who[p]]=-1; w->m=0; memset(w->fill,0,4*w->slots); w->now=0; }
// drive: mV added to v's target (steady current) for listed cells. rate: Hz of forced spikes for listed cells.
int64_t live(World*w,const int*ptr,const int*dst,const float*wt,int steps,float dt,int refr,
             int nr,const int*rc,const float*rate,int nd,const int*dc,const float*drive,int*count,float own){
    const int n=w->n, S=w->slots;
    const float a=std::exp(-dt/20.f), b=std::exp(-dt/5.f), c=(5.f/(5.f-20.f))*(b-a);
    int64_t total=0;
    for(auto&k:w->kept) k.clear();
    for(int q=0;q<nd;q++) w->kept[wake(w,dc[q])/B].push_back(q);
    for(int done=0;done<steps;){
        const int T=std::min(S,steps-done);
        for(int t=0;t<T;t++){                                                // what reaches each block at each step, in the order of the plain loop
            const int slot=(w->now+t)%S; const int*mine=w->ring+(size_t)slot*n;
            for(int q=0;q<w->fill[slot];q++) for(int j=ptr[mine[q]];j<ptr[mine[q]+1];j++){ int p=wake(w,dst[j]); w->in[(size_t)(p/B)*S+t].push_back({p%B,wt[j]}); }
            for(int q=0;q<nr;q++) if((nextu(w->s)>>40)*(1.0/16777216.0)<rate[q]*dt*1e-3){ int p=wake(w,rc[q]); w->shot[(size_t)(p/B)*S+t].push_back({p%B,false}); }
            // own: each cell also fires by itself at `own` Hz, the same for all, independent
            if(own>0){ double e=n*(double)own*dt*1e-3; int m=(int)e+((nextu(w->s)>>40)*(1.0/16777216.0)<e-(int)e);
                for(int q=0;q<m;q++){ int p=wake(w,(int)((nextu(w->s)>>32)*(uint64_t)n>>32)); w->shot[(size_t)(p/B)*S+t].push_back({p%B,true}); } }
        }
        for(int k=0;k*B<w->m;k++){
            const int from=k*B, m=std::min((int)B,w->m-from);
            float*v=w->v+from,*g=w->g+from; int16_t*hold=w->hold+from;
            for(int t=0;t<T;t++){
                auto&in=w->in[(size_t)k*S+t]; for(auto&e:in) g[e.at]+=e.w; in.clear();
                for(int q:w->kept[k]) v[w->at[dc[q]]-from]+=(1.f-a)*drive[q];
                bool high=pass(v,g,hold,m,a,b,c);
                auto&shot=w->shot[(size_t)k*S+t]; for(auto&e:shot) if(!e.own||hold[e.at]<=0){ v[e.at]=1e3f; high=true; } shot.clear();
                if(high) for(int i=0;i<m;i++) if(v[i]>=7.f){ v[i]=0; g[i]=0; hold[i]=refr; w->out[t].push_back(w->who[from+i]); }
            }
        }
        for(int t=0;t<T;t++){
            auto&out=w->out[t]; const int slot=(w->now+t)%S;
            std::sort(out.begin(),out.end());
            std::copy(out.begin(),out.end(),w->ring+(size_t)slot*n); w->fill[slot]=(int)out.size(); total+=out.size();
            if(count) for(int i:out) count[i]++;
            out.clear();
        }
        w->now+=T; done+=T;
    }
    for(int p=0;p<w->m;) if(w->hold[p]==0&&std::fabs(w->v[p])<TINY&&std::fabs(w->g[p])<TINY){
        const int z=--w->m; w->at[w->who[p]]=-1;
        if(p<z){ w->v[p]=w->v[z]; w->g[p]=w->g[z]; w->hold[p]=w->hold[z]; w->who[p]=w->who[z]; w->at[w->who[p]]=p; }
        w->v[z]=w->g[z]=0; w->hold[z]=0;
    } else p++;
    return total; }
}
