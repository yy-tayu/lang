
from __future__ import annotations
from pathlib import Path
from typing import List, Optional
import os
import sys
import platform
import uuid

"""
paths_auto.py — detect Anki profile media folder across macOS/Windows/Linux.
Priority order:
1) ANKI_BASE env var (if set) — treat as the base folder that contains profiles.
2) OS defaults:
   - macOS: ~/Library/Application Support/Anki2 (fallback: Anki)
   - Windows: %APPDATA%\Anki2 (fallback: %LOCALAPPDATA%\Anki2)
   - Linux: ~/.local/share/Anki2 (fallback: ~/.var/app/net.ankiweb.Anki/data/Anki2 for Flatpak)
Each profile folder normally contains 'collection.media'.
"""

def _env_anki_base() -> Optional[Path]:
    v = os.environ.get("ANKI_BASE")
    if v:
        p = Path(v).expanduser()
        return p if p.exists() else None
    return None

def _os_default_bases() -> List[Path]:
    system = platform.system()
    home = Path.home()

    if system == "Darwin":
        return [
            home / "Library" / "Application Support" / "Anki2",
            home / "Library" / "Application Support" / "Anki",  # rare legacy
        ]
    elif system == "Windows":
        appdata = os.getenv("APPDATA")
        localappdata = os.getenv("LOCALAPPDATA")
        bases = []
        if appdata:
            bases.append(Path(appdata) / "Anki2")
        if localappdata:
            bases.append(Path(localappdata) / "Anki2")
        return bases
    else:  # Linux / other Unix
        return [
            home / ".local" / "share" / "Anki2",
            home / ".var" / "app" / "net.ankiweb.Anki" / "data" / "Anki2",  # Flatpak
        ]

def _candidate_bases() -> List[Path]:
    bases: List[Path] = []
    env = _env_anki_base()
    if env:
        bases.append(env)
    bases.extend(_os_default_bases())
    # dedupe preserving order
    seen = set()
    uniq: List[Path] = []
    for b in bases:
        if b not in seen:
            uniq.append(b)
            seen.add(b)
    return uniq

def find_all_anki_media() -> List[Path]:
    results: List[Path] = []
    for base in _candidate_bases():
        if not base.exists():
            continue
        for profile in base.iterdir():
            if profile.is_dir():
                media = profile / "collection.media"
                if media.exists():
                    results.append(media)
    # de-dup preserving order
    seen = set()
    uniq: List[Path] = []
    for p in results:
        if p not in seen:
            uniq.append(p)
            seen.add(p)
    return uniq

def get_default_anki_media() -> Optional[Path]:
    all_paths = find_all_anki_media()
    return all_paths[0] if all_paths else None

def is_path_writable(p: Path) -> bool:
    try:
        if not p.exists() or not p.is_dir():
            return False
        tmp = p / f".probe_write_{uuid.uuid4().hex}.tmp"
        with open(tmp, "x") as fh:
            fh.write("ok")
        tmp.unlink(missing_ok=True)
        return True
    except Exception:
        return False

def ensure_default_anki_media_writable() -> Optional[Path]:
    for p in find_all_anki_media():
        if is_path_writable(p):
            return p
    # fallback for manual copy/export if none found/writable
    docs = Path.home() / "Documents" / "AnkiMedia"
    try:
        docs.mkdir(parents=True, exist_ok=True)
    except Exception:
        return None
    return docs if is_path_writable(docs) else None

def _diagnose() -> None:
    print("=== Anki media path diagnosis ===")
    print("Platform:", platform.platform())
    print("Python:", sys.version.split()[0])
    print("Home:", str(Path.home()))
    print("ANKI_BASE env:", os.environ.get("ANKI_BASE") or "(not set)")
    print("\nCandidate base folders (searched in order):")
    for b in _candidate_bases():
        print("  -", b, "  [exists]" if b.exists() else "  [missing]")
        if b.exists():
            try:
                profs = [p.name for p in b.iterdir() if (p.is_dir() and (p / "collection.media").exists())]
                if profs:
                    print("      profiles with media:", ", ".join(profs))
                else:
                    # show a few directories as hints
                    dirnames = [p.name for p in b.iterdir() if p.is_dir()]
                    if dirnames:
                        print("      found subfolders (no collection.media yet?):", ", ".join(dirnames[:6]), ("...(+more)" if len(dirnames) > 6 else ""))
            except Exception as e:
                print("      (error listing profiles)", e)

    all_media = find_all_anki_media()
    if all_media:
        print("\nFound Anki media folders:")
        for p in all_media:
            print("  -", p)
    else:
        print("\nNo Anki media folders found")

    writable = ensure_default_anki_media_writable()
    if writable:
        print("\n\u2705 Writable Anki media folder:", writable)
    else:
        print("\n\u274c No writable Anki media folder found")

if __name__ == "__main__":
    _diagnose()
