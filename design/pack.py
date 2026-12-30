import bpy,math,sys,random
P=sys.argv[5] if len(sys.argv)>5 else '.12'
S=int(sys.argv[1]) if len(sys.argv)>1 else 48; RES=int(sys.argv[2]) if len(sys.argv)>2 else 600; art=sys.argv[3] if len(sys.argv)>3 else '/tmp/nl/art.png'; out=sys.argv[4] if len(sys.argv)>4 else '/tmp/nl/pack.png'
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
W,H=1.0,1.78;CR=.105                       # crimp height
NX,NY=90,160
import bmesh
me=bpy.data.meshes.new('pack');bm=bmesh.new();uv=bm.loops.layers.uv.new('uv')
def z0(u,v):
    e=min(v,H-v)
    if e<=CR:return 0
    return .016*min(1,(e-CR)/.06)*min(1,min(u,W-u)/.03)
grid={}
for side in(1,-1):
    for j in range(NY+1):
        for i in range(NX+1):
            u,v=W*i/NX,H*j/NY
            seam=i in(0,NX) or min(v,H-v)<=CR
            if side==-1 and seam: grid[side,i,j]=grid[1,i,j];continue
            grid[side,i,j]=bm.verts.new((u-W/2,-side*z0(u,v),v-H/2))
for side in(1,-1):
    for j in range(NY):
        for i in range(NX):
            q=[grid[side,i,j],grid[side,i+1,j],grid[side,i+1,j+1],grid[side,i,j+1]]
            if side==-1:q=q[::-1]
            try:f=bm.faces.new(q)
            except ValueError:continue
            f.smooth=True
            for l in f.loops:l[uv].uv=((l.vert.co.x+W/2)/W,(l.vert.co.z+H/2)/H)
            f.material_index=0 if side==1 else 1
bm.to_mesh(me);bm.free()
ob=bpy.data.objects.new('pack',me);sc.collection.objects.link(ob)
pin=ob.vertex_groups.new(name='pin')
for v in me.vertices:
    e=min(v.co.z+H/2,H/2-v.co.z)
    if e<=CR+.001:pin.add([v.index],1,'REPLACE')
# a stack of cards inside keeps the middle flat
bpy.ops.mesh.primitive_cube_add();card=bpy.context.object;card.scale=(float(sys.argv[6]) if len(sys.argv)>6 else .40,.012,.69)
bpy.ops.object.transform_apply(scale=True)
b=card.modifiers.new('b','BEVEL');b.width=.006;b.segments=3
card.modifiers.new('c','COLLISION');card.collision.thickness_outer=.004;card.collision.cloth_friction=8
card.hide_render=True
m=ob.modifiers.new('cloth','CLOTH');s=m.settings
s.quality=12;s.mass=.12;s.tension_stiffness=60;s.compression_stiffness=60;s.shear_stiffness=30;s.bending_stiffness=.6;s.tension_damping=25;s.compression_damping=25;s.shear_damping=25;s.air_damping=4
s.vertex_group_mass='pin';s.use_pressure=True;s.uniform_pressure_force=float(P);s.effector_weights.gravity=0
s.shrink_min=-.012
m.collision_settings.use_collision=True;m.collision_settings.distance_min=.004;m.collision_settings.use_self_collision=False
# the two seals come a little closer, which is what makes the creases beside them
sc.frame_start=1;sc.frame_end=46
def seal(f,d):
    pass
ob.shape_key_add(name='Basis');k=ob.shape_key_add(name='in')
random.seed(5);
for v in me.vertices:
    z=v.co.z;e=min(z+H/2,H/2-z)
    if e<=CR+.001:
        x=v.co.x
        k.data[v.index].co=(x*.988,v.co.y+.006*math.sin(x*9+(1 if z>0 else 2.4))+.004*math.sin(x*23),z-math.copysign(.024,z))
