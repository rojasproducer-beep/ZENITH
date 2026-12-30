import bpy,json,sys,math
import os
ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from mathutils import Vector
L=json.load(open(ROOT+"/World/blockout/stage0_slice_v02.layout.json"))
bpy.ops.wm.read_factory_settings(use_empty=True)
col={"ground":.35,"road":.15,"zone":.5,"wall":.6,"cover":.45,"platform":.55,"walkway":.55,"building":.7,"landmark":.9,"ramp":.55}
for b in L["boxes"]:
    bpy.ops.mesh.primitive_cube_add(size=1)
    o=bpy.context.object;o.name=b["id"]
    o.scale=(b["sx"],b["sy"],b["sz"]);o.location=(b["x"],b["y"],b["z0"]+b["sz"]/2)
    if b["kind"]=="ramp":
        o.rotation_euler=(0,math.atan2(b["sz"],b["sx"])*(1 if b["x"]>0 else -1)*-1,0)
        o.scale=(math.hypot(b["sx"],b["sz"]),b["sy"],0.4);o.location=(b["x"],b["y"],b["sz"]/2)
    m=bpy.data.materials.new(b["id"]);m.diffuse_color=(col[b["kind"]],)*3+(1,);o.data.materials.append(m)
bpy.ops.export_scene.gltf(filepath=ROOT+"/World/blockout/stage0_slice_v02.glb")
bpy.ops.object.light_add(type='SUN',location=(0,0,200));bpy.context.object.rotation_euler=(.8,.3,.5);bpy.context.object.data.energy=4
sc=bpy.context.scene;sc.render.resolution_x=1600;sc.render.resolution_y=900;sc.render.engine='BLENDER_WORKBENCH'
sc.display.shading.light='STUDIO';sc.display.shading.color_type='MATERIAL'
def shot(name,loc,tgt,ortho=None):
    c=bpy.data.cameras.new(name);co=bpy.data.objects.new(name,c);sc.collection.objects.link(co);co.location=loc
    co.rotation_euler=(Vector(tgt)-Vector(loc)).to_track_quat('-Z','Y').to_euler()
    if ortho:c.type='ORTHO';c.ortho_scale=ortho;c.clip_end=2000
    sc.camera=co;sc.render.filepath=ROOT+f"/World/renders/{name}.png";bpy.ops.render.render(write_still=True)
shot("stage0_v02_top",(0,0,500),(0,0,0),ortho=640)
shot("stage0_v02_iso",(-330,-330,260),(0,0,0))
shot("stage0_v02_choke",(60,-10,6),(130,0,6))
