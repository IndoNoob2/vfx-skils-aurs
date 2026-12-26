"""Local behavioral checks. No writes to the real catalog, projects, or reference inputs."""
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import unittest

from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
import library as lib
import media


class Structure(unittest.TestCase):
    def test_structure_links_and_identity(self):
        manifest = json.loads(lib.read(ROOT/".codex-plugin/plugin.json"))
        self.assertEqual(manifest["name"], "vfx-artist-aurs")
        self.assertTrue((ROOT/manifest["skills"]/"vfx-artist/SKILL.md").is_file())
        paths = [ROOT/d for d in ("skills/vfx-artist/SKILL.md","skills/vfx-artist/agents/openai.yaml",
                 "AGENTS.md","README.md","workflows/train.md","workflows/create.md","templates/study.md",
                 "workflows/originality.md","workflows/quality.md","templates/project.md","tests/briefs.md",
                 "production/LESSONS.md","reference-study/HISTORY.md","tools/vfx.py","vfx.ps1")]
        self.assertTrue(all(p.is_file() and p.stat().st_size>50 for p in paths))
        self.assertGreaterEqual(len(list((ROOT/"knowledge/general").glob("*.md"))),10)
        lib.index()
        hashes = {}
        for p in ROOT.rglob("*.md"):
            if p.relative_to(ROOT).parts[0] in ("vfx-ref",".git",".scratch") or lib.PROJECTS in p.parents:
                continue
            body = lib.read(p)
            self.assertGreater(len(body.strip()),55,p)
            sha = media.digest(p)
            self.assertNotIn(sha,hashes,p)
            hashes[sha]=p
            for link in re.findall(r"\[[^\]\n]*\]\(([^)\n]+)\)",body):
                if "://" not in link:
                    self.assertTrue((p.parent/link.split("#")[0]).resolve().exists(),(p,link))

    def test_retrieval(self):
        for query,required in [("Sakura Cosmic Energy Explosion",["energy","particles"]),
                               ("Magical Dimensional Portal",["procedural"]),
                               ("Organic Lightning Transformation",["energy","elements"]),
                               ("Organic Lightning Transformation, 3 detik 30 fps transparan",["energy","elements"]),
                               ("ledakan partikel",["particles"])]:
            result = lib.search(query)
            for topic in required:
                self.assertIn("/"+topic+".md",result)
            self.assertLessEqual(result.count("knowledge/general/"),4)
            self.assertLessEqual(result.count("knowledge/learned/"),4)
            self.assertNotIn("videos/",result)

    def test_reference_trace(self):
        for key,r in lib.catalog().items():
            self.assertRegex(key,r"^REF-\d{3,}$")
            self.assertEqual(media.digest(lib.source(key)),r["sha256"])
            analysis = lib.STUDY/"videos"/(key+".md")
            if analysis.exists():
                self.assertIn(Path(r["paths"][0]).name,lib.read(analysis))


class Sandbox(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        for d in ("tools","knowledge","templates"):
            shutil.copytree(ROOT/d,self.root/d)
        for f in ("production/LESSONS.md","CHANGELOG.md"):
            (self.root/f).parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT/f,self.root/f)
        # Synthetic workspace starts before any training.
        for path in (self.root/"knowledge/learned").glob("*.md"):
            path.unlink()
        self.study = self.root/"reference-study"
        self.study.mkdir()
        (self.study/"catalog.json").write_text("{}")
        self.ref = self.root/"vfx-ref"
        self.ref.mkdir()
        self.cli("index")

    def cli(self,*args,success=True):
        p = subprocess.run([sys.executable,"-B","-X","utf8",self.root/"tools/vfx.py",*args],
                           cwd=self.root,capture_output=True,encoding="utf-8")
        self.assertEqual(p.returncode==0,success,p.stderr+p.stdout)
        return p.stdout+p.stderr

    def test_learning_and_retrieval(self):
        img = self.ref/"a.png"
        Image.new("RGB",(48,32),"navy").save(img)
        shutil.copyfile(img,self.ref/"b.png")
        before = media.digest(img)
        self.assertIn("duplicate",self.cli("/train-aurs"))
        self.cli("/train-aurs")
        self.assertFalse((self.root/"production/projects").exists())
        self.assertEqual(len(json.loads(lib.read(self.study/"catalog.json"))),1)
        self.cli("sheet","REF-001")
        self.assertIn("REF-001",lib.read(self.study/"assets/INDEX.md"))
        self.assertEqual(before,media.digest(img))
        # A manually inspected synthetic sample and technique, in temporary files only.
        (self.study/"videos").mkdir()
        (self.study/"videos/REF-001.md").write_text("# REF-001 a.png\nTags: motion\nInspection: still\n")
        card = self.root/"knowledge/learned/example.md"
        card.parent.mkdir(exist_ok=True)
        card.write_text("# Sample\nTags: motion\nSources: REF-009\nConfidence: medium\n")
        self.cli("index",success=False)
        card.write_text(lib.read(card).replace("REF-009","REF-001"))
        self.cli("check",success=False)
        self.cli("index")
        self.cli("check")
        prior = {p:media.digest(p) for d in [self.study,self.root/"knowledge"] for p in d.rglob("*") if p.is_file()}
        self.assertIn("example.md",self.cli("/create-aurs","organic","--project","demo"))
        self.cli("/create-aurs","organic","--project","demo")
        self.assertTrue((self.root/"production/projects/demo/v002/project.md").exists())
        self.cli("/create-aurs","organic","--project","../vfx-ref",success=False)
        self.assertEqual(prior,{p:media.digest(p) for p in prior})
        img.write_bytes(b"damaged")
        self.cli("/train-aurs")
        self.assertIn("error",json.loads(lib.read(self.study/"catalog.json"))["REF-002"])
        self.cli("sheet","REF-002",success=False)

    def test_png_gates(self):
        self.cli("/create-aurs","particle","--project","test")
        p = self.root/"production/projects/test/v001/renders"
        for i in (1,3,2):
            im = Image.new("RGBA",(64,48))
            ImageDraw.Draw(im).rectangle((i*5,4,i*5+12,22),fill=(155,160,255,190))
            im.save(p/f"test_{i:03d}.png")
        cmd = ["audit",p,"--size","64x48","--count","3","--fps","24","--alpha"]
        self.assertIn('"alpha_touches_edge": []',self.cli(*cmd))
        self.assertTrue((p.parent/"review/renders-proof.jpg").exists())
        im = Image.new("RGBA",(64,48))
        im.putpixel((2,47),(255,255,255,200))
        im.save(p/"test_002.png")
        self.assertIn('"alpha_touches_edge": [2]',self.cli(*cmd))
        (p/"test_002.png").rename(p/"test_004.png")
        self.cli(*cmd,success=False)
        for i in range(1,4):
            Image.new("RGBA",(64,48),"red").save(p/f"test_{i:03d}.png")
        (p/"test_004.png").unlink()
        self.assertIn("opak",self.cli(*cmd,success=False))


if __name__=="__main__":
    unittest.main(verbosity=2)
