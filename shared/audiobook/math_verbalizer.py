#!/usr/bin/env python3
"""Unified deterministic LaTeX-to-spoken-English math verbalizer for the Philosophy of Mathematics Tetralogy."""

import json
import re
from typing import Dict, List


def _norm_ws(s: str) -> str:
    return re.sub(r"\s+", " ", s.strip())


# Exact idiomatic translations for key display equations across Volumes I–III
DISPLAY_EXACT: Dict[str, str] = {
    # Volume I (Conjecture)
    r"\operatorname{Li}(x) = \int_{2}^{x} \frac{dt}{\ln t},": (
        "L i of x equals the integral from 2 to x of d t over the natural log of t,"
    ),
    r"y^{2} = x^{3} + Ax + B": "y squared equals x cubed plus A x plus B",
    r"\zeta(s) = \sum_{n=1}^{\infty} \frac{1}{n^{s}} = \prod_{p} \left(1 - p^{-s}\right)^{-1},": (
        "zeta of s equals the sum from n equals 1 to infinity of 1 over n to the s, "
        "which equals the product over primes p of open parenthesis 1 minus p to the minus s "
        "close parenthesis to the minus 1,"
    ),
    r"V - E + F = 2": "V minus E plus F equals two.",
    # Volume II (Theory Building)
    r"(f * g)(x, y) = \sum_{x \le z \le y} f(x, z)\, g(z, y)": (
        "f convolved with g, evaluated at x comma y, equals the sum over all z between x and y "
        "of f of x comma z, times g of z comma y."
    ),
    r"\frac{dz}{dx} = \frac{dz}{dy} \cdot \frac{dy}{dx}": (
        "d z over d x equals d z over d y times d y over d x."
    ),
    r"(f * \zeta)(x, y) = \sum_{x \le z \le y} f(x, z) \cdot 1 = \sum_{x \le z \le y} f(x, z)": (
        "f convolved with zeta, evaluated at x comma y, equals the sum over all z between x and y "
        "of f of x comma z times one, which equals the sum over all z between x and y of f of x comma z."
    ),
    r"g = f * \zeta": "g equals f convolved with zeta.",
    r"g * \mu = (f * \zeta) * \mu = f * (\zeta * \mu) = f * \delta = f": (
        "g convolved with mu equals open parenthesis f convolved with zeta close parenthesis convolved with mu, "
        "which equals f convolved with open parenthesis zeta convolved with mu close parenthesis, "
        "which equals f convolved with delta, which equals f."
    ),
    r"v_1 = \begin{pmatrix} 1 \\ 0 \\ 0 \end{pmatrix}, \qquad v_2 = \begin{pmatrix} 0 \\ 1 \\ 0 \end{pmatrix}, \qquad v_3 = \begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}, \\[4pt] v_4 = \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}, \qquad v_5 = \begin{pmatrix} 1 \\ 0 \\ 1 \end{pmatrix}, \qquad v_6 = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix}.": (
        "v one equals the column vector one, zero, zero; "
        "v two equals zero, one, zero; "
        "v three equals one, one, zero; "
        "v four equals zero, zero, one; "
        "v five equals one, zero, one; "
        "and v six equals zero, zero, zero."
    ),
    r"r(A \cup B) + r(A \cap B) \le r(A) + r(B)": (
        "the rank of A union B, plus the rank of A intersect B, is at most the rank of A plus the rank of B."
    ),
    r"L\bigl((z + 1)^m - z^m\bigr) = 0 \quad (m \ge 2), \\ B_n(x) = L\bigl((z + x)^n\bigr)": (
        "L applied to open parenthesis z plus one to the m, minus z to the m close parenthesis equals zero "
        "for m at least two; and B sub n of x equals L applied to open parenthesis z plus x to the n close parenthesis."
    ),
    r"f(\theta) = \sum_{n = -\infty}^{\infty} \hat{f}(n)\, e^{i n \theta}, \\ \text{with } \|f\|_W = \sum_{n = -\infty}^{\infty} \lvert \hat{f}(n) \rvert < \infty": (
        "f of theta equals the sum from n equals minus infinity to infinity of f-hat of n times e to the i n theta, "
        "with the Wiener norm of f equal to the sum from n equals minus infinity to infinity of the absolute value of f-hat of n, which is finite."
    ),
    r"\frac{\{P\}\; C \;\{Q\}}{\{P * R\}\; C \;\{Q * R\}}": (
        "from the triple precondition P, command C, postcondition Q, "
        "infer precondition P star R, command C, postcondition Q star R."
    ),
    r"\partial_1 \circ \partial_2 = 0": "partial-one composed with partial-two equals zero.",
    r"V - E + F \;=\; \beta_0 - \beta_1 + \beta_2": (
        "V minus E plus F equals beta-zero minus beta-one plus beta-two."
    ),
    r"\sin(x) - \frac{\sin(2x)}{2} + \frac{\sin(3x)}{3} - \frac{\sin(4x)}{4} + \dots": (
        "sine of x, minus sine of two x over two, plus sine of three x over three, "
        "minus sine of four x over four, and so on."
    ),
    r"\pi_0(F \cdot G) \;\not\cong\; \pi_0(F) \cdot \pi_0(G)": (
        "pi-zero of F times G is not isomorphic to pi-zero of F times pi-zero of G."
    ),
    r"\pi_0(F \circ G) \;\not\cong\; \pi_0(F) \circ \pi_0(G)": (
        "pi-zero of F composed with G is not isomorphic to pi-zero of F composed with pi-zero of G."
    ),
    r"(a, b) \sim (c, d) \quad\Longleftrightarrow\quad \text{there exists } k \text{ such that } \\ a + d + k = b + c + k": (
        "the pair a comma b is equivalent to c comma d if and only if there exists k such that a plus d plus k equals b plus c plus k."
    ),
    r"Q \;=\; P \oplus P \oplus P \oplus P \oplus \cdots": (
        "Q equals P direct sum P direct sum P direct sum P, continuing infinitely."
    ),
    r"P \oplus Q &= P \oplus (P \oplus P \oplus P \oplus \cdots) \\ &\cong P \oplus P \oplus P \oplus \cdots = Q": (
        "P direct sum Q equals P direct sum the infinite direct sum of copies of P, "
        "which is isomorphic to the infinite direct sum of copies of P, which equals Q."
    ),
    r"R \in R \quad \Longleftrightarrow \quad R \notin R": (
        "R is a member of R if and only if R is not a member of R."
    ),
    r"\pi : X \longrightarrow \operatorname{Spec}(\mathbb{Z})": "pi, a morphism from X to Spec Z.",
    r"\pi : \mathbf{TB} \twoheadrightarrow \mathsf{Doc}": "pi from T-B onto Doc.",
    r"\mathbb{T} = \bigl(\mathcal{L},\; \Sigma,\; \Gamma_0 \sqcup \Gamma_1 \sqcup \Gamma_2,\; \mathcal{G}_{\text{gate}}, \\ \mathcal{K}_{\text{atlas}},\; \mathcal{A}_{\text{proc}},\; \mathcal{M}_+ \sqcup \mathcal{M}_-\bigr)": (
        "a theory T equals the seven-tuple: ambient logic script L, typed signature Sigma, "
        "stratified laws Gamma-zero disjoint-union Gamma-one disjoint-union Gamma-two, "
        "well-definedness gates G-gate, cryptomorphic atlas K-atlas, native procedures A-proc, "
        "and polar witness gallery M-plus disjoint-union M-minus."
    ),
    r"\kappa_{\text{ess}}(\mathbb{T}) \;=\; \lvert \mathcal{K}_{\text{atlas}} / \sim_{\Gamma_0} \rvert": (
        "kappa-essential of T equals the size of K-atlas modulo Gamma-zero equivalence,"
    ),
    r"\Theta : \pi_0(F \circ G) \;\Longrightarrow\; \pi_0(F) \circ_{\text{quot}} \pi_0(G), \\ \operatorname{Obstruction}(\Theta) \propto \bigl\{\lvert\operatorname{Aut}(x)\rvert\bigr\}": (
        "Theta maps pi-zero of F composed with G to pi-zero of F quotient-composed with pi-zero of G, "
        "whose obstruction scales with the automorphism group sizes of x."
    ),
    r"\mathbb{T}_{\text{Div}} \xrightarrow{\;\mathsf{AntiUnify}_{\text{spec}}\text{ (Ward, 87~BM)}\;} \mathbb{T}_{\text{Lattice}} \\[4pt] \mathbb{T}_{\text{Lattice}} \xrightarrow{\;\substack{\mathsf{Reify}(\zeta, \mu) \circ \mathsf{Construct}_{|[x,y]|<\infty} \circ \mathsf{Prune} \\ \text{(Rota, 62~BM)}}\;} \mathbb{T}_{\text{IncAlg}} \\[4pt] \mathbb{T}_{\text{IncAlg}} \xrightarrow{\;\mathsf{Dualize}\text{ (Joni--Rota, 47~BM)}\;} \mathbb{T}_{\text{Bialg}} \\[4pt] \mathbb{T}_{\text{Prefabs}} \xrightarrow{\;\substack{\mathsf{Categorify}(\mathbb{B} \to \mathsf{FinSet})\text{ resolving }\Theta \\ \text{(Joyal, 45~BM)}}\;} \mathbb{T}_{\text{Species}} \\[4pt] \mathsf{Blend}_{3/2}(\mathbb{T}_{\text{Matroid}}, \mathbb{T}_{\text{ProjHodge}}) \xrightarrow[\text{11~BM, via }\mathbb{T}_{\text{IncAlg}}]{\text{Adiprasito--Huh--Katz}} \text{Log-Concavity} \in \Gamma_2": (
        "Divisibility theory advances via Anti-Unify-spec under Ward in eighty-seven B.M. to lattice theory; "
        "lattice theory advances via Prune, locally finite Construct, and Reify of zeta and mu under Rota in sixty-two B.M. to incidence algebras; "
        "incidence algebras bridge via Dualize under Joni and Rota in forty-seven B.M. to combinatorial bialgebras; "
        "Prefabs lift via Categorify resolving the commutator Theta under Joyal in forty-five B.M. to combinatorial species; "
        "and Blend three-halves of matroids and projective Hodge theory under Adiprasito, Huh, and Katz in eleven B.M. delivers log-concavity inside Gamma-two."
    ),
    r"\mathcal{J}_{\text{TB}}(\mathbb{T}) &= \alpha \cdot \operatorname{Comp}(\Gamma_2 \mid \Gamma_1) + \beta \cdot \log \kappa_{\text{ess}}(\mathbb{T}) + \gamma \cdot \operatorname{Sharp}(\mathcal{M}_+, \mathcal{M}_-) \\ &\quad - \lambda \cdot \operatorname{Cost}(\Sigma, \Gamma_1, \mathcal{G}_{\text{gate}}) - \mu \cdot \mathcal{C}_{\text{transfer}}(\mathcal{L})": (
        "J of T-B evaluated on a theory T equals alpha times deductive compression of Gamma-two given Gamma-one, "
        "plus beta times log of kappa-essential of T, "
        "plus gamma times boundary sharpness of M-plus and M-minus, "
        "minus lambda times charter maintenance cost of Sigma, Gamma-one, and G-gate, "
        "minus mu times border transfer tariff C-transfer of L."
    ),
    r"\frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx}, \\[4pt] \int f\bigl(g(x)\bigr)\, \frac{dg}{dx}\, dx = \int f(u)\, du": (
        "d y over d x equals d y over d u times d u over d x; "
        "and the integral of f of g of x times d g over d x, d x, equals the integral of f of u, d u."
    ),
    # Volume III (Intuition)
    r"W(x) = \sum_{n=0}^{\infty} a^n \cos(b^n \pi x)": (
        "W of x equals the sum from n equals zero to infinity of a to the n times cosine of b to the n pi x."
    ),
    r"f(x) = \sum_{n=0}^{\infty} a^n \cos(b^n \pi x)": (
        "f of x equals the sum from n equals zero to infinity of a to the n times cosine of b to the n pi x."
    ),
    r"E(\texttt{|}) \;=\; \texttt{||}, \qquad E(x\texttt{|}) \;=\; E(x) * E(x) \qquad \bigl(x \mapsto 2^x\bigr),": (
        "E of one stroke equals two strokes; and E of x followed by one stroke equals E of x concatenated with E of x, "
        "encoding x maps to two to the x,"
    ),
    r"F \;=\; \text{PA} + \neg\operatorname{Con}(\text{PA}),": (
        "F equals Peano Arithmetic plus not Con of Peano Arithmetic,"
    ),
    r"R(x) \;\equiv\; \exists f\,\bigl(x = \dot{\varepsilon}f(\varepsilon) \;\wedge\; \neg f(x)\bigr),": (
        "R of x is defined as: there exists a concept f such that x equals the course-of-values of f, and not f of x,"
    ),
    r"\dot{\varepsilon}f(\varepsilon) = \dot{\alpha}g(\alpha) \;\equiv\; \forall x\,\bigl(f(x) \equiv g(x)\bigr).": (
        "the course-of-values of f equals the course-of-values of g if and only if for all x, f of x is equivalent to g of x."
    ),
    r"D(u) \;=\; \iint \left[\left(\frac{\partial u}{\partial x}\right)^2 + \left(\frac{\partial u}{\partial y}\right)^2\right] dx\,dy.": (
        "D of u equals the double integral of partial u over partial x squared, plus partial u over partial y squared, d x d y."
    ),
    r"J(\varphi) \;=\; \int_{-1}^{1} x^2 \bigl(\varphi'(x)\bigr)^2 \, dx.": (
        "J of phi equals the integral from minus one to one of x squared times phi-prime of x squared, d x."
    ),
    r"\begin{aligned} 0 \;\le\; J(\varphi_\varepsilon) &\;\le\; \frac{1}{\bigl(\arctan(1/\varepsilon)\bigr)^2} \int_{-1}^{1} \frac{\varepsilon^2}{x^2 + \varepsilon^2}\,dx \\ &=\; \frac{2\varepsilon}{\arctan(1/\varepsilon)}. \end{aligned}": (
        "zero is at most J of phi sub epsilon, which is at most one over arc-tangent of one over epsilon squared, "
        "times the integral from minus one to one of epsilon squared over x squared plus epsilon squared d x, "
        "which equals two epsilon over arc-tangent of one over epsilon."
    ),
    r"(g \circ f) \otimes (s \circ t) \;=\; (g \otimes s) \circ (f \otimes t).": (
        "g composed with f, tensor s composed with t, equals g tensor s, composed with f tensor t."
    ),
    r"C_{\text{hyp}}(R) \;=\; 2\pi S \sinh(R / S) \;=\; \pi S \bigl(e^{R/S} - e^{-R/S}\bigr).": (
        "C sub hyp of R equals two pi S times hyperbolic sine of R over S, "
        "which equals pi S times e to the R over S minus e to the minus R over S."
    ),
    r"\int_{\pi/4}^{\pi/2} \cos\phi\,d\phi \;=\; 1 - \frac{\sqrt{2}}{2} \;\approx\; \mathbf{0.2929}.": (
        "the integral from pi over four to pi over two of cosine phi d phi equals one minus root two over two, "
        "approximately zero point two nine two nine."
    ),
    r"\lvert x + y \rvert_p \;\le\; \max\bigl(\lvert x \rvert_p,\, \lvert y \rvert_p\bigr), \\[3pt] \text{with strict equality whenever } \lvert x \rvert_p \neq \lvert y \rvert_p.": (
        "the p-adic absolute value of x plus y is at most the maximum of the p-adic absolute values of x and y, "
        "with strict equality whenever the p-adic absolute values of x and y are unequal."
    ),
    r"P \;=\; \text{``}5\text{ is a prime number''} \quad (\texttt{Nat.Prime 5}), \\[3pt] Q \;=\; \text{``}\sqrt{2}\text{ is irrational''} \quad (\texttt{Irrational (Real.sqrt 2)}).": (
        "P equals: five is a prime number, coded as Nat dot Prime five; "
        "and Q equals: the square root of two is irrational, coded as Irrational of Real dot sqrt two."
    ),
    r"\mathbb{P}(\text{verification failure}) \;\le\; \varepsilon_{\text{spec}} \;+\; \varepsilon_{\text{check}} \;+\; \varepsilon_{\text{TCB}}.": (
        "the probability of verification failure is at most epsilon sub spec, plus epsilon sub check, plus epsilon sub T-C-B."
    ),
    r"\bigl\lvert 2\sigma(K) - \operatorname{slope}(K) \bigr\rvert \;\le\; c \cdot \operatorname{vol}(K) \cdot \operatorname{inj}(K)^{-3}.": (
        "the absolute value of two sigma of K minus the slope of K is at most c times the volume of K times the injectivity radius of K to the minus three."
    ),
    r"H \;=\; \bigl\{(z_1, z_2, z_3) \in \mathbb{C}^3 \;:\; \lvert z_1 \rvert^2 + \lvert z_2 \rvert^2 - \lvert z_3 \rvert^2 = 1\bigr\}.": (
        "H equals the set of triples z one, z two, z three in C cubed such that the modulus squared of z one, plus the modulus squared of z two, minus the modulus squared of z three, equals one."
    ),
}


