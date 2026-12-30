import bpy
from mathutils import Vector, Euler

scene = bpy.context.scene

# Ensure cameras exist
cams = {obj.name: obj for obj in bpy.data.objects if obj.type == 'CAMERA'}

if 'Top' not in cams:
    cam_data = bpy.data.cameras.new('Top')
    top_cam = bpy.data.objects.new('Top', cam_data)
    scene.collection.objects.link(top_cam)
else:
    top_cam = cams['Top']

if 'Chase' not in cams:
    cam_data = bpy.data.cameras.new('Chase')
    chase_cam = bpy.data.objects.new('Chase', cam_data)
    scene.collection.objects.link(chase_cam)
else:
    chase_cam = cams['Chase']

# Frame model bounds
objs = [o for o in bpy.data.objects if o.type == 'MESH']
mins = Vector((1e9,1e9,1e9))
maxs = Vector((-1e9,-1e9,-1e9))
for o in objs:
    for v in o.bound_box:
        w = o.matrix_world @ Vector(v)
        mins.x = min(mins.x, w.x); mins.y = min(mins.y, w.y); mins.z = min(mins.z, w.z)
        maxs.x = max(maxs.x, w.x); maxs.y = max(maxs.y, w.y); maxs.z = max(maxs.z, w.z)
center = (mins + maxs) * 0.5
size = max((maxs - mins).x, (maxs - mins).y, (maxs - mins).z)

# Top camera: orthographic centered above vehicle
top_cam.location = Vector((center.x, center.y, maxs.z + size * 1.25))
top_cam.rotation_euler = Euler((0.0, 0.0, 0.0), 'XYZ')
top_cam.data.type = 'ORTHO'
top_cam.data.ortho_scale = max((maxs - mins).x, (maxs - mins).y) * 1.25

# Chase camera: behind-left and slightly above, looking forward
chase_cam.data.type = 'PERSP'
chase_cam.location = Vector((maxs.x + size * 0.35, -size * 0.55, center.z + size * 0.18))
look = center + Vector((-size * 0.10, 0.0, size * 0.05))
dirv = (look - chase_cam.location).normalized()
rot = dirv.to_track_quat('-Z', 'Y').to_euler()
chase_cam.rotation_euler = rot
chase_cam.data.lens = 55

scene.render.resolution_x = 1600
scene.render.resolution_y = 900
scene.cycles.samples = 32

# Render Top
scene.camera = top_cam
scene.render.filepath = bpy.path.abspath('//Top.png')
bpy.ops.render.render(write_still=True)

# Render Chase
scene.camera = chase_cam
scene.render.filepath = bpy.path.abspath('//Chase.png')
bpy.ops.render.render(write_still=True)

# Save
bpy.ops.wm.save_mainfile()

result = {
    'ok': True,
    'created': [name for name in ('Top','Chase') if name in bpy.data.objects],
    'top_path': bpy.path.abspath('//Top.png'),
    'chase_path': bpy.path.abspath('//Chase.png')
}
