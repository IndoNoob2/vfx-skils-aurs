"""Run inside Blender after loading a trusted scene. Exports a simple RGBA sequence."""
import argparse
from pathlib import Path
import sys

import bpy

ROOT = Path(__file__).resolve().parents[1]


def export():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--format", choices=["PNG","OPEN_EXR"], default="PNG")
    parser.add_argument("--start",type=int)
    parser.add_argument("--end",type=int)
    parser.add_argument("--scale",type=int)
    args = parser.parse_args(sys.argv[sys.argv.index("--")+1:])
    output = args.out.resolve()
    if not (output.is_relative_to(ROOT/"production/projects") or output.is_relative_to(ROOT/".scratch")):
        raise ValueError("Gunakan folder di production/projects atau .scratch")
    if output.exists() and any(output.iterdir()):
        raise FileExistsError(f"Pilih direktori keluaran kosong: {output}")
    scene = bpy.context.scene
    render = scene.render
    first = scene.frame_start if args.start is None else args.start
    last = scene.frame_end if args.end is None else args.end
    if not 0<=first<=last<=9999 or (args.scale is not None and not 1<=args.scale<=100):
        raise ValueError("Rentang harus 0..9999 dan skala 1..100")
    if render.use_multiview:
        raise ValueError("Gunakan konfigurasi stereo asli")
    if any(n.type=="OUTPUT_FILE" for tree in bpy.data.node_groups if tree.type=="COMPOSITING" for n in tree.nodes):
        raise ValueError("Periksa File Output pada compositor. Gunakan jalur multipass khusus proyek.")
    output.mkdir(parents=True,exist_ok=True)
    scene.frame_start,scene.frame_end,scene.frame_step = first,last,1
    render.filepath = str(output/"fx_####")
    render.use_file_extension = True
    render.use_overwrite = False
    render.use_placeholder = False
    render.film_transparent = True
    render.image_settings.file_format = args.format
    render.image_settings.color_mode = "RGBA"
    render.image_settings.color_depth = "16"
    if args.scale:
        render.resolution_percentage = args.scale
    print("VFX export",bpy.app.version_string,render.engine,render.fps/render.fps_base,
          first,last,args.format,scene.view_settings.view_transform,render.resolution_percentage)
    if "FINISHED" not in bpy.ops.render.render(animation=True):
        raise RuntimeError("Blender membatalkan render")
    ext = "png" if args.format=="PNG" else "exr"
    for i in range(first,last+1):
        p = output/f"fx_{i:04d}.{ext}"
        if not p.is_file() or p.stat().st_size==0:
            raise RuntimeError(f"Frame gagal ditulis {p}")
    print(f"{last-first+1} file tertulis, lanjut ke inspeksi teknis dan visual.")


if __name__=="__main__":
    export()
