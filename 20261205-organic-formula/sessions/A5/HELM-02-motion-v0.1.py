#!/usr/bin/env python3
"""HELM-02 A5 motion v0.1, provisional interface pending Dot/A2/A3b fit lock.
Usage: python HELM-02-motion-v0.1.py --contract
       python HELM-02-motion-v0.1.py assembled.glb animated.glb
Standard library only. Input rigid node pivots must already be correctly positioned.
No geometry edits. Do not treat proxy angles or clearance as final.
"""
import json, struct, math, sys
from pathlib import Path
FPS=60
CONTRACT={"interface":"HELM-02-A5-v0.1-provisional","units":"m","up":"+Y","front":"+Z","origin":"collar centre","pivots":{"visor_pivot":{"child":"visor","local_axis":[1,0,0],"closed_deg":0,"open_deg":-75},"latch_pivot":{"child":"latch","local_axis":[1,0,0],"locked_deg":0,"released_deg":32}},"clip":"HELM02_CYCLE","duration":4.4,"fps":60,"events":[{"t":0,"id":"boot"},{"t":0.2,"id":"latch_release_start"},{"t":0.6,"id":"visor_start","direction":"open"},{"t":1.6,"id":"visor_stop","direction":"open"},{"t":2.2,"id":"visor_start","direction":"close"},{"t":3.2,"id":"visor_stop","direction":"close"},{"t":3.6,"id":"latch_engage"},{"t":4.0,"id":"shutdown"}],"clock":"single elapsed clip time; emit one-shots once on forward crossings (boot on play at t=0); seek is silent, recompute state; reset clears cues/audio, restores t=0 transforms and powered-off state; no autoplay audio","state":"latch fully released before visor opens; latch remains released until visor is seated; shutdown after engagement","notes":"Local +X axes and angles provisional, pivot centres supplied by assembly owners. Do not silently relocate pivots. Clip split OPEN 0-1.6, CLOSE 2.2-3.6; use master cycle for boot/shutdown."}
def ease(x):
    x=max(0,min(1,x));return x*x*(3-2*x)
def ramp(t,a,b):return ease((t-a)/(b-a))
def pose(t):
    return -75*(ramp(t,.6,1.6)-ramp(t,2.2,3.2)),32*(ramp(t,.2,.6)-ramp(t,3.2,3.6))
def mul(a,b):
    x,y,z,w=a;X,Y,Z,W=b
    return [w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W,w*W-x*X-y*Y-z*Z]
def quat(deg):a=math.radians(deg)/2;return [math.sin(a),0,0,math.cos(a)]
def read(p):
    data=Path(p).read_bytes();magic,v,n=struct.unpack_from("<4sII",data)
    assert magic==b"glTF" and v==2 and n==len(data)
    j=None;b=None;off=12
    while off<len(data):
        size,typ=struct.unpack_from("<I4s",data,off);x=data[off+8:off+8+size];off+=8+size
        if typ==b"JSON":j=json.loads(x)
        elif typ==b"BIN\0":b=bytearray(x)
        else:raise ValueError("unexpected chunk")
    assert j is not None and b is not None and len(j["buffers"])==1 and "uri" not in j["buffers"][0]
    return j,b
def write(p,j,b):
    j["buffers"][0]["byteLength"]=len(b)
    x=json.dumps(j,separators=(",",":")).encode();x+=b" "*((-len(x))%4);b+=b"\0"*((-len(b))%4)
    Path(p).write_bytes(struct.pack("<4sII",b"glTF",2,12+8+len(x)+8+len(b))+struct.pack("<I4s",len(x),b"JSON")+x+struct.pack("<I4s",len(b),b"BIN\0")+b)
def add(j,b,rows,kind):
    rows=list(rows);flat=[float(v) for row in rows for v in row];b.extend(b"\0"*((-len(b))%4));off=len(b);b.extend(struct.pack("<"+"f"*len(flat),*flat))
    views=j.setdefault("bufferViews",[]);views.append({"buffer":0,"byteOffset":off,"byteLength":4*len(flat)})
    ac=j.setdefault("accessors",[]);a={"bufferView":len(views)-1,"componentType":5126,"count":len(rows),"type":kind}
    if kind=="SCALAR":a.update(min=[rows[0][0]],max=[rows[-1][0]])
    ac.append(a);return len(ac)-1
def run(src,dst):
    j,b=read(src);ns=j["nodes"];names={}
    for name in ("shell","visor_pivot","visor","latch_pivot","latch"):
        hits=[i for i,n in enumerate(ns) if n.get("name")==name]
        if len(hits)!=1:raise ValueError("missing/ambiguous node: "+name)
        names[name]=hits[0]
    for pivot,child in (("visor_pivot","visor"),("latch_pivot","latch")):
        n=ns[names[pivot]]
        if "matrix" in n or names[child] not in n.get("children",[]):raise ValueError("require TRS pivot and direct named child: "+pivot)
        if any(abs(s-1)>1e-6 for s in n.get("scale",[1,1,1])):raise ValueError("non-unit pivot scale")
    clips=j.setdefault("animations",[])
    for title,start,end in (("HELM02_CYCLE",0,4.4),("HELM02_OPEN",0,1.6),("HELM02_CLOSE",2.2,3.6)):
        if any(a.get("name")==title for a in clips):raise ValueError("clip already exists: "+title)
        ts=[i/FPS for i in range(round((end-start)*FPS)+1)]
        ti=add(j,b,[(t,) for t in ts],"SCALAR");sam=[];ch=[]
        for k,name in enumerate(("visor_pivot","latch_pivot")):
            idx=names[name];base=ns[idx].get("rotation",[0,0,0,1]);out=add(j,b,[mul(base,quat(pose(start+t)[k])) for t in ts],"VEC4")
            sam.append({"input":ti,"output":out,"interpolation":"LINEAR"});ch.append({"sampler":k,"target":{"node":idx,"path":"rotation"}})
        clips.append({"name":title,"samplers":sam,"channels":ch})
    j.setdefault("extras",{})["HELM02_motion_contract"]=CONTRACT
    write(dst,j,b)
if __name__=="__main__":
    if sys.argv[1:]==["--contract"]:print(json.dumps(CONTRACT,indent=2))
    elif len(sys.argv)==3:run(*sys.argv[1:])
    else:raise SystemExit(__doc__)