k.value=0;k.keyframe_insert('value',frame=1);k.value=1;k.keyframe_insert('value',frame=26)
m.point_cache.frame_end=46
for f in range(1,47):sc.frame_set(f)
dg=bpy.context.evaluated_depsgraph_get();ev=ob.evaluated_get(dg);nm=bpy.data.meshes.new_from_object(ev)
ob2=bpy.data.objects.new('p2',nm);sc.collection.objects.link(ob2);bpy.data.objects.remove(ob);bpy.data.objects.remove(card)
ob=ob2;bpy.context.view_layer.objects.active=ob
sub=ob.modifiers.new('s','SUBSURF');sub.levels=sub.render_levels=2
# ---- foil
def mat(front):
    mt=bpy.data.materials.new('f' if front else 'b');mt.use_nodes=True;n=mt.node_tree.nodes;l=mt.node_tree.links
    bs=n['Principled BSDF'];o=n['Material Output']
    tc=n.new('ShaderNodeTexCoord');sp=n.new('ShaderNodeSeparateXYZ');l.new(tc.outputs['UV'],sp.inputs[0])
    def M(op,a,b=None,c=None):
        x=n.new('ShaderNodeMath');x.operation=op
        for i,v in enumerate((a,b,c)):
            if v is None:continue
            if isinstance(v,(int,float)):x.inputs[i].default_value=v
            else:l.new(v,x.inputs[i])
        return x.outputs[0]
    U,V=sp.outputs[0],sp.outputs[1]
    edge=M('MULTIPLY',M('MINIMUM',V,M('SUBTRACT',1,V)),H)        # distance from the cut end
    crimp=M('LESS_THAN',edge,CR)
    ribs=M('MULTIPLY',M('SINE',M('MULTIPLY',U,2*math.pi*44)),.5)
    inside=M('MULTIPLY',crimp,M('GREATER_THAN',edge,.016))
    hgt=M('MULTIPLY',ribs,inside)
    noise=n.new('ShaderNodeTexNoise');noise.inputs['Scale'].default_value=3.2;noise.inputs['Detail'].default_value=3;noise.inputs['Roughness'].default_value=.45
    mp=n.new('ShaderNodeMapping');mp.inputs['Scale'].default_value=(1,1.78,1);l.new(tc.outputs['UV'],mp.inputs[0]);l.new(mp.outputs[0],noise.inputs[0])
    b1=n.new('ShaderNodeBump');b1.inputs['Strength'].default_value=.4;b1.inputs['Distance'].default_value=.035;l.new(noise.outputs[0],b1.inputs['Height'])
    cz=n.new('ShaderNodeTexNoise');cz.inputs['Scale'].default_value=1;cz.inputs['Detail'].default_value=2;cz.inputs['Distortion'].default_value=.6
    m2=n.new('ShaderNodeMapping');m2.inputs['Scale'].default_value=(9,2.2,1);l.new(tc.outputs['UV'],m2.inputs[0]);l.new(m2.outputs[0],cz.inputs[0])
    near=M('POWER',M('MAXIMUM',0,M('SUBTRACT',1,M('DIVIDE',M('SUBTRACT',edge,CR),.42))),2)
    bc=n.new('ShaderNodeBump');bc.inputs['Strength'].default_value=.3;bc.inputs['Distance'].default_value=.022;l.new(M('MULTIPLY',cz.outputs[0],near),bc.inputs['Height']);l.new(b1.outputs[0],bc.inputs['Normal'])
    b2=n.new('ShaderNodeBump');b2.inputs['Strength'].default_value=1;b2.inputs['Distance'].default_value=.011;l.new(hgt,b2.inputs['Height']);l.new(bc.outputs[0],b2.inputs['Normal'])
    l.new(b2.outputs[0],bs.inputs['Normal'])
    im=n.new('ShaderNodeTexImage');im.image=bpy.data.images.load(art);im.interpolation='Cubic'
    mix=n.new('ShaderNodeMix');mix.data_type='RGBA';l.new(crimp,mix.inputs['Factor']);l.new(im.outputs[0],mix.inputs[6]);mix.inputs[7].default_value=(.80,.80,.88,1)
    l.new(mix.outputs[2],bs.inputs['Base Color'])
    bs.inputs['Metallic'].default_value=.82;bs.inputs['Roughness'].default_value=.24
    bs.inputs['Coat Weight'].default_value=.4;bs.inputs['Coat Roughness'].default_value=.07
    bs.inputs['Thin Film Thickness'].default_value=0
    # zigzag cut at both ends
    zz=M('MULTIPLY',M('PINGPONG',M('MULTIPLY',U,30),.5),.036)
    keep=M('GREATER_THAN',edge,zz)
    tr=n.new('ShaderNodeBsdfTransparent');ms=n.new('ShaderNodeMixShader');l.new(keep,ms.inputs[0]);l.new(tr.outputs[0],ms.inputs[1]);l.new(bs.outputs[0],ms.inputs[2]);l.new(ms.outputs[0],o.inputs[0])
    return mt
