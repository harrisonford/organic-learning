"""Stationary feeding rig. Only motor spikes can exert force on the valve."""
import hashlib,json,sys,tempfile,subprocess
from pathlib import Path
import numpy as np
import mujoco as mj

ENGINE={'brain.py':'9e06521c4ef508a852820d0a69947176c9994ed3a19582435d70598dea344719',
        'lif.cpp':'2bef2ca0b55e8dcac52687c3007af44cafd0d8096c84148ff794e39e17f59c4e'}
XML="""<mujoco><option timestep=".002" gravity="0 0 0" integrator="implicitfast"/>
<worldbody><body><joint name="opening" type="slide" axis="1 0 0" stiffness="10" damping=".2" limited="true" range="0 .001"/>
<geom type="sphere" size=".004" mass=".001"/></body></worldbody>
<actuator><motor joint="opening" gear="1"/></actuator></mujoco>"""
ARMS=('low','high','cut_low','cut_high','disconnected','dry','noncaloric')
def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

class Valve:
    def __init__(self):
        self.m=mj.MjModel.from_xml_string(XML)
        self.d=mj.MjData(self.m)
        self.activation=0.
    def step(self,spikes):
        self.activation+=(1-np.exp(-.02/.05))*(spikes/4-self.activation)
        self.d.ctrl[0]=.01*self.activation
        gap=0.
        for _ in range(10):
            mj.mj_step(self.m,self.d)
            gap+=float(np.clip(self.d.qpos[0]/.001,0,1))/10
        return gap

def run(model,inputs,outputs,slots,weights,seed,arm,isolate):
    net=model.twin(seed)
    valve=Valve()
    energy=.8 if arm in ('high','cut_high') else .2
    tank=0. if arm=='dry' else 1.
    values=[]
    for i in range(150):
        gain=1. if arm.startswith('cut_') else 2-energy
        net.w[slots]=weights*gain
        spikes=net.run(20,inputs,50. if tank>0 else 0.)
        motor=spikes[outputs]
        opening=valve.step(0 if arm=='disconnected' else motor.sum())
        amount=min(tank,.25*.02*opening)
        tank-=amount
        new=float(np.clip(energy-.003*.02+(amount if arm!='noncaloric' else 0.),0,1))
        values.append([energy,gain,spikes[inputs].sum(),*motor,valve.d.ctrl[0],opening,amount,new,tank]+(spikes[inputs].tolist() if isolate else []))
        energy=new
    net.w[slots]=weights
    return np.array(values)

def main():
    isolate="--isolate" in sys.argv
    root=Path(sys.argv[1]).resolve()
    for name,digest in ENGINE.items():
        if sha(root/name)!=digest:raise ValueError(name)
    sys.path.insert(0,str(root))
    from brain import Fly,Spikes,DATA,TABLE
    f=Fly()
    inputs=np.flatnonzero(f.cells.cell_sub_class.fillna('').to_numpy(str)=='sugar')
    outputs=f.pick('CB0701')
    assert len(inputs)==32 and len(outputs)==2
    out=Path('out/interoception')
    out.mkdir(parents=True,exist_ok=True)
    out=Path(tempfile.mkdtemp(prefix='i01b-' if isolate else 'i01-',dir=out))
    print(out,flush=True)
    meta=dict(isolate=isolate,head=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip(),data={p.name:sha(p) for p in
        [TABLE,DATA/'r01b/ids.npy',DATA/'r01b/counts.npz',*[DATA/f'r38/{n}.npy' for n in (4901,4902,4903)]]},
        input=f.ids[inputs].tolist(),output=f.ids[outputs].tolist(),engine=ENGINE,
        columns='E gain sensory left_or_first right_or_second force_N gap_fraction volume E_next stock'.split()+([f'cell{i}' for i in inputs] if isolate else []))
    (out/'metadata.json').write_text(json.dumps(meta))
    with (out/'runs.jsonl').open('x') as log:
        for wiring in (0,4901,4902,4903):
            model=Spikes(f.graph(wiring))
            if isolate:model.w[np.isin(model.dst,inputs)]=0.
            slots=np.concatenate([np.arange(model.ptr[i],model.ptr[i+1]) for i in inputs])
            weights=model.w[slots].copy()
            for seed in (41,42,43):
                traces={}
                for arm in ARMS:
                    a=run(model,inputs,outputs,slots,weights,seed,arm,isolate)
                    traces[arm]=a
                    path=out/f'{wiring}-{seed}-{arm}.npy'
                    np.save(path,a)
                    assert np.isfinite(a).all() and abs(a[:,7].sum()+a[-1,9]-(arm!='dry'))<1e-9
                    row=dict(wiring=wiring,seed=seed,arm=arm,volume=a[:,7].sum(),end=a[-1,8],hz=a[-50:,3:5].sum()/2,
                             motor=int(a[:,3:5].sum()),trace=sha(path))
                    print(json.dumps(row),file=log,flush=True)
                print(wiring,seed,[round(t[:,7].sum(),4) for t in traces.values()],flush=True)
            del model
if __name__=='__main__':main()
