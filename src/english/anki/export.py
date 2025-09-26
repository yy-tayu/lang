from pathlib import Path

TSV_HEADER = "#separator:tab\n#html:true\nFront\tBack\n"


def build_simple_tsv(output_path: str | Path) -> Path:
    """
    Create a minimal Anki-importable TSV with two test cards and sound tags.
    """
    content = TSV_HEADER + (
        "<div><b>Hello</b> <span style='color:#666'>/həˈloʊ/</span></div><div>[sound:hello.mp3]</div>\t你好\n"
        "<div><b>Hello world</b></div><div>[sound:hello_world.mp3]</div>\t你好，世界\n"
    )
    output = Path(output_path)
    output.write_text(content, encoding="utf-8")
    return output
