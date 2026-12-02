"""Write the placeholder files of the chapters that are not drafted yet.

Each placeholder has the chapter title, its label, a subtitle, the planned
contents and the matching parts of the sources.  A placeholder is only
written if the file does not exist, so drafted chapters are never
overwritten.  Run from the repository root:  python3 tools/make_placeholders.py

The section numbers of the sources are a first mapping, made from their
tables of contents; they are checked when the chapter is drafted.
"""
import textwrap
from pathlib import Path

# (key, slug, title, subtitle, planned contents,
#  Strichartz, Duistermaat & Kolk, Bony, lecture notes)
# Strichartz and Duistermaat & Kolk: sections or chapters; Bony: chapters;
# other sources: lecture notes of Golse (G), Hulin (H), Warnick (W), by
# chapter or section, and other books named in full.
CHAPTERS = [
    ("02", "test-functions", "Test Functions",
     "Smooth functions with compact support, and how to make them",
     ["multi-index notation; Leibniz's formula; Taylor's formula with "
      "integral remainder",
      "the function $\\e^{-1/x}$; bump functions on balls; "
      "$\\Cc^\\infty(\\Omega)$ is not $\\{0\\}$",
      "convolution of functions; differentiation under the integral "
      "sign; mollifiers $\\rho_\\eps$ and their limits",
      "cut-off functions equal to $1$ near a compact set; "
      "smooth partitions of unity",
      "density of $\\Cc^\\infty(\\Omega)$ in $\\Cc(\\Omega)$ and in "
      "$L^p(\\Omega)$, $1\\le p<\\infty$",
      "convergence of sequences in $\\Dsp(\\Omega)$, and why the "
      "supports must stay in one compact set",
      "the du~Bois-Reymond lemma: a locally integrable function that "
      "integrates to zero against every test function vanishes almost "
      "everywhere"],
     "1.1, 6.6", "2", "3", "G 1; H 1; W 1"),
    ("03", "distributions", "Distributions",
     "Continuous linear functionals on test functions",
     ["definition by the seminorm estimate on each compact set; "
      "equivalence with sequential continuity",
      "the order of a distribution; an example of infinite order",
      "locally integrable functions as distributions; the map "
      "$\\Lloc\\to\\Dpr$ is injective",
      "the Dirac distribution $\\delta_a$; why it is not a function",
      "Radon measures; positive distributions are measures (the "
      "Riesz--Markov theorem quoted)",
      "the principal value $\\pv\\frac1x$; Hadamard finite parts "
      "$\\fp\\, x_+^{\\lambda}$",
      "complex-valued distributions; the bilinear pairing "
      "$\\pair{T}{\\varphi}$"],
     "1.1--1.2, 6.4", "3", "4", "G 3.2; H 2; W 2.1"),
    ("04", "derivatives", "Derivatives of Distributions",
     "Integration by parts as a definition",
     ["definition $\\pair{\\partial^\\alpha T}{\\varphi}="
      "(-1)^{|\\alpha|}\\pair{T}{\\partial^\\alpha\\varphi}$; "
      "consistency with classical derivatives",
      "$\\Heav'=\\delta$; $(\\ln|x|)'=\\pv\\frac1x$; derivatives of "
      "$\\delta$",
      "the jump formula in dimension one; piecewise $C^1$ functions",
      "primitives: $T'=0$ implies $T$ constant; every distribution on "
      "an interval has a primitive",
      "weak derivatives and the distributional derivative; the Cantor "
      "function, whose derivative is a singular measure",
      "partial derivatives in $\\R^n$; $\\partial_j T=0$ for all $j$ "
      "on a connected open set",
      "first distributional solutions of differential equations"],
     "2.1--2.5", "4", "5", "G 3.4.1, 3.5.1; H 3.B, 4; W 2.2"),
    ("05", "convergence", "Convergence of Distributions",
     "Limits that functions cannot have",
     ["convergence in $\\Dpr(\\Omega)$: pointwise on test functions",
      "approximations of the identity converge to $\\delta$; the "
      "heat kernel and the Poisson kernel as examples",
      "differentiation is continuous: limits of derivatives",
      "series of distributions; the Dirac comb "
      "$\\sum_k\\delta_{2\\pi k}$",
      "the Sokhotski--Plemelj formula "
      "$\\frac{1}{x\\pm\\iu 0}=\\pv\\frac1x\\mp\\iu\\pi\\delta$",
      "the Banach--Steinhaus theorem for $\\Dpr$: a pointwise limit of "
      "distributions is a distribution (proof via Baire in "
      "\\cref{ch:tvs})"],
     "6.5", "5", "4", "G 3.3; H 3.D; W 2.3"),
    ("06", "operations", "Operations on Distributions",
     "What can be done with a distribution, and what cannot",
     ["the general rule: transpose an operation on test functions",
      "multiplication by a smooth function; Leibniz's formula",
      "division: solving $xT=0$, $xT=1$ and $xT=S$ on $\\R$",
      "translations, dilations, linear changes of variables; even, "
      "odd and homogeneous distributions",
      "pull-back by a diffeomorphism; $\\delta(g(x))$ for a function "
      "with simple zeros",
      "invariant distributions: under translations, under rotations",
      "why there is no product of distributions extending the product "
      "of functions (Schwartz's impossibility result)"],
     "2.2--2.3", "6, 9, 10", "5", "G 3.4.2--3.4.6, 3.6; H 3.A, 3.C"),
    ("07", "support", "Localisation and Support",
     "Where a distribution lives",
     ["restriction to an open subset; gluing local pieces with a "
      "partition of unity",
      "the support of a distribution; $\\pair{T}{\\varphi}=0$ when the "
      "supports are disjoint",
      "the singular support",
      "compactly supported distributions are the continuous linear "
      "functionals on $C^\\infty(\\Omega)$: the space $\\Epr(\\Omega)$",
      "a compactly supported distribution has finite order",
      "distributions supported at a point are finite combinations of "
      "derivatives of $\\delta$"],
     "6.1--6.3", "7, 8", "6", "G 4.1; H 3.E, 6.A--6.B; W 2.5"),
    ("08", "convolution", "Tensor Products and Convolution",
     "Smoothing, translation-invariant operators and the structure of "
     "distributions",
     ["differentiating and integrating under the bracket",
      "the tensor product $S\\otimes T$; Fubini for distributions",
      "convolution of a distribution with a test function: a smooth "
      "function",
      "regularisation: $\\Dsp(\\Omega)$ is dense in $\\Dpr(\\Omega)$",
      "convolution $\\Dpr*\\Epr$; supports; derivatives; associativity",
      "convolution of distributions supported in a half-line: the "
      "algebra $\\Dpr_+$",
      "translation-invariant continuous operators are convolutions",
      "local structure: a distribution is locally a derivative of a "
      "continuous function; the Schwartz kernel theorem (statement)"],
     "6.2, 6.7", "11, 15", "7", "G 4.2--4.4; H 7.A--7.D; W 2.4"),
    ("09", "fundamental-solutions", "Fundamental Solutions",
     "Solving $P(\\partial)u=f$ by convolution with $E$, where "
     "$P(\\partial)E=\\delta$",
     ["fundamental solutions and why they solve $P(\\partial)u=f$",
      "ordinary differential operators with constant coefficients",
      "the Laplacian in $\\R^n$: $\\frac{1}{2\\pi}\\ln|x|$ and "
      "$c_n|x|^{2-n}$",
      "the heat operator and the Gaussian kernel",
      "the wave operator in dimension one; the Cauchy--Riemann "
      "operator $\\partial_{\\bar z}$ and $\\frac{1}{\\pi z}$",
      "hypoellipticity; Weyl's lemma: harmonic distributions are "
      "smooth functions",
      "the singular support of a convolution"],
     "2.5, 5.1", "12, 13", "8", "G 7--8; H 6.C, 7.E; W 2.4.1"),
    ("10", "jump-green", "Jump Formulas and Green's Formula",
     "Distributions carried by surfaces",
     ["regular open sets, the outward unit normal, surface measure",
      "the Gauss--Green (divergence) theorem",
      "the jump formula in $\\R^n$: derivative of a function that is "
      "smooth on both sides of a surface",
      "single and double layers",
      "Green's representation formula for the Laplacian",
      "applications: the Rankine--Hugoniot condition for shocks; the "
      "wave equation in dimension three"],
     "(to check)", "(to check)", "(to check)", "G 3.5; H 10--11"),
    ("11", "fourier-schwartz", "The Fourier Transform of Functions",
     "From $L^1$ to the Schwartz space and to $L^2$",
     ["the Fourier transform on $L^1(\\R^n)$; the Riemann--Lebesgue "
      "lemma",
      "the Schwartz space $\\Ssp(\\R^n)$ and its seminorms; "
      "$\\Four$ maps $\\Ssp$ to $\\Ssp$",
      "derivatives become multiplications; the Gaussian",
      "the inversion formula on $\\Ssp$ and on $L^1$",
      "Plancherel's theorem and the Fourier transform on "
      "$L^2(\\R^n)$",
      "conventions: $\\e^{-\\iu x\\cdot\\xi}$ versus "
      "$\\e^{-2\\pi\\iu x\\cdot\\xi}$, and how to convert",
      "the Heisenberg uncertainty principle"],
     "3.1--3.5, 7.1, 7.5", "14", "9",
     "G 5.1--5.2; H 8.B--8.C, 8.G; W 3.1--3.2"),
    ("12", "tempered", "Tempered Distributions",
     "The space on which the Fourier transform acts on everything",
     ["$\\Spr(\\R^n)$: definition, examples, non-examples "
      "($\\e^{x}$)",
      "polynomially bounded functions, $L^p$ functions and finite "
      "measures are tempered",
      "the Fourier transform on $\\Spr$; inversion",
      "transforms of $\\delta$, $1$, polynomials, "
      "$\\Heav$, $\\sgn$, $\\pv\\frac1x$, $|x|^{\\lambda}$",
      "the convolution theorem $\\Four(S*T)=\\Four S\\,\\Four T$ for "
      "$S\\in\\Spr$, $T\\in\\Epr$",
      "structure: a tempered distribution is a derivative of a "
      "polynomially bounded continuous function"],
     "4.1--4.4", "14", "9", "G 5.3--5.4; H 8.D--8.F; W 3.3"),
    ("13", "paley-wiener", "Compact Support and the Paley--Wiener "
     "Theorems", "Fourier transforms that extend to entire functions",
     ["the Fourier--Laplace transform of a compactly supported "
      "distribution is an entire function",
      "the Paley--Wiener theorem for test functions",
      "the Paley--Wiener--Schwartz theorem for $\\Epr(\\R^n)$",
      "band-limited functions"],
     "7.2", "18", "9", "H 8.H; W 3.4"),
    ("14", "periodic", "Periodic Distributions and Fourier Series",
     "Fourier series that always converge",
     ["periodic distributions; Fourier coefficients",
      "a distribution is periodic exactly when it is a Fourier series "
      "with polynomially bounded coefficients",
      "Fourier series of the Dirac comb; the Poisson summation formula",
      "the Shannon sampling theorem and aliasing",
      "the heat equation on the circle"],
     "7.3", "16", "(to check)", "H 13; W 3.5"),
    ("15", "pde-fourier", "Solving PDEs with the Fourier Transform",
     "The classical equations of mathematical physics",
     ["the Laplace and Poisson equations; the Helmholtz equation",
      "the heat equation on $\\R^n$; the heat kernel; smoothing",
      "the wave equation in dimensions one, two and three; finite "
      "speed of propagation; Huygens' principle",
      "the Schr\\\"odinger equation",
      "fundamental solutions by Fourier transform; elliptic "
      "regularity for constant coefficients"],
     "5.1--5.4", "17", "8, 9", "G 8--11; H 9; W 4.2"),
    ("16", "laplace", "The Laplace Transform of Distributions",
     "Operational calculus on the half-line",
     ["the Laplace transform of functions; abscissa of convergence",
      "Laplace-transformable distributions supported in "
      "$[0,\\infty)$",
      "the transform of a convolution; inversion",
      "solving ordinary differential equations with initial "
      "conditions; Duhamel's principle",
      "convolution equations and Volterra integral equations"],
     "---", "---", "---",
     "van Dijk 8; Zemanian 8--9; W 3.4"),
    ("17", "sobolev", "Sobolev Spaces",
     "Measuring smoothness with integrals",
     ["the spaces $W^{k,p}(\\Omega)$ and $H^1(I)$ on an interval",
      "$H^1_0(I)$ and the Dirichlet problem in dimension one",
      "the spaces $H^s(\\R^n)$ via the Fourier transform",
      "the Sobolev embedding $H^s\\subset C^k$ for $s>k+n/2$",
      "elliptic regularity in Sobolev spaces"],
     "8.1--8.3", "19", "10", "H 5, 14; W 4.1"),
    ("18", "positive-definite", "Kernels, Reproducing Kernel Hilbert "
     "Spaces and Bochner's Theorem",
     "Positive definite kernels, the Hilbert spaces they define, and "
     "their Fourier transforms",
     ["what a kernel method needs: a similarity $k(x,y)$ that is an inner "
      "product $\\langle\\Phi(x),\\Phi(y)\\rangle$ of features",
      "Hilbert spaces recalled, with proofs: inner product, "
      "Cauchy--Schwarz, completeness, orthogonal projection, the Riesz "
      "representation theorem",
      "positive definite kernels on a set $X$: every Gram matrix "
      "$[k(x_i,x_j)]$ is positive semidefinite; the linear, polynomial, "
      "Gaussian and Laplace kernels, and how to check each one",
      "reproducing kernel Hilbert spaces (RKHS): Hilbert spaces of "
      "functions in which every evaluation $f\\mapsto f(x)$ is "
      "continuous; the kernel $k_x$ given by the Riesz theorem; the "
      "reproducing property $f(x)=\\langle f,k_x\\rangle$",
      "why $L^2(\\R)$ is not an RKHS: evaluation at a point is not "
      "continuous, which is the statement that $\\delta$ is not a "
      "function (\\cref{why-distributions:prop:no-dirac})",
      "the Moore--Aronszajn theorem, with every step of the construction "
      "written out: from a positive definite kernel to its RKHS",
      "a complete worked example: $H^1(\\R)$ with "
      "$\\langle u,v\\rangle=\\int(u'\\bar v'+u\\bar v)$ has kernel "
      "$\\frac12\\e^{-\\abs{x-y}}$, the solution of $-E''+E=\\delta$ "
      "of \\cref{why-distributions:exr:helmholtz}",
      "the Sobolev spaces $H^s(\\R^n)$, $s>n/2$, are RKHS; their "
      "kernels, computed by the Fourier transform, are the Mat\\'ern "
      "kernels",
      "positive definite functions; Bochner's theorem, with proof; the "
      "Gaussian kernel and its Gaussian spectral measure; "
      "characteristic functions of probability measures",
      "the representer theorem; kernel ridge regression, with a small "
      "example computed with numbers",
      "random Fourier features: approximating a translation-invariant "
      "kernel by sampling its spectral measure, with an error estimate"],
     "7.4", "---", "---",
     "Aronszajn (1950); Paulsen \\& Raghupathi, Ch.~1--2; "
     "Rahimi \\& Recht (2007)"),
]

