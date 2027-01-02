// The plain loop: every cell at every step. Until 1 January 2027 this was the engine; lif.cpp has to give every spike of it (tests/test_lazo.py).
// Event-driven spiking network, parameters of Shiu et al. 2024 (mV from rest, ms).
// One call advances one world by `steps` of dt. The graph is shared, the state is not.
#include <cstdint>
#include <cmath>
#include <cstring>
#include <algorithm>
struct World { int n, cap, slots, now; float *v,*g; int16_t *hold; int *ring,*fill; uint64_t s; };
static inline uint64_t nextu(uint64_t &s){ s^=s<<13; s^=s>>7; s^=s<<17; return s; }
extern "C" {
World* born(int n,int slots,uint64_t seed){
    World*w=new World; w->n=n; w->cap=n; w->slots=slots; w->now=0;
    w->v=new float[n](); w->g=new float[n](); w->hold=new int16_t[n]();
    w->ring=new int[(size_t)slots*n]; w->fill=new int[slots]();
    w->s=seed*0x9E3779B97F4A7C15ULL+1234567; for(int i=0;i<20;i++) nextu(w->s); return w; }
void gone(World*w){ delete[]w->v; delete[]w->g; delete[]w->hold; delete[]w->ring; delete[]w->fill; delete w; }
void rest(World*w){ memset(w->v,0,4*w->n); memset(w->g,0,4*w->n); memset(w->hold,0,2*w->n); memset(w->fill,0,4*w->slots); w->now=0; }
// drive: mV added to v's target (steady current) for listed cells. rate: Hz of forced spikes for listed cells.
int64_t live(World*w,const int*ptr,const int*dst,const float*wt,int steps,float dt,int refr,
             int nr,const int*rc,const float*rate,int nd,const int*dc,const float*drive,int*count,float own){
    const int n=w->n; float*__restrict v=w->v; float*__restrict g=w->g; int16_t*__restrict hold=w->hold;
    const float a=std::exp(-dt/20.f), b=std::exp(-dt/5.f), c=(5.f/(5.f-20.f))*(b-a);
    int64_t total=0;
    for(int t=0;t<steps;t++){
        int slot=w->now%w->slots; int*mine=w->ring+(size_t)slot*n; int k=w->fill[slot];
        for(int q=0;q<k;q++){ int i=mine[q]; for(int j=ptr[i];j<ptr[i+1];j++) g[dst[j]]+=wt[j]; }
        k=0;
        for(int q=0;q<nd;q++) v[dc[q]]+=(1.f-a)*drive[q];
        for(int i=0;i<n;i++){
            float open=hold[i]<=0?1.f:0.f;
            v[i]=open*(a*v[i]+c*g[i]); g[i]*=b; hold[i]-=(hold[i]>0);
        }
        for(int q=0;q<nr;q++) if((nextu(w->s)>>40)*(1.0/16777216.0)<rate[q]*dt*1e-3) v[rc[q]]=1e3f;
        // own: each cell also fires by itself at `own` Hz, the same for all, independent
        if(own>0){ double e=n*(double)own*dt*1e-3; int m=(int)e+((nextu(w->s)>>40)*(1.0/16777216.0)<e-(int)e);
            for(int q=0;q<m;q++){ int i=(int)((nextu(w->s)>>32)*(uint64_t)n>>32); if(hold[i]<=0) v[i]=1e3f; } }
        for(int i=0;i<n;i+=64){
            int m=std::min(i+64,n); float top=-1e9f;
            for(int j=i;j<m;j++) top=std::max(top,v[j]);
            if(top<7.f) continue;
            for(int j=i;j<m;j++) if(v[j]>=7.f){ v[j]=0; g[j]=0; hold[j]=refr; mine[k++]=j; if(count) count[j]++; }
        }
        w->fill[slot]=k; total+=k; w->now++;
    }
    return total; }
}
