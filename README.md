# Distribution Theory

A book on the theory of distributions (generalized functions) and its use
in Fourier analysis and partial differential equations, at the level of
the last undergraduate year or the first graduate year.

Distributions make every locally integrable function differentiable as
often as we like, give a precise meaning to the Dirac "function" and to
the derivative of a jump, and are the setting in which the Fourier
transform acts on polynomials, constants and $\delta$ alike. The book
builds the theory from test functions to tempered distributions, with
complete proofs, and applies it to the classical equations of physics
(Laplace, heat, wave, Schrödinger).

The book is written to be read alongside three main sources:

- **Strichartz**, *A Guide to Distribution Theory and Fourier Transforms*
  — the ideas behind the techniques, many examples and applications;
- **Duistermaat & Kolk**, *Distributions: Theory and Applications* — a
  complete, rigorous account at the same level;
- **Bony**, *Cours d'analyse. Théorie des distributions et analyse de
  Fourier* (in French) — a second rigorous account, with the topology and
  Sobolev spaces.

Freely available lecture notes by Golse, Hulin and Warnick, the books
of van Dijk and Zemanian for the Laplace transform, and Aronszajn,
Paulsen & Raghupathi, Rahimi & Recht and Rasmussen & Williams for kernels,
are cited where they are followed. See [`references/`](references/README.md).

**Status: first complete draft.** All eighteen chapters and both
appendices are written, each with exercises and complete solutions. The
draft has not yet been read through by the author; the concordance below
was checked against the sources chapter by chapter.

The PDFs are rebuilt by GitHub Actions on every push to `main`:

