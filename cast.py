import bpy as b, bmesh, os, math
from mathutils import Vector,Matrix
from mathutils.bvhtree import BVHTree
s=b.context.scene
o=next(i for i in s.objects if i.type=='MESH')
o.data.transform(Matrix(((1,0,0,0),(0,0,1,0),(0,-1,0,0),(0,0,0,1))));o.data.update()
o.name='Ag925_21_CAST'
def check(o):
 bm=bmesh.new();bm.from_mesh(o.data);tree=BVHTree.FromBMesh(bm)
 bm.faces.ensure_lookup_table()
 for i,j in tree.overlap(tree)[:5]:print('CHECK hit',tuple(bm.faces[i].calc_center_median()))
 print('CHECK',len(bm.faces),bm.calc_volume(),sum(f.calc_area() for f in bm.faces),tuple(o.dimensions),len(tree.overlap(tree)),sum(not e.is_manifold for e in bm.edges),len(bm.verts)-len(bm.edges)+len(bm.faces),2*min(math.hypot(v.co.x,v.co.z) for v in bm.verts),flush=True)
 bm.free()
b.context.view_layer.update();check(o)
base=min(v.co.z for v in o.data.vertices if abs(v.co.x)<.24 and abs(v.co.y)<.2)
print('CHECK base',base)
def select(o):
 b.ops.object.select_all(action='DESELECT');o.select_set(True);b.context.view_layer.objects.active=o
def union(t):
 select(o);mod=o.modifiers.new('Join','BOOLEAN');mod.operation='UNION';mod.solver='MANIFOLD';mod.object=t
 b.ops.object.modifier_apply(modifier=mod.name);b.data.objects.remove(t,do_unlink=True)
V=[];F=[];N=96
profile=[(-6.49,1.08,1.41),(-4.65,1.08,1.41),(-3.64,1.08,1.396),(-3.15,1.08,1.36),(-2.64,1.08,1.29),(-1.64,1.104,1.065),(-1.04,1.16,.94),(-.64,1.22,.89),(-.4,1.285,.88),(-.2,1.36,.91),(0,1.46,.985),(.25,1.58,1.08),(.67,1.63,1.15)]
def sp(v):return math.copysign(abs(v)**.655,v)
for j,(h,a,c) in enumerate(profile):
 for i in range(N):
  t=2*math.pi*i/N;V.append((a*sp(math.cos(t)),c*sp(math.sin(t)),base+h))
  if j:
   x=j*N+i;y=j*N+(i+1)%N;F.append([x-N,y-N,y,x])
F.extend([list(reversed(range(N))),list(range(len(V)-N,len(V)))])
m=b.data.meshes.new('Feed');m.from_pydata(V,[],F);m.update()
t=b.data.objects.new('Feed',m);s.collection.objects.link(t)
b.ops.object.text_add();label=b.context.object;c=label.data;c.body='21';c.font=b.data.fonts.load('C:/Windows/Fonts/arialbd.ttf');c.align_x='CENTER';c.align_y='CENTER';c.extrude=.18;c.resolution_u=4
b.ops.object.convert(target='MESH');bm=bmesh.new();bm.from_mesh(label.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.0001);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(label.data);bm.free()
b.context.view_layer.update();label.dimensions=(2.18,1.31,.64);select(label);b.ops.object.transform_apply(location=False,rotation=False,scale=True);label.data.transform(Matrix(((0,0,-1,0),(0,1,0,0),(1,0,0,0),(0,0,0,1))));label.location=(-1.19,0,base-4.1)
b.context.view_layer.update();union(t);union(label)
bm=bmesh.new();bm.from_mesh(o.data);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.0015);bmesh.ops.dissolve_degenerate(bm,edges=list(bm.edges),dist=.00015);bmesh.ops.triangulate(bm,faces=list(bm.faces));bm.to_mesh(o.data);bm.free()
select(o);path=os.path.abspath('Ag925_21_CAST.stl');b.ops.wm.stl_export(filepath=path,export_selected_objects=True)
b.ops.wm.stl_import(filepath=path);tmp=b.context.object;check(tmp);print('CHECK minX',min(v.co.x for v in tmp.data.vertices if v.co.z<base-2))
b.data.objects.remove(tmp,do_unlink=True)
cam=s.camera;cam.location=(-32,-53,25);cam.rotation_euler=(Vector((0,0,-3))-cam.location).to_track_quat('-Z','Y').to_euler();cam.data.ortho_scale=42
s.render.resolution_x=850;s.render.resolution_y=1000;s.cycles.samples=6
s.render.filepath=os.path.abspath('Ag925_21_CAST.png')
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  v=a.spaces.active;v.region_3d.view_distance=54;v.region_3d.view_rotation=cam.rotation_euler.to_quaternion();v.region_3d.view_location=(0,0,-3)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Ag925_21_CAST.blend'),compress=True)
b.ops.render.render(write_still=True)



