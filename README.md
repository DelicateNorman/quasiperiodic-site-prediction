# Reading a missing lattice site

In a binary quasiperiodic decoration, can a labelled square of neighbours predict a hidden occupation as accurately to leading order as the same number of independent uniform disk probes with known positions? Both experiments use one common unknown phase per realization. See page 2 for the precise proposed problem.

[26-page analysis](proof.pdf) · [text](proof.md) · [source and validation notes](log.md)

**For review.** The optimal risks are both of order 1/M in the number of tests. We derive the independent limit using a random line cell and prove a sufficient local statistics criterion for the deterministic array, including the tail control and two factorial moment limits. We do not establish the required full distributional convergence or settle the ratio.

## Check a finite bound or plateau

Tested with Python 3.12.3. Use [patch.py](patch.py) as follows:

```sh
python -m pip install python-flint==0.9.0
python patch.py --below 4/5 3
python patch.py --plateau 5 --bits 192 7
python patch.py 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20
```

Each numeric row contains radius, number of nonzero full words, number of intersecting disk pairs, the error and M times the error. The last two use enclosing intervals. The upper bound is **strict** and refers to M times error. The plateau option compares decisions after masking to the supplied coarse radius. It certifies equality of the **unscaled** errors between those radii inclusive. The default working precision is 128 bits. Cost grows rapidly: the program visits all disk pairs and stores large integer masks.

For the other certificates in the table, use coarse and fine arguments (0,2), (8,9), (11,12), (13,15), (18,20). These two negative controls must exit unsuccessfully:

```sh
python patch.py --below 1 7
python patch.py --plateau 4 7
```

## Independent checks

```sh
python sweep.py
python cell.py
python cell.py --seed 9203 --count 40000
```

[sweep.py](sweep.py) compares individual vertical strip integrals pooled by word with the circular boundary method at radii 1–7. [cell.py](cell.py) simulates the random limiting cell, using only the standard library. The projection integral is checked against a polygon moment formula on the first 256 draws. Only the ball arithmetic program is intended to certify finite errors. None of these programs can certify a proposed infinite limit by sampling it.

[69 selected development records](development.jsonl) include literature checks, technical drafts, progress updates and test results. They are excerpts, not a full transcript. Use the final files for reproduction. Rebuild the PDF using [layout.tex](layout.tex), Pandoc and TeX Live:

```sh
pandoc proof.md -o proof.pdf -H layout.tex --pdf-engine=pdflatex -V geometry:margin=1.15in -V papersize:a4 -V fontsize=12pt -V colorlinks=true -V fontfamily=newtxtext
```

## Credit and reuse

Xinglang Zhang (Independent Researcher) and Zhiqing Cui (HKUST), equal proposers (50% each), including equal supervision and computing resources. OpenAI Codex (gpt-6.3-astra xhigh) assisted with search, derivation, programming, verification and writing.

Text and data: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Code: [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0). The OpenRSI Foundation may archive and redistribute the pinned materials under these terms.
