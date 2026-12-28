# Verifying Late heat crossings on flat tori

**Version 1.0.0 · 27 December 2026**

All commands run in the unzipped folder with Python 3.10 or later (tested with 3.11.9). Use `-I -B` as shown and do not disable assertions: the checks are assertions, and both programs refuse to run under `python -O`.

No proof in the paper uses a computer. The program below rebuilds four of the paper's examples with exact rational arithmetic and checks the finite facts about them that the text asserts.

## 1. Main check (standard library only)

```text
python -I -B replay.py
```

Expected output, in a few seconds:

```text
Verified 7 files
Dimension 8, all 70 half patterns, 36 successive intersections
Dimension 20 verified 221 consecutive strict intersections, all signs and omitted endpoints
Dimension 21 verified 244 consecutive strict intersections, all signs and omitted endpoints
Dimension 30 verified 496 consecutive strict intersections, all signs and omitted endpoints
Guide data agree with the examples in dimensions three and eight
PASS all four examples
```

`replay.py` first compares seven files with the digests in `SHA256.json` (paper.tex, paper.pdf, Late_crossings.html, README.md, VERIFY.md, the checker and itself) and stops on any mismatch. The file `SHA256SUMS` lists every file of the package except itself, in the format read by `sha256sum -c SHA256SUMS`; `SHA256.json` is the shorter list that `replay.py` reads.

It then runs the checker `verify/check_late.py` and requires exactly the four `Dimension` lines above. Finally it checks three things that tie the files together.

- The four counts are those of Theorem 1: h for d = 8 and h + 2d − 29 for d = 20, 21 and 30, where h = d(d + 1)/2.
- The bounds of Theorem 1 in the paper source are the bounds that the interactive guide evaluates.
- The row names, intercepts, rates, signs and meeting points shown by the guide are those of the examples. In dimension three they are the six lines with intercepts 2ε, 3ε, 4ε, 5ε, 6ε, 8ε and the rates of formula (13) at ε = 1/1000, meeting at u = 1, …, 5. In dimension eight they are the 37 lines and the 36 intersections of the checker, with the same signs. The comparison is to twelve significant digits. The other numbers that the guide uses for its drawing and its captions (plotted positions, rate gaps and coefficients) are not compared by this program.

The checker can also be run alone. It prints the four `Dimension` lines:

```text
python -I -B verify/check_late.py
```

## 2. What the checker does

All numbers are Python fractions, so every comparison is exact. A *row* has an intercept, a rate and a leading sign, as in the paper; the row is the line u ↦ intercept + u × rate.

**Dimension 8** (Section 9, pages 27 to 29), with δ = 10⁻⁸ and η = 10⁻⁵.

- It lists the 70 balanced sign patterns, sorts them into the eight groups, and computes the rate of every pattern from the quadratic form on page 28. In each group the selected pattern has strictly the least rate.
- It bounds the perturbation of the form: four times the largest change of a coefficient D, plus 2δ times the sum of the powers 3, 9, …, 3⁸, is less than 1/100.
- It builds the 37 listed rows: the eight selected half-integral rows, the 28 roots and the axis. Intercepts follow page 28. Leading signs follow the formulas on page 29, with the free signs chosen as described there.
- Along the list the intercepts increase strictly, the rates decrease strictly and the signs alternate. The 36 successive intersections increase strictly. The first seven lie between 1 and 2, the eighth between 2 and 4, and the ninth beyond 4.

**Dimensions 20, 21 and 30** (Sections 10 to 13, pages 30 to 43), with δ = 10⁻⁷, ε = 10^(−5d−30) and ρ = ε³.

