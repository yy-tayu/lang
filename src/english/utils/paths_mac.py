
from pathlib import Path
from typing import List, Optional
import os
import uuid

"""
macOS paths for Anki media:
- ~/Library/Application Support/Anki2/<Profile>/collection.media
- (Fallback for older/custom installs) ~/Library/Application Support/Anki/<Profile>/collection.media
"""

def _anki_base_candidates() -> List[Path]:
    home = Path.home()
    return [
        home / "Library" / "Application Support" / "Anki2",
        home / "Library" / "Application Support" / "Anki",  # rare, but keep as fallback
    ]

def find_all_anki_media() -> List[Path]:
    results: List[Path] = []
    for base in _anki_base_candidates():
        if not base.exists():
            continue
        for profile in base.iterdir():
            if profile.is_dir():
                media = profile / "collection.media"
                if media.exists():
                    results.append(media)
    # De-dup while preserving order
    seen = set()
    unique: List[Path] = []
    for p in results:
        if p not in seen:
            unique.append(p)
            seen.add(p)
    return unique

def get_default_anki_media() -> Optional[Path]:
    all_paths = find_all_anki_media()
    return all_paths[0] if all_paths else None

def is_path_writable(p: Path) -> bool:
    """
    Check if a directory is writable by attempting an atomic temp-file create+delete.
    """
    try:
        if not p.exists() or not p.is_dir():
            return False
        tmp = p / f".probe_write_{uuid.uuid4().hex}.tmp"
        # 'x' ensures we fail if somehow the name exists;
        with open(tmp, "x") as fh:
            fh.write("ok")
        tmp.unlink(missing_ok=True)
        return True
    except Exception:
        return False

def ensure_default_anki_media_writable() -> Optional[Path]:
    """
    Return the first detected Anki media folder that is writable.
    If none is writable, try to fall back to the user's Documents folder
    by creating 'AnkiMedia' there (and return that path) so the caller
    can choose to copy assets there.
    """
    for p in find_all_anki_media():
        if is_path_writable(p):
            return p

    # Fallback location under Documents (user-controlled, usually writable)
    docs = Path.home() / "Documents" / "AnkiMedia"
    try:
        docs.mkdir(parents=True, exist_ok=True)
    except Exception:
        return None
    return docs if is_path_writable(docs) else None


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