# Exact idiomatic overrides for recurring inline math expressions across Volumes I–III
INLINE_EXACT: Dict[str, str] = {
    # Volume III (Intuition)
    r"7 + 5 = 12": "seven plus five equals twelve",
    r"A \wedge \neg A": "A and not A",
    r"A \land \neg A": "A and not A",
    r"2^x": "two to the x",
    r"2^{x}": "two to the x",
    r"1 / 0 = 0": "one divided by zero equals zero",
    r"x / 0 = 0": "x divided by zero equals zero",
    r"\Pi_1^0": "Pi-one-zero",
    r"\Pi_1^1": "Pi-one-one",
    r"\Pi_2^0": "Pi-two-zero",
    r"(0,1]^2": "the half-open unit square zero comma one squared",
    r"[0,1]^2": "the closed unit square zero comma one squared",
    r"[0,1]\setminus\mathbb{Q}": "the irrational points of the unit interval",
    r"(0,1)\setminus\mathbb{Q}": "the irrational points of the open unit interval",
    r"a \in \mathcal{O}": "a in Kleene's script O",
    r"(\sqrt{10}-1)/2 \approx 1.08 > 1": "the square root of ten minus one, all over two, approximately one point zero eight, which is greater than one",
    r"\varepsilon-\delta": "epsilon-delta",
    r"\epsilon-\delta": "epsilon-delta",
    r"p": "p",
    r"|": "one stroke",
    r"||": "two strokes",
    r"|||": "three strokes",
    r"x \mapsto x\texttt{|}": "x maps to x followed by one stroke",
    r"E(x\texttt{|}) = E(x) * E(x)": "E of x followed by one stroke equals E of x concatenated with E of x",
    r"x_{65} = \texttt{||}\dots\texttt{|}": "x sub sixty-five equals a row of sixty-five tally strokes",
    r"V^\perp": "V perp",
    r"T^*M": "the cotangent bundle T upper-star M",
    r"f^* \dashv f_*": "f upper-star is left adjoint to f lower-star",
    r"\exists_f \dashv f^{-1}": "exists sub f is left adjoint to f inverse",
    r"f_*": "f lower-star",
    r"f_* : H_k(X) \to H_k(Y)": "f lower-star from H sub k of X to H sub k of Y",
    r"(r_m)_{m=1}^{\infty}": "the sequence r sub m from m equals one to infinity",
    r"\mathbb{F}_q[t]_{\lt n}": "F sub q of t of degree less than n",
    r"h_m^\pm": "h sub m plus or minus",
    r"\Omega_\pm\bigl(x^{1/2}\ln\ln\ln x / \ln x\bigr)": "Omega plus-or-minus of x to the one-half times triple natural log of x over natural log of x",
    r"\varepsilon_{\text{spec}}": "epsilon sub spec",
    r"\varepsilon_{\text{check}}": "epsilon sub check",
    r"\varepsilon_{\text{TCB}}": "epsilon sub T-C-B",
    r"\top": "top",
    r"\infty : \text{WithTop } \mathbb{N}\infty": "infinity of type WithTop N infinity",
    # Volume II (Theory Building) core TB & domain symbols
    r"\pi : \mathbf{TB} \twoheadrightarrow \mathsf{Doc}": "pi from T-B onto Doc",
    r"\mathbf{TB}": "T-B",
    r"\mathsf{Doc}": "Doc",
    r"\Gamma_0": "Gamma-zero",
    r"\Gamma_1": "Gamma-one",
    r"\Gamma_2": "Gamma-two",
    r"\mathcal{G}_{\text{gate}}": "G-gate",
    r"\mathcal{K}_{\text{atlas}}": "K-atlas",
    r"\kappa_{\text{ess}}": "kappa-essential",
    r"\mathcal{A}_{\text{proc}}": "A-proc",
    r"\mathcal{M}_+": "M-plus",
    r"\mathcal{M}_-": "M-minus",
    r"\mathsf{Blend}_{3/2}": "Blend three-halves",
    r"\mathsf{AntiUnify}_{\text{spec}}": "Anti-Unify-spec",
    r"\mathcal{J}_{\text{TB}}": "J of T-B",
    r"\mathcal{C}_{\text{transfer}}": "C-transfer",
    r"\mathbf{Set}[\mathbb{T}]": "Set of T",
    r"\Delta_{\mathcal{L}\to\mathcal{L}'}": "Delta from L to L-prime",
    r"\Delta_{\mathcal{L} \to \mathcal{L}'}": "Delta from L to L-prime",
    r"\mathsf{BimoduleSpan}": "Bimodule-Span",
    r"\mathsf{Dualize}": "Dualize",
    r"\mathsf{Complete}_{\mathcal{F}}": "Complete sub F",
    r"\mathsf{Categorify}": "Categorify",
    r"\mathsf{Relativize}": "Relativize",
    r"\mathsf{Prune}": "Prune",
    r"\mathsf{Reify}": "Reify",
    r"\mathsf{Reduce}": "Reduce",
    r"(\infty,1)": "infinity-one",
    r"(\infty, 1)": "infinity-one",
    r"E_8": "E eight",
    r"\mathbb{Z}/5\mathbb{Z}": "Z modulo five Z",
    r"\bigl(\begin{smallmatrix} 1 & 1 \\ 1 & 1 \end{smallmatrix}\bigr)": "the two-by-two all-ones matrix",
    r"H^*_{\text{\'et}}": "ay-tahl cohomology H star",
    r"H^k_{\text{\'et}}(X, \mathbb{Q}_\ell)": "k-th ell-adic ay-tahl cohomology of X with Q sub ell coefficients",
    r"\int y\,dx": "the integral of y d x",
    r"{}^L G": "the L-group of G",
    r"\operatorname{Spec}(\mathbb{Z})": "Spec Z",
    r"d^2 = 0": "d squared equals zero",
    r"x^2 = 0": "x squared equals zero",
    r"K_0": "K-zero",
    r"K_0(R)": "K-zero of R",
    r"C^\infty": "C-infinity",
    # Volume I (Conjecture)
    r"\mathsf{ZFC}": "Z-F-C",
    r"\mathsf{CH}": "C-H",
    r"\neg\mathsf{CH}": "not C-H",
    r"\mathsf{Ab}": "Ab",
    r"\mathsf{CondAb}": "Cond-Ab",
    r"\mathbb{C}": "the complex numbers C",
    r"\mathbb{R}": "the real numbers R",
    r"\mathbb{Q}": "the rational numbers Q",
    r"\mathbb{Z}": "the integers Z",
    r"\mathbb{N}": "the natural numbers N",
    r"\mathbb{Q}_p": "the p-adic numbers Q sub p",
    r"\mathbb{H}^2": "the hyperbolic plane H two",
    r"\mathbb{F}_p^n": "F sub p to the n",
    r"\aleph_0": "aleph-zero",
    r"\aleph_1": "aleph-one",
    r"\aleph_2": "aleph-two",
    r"\zeta(s)": "zeta of s",
    r"dy/dx": "d y over d x",
    r"\frac{dy}{dx}": "d y over d x",
    r"\dots": "and so on",
    r"\cdots": "and so on",
}