- Pages 33 and 34: among the sign patterns on K with four negative entries, exactly the four of the table give equal signs to the two members of every omitted pair, and no pattern with five negative entries does. The table's entries 49, 49, 185, 89 are recomputed. The tie between the first two patterns is solved exactly; the other two then exceed the common value by more than 3/100. On the first end the best pattern has negative set {1, 2, 3, 10} and wins by more than 1/2.
- Pages 34 to 36: the convex function H is built from the cuts as described. The second line of (17) then holds at every prescribed position with the prescribed pattern (each position is checked when its cut is placed; later cuts lie beyond it), B(ξ₁₀) is positive, and A(r) − r² + M₀r takes a single value at all the arguments r_j and at the two cut offsets, with M₀ > 30.
- Page 36: the printed rates (19) of the mixed row and of the rows A_j and B_i equal the quadratic form evaluated directly on those vectors. At each B_i the prescribed pattern is the unique minimum.
- Pages 40 to 42: the column signs T′_j = (−1)^(N−j) for j ≥ 11 and the table of T′_j on page 41 are used as printed. The row signs S_i are chosen in order as the text prescribes. The signs then alternate along the central roots, along the internal list of I in increasing argument and along the internal list of K. Every intercept and product sign of the final list is read from the two phases directly.
- Pages 37 and 43: the complete list is formed in the printed order: the mixed row, the rows A_j, the rows B_i, the central roots, the roots in I and the roots in K. Intercepts increase strictly, rates decrease strictly, signs alternate, and the successive intersections increase strictly. Their number is h + 2d − 29. The first is larger than 1/2 and the last smaller than 162/δ.
- Page 39: each omitted row named in the text lies strictly above the list at every intersection. These are the roots (1,10) and (8,N), the six omitted pairs in K, the row A_N, and the rows B₈ and B₁₀ with each of the four patterns.

## 3. What the programs do not check

- **Other rows.** The lattices have infinitely many rows. The checker tests the listed rows and the omitted rows named above. That every other row lies above the list at the intersections is proved in the text (pages 28, 29, 32 and 39) from the gap between the shortest rows and the rest.
- **Condition (2).** The examples are printed with convenient parameters at which some rates coincide, so (2) fails there. All the checked inequalities are strict, so they persist on an open set of metrics, and (2) holds on that set outside a locally finite union of hyperplanes. The paper makes this final perturbation on pages 26, 29 and 43. The program checks the printed parameters only.
- **From lines to zeros.** Lemma 10 (page 24) turns an alternating list on the lower envelope into simple zeros of the difference of the two heat profiles. This step is analytic and is not computed.
- **The upper bounds.** Part I of the paper (pages 4 to 23) is proved by hand. No program in this package concerns it.
- **The guide.** The interactive guide is an illustration with rounded numbers.

## 4. Rebuilding the PDF

The PDF was built from `paper.tex` with Tectonic 0.17.0 (standard LaTeX packages only). Rebuilding is optional; a different TeX installation may give a PDF with different bytes but the same content.

## 5. Reproduction and internal review

On the files of this version the main check passed on Windows (Python 3.11.9) and on Linux under WSL (Python 3.12.16). A member other than the builder reproduced every command from a clean copy.

The review was internal and AI-assisted. Every part was refereed in draft 0.1. Part I was then refereed a second time, by other readers, in the edited text.

- Part I (the upper bounds) was derived by hand by one internal reader in the draft. That reader also confirmed the finite arguments of Sections 5 and 6 by exhaustive search with a separate program. Two further readers, who had not seen that report, then worked through the edited text by hand: one read Sections 2 to 5, the other Sections 6 and 7. The corrected count on page 23 was confirmed by three other readers.
- Parts II and III (the examples) were derived by hand by two internal readers. Each also wrote a separate exact program that shares no code with `check_late.py`. In dimensions 20, 21 and 30 these programs enumerate every row of squared length below 11/2 (158,015, 170,630 and 354,230 rows) and exclude the longer rows by comparing norms. They find that the lower envelope is the printed list in the printed order, with 221, 244 and 496 intersections. In dimension eight one of the two programs enumerates, at each of the 36 intersections, every row whose rate is small enough to compete, and finds none on or below the list.
- One of these programs also tested condition (2). It fails at the printed parameters and holds after a small generic perturbation, under which every check still passes. This is the situation described in Section 3 above.

One correction was found in review. For dimensions 8 to 13 the draft stated the upper bound h + d − 1, and its proof gives h + d. This version states h + 2d − min(d, 14), which is h + d in that range (Theorem 1 and page 23). No other result changed.

This version also differs from the draft by the edition marks and by an author's pass for readability: terms are defined at first use, page 3 gives a plan of the upper bounds, several steps are worded more fully, and a final section describes the program and gives the references. A second reader checked every changed sentence that belongs to a statement or a proof. There is no independent human referee report.
