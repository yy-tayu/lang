from pathlib import Path
from typing import List, Optional
import os
import uuid

def find_all_anki_media() -> List[Path]:
    base = Path.home() / "AppData" / "Roaming" / "Anki2"
    results: List[Path] = []
    if not base.exists():
        return results
    for profile in base.iterdir():
        if profile.is_dir():
            media = profile / "collection.media"
            if media.exists():
                results.append(media)
    return results

def get_default_anki_media() -> Optional[Path]:
    all_paths = find_all_anki_media()
    return all_paths[0] if all_paths else None

def is_path_writable(p: Path) -> bool:
    """
    Check if a directory is writable by attempting an atomic temp-file create+delete.
    This is more reliable than os.access on Windows (ACLs, UAC, etc.).
    """
    try:
        if not p.exists() or not p.is_dir():
            return False
        tmp = p / f".probe_write_{uuid.uuid4().hex}.tmp"
        # 'x' ensures we fail if somehow the name exists; encoding is irrelevant for bytes
        with open(tmp, "xb") as fh:
            fh.write(b"\x00")
        tmp.unlink(missing_ok=True)
        return True
    except Exception:
        return False

def ensure_default_anki_media_writable() -> Optional[Path]:
    """
    Return the first Anki collection.media path that exists AND is writable.
    If none is found or writable, return None.
    """
    default = get_default_anki_media()
    if default and is_path_writable(default):
        return default
    # fallback: try other profiles if any
    for p in find_all_anki_media():
        if is_path_writable(p):
            return p
    return None

if __name__ == "__main__":
    all_media = find_all_anki_media()
    if all_media:
        print("Found Anki media folders:")
        for p in all_media:
            print("  -", p)
    else:
        print("No Anki media folders found")

    writable = ensure_default_anki_media_writable()
    if writable:
        print("\n✅ Writable Anki media folder:", writable)
    else:
        print("\n❌ No writable Anki media folder found")
