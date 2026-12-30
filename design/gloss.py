import bpy,math
from mathutils import Vector
bpy.ops.wm.open_mainfile(filepath='/tmp/nl/pack.blend');sc=bpy.context.scene

for m in bpy.data.materials:
    for n in m.node_tree.nodes:
        if n.type=='TEX_IMAGE':
            i=bpy.data.images.new('k',8,8);i.pixels=[0,0,0,1]*64;i.update();n.image=i
sc.cycles.samples=48;sc.render.filepath='/tmp/nl/gloss.png';bpy.ops.render.render(write_still=True)