GREEK = {
    "alpha": "alpha", "beta": "beta", "gamma": "gamma", "delta": "delta",
    "varepsilon": "epsilon", "epsilon": "epsilon", "zeta": "zeta", "eta": "eta",
    "theta": "theta", "iota": "iota", "kappa": "kappa", "lambda": "lambda",
    "mu": "mu", "nu": "nu", "xi": "xi", "pi": "pi", "rho": "rho",
    "sigma": "sigma", "tau": "tau", "upsilon": "upsilon", "phi": "phi",
    "varphi": "phi", "chi": "chi", "psi": "psi", "omega": "omega",
    "Gamma": "Gamma", "Delta": "Delta", "Theta": "Theta", "Lambda": "Lambda",
    "Xi": "Xi", "Pi": "Pi", "Sigma": "Sigma", "Phi": "Phi", "Psi": "Psi", "Omega": "Omega",
    "aleph": "aleph", "mathfrak": "",
}

ORDINAL_POW = {
    "2": "squared",
    "3": "cubed",
    "4": "to the fourth",
    "5": "to the fifth",
}

INVENTORY: List[Dict[str, str]] = []


def reset_inventory() -> None:
    INVENTORY.clear()


def _record(raw: str, kind: str, spoken: str) -> str:
    INVENTORY.append({"kind": kind, "raw": raw, "spoken": spoken})
    return spoken