APPENDICES = [
    ("A", "tvs", "Topological Vector Spaces",
     "The topology behind test functions and distributions",
     ["seminorms and locally convex spaces",
      "Fr\\'echet spaces: $C^\\infty(\\Omega)$, $\\Dsp_K(\\Omega)$, "
      "$\\Ssp(\\R^n)$",
      "the inductive limit topology of $\\Dsp(\\Omega)$; why it is not "
      "metrizable, and why sequences suffice for distributions",
      "Baire's theorem and the Banach--Steinhaus theorem"],
     "---", "(scattered)", "2", "H 12; W B"),
    ("B", "integration", "The Integration Toolkit",
     "Results of measure theory used in the book",
     ["dominated convergence; continuity and differentiation of "
      "integrals depending on a parameter",
      "Fubini--Tonelli; change of variables",
      "the Gaussian integral $\\int_{\\R}\\e^{-ax^2}\\dd x="
      "\\sqrt{\\pi/a}$ for $a>0$, with proof (Fubini and polar "
      "coordinates)",
      "$L^p$ spaces, H\\\"older and Minkowski; density of continuous "
      "functions",
      "the Riesz--Markov representation theorem (statement)",
      "references to the companion book \\emph{Measure Theory}"],
     "---", "20", "1", "W A.2"),
]

