"""which cells inside the brain hold the wheel of a robot? For every central type with cells on both sides: how much of what turns this robot (the cords of Fable's F03, mean of seven) lies in output cells that it reaches
from one side only, with 30 contacts or more. Counts of contacts, no spikes. python -m experiments.lazo.look_wheel FOLDER_OF_F03_LIVES"""
import sys
from pathlib import Path

import numpy as np
from scipy import sparse

from .brain import DATA, Fly

f=Fly(); m=sparse.load_npz(DATA/'r01b/counts.npz').tocsr()
F=Path(sys.argv[1]); T=[]
for s in range(21,28):
    with np.load(F/f'repartida_quieto_eje_invertido_{s}.npz') as z: w,dn=np.maximum(z['snaps'][-1],0),z['dn']
    V=w*f.sign()[dn]/100.; d=V[0::2]-V[1::2]; T.append(d[0]-d[1] if len(d)==2 else d[0])
T=np.array(T).mean(0); A=np.abs(T).sum(); M=m[:,dn].tocsr().astype('f4'); del m
sg=f.sign(); ok=(f.kind=='central')&np.isin(f.side,('left','right'))&(np.asarray(M.sum(1)).ravel()>=100)
types=np.unique(f.type[ok]); out=[]
for t in types:
    if not t: continue
    c=np.flatnonzero((f.type==t)&np.isin(f.side,('left','right'))); L=f.side[c]=='left'
    if L.all() or not L.any(): continue
    R=M[c].toarray()*sg[c][:,None]; l,r=R[L].sum(0),R[~L].sum(0); d=l-r; x=np.abs(l)+np.abs(r); hit=(x>=30)&(np.abs(d)>.5*x)
    out.append((np.abs(T)[hit].sum()/A,(T*d).sum(),(T*d).sum()/max(np.abs(T*d).sum(),1e-9),int(hit.sum()),int((x>=30).sum()),len(c),t,sg[c[0]]))
out.sort(reverse=True); pos=[i for i,o in enumerate(out) if o[6] in ('CB0757','LAL124')]
print(len(out),'central types with both sides and 100 contacts on output cells; places of the see-saw:',[(out[i][6],i+1) for i in pos])
print('share of the turn of the cords in the output cells it reaches from one side | push (left cells minus right) | do they agree | cells reached, one side | cells')
for o in out[:25]: print(f"{o[6]:<18} {o[0]:.2f} | {o[1]:+.2f} | {o[2]:+.2f} | {o[3]:>3} of {o[4]:>3} | {o[5]:>2} {'excites' if o[7]>0 else 'inhibits'}")
q=np.array([o[0] for o in out]); print('share, median and 90 and 99 % of the types', np.percentile(q,[50,90,99]).round(2))
o2=sorted(out,key=lambda o:-abs(o[1])); print('by push:',[(o[6],round(float(o[1]),2),round(float(o[2]),2)) for o in o2[:20]])
ag=np.array([abs(o[2]) for o in out if o[0]>.1]); print('of those that reach a tenth of the turn:',len(ag),'types, agreement median',np.median(ag).round(2))
