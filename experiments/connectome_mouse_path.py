"""The eye-to-brainstem path in the mouse's regional map (Oh et al. 2014, 213 regions), for docs/RESEARCH_MAMMAL_CONNECTOMES.md.

Data, open and without registration: https://s3.amazonaws.com/connectome-graphs/mouse/mouse_brain_1.graphml
python -I experiments/connectome_mouse_path.py out/data/connectome/mammals/mouse_brain_1.graphml
A star marks a weight above zero with p < 0.05 in the source's own test.
"""
import sys,xml.etree.ElementTree as ET
ns='{http://graphml.graphdrawing.org/xmlns}'
r=ET.parse(sys.argv[1]).getroot()
name={n.get('id'):n.find(ns+'data').text for n in r.iter(ns+'node')}
ip,co={},{}
for e in r.iter(ns+'edge'):
    d={x.get('key'):float(x.text) for x in e.findall(ns+'data') if x.text not in(None,'NaN','NA')}
    k=(name[e.get('source')],name[e.get('target')])
    if 'e_w_ipsi_weight' in d: ip[k]=(d['e_w_ipsi_weight'],d.get('e_pvalue_ipsi_weight',1))
    if 'e_w_contra_weight' in d: co[k]=(d['e_w_contra_weight'],d.get('e_pvalue_contra_weight',1))
N=sorted(set(name.values())); print(len(N),'regions; ipsi pairs',len(ip),'contra pairs',len(co))
for t in(.05,.01): print('p<',t,'ipsi',sum(w>0 and p<t for w,p in ip.values()),'contra',sum(w>0 and p<t for w,p in co.values()))
print('has:',[a for a in N if a.startswith('SC') or a in('LGd','LGv','MRN','GRN','PRNr','PRNc','MARN','MDRNd','MDRNv','PGRNl','PGRNd','ZI','PBG','PAG','SNr','CP','CUN','PPN','VII','V','XII','AMB','III','VI','IV')])
hb=['MRN','GRN','PRNr','PRNc','MARN','MDRNd','MDRNv','PGRNl','PGRNd','IRN','PARN','CUN','PPN','PAG','ZI','SNr','VII','V']
def f(d,a,b):
    w,p=d.get((a,b),(None,None)); return '   -   ' if w is None else f'{w:.3f}{"*" if p<.05 and w>0 else " "}'
for a in('SCs','SCm'):
    print(a,'->'); 
    for b in ['SCs','SCm']+hb:
        if b in N: print('  ',b,'ipsi',f(ip,a,b),'contra',f(co,a,b))
for b in('SCm',):
    s=sorted(((w,a) for (a,c),(w,p) in ip.items() if c==b and p<.05 and w>0),reverse=True)[:12]; print('into',b,[(a,round(w,3)) for w,a in s])