def _verbalize_power(base: str, exp: str) -> str:
    exp = exp.strip()
    if exp in ORDINAL_POW:
        return f"{base} {ORDINAL_POW[exp]}"
    if exp == "-1":
        return f"{base} inverse"
    if exp == "*":
        return f"{base} star"
    return f"{base} to the {exp}"


def _fallback_inline(expr: str) -> str:
    s = expr.strip()
    s = re.sub(r"(\d)\{,\}(\d)", r"\1,\2", s)
    s = s.replace(r"\%", " percent")
    s = s.replace(r"^\circ", " degrees").replace(r"^{\circ}", " degrees")
    s = s.replace(r"^\perp", " perp").replace(r"^{\perp}", " perp")
    s = s.replace(r"^\pm", " plus-or-minus ").replace(r"_\pm", " plus-or-minus ")
    s = s.replace(r"^\ast", " upper-star").replace(r"^*", " upper-star")
    s = s.replace(r"_\ast", " lower-star").replace(r"_*", " lower-star")
    s = s.replace(r"\texttt{|||}", " three strokes ").replace(r"\texttt{||}", " two strokes ").replace(r"\texttt{|}", " one stroke ")
    s = s.replace("``", '"').replace("''", '"')
    s = s.replace(":=", " is defined as ")

    for sp in (
        r"\,", r"\;", r"\!", r"\:", r"\quad", r"\qquad", r"\allowbreak",
        r"\bigl", r"\bigr", r"\Bigl", r"\Bigr",
    ):
        s = s.replace(sp, " ")
    s = re.sub(r"\\\\(?:\[[^\]]*\])?", ", ", s)
    s = s.replace("&", " ")
    s = re.sub(r"\\(?:left|right)(?![A-Za-z])", " ", s)

    s = s.replace(r"\mathrel{-\mkern-6mu*}", " magic-wand ")
    s = s.replace(r"\twoheadrightarrow", " onto ")
    s = s.replace(r"\nrightarrow", " horizontally to ")
    s = s.replace(r"\hookrightarrow", " embeds into ")
    s = s.replace(r"\trianglelefteq", " is a normal subgroup of ")
    s = s.replace(r"\subsetneq", " is a proper subset of ")
    s = s.replace(r"\not\equiv", " is not congruent to ")
    s = s.replace(r"\not\subseteq", " is not a subset of ")
    s = s.replace(r"\not\le", " is not less than or equal to ")
    s = s.replace(r"\not\cong", " is not isomorphic to ")
    s = s.replace(r"\nvdash", " does not prove ")
    s = s.replace(r"\dashv", " is left adjoint to ")
    s = s.replace(r"\text{---}", " dash ")

    s = re.sub(r"\\pmod\{([^}]+)\}", lambda m: f" modulo {m.group(1)} ", s)
    s = re.sub(r"\\xrightarrow(?:\[[^\]]*\])?\{([^}]+)\}", lambda m: f" via {m.group(1)} to ", s)

    s = re.sub(r"\\mathbb\{([A-Za-z]+)\}", lambda m: m.group(1), s)
    s = re.sub(
        r"\\mathbf\{([^}]+)\}",
        lambda m: "-".join(m.group(1)) if re.fullmatch(r"[A-Z]{2,3}", m.group(1)) else m.group(1),
        s,
    )
    s = re.sub(r"\\mathsf\{([A-Za-z]+)\}", lambda m: m.group(1), s)
    s = re.sub(r"\\mathcal\{([A-Za-z]+)\}", lambda m: f"script {m.group(1)}", s)
    s = re.sub(r"\\mathfrak\{([A-Za-z]+)\}", lambda m: m.group(1), s)
    s = re.sub(r"\\mathrm\{([^}]+)\}", lambda m: m.group(1), s)
    s = re.sub(r"\\texttt\{([^}]+)\}", lambda m: m.group(1), s)
    s = re.sub(r"\\operatorname\{([^}]+)\}", lambda m: m.group(1), s)
    s = re.sub(r"\\text\{([^}]+)\}", lambda m: m.group(1), s)

    s = re.sub(r"\\widehat\{([^}]+)\}", lambda m: f"{m.group(1)}-hat", s)
    s = re.sub(r"\\widetilde\{([^}]+)\}", lambda m: f"{m.group(1)}-tilde", s)
    s = re.sub(r"\\overline\{([^}]+)\}", lambda m: f"{m.group(1)}-bar", s)
    s = re.sub(r"\\hat\{([^}]+)\}", lambda m: f"{m.group(1)}-hat", s)
    s = re.sub(r"\\ddot\{([^}]+)\}", lambda m: f"{m.group(1)}-double-dot", s)
    s = re.sub(r"\\dot\{([^}]+)\}", lambda m: f"{m.group(1)}-dot", s)

    s = re.sub(r"\\int_\{([^}]+)\}\^\{([^}]+)\}", lambda m: f" the integral from {m.group(1)} to {m.group(2)} of ", s)
    s = re.sub(r"\\sum_\{([^}]+)\}\^\{([^}]+)\}", lambda m: f" the sum from {m.group(1)} to {m.group(2)} of ", s)
    s = re.sub(r"\\sum_\{([^}]+)\}\^([A-Za-z0-9\\]+)", lambda m: f" the sum from {m.group(1)} to {m.group(2)} of ", s)
    s = re.sub(r"\\sum_\{([^}]+)\}", lambda m: f" the sum over {m.group(1)} of ", s)
    s = re.sub(r"\\prod_\{([^}]+)\}\^\{([^}]+)\}", lambda m: f" the product from {m.group(1)} to {m.group(2)} of ", s)
    s = re.sub(r"\\prod_\{([^}]+)\}", lambda m: f" the product over {m.group(1)} of ", s)

    s = re.sub(r"\\sqrt\[3\]\{([^}]+)\}", lambda m: f"the cube root of {m.group(1)}", s)
    s = re.sub(r"\\sqrt\[([^]]+)\]\{([^}]+)\}", lambda m: f"the {m.group(1)}-th root of {m.group(2)}", s)
    s = re.sub(r"\\sqrt\{([^}]+)\}", lambda m: f"the square root of {m.group(1)}", s)
    s = re.sub(r"\\frac\{([^}]+)\}\{([^}]+)\}", lambda m: f"{m.group(1)} over {m.group(2)}", s)
    s = re.sub(r"\\binom\{([^}]+)\}\{([^}]+)\}", lambda m: f"{m.group(1)} choose {m.group(2)}", s)

    s = re.sub(
        r"\\lVert(.*?)\\rVert(?:_\{([^}]+)\}|_([A-Za-z0-9\\]+))?",
        lambda m: f"the norm of {m.group(1)}" + (f" sub {m.group(2) or m.group(3)}" if (m.group(2) or m.group(3)) else ""),
        s,
    )
    s = re.sub(
        r"\\\|([^|]+)\\\|(?:_\{([^}]+)\}|_([A-Za-z0-9\\]+))?",
        lambda m: f"the norm of {m.group(1)}" + (f" sub {m.group(2) or m.group(3)}" if (m.group(2) or m.group(3)) else ""),
        s,
    )
    s = re.sub(r"\\Vert([^|\\]+)\\Vert", lambda m: f"the norm of {m.group(1)}", s)
    s = re.sub(r"\\lvert(.*?)\\rvert", lambda m: f"the absolute value of {m.group(1)}", s)
    s = re.sub(r"\b([A-Za-z])'", r"\1-prime", s)

    for g_cmd, g_word in GREEK.items():
        if g_word:
            s = re.sub(r"\\" + g_cmd + r"(?![A-Za-z])", f" {g_word}", s)
    s = re.sub(r"\s+([_^])", r"\1", s)

    s = s.replace(r"^\infty", " to the infinity ").replace(r"_\infty", " sub infinity ")
    s = s.replace(r"^\times", "-cross ")

    for _ in range(2):
        s = re.sub(
            r"([A-Za-z0-9\-]+)\^\{([^}]+)\}_\{([^}]+)\}",
            lambda m: f"{m.group(1)} sub {m.group(3)} {ORDINAL_POW.get(m.group(2), 'to the ' + m.group(2))} ",
            s,
        )
        s = re.sub(
            r"([A-Za-z0-9\-]+)_\{([^}]+)\}\^\{([^}]+)\}",
            lambda m: f"{m.group(1)} sub {m.group(2)} {ORDINAL_POW.get(m.group(3), 'to the ' + m.group(3))} ",
            s,
        )
        s = re.sub(r"([A-Za-z0-9\)\]\-]+)_\{([^}]+)\}", lambda m: f"{m.group(1)} sub {m.group(2)} ", s)
        s = re.sub(r"([A-Za-z0-9\)\]\-]+)_([A-Za-z0-9+\-]+)", lambda m: f"{m.group(1)} sub {m.group(2)} ", s)
        s = re.sub(r"([A-Za-z0-9\)\]\-]+)\^\{([^}]+)\}", lambda m: f"{_verbalize_power(m.group(1), m.group(2))} ", s)
        s = re.sub(r"([A-Za-z0-9\)\]\-]+)\^([A-Za-z0-9\*]+)", lambda m: f"{_verbalize_power(m.group(1), m.group(2))} ", s)
        s = re.sub(r"\s+([_^])", r"\1", s)

    s = re.sub(r"\s*_\s*\{?([A-Za-z0-9,]+)\}?", lambda m: f" sub {m.group(1)} ", s)
    s = re.sub(r"\s*\^\s*\{?([A-Za-z0-9\+\-\*]+)\}?", lambda m: f" to the {m.group(1)} ", s)
    s = re.sub(r"(\w|\))!", r"\1 factorial", s)

    repls = [
        (r"\Longleftrightarrow", " if and only if "), (r"\Longrightarrow", " implies "),
        (r"\Rightarrow", " implies "), (r"\Leftrightarrow", " if and only if "),
        (r"\iff", " if and only if "), (r"\implies", " implies "),
        (r"\mapsto", " maps to "), (r"\longrightarrow", " to "), (r"\rightarrow", " to "),
        (r"\leftarrow", " from "), (r"\leftrightarrow", " corresponds to "),
        (r"\to", " approaches " if r"\to \infty" in expr else " to "),
        (r"\infty", "infinity"), (r"\varnothing", "the empty set"), (r"\emptyset", "the empty set"),
        (r"\setminus", " minus "), (r"\backslash", " minus "),
        (r"\sqcup", " disjoint-union "), (r"\bigsqcup", " disjoint union over "),
        (r"\cup", " union "), (r"\cap", " intersect "),
        (r"\bigvee", " join over "), (r"\vee", " or "), (r"\wedge", " and "),
        (r"\cdots", " and so on "), (r"\dots", " and so on "), (r"\triangle", " triangle "),
        (r"\iint", " the double integral of "), (r"\int", " the integral of "),
        (r"\subseteq", " is a subset of "), (r"\subset", " is a subset of "),
        (r"\notin", " is not in "), (r"\in", " in "),
        (r"\le", " is at most "), (r"\ge", " is at least "), (r"\ll", " is much less than "),
        (r"\gg", " is much greater than "), (r"\lt", " is less than "), (r"\gt", " is greater than "),
        (r"\neq", " is not equal to "), (r"\neg", " not "), (r"\lnot", " not "),
        (r"\approx", " is approximately "), (r"\simeq", " is equivalent to "),
        (r"\sim", " is equivalent to "), (r"\equiv", " is congruent to "),
        (r"\cong", " is isomorphic to "), (r"\propto", " is proportional to "),
        (r"\models", " satisfies "), (r"\vdash", " proves "),
        (r"\times", " times "), (r"\cdot", " times "), (r"\circ", " composed with "),
        (r"\oplus", " direct sum "), (r"\otimes", " tensor "), (r"\#", " connected sum "),
        (r"\mid", " divides "), (r"\pm", " plus or minus "), (r"\partial", " partial "),
        (r"\nabla", " gradient "), (r"\angle", " angle "), (r"\perp", " perp "),
        (r"\top", " top "), (r"\bot", " bottom "),
        (r"\lfloor", " floor of "), (r"\rfloor", " "), (r"\lceil", " ceiling of "), (r"\rceil", " "),
        (r"\ell", " ell "), (r"\sum", " the sum "), (r"\prod", " the product "),
        (r"\ker", " kernel of "), (r"\dim", " dimension of "),
        (r"\gcd", " greatest common divisor of "), (r"\sup", " supremum of "),
        (r"\min", " minimum of "), (r"\max", " maximum of "), (r"\log", " log "),
        (r"\ln", " natural log "), (r"\arctan", " arc-tangent "), (r"\sinh", " hyperbolic sine "),
        (r"\cosh", " hyperbolic cosine "), (r"\tanh", " hyperbolic tangent "),
        (r"\sin", " sine "), (r"\cos", " cosine "), (r"\tan", " tangent "),
        (r"\exp", " exponential "), (r"\forall", " for all "), (r"\exists", " there exists "),
        (r"\land", " and "), (r"\lor", " or "),
        (r"\{", ""), (r"\}", ""),
    ]
    for old, new in repls:
        if re.fullmatch(r"\\[A-Za-z]+", old):
            s = re.sub(re.escape(old) + r"(?![A-Za-z])", new, s)
        else:
            s = s.replace(old, new)
    s = re.sub(r"\\ne(?![A-Za-z])", " is not equal to ", s)

    _NON_FN = {
        "tensor", "with", "plus", "minus", "times", "over", "equals", "and", "or",
        "to", "from", "of", "in", "is", "at", "least", "most", "than", "not",
        "composed", "sum", "product", "integral", "by", "for", "all", "such", "that",
    }

    def _fn_sub(m):
        fn = m.group(1).strip()
        if fn.lower() in _NON_FN or fn.lower().split()[-1] in _NON_FN:
            return m.group(0)
        args = [a.strip() for a in m.group(2).split(",")]
        return f"{fn} of {' and '.join(args)}"

    s = re.sub(r"\b([A-Za-z]+(?:\s+sub\s+[A-Za-z0-9]+)?)\s*\(([^()]+)\)", _fn_sub, s)

    s = re.sub(r"^\s*>\s*", "greater than ", s)
    s = re.sub(r"^\s*<\s*", "less than ", s)
    s = re.sub(r"(^|[\s(,])-(\d)", r"\1minus \2", s)
    s = s.replace(" = ", " equals ").replace(" < ", " is less than ").replace(" > ", " is greater than ")
    s = s.replace(" + ", " plus ").replace(" - ", " minus ").replace(" * ", " star ")
    s = re.sub(r"(\w)\+(\d)", r"\1 plus \2", s)
    s = re.sub(r"(\w)-(\d)", r"\1 minus \2", s)
    s = re.sub(r"(\d)-(\w)", r"\1 minus \2", s)
    s = re.sub(r"\|([^|]+)\|", lambda m: f"the absolute value of {m.group(1)}", s)

    s = s.replace("{", "").replace("}", "").replace("/", " over ").replace("~", " ")
    s = s.replace("^", " ").replace("_", " ").replace("|", " ")
    s = re.sub(r"\\[A-Za-z]+", " ", s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def verbalize_display_math(raw: str) -> str:
    core = _norm_ws(raw)
    if core in DISPLAY_EXACT:
        return _record(raw, "display_exact", DISPLAY_EXACT[core])
    return _record(raw, "display_fallback", _fallback_inline(core))


def verbalize_inline_math(raw: str) -> str:
    norm = _norm_ws(raw)
    if re.fullmatch(r"[+-]?[0-9][0-9.,{,}]*", norm):
        clean_num = norm.replace("{,}", ",")
        if clean_num.startswith("+"):
            clean_num = "plus " + clean_num[1:]
        elif clean_num.startswith("-"):
            clean_num = "minus " + clean_num[1:]
        return _record(raw, "inline_number", clean_num)
    if re.fullmatch(r"[A-Za-z]", norm):
        return _record(raw, "inline_symbol", norm)
    if norm in INLINE_EXACT:
        return _record(raw, "inline_exact", INLINE_EXACT[norm])
    return _record(raw, "inline_fallback", _fallback_inline(norm))


def save_inventory(path: str) -> None:
    seen = {}
    for entry in INVENTORY:
        key = (entry["kind"], _norm_ws(entry["raw"]))
        if key not in seen:
            seen[key] = {"kind": entry["kind"], "raw": _norm_ws(entry["raw"]), "spoken": entry["spoken"]}
    data = {
        "total_math_occurrences": len(INVENTORY),
        "unique_expressions": len(seen),
        "display_exact_count": sum(1 for v in seen.values() if v["kind"] == "display_exact"),
        "display_fallback_count": sum(1 for v in seen.values() if v["kind"] == "display_fallback"),
        "entries": sorted(seen.values(), key=lambda x: (x["kind"], x["raw"])),
    }
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