TEMPLATE = r"""% {kind} {key}: {title} -- not written yet
\chapter{{{title}}}
\label{{ch:{slug}}}
\chaptersubtitle{{{subtitle}}}

\begin{{chapterplan}}
\begin{{itemize}}
{items}
\end{{itemize}}
\end{{chapterplan}}

\begin{{sources}}
\begin{{tabular}}{{@{{}}ll@{{}}}}
Strichartz & {s} \\
Duistermaat \& Kolk & {dk} \\
Bony & {b} \\
Other sources & {n}
\end{{tabular}}
\end{{sources}}
"""


def main() -> None:
    root = Path(__file__).resolve().parent.parent / "book" / "chapters"
    for kind, table in (("Chapter", CHAPTERS), ("Appendix", APPENDICES)):
        for key, slug, title, subtitle, items, s, dk, b, n in table:
            path = root / f"{key}-{slug}.tex"
            if path.exists():
                continue
            body = "\n".join(textwrap.fill(f"\\item {it}", width=78,
                                           initial_indent="  ",
                                           subsequent_indent="        ",
                                           break_on_hyphens=False,
                                           break_long_words=False)
                             for it in items)
            path.write_text(TEMPLATE.format(
                kind=kind, key=key, title=title, slug=slug,
                subtitle=subtitle, items=body, s=s, dk=dk, b=b, n=n))
            print("wrote", path.name)


if __name__ == "__main__":
    main()
