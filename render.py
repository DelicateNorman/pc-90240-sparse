"""Render the thirteen-page partial solution."""

from pathlib import Path
from subprocess import run

parts = "result bounds quadratic inverse fixed support size price geometry angular motion compare gap".split()
source = "\n\n\\clearpage\n\n".join(Path(f"{part}.md").read_text() for part in parts)
run(["pandoc", "-f", "markdown", "-o", "proof.pdf", "-H", "layout.tex",
     "-V", "geometry:margin=24mm", "-V", "papersize:a4", "-V", "fontsize=12pt",
     "-V", "colorlinks=true", "-V", "fontfamily:newtxtext"],
    input=source, text=True, check=True)
