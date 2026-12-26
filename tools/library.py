"""Content identities, derived indexes and selective retrieval. Paths are repo relative."""
import json
import re
from pathlib import Path
import media

ROOT = Path(__file__).resolve().parents[1]
KB = ROOT / "knowledge"
STUDY = ROOT / "reference-study"
CAT = STUDY / "catalog.json"
PROJECTS = ROOT / "production/projects"


def read(path):
    return path.read_text(encoding="utf-8-sig")


def put(path, value):
    if path.is_symlink() or not path.resolve().is_relative_to(ROOT) or path.resolve().is_relative_to(ROOT/"vfx-ref"):
        raise ValueError(f"Tujuan tidak aman {path}")
    path.parent.mkdir(exist_ok=True,parents=True)
    temp = path.with_name(path.name+".tmp")
    with temp.open("x", encoding="utf-8", newline="\n") as f:
        f.write(value.rstrip()+"\n")
    temp.replace(path)


def catalog():
    return json.loads(read(CAT))


def inventory(targets):
    refs = catalog()
    seen = {r["sha256"]: key for key,r in refs.items()}
    files = set()
    for f in targets:
        f = Path(f).resolve(strict=True)
        if f.is_dir():
            if f==ROOT or ROOT.is_relative_to(f):
                raise ValueError("Pilih folder khusus referensi")
            files.update(p.resolve() for p in f.rglob("*") if p.is_file() and not p.is_symlink())
        else:
            files.add(f)
    for p in sorted(files):
        name = p.relative_to(ROOT).as_posix() if p.is_relative_to(ROOT) else p.as_posix()
        try:
            sha = media.digest(p)
            key = seen.get(sha)
            if key and "error" not in refs[key]:
                item = refs[key]
                if name not in item["paths"]:
                    item["paths"].append(name)
                print(key, "known" if len(item["paths"])==1 else "duplicate",name)
                continue
            if not key:
                key = "REF-%03d" % (max([int(k[4:]) for k in refs] or [0])+1)
                seen[sha] = key
                refs[key] = dict(paths=[name],sha256=sha,bytes=p.stat().st_size)
            try:
                refs[key]["meta"] = media.probe(p)
                refs[key].pop("error",None)
            except (ValueError,OSError) as exc:
                refs[key]["error"] = str(exc)
            print(key,refs[key].get("error","pending"),name)
        except OSError as exc:
            print("inaccessible", name, exc)
    if refs != catalog():
        put(CAT,json.dumps(refs,indent=2,ensure_ascii=False))
    print(len(files),"input files.",len(refs),"unique in library.")
    index(True)


def source(key):
    entry = catalog()[key]
    for original in entry["paths"]:
        p = ROOT / original
        if p.is_file() and media.digest(p)==entry["sha256"]:
            return p
    raise ValueError(f"{key} sumber hilang atau berbeda, periksa ulang inventaris")


def field(body, key):
    found = re.search(rf"^{key}: (.+)$",body,re.M)
    if not found:
        raise ValueError(f"{key} belum ada pada {body[:60]}")
    return found[1].strip()


def words(text):
    return set(re.findall(r"[\w-]+", text.casefold()))


def details(path):
    text = read(path)
    return text.splitlines()[0].removeprefix("# "),field(text,"Tags")


