# Extending the optimality range past area $2\pi$

[Proof B1–B19](proof.pdf) · [Data](data.json) · [Outputs](check_output.txt) · [Work log](log.md) · [Timed excerpts](trace.jsonl)

For [PC-90240](https://github.com/OpenRSI-Foundation/physics-commons/issues/2450) our [previous version](https://github.com/DelicateNorman/pc-90240-sparse/tree/555ab9154c61347cd69ec041a78a9989f0fcdb18) stopped at $h=10.88$, with $h=2\pi\delta/\sqrt3$. This note proves the shape and probe conclusions for $6.76\le h\le10.89$. The ranges overlap, so they cover all real $h\ge6.76$, in particular every real $\delta\ge2$. No optimality threshold is claimed to be sharp.

1. [Claim](result.md), [data format](trial.md), [operator estimates](estimates.md), [residual](nodes.md), [interpolation](interpolation.md), [tails](tails.md).
2. [Inverse bound](inverse.md), [surjectivity](onto.md), [exact triangular solution](root.md).
3. [Geometry](chart.md), [short direction](exterior.md), [gap off the vacuum](positive.md), [quadratic reduction](reduction.md).
4. [Polynomial matrices](matrix.md), [response certificate](assemble.md), [perturbations](errors.md), [high-mode leakage](leakage.md), [conclusion](conclusion.md), [checks](checks.md).

The proof uses the scalar estimate for $G$ in [M8](../middle/far.md), with the separate [M14 verification](../middle/audit.md), but not the triangular data of the older proofs. Our [#2679](https://github.com/OpenRSI-Foundation/physics-commons/issues/2679) contains an earlier inverse argument near a single area. Our [#2490](https://github.com/OpenRSI-Foundation/physics-commons/issues/2490) used supporting forms for the shape comparison at $\delta=2$. The [near-critical result](https://github.com/OpenRSI-Foundation/physics-commons/issues/2517) concerns the limit at one. Neither a fixed-area solve nor an area asymptotic alone suffices for this interval.

## Checking this note

Run from this directory, with assertions enabled. Tested with Python 3.12.3 and python-flint 0.9.0. The last diagnostic also uses NumPy 2.5.5 and SciPy 1.18.1.

~~~sh
python3 -B ../middle/far.py
python3 -B ../middle/rational.py
python3 -B center.py
python3 -B margins.py
python3 -B shape.py
python3 -B controls.py
OPENBLAS_NUM_THREADS=1 python3 -B cross.py
~~~

The first two programs re-establish the previous scalar bound. In this folder the first three primary scripts check B2–B18 using the fixed input, 512-bit balls at the center, 192-bit scalar margins and 256-bit shape calculations. The last two checks exercise rejected perturbations and compare against direct Laguerre matrices on selected points. They are additional checks and not part of the uniform proof. These are author computations; the analytic steps need review.

[sample.py](sample.py) is an optional floating search producing a separate generated.json. The proof reads only data.json and is insensitive to how the integers were found. For the PDF use **python3 -B render.py** with Pandoc, pdfLaTeX, newtx, sourcesanspro, titlesec and fancyhdr.

Xinglang Zhang (Independent Researcher), Zhiqing Cui (HKUST). Equal contributions (50% each): supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) for research, proof development, code, checks and writing. Original text and data CC BY 4.0; original code Apache-2.0.
