"""Read-only probes, contact sheets and PNG checks. No implicit production render."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
from fractions import Fraction

VIDEO = set("mp4 mov webm avi mkv m4v mpg mpeg mxf gif".split())
IMAGE = set("png jpg jpeg tif tiff webp bmp exr dpx".split())
DOC = set("md txt pdf html docx rst".split())


def run(*cmd):
    p = subprocess.run(cmd, capture_output=True)
    if p.returncode:
        raise ValueError(p.stderr.decode("utf-8", "replace")[-600:] or f"Exit {p.returncode}")
    return p.stdout


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def probe(path):
    ext = path.suffix.lower()[1:]
    if ext in DOC:
        return dict(kind="document", format=ext)
    if ext not in VIDEO | IMAGE:
        raise ValueError(f"Format belum didukung {ext}")
    fields = ("stream=codec_name,width,height,pix_fmt,avg_frame_rate,r_frame_rate,nb_frames,"
              "color_range,color_space,color_transfer,color_primaries,sample_aspect_ratio:"
              "stream_side_data=rotation:format=duration,format_name")
    raw = json.loads(run("ffprobe", "-v", "error", "-select_streams", "v:0",
                         "-show_entries", fields, "-of", "json", path))
    if not raw["streams"]:
        raise ValueError("Tidak ada stream gambar")
    if any(raw["streams"][0].get(k,0)<=0 for k in ("width","height")):
        raise ValueError("Stream gambar rusak atau dimensi tidak terbaca")
    return dict(kind="video" if ext in VIDEO else "image", **raw["format"], **raw["streams"][0])


def available():
    for exe, arg in [("ffmpeg","-version"), ("ffprobe","-version"), ("magick","-version"),
                     ("blender","--version"), ("hython",None),("houdini",None), ("AfterFX",None),
                     ("Resolve",None), ("Fusion",None), ("Nuke",None), ("UnrealEditor",None),
                     ("EmberGen",None), ("godot",None), ("Effekseer",None)]:
        path = shutil.which(exe)
        if exe == "blender" and not path:
            path = next(Path(os.getenv("ProgramFiles", "C:/Program Files")).glob("Blender Foundation/*/blender.exe"), None)
        if path:
            print(path, run(path, arg).decode(errors="replace").splitlines()[0] if arg else "versi belum diuji")
        else:
            print(exe, "tidak terdeteksi di PATH")
    print(os.cpu_count(), "CPU threads")
    if shutil.which("nvidia-smi"):
        print(run("nvidia-smi","--query-gpu=name,memory.total,driver_version","--format=csv").decode().strip())
    import PIL
    print("Pillow", PIL.__version__)


def timed_frames(path):
    data = run("ffprobe","-v","error","-select_streams","v:0","-show_frames",
               "-show_entries","frame=best_effort_timestamp_time","-of","json",path)
    rows = json.loads(data)["frames"]
    if not rows:
        raise ValueError("Decoder tidak mengembalikan frame")
    t0 = float(rows[0].get("best_effort_timestamp_time", 0))
    return [float(r.get("best_effort_timestamp_time", 0))-t0 for r in rows]


def picks(path, times, n, events, start, end):
    valid = [i for i,t in enumerate(times) if start <= t and (end is None or t <= end)]
    if not valid:
        raise ValueError("Rentang di luar durasi")
    keys = {valid[round(k*(len(valid)-1)/(n-1))] for k in range(n)}
    if events and len(valid) > n:
        # Short clips only. Preserve presentation order, including variable rates.
        if len(times) > 36000:
            raise ValueError("Klip panjang, gunakan --events 0 dan pilih rentang")
        raw = run("ffmpeg","-nostdin","-v","error","-xerror","-i",path,"-map","0:v:0",
                  "-vf","scale=16:12,format=gray","-fps_mode","passthrough","-f","rawvideo","-")
        if len(raw) != 192*len(times):
            raise ValueError("Jumlah frame probe dan decode berbeda")
        change = [(sum(abs(a-b) for a,b in zip(raw[(i-1)*192:i*192],raw[i*192:(i+1)*192])),i)
                  for i in valid if i]
        peaks = []
        for score, i in sorted(change, reverse=True):
            if not score or len(peaks) >= events:
                break
            if all(abs(times[i]-times[j]) > .24 for j in peaks):
                peaks.append(i)
                keys.update(k for k in (i-1,i,i+1) if valid[0] <= k <= valid[-1])
    return sorted(keys)


def montage(images, labels, path, width, columns):
    from PIL import Image, ImageDraw
    columns = min(columns,len(images))
    height = max(round(im.height*width/im.width) for im in images)
    height = min(height, width*2)
    sheet = Image.new("RGB", (columns*width, ((len(images)+columns-1)//columns)*(height+19)), "#161820")
    pen = ImageDraw.Draw(sheet)
    for i,(im,label) in enumerate(zip(images,labels)):
        im.thumbnail((width-2,height), Image.Resampling.LANCZOS)
        x, y = i%columns*width, i//columns*(height+19)
        sheet.paste(im, (x+(width-im.width)//2,y))
        pen.text((x+4,y+height+2),label,fill="#eff7ff")
    path.parent.mkdir(parents=True,exist_ok=True)
    sheet.save(path, quality=92)
    print(path)


def sheet(path, dest, n, events, start, end, width, columns):
    from PIL import Image
    from io import BytesIO
    import tempfile
    if not (2 <= n <= 150 and 0 <= events <= 15 and 96 <= width <= 1280 and 1 <= columns <= 15):
        raise ValueError("Cek batas ukuran sheet")
    times = timed_frames(path)
    ids = picks(path, times, n, events, start, end)
    select = "+".join(f"eq(n\\,{i})" for i in ids)
    with tempfile.TemporaryDirectory() as tmp:
        run("ffmpeg","-v","error","-nostdin","-xerror","-i",path,"-map","0:v:0",
            "-vf",f"select={select},scale={width}:-1","-fps_mode","passthrough",Path(tmp)/"%04d.png")
        frames = [Image.open(BytesIO(p.read_bytes())).convert("RGB") for p in sorted(Path(tmp).glob("*.png"))]
        if len(frames) != len(ids):
            raise ValueError("Frame hilang saat sampling")
        montage(frames,[f"f{i}   {times[i]:.3f}s" for i in ids],dest,width,columns)
        print(len(times),"decoded /",len(ids),"sampled")


def audit(directory, count, size, fps, first, alpha):
    from PIL import Image, ImageChops, ImageStat
    import re
    match = re.fullmatch(r"(\d+)x(\d+)", size)
    if not match or count < 1 or Fraction(fps) <= 0:
        raise ValueError("Cek dimensi, jumlah frame dan fps")
    expected = tuple(map(int, match.groups()))
    files = sorted(directory.glob("*.png"))
    numbers = [re.search(r"(\d+)$",p.stem) for p in files]
    if len(files)!=count or not all(numbers) or [int(m[1]) for m in numbers]!=list(range(first,first+count)):
        raise ValueError("Periksa jumlah, padding, urutan atau gap PNG")
    indices = {round(i*(count-1)/min(11,count-1)) for i in range(min(12,count))} if count>1 else {0}
    frames, labels, changes, prev = [],[],[],None
    edge, blank = [], []
    low, high = 255,0
    for i,p in enumerate(files):
        with Image.open(p) as im:
            im.load()
            if im.size != expected or (alpha and "A" not in im.getbands()):
                raise ValueError(f"Dimensi atau kanal salah {p.name} {im.size} {im.mode}")
            rgba = im.convert("RGBA")
            matte = rgba.getchannel("A")
            a,b = matte.getextrema()
            bounds = matte.getbbox()
            if not bounds:
                blank.append(first+i)
            elif 0 in bounds[:2] or bounds[2]==im.width or bounds[3]==im.height:
                edge.append(first+i)
            low,high = min(low,a),max(high,b)
            small = rgba.convert("RGBa").resize((64,64)).convert("RGBA")
            # Display proxy over black for temporal triage.
            proxy = Image.new("RGB",small.size)
            proxy.paste(small, mask=small.getchannel("A"))
            if prev is not None:
                changes.append((round(sum(ImageStat.Stat(ImageChops.difference(proxy,prev)).mean)/3,3),first+i))
            prev = proxy
            if i in indices:
                rgba.thumbnail((360,360))
                for bg in ("black","white","alpha") if alpha else ("gray",):
                    frame = Image.new("RGB",rgba.size,bg if bg!="alpha" else "black")
                    if bg=="alpha":
                        frame = rgba.getchannel("A").convert("RGB")
                    else:
                        frame.paste(rgba,mask=rgba.getchannel("A"))
                    frames.append(frame)
                    labels.append(f"f{first+i}  {bg}")
    if alpha and (low==255 or high==0):
        raise ValueError("Seluruh urutan opak atau kosong")
    print(json.dumps(dict(frames=count, size=size, fps_declared=fps, alpha_range=[low,high],
                          alpha_touches_edge=edge[:24] if alpha else None, blank_alpha=blank[:24],
                          largest_deltas=sorted(changes,reverse=True)[:6],
                          static_proxy_frames=[i for d,i in changes if d==0][:16])))
    return frames,labels
