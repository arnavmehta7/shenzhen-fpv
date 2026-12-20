import bpy,os,math,json,numpy as np
from mathutils import Vector
from mathutils.bvhtree import BVHTree
R=os.path.dirname(bpy.data.filepath)+'/'
s=bpy.context.scene
s.frame_set(755)
dg=bpy.context.evaluated_depsgraph_get()
mobile=[*bpy.data.collections['Vehicles'].objects,*bpy.data.collections['Pedestrians'].objects]
names=set(o.name for o in mobile)
trees={}
stats=[]
for inst in dg.object_instances:
 o=inst.object
 if o.type not in ('MESH','FONT') or o.name in names:continue
 M=inst.matrix_world.copy()
 x,y,z=M.translation
 if inst.is_instance and not(-760<x<-320 and 250<y<820):continue
 corners=[M@Vector(a) for a in o.bound_box]
 if any((max(v[k] for v in corners)<lo or min(v[k] for v in corners)>hi) for k,lo,hi in [(0,-720,0),(1,-65,1560),(2,0,6100)]):continue
 if inst.is_instance and not(-670<x<-382 and 341<y<790):continue
 if not inst.is_instance and o.type=='MESH' and not len(o.data.polygons):continue
 if o.name not in trees:
  bvh=BVHTree.FromObject(o,dg,deform=True)
  trees[o.name]=bvh
 stats.append((o.name,M.inverted_safe(),min(M.to_scale())))
print('BVH',len(stats),len(trees),flush=True)
closest=[];previous=None
for f in range(1,2101):
 s.frame_set(f)
 p=s.camera.evaluated_get(dg).matrix_world.translation.copy()
 minimum=25.;ob='-'
 for name,inv,scale in stats:
  if 'nursery' in name and p.z>35:continue
  q=inv@p
  if 'nursery' in name and q.length>22:continue
  bvh=trees[name]
  d=bvh.find_nearest(q,minimum/scale)[3]
  if d!=None and d*scale<minimum:minimum=d*scale;ob=name
  if previous!=None:
   prev=inv@previous;v=q-prev
   if v.length>1e-6 and bvh.ray_cast(prev,v.normalized(),v.length)[0]!=None:ob=name;minimum=0;break
 if p.z<15:
  for o in mobile:
   e=o.evaluated_get(dg)
   m=e.matrix_world
   if (p-m.translation).length>14:continue
   q=m.inverted_safe()@p
   a,b=e.bound_box[0],e.bound_box[6]
   d=math.sqrt(sum(max(0,a[j]-q[j],q[j]-b[j])**2 for j in range(3)))
   if d<minimum:minimum=d;ob=o.name
 closest.append((round(minimum,4),f,ob,list(p)))
 previous=p
 if f%300==0:print(f,sorted(closest[-300:])[0],flush=True)
json.dump(closest,open(R+'Previews/QHD/fireworks_clearance.json','w'))
print('Minimum',min(closest),'under .50m',sum(i[0]<.5 for i in closest))