- [the book](https://github.com/CL-BZH/distribution-theory/releases/download/latest/Distribution_Theory.pdf)
- [solutions to the exercises](https://github.com/CL-BZH/distribution-theory/releases/download/latest/Distribution_Theory_Solutions.pdf)
- [the Essentials](https://github.com/CL-BZH/distribution-theory/releases/download/latest/Distribution_Theory_Essentials.pdf) (revision volume)

The Essentials (`book/essentials.tex`) are a revision volume: for each
chapter of the book, the definitions, statements, methods, proofs worth
knowing, classic examples, pitfalls and typical exercises, ranked by
stars (0 to 3), without the full proofs. Every box can be read on its
own; its corner gives the number and page of the result in the book. The
two appendices have no Essentials.

## Prerequisites

Lebesgue integration (dominated convergence, Fubini, $L^p$ spaces) and
calculus in several variables. Appendix B lists the results of
integration that are used, with references to the companion book
[Measure Theory](https://github.com/CL-BZH/measure-theory). No functional
analysis is assumed: the little topology that is needed is in Appendix A.

## Contents

**Part I — Distributions**

1. Why Distributions? *(drafted)*
2. Test Functions *(drafted)*
3. Distributions *(drafted)*
4. Derivatives of Distributions *(drafted)*
5. Convergence of Distributions *(drafted)*
6. Operations on Distributions *(drafted)*

**Part II — Support and Convolution**

7. Localisation and Support *(drafted)*
8. Tensor Products and Convolution *(drafted)*
9. Fundamental Solutions *(drafted)*
10. Jump Formulas and Green's Formula *(drafted)*

**Part III — Fourier Analysis**

11. The Fourier Transform of Functions *(drafted)*
12. Tempered Distributions *(drafted)*
13. Compact Support and the Paley–Wiener Theorems *(drafted)*
14. Periodic Distributions and Fourier Series *(drafted)*
15. Solving PDEs with the Fourier Transform *(drafted)*

**Part IV — Further Topics**

16. The Laplace Transform of Distributions *(drafted)*
17. Sobolev Spaces *(drafted)*
18. Kernels, Reproducing Kernel Hilbert Spaces and Bochner's Theorem *(drafted)*

**Appendices**

A. Topological Vector Spaces *(drafted)*
B. The Integration Toolkit *(drafted)*

## Concordance

Where each chapter's material is in the sources: sections or chapters of
Strichartz and of Duistermaat & Kolk, chapters of Bony, and chapters or
sections of the lecture notes of Golse (G), Hulin (H) and Warnick (W), and of
the books of van Dijk (vD) and Zemanian (Z).
A dash means that the source does not treat the topic. The mapping was
made from the tables of contents and then checked against the sources as
each chapter was drafted; the box *In the sources* at the end of each
chapter gives the details.

| Chapter | Strichartz | Duistermaat & Kolk | Bony | Lecture notes, other books |
|---|---|---|---|---|
| 1 Why distributions? | 1.1, 1.3 | 1 | 4 | W Introduction; G 3.1; H 1.A |
| 2 Test functions | 1.1, 6.6 | 2 | 3 | G 1; H 1; W 1 |
| 3 Distributions | 1.1–1.2, 6.4 | 3 | 4 | G 3.2; H 2; W 2.1 |
| 4 Derivatives | 2.1–2.5 | 4 | 5 | G 3.4.1, 3.5.1; H 3.B, 4; W 2.2 |
| 5 Convergence | 6.5 | 5 | 4 | G 3.3; H 3.D; W 2.3 |
| 6 Operations | 2.2–2.3 | 6, 9, 10 | 5 | G 3.4.2–3.4.6, 3.6; H 3.A, 3.C |
| 7 Support | 6.1–6.3 | 7, 8 | 6 | G 4.1; H 3.E, 6.A–6.B; W 2.5 |
| 8 Convolution | 6.2, 6.7 | 11, 15 | 7 | G 4.2–4.4; H 7.A–7.D; W 2.4 |
| 9 Fundamental solutions | 2.5, 5.1 | 12, 13 | 8 | G 7–8; H 6.C, 7.E; W 2.4.1 |
| 10 Jump formulas, Green | — | 12 (Problem 12.4) | 5 (§§5.3–5.4) | G 3.5 and Appendix; H 10–11 |
| 11 Fourier transform of functions | 3.1–3.5, 7.1, 7.5 | 14 | 9 | G 5.1–5.2; H 8.B–8.C, 8.G; W 3.1–3.2 |
| 12 Tempered distributions | 4.1–4.4 | 14 | 9 | G 5.3–5.4; H 8.D–8.F; W 3.3 |
| 13 Paley–Wiener | 7.2 | 18 | 9 (§9.5) | G 5.4; H 8.H; W 3.4; vD 7.9 |
| 14 Periodic distributions | 7.3 | 16, 18 (sampling) | 6 (§6.3), 2 (§2.7) | H 13; W 3.5 |
| 15 PDEs by Fourier | 5.1–5.4 | 17 | 8, 9 | G 9–11; H 9; W 4.2 |
| 16 Laplace transform | — | — | 9 (§9.8) | vD 8; Z 8–9 |
| 17 Sobolev spaces | 8.1–8.3 | 19 | 6 (§6.2), 10 | H 5, 14; W 4.1 |
| 18 Kernels, RKHS, Bochner | 7.4 | — | — | Aronszajn (1950); Paulsen & Raghupathi 1–2, 4, 8, 10; Rahimi & Recht (2007); Rasmussen & Williams 4.2.1 |
| A Topological vector spaces | — | 5, 8 | App. B, C | H 12; W B.1 |
| B Integration toolkit | — | 20 | 1 | W A.2 |

## Repository layout

```
book/
  main.tex            the book
  solutions.tex       the solutions volume (reads numbers from main.aux)
  chapters.tex        one \include per chapter
  chapters/           one file per chapter and appendix
  solutions/          one file of solutions per drafted chapter
  essentials.tex      the Essentials volume (reads numbers from main.aux)
  essentials/         one file of Essentials per chapter
  frontmatter/        preface
  figures/            TikZ fragments
tex/                  packages and visual style shared by all volumes
tools/                scripts (chapter placeholders, data of figures)
references/           the sources, with links and access terms (no PDFs)
STYLE.md              environments, notation and writing conventions
```

## Building

A TeX Live installation with `latexmk` is enough. The solutions and
Essentials volumes read chapter and result numbers from `book/main.aux`,
so the book is built first (the Makefile does it).

```sh
cd book
make                                            # the book -> main.pdf
make chapter CH=chapters/01-why-distributions   # one chapter -> chapter.pdf
make solutions                                  # the book, then solutions.pdf
make essentials                                 # the book, then essentials.pdf
```

## Conventions

Every result that is stated is proved; a definition only defines; after
definitions and proofs, a box says in words what they mean; computations
are written first as an expression, then with numbers; figures stand on
their own. The Fourier transform is
$\hat f(\xi)=\int f(x)\mathrm e^{-\mathrm i x\cdot\xi}\,\mathrm dx$. See
[`STYLE.md`](STYLE.md).

## Related

- [Measure Theory](https://github.com/CL-BZH/measure-theory): the
  integration that this book uses.
- [Advanced Calculus for Machine Learning](https://github.com/CL-BZH/advanced-calculus-for-ml),
  whose short chapter on distributions and weak derivatives this book
  develops in full.

## License

MIT; see [`LICENSE`](LICENSE).
