# AI-COMPANY: lightweight Blender starter scene
# Run with: blender -b -P blender_scene.py

import bpy
import math

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

def material(name, color):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    return m

def sphere(name, location, scale, color):
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=16, ring_count=12, location=location
    )
    obj = bpy.context.object
    obj.name = name
    obj.scale = scale
    obj.data.materials.append(material(name + "_material", color))
    bpy.ops.object.shade_smooth()
    return obj

# Garden ground
sphere("Garden_Ground", (0, 0, -0.7), (7, 7, 0.5), (0.18, 0.55, 0.22))

# Milo: simple orange fox placeholder
sphere("Milo_Body", (-1, 0, 0.3), (0.55, 0.4, 0.8), (1.0, 0.28, 0.06))
sphere("Milo_Head", (-1, 0, 1.25), (0.55, 0.48, 0.5), (1.0, 0.38, 0.08))
sphere("Milo_Scarf", (-1, -0.02, 0.85), (0.57, 0.42, 0.13), (0.08, 0.55, 0.2))

# Pip: simple blue bird placeholder
sphere("Pip_Body", (1, 0, 0.65), (0.42, 0.35, 0.48), (0.08, 0.42, 0.95))
sphere("Pip_Head", (1, 0, 1.2), (0.34, 0.32, 0.32), (0.12, 0.55, 1.0))
sphere("Pip_Beak", (1, -0.32, 1.15), (0.16, 0.12, 0.1), (1.0, 0.75, 0.05))

# Color flowers
flower_colors = [
    (1.0, 0.05, 0.05),
    (0.05, 0.2, 1.0),
    (1.0, 0.8, 0.02),
    (0.2, 0.8, 0.15),
]
for i, color in enumerate(flower_colors):
    x = -2.5 + i * 1.6
    sphere("Flower_" + str(i+1), (x, 2, 0.0), (0.35, 0.35, 0.35), color)

# Camera
bpy.ops.object.camera_add(location=(0, -9, 4))
camera = bpy.context.object
camera.rotation_euler = (math.radians(70), 0, 0)
bpy.context.scene.camera = camera

# Lighting
bpy.ops.object.light_add(type='AREA', location=(0, -4, 7))
light = bpy.context.object
light.data.energy = 450
light.data.shape = 'DISK'
light.data.size = 6

scene = bpy.context.scene
scene.frame_start = 1
scene.frame_end = 120
scene.render.fps = 24
scene.render.resolution_x = 640
scene.render.resolution_y = 360
scene.render.resolution_percentage = 50

# Five-second preview animation
for obj in bpy.data.objects:
    if obj.name.startswith("Milo_") or obj.name.startswith("Pip_"):
        obj.location.z += 0.08
        obj.keyframe_insert(data_path="location", frame=1)
        obj.location.z -= 0.16
        obj.keyframe_insert(data_path="location", frame=60)
        obj.location.z += 0.08
        obj.keyframe_insert(data_path="location", frame=120)

scene.render.image_settings.file_format = 'PNG'
scene.render.filepath = "//preview_"
print("AI-COMPANY starter scene created.")
