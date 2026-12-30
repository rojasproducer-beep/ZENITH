import bpy
result = {
    "ok": True,
    "active_scene": bpy.context.scene.name,
    "active_object": bpy.context.active_object.name if bpy.context.active_object else None,
    "objects": len(bpy.data.objects),
}
