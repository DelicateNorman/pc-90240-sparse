"""Render the bridge proof, pages B1 onward."""

from pathlib import Path
from subprocess import run

parts = (
    "result trial estimates nodes interpolation tails inverse onto "
    "root chart exterior positive reduction matrix assemble "
    "errors leakage conclusion checks"
).split()
source = "\n\n\\clearpage\n\n".join(Path(f"{name}.md").read_text() for name in parts)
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
