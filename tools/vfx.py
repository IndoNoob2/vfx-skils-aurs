"""Entry points for VFX Artist, run from the workspace root."""
import argparse
import sys
from pathlib import Path

import library as lib
import media


def sheet_index():
    folder = lib.STUDY / "assets"
    if not folder.exists() or not folder.resolve().is_relative_to(lib.STUDY):
        return
    rows = ["# Lembar inspeksi visual", "",
            "Pilih ikhtisar atau rentang detail. Angka f dimulai dari nol. Satuan waktu dalam detik.",
            "", "| Sumber | Jendela dan sampel | Ukuran per gambar |", "|---|---|---|"]
    sources = lib.catalog()
    for p in sorted(folder.glob("REF-*_*.jpg")):
        parts = p.stem.split("_")
        if len(parts)!=4:
            continue
        key,window,settings,width = parts
        if key not in sources or "x" not in settings:
            continue
        n,events = settings.split("x",1)
        label = "Ikhtisar" if window=="0-None" else window.replace("None","akhir")
        detail = f"{label} · {n} merata · {events} peristiwa"
        rows.append(f"| {key} | [{detail}]({p.name}) | {width} px |")
    lib.put(folder/"INDEX.md","\n".join(rows))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for name in ["doctor","check","index"]:
        commands.add_parser(name)
    train = commands.add_parser("/train-aurs",help="Inventaris dan deduplikasi. Lanjutkan dengan inspeksi visual oleh agen.")
    train.add_argument("targets",nargs="*",default=[lib.ROOT/"vfx-ref"])
    for name in ["/create-aurs","search"]:
        request = commands.add_parser(name,help="Temukan pengetahuan untuk brief")
        request.add_argument("brief", nargs="+")
        if name=="/create-aurs":
            request.add_argument("--project",help="Buat folder versi dan lembar proyek")
    sheet = commands.add_parser("sheet",help="Sampel video atau still yang terdaftar")
    sheet.add_argument("ids",nargs="+")
    sheet.add_argument("--n",type=int,default=12)
    sheet.add_argument("--events", type=int,default=2)
    sheet.add_argument("--start",type=float,default=0)
    sheet.add_argument("--end",type=float)
    sheet.add_argument("--width",type=int,default=216)
    sheet.add_argument("--columns",type=int,default=6)
    audit = commands.add_parser("audit",help="Cek urutan PNG dan buat bukti integrasi")
    audit.add_argument("directory",type=Path)
    audit.add_argument("--count",type=int,required=True)
    audit.add_argument("--size",required=True)
    audit.add_argument("--fps",required=True)
    audit.add_argument("--first",type=int,default=1)
    audit.add_argument("--alpha",action="store_true")
    args = parser.parse_args()
    if args.command=="doctor":
        print("Python",sys.executable, sys.version)
        media.available()
    elif args.command=="index":
        lib.index(True)
    elif args.command=="sheet":
        failed = []
        for key in args.ids:
            try:
                path = lib.source(key)
                name = f"{key}_{args.start}-{args.end}_{args.n}x{args.events}_{args.width}.jpg"
                dest = lib.STUDY/"assets"/name
                if dest.is_symlink() or not dest.resolve().is_relative_to(lib.STUDY):
                    raise ValueError("Lokasi sheet tidak aman")
                media.sheet(path,dest,args.n,args.events,args.start,args.end,args.width,args.columns)
            except (ValueError,KeyError,OSError) as exc:
                failed.append(f"{key} {exc}")
        sheet_index()
        if failed:
            raise ValueError("\n".join(failed))
    elif args.command=="audit":
        directory = args.directory.resolve(strict=True)
        allowed = (lib.PROJECTS,lib.ROOT/".scratch")
        if not any(directory.is_relative_to(d) for d in allowed):
            raise ValueError("Audit hanya di production/projects atau .scratch")
        frames,labels = media.audit(directory,args.count,args.size,args.fps,args.first,args.alpha)
        dest = directory.parent/"review"/(directory.name+"-proof.jpg")
        if dest.is_symlink() or not any(dest.resolve().is_relative_to(d) for d in allowed):
            raise ValueError("Lokasi proof tidak aman")
        media.montage(frames,labels,dest,256,6)
        print("Lihat proof dan urutan pada kecepatan target. Mutu visual belum dinilai.")
    else:
        lib.index()
        if args.command=="/train-aurs":
            lib.inventory(args.targets)
        elif args.command in ("/create-aurs","search"):
            lib.create(" ".join(args.brief),getattr(args,"project",None))


if __name__=="__main__":
    try:
        main()
    except (OSError, ValueError, KeyError, ImportError, ZeroDivisionError) as error:
        sys.exit(f"ERROR {error}")
