from pathlib import Path
import sys,json,hashlib
import numpy as np
root=Path(sys.argv[1])
rows=[json.loads(s) for s in (root/'runs.jsonl').read_text().splitlines()]
assert len(rows)==84
gaps=[]
for j in (0,4901,4902,4903):
    values=[]
    for seed in (41,42,43):
        t={}
        for row in rows:
            if row['wiring']==j and row['seed']==seed:
                k=row['arm']
                path=root/f'{j}-{seed}-{k}.npy'
                assert hashlib.sha256(path.read_bytes()).hexdigest()==row['trace']
                t[k]=np.load(path)
        assert len(t)==7
        a,b,c,d,e,f,g=[t[k] for k in ('low','high','cut_low','cut_high','disconnected','dry','noncaloric')]
        assert all(np.array_equal(a[:,2],u[:,2]) for u in [b,c,d,e,g])
        if a.shape[1]>10:
            assert a.shape[1]==42
            assert all(np.array_equal(a[:,10:],u[:,10:]) for u in [b,c,d,e,g])
            assert np.array_equal(a[:,10:].sum(1),a[:,2])
        assert np.array_equal(c[:,3:7],d[:,3:7])
        assert not e[:,5:8].any() and not f[:,2:8].any()
        assert np.array_equal(a[0,:8],g[0,:8])
        for k,v in t.items():
            assert np.array_equal(v[1:,0],v[:-1,8])
            np.testing.assert_allclose(v[:,8],np.clip(v[:,0]-.00006+(0 if k=='noncaloric' else v[:,7]),0,1))
            np.testing.assert_allclose(v[:,7],.005*v[:,6])
        diff=(a[:,7]-b[:,7]).sum()
        fb=(g[-50:,3:5]-a[-50:,3:5]).sum()/2
        values.append(diff)
        print(j,seed,'gap',round(diff,6),'feedback',fb,'low,high,cut,zero kcal Hz',*[v[-50:,3:5].sum()/2 for v in [a,b,c,g]])
    gaps.append(np.mean(values))
print('mean gaps',gaps,'advantage',gaps[0]-max(gaps[1:]))
real=[r for r in rows if r['wiring']==0]
def metric(seed,arm,field):
    return next(r[field] for r in real if r['seed']==seed and r['arm']==arm)
for seed in (41,42,43):
    assert metric(seed,'low','volume')-metric(seed,'high','volume')>=.02
    assert metric(seed,'noncaloric','hz')-metric(seed,'low','hz')>=2.
assert gaps[0]-max(gaps[1:])>=.01
print('All preregistered checks passed for this directory.')