def index(write=False):
    change = read(ROOT/"CHANGELOG.md")
    version = re.search(r"^## (.+)$",change,re.M)[1]
    modules = sorted((KB/"general").glob("*.md"))
    learned = sorted((KB/"learned").glob("*.md"))
    analyses = {p.stem:p for p in (STUDY/"videos").glob("REF-*.md")}
    refs = catalog()
    if not set(analyses).issubset(refs) or len(set(r["sha256"] for r in refs.values()))!=len(refs):
        raise ValueError("Analisis tanpa sumber atau ID ganda")
    taxonomy = json.loads(read(KB/"taxonomy.json"))
    table = ["# Referensi visual", "", "Satu ID per isi unik. Metadata dan lokasi historis ada di [katalog](catalog.json).",
             "", "| ID | Sumber pertama | Status | Tag |", "|---|---|---|---|"]
    links = {}
    toc = ["# Peta pengetahuan VFX", "", version, "",
           "Pilih berdasarkan tujuan dan gerak. Baca [perubahan](../CHANGELOG.md) terbaru. Cari dengan perintah /create-aurs atau search. Lihat [taksonomi](../reference-study/REFERENCE_TAXONOMY.md), [sumber](../reference-study/REFERENCE_INDEX.md), [perbandingan](../reference-study/CROSS_REFERENCE_INSIGHTS.md) atau [pengalaman](../production/LESSONS.md) jika relevan."]
    for group,paths in (("Pengetahuan umum",modules),("Hasil belajar",learned)):
        toc+=["",f"## {group}",""]
        if not paths:
            toc.append("Belum ada modul terverifikasi. Gunakan prinsip umum.")
        for path in paths:
            title,tags = details(path)
            sources = ""
            if path in learned:
                text = read(path)
                ids = field(text,"Sources").split()
                if not ids or set(ids)-analyses.keys():
                    raise ValueError(f"Sumber belum diperiksa {path}")
                if field(text,"Confidence") not in ("medium","high"):
                    raise ValueError(f"Simpan temuan lemah di catatan analisis {path}")
                sources = " · "+" ".join(ids)
            toc.append(f"- [{title}]({path.relative_to(KB).as_posix()}) · {tags}{sources}")
            for tag in tags.split():
                links.setdefault(tag,[]).append(path.stem)
    for key,r in refs.items():
        status = "gagal probe" if "error" in r else "menunggu inspeksi"
        tags = "—"
        label = key
        if key in analyses:
            p = analyses[key]
            title,tags = details(p)
            if key not in title or "error" in r:
                raise ValueError(f"Periksa identitas {key}")
            label = f"[{key}](videos/{key}.md)"
            status = field(read(p),"Inspection")
            for tag in tags.split():
                links.setdefault(tag,[]).append(key)
        name = Path(r["paths"][0]).name.replace("|","-")
        table.append(f"| {label} | {name} | {status} | {tags} |")
    if set(links)-taxonomy.keys():
        raise ValueError(f"Definisikan tag {set(links)-taxonomy.keys()} di taxonomy.json")
    tax = ["# Taksonomi lintas sumber","","Perluas brief dengan istilah di kolom tengah. Nomor REF mengarah ke [indeks sumber](REFERENCE_INDEX.md). Nama modul mengikuti [indeks utama](../knowledge/INDEX.md).","",
           "| Tag | Istilah pencarian | Modul dan bukti |","|---|---|---|"]
    for tag,aliases in sorted(taxonomy.items()):
        tax.append(f"| {tag} | {aliases} | {', '.join(links.get(tag,[])) or 'belum dipetakan'} |")
    for file,lines in ((KB/"INDEX.md",toc),(STUDY/"REFERENCE_INDEX.md",table),(STUDY/"REFERENCE_TAXONOMY.md",tax)):
        expected = "\n".join(lines).rstrip()+"\n"
        if write:
            put(file,expected)
        elif read(file)!=expected:
            raise ValueError(f"{file.name} tidak sinkron. Periksa perubahan lalu jalankan index")
    print(version, f"· {len(modules)} general · {len(learned)} learned · {len(analyses)}/{len(refs)} reviewed")


def search(brief):
    raw = {w for w in words(brief) if not w.isdigit()} - {
        "and","yang","the","efek","dengan","untuk","dan","vfx","dari","pada","sebuah",
        "detik","buat","buatkan","create","dalam","secara","untuk","di","a","of","an","untukku"
    }
    tax = json.loads(read(KB/"taxonomy.json"))
    tags = {k for k,a in tax.items() if raw & words(k+" "+a)}
    out = ["Brief — "+brief, "Tag — "+" ".join(sorted(tags))]
    delivery = tags & {"optimization","render","compositing"}
    if tags-delivery and delivery:
        # Keep fps and file-format terms out of the four artistic results.
        out.append("Cari terpisah untuk integrasi — search '"+" ".join(sorted(delivery))+"'")
        tags -= delivery
        for tag in delivery:
            raw -= words(tag+" "+tax[tag])
    for group in ("general","learned","lessons"):
        candidates=[]
        if group=="lessons":
            for block in read(ROOT/"production/LESSONS.md").split("\n## ")[1:]:
                head = block.splitlines()[0]
                candidates.append((head,field(block,"Tags"),"production/LESSONS.md",block))
        else:
            for p in sorted((KB/group).glob("*.md")):
                title,meta = details(p)
                candidates.append((title,meta,p.relative_to(ROOT).as_posix(),read(p)))
        ranked=[]
        for title,meta,path,body in candidates:
            if group=="learned" and field(body,"Confidence") not in ("medium","high"):
                continue
            overlap = tags & words(meta)
            # Narrow subject tags outrank broad attributes such as motion.
            broad = {"visual","motion","elemental","render","procedural","material"}
            score = 6*len(overlap) + 9*len(overlap-broad) + 3*len(raw & words(title))
            score += len(raw & words(body))
            if score:
                ranked.append((score,f"- {path} · {title}",overlap))
        out+=["",group.upper()]
        chosen = []
        covered = set()
        for _ in range(min(4,len(ranked))):
            best = max(ranked,key=lambda item: item[0]+12*len(item[2]-covered))
            ranked.remove(best)
            covered.update(best[2])
            chosen.append(best[1])
        out += chosen or ["Tidak ada kecocokan. Coba istilah lain atau gunakan dasar visual."]
    return "\n".join(out)


def create(brief, slug):
    result = search(brief)
    print(result)
    if slug:
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,59}",slug):
            raise ValueError("Gunakan slug huruf kecil, angka dan tanda hubung")
        base = PROJECTS/slug
        if not base.resolve().is_relative_to(PROJECTS.resolve()) or PROJECTS.is_symlink():
            raise ValueError("Folder proyek tidak aman")
        version = next(base/f"v{i:03d}" for i in range(1,10000) if not (base/f"v{i:03d}").exists())
        version.mkdir(parents=True)
        for sub in ("source","assets","cache","previews","renders","passes","review"):
            (version/sub).mkdir()
        put(version/"project.md",read(ROOT/"templates/project.md").replace("{{retrieval}}",result))
        print(version)
