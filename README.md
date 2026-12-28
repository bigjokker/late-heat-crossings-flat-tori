# Late heat crossings on flat tori

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25701132.svg)](https://doi.org/10.5281/zenodo.25701132)

**bigjokker · Version 1.0.0 · 27 December 2026**

[Read the paper](paper.pdf) · [Verify](VERIFY.md) · [Interactive guide](Late_crossings.html) · [TeX source](paper.tex) · [Licenses](LICENSE.md)

The heat kernel on a known flat torus depends on the displacement between its two arguments. Two different displacements give two functions of time, and at large times these can still agree at isolated moments. How many such agreements are possible, counted with multiplicity, when the displacements may depend on how late one starts looking and the gaps between the moments are arbitrary? One more reading than this number recovers the displacement up to sign from every sufficiently late list of times.

Put h = d(d + 1)/2 for a torus of dimension d. Under a finite condition on the short frequencies of the torus, the paper shows that the worst count is exactly h − 1 in dimensions 1 to 7, so that h late readings suffice there. From dimension 8 on, h readings can fail arbitrarily late, and the worst count is at most h + 2d − min(d, 14). For d ≥ 20 it is at least h + 2d − 29, so that the two bounds differ by 15.

## Open first

- [Paper](paper.pdf): 44 pages. Theorem 1 is on page 2. Page 3 says what a reading is and gives a plan of the upper bounds. The constructions start on page 24 and can be read first.
- [Interactive guide](Late_crossings.html): one local HTML file; open it in a recent browser with JavaScript enabled. It makes no network requests. It draws the examples in dimensions 3 and 8 as lower envelopes of lines, steps through their crossings, and shows the bounds of Theorem 1 for each dimension up to 80. The plotted numbers are rounded.

## A check by hand

The example in dimension three (pages 25 and 26 of the paper) has six rows, one for each pair of opposite roots of the lattice. For d = 3 the formulas at the top of page 26 give a = (ε, 4ε, 7ε) and b′ = (3ε, 2ε, ε), so the six intercepts a_i + b′_j with i ≤ j are, in the order of the list, 2ε, 3ε, 4ε, 5ε, 6ε and 8ε. Formula (13) with u_l = l then gives the rates

2, 2 − ε, 2 − 3ε/2, 2 − 11ε/6, 2 − 25ε/12, 2 − 149ε/60.

Each row is a line: intercept plus u times rate. Consecutive lines meet at u = 1, 2, 3, 4 and 5. For example the first two meet where 2ε + 2u = 3ε + (2 − ε)u, that is at u = 1, and the last two where 6ε + (2 − 25ε/12)u = 8ε + (2 − 149ε/60)u, that is at u = 2ε/(2ε/5) = 5. The signs of the six rows alternate, so the difference of the two heat profiles changes sign five times: h − 1 = 5 crossings for d = 3. The guide draws these six lines with ε = 1/1000.

## Verify

In the unzipped folder, with Python 3.10 or later and assertions enabled:

```text
python -I -B replay.py
```

It needs only the standard library, takes a few seconds, and ends with `PASS all four examples`. The [verification guide](VERIFY.md) gives the expected output, what the program checks and what it does not.

## Scope

The counting theorem assumes condition (2) of the paper: finitely many short frequencies of the torus are distinct. The condition holds off a locally finite union of hyperplanes in the space of metrics, and the paper makes no statement where it fails. From dimension 8 on the exact worst count is open; in dimension 8 it lies between 36 and 44. Each lower bound is attained on a nonempty open set of metrics, not on every metric. The time after which the count applies depends on the torus, and the paper gives no estimate of it. The results are about exact readings; they give no tolerance for noisy data.

The theorems are proved in the paper by arguments that can be read without software. The program rebuilds four of the examples in exact rational arithmetic, in dimensions 8, 20, 21 and 30, and checks the order, signs and intersections of their listed rows. It does not enumerate the remaining rows of the lattices and does not test condition (2); those steps rest on the estimates in the paper. It does not concern the upper bounds. Please cite the title, author and version in [CITATION.cff](CITATION.cff).

The PDF has no structure tags, which may affect screen readers. The TeX source [paper.tex](paper.tex) and these Markdown guides are plain text.

The author used AI assistance in research, proof development, programming, writing and testing. Review was internal and AI-assisted. There is no independent human referee report. The programs are under the MIT License and the paper, TeX source, guide, documentation and metadata under CC BY 4.0 ([LICENSE.md](LICENSE.md)).
