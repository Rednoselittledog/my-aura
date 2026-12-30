import bpy,math
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/tmp/nl/pack.blend');sc=bpy.context.scene
d=bpy.data.lights.new('low','AREA');d.shape='RECTANGLE';d.size=3.4;d.size_y=2.2;d.energy=26;q=bpy.data.objects.new('low',d);q.location=(-.3,-3.0,-3.6);q.rotation_euler=(-Vector(q.location)+Vector((0,0,-.4))).to_track_quat('-Z','Y').to_euler();sc.collection.objects.link(q)

for i in bpy.data.images:
    if i.source=='FILE':i.reload()
sc.cycles.samples=80;sc.render.filepath='/tmp/nl/pack.png';bpy.ops.render.render(write_still=True)
for m in bpy.data.materials:
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE':
            i=bpy.data.images.new('k',8,8);i.pixels=[0,0,0,1]*64;i.update();n.image=i
sc.cycles.samples=48;sc.render.filepath='/tmp/nl/gloss.png';bpy.ops.render.render(write_still=True)