nm.materials.clear();nm.materials.append(mat(1));nm.materials.append(mat(0))
# ---- studio
w=bpy.data.worlds.new('w');sc.world=w;w.use_nodes=True;nt=w.node_tree;bg=nt.nodes['Background']
tc=nt.nodes.new('ShaderNodeTexCoord');gr=nt.nodes.new('ShaderNodeTexGradient');mp=nt.nodes.new('ShaderNodeMapping');mp.inputs['Rotation'].default_value=(0,math.radians(90),0)
cr=nt.nodes.new('ShaderNodeValToRGB');sepz=nt.nodes.new('ShaderNodeSeparateXYZ');nt.links.new(tc.outputs['Generated'],sepz.inputs[0])
mr=nt.nodes.new('ShaderNodeMapRange');mr.inputs[1].default_value=-1;mr.inputs[2].default_value=1;nt.links.new(sepz.outputs[2],mr.inputs[0]);nt.links.new(mr.outputs[0],cr.inputs[0]);nt.links.new(cr.outputs[0],bg.inputs[0])
e=cr.color_ramp.elements;e[0].position=0;e[0].color=(.30,.12,.55,1);e[1].position=1;e[1].color=(.95,.95,1,1);x=cr.color_ramp.elements.new(.5);x.color=(.42,.42,.62,1)
bg.inputs[1].default_value=.5
def area(loc,rot,sx,sy,p,c=(1,1,1)):
    d=bpy.data.lights.new('a','AREA');d.shape='RECTANGLE';d.size=sx;d.size_y=sy;d.energy=p;d.color=c;q=bpy.data.objects.new('a',d);q.location=loc;q.rotation_euler=[math.radians(v) for v in rot];sc.collection.objects.link(q)
def look(loc,sx,sy,p,c=(1,1,1),at=(0,0,0)):
    from mathutils import Vector
    r=(Vector(at)-Vector(loc)).to_track_quat('-Z','Y').to_euler();area(loc,[math.degrees(v) for v in r],sx,sy,p,c)
look((-2.6,-2.4,1.6),.6,3.2,105);look((2.7,-1.8,.5),.35,3.4,70,(1,.86,.95));look((0,-2.2,3.4),2.6,.6,70);look((0,-6,0),4,4,30)
import mathutils
for x,z,wd,p in((-1.15,.7,.30,15),(1.3,-.7,.22,9)):
    look((x,-5.9,z),wd,7,p,at=(x,0,z));q=sc.collection.objects[-1];q.rotation_euler.rotate_axis('Z',math.radians(-24))
cam=bpy.data.cameras.new('c');cam.lens=85;c=bpy.data.objects.new('c',cam);c.location=(0,-5.2,0);c.rotation_euler=(math.radians(90),0,0);sc.collection.objects.link(c);sc.camera=c
cam.sensor_fit='VERTICAL';cam.sensor_height=36;cam.lens=36*5.2/(1.80)
sc.render.engine='CYCLES';sc.cycles.samples=S;sc.cycles.use_denoising=True;sc.cycles.denoiser='OPENIMAGEDENOISE';sc.render.film_transparent=True
sc.render.resolution_x=int(RES*1.08/1.80);sc.render.resolution_y=RES;sc.view_settings.view_transform='Standard';sc.render.image_settings.color_mode='RGBA'

from mathutils import Vector as V3
d=bpy.data.lights.new('low','AREA');d.shape='RECTANGLE';d.size=3.4;d.size_y=2.2;d.energy=26;q=bpy.data.objects.new('low',d);q.location=(-.3,-3.0,-3.6);q.rotation_euler=(-V3(q.location)+V3((0,0,-.4))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(q)
sc.render.filepath=out;bpy.ops.render.render(write_still=True)
bpy.ops.wm.save_as_mainfile(filepath='/tmp/nl/pack.blend')
