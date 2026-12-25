"""Minimal three-frame diagnostic using the Blender factory cube. No user scene needed."""
import bpy
import os
s = bpy.context.scene
s.render.engine = "CYCLES"
s.cycles.device = "CPU"
s.cycles.samples = 4
s.cycles.use_denoising = False
s.render.resolution_x = 320
s.render.resolution_y = 180
s.render.resolution_percentage = 100
s.render.fps = 24
s.frame_start, s.frame_end = 1,3
cube = bpy.data.objects["Cube"]
if os.getenv("VFX_TEST_EDGE") != "1":
    cube.scale = (0.72,)*3
for i in range(1,4):
    cube.location.x = (i-2)*1.5
    cube.keyframe_insert("location",frame=i)
