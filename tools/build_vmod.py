#!/usr/bin/env python3
"""Build a deterministic VISE .vmod package from this repository.

Usage:
    python tools/build_vmod.py --vise-manage <path/to/vise-manage.py> [--out dist/autopilot-chauffeur-1.0.0.vmod]
"""

from __future__ import annotations

import argparse
import hashlib
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    repo_root = Path(__file__).resolve().parent.parent
    vmod_json = repo_root / "vmod.json"
    script_src = repo_root / "scripts" / "autopilot_chauffeur.luau"
    lib_dir = repo_root / "scripts" / "lib"

    meta = json.loads(vmod_json.read_text(encoding="utf-8"))
    default_out = repo_root / "dist" / f"{meta['id']}-{meta['version']}.vmod"

    parser = argparse.ArgumentParser(description="Build a deterministic VISE .vmod archive.")
    parser.add_argument("--vise-manage", required=True, help="Path to VISE's tools/vise-manage.py")
    parser.add_argument("--out", default=str(default_out), help="Output .vmod path")
    args = parser.parse_args()

    out_path = Path(args.out).resolve()
    out_path.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.TemporaryDirectory(prefix="vmod-stage-") as tmp:
        stage = Path(tmp)
        shutil.copy2(vmod_json, stage / "vmod.json")
        (stage / "scripts").mkdir(parents=True, exist_ok=True)
        shutil.copy2(script_src, stage / "scripts" / "autopilot_chauffeur.luau")
        # The main script imports these shared VISE modules. Include them in
        # the package when the repository contains them so a clean install
        # does not depend on an unrelated checkout's scripts/lib directory.
        if lib_dir.is_dir():
            stage_lib = stage / "scripts" / "lib"
            stage_lib.mkdir(parents=True, exist_ok=True)
            for lib_src in sorted(lib_dir.glob("*.luau")):
                shutil.copy2(lib_src, stage_lib / lib_src.name)

        cmd = [sys.executable, str(Path(args.vise_manage).resolve()), "mod", "pack", str(stage), "--out", str(out_path)]
        res = subprocess.run(cmd, check=False)
        if res.returncode != 0:
            return res.returncode

    print(f"Packed: {out_path}")
    print(f"SHA-256: {sha256_file(out_path)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

