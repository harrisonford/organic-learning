"""H5: for every visual cell type, does one side reach the turning cells of its own side (towards) or of the other (away)? Counts on the fly's map, nothing lived.
Signed shares of contacts (5 or more), summed over paths of up to 2, 3 and 4 contacts, linear: no threshold, no firing. Out cells: DNa02, DNae002, DNa16, DNa06, the ones
F13 found. Control: 12 maps with the edges shuffled inside groups of equal side and kind of both ends, so how much each group crosses is kept.
Needs the plasticity line's code: run it from that checkout with PYTHONPATH=. and a memory cap of 1 GB. About a minute and a half."""
import numpy as np
from scipy import sparse
from experiments.lazo.brain import DATA, Fly
fly=Fly(); m=sparse.load_npz(DATA/"r01b/counts.npz").tocsr().astype("f4"); m.data[m.data<5]=0; m.eliminate_zeros()
n=fly.n; s=np.asarray(fly.sign(),"f4"); L=fly.side=="left"; R=fly.side=="right"
print("edges",m.nnz,"kinds",np.unique(fly.kind))
outs=("DNa02","DNae002","DNa16","DNa06"); print("out cells:",{o:(len(fly.pick(o,"left")),len(fly.pick(o,"right"))) for o in outs})
pre=np.repeat(np.arange(n,dtype="i4"),np.diff(m.indptr)); post=m.indices.astype("i4"); c=m.data
def norm(post):
    w=sparse.csr_matrix((c*s[pre]/np.maximum(1,np.bincount(post,c,n))[post].astype("f4"),(pre,post)),shape=(n,n)); return w.T.tocsr()
vp=np.array([t for t in np.unique(fly.type[fly.kind=="visual_projection"]) if t and min(len(fly.pick(t,"left")),len(fly.pick(t,"right")))>=20 or t in("LPLC2","LC10a")])
print(len(vp),"visual projection types with 20 or more cells a side")
oL=np.concatenate([fly.pick(o,"left") for o in outs]); oR=np.concatenate([fly.pick(o,"right") for o in outs])
X=np.zeros((n,2*len(vp)),"f4")
for k,t in enumerate(vp): X[fly.pick(t,"left"),2*k]=1; X[fly.pick(t,"right"),2*k+1]=1
def toward(wt,hops=3,d=1.):
    x=X; tot=0
    for _ in range(hops):
        x=wt@x; tot=tot+x*d
    l=tot[oL].mean(0)-tot[oR].mean(0)
    return np.stack([l[0::2],-l[1::2]],1)        # + towards the side that fires
real={h:toward(norm(post),h) for h in (2,3,4)}
g=(L[pre]*1+R[pre]*2)*9+(L[post]*1+R[post]*2)
ku,ki=np.unique(fly.kind,return_inverse=True); g=g.astype("i8")*1000+ki[pre]*20+ki[post]; order=np.argsort(g,kind="stable"); cuts=np.flatnonzero(np.diff(g[order]))+1
rng=np.random.default_rng(0); sh=[]
for _ in range(12):
    p=post.copy()
    for b in np.split(order,cuts): p[b]=post[rng.permutation(b)]
    sh.append(toward(norm(p),3))
sh=np.array(sh); u=np.abs(real[3][list(vp).index("LC10a")]).mean()
print("type | cells | towards(+)/away(-), left and right fire, unit LC10a: 2, 3, 4 contacts | shuffled mean, sd, share away")
o=np.argsort(real[3].mean(1))
for k in o: print(f"{vp[k]:9}|{len(fly.pick(vp[k])):4} |", " | ".join("%+.2f %+.2f"%tuple(real[h][k]/u) for h in (2,3,4)), "| %+.2f %.2f %.2f"%(sh[:,k].mean()/u,sh[:,k].std()/u,np.mean(sh[:,k]<0)))
a=(real[3]<0).all(1); b=(real[3]>0).all(1); print("both sides away",a.sum(),"both towards",b.sum(),"mixed",len(vp)-a.sum()-b.sum(),"| shuffled, both away", (sh<0).all(2).mean(1).round(2))
