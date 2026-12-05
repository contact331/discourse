"""OF-R001 scute microrelief. Same surfaces/materials except the shell crown; numpy only."""
from pathlib import Path
import struct,json,hashlib,time,sys
import numpy as np
start=time.perf_counter()
src=Path(sys.argv[1] if len(sys.argv)>1 else 'Pebble-V1-Frozen.glb')
dst=Path(sys.argv[2] if len(sys.argv)>2 else 'Pebble-V2-Scute-Relief.glb')
raw=src.read_bytes()
assert hashlib.sha256(raw).hexdigest()=='abaaa6478c888752bea8356295ae223cae0102c76d4dccf9c05cbdee50bb049c'
l,=struct.unpack_from('<I',raw,12); j=json.loads(raw[20:20+l]); buf=bytearray(raw[28+l:])
shell=next(n for n in j['nodes'] if n['name']=='Carapace | curved dark seams')
pr=j['meshes'][shell['mesh']]['primitives']
def access(i):
 a=j['accessors'][i]; v=j['bufferViews'][a['bufferView']]
 return np.frombuffer(buf,dtype={5126:'<f4',5125:'<u4',5123:'<u2',5121:'u1'}[a['componentType']],count=a['count']*{'SCALAR':1,'VEC2':2,'VEC3':3,'VEC4':4}[a['type']],offset=v.get('byteOffset',0)+a.get('byteOffset',0)).reshape(a['count'],-1)
p=access(pr[0]['attributes']['POSITION']).copy().astype(float)
n=access(pr[0]['attributes']['NORMAL']).copy().astype(float)
dorsal=next(q for q in pr if j['materials'][q['material']].get('name','').startswith('Dorsal +'))
uv=access(dorsal['attributes']['TEXCOORD_0']).astype(float)
alpha=access(dorsal['attributes']['COLOR_0'])[:,3].copy()/255.
# Trace crown scute borders on the exact frozen dorsal chart. Only lines in the active crown contribute.
lines=[
 [(108,235),(180,298),(287,239),(369,294),(477,231),(582,281),(676,227),(771,295),(851,250)],
 [(101,525),(169,499),(276,540),(361,497),(482,560),(601,540),(664,560),(775,484),(851,524)],
 [(180,298),(176,385),(169,499)],[(369,294),(366,380),(361,497)],
 [(582,281),(594,386),(601,540)],[(771,295),(777,376),(775,484)],
 [(287,239),(285,162),(282,77)],[(477,231),(484,137),(490,48)],
 [(676,227),(687,144),(701,65)],[(276,540),(270,615),(264,679)],
 [(482,560),(492,635),(507,729)],[(664,560),(674,616),(686,693)]]
xy=uv*[1023,767]  # UV is directly from the source image before row inversion in rendering
def ss(a,b,v):
 t=np.clip((v-a)/(b-a),0,1);return t*t*(3-2*t)
strength=ss(.22,.80,alpha)*ss(.35,.76,n[:,1])
def field(P):
 # Geometric distance to the traced curve in meters in the dorsal x/z plane.
 x=P*[.1755/1023,.1215/767]
 dst2=np.full(len(P),np.inf)
 for line in lines:
  for a,b in zip(line,line[1:]):
   a=np.array(a)*[.1755/1023,.1215/767];b=np.array(b)*[.1755/1023,.1215/767];d=b-a
   t=np.clip((x-a)@d/(d@d),0,1)
   dst2=np.minimum(dst2,np.sum((x-a-t[:,None]*d)**2,axis=1))
 return -.00072*np.exp(-dst2/(2*.00165**2))
delta=strength*field(xy)
f=access(pr[0]['indices']).reshape(-1,3)
def norms(v):
 t=v[f];a=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);acc=np.zeros_like(v)
 for k in range(3):np.add.at(acc,f[:,k],a)
 mag=np.linalg.norm(acc,axis=1)
 return a,acc/np.maximum(mag[:,None],1e-20)
p2=p.copy();p2[:,1]+=delta
a0,n0=norms(p);a1,n1=norms(p2)
assert (np.einsum('ij,ij->i',a0,a1)>0).all()
n2=n+n1-n0;n2/=np.maximum(np.linalg.norm(n2,axis=1,keepdims=True),1e-20)
moved=np.abs(delta)>1e-8
adj=np.zeros(len(p),bool); adj[np.unique(f[np.any(moved[f],axis=1)])]=True
pid=sorted({q['attributes']['POSITION'] for q in pr})
nid=pr[0]['attributes']['NORMAL']; assert all(q['attributes']['NORMAL']==nid for q in pr)
a=access(nid);a[adj]=n2[adj]; del a
for i in pid:
 a=access(i);a[:,1]+=delta
 j['accessors'][i]['min']=a.min(0).tolist();j['accessors'][i]['max']=a.max(0).tolist()
 del a
# No triangles/UVs/textures/node properties are recreated; check every changed byte lies in the five accessors.
allowed=np.zeros(len(buf),bool)
for i in [*pid,nid]:
 a=j['accessors'][i];v=j['bufferViews'][a['bufferView']];o=v.get('byteOffset',0)+a.get('byteOffset',0);allowed[o:o+a['count']*12]=True
assert all(x==y for x,y in zip(np.frombuffer(buf,dtype='u1')[~allowed],np.frombuffer(raw[28+l:],dtype='u1')[~allowed]))
body=json.dumps(j,separators=(',',':'),ensure_ascii=True).encode();body+=b' '*((-len(body))%4)
dst.write_bytes(struct.pack('<4sII',b'glTF',2,28+len(body)+len(buf))+struct.pack('<I4s',len(body),b'JSON')+body+struct.pack('<I4s',len(buf),b'BIN\x00')+buf)
rec={'v1_sha256':hashlib.sha256(raw).hexdigest(),'v2_sha256':hashlib.sha256(dst.read_bytes()).hexdigest(),'displaced_vertices_gt_0.01mm':int((abs(delta)>.00001).sum()),'max_groove_mm':float(-delta.min()*1000),'crown_surface_triangles':len(f),'mesh_primitives':sum(len(z['primitives']) for z in j['meshes']),'render_triangles':sum(j['accessors'][q['indices']]['count']//3 for z in j['meshes'] for q in z['primitives']),'flipped_shell_triangles':0,'positions_only_shell_in_Y':True,'uv_material_index_and_non_shell_buffer_bytes_identical':True,'build_seconds':time.perf_counter()-start,'external_cost_usd':0}
Path('BUILD-QC.json').write_text(json.dumps(rec,indent=2));print(json.dumps(rec,indent=2))
