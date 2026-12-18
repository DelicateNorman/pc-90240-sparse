"""Create the supplementary proof PDF next to the Markdown pages."""

from pathlib import Path
from subprocess import run

parts = (
    "theorem column kernel bounds refine cost short far "
    "response angles weights near gap audit"
).split()
source = "\n\n\\clearpage\n\n".join(Path(f"{p}.md").read_text() for p in parts)
run(
    [
        "pandoc",
        "-f",
        "markdown",
        "-o",
        "proof.pdf",
        "-H",
        "layout.tex",
        "-V",
        "geometry:margin=24mm",
        "-V",
        "papersize:a4",
        "-V",
        "fontsize=12pt",
        "-V",
        "colorlinks=true",
        "-V",
        "fontfamily:newtxtext",
    ],
    input=source,
    text=True,
    check=True,
)
