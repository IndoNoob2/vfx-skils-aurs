"""Ask the installed Codex server to enumerate this workspace, without starting a chat."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import threading

root = Path(__file__).resolve().parents[1]
codex = shutil.which("codex")
if os.name == "nt":
    npm = Path(codex).parent / "node_modules/@openai/codex/node_modules/@openai"
    codex = next(npm.glob("codex-win32-*/vendor/*/bin/codex.exe"), codex)
with subprocess.Popen([codex, "app-server", "--listen", "stdio://"], cwd=root,
                      stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                      text=True, encoding="utf-8") as server:
    timer = threading.Timer(35, server.kill)
    timer.start()
    try:
        def send(method, params, request=None):
            data = dict(method=method, params=params)
            if request:
                data["id"] = request
            print(json.dumps(data), file=server.stdin, flush=True)
            if request:
                for line in server.stdout:
                    result = json.loads(line)
                    if result.get("id") == request:
                        if "error" in result:
                            raise RuntimeError(result["error"])
                        return result["result"]
                raise RuntimeError("Codex stopped or timed out")
        print(send("initialize", {"clientInfo": {"name":"vfx_check","title":"VFX Check","version":"1"}}, 1)["userAgent"])
        send("initialized", {})
        result = send("skills/list", {"cwds":[str(root)], "forceReload":True}, 2)
        matches = [s for group in result["data"] for s in group["skills"] if s["name"] == "vfx-artist"]
        print(json.dumps(matches, ensure_ascii=False, indent=2))
        assert len(matches) == 1 and matches[0]["enabled"]
        assert Path(matches[0]["path"]).samefile(root / ".agents/skills/vfx-artist/SKILL.md")
    finally:
        timer.cancel()
        server.terminate()
