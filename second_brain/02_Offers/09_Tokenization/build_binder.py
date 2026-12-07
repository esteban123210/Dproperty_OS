#!/usr/bin/env python3
"""Export the tokenization package to Word for counsel and vendors.

Writes to ./_exports/:
  - one .docx per legal template, policy and counsel/vendor brief
  - Binder_Abogado_Tokenizacion.docx : C01 brief + all templates + all policies, in order

Requires pandoc on PATH. Strips YAML front matter and Obsidian callout markers.
Run from anywhere:  python3 build_binder.py
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "_exports"
GROUPS = ["12_Counsel_and_Vendors", "10_Legal_Templates_ES", "11_Policies"]
BINDER_ORDER = ["12_Counsel_and_Vendors/C01", "10_Legal_Templates_ES", "11_Policies"]

FRONT = re.compile(r"\A---\n.*?\n---\n", re.S)
CALLOUT = re.compile(r"^> \[!(\w+)\][^\n]*\n", re.M)
WIKILINK = re.compile(r"(?<!\[)\[\[([^\[\]|]+?)(?:\|([^\[\]]+))?\]\](?!\])")


def clean(text: str) -> str:
    text = FRONT.sub("", text, count=1)
    text = CALLOUT.sub(lambda m: f"> **{m.group(1).upper()}**\n", text)
    # Obsidian links like [[../x/Note|label]] become plain text; [[VARIABLES]] stay visible.
    def link(m):
        target, label = m.group(1), m.group(2)
        if "/" in target or target.startswith(("0", "T", "P", "X", "M", "C", "R")) and " - " in target:
            return label or target.split("/")[-1]
        return m.group(0)
    return WIKILINK.sub(link, text)


def to_docx(markdown: str, dest: Path) -> None:
    subprocess.run(["pandoc", "-f", "markdown", "-t", "docx", "-o", str(dest)],
                   input=markdown, text=True, check=True)


def main() -> int:
    if not shutil.which("pandoc"):
        print("pandoc not found on PATH", file=sys.stderr)
        return 2
    OUT.mkdir(exist_ok=True)
    count = 0
    for group in GROUPS:
        for md in sorted(p for p in (ROOT / group).glob("*.md") if p.name != "README.md"):
            to_docx(clean(md.read_text(encoding="utf-8")), OUT / (md.stem + ".docx"))
            count += 1
    parts = []
    for spec in BINDER_ORDER:
        path = ROOT / spec
        files = sorted(p for p in path.glob("*.md") if p.name != "README.md") if path.is_dir() else sorted(path.parent.glob(path.name + "*.md"))
        for md in files:
            parts.append(clean(md.read_text(encoding="utf-8")))
    cover = ("# Binder para revisión legal: Programa de Tokenización\n\n"
             "Borradores internos. No constituyen asesoría legal. Variables entre [[corchetes]]. "
             "Las cláusulas marcadas LAW-DEPENDENT dependen de la ley o de la opinión legal.\n")
    to_docx(cover + "\n\n\\newpage\n\n".join(parts), OUT / "Binder_Abogado_Tokenizacion.docx")
    print(f"Exported {count} documents + binder to {OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
