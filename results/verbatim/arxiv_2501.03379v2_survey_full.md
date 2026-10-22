##### Report GitHub Issue

×

Title: Description:

Submit without GitHub Submit in GitHub

arXiv is now an independent nonprofit! [Learn more](https://info.arxiv.org/about) ×

[![arXiv logo](/static/base/1.0.1/images/arxiv-logo-primary-light.svg) Back to arXiv](/)

[Why HTML?](https://info.arxiv.org/about/accessible_HTML.html) [ Report Issue](# "Report an Issue") [ Back to Abstract](/abs/2501.03379v2 "Back to abstract page") [ Download PDF](/pdf/2501.03379v2 "Download PDF") [](javascript:toggleNavTOC\(\); "Toggle navigation") [](javascript:toggleReadingMode\(\); "Disable reading mode, show header and footer")

1. [\\vskip-12.0pt](#abstract1 "In 8The hard-core model in graph theory")

2. [1 Introduction](#S1 "In 8The hard-core model in graph theory")

3. [2 Vignettes](#S2 "In 8The hard-core model in graph theory")

4. [3 Random independent sets: a balancing act](#S3 "In 8The hard-core model in graph theory")

5. [4 Local occupancy examples](#S4 "In 8The hard-core model in graph theory")

6. [5 The local lemma and graph colouring](#S5 "In 8The hard-core model in graph theory")

7. [6 The occupancy fraction of regular graphs](#S6 "In 8The hard-core model in graph theory")

8. [7 Barriers](#S7 "In 8The hard-core model in graph theory")

9. [8 Open problems](#S8 "In 8The hard-core model in graph theory")

   1. [Acknowledgements](#S8.SS0.SSS0.Px1 "In 8 Open problems ‣ 8The hard-core model in graph theory")

   2. [Notes added](#S8.SS0.SSS0.Px2 "In 8 Open problems ‣ 8The hard-core model in graph theory")

10. [References](#bib "In 8The hard-core model in graph theory")

[ License: arXiv.org perpetual non-exclusive license](https://info.arxiv.org/help/license/index.html#licenses-available)

arXiv:2501.03379v2 \[math.CO\] 03 Sep 2025

# 8  
The hard-core model in graph theory

This survey has been prepared as a chapter for a forthcoming volume, *Topics in Probabilistic Graph Theory*. Draft dated 3 September 2025\.

Ewan Davies Note: Department of Computer Science, Colorado State University, Fort Collins, USA. [research@ewandavies.org](mailto:research@ewandavies.org)     Ross J. Kang Note: Korteweg–de Vries Institute for Mathematics, University of Amsterdam, Netherlands. [ross.kang@gmail.com](mailto:ross.kang@gmail.com)

###### \\vskip-12.0pt

An independent set may not contain both a vertex and one of its neighbours. This basic fact makes the uniform distribution over independent sets rather special. We consider the hard-core model, an essential generalization of the uniform distribution over independent sets. We show how its local analysis yields remarkable insights into the global structure of independent sets in the host graph, in connection with, for instance, Ramsey numbers, graph colourings, and sphere packings.

## 1 Introduction

For the uninitiated, the hard-core model might sound …hard-core, so to speak.

In this chapter, our aim is not to give the most comprehensive or in-depth treatment of the use of the hard-core model in graph theory, which would indeed be a bit hard-core (and perhaps self-defeating), but rather to give a current overview of some of its most elegant and interesting uses, and to provide a glimpse into its varied applicability. In this section, with the help of a ‘toy’ example, we introduce the model. Then in the following section, we sketch a series of ‘vignettes’, where the hard-core model, and in particular the local occupancy method, has had influence. In later sections, we dive into more of the details of a recent framework for inferring graph structure that was developed around the hard-core model. At the end, we discuss some frontiers related to the methods and topics covered in this chapter.

### A toy example

Given a graph, consider a uniformly random independent set XX. To be completely clear, we first gather all of the independent sets of the graph (including ∅\\varnothing) into a collection ℐ\\mathcal{I}, and then choose XX randomly from ℐ\\mathcal{I}, where each member of ℐ\\mathcal{I} is chosen with equal probability. Let uu be a vertex and reveal the number Yu=\|X∩N⁡(u)\|Y\_{u}=\|X\\cap N(u)\| of neighbours of uu occupied by XX. Since XX is an independent set, the event u∈Xu\\in X, that uu itself is occupied, cannot occur unless Yu=0Y\_{u}=0. Moreover, since XX is chosen uniformly from ℐ\\mathcal{I}, it is intuitive that, conditional on Yu=0Y\_{u}=0, the events u∈Xu\\in X and u∉Xu\\notin X have equal probability (and we prove this rigorously in more generality below). Thus, ℙ⁡(u∈X)=12​ℙ​(Yu=0)=12​q\\mathbb{P}(u\\in X)=\\frac{1}{2}\\mathbb{P}(Y\_{u}=0)=\\tfrac{1}{2}q, where we write q=ℙ⁡(Yu=0)q=\\mathbb{P}(Y\_{u}=0). Markov’s inequality then implies that 𝔼​\|X∩N⁡(u)\|=𝔼​Yu≥ℙ⁡(Yu≥1)=1−q\\mathbb{E}\|X\\cap N(u)\|=\\mathbb{E}Y\_{u}\\geq\\mathbb{P}(Y\_{u}\\geq 1)=1-q. It follows that

|  | 2​ℙ​(u∈X)\+𝔼​\|X∩N⁡(u)\|≥2⋅12​q\+(1−q)=1.2\\mathbb{P}(u\\in X)+\\mathbb{E}\|X\\cap N(u)\|\\geq 2\\cdot\\tfrac{1}{2}q+(1-q)=1. |  |
| --- | --- | --- |

The two quantities on the left-hand side are in tension. Since XX is an independent set, one quantity is the probability that uu is occupied, and the other is the sum of probabilities of the neighbours of uu being occupied. As such, bounding from below a positive linear combination of these two quantities can be seen as ‘balancing’ them.

This ‘balancing’ (uniformly over all uu) immediately gives a lower bound on the average size of an independent set. Writing nn for the number of vertices and Δ\\Delta for the maximum vertex-degree, we sum the inequality over all vertices uu to obtain

|  | n≤2​∑uℙ⁡(u∈X)\+∑u∑v∼uℙ⁡(v∈X)≤(Δ\+2)​𝔼​\|X\|,\\displaystyle n\\leq 2\\sum\_{u}\\mathbb{P}(u\\in X)+\\sum\_{u}\\sum\_{v\\sim u}\\mathbb{P}(v\\in X)\\leq(\\Delta+2)\\mathbb{E}\|X\|, |  |
| --- | --- | --- |

because 𝔼​\|X\|=∑uℙ⁡(u∈X)\\mathbb{E}\|X\|=\\sum\_{u}\\mathbb{P}(u\\in X) and in the double sum each vertex uu appears at most Δ\\Delta times. (Here v∼uv\\sim u denotes that the vertices vv and uu are adjacent.) Rewriting this, we have

|  | 𝔼​\|X\|≥nΔ\+2.\\displaystyle\\mathbb{E}\|X\|\\geq\\frac{n}{\\Delta+2}. |  |
| --- | --- | --- |

It might not be obvious to see how good this bound is, but we will see that it is tight. Note that, by the probabilistic method, there is guaranteed to be an independent set of size at least the quantity on the right-hand side.

Let us now illustrate a generalization of this with an appropriate ‘rescaling’ of the distribution of XX according to some parameter λ\>0\\lambda\>0. Consider a random independent set XX of the graph, where, instead of a uniform choice, any I∈ℐI\\in\\mathcal{I} is chosen with probability proportional to λ\|I\|\\lambda^{\|I\|} – that is, the probability of choosing I∈ℐI\\in\\mathcal{I} is

|  | ℙ⁡(X=I)=λ\|I\|∑J∈ℐλ\|J\|.\\displaystyle\\mathbb{P}(X=I)=\\frac{\\lambda^{\|I\|}}{\\sum\_{J\\in\\mathcal{I}}\\lambda^{\|J\|}}. |  |
| --- | --- | --- |

This distribution over the collection ℐ\\mathcal{I} of all independent sets is also known as the hard-core model at fugacity λ\\lambda. The uniform case corresponds to the choice of fugacity λ=1\\lambda=1. The normalizing factor

|  | Z⁡(λ)=∑J∈ℐλ\|J\|Z(\\lambda)=\\sum\_{J\\in\\mathcal{I}}\\lambda^{\|J\|} |  |
| --- | --- | --- |

is known as the partition function of the hard-core model or the independence polynomial of the graph, and it is an important parameter of the system.

As before, let uu be any vertex and reveal Yu=\|X∩N⁡(u)\|Y\_{u}=\|X\\cap N(u)\|. As XX is an independent set, the event that u∈Xu\\in X may not occur unless Yu=0Y\_{u}=0. It turns out, as we shall shortly discuss in more detail, the ‘rescaling’ of the uniform distribution on ℐ\\mathcal{I} that we chose enjoys something remarkable called the ‘spatial Markov property’. This property implies that, conditional on the event Yu=0Y\_{u}=0, the probability of the vertex uu being chosen in XX is the same as that of the one-vertex independent set being chosen in a one-vertex graph under the same rescaling – that is, with probability λ/(1\+λ)\\lambda/(1+\\lambda). (This is just as we observed above in the case λ=1\\lambda=1.) Writing q=ℙ⁡(Yu=0)q=\\mathbb{P}(Y\_{u}=0), we then have ℙ⁡(u∈X)=λ​q/(1\+λ)\\mathbb{P}(u\\in X)=\\lambda q/(1+\\lambda). Again, we have 𝔼​\|X∩N⁡(u)\|≥1−q\\mathbb{E}\|X\\cap N(u)\|\\geq 1-q by Markov’s inequality, and so

 | 1\+λλ​ℙ​(u∈X)\+𝔼​\|X∩N⁡(u)\|≥1,\\displaystyle\\frac{1+\\lambda}{\\lambda}\\,\\mathbb{P}(u\\in X)+\\mathbb{E}\|X\\cap N(u)\|\\geq 1, |  | (8.1)

a ‘balancing’ which we see later as a consequence of a property that we call *local ((1\+λ)/λ,1)((1+\\lambda)/\\lambda,1)\-occupancy*. Summing this inequality over all vertices uu and using the fact that

|  | ∑u∑v∼uℙ⁡(v∈X)≤Δ⋅𝔼​\|X\|\\sum\_{u}\\sum\_{v\\sim u}\\mathbb{P}(v\\in X)\\leq\\Delta\\cdot\\mathbb{E}\|X\| |  |
| --- | --- | --- |

yields

 | n≤(Δ\+1\+1/λ)⋅𝔼​\|X\| or, equivalently, 𝔼​\|X\|≥nΔ\+1\+1/λ.\\displaystyle n\\leq(\\Delta+1+1/\\lambda)\\cdot\\mathbb{E}\|X\|\\hskip 10\.00002pt\\text{ or, equivalently, }\\hskip 10\.00002pt\\mathbb{E}\|X\|\\geq\\frac{n}{\\Delta+1+1/\\lambda}. |  | (8.2)

Again, by the probabilistic method, there is guaranteed to be an independent set of size at least the quantity on the right-hand side. We generalized what we did earlier, but now we are free to choose λ\\lambda as large as we like. Indeed it is valid to take the limit λ→∞\\lambda\\to\\infty, and so there must be an independent set of size at least n/(Δ\+1)n/(\\Delta+1).

It seems that up to here we have expended substantial energy to prove a simple independence number bound in bounded-degree graphs. Note that, by the greedy method of arbitrarily adding a vertex to II and then deleting it and all its neighbours from the graph, we can easily find an independent set II of size at least n/(Δ\+1)n/(\\Delta+1). Indeed, every maximal independent set has size at least this value.

However, we point out how ([8\.2](#S1.E2 "In A toy example ‣ 1 Introduction ‣ 8The hard-core model in graph theory")), as stated, is actually best possible. To see why, consider a complete graph on n=Δ\+1n=\\Delta+1 vertices. The collection ℐ\\mathcal{I} then comprises the empty set (of relative probability mass 11) and Δ\+1\\Delta+1 independent sets of size 11 (each of relative probability mass λ\\lambda), and so the expected size of XX in this example satisfies

|  | 𝔼​\|X\|=1⋅0\+(Δ\+1)​λ1⋅λ0\+(Δ\+1)​λ1=Δ\+1Δ\+1\+1/λ=nΔ\+1\+1/λ.\\displaystyle\\mathbb{E}\|X\|=\\frac{1\\cdot 0+(\\Delta+1)\\lambda}{1\\cdot\\lambda^{0}+(\\Delta+1)\\lambda^{1}}=\\frac{\\Delta+1}{\\Delta+1+1/\\lambda}=\\frac{n}{\\Delta+1+1/\\lambda}. |  |
| --- | --- | --- |

We have taken this longer route in the basic setting of general bounded-degree graphs in an effort to hint at the value an inequality of the type in ([8\.1](#S1.E1 "In A toy example ‣ 1 Introduction ‣ 8The hard-core model in graph theory")) can have in deriving good bounds on the independence number. Later applications will show how we can carefully leverage local graph structure and optimize other bounds of the form in ([8\.1](#S1.E1 "In A toy example ‣ 1 Introduction ‣ 8The hard-core model in graph theory")) with respect to the hard-core model, and in many cases produce state-of-the-art bounds. We shall demonstrate, moreover, that this type of local occupancy bound, especially in concert with the spatial Markov property, is sufficient for finding nice and ‘more even’ distributions over ℐ\\mathcal{I}, such as good fractional and integral proper colourings.

### Additional context

To provide more motivation and additional context for the hard-core model, let us see how the above ‘scaling’ could be derived naturally from some simple probabilistic considerations. Let A⊆V⁡(G)A\\subseteq V(G) be a random vertex-subset of GG, formed by including each vertex of GG independently at random with probability p∈(0,1)p\\in(0,1). Now let XX be AA conditioned on the event that AA forms an independent set of GG. Given I∈ℐI\\in\\mathcal{I}, we compute

|  | ℙ⁡(X=I)=ℙ⁡(A=I∣A∈ℐ)=ℙ⁡(A=I)ℙ⁡(A∈ℐ)=(1−p)\|V⁡(G)\|ℙ⁡(A∈ℐ)⋅(p1−p)\|I\|,\\mathbb{P}(X=I)=\\mathbb{P}(A=I\\mid A\\in\\mathcal{I})=\\frac{\\mathbb{P}(A=I)}{\\mathbb{P}(A\\in\\mathcal{I})}=\\frac{(1-p)^{\|V(G)\|}}{\\mathbb{P}(A\\in\\mathcal{I})}\\cdot\\left(\\frac{p}{1-p}\\right)^{\|I\|}, |  |
| --- | --- | --- |

and so the only information about II on which this probability depends is \|I\|\|I\|. We have recovered the hard-core model on GG at fugacity p/(1−p)p/(1-p).

Further motivation comes from the fact that it is a fundamental example of a *Gibbs measure*. Specifically, the distribution on ℐ\\mathcal{I} which maximizes entropy, subject to a fixed expected size, turns out to be the hard-core model. Given I∈ℐI\\in\\mathcal{I}, let pI=ℙ⁡(X=I)p\_{I}=\\mathbb{P}(X=I). The information entropy of the random variable XX is defined as H(X)=−∑I∈ℐpIlog2pIH(X)=-\\sum\_{I\\in\\mathcal{I}}p\_{I}\\log\_{2}p\_{I}. The method of Lagrange multipliers tells us that the distribution which fixes 𝔼​\|X\|=μ\\mathbb{E}\|X\|=\\mu and maximizes entropy is a stationary point of the function

|  | ℒ=−∑I∈ℐpIlog2pI\+Λ1(∑I∈ℐpI−1)\+Λ2(∑I∈ℐ\|I\|pI−μ).\\mathcal{L}=-\\sum\_{I\\in\\mathcal{I}}p\_{I}\\log\_{2}p\_{I}+\\Lambda\_{1}\\left(\\sum\_{I\\in\\mathcal{I}}p\_{I}-1\\right)+\\Lambda\_{2}\\left(\\sum\_{I\\in\\mathcal{I}}\|I\|p\_{I}-\\mu\\right). |  |
| --- | --- | --- |

A little calculus shows then that pI=exp⁡(−1\+Λ1​log⁡2\+\|I\|​Λ2​log⁡2)p\_{I}=\\exp(-1+\\Lambda\_{1}\\log 2+\|I\|\\Lambda\_{2}\\log 2), and again there must be some value of λ\\lambda such that pI∝λ\|I\|p\_{I}\\propto\\lambda^{\|I\|}. (Unless specified otherwise, the base of the logarithm is always natural.) The precise value of λ\\lambda is a function of μ\\mu, and for the rest of the calculation, we require that 0≤μ≤α⁡(G)0\\leq\\mu\\leq\\alpha(G). These properties mean that the hard-core model arises naturally in physics as a discrete model of gas particles that are constrained to the vertices of GG. The only interaction that these particles have is that they cannot simultaneously occupy both endpoints of an edge of GG, and this self-exclusion property forms the basis of a discrete model of a gas (the so-called *hard-core lattice gas*) where particles have fixed size and cannot overlap, but are not subject to inter-particle forces. For more of a physics perspective, see, for example, \[[11](#bib.bib11)\], \[[41](#bib.bib41)\], and \[[43](#bib.bib43)\].

## 2 Vignettes

In this section, we sketch a series of ‘vignettes’, where the hard-core model, and in particular the local occupancy method, has had influence.

### Off-diagonal Ramsey numbers

A natural starting vignette is the following classical combinatorial problem. The off-diagonal Ramsey number R⁡(3,k)R(3,k) is the least integer nn for which, in any 22\-edge-coloured complete graph on nn vertices, there is guaranteed to be either a triangle with all of its edges in the first colour or a complete subgraph on kk vertices with all of its edges in the second colour. Stated in another way, R⁡(3,k)R(3,k) is the least integer nn for which any triangle-free graph on nn vertices must have an independent set of size kk. This notion goes back a century to the work of Ramsey \[[65](#bib.bib65)\], who required the well-definedness of some more general parameters (the multicolour hypergraph Ramsey numbers) in order to show the decidability of some statements in first-order logic. The quest for better quantitative bounds for this and related notions has deeply influenced the development of combinatorics in general, and especially probabilistic and extremal combinatorics (see \[[37](#bib.bib37)\], \[[75](#bib.bib75)\], and \[[58](#bib.bib58)\]). There have been relatively recent breakthroughs, through the sophisticated analysis of the so-called ‘triangle-free process’, for lower bounds on R⁡(3,k)R(3,k) (see \[[14](#bib.bib14)\], \[[16](#bib.bib16)\], and \[[40](#bib.bib40)\]). On the other hand, an important demonstration of hard-core methods matches the best-known upper bounds for R⁡(3,k)R(3,k).

It is simple, but crucial, to notice that in any triangle-free graph, the set of neighbours of any given vertex forms an independent set. It is therefore intuitive that triangle-freeness might lead to there being larger independent sets than in general, as there are independent sets spread locally throughout the graph! Indeed, if we are interested in finding an independent set of size kk for any triangle-free graph on nn vertices, we may at least assume without loss of generality that all vertices in the graph have degree less than kk. We have thereby reduced the problem of showing R⁡(3,k)≤nR(3,k)\\leq n to that of finding an independent set of size kk in any triangle-free graph on nn vertices of maximum degree at most k−1k-1. It turns out that the more general problem of finding large independent sets in triangle-free graphs on nn vertices of maximum degree at most Δ\\Delta is the crux of bounding R⁡(3,k)R(3,k) from above, especially asymptotically, as k→∞k\\to\\infty.

###### Question

In a triangle-free graph on nn vertices of maximum degree at most Δ\\Delta, how large an independent set can we guarantee?

The seminal work of Ajtai, Komlós and Szemerédi \[[3](#bib.bib3)\], \[[4](#bib.bib4)\] – which simultaneously introduced an early form of the nibble method – showed in this setting that the independence number must be at least Ω⁡((n​log⁡Δ)/Δ)\\Omega((n\\log\\Delta)/\\Delta), improving on the ‘trivial’ bound presented in Section [1](#S1 "1 Introduction ‣ 8The hard-core model in graph theory") by a factor logarithmic in Δ\\Delta. Not long afterwards, Shearer \[[71](#bib.bib71)\] improved this independence number bound by a constant factor to (1\+o⁡(1))​(n​log⁡Δ)/Δ(1+o(1))(n\\log\\Delta)/\\Delta as Δ→∞\\Delta\\to\\infty. If we substitute Δ=k−1\\Delta=k-1 as in the previous paragraph, then we should clearly take n=(1\+o⁡(1))​k2/log⁡kn=(1+o(1))k^{2}/\\log k to derive that R⁡(3,k)≲k2/log⁡kR(3,k)\\lesssim k^{2}/\\log k. Note that these independence number results apply in the more general setting of given *average* degree, though one does not need this additional strength for the Ramsey number bound.

Despite sustained attention from many leading researchers, Shearer’s bound remains asymptotically the state-of-the-art upper bound for R⁡(3,k)R(3,k). The earlier-mentioned work on the triangle-free process (see \[[16](#bib.bib16)\], \[[40](#bib.bib40)\]) shows this to be counterbalanced by a lower bound of the form R⁡(3,k)≳k2/(4​log⁡k)R(3,k)\\gtrsim k^{2}/(4\\log k).

We cannot fail to mention how special the case of forbidding triangles seems to be. As one illustration, Ajtai, Erdős, Komlós and Szemerédi \[[2](#bib.bib2)\] conjectured that every K4K\_{4}\-free graph of nn vertices of maximum degree at most Δ\\Delta must contain an independent set of size Ω⁡((n​log⁡Δ)/Δ)\\Omega((n\\log\\Delta)/\\Delta); however, the best bound is of size Ω⁡((n​log⁡Δ)/(Δ​log⁡log⁡Δ))\\Omega((n\\log\\Delta)/(\\Delta\\log\\log\\Delta)) (see \[[73](#bib.bib73)\]), with the current best asymptotic leading constant in \[[33](#bib.bib33)\].

One of the examples of local occupancy analysis we present gives an alternative derivation, first published in \[[31](#bib.bib31)\], of Shearer’s R⁡(3,k)R(3,k) bound.

### Sphere packing

The sphere packing problem is to determine, for each dimension dd, the density θ⁡(d)\\theta(d) of the densest possible packing of congruent spheres in ℝd\\mathbb{R}^{d}. This is clearly a natural geometric problem, and constitutes a basic question about models of granular materials. The case of dimension d=1d=1 is trivial, and of d=2d=2 elementary, but it seems that every other case is challenging. The optimality of the familiar packing of 3-dimensional spheres that one might use to stack oranges was conjectured by Kepler \[[56](#bib.bib56)\] in 1611 and was proved in 2005 by Hales \[[45](#bib.bib45)\], \[[46](#bib.bib46)\]. The dimensions d=8d=8 and d=24d=24 required another breakthough due to Viazovska \[[76](#bib.bib76)\], \[[27](#bib.bib27)\], but θ⁡(d)\\theta(d) is not known exactly for any other dimension. The handful of packings that are known to be densest arise from lattices, which means that the centres of the spheres are arranged regularly throughout the space ℝd\\mathbb{R}^{d}.

###### Question

Given a collection of non-intersecting congruent spheres in ℝd\\mathbb{R}^{d}, how high can their density in ℝd\\mathbb{R}^{d} be?

The importance of high-dimensional sphere packings, beyond natural geometric curiosity, became apparent through the work of Shannon \[[70](#bib.bib70)\] on coding theory. The centres of a packing of spheres correspond to an error-correcting code for a simple model of communication through a noisy channel, and high-density packings yield codes with better information-carrying capacity. It is easy to prove the so-called ‘Minkowski bound’, that a packing of density at least 2−d2^{-d} is possible, since any maximal packing must have the property that if we double the radii of the spheres, then all of ℝd\\mathbb{R}^{d} is covered. From a graph-theoretic perspective, we can choose a radius rr and consider a graph on ℝd\\mathbb{R}^{d}, where the vertices uu and vv are adjacent if and only if d⁡(u,v)≤2​rd(u,v)\\leq 2r. Independent sets in this graph correspond to packings of non-overlapping spheres of radius rr, and analyzing the density of such packings is formidable, but tractable.

Krivelevich, Litsyn and Vardy \[[60](#bib.bib60)\] studied a discrete subgraph of this infinite graph to match the growth rate Ω⁡(d​2−d)\\Omega(d2^{-d}) of the best lower bounds on θ⁡(d)\\theta(d) known at the time. They discretized the problem by taking the vertices on the integer lattice intersected with a finite cube, and bounded the independence number of the resulting graph in terms of its maximum degree. Using the trivial bound α⁡(G)≥\|V⁡(G)\|/(Δ\+1)\\alpha(G)\\geq\|V(G)\|/(\\Delta+1) recovers the Minkowski bound on θ⁡(d)\\theta(d), but unless the graph is especially dense, this bound is far from tight. One might hope that the graph is triangle-free, which by Shearer’s result mentioned above would yield an improvement by a factor Ω⁡(log⁡Δ)\\Omega(\\log\\Delta) and by a corresponding factor Ω⁡(d)\\Omega(d) in the lower bound on θ⁡(d)\\theta(d), but it seems that taking the vertices suitably close together in ℝd\\mathbb{R}^{d} necessitates some triangles. Fortunately, the graphs considered contain few enough triangles that the desired improvements come from generalizations of the triangle-free independence number bounds to so-called ‘locally sparse’ graphs, which can be proved with the hard-core model.

Inspired by the corresponding finite results, Jenssen, Joos and Perkins \[[50](#bib.bib50)\] studied directly the analogue of the hard-core model on the infinite graph on ℝd\\mathbb{R}^{d}, known as the *hard-sphere model*. They proved that a random packing from this model achieves a density of Ω⁡(d​2−d)\\Omega(d2^{-d}) in expectation, and their techniques evoked the concept of local occupancy that we study here in the continuous setting. The best-known lower bound θ⁡(d)≥Ω⁡(d​2−d​log⁡d)\\theta(d)\\geq\\Omega(d2^{-d}\\log d) is due to Campos, Jenssen, Michelen and Sahasrabudhe \[[24](#bib.bib24)\] and relies on a novel disordered discretization of space, as well as a new lower bound on the independence number of locally sparse graphs. Apart from determining θ⁡(d)\\theta(d), the question of whether dense packings in high dimensions are disordered or lattice-like remains elusive.

### Chromatic number of triangle-free graphs

By a simple greedy algorithm similar to the one for independent sets, where we consider vertices one at a time and assign the least available colour, we see that the chromatic number of a graph of maximum degree Δ\\Delta is at most Δ\+1\\Delta+1. A classic result of Brooks \[[19](#bib.bib19)\] states that this is attained only for graphs containing cliques on Δ\+1\\Delta+1 vertices or odd cycles when Δ=2\\Delta=2. Another way of seeing Brooks’s theorem is that, for Δ≥3\\Delta\\geq 3, we strictly improve upon the greedy bound upon the exclusion of a clique of size more than Δ\\Delta. In 1968, Vizing \[[77](#bib.bib77)\] asked about best chromatic number bounds upon the exclusion of smaller cliques, and triangles, especially.

###### Question

Given a triangle-free graph of maximum degree Δ\\Delta, how large can the chromatic number be?

In general, this problem is very difficult. Even the case Δ=5\\Delta=5 remains open: in 1970, Grünbaum \[[44](#bib.bib44)\] conjectured that there exists some triangle-free 55\-regular graph of chromatic number 55. While others conjectured the opposite (see \[[66](#bib.bib66)\]), it remains open to debate. For other small values of Δ\\Delta, an upper bound of 2​⌈(Δ\+2)/3⌉2\\lceil(\\Delta+2)/3\\rceil is due to Kostochka in 1982 (see \[[49](#bib.bib49), Sec. 4.6\]).

In a remarkable unpublished work in the 1990s, using the nibble method (see Chapter 7), Johansson \[[51](#bib.bib51)\] (see also \[[63](#bib.bib63)\]) showed how in triangle-free graphs the asymptotic extremal behaviour, for large Δ\\Delta, of the chromatic number is aligned to that of the independence number, and showed that the chromatic number may be no larger than O⁡(Δ/log⁡Δ)O(\\Delta/\\log\\Delta). This implies the Ajtai–Komlós–Szemerédi result by taking a largest colour class in an optimal proper colouring.

In a recent conceptual advance, Molloy \[[62](#bib.bib62)\] incorporated the use of the entropy compression method due to Moser \[[64](#bib.bib64)\] into a local randomized recolouring procedure for triangle-free graphs. Not only did he achieve a better bound, of the form (1\+o⁡(1))​Δ/log⁡Δ(1+o(1))\\Delta/\\log\\Delta, but he also discovered a substantially shorter and more elegant proof than Johansson’s. Again, by taking a largest colour class, this chromatic number bound matches the longstanding bound set by Shearer for the independence number, which is at the same time a longstanding bound for the off-diagonal Ramsey numbers R⁡(3,k)R(3,k).

In Molloy’s proof, the local use of a uniformly random partial list colouring is critical, and in fact relies on the spatial Markov property! This is also critical to the local occupancy framework that we outline in this chapter.

### Counting independent sets

At a number theory conference in Banff in 1988, Granville asked for an upper bound on the number of independent sets in an nn\-vertex dd\-regular graph – specifically one of the form 2(1/2\+od​(1))​n2^{(1/2+o\_{d}(1))n}, where the od​(1)o\_{d}(1) term is as d→0d\\to 0. Granville was motivated by a problem due to Cameron \[[22](#bib.bib22)\], who conjectured that the number of subsets of {1,2,…,n}\\{1,2,\\dotsc,n\\} which contain no solutions to x\+y=zx+y=z is at most 2(1/2\+o⁡(1))​n2^{(1/2+o(1))n}. We say that the set AA is *sum-free* if there are no solutions in AA to the equation x\+y=zx+y=z.

The connection between the problems is somewhat subtle. For an Abelian group Γ\\Gamma of size nn and a subset S⊆ΓS\\subseteq\\Gamma, we say that A⊆ΓA\\subseteq\\Gamma is *SS\-free* if the set A\+S={a\+s:a∈A,s∈S}A+S=\\{a+s:a\\in A,s\\in S\\} has an empty intersection with AA. The SS\-free subsets of Γ\\Gamma correspond to independent sets in the *Cayley graph* GSG\_{S} with vertex-set Γ\\Gamma such that xx and yy are adjacent if and only if either x−y∈Sx-y\\in S or y−x∈Sy-x\\in S. Such Cayley graphs are dd\-regular with d=\|S∪(−S)\|d=\|S\\cup(-S)\|. Unless we use addition modulo nn, the set \[n\]\[n\] is not an Abelian group under addition. This technicality can be worked around, but we omit the details.

When \|Γ\|=n\|\\Gamma\|=n, there are at most 2o⁡(n)2^{o(n)} subsets of Γ\\Gamma of size less than log2⁡n\\log\_{2}n, and so it suffices to obtain the bound 2(1/2\+o⁡(1))​n2^{(1/2+o(1))n} on the number of sum-free subsets of Γ\\Gamma of size at least log2⁡n\\log\_{2}n. For each such sum-free subset AA of Γ\\Gamma, let SAS\_{A} be the first log2⁡n\\log\_{2}n elements of AA. Then AA is an SAS\_{A}\-free subset of Γ\\Gamma, and so for each fixed SS we want an upper bound on the number of independent sets in GSG\_{S}, which is regular of degree \|S∪(−S)\|≥log2⁡n\|S\\cup(-S)\|\\geq\\log\_{2}n. Supposing that we have established Granville’s conjectured bound, we have that each SS can arise as the initial segment of at most 2(1/2\+o⁡(1))​n2^{(1/2+o(1))n} sum-free sets AA. The number of possible sets SS is 2o⁡(n)2^{o(n)}, giving the bound 2(1/2\+o⁡(1))​n2^{(1/2+o(1))n} on the number of large sum-free sets, as required.

###### Question

Given a dd\-regular graph on nn vertices, how large can the number of independent sets be?

Several solutions to Cameron’s problem appeared around 1990 (see \[[21](#bib.bib21)\], \[[6](#bib.bib6)\] and an unpublished proof due to Erdős and Granville \[[23](#bib.bib23)\]). But it was Alon \[[6](#bib.bib6)\] who tackled Granville’s problem on independent sets in regular graphs. Alon suggested that a sharper bound is plausible: that when nn is divisible by 2​d2d, the tight upper bound, which is attained by a disjoint union of n/(2​d)n/(2d) copies of the complete bipartite graph Kd,dK\_{d,d}, should be (2d\+1−1)n/(2​d)(2^{d+1}-1)^{n/(2d)}. With a different motivation, related to statistical physics and phase transitions of the hard-core model, Kahn \[[52](#bib.bib52)\] developed the so-called ‘entropy method’ and established this bound in the case of bipartite regular graphs. Later, Zhao \[[79](#bib.bib79)\] reduced the general case to the bipartite case, thereby settling the problem for all regular graphs. These results were extended to bounds on the partition function of the hard-core model and to more general weighted counting problems by Kahn \[[53](#bib.bib53)\] and Galvin and Tetali \[[42](#bib.bib42)\].

For the hard-core model, the results above were strengthened to bounds on the expected size of the independent set by Davies, Jenssen, Perkins and Roberts \[[30](#bib.bib30)\]. Their method readily incorporated local structure, which offers advantages in some settings. Their methods could be applied to triangle-free graphs (see \[[31](#bib.bib31)\]) to produce independence number bounds analogous to Shearer’s. In fact, Shearer knew that the hard-core model could be used in this way and presented his work at the 1998 SIAM annual meeting and conference on discrete mathematics held in Toronto \[[74](#bib.bib74)\]. One of the open problems that Shearer highlighted was the question of whether the analysis of the hard-core model could provide an efficient algorithm for constructing independent sets of the size certified by the method and, through the work of Molloy \[[62](#bib.bib62)\] and Bonamy, Kelly, Nelson and Postle \[[17](#bib.bib17)\], these threads were finally united in the form of local occupancy (see \[[35](#bib.bib35)\]).

## 3 Random independent sets: a balancing act

Our objective in this section is to motivate how various interesting local properties of the hard-core model at fugacity λ\\lambda lead naturally to nice bounds on the occupancy fraction, the independence number and the fractional chromatic number, subject to an analytic optimization in terms of λ\\lambda and the maximum degree. We remark that, while the power to optimize over λ\\lambda is handy, the specialization to the uniform case λ=1\\lambda=1 already contains much of the important intuition. We have given a hint of this line of reasoning in Section [1](#S1 "1 Introduction ‣ 8The hard-core model in graph theory"), but we now provide extra detail and intuition.

In this, we draw some important approaches close together, including those of Shearer \[[73](#bib.bib73)\], Alon \[[7](#bib.bib7)\], Molloy and Reed \[[63](#bib.bib63)\], and a few later works involving the authors (\[[31](#bib.bib31)\], \[[35](#bib.bib35)\], \[[36](#bib.bib36)\], \[[33](#bib.bib33)\]).

Here follow some standing assumptions for this section.

- •

  G=(V,E)G=(V,E) is a graph of maximum degree Δ\\Delta.

- •

  ℐ=ℐ⁡(G)\\mathcal{I}=\\mathcal{I}(G) is the collection of independent sets in GG (including ∅\\varnothing).

- •

  For a fixed λ\>0\\lambda\>0, XX is chosen randomly from ℐ\\mathcal{I} according to the following distribution: for any I∈ℐI\\in\\mathcal{I},

|  | ℙ⁡(X=I)=λ\|I\|∑J∈ℐλ\|J\|.\\displaystyle\\mathbb{P}(X=I)=\\frac{\\lambda^{\|I\|}}{\\sum\_{J\\in\\mathcal{I}}\\lambda^{\|J\|}}. |  |
| --- | --- | --- |

As we mentioned earlier, this distribution over ℐ\\mathcal{I} is known as the hard-core model on GG at fugacity λ\\lambda, and we refer to the normalizing factor

|  | ZG=ZG​(λ)=∑J∈ℐλ\|J\|Z\_{G}=Z\_{G}(\\lambda)=\\sum\_{J\\in\\mathcal{I}}\\lambda^{\|J\|} |  |
| --- | --- | --- |

as its partition function.

It is meaningful to observe that the derivative of this function satisfies

 | λ​ZG′​(λ)=∑J∈ℐ\|J\|​λ\|J\| and so 𝔼​\|X\|=λ​ZG′​(λ)ZG​(λ).\\lambda Z\_{G}^{\\prime}(\\lambda)={\\sum\_{J\\in\\mathcal{I}}\|J\|\\lambda^{\|J\|}}\\hskip 10\.00002pt\\text{ and so }\\hskip 10\.00002pt\\mathbb{E}\|X\|=\\frac{\\lambda Z\_{G}^{\\prime}(\\lambda)}{Z\_{G}(\\lambda)}. |  | (8.3)

Many of the methods that we describe here take advantage of an elegant Markovian property of the hard-core model, which allows us to isolate our considerations between different parts of the graph. Suppose that we want to know how XX is distributed with respect to the subgraph G⁡\[A\]G\[A\] induced by some subset A⊆VA\\subseteq V. Of course, if we expose XX outside of AA, then we must exclude consideration of those vertices in AA that have some neighbour (external to AA) occupied by XX. The spatial Markov property asserts that it is sufficient to independently instantiate the distribution on those vertices in AA that remain, the so-called *externally uncovered vertices* in AA. That assertion is formalized in the following result.

###### Theorem 3\.1 (Spatial Markov property of the hard-core model)

For any A⊆VA\\subseteq V, X∩AX\\cap A is distributed according to the hard-core model on the (random) graph FA=G⁡\[A∖N⁡(X∖A)\]F\_{A}=G\[A\\setminus N(X\\setminus A)\] at fugacity λ\\lambda.

To see this, let I0I\_{0} be an arbitrary independent set of G⁡\[V∖A\]G\[V\\setminus A\], and let us condition on the event that X∖A=I0X\\setminus A=I\_{0}. It follows that X∩AX\\cap A is a subset of A∖N⁡(I0)A\\setminus N(I\_{0}), and indeed is an independent set in G⁡\[A∖N⁡(I0)\]=FAG\[A\\setminus N(I\_{0})\]=F\_{A}. For any independent set I1I\_{1} in FAF\_{A}, we have

|  | ℙ⁡(CLOSE\\displaystyle\\mathbb{P}( | OPENX∩A=I1∣X∖A=I0)\\displaystyle X\\cap A=I\_{1}\\mid X\\setminus A=I\_{0}) |  |
| --- | --- | --- | --- |
|  |  | =ℙ⁡(X=I0∪I1∧X∖A=I0)ℙ⁡(X∖A=I0)=ℙ⁡(X=I0∪I1)ℙ⁡(X∖A=I0)\\displaystyle=\\frac{\\mathbb{P}(X=I\_{0}\\cup I\_{1}\\wedge X\\setminus A=I\_{0})}{\\mathbb{P}(X\\setminus A=I\_{0})}=\\frac{\\mathbb{P}(X=I\_{0}\\cup I\_{1})}{\\mathbb{P}(X\\setminus A=I\_{0})} |  |
|  |  | =λ\|I0∪I1\|ZG​(λ)⋅ZG​(λ)∑J∈ℐ⁡(FA)λ\|J∪I0\|=λ\|I1\|∑J∈ℐ⁡(FA)λ\|J\|,\\displaystyle=\\frac{\\lambda^{\|I\_{0}\\cup I\_{1}\|}}{Z\_{G}(\\lambda)}\\cdot\\frac{Z\_{G}(\\lambda)}{\\sum\_{J\\in\\mathcal{I}(F\_{A})}\\lambda^{\|J\\cup I\_{0}\|}}=\\frac{\\lambda^{\|I\_{1}\|}}{\\sum\_{J\\in\\mathcal{I}(F\_{A})}\\lambda^{\|J\|}}, |  |

and this completes the proof of Theorem [3\.1](#S3.Thmtheorem1 "Theorem 3.1 (Spatial Markov property of the hard-core model) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") because ZFA​(λ)=∑J∈ℐ⁡(FA)λ\|J\|Z\_{F\_{A}}(\\lambda)=\\sum\_{J\\in\\mathcal{I}(F\_{A})}\\lambda^{\|J\|}.

We can now derive a straightforward corollary.

###### Corollary

For any A⊆VA\\subseteq V, the following hold for FA=G⁡\[A∖N⁡(X∖A)\]F\_{A}=G\[A\\setminus N(X\\setminus A)\]:

 | ℙ⁡(X∩A=∅)=𝔼​1ZFA​(λ) and 𝔼​\|X∩A\|=𝔼​λ​ZFA′​(λ)ZFA​(λ).\\displaystyle\\mathbb{P}(X\\cap A=\\varnothing)=\\mathbb{E}\\frac{1}{Z\_{F\_{A}}(\\lambda)}\\hskip 10\.00002pt\\text{ and }\\hskip 10\.00002pt\\mathbb{E}\|X\\cap A\|=\\mathbb{E}\\frac{\\lambda Z\_{F\_{A}}^{\\prime}(\\lambda)}{Z\_{F\_{A}}(\\lambda)}. |  | (8.4)

For this derivation, we let A0A\_{0} be an arbitrary subset of AA, and we condition on the event that A∖N⁡(X∖A)=A0A\\setminus N(X\\setminus A)=A\_{0}. By Theorem [3\.1](#S3.Thmtheorem1 "Theorem 3.1 (Spatial Markov property of the hard-core model) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), we have

|  | ℙ⁡(X∩A=∅∣A∖N⁡(X∖A)=A0)\\displaystyle\\mathbb{P}(X\\cap A=\\varnothing\\mid A\\setminus N(X\\setminus A)=A\_{0}) | =1ZG⁡\[A0\]​(λ)​ and\\displaystyle=\\frac{1}{Z\_{G\[A\_{0}\]}(\\lambda)}\\text{ and} |  |
| --- | --- | --- | --- |
|  | 𝔼⁡\[\|X∩A\|∣A∖N⁡(X∖A)=A0\]\\displaystyle\\mathbb{E}\[\|X\\cap A\|\\mid A\\setminus N(X\\setminus A)=A\_{0}\] | =λ​ZG⁡\[A0\]′​(λ)ZG⁡\[A0\]​(λ).\\displaystyle=\\frac{\\lambda Z\_{G\[A\_{0}\]}^{\\prime}(\\lambda)}{Z\_{G\[A\_{0}\]}(\\lambda)}. |  |

It follows that

|  | ℙ⁡(X∩A=∅)\\displaystyle\\mathbb{P}(X\\cap A=\\varnothing) | =∑A0⊆A1ZG⁡\[A0\]​(λ)​ℙ​(A∖N⁡(X∖A)=A0)=𝔼​1ZFA​(λ)​ and\\displaystyle=\\sum\_{A\_{0}\\subseteq A}\\frac{1}{Z\_{G\[A\_{0}\]}(\\lambda)}\\mathbb{P}(A\\setminus N(X\\setminus A)=A\_{0})=\\mathbb{E}\\frac{1}{Z\_{F\_{A}}(\\lambda)}\\text{ and} |  |
| --- | --- | --- | --- |
|  | 𝔼​\|X∩A\|\\displaystyle\\mathbb{E}\|X\\cap A\| | =∑A0⊆Aλ​ZG⁡\[A0\]′​(λ)ZG⁡\[A0\]​(λ)​ℙ​(A∖N⁡(X∖A)=A0)=𝔼​λ​ZFA′​(λ)ZFA​(λ),\\displaystyle=\\sum\_{A\_{0}\\subseteq A}\\frac{\\lambda Z\_{G\[A\_{0}\]}^{\\prime}(\\lambda)}{Z\_{G\[A\_{0}\]}(\\lambda)}\\mathbb{P}(A\\setminus N(X\\setminus A)=A\_{0})=\\mathbb{E}\\frac{\\lambda Z\_{F\_{A}}^{\\prime}(\\lambda)}{Z\_{F\_{A}}(\\lambda)}, |  |

as required for the corollary.

We note for u∈Vu\\in V that, by taking A={u}A=\\{u\\}, we can also deduce from the spatial Markov property that

|  | ℙ⁡(u∈X∣X∩N⁡(u)=∅)=λ1\+λ,\\displaystyle\\mathbb{P}(u\\in X\\mid X\\cap N(u)=\\varnothing)=\\frac{\\lambda}{1+\\lambda}, |  |
| --- | --- | --- |

which is as claimed in Section [1](#S1 "1 Introduction ‣ 8The hard-core model in graph theory"). It follows from ([8\.4](#S3.E4 "In Corollary ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")) with A=N⁡(u)A=N(u) that

|  | ℙ⁡(u∈X)=λ1\+λ​𝔼​1ZFN⁡(u)​(λ).\\displaystyle\\mathbb{P}(u\\in X)=\\frac{\\lambda}{1+\\lambda}\\mathbb{E}\\frac{1}{Z\_{F\_{N(u)}}(\\lambda)}. |  |
| --- | --- | --- |

Therefore, what equation ([8\.4](#S3.E4 "In Corollary ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")) suggests is that in order to establish conditions of the form in ([8\.1](#S1.E1 "In A toy example ‣ 1 Introduction ‣ 8The hard-core model in graph theory")), it is useful to understand the local behaviour of the hard-core model. In particular, we want to understand ZF​(λ)Z\_{F}(\\lambda) for induced neighbourhood subgraphs FF in GG, that is, for the induced subgraphs FF of G⁡\[N⁡(u)\]G\[N(u)\] for u∈Vu\\in V. These remarks motivate the following definition, which is central to the chapter.

###### Key Definition

Given λ,β,γ\>0\\lambda,\\beta,\\gamma\>0, if XX has the hard-core distribution on GG at fugacity λ\\lambda, then we say XX satisfies local (β,γ)(\\beta,\\gamma)\-occupancy if the following holds. For each u∈Vu\\in V,

 | β​λ1\+λ​1ZF​(λ)\+γ​λ​ZF′​(λ)ZF​(λ)≥1\\displaystyle\\beta\\frac{\\lambda}{1+\\lambda}\\frac{1}{Z\_{F}(\\lambda)}+\\gamma\\frac{\\lambda Z\_{F}^{\\prime}(\\lambda)}{Z\_{F}(\\lambda)}\\geq 1 |  | (8.5)

for each induced subgraph FF of the subgraph G⁡\[N⁡(u)\]G\[N(u)\] induced by the neighbourhood N⁡(u)N(u) of uu.

In the next section, we give some examples of how we can find more tailored choices for (β,γ)(\\beta,\\gamma) than the ones in Section [1](#S1 "1 Introduction ‣ 8The hard-core model in graph theory"), given various local structural assumptions on GG.

###### Theorem 3\.2

If XX has local (β,γ)(\\beta,\\gamma)\-occupancy, then the following hold.

1. (a)

   (Local occupancy for fractional colouring) For each subset B⊆VB\\subseteq V, there is a distribution over the collection ℐ⁡(G⁡\[B\])\\mathcal{I}(G\[B\]) of independent sets of the subgraph G⁡\[B\]G\[B\] of GG induced by BB such that, writing XBX\_{B} for the random independent set, it holds for all u∈Bu\\in B that

|  | β​ℙ​(u∈XB)\+γ​𝔼​\|XB∩NG⁡\[B\]​(u)\|≥1.\\displaystyle\\beta\\mathbb{P}(u\\in X\_{B})+\\gamma\\mathbb{E}\|X\_{B}\\cap N\_{G\[B\]}(u)\|\\geq 1\. |  |
| --- | --- | --- |

2. (b)

   (Local occupancy for occupancy fraction) If uu is a vertex chosen independently and uniformly at random from VV, then

|  | 𝔼u​\[β​ℙ​(u∈X)\+γ​𝔼​\|X∩N⁡(u)\|\]≥1.\\displaystyle\\mathbb{E}\_{u}\\left\[\\beta\\mathbb{P}(u\\in X)+\\gamma\\mathbb{E}\|X\\cap N(u)\|\\right\]\\geq 1\. |  |
| --- | --- | --- |

For part [(a)](#S3.I2.i1 "item (a) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), we choose the distribution of XBX\_{B} as the hard-core model on G⁡\[B\]G\[B\] at fugacity λ\\lambda. With FF chosen as G​\[NG⁡\[B\]​(u)\]G\[N\_{G\[B\]}(u)\], it is an induced subgraph of G⁡\[N⁡(u)\]G\[N(u)\]. Since ([8\.4](#S3.E4 "In Corollary ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")) and the accompanying remarks also apply to XBX\_{B} by our assumption on XX, we derive the inequality immediately from condition ([8\.5](#S3.E5 "In Key Definition ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")). Part [(b)](#S3.I2.i2 "item (b) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") follows similarly from ([8\.4](#S3.E4 "In Corollary ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")) and the accompanying remarks, where we take FF to be the entire neighbourhood subgraph G⁡\[N⁡(u)\]G\[N(u)\], and then average over the choice of uu.

Of the conditions of the Key Definition, Theorem [3\.2](#S3.Thmtheorem2 "Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")[(a)](#S3.I2.i1 "item (a) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") and Theorem [3\.2](#S3.Thmtheorem2 "Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")[(b)](#S3.I2.i2 "item (b) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), the first is the strongest while the third is in a sense the weakest. However, in practice our local optimization analyses in the hard-core model do not yield any different values for β\\beta and γ\\gamma when we target these conditions separately. In fact, it is the resemblance between these conditions that lies at the root of this chapter. Thus, in an obvious abuse, we may refer to any of these three conditions as verifying local (β,γ)(\\beta,\\gamma)\-occupancy for the distribution of XX.

The reason, however, for making explicit these three versions of local occupancy is that they lead to three different implications for the global (independent set) structure of GG. Moreover, whereas we have assumed throughout the section that XX has the hard-core distribution, the assertions in parts [(a)](#S3.I2.i1 "item (a) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") and [(b)](#S3.I2.i2 "item (b) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") of Theorem [3\.2](#S3.Thmtheorem2 "Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") are the essential hypotheses for the conclusions of the following two results. In other words, for these results, we do not in principle need that XX be distributed according to the hard-core model.

Let us now see how the weakest of these three conditions yields a lower bound on 𝔼​\|X\|\\mathbb{E}\|X\|, the expected number of vertices of GG occupied by XX. We frequently refer to 𝔼​\|X\|/\|V\|\\mathbb{E}\|X\|/\|V\| as the occupancy fraction, and we write αG​(λ)\\alpha\_{G}(\\lambda) for this value when XX has the hard-core distribution. Note also that the independence number α⁡(G)\\alpha(G) of GG satisfies α⁡(G)≥𝔼​\|X\|\\alpha(G)\\geq\\mathbb{E}\|X\|, by the probabilistic method.

###### Theorem 3\.3 (Occupancy fraction via local occupancy)

If XX satisfies local (β,γ)(\\beta,\\gamma)\-occupancy for some β,γ\>0\\beta,\\gamma\>0 in the sense of Theorem [3\.2](#S3.Thmtheorem2 "Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")[(b)](#S3.I2.i2 "item (b) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), then

|  | 𝔼​\|X\|\|V\|≥1β\+γ​Δ.\\frac{\\mathbb{E}\|X\|}{\|V\|}\\geq\\frac{1}{\\beta+\\gamma\\Delta}. |  |
| --- | --- | --- |

To see this result, note that, by the condition in Theorem [3\.2](#S3.Thmtheorem2 "Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")[(b)](#S3.I2.i2 "item (b) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), the sum of

|  | β​ℙ​(u∈X)\+γ​𝔼​\|X∩N⁡(u)\|\\beta\\mathbb{P}(u\\in X)+\\gamma\\mathbb{E}\|X\\cap N(u)\| |  |
| --- | --- | --- |

over all u∈Vu\\in V is at least \|V\|\|V\|. Moreover, this sum is

|  | β​∑uℙ⁡(u∈X)\+γ​∑u∑v∼uℙ⁡(v∈X)≤β​𝔼​\|X\|\+γ​Δ​𝔼​\|X\|,\\displaystyle\\beta\\sum\_{u}\\mathbb{P}(u\\in X)+\\gamma\\sum\_{u}\\sum\_{v\\sim u}\\mathbb{P}(v\\in X)\\leq\\beta\\mathbb{E}\|X\|+\\gamma\\Delta\\mathbb{E}\|X\|, |  |
| --- | --- | --- |

where the inequality holds because each vertex vv appears at most Δ\\Delta times in the double sum. Rearranging then yields the desired result.

While the occupancy fraction bound is a simple application of local occupancy, it is a crucial aspect of the technique, because in some settings we can prove that the given bound is asymptotically tight. This is not necessarily true for applications to the independence number or to the (fractional) chromatic number. Another important point is that, since larger values of λ\\lambdas bias to larger independent sets, the expectation 𝔼​\|X\|\\mathbb{E}\|X\| is monotone increasing in λ\\lambda for any fixed graph (see \[[31](#bib.bib31), Prop. 1\]), but the quantity 1/(β\+γ​Δ)1/(\\beta+\\gamma\\Delta) with which we bound it might not be. One reason that the case of triangle-free graphs is more subtle and challenging than the general case described in Section [1](#S1 "1 Introduction ‣ 8The hard-core model in graph theory") is precisely this behaviour of β\+γ​Δ\\beta+\\gamma\\Delta as λ\\lambda varies.

We next show how the second of these three conditions – the one that most closely matches ([8\.1](#S1.E1 "In A toy example ‣ 1 Introduction ‣ 8The hard-core model in graph theory")) – yields an upper bound on the fractional chromatic number of GG.

Although there are several equivalent definitions of fractional colouring, we prefer a probabilistic one, in terms of uniform occupancy. A fractional kk\-colouring of GG is a distribution over ℐ\\mathcal{I} for which it holds that ℙ⁡(u∈Xf)≥1/k\\mathbb{P}(u\\in X\_{f})\\geq 1/k for each u∈Vu\\in V, where XfX\_{f} denotes the random independent set. Note that by summing this over all u∈Vu\\in V, we have 𝔼​\|Xf\|≥\|V\|/k\\mathbb{E}\|X\_{f}\|\\geq\|V\|/k. The fractional chromatic number χf​(G)\\chi\_{f}(G) is the least kk for which GG admits a fractional kk\-colouring. Note also that one can see fractional colouring as a relaxation of usual proper colouring, with χf​(G)≤χ⁡(G)\\chi\_{f}(G)\\leq\\chi(G) always, by noting the simple fractional χ⁡(G)\\chi(G)\-colouring that selects uniformly from one of the χ⁡(G)\\chi(G) independent sets induced by an optimal proper colouring of GG.

###### Theorem 3\.4 (Fractional chromatic number via local occupancy)

If XX satisfies local (β,γ)(\\beta,\\gamma)\-occupancy for some β,γ\>0\\beta,\\gamma\>0 in the sense of Theorem [3\.2](#S3.Thmtheorem2 "Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")[(a)](#S3.I2.i1 "item (a) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), then

|  | χf​(G)≤β\+γ​Δ.\\chi\_{f}(G)\\leq\\beta+\\gamma\\Delta. |  |
| --- | --- | --- |

To see how this result holds, let us write kk for the desired bound β\+γ​Δ\\beta+\\gamma\\Delta. We proceed to build up a fractional colouring w{w} in several iterations, and we write w⁡(I){w}(I) for the probability mass assigned to the independent set II and w⁡(u){w}(u) for the total probability mass ∑I∈ℐ,I∋uw⁡(I)\\sum\_{I\\in\\mathcal{I},I\\ni u}{w}(I) assigned to independent sets containing the vertex uu. Through the iterations, w{w} is a partial fractional kk\-colouring of GG, in the sense of not yet having satisfied the condition that w⁡(u)≥1/k{w}(u)\\geq 1/k for all u∈Vu\\in V, while the total weight w⁡(G)=∑I∈ℐw⁡(I){w}(G)=\\sum\_{I\\in\\mathcal{I}}{w}(I) over ℐ\\mathcal{I} remains at most 11. The idea is to accrue probability mass to the independent sets according to XV⁡(H)X\_{V(H)}, for the relevant induced subgraph HH of GG, until the mass containing some vertex is 1/k1/k, whereupon we remove that vertex from HH and continue. This idea is made precise in Algorithm [1](#alg1 "Algorithm 1 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory").

Algorithm 1 The greedy fractional colouring algorithm

 for I∈ℐI\\in\\mathcal{I} do

  w⁡(I)←0{w}(I)\\leftarrow 0

 end for

 H←GH\\leftarrow G

 while \|V⁡(H)\|\>0\|V(H)\|\>0 do

  τ←min⁡{minu∈V⁡(H)⁡1/k−w⁡(u)ℙ⁡(u∈XV⁡(H)),minu∈V⁡(H)⁡β\+γ​deg⁡(u)k−w⁡(G)}\\displaystyle\\tau\\leftarrow\\min\\left\\{\\min\_{u\\in V(H)}\\frac{1/k-{w}(u)}{\\mathbb{P}(u\\in X\_{V(H)})},\\min\_{u\\in V(H)}\\frac{\\beta+\\gamma\\deg(u)}{k}-{w}(G)\\right\\}

  for I∈ℐ⁡(H)I\\in\\mathcal{I}(H) do

   w⁡(I)←w⁡(I)\+ℙ⁡(XV⁡(H)=I)​τ{w}(I)\\leftarrow{w}(I)+\\mathbb{P}(X\_{V(H)}=I)\\tau

  end for

  H←H−{u∈V⁡(H):w⁡(u)=1/k}H\\leftarrow H-\\{u\\in V(H):{w}(u)=1/k\\}

 end while

As far as we are aware, Algorithm [1](#alg1 "Algorithm 1 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") was first given in \[[63](#bib.bib63), pp. 244–246\], in a slightly more specialized context, which we also discuss later in this chapter.

It remains to prove that Algorithm [1](#alg1 "Algorithm 1 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") builds the desired fractional kk\-colouring of GG. For the analysis, we index the iterations: for i=0,1,…i=0,1,\\dots, let HiH\_{i}, wi{w}\_{i} and τi\\tau\_{i} denote the corresponding HH, w{w} and τ\\tau in the iith iteration of the ‘while’ loop of Algorithm [1](#alg1 "Algorithm 1 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), prior to updating the sequence. Writing Vi=V⁡(Hi)V\_{i}=V(H\_{i}) for brevity, we note that V=V0⊇V1⊇V2⊇⋯V=V\_{0}\\supseteq V\_{1}\\supseteq V\_{2}\\supseteq\\cdots. We also have wi\+1​(v)=∑k=0iℙ⁡(v∈XVk)​τk{w}\_{i+1}(v)=\\sum\_{k=0}^{i}\\mathbb{P}(v\\in X\_{V\_{k}})\\tau\_{k} for any v∈Viv\\in V\_{i}, and wi\+1​(G)=∑k=0iτk{w}\_{i+1}(G)=\\sum\_{k=0}^{i}\\tau\_{k}.

By the choice of τi\\tau\_{i}, if there is some u∈Viu\\in V\_{i} (that is, with wi​(u)\<1/k{w}\_{i}(u)\<1/k), then wi\+1​(G)≤(β\+γ​deg⁡(u))/k≤1{w}\_{i+1}(G)\\leq(\\beta+\\gamma\\deg(u))/k\\leq 1. So we need only show that Algorithm [1](#alg1 "Algorithm 1 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") terminates, and to do so, it suffices to show that Vi∖Vi\+1≠∅V\_{i}\\setminus V\_{i+1}\\neq\\varnothing for all ii. Now if

|  | τi=minu∈Vi⁡1/k−wi​(u)ℙ⁡(u∈XVi),\\tau\_{i}=\\min\_{u\\in V\_{i}}\\frac{1/k-{w}\_{i}(u)}{\\mathbb{P}(u\\in X\_{V\_{i}})}\\,, |  |
| --- | --- | --- |

then there must be some vertex u∈Viu\\in V\_{i} for which wi​(u)\<1/k{w}\_{i}(u)\<1/k and wi\+1​(u)=1/k{w}\_{i+1}(u)=1/k, and so u∈Vi∖Vi\+1u\\in V\_{i}\\setminus V\_{i+1} and the result follows. We may therefore assume that there is some vertex u∈Viu\\in V\_{i} for which τi=(β\+γ​deg⁡(u))/k−wi​(G)\\tau\_{i}=(\\beta+\\gamma\\deg(u))/k-{w}\_{i}(G), and so wi\+1​(G)=(β\+γ​deg⁡(u))/k{w}\_{i+1}(G)=(\\beta+\\gamma\\deg(u))/k.

For any j∈{0,1,…,i}j\\in\\{0,1,\\dots,i\\}, we know by our assumption of the condition in Theorem [3\.2](#S3.Thmtheorem2 "Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), part [(a)](#S3.I2.i1 "item (a) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), that

|  | β​ℙ​(u∈XVj)\+γ​𝔼​\|XVj∩NHj​(u)\|≥1,\\beta\\mathbb{P}(u\\in X\_{V\_{j}})+\\gamma\\mathbb{E}\|X\_{V\_{j}}\\cap N\_{H\_{j}}(u)\|\\geq 1\\,, |  |
| --- | --- | --- |

and so

|  | β​ℙ​(u∈XVj)​τj\+γ​∑z∈NHj​(u)ℙ⁡(z∈XVj)​τj≥τj.\\beta\\mathbb{P}(u\\in X\_{V\_{j}})\\tau\_{j}+\\gamma\\sum\_{z\\in N\_{H\_{j}}(u)}\\mathbb{P}(z\\in X\_{V\_{j}})\\tau\_{j}\\geq\\tau\_{j}. |  |
| --- | --- | --- |

By summing the last inequality over all such jj and using the above identities for wi\+1{w}\_{i+1}, we obtain

|  | β\+γ​deg⁡(u)k=wi\+1​(G)≤β​wi\+1​(u)\+γ​∑z∈NG​(u)wi\+1​(z).\\displaystyle\\frac{\\beta+\\gamma\\deg(u)}{k}={w}\_{i+1}(G)\\leq\\beta{w}\_{i+1}(u)+\\gamma\\sum\_{z\\in N\_{G}(u)}{w}\_{i+1}(z). |  |
| --- | --- | --- |

Note that the choice of τi\\tau\_{i} ensures that the weights wi\+1​(z){w}\_{i+1}(z) do not exceed 1/k1/k, and so the right-hand side above is at most

|  | β​wi\+1​(u)\+γ​deg⁡(u)k.\\displaystyle\\beta{w}\_{i+1}(u)+\\frac{\\gamma\\deg(u)}{k}. |  |
| --- | --- | --- |

This gives β​wi\+1​(u)≥β/k\\beta{w}\_{i+1}(u)\\geq\\beta/k, and so wi\+1​(u)=1/k{w}\_{i+1}(u)=1/k. This means that u∈Vi∖Vi\+1u\\in V\_{i}\\setminus V\_{i+1}, as required for Theorem [3\.4](#S3.Thmtheorem4 "Theorem 3.4 (Fractional chromatic number via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory").

Later in this chapter, we show how the strongest of the local occupancy conditions, in the Key Definition, together with some mild additional technical conditions, yields an upper bound of roughly β\+γ​Δ\\beta+\\gamma\\Delta on the (list) chromatic number χ⁡(G)\\chi(G) of GG.

In all three cases (the occupancy fraction, the fractional chromatic number and the chromatic number), we reduce the main task of finding good bounds to the following minimization:

|  | minimize | β\+γ​Δ\\displaystyle\\hskip 20\.00003pt\\beta+\\gamma\\Delta |  |
| --- | --- | --- | --- |
|  | subject to | XX satisfies local (β,γ)(\\beta,\\gamma)\-occupancy |  |

It is natural to carry out such an optimization task under some local sparsity assumption on GG, and in the next section we give a few representative examples.

## 4 Local occupancy examples

We begin this section by pointing out that the strongest form of local occupancy holds in the general setting discussed in Section [1](#S1 "1 Introduction ‣ 8The hard-core model in graph theory").

###### Theorem 4\.1

For every λ\>0\\lambda\>0, the hard-core model at fugacity λ\\lambda on any graph GG satisfies local (β,γ)(\\beta,\\gamma)\-occupancy with β=1\+1/λ\\beta=1+1/\\lambda and γ=1\\gamma=1.

To see this, let uu be a vertex of GG and let F⊆G⁡\[N⁡(u)\]F\\subseteq G\[N(u)\]. Then with β=1\+1/λ\\beta=1+1/\\lambda and γ=1\\gamma=1, we want to show that 1\+λ​ZF′​(λ)≥ZF​(λ)1+\\lambda Z^{\\prime}\_{F}(\\lambda)\\geq Z\_{F}(\\lambda). But this follows from the fact that ZF​(λ)Z\_{F}(\\lambda) is a polynomial with non-negative coefficients such that ZF​(0)=1Z\_{F}(0)=1, establishing the theorem. Note that equality holds only when ZF​(λ)Z\_{F}(\\lambda) is of degree at most 1\.

By Theorem [3\.3](#S3.Thmtheorem3 "Theorem 3.3 (Occupancy fraction via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), we can also conclude from Theorem [4\.1](#S4.Thmtheorem1 "Theorem 4.1 ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory") that the hard-core model on GG has occupancy fraction at least 1/(1\+1/λ\+Δ)1/(1+1/\\lambda+\\Delta), where Δ\\Delta is the maximum degree of GG. As we noted in Section [1](#S1 "1 Introduction ‣ 8The hard-core model in graph theory"), this bound is attained for the complete graph KΔ\+1K\_{\\Delta+1}, and so no choice of (β,γ)(\\beta,\\gamma) in Theorem [4\.1](#S4.Thmtheorem1 "Theorem 4.1 ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory") yields a strictly smaller value of β\+γ​Δ\\beta+\\gamma\\Delta.

### Triangle-free graphs

Further examples of local occupancy require the *Lambert WW\-function*, which is the inverse of the function x↦x​exx\\mapsto xe^{x}. We exclusively use the real branch of WW defined on \[−1,∞)\[-1,\\infty) and require the basic property that W⁡(x)=log⁡x−log⁡log⁡x\+o⁡(1)W(x)=\\log x-\\log\\log x+o(1) as x→∞x\\to\\infty (see, for example, \[[29](#bib.bib29)\]).

###### Theorem 4\.2

For any λ\>0\\lambda\>0 and γ\>0\\gamma\>0, the hard-core model at fugacity λ\\lambda on any triangle-free graph satisfies local (β,γ)(\\beta,\\gamma)\-occupancy when

|  | β=γ​(1\+λ)(1\+λ)/(γ​λ)e​log⁡(1\+λ).\\beta=\\frac{\\gamma{(1+\\lambda)}^{(1+\\lambda)/(\\gamma\\lambda)}}{e\\log(1+\\lambda)}. |  |
| --- | --- | --- |

Moreover, for d\>0d\>0, the choice

|  | γ=1\+λλ​log⁡(1\+λ)1\+W⁡(d​log⁡(1\+λ))\\gamma=\\frac{1+\\lambda}{\\lambda}\\frac{\\log(1+\\lambda)}{1+W(d\\log(1+\\lambda))} |  |
| --- | --- | --- |

minimizes β\+γ​d\\beta+\\gamma d and yields

|  | β\+γ​d=1\+λλ​d​log⁡(1\+λ)W⁡(d​log⁡(1\+λ)).\\beta+\\gamma d=\\frac{1+\\lambda}{\\lambda}\\frac{d\\log(1+\\lambda)}{W(d\\log(1+\\lambda))}. |  |
| --- | --- | --- |

In the limit as d→∞d\\to\\infty, provided that λ=o⁡(1)\\lambda=o(1) with log⁡(1/λ)=o⁡(log⁡d)\\log(1/\\lambda)=o(\\log d) (such as when λ=1/log⁡d\\lambda=1/\\log d), we have β\+γ​d∼d/log⁡d\\beta+\\gamma d\\sim d/\\log d.

It is important to note that the above expression for β\+γ​d\\beta+\\gamma d is not monotone in λ\\lambda. If we are interested in the best asymptotic value as d→∞d\\to\\infty, then we are forced to consider λ→0\\lambda\\to 0 so that the factor 1\+λλ​log⁡(1\+λ)\\frac{1+\\lambda}{\\lambda}\\log(1+\\lambda) is 1−o⁡(1)1-o(1), but we also need that λ\\lambda does not vanish so fast so that W⁡(d​log⁡(1\+λ))=o⁡(log⁡d)W(d\\log(1+\\lambda))=o(\\log d). Any choice of λ=o⁡(1)\\lambda=o(1) with log⁡(1/λ)=o⁡(log⁡d)\\log(1/\\lambda)=o(\\log d) suffices, such as λ=1/log⁡d\\lambda=1/\\log d.

Let us now see why Theorem [4\.2](#S4.Thmtheorem2 "Theorem 4.2 ‣ Triangle-free graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory") holds. In a triangle-free graph GG, the neighbourhood of any vertex is an independent set, and so it suffices to verify the condition of the Key Definition when FF is an edgeless graph on yy vertices, 0≤y≤Δ0\\leq y\\leq\\Delta. In this case, ZF​(λ)=(1\+λ)yZ\_{F}(\\lambda)=(1+\\lambda)^{y} and λ​ZF′​(λ)/ZF​(λ)=y​λ/(1\+λ)\\lambda Z\_{F}^{\\prime}(\\lambda)/Z\_{F}(\\lambda)=y\\lambda/(1+\\lambda). Thus, the left-hand side of the inequality ([8\.5](#S3.E5 "In Key Definition ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")) is the smooth function

|  | g​(y)=λ1\+λ​(β(1\+λ)y\+γ​y).g(y)=\\frac{\\lambda}{1+\\lambda}\\left(\\frac{\\beta}{(1+\\lambda)^{y}}+\\gamma y\\right). |  |
| --- | --- | --- |

It is straightforward to verify that when β≥0\\beta\\geq 0, gg is convex on the domain y≥0y\\geq 0, because

|  | g′′​(y)=β​λ(1\+λ)1\+y​(log⁡(1\+λ))2≥0.g^{\\prime\\prime}(y)=\\frac{\\beta\\lambda}{(1+\\lambda)^{1+y}}(\\log(1+\\lambda))^{2}\\geq 0\. |  |
| --- | --- | --- |

It follows that g⁡(y)g(y) is minimized at its unique stationary point y∗y^{\*}, which occurs when

|  | g′​(y∗)=λ1\+λ​(γ−β​log⁡(1\+λ)(1\+λ)y∗)=0 or, equivalently, y∗=log⁡(β​log⁡(1\+λ)/γ)log⁡(1\+λ).g^{\\prime}(y^{\*})=\\frac{\\lambda}{1+\\lambda}\\left(\\gamma-\\frac{\\beta\\log(1+\\lambda)}{(1+\\lambda)^{y^{\*}}}\\right)=0\\hskip 10\.00002pt\\text{ or, equivalently, }\\hskip 10\.00002pty^{\*}=\\frac{\\log\\left(\\beta\\log(1+\\lambda)/\\gamma\\right)}{\\log(1+\\lambda)}. |  |
| --- | --- | --- |

Since g⁡(y)≥g⁡(y∗)g(y)\\geq g(y^{\*}), we can solve for β\\beta in g⁡(y∗)=1g(y^{\*})=1 to obtain the stated β=β⁡(γ,λ)\\beta=\\beta(\\gamma,\\lambda).

With β\\beta as above, and given any d\>0d\>0, we now use the same method to find γ\\gamma which minimizes h⁡(γ)=β\+γ​dh(\\gamma)=\\beta+\\gamma d. We observe that hh is convex on the domain γ\>0\\gamma\>0, and we solve for the stationary point. Write θ=1\+λγ​λ​log⁡(1\+λ)−1\\theta=\\frac{1+\\lambda}{\\gamma\\lambda}\\log(1+\\lambda)-1, so that θ\>−1\\theta\>\-1 and

|  | ∂θ∂γ=−(1\+λ)​log⁡(1\+λ)γ2​λ.\\frac{\\partial\\theta}{\\partial\\gamma}=-\\frac{(1+\\lambda)\\log(1+\\lambda)}{\\gamma^{2}\\lambda}. |  |
| --- | --- | --- |

We now compute

|  | h′​(γ)\\displaystyle h^{\\prime}(\\gamma) | =d\+(1\+λ)(1\+λ)/(γ​λ)​(γ​λ−(1\+λ)​log⁡(1\+λ))e​γ​λ​log⁡(1\+λ)=d−θ​eθlog⁡(1\+λ),\\displaystyle=d+\\frac{(1+\\lambda)^{(1+\\lambda)/(\\gamma\\lambda)}(\\gamma\\lambda-(1+\\lambda)\\log(1+\\lambda))}{e\\gamma\\lambda\\log(1+\\lambda)}=d-\\frac{\\theta e^{\\theta}}{\\log(1+\\lambda)}, |  |
| --- | --- | --- | --- |
|  | h′′​(γ)\\displaystyle h^{\\prime\\prime}(\\gamma) | =1\+λγ2​λ​(1\+θ)​eθ\>0.\\displaystyle=\\frac{1+\\lambda}{\\gamma^{2}\\lambda}(1+\\theta)e^{\\theta}\>0\. |  |

To obtain the desired γ=γ⁡(d,λ)\\gamma=\\gamma(d,\\lambda), we note that the stationary point hh occurs when

|  | d​log⁡(1\+λ)=θ​eθ or, equivalently, θ=W⁡(d​log⁡(1\+λ)).d\\log(1+\\lambda)=\\theta e^{\\theta}\\hskip 10\.00002pt\\text{ or, equivalently, }\\hskip 10\.00002pt\\theta=W(d\\log(1+\\lambda)). |  |
| --- | --- | --- |

The final assertion follows from the fact that W⁡(x)=log⁡x−log⁡log⁡x\+o⁡(1)W(x)=\\log x-\\log\\log x+o(1) as x→∞x\\to\\infty. This concludes the proof of Theorem [4\.2](#S4.Thmtheorem2 "Theorem 4.2 ‣ Triangle-free graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory").

With this result, we can now deduce the following corollary.

###### Corollary

Let λ\>0\\lambda\>0. If GG is a triangle-free graph of maximum degree Δ\\Delta, then

|  | αG​(λ)≥(1−o⁡(1))​log⁡ΔΔandχf​(G)≤(1\+o⁡(1))​Δlog⁡Δ,\\displaystyle\\alpha\_{G}(\\lambda)\\geq(1-o(1))\\frac{\\log\\Delta}{\\Delta}\\hskip 10\.00002pt\\text{and}\\hskip 10\.00002pt\\chi\_{f}(G)\\leq(1+o(1))\\frac{\\Delta}{\\log\\Delta}, |  |
| --- | --- | --- |

where the o⁡(1)o(1) terms are as Δ→∞\\Delta\\to\\infty.

Both of these bounds follow from the asymptotic analysis of β\+γ​Δ\\beta+\\gamma\\Delta in Theorem [4\.2](#S4.Thmtheorem2 "Theorem 4.2 ‣ Triangle-free graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory"). We obtain the first bound from Theorem [3\.3](#S3.Thmtheorem3 "Theorem 3.3 (Occupancy fraction via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") and the monotonicity of αG​(λ)\\alpha\_{G}(\\lambda) in terms of λ\\lambda, and the second bound follows from Theorem [3\.4](#S3.Thmtheorem4 "Theorem 3.4 (Fractional chromatic number via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory").

### Locally sparse graphs

The main reason that we are interested in triangle-free graphs is that Theorem [4\.1](#S4.Thmtheorem1 "Theorem 4.1 ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory") is tight in disjoint unions of complete graphs, and triangle-freeness is a natural and simple condition that forces a graph to be maximally ‘far’ from a disjoint union of complete graphs, at least locally. In the above analysis, the lack of triangles as subgraphs manifests itself most clearly as the condition that the neighbourhoods are independent sets. There are many ways to weaken this condition that still result in a significant departure from the behaviour of complete graphs, and we highlight a couple of natural ways for which local occupancy yields good results. Both of our settings are efficiently expressed via an upper bound on the average degree of the graphs FF, which can appear in the condition of the Key Definition; the triangle-free case corresponds to enforcing the average degree of such graphs FF to be 00.

We start with a basic analysis for graphs with bounded average degree.

###### Theorem 4\.3

For any graph GG on nn vertices with average degree at most dd, and any λ\>0\\lambda\>0,

 | λ​ZG′​(λ)ZG​(λ)\\displaystyle\\frac{\\lambda Z\_{G}^{\\prime}(\\lambda)}{Z\_{G}(\\lambda)} | ≥λ1\+λ​n​(1\+λ)−d​ and\\displaystyle\\geq\\frac{\\lambda}{1+\\lambda}n(1+\\lambda)^{-d}\\text{ and} |  | (8.6)

 | log⁡ZG​(λ)\\displaystyle\\log Z\_{G}(\\lambda) | ≥{n​log⁡(1\+λ)d=0,(n/d)​(1−(1\+λ)−d)d\>0.\\displaystyle\\geq\\begin{cases}n\\log(1+\\lambda)&d=0,\\\\ (n/d)\\left(1-(1+\\lambda)^{-d}\\right)&d\>0\.\\end{cases} |

To see this result, let XX be a random independent set in GG from the hard-core model at fugacity λ\\lambda. For any u∈V⁡(G)u\\in V(G), the spatial Markov property gives

|  | ℙ⁡(u∈X)=λ1\+λ​ℙ​(N⁡(u)∩X=∅)=λ1\+λ​𝔼​\[1/ZFN⁡(u)​(λ)\]≥λ1\+λ​(1\+λ)−du,\\mathbb{P}(u\\in X)=\\frac{\\lambda}{1+\\lambda}\\mathbb{P}(N(u)\\cap X=\\varnothing)=\\frac{\\lambda}{1+\\lambda}\\mathbb{E}\[1/Z\_{F\_{N(u)}}(\\lambda)\]\\geq\\frac{\\lambda}{1+\\lambda}(1+\\lambda)^{-d\_{u}}, |  |
| --- | --- | --- |

where FN⁡(u)=G⁡\[N⁡(u)∖(X∖N⁡(u))\]F\_{N(u)}=G\[N(u)\\setminus(X\\setminus N(u))\] and dud\_{u} is the degree of uu in GG. The final inequality holds because any realization of FN⁡(u)F\_{N(u)} has ZFN⁡(u)​(λ)≤(1\+λ)duZ\_{F\_{N(u)}}(\\lambda)\\leq(1+\\lambda)^{d\_{u}}. We obtain the inequality ([8\.6](#S4.E6 "In Theorem 4.3 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory")) from convexity:

|  | λ​ZG′​(λ)ZG​(λ)=𝔼​\|X\|≥λ1\+λ​∑u∈V⁡(G)(1\+λ−du)≥λ1\+λ​n​(1\+λ)−d.\\frac{\\lambda Z\_{G}^{\\prime}(\\lambda)}{Z\_{G}(\\lambda)}=\\mathbb{E}\|X\|\\geq\\frac{\\lambda}{1+\\lambda}\\sum\_{u\\in V(G)}(1+\\lambda^{-d\_{u}})\\geq\\frac{\\lambda}{1+\\lambda}n(1+\\lambda)^{-d}. |  |
| --- | --- | --- |

Recalling ([8\.3](#S3.E3 "In 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")), the second inequality follows from integrating both sides of the first, establishing Theorem [4\.3](#S4.Thmtheorem3 "Theorem 4.3 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory").

Using the above result, we give a generalization of Theorem [4\.2](#S4.Thmtheorem2 "Theorem 4.2 ‣ Triangle-free graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory") whose guarantee degrades smoothly as the average degree bound increases. In the following subsections, we apply this result to two natural settings.

###### Theorem 4\.4

For any ρ\>0\\rho\>0 and λ\>0\\lambda\>0, consider the hard-core model at fugacity λ\\lambda on any graph GG for which the average degree of any subgraph induced by a subset of a neighbourhood in GG is at most ρ\\rho. Then it satisfies, for any γ\>0\\gamma\>0, local (β,γ)(\\beta,\\gamma)\-occupancy when

|  | β=γ​(1\+λ)(1\+λ)1\+ρ/(γ​λ)−ρe​log⁡(1\+λ).\\beta=\\frac{\\gamma{(1+\\lambda)}^{(1+\\lambda)^{1+\\rho}/(\\gamma\\lambda)-\\rho}}{e\\log(1+\\lambda)}. |  |
| --- | --- | --- |

Moreover, for d\>0d\>0, the choice

|  | γ=1\+λλ⋅(1\+λ)ρ​log⁡(1\+λ)1\+W⁡(d​(1\+λ)ρ​log⁡(1\+λ))\\gamma=\\frac{1+\\lambda}{\\lambda}\\cdot\\frac{(1+\\lambda)^{\\rho}\\log(1+\\lambda)}{1+W(d(1+\\lambda)^{\\rho}\\log(1+\\lambda))} |  |
| --- | --- | --- |

minimizes β\+γ​d\\beta+\\gamma d and yields

|  | β\+γ​d=1\+λλ​d​(1\+λ)ρ​log⁡(1\+λ)W⁡(d​(1\+λ)ρ​log⁡(1\+λ)).\\beta+\\gamma d=\\frac{1+\\lambda}{\\lambda}\\frac{d(1+\\lambda)^{\\rho}\\log(1+\\lambda)}{W(d(1+\\lambda)^{\\rho}\\log(1+\\lambda))}. |  |
| --- | --- | --- |

In the limit as d→∞d\\to\\infty, provided that λ=o⁡(ρ)\\lambda=o(\\rho) with log⁡(ρ/λ)=o⁡(log⁡d)\\log(\\rho/\\lambda)=o(\\log d) (such as when λ=1/(ρ​log⁡d)\\lambda=1/(\\rho\\log d)), we have β\+γ​d∼d/log⁡(d/ρ)\\beta+\\gamma d\\sim d/\\log(d/\\rho).

To prove this, it suffices to verify the condition of the Key Definition when FF is a graph on yy vertices, 0≤y≤Δ0\\leq y\\leq\\Delta, with average degree at most ρ\\rho. Then, by Theorem [4\.3](#S4.Thmtheorem3 "Theorem 4.3 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory"), ZF​(λ)≤(1\+λ)yZ\_{F}(\\lambda)\\leq(1+\\lambda)^{y} and λ​ZF′​(λ)/ZF​(λ)≥y​λ/(1\+λ)1\+ρ\\lambda Z\_{F}^{\\prime}(\\lambda)/Z\_{F}(\\lambda)\\geq y\\lambda/(1+\\lambda)^{1+\\rho}. Thus, the left-hand side of the inequality ([8\.5](#S3.E5 "In Key Definition ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")) is at least g⁡(y)g(y), the smooth function given by

|  | g⁡(y)=λ1\+λ​(β(1\+λ)y\+γ​y​(1\+λ)ρ).g(y)=\\frac{\\lambda}{1+\\lambda}\\left(\\frac{\\beta}{(1+\\lambda)^{y}}+\\gamma y(1+\\lambda)^{\\rho}\\right). |  |
| --- | --- | --- |

We proceed as in the triangle-free case, proving that when β,ρ\>0\\beta,\\rho\>0, gg is convex on the domain y≥0y\\geq 0. We then solve for the stationary point y∗y^{\*}, and on setting g⁡(y∗)=1g(y^{\*})=1 we solve for β\\beta to obtain the stated function. As before, given any d\>0d\>0, we can find γ\\gamma which minimizes h⁡(γ)=β\+γ​dh(\\gamma)=\\beta+\\gamma d with the same method. When ρ≥0\\rho\\geq 0, hh is convex on the domain γ\>0\\gamma\>0 and the given γ\\gamma is the stationary point of hh. The asymptotic properties of the function WW again yield the final statement, establishing Theorem [4\.4](#S4.Thmtheorem4 "Theorem 4.4 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory").

### Bounded local triangle count

A natural weakening of the triangle-free condition is that the graph contains few triangles, and we might expect that the bounds we obtained for triangle-free graphs degrade smoothly as the number of triangles increases; this has already been pursued with respect to the independence number in \[[4](#bib.bib4)\] and \[[71](#bib.bib71)\].

Given the way that local occupancy requires only an understanding of neighbourhoods, it is natural to consider a constraint tt on the number of triangles containing any given vertex uu. It turns out that the average degree of any graph FF arising as a subgraph of a neighbourhood G⁡\[N⁡(u)\]G\[N(u)\] can be bounded in terms of tt, as follows.

###### Theorem 4\.5

For any graph GG in which each vertex is contained in at most tt triangles and any u∈V⁡(G)u\\in V(G), the average degree of any subgraph F⊆G⁡\[N⁡(u)\]F\\subseteq G\[N(u)\] is at most 2​t\\sqrt{2t}.

To see this, note that, if FF has yy vertices, then its average degree is at most y−1y-1. Similarly, FF has at most tt edges since each edge corresponds to a triangle in GG containing uu, and so the average degree of FF is at most 2​t/y2t/y. Balancing these bounds gives an average degree of at most (8​t\+1−1)/2≤2​t(\\sqrt{8t+1}-1)/2\\leq\\sqrt{2t}, as required for Theorem [4\.5](#S4.Thmtheorem5 "Theorem 4.5 ‣ Bounded local triangle count ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory").

With this result, we can deduce the following corollary from Theorems [3\.3](#S3.Thmtheorem3 "Theorem 3.3 (Occupancy fraction via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") and [3\.4](#S3.Thmtheorem4 "Theorem 3.4 (Fractional chromatic number via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory").

###### Corollary

Let λ\>0\\lambda\>0. Let GG be a graph of maximum degree Δ\\Delta such that each vertex is contained in at most tt triangles, for some t≥0t\\geq 0 satisfying t=o⁡(Δ2)t=o(\\Delta^{2}). Then

|  | αG​(λ)≥(1−o⁡(1))​log⁡(Δ/1\+t)Δandχf​(G)≤(1\+o⁡(1))​Δlog⁡(Δ/1\+t),\\displaystyle\\alpha\_{G}(\\lambda)\\geq(1-o(1))\\frac{\\log(\\Delta/\\sqrt{1+t})}{\\Delta}\\hskip 10\.00002pt\\text{and}\\hskip 10\.00002pt\\chi\_{f}(G)\\leq(1+o(1))\\frac{\\Delta}{\\log(\\Delta/\\sqrt{1+t})}, |  |
| --- | --- | --- |

where the o⁡(1)o(1) terms are as Δ→∞\\Delta\\to\\infty.

Here, both of these bounds follow from the results of Section [3](#S3 "3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), given Theorem [4\.4](#S4.Thmtheorem4 "Theorem 4.4 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory"), the above average degree bound (Theorem [4\.5](#S4.Thmtheorem5 "Theorem 4.5 ‣ Bounded local triangle count ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory")), and some asymptotic analysis. With 1/λ=1\+t⋅log⁡(Δ/1\+t)1/\\lambda=\\sqrt{1+t}\\cdot\\log(\\Delta/\\sqrt{1+t}), we have λ=o⁡(1)\\lambda=o(1), log⁡(1\+t/λ)=o⁡(log⁡(Δ/1\+t))\\log(\\sqrt{1+t}/\\lambda)=o(\\log(\\Delta/\\sqrt{1+t})), and (1\+λ)2​t=1\+o⁡(1)(1+\\lambda)^{\\sqrt{2t}}=1+o(1) as Δ→∞\\Delta\\to\\infty. With d=Δd=\\Delta, we take β\\beta and γ\\gamma from Theorem [4\.4](#S4.Thmtheorem4 "Theorem 4.4 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory"), and obtain

|  | β\+γ​Δ≤(1\+o⁡(1))​ΔW⁡((1\+o⁡(1))​Δ​λ)≤(1\+o⁡(1))​Δlog⁡(Δ/1\+t).\\beta+\\gamma\\Delta\\leq(1+o(1))\\frac{\\Delta}{W((1+o(1))\\Delta\\lambda)}\\leq(1+o(1))\\frac{\\Delta}{\\log(\\Delta/\\sqrt{1+t})}. |  |
| --- | --- | --- |

With more fussiness, we can derive results in the range t=Θ⁡(Δ2)t=\\Theta(\\Delta^{2}), although as tt approaches (Δ2)\\binom{\\Delta}{2}, alternative methods provide a better understanding; see, for example, \[[63](#bib.bib63)\] and \[[48](#bib.bib48)\].

An independence number bound of the form in the above corollary was used in \[[60](#bib.bib60)\] to establish a bound on the sphere packing density of the form θ⁡(d)≥Ω⁡(d​2−d)\\theta(d)\\geq\\Omega(d2^{-d}). An analogue of these ideas in the continuous setting is the main advance of \[[50](#bib.bib50)\], resulting in a stronger lower bound on θ⁡(d)\\theta(d) in terms of the leading constant, and deeper problem-specific insights.

### Excluded cycle length

Another natural way to generalize the triangle-free condition is to consider CkC\_{k}\-free graphs, with k≥3k\\geq 3, of maximum degree Δ\\Delta (where CkC\_{k} denotes a cycle on kk vertices). It is not especially clear how bounds on the chromatic number in, say, C8C\_{8}\-free graphs should be related to those in triangle-free graphs, but nonetheless from local occupancy we get similar bounds in the limit as Δ→∞\\Delta\\to\\infty.

It is impossible to fully express CkC\_{k}\-freeness with a condition that applies exclusively in neighbourhoods, but it is certainly true that in CkC\_{k}\-free graphs the longest path in a neighbourhood can be on at most k−2k-2 vertices. This is because if there is a path PP on ℓ\\ell vertices in G⁡\[N⁡(u)\]G\[N(u)\], then together with uu we find a cycle of length ℓ\+1\\ell+1 in GG containing uu. It turns out that this property alone permits good local occupancy parameters.

###### Theorem 4\.6

Let k≥3k\\geq 3. For any CkC\_{k}\-free graph GG and any vertex u∈V⁡(G)u\\in V(G), the average degree of any subgraph F⊆G⁡\[N⁡(u)\]F\\subseteq G\[N(u)\] is at most k−3k-3.

To see this, note that the longest path in FF has at most k−3k-3 edges since GG is CkC\_{k}\-free. A theorem of Erdős and Gallai \[[39](#bib.bib39)\] states that the average degree of FF is then at most k−3k-3, establishing Theorem [4\.6](#S4.Thmtheorem6 "Theorem 4.6 ‣ Excluded cycle length ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory").

With this result, we can deduce the following corollary from Theorems [3\.3](#S3.Thmtheorem3 "Theorem 3.3 (Occupancy fraction via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") and [3\.4](#S3.Thmtheorem4 "Theorem 3.4 (Fractional chromatic number via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory").

###### Corollary

Let λ\>0\\lambda\>0. Let GG be a graph of maximum degree Δ\\Delta which is CkC\_{k}\-free for some k≥3k\\geq 3 satisfying k=o⁡(Δ)k=o(\\Delta) as Δ→∞\\Delta\\to\\infty. Then

|  | αG​(λ)≥(1−o⁡(1))​log⁡(Δ/k)Δandχf​(G)≤(1\+o⁡(1))​Δlog⁡(Δ/k),\\displaystyle\\alpha\_{G}(\\lambda)\\geq(1-o(1))\\frac{\\log(\\Delta/k)}{\\Delta}\\hskip 10\.00002pt\\text{and}\\hskip 10\.00002pt\\chi\_{f}(G)\\leq(1+o(1))\\frac{\\Delta}{\\log(\\Delta/k)}, |  |
| --- | --- | --- |

where the o⁡(1)o(1) terms are as Δ→∞\\Delta\\to\\infty.

Here, both of these bounds follow from the results of Section [3](#S3 "3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") given Theorem [4\.4](#S4.Thmtheorem4 "Theorem 4.4 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory"), the above average degree bound (Theorem [4\.6](#S4.Thmtheorem6 "Theorem 4.6 ‣ Excluded cycle length ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory")), and some asymptotic analysis. Set 1/λ=k​log⁡(Δ/k)1/\\lambda=k\\log(\\Delta/k) so that, as Δ→∞\\Delta\\to\\infty, we have λ=o⁡(1)\\lambda=o(1), log⁡(k/λ)=o⁡(log⁡(Δ/k))\\log(k/\\lambda)=o(\\log(\\Delta/k)), and (1\+λ)k−3=1\+o⁡(1)(1+\\lambda)^{k-3}=1+o(1). With d=Δd=\\Delta, we take β\\beta and γ\\gamma from Theorem [4\.4](#S4.Thmtheorem4 "Theorem 4.4 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory"), and obtain

|  | β\+γ​Δ≤(1\+o⁡(1))​ΔW⁡((1\+o⁡(1))​Δ​λ)≤(1\+o⁡(1))​Δlog⁡(Δ/k).\\beta+\\gamma\\Delta\\leq(1+o(1))\\frac{\\Delta}{W((1+o(1))\\Delta\\lambda)}\\leq(1+o(1))\\frac{\\Delta}{\\log(\\Delta/k)}. |  |
| --- | --- | --- |

A more detailed analysis of this method gives a bound for up to k\<Δk\<\\Delta, but in this range the bounds degrade quickly. As a way of expressing CkC\_{k}\-freeness, the fidelity of the condition that neighbourhoods are Pk−1P\_{k-1}\-free (where Pk−1P\_{k-1} denotes a path on k−1k-1 vertices) would appear to diminish as kk grows. In particular, we do not expect these methods to be particularly sharp when k=Ω⁡(Δ)k=\\Omega(\\Delta). It would be interesting to extend local occupancy in ways that allow us to capture CΔC\_{\\Delta}\-freeness, although such methods would need to be somewhat less local.

### Fractional version of Reed’s conjecture

A longstanding and difficult conjecture of Reed \[[66](#bib.bib66)\] posits that for any graph GG of clique number ω\\omega and maximum degree Δ\\Delta, the chromatic number χ\\chi satisfies χ≤⌈(ω\+Δ\+1)/2⌉\\chi\\leq\\lceil(\\omega+\\Delta+1)/2\\rceil. Elegant partial progress on this conjecture was established by Molloy and Reed \[[63](#bib.bib63)\], who proved that this bound holds for χf\\chi\_{f} without the rounding up.

Their method can be expressed in terms of local occupancy. They showed that if XX is a random *maximum* independent set in a graph GG of maximum degree Δ\\Delta and clique number ω\\omega, then for all vertices uu we have

 | 12​(ω\+1)​ℙ​(u∈X)\+12​𝔼​\|X∩N⁡(u)\|≥1.\\tfrac{1}{2}(\\omega+1)\\mathbb{P}(u\\in X)+\\tfrac{1}{2}\\mathbb{E}\|X\\cap N(u)\|\\geq 1\. |  | (8.7)

As λ→∞\\lambda\\to\\infty, the hard-core model approaches the uniform distribution on maximum independent sets, so this is a local (12​(ω\+1),12)(\\frac{1}{2}(\\omega+1),\\frac{1}{2})\-occupancy condition of the form in Theorem [3\.2](#S3.Thmtheorem2 "Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")[(a)](#S3.I2.i1 "item (a) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") in the case λ=∞\\lambda=\\infty. This setting is interesting because the stronger condition in the Key Definition does not hold with these parameters. Indeed, in the unavoidable case that a subgraph F⊆G⁡\[N⁡(u)\]F\\subseteq G\[N(u)\] has independence number 11, we have ℙ⁡(u∈X)=0\\mathbb{P}(u\\in X)=0 and 𝔼​\|X∩N⁡(u)\|=1\\mathbb{E}\|X\\cap N(u)\|=1, which makes the left-hand side of inequality ([8\.5](#S3.E5 "In Key Definition ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")) equal to 12\\frac{1}{2}. This precludes the condition in the Key Definition, but if the probability that α⁡(FN⁡(u))=1\\alpha(F\_{N(u)})=1 is sufficiently small, then we can still hope for condition ([8\.7](#S4.E7 "In Fractional version of Reed’s conjecture ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory")).

Molloy and Reed’s proof proceeds by revealing FN⁡\[u\]=G⁡\[N⁡\[u\]∖(X∖N⁡\[u\])\]F\_{N\[u\]}=G\[N\[u\]\\setminus(X\\setminus N\[u\])\], a random subgraph of GG that always contains uu itself, in contrast with the methods discussed so far. (We have written N⁡\[u\]N\[u\] to signify the closed neighbourhood N⁡(u)∪{v}N(u)\\cup\\{v\\} of uu.)

We demonstrate another proof of the inequality ([8\.7](#S4.E7 "In Fractional version of Reed’s conjecture ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory")) to highlight a difference between the conditions in the Key Definition and Theorem [3\.2](#S3.Thmtheorem2 "Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")[(a)](#S3.I2.i1 "item (a) ‣ Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") and some flexibility in the local occupancy methods.

As in the case of locally sparse graphs, we reveal FN⁡(u)=G⁡\[N⁡(u)∖(X∖N⁡(u))\]F\_{N(u)}=G\[N(u)\\setminus(X\\setminus N(u))\], and then compute the relevant probability and expectation in each case. In the limit λ→∞\\lambda\\to\\infty, the computations are rather simple. The vertex uu is occupied if and only if FN⁡(u)F\_{N(u)} is empty, and we always have \|X∩N⁡(u)\|=α⁡(FN⁡(u))\|X\\cap N(u)\|=\\alpha(F\_{N(u)}). Note that FN⁡(u)F\_{N(u)} is empty if and only if α⁡(FN⁡(u))=0\\alpha(F\_{N(u)})=0, and so we can describe the required quantities in terms of the random variable A=α⁡(FN⁡(u))A=\\alpha(F\_{N(u)}).

Let pi=ℙ⁡(A=i)p\_{i}=\\mathbb{P}(A=i). In terms of AA, we have

|  | 12​(ω\+1)\\displaystyle\\tfrac{1}{2}(\\omega+1) | ℙ⁡(u∈X)\+12​𝔼​\|X∩N⁡(u)\|=12​(ω\+1)​p0\+12​∑i≥1i​pi\\displaystyle\\mathbb{P}(u\\in X)+\\tfrac{1}{2}\\mathbb{E}\|X\\cap N(u)\|=\\tfrac{1}{2}(\\omega+1)p\_{0}+\\tfrac{1}{2}\\sum\_{i\\geq 1}ip\_{i} |  |
| --- | --- | --- | --- |
|  |  | ≥12​(ω\+1)​p0\+12​(p1\+2​(1−p0−p1))=1\+12​((ω−1)​p0−p1).\\displaystyle\\geq\\tfrac{1}{2}(\\omega+1)p\_{0}+\\tfrac{1}{2}(p\_{1}+2(1-p\_{0}-p\_{1}))=1+\\tfrac{1}{2}((\\omega-1)p\_{0}-p\_{1}). |  |

This inequality follows from Markov’s inequality, but we point out that it is also simply a consequence of the linear constraints that must be satisfied by probabilities: pi≥0p\_{i}\\geq 0 for all ii and ∑ipi=1\\sum\_{i}p\_{i}=1. The bound ([8\.7](#S4.E7 "In Fractional version of Reed’s conjecture ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory")) follows provided that (ω−1)​p0≥p1(\\omega-1)p\_{0}\\geq p\_{1}, which we now derive from the spatial Markov property.

The event A=1A=1 corresponds to the realizations of XX for which α⁡(FN⁡(u))=1\\alpha(F\_{N(u)})=1. Since we are working in the case λ=∞\\lambda=\\infty, when A=1A=1 we must have \|X∩N⁡(u)\|=1\|X\\cap N(u)\|=1, because X∩N⁡(u)X\\cap N(u) is distributed according to a maximum independent set in FN⁡(u)F\_{N(u)}. For any such realization of XX, we can remove the unique occupied neighbour of uu and then insert uu to obtain another maximum independent set X′X^{\\prime} in which uu is occupied. So under X′X^{\\prime} instead, we observe that A=0A=0. Each such X′X^{\\prime} arises from at most \|FN⁡(u)\|\|F\_{N(u)}\| different realizations of XX, and when A=1A=1 it must be that \|FN⁡(u)\|≤ω−1\|F\_{N(u)}\|\\leq\\omega-1, since FN⁡(u)F\_{N(u)} must be a clique in the neighbourhood of uu if A=1A=1. Thus, (ω−1)​p0≥p1(\\omega-1)p\_{0}\\geq p\_{1}.

We emphasize that we have expressed a lower bound on a linear combination of ℙ⁡(u∈X)\\mathbb{P}(u\\in X) and 𝔼​\|X∩N⁡(u)\|\\mathbb{E}\|X\\cap N(u)\| as a linear program whose variables describe the distribution of a random variable. We exploited graph structure and the spatial Markov property to express linear constraints on the variables, and we then solved the linear program. This is the key idea behind the methods of \[[30](#bib.bib30)\], which were developed to give upper bounds on the occupancy fraction of the hard-core and monomer–dimer models. In particular, the above argument is inspired by the proof of the upcoming Theorem [6\.1](#S6.Thmtheorem1 "Theorem 6.1 ‣ 6 The occupancy fraction of regular graphs ‣ 8The hard-core model in graph theory").

The latest progress in the original integral version of Reed’s conjecture is found in \[[48](#bib.bib48)\].

## 5 The local lemma and graph colouring

A proper qq\-colouring of a graph G=(VG,EG)G=(V\_{G},E\_{G}) is a function f:VG→\[q\]f:V\_{G}\\to\[q\] such that f⁡(u)≠f⁡(v)f(u)\\neq f(v) for each edge u​v∈EGuv\\in E\_{G}. This corresponds to a partition of VGV\_{G} into independent sets – namely, the *colour classes* f−1​({i})f^{-1}(\\{i\\}) for i∈\[q\]i\\in\[q\].

While some connections between independent sets and proper colourings are clear, we begin this section with a construction which shows that the proper qq\-colourings of a graph G=(VG,EG)G=(V\_{G},E\_{G}) correspond precisely to independent sets of size \|VG\|\|V\_{G}\| in an auxiliary object known as a *cover*. This perspective offers additional generality almost for free, and also allows us to capture the notion of *list colouring*. Even if we are only interested in traditional vertex-colouring, after colouring a few vertices we need to keep track of lists of available colours, and so the generality of list colouring arises naturally.

Formally, to define list colouring we consider a *list assignment*; this is a function L^:VG→2ℕ\\hat{L}:V\_{G}\\to 2^{\\mathbb{N}} that assigns to each vertex vv of GG a subset of the natural numbers, which we call the *list* of vv. We say that GG is (properly) L^\\hat{L}\-colourable if there exists a proper colouring ff of GG such that f​(v)∈L^​(v)f(v)\\in\\hat{L}(v) for each vertex vv, and we say that GG is *qq\-choosable* if GG is L^\\hat{L}\-colourable for all list assignments L^\\hat{L} with \|L^​(v)\|=q\|\\hat{L}(v)\|=q. The *list chromatic number* χℓ​(G)\\chi\_{\\ell}(G) of GG is the least number qq for which GG is qq\-choosable. Note that when ff is a list colouring, not only does the fibre f−1​({i})f^{-1}(\\{i\\}) induce an independent set, but it also contains only vertices that have ii in their list.

Given a graph G=(VG,EG)G=(V\_{G},E\_{G}) and a list assignment L^\\hat{L}, we construct the cover ℋ=(L,H)\\mathscr{H}=(L,H) of GG as follows. Formally, H=(VH,EH)H=(V\_{H},E\_{H}) is a graph on ∑u∈VG\|L^​(u)\|\\sum\_{u\\in V\_{G}}\|\\hat{L}(u)\| vertices and LL is a map VG→VHV\_{G}\\to V\_{H} which partitions VHV\_{H} into parts that are indexed by vertices of GG. The vertex-set VHV\_{H} is formed as the (disjoint) union of sets L⁡(u)={(u,i):i∈L^​(u)}L(u)=\\{(u,i):i\\in\\hat{L}(u)\\}, for each vertex u∈VGu\\in V\_{G}. The edges of the cover are given by putting a clique on each L⁡(u)L(u), and then, for each edge u​v∈EGuv\\in E\_{G}, connecting (u,i)(u,i) and (v,i)(v,i) for each i∈L^​(u)∩L^​(v)i\\in\\hat{L}(u)\\cap\\hat{L}(v).

A vertex x=(u,i)x=(u,i) in HH is incident to two kinds of edges: edges to other vertices in the clique on L⁡(u)L(u), and edges to vertices in other parts L⁡(v)L(v) for v∈NG​(u)v\\in N\_{G}(u). For convenience, we define deg∗⁡(x)\\deg^{\*}(x) to be the number of edges incident to xx of the latter type, so deg∗⁡(x)=\|NH​(x)∖L⁡(u)\|\\deg^{\*}(x)=\|N\_{H}(x)\\setminus L(u)\|. We think of deg∗⁡(x)\\deg^{\*}(x) as the *colour degree*, which represents the number of neighbours of uu for which the colour ii is also available. When there is ambiguity, we sometimes add a subscript to indicate in which cover the colour degree is taken.

A proper L^\\hat{L}\-colouring ff of GG corresponds to an independent set of size \|VG\|\|V\_{G}\| in HH – namely, the set I={(u,f⁡(u)):u∈VG}I=\\{(u,f(u)):u\\in V\_{G}\\}. Because of the partition of \|VH\|\|V\_{H}\| into \|VG\|\|V\_{G}\| cliques given by LL, the largest possible size of an independent set in HH is \|VG\|\|V\_{G}\|, and so we have reduced the problem of that of showing that GG is L^\\hat{L}\-colourable to showing that α⁡(H)=\|VG\|\\alpha(H)=\|V\_{G}\|. For convenience, we define an independent set II in the cover HH to be *saturating* if it saturates the bound \|I\|≤\|VG\|\|I\|\\leq\|V\_{G}\|. (Such a set II is also referred to as an *independent transversal*.) One might hope that saturating independent sets can be found with local occupancy via Theorem [3\.3](#S3.Thmtheorem3 "Theorem 3.3 (Occupancy fraction via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), but this turns out to be a naïve hope in general.

### Saturating independent sets

Given the framing of graph colouring in terms of covers, it is natural to wonder about general conditions under which we can find saturating independent sets. Intuitively, when colour-degrees are low and the number of available colours is large, we should hope to succeed.

###### Theorem 5\.1 (‘The finishing blow’)

Let G=(VG,EG)G=(V\_{G},E\_{G}) be a graph and let ℋ=(L,H)\\mathscr{H}=(L,H) be a cover of GG. Suppose, for some d≥0d\\geq 0, that deg∗⁡(x)≤d\\deg^{\*}(x)\\leq d for all x∈VHx\\in V\_{H} and \|L⁡(u)\|≥2​e​d\|L(u)\|\\geq 2ed for all u∈VGu\\in V\_{G}. Then HH contains a saturating independent set.

For this, we use a symmetric form of the Lovász local lemma (see \[[38](#bib.bib38)\] and \[[72](#bib.bib72)\]).

###### Lovász local lemma

Consider a set ℰ\\mathcal{E} of (bad) events such that, for each A∈ℰA\\in\\mathcal{E},

1. (a)

   ℙ⁡(A)≤p\<1\\mathbb{P}(A)\\leq p\<1 and

2. (b)

   AA is mutually independent of a set of all but at most dd of the other events.

If e​p​d≤1epd\\leq 1, then with positive probability none of the events in ℰ\\mathcal{E} occur.

To see how Theorem [5\.1](#S5.Thmtheorem1 "Theorem 5.1 (‘The finishing blow’) ‣ Saturating independent sets ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") holds, let SS be formed by selecting, for each u∈VGu\\in V\_{G}, a vertex x∈L⁡(u)x\\in L(u) uniformly at random. For an edge x​yxy in HH, let Bx​yB\_{xy} be the bad event that x​y∈H⁡\[S\]xy\\in H\[S\]. Note that SS is a saturating independent set if and only if no bad event occurs. Also, if x∈L⁡(u)x\\in L(u) and y∈L⁡(v)y\\in L(v), then

|  | ℙ⁡(Bx​y)=1\|L⁡(u)\|​\|L⁡(v)\|,\\mathbb{P}(B\_{xy})=\\frac{1}{\|L(u)\|\|L(v)\|}, |  |
| --- | --- | --- |

and Bx​yB\_{xy} is independent of Bz​wB\_{zw} unless at least one of zz and ww lies in L⁡(u)∪L⁡(v)L(u)\\cup L(v). Thus, in the dependency graph, Bx​yB\_{xy} has degree at most d\|L⁡(u)​\|\+d\|​L​(v)\|−1d\|L(u)\|+d\|L(v)\|-1 (excluding Bx​yB\_{xy} itself). By the Lovász local lemma, the proof is complete if, for all u​v∈EGuv\\in E\_{G} and x​y∈EHxy\\in E\_{H} with x∈L⁡(u)x\\in L(u) and y∈L⁡(v)y\\in L(v), we have

|  | e​d​\|L⁡(u)\|\+\|L⁡(v)\|\|L⁡(u)\|​\|L⁡(v)\|≤1,ed\\frac{\|L(u)\|+\|L(v)\|}{\|L(u)\|\|L(v)\|}\\leq 1, |  |
| --- | --- | --- |

but this follows from the lower bound on the list sizes, establishing the result.

A version of this result with a worse leading constant was given by Alon \[[5](#bib.bib5)\]. Using topological methods, Haxell \[[47](#bib.bib47)\] proved it with 2​e2e replaced by 22. In fact, one can prove it with 2​e2e replaced by 1\+od​(1)1+o\_{d}(1) via nibble methods (see \[[67](#bib.bib67)\]). For our purposes, the difference between these results is negligible, and so we opt for a statement that has a relatively simple proof in order to keep the arguments self-contained. Awkwardly, as shown in \[[15](#bib.bib15)\], we cannot replace 2​e​d2ed with d\+1d+1.

While Theorem [5\.1](#S5.Thmtheorem1 "Theorem 5.1 (‘The finishing blow’) ‣ Saturating independent sets ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") is a good start, it is not so powerful on its own. For example, we cannot straightforwardly recover the greedy bound, which states that χ⁡(G)≤Δ\+1\\chi(G)\\leq\\Delta+1. If we consider a cover for proper (Δ\+1)(\\Delta+1)\-colourings of the complete graph KΔ\+1K\_{\\Delta+1}, then every colour-degree is Δ\\Delta and there is no version of Theorem [5\.1](#S5.Thmtheorem1 "Theorem 5.1 (‘The finishing blow’) ‣ Saturating independent sets ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") for these parameters.

A more fruitful approach is to show that there is some independent set I∈ℐ⁡(H)I\\in\\mathcal{I}(H) for which we can apply Theorem [5\.1](#S5.Thmtheorem1 "Theorem 5.1 (‘The finishing blow’) ‣ Saturating independent sets ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") in the ‘leftover’ we have after removing II and all its neighbours from HH. Given a graph G=(VG,EG)G=(V\_{G},E\_{G}), a cover ℋ=(L,H)\\mathscr{H}=(L,H) of GG, and an independent set I∈ℐ⁡(H)I\\in\\mathcal{I}(H), we define the *leftover* to be the graph GI=G−{u∈VG:\|I∩L⁡(u)\|=1}G\_{I}=G-\\{u\\in V\_{G}:\|I\\cap L(u)\|=1\\}, together with a cover ℋI=(LI,HI)\\mathscr{H}\_{I}=(L\_{I},H\_{I}) of GIG\_{I}, where HI=H−N⁡\[I\]H\_{I}=H-N\[I\] and LIL\_{I} is the partitioning map given by LI​(u)=L⁡(u)∖N⁡\[I\]L\_{I}(u)=L(u)\\setminus N\[I\].

As a side remark on nomenclature, given the standard use of ‘uncovered’ in the setting of independent sets in GG, the term *uncovered cover* is perhaps more evocative than ‘leftover’, but we have chosen to sidestep any confusion that this term might cause.

An important strategy for bounding the chromatic number of GG is to show that there is some I∈ℐ⁡(H)I\\in\\mathcal{I}(H) for which the conditions of Theorem [5\.1](#S5.Thmtheorem1 "Theorem 5.1 (‘The finishing blow’) ‣ Saturating independent sets ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") apply to ℋI\\mathscr{H}\_{I}.

For a locally sparse graph GG, this strategy has been useful since the 1990s: both Kim \[[57](#bib.bib57)\] (for GG of girth 55) and Johansson \[[51](#bib.bib51)\] (for GG triangle-free) found an appropriate set II by nibbling, an approach covered in Chapter 7. It was a breakthrough in 2019 when Molloy \[[62](#bib.bib62)\] showed that a suitable set II can be found by using entropy compression to analyze an algorithm for generating a random independent set. Bernshteyn \[[12](#bib.bib12)\] subsequently showed that Molloy’s argument can be cast in terms of analyzing a uniformly random independent set in the cover using the so-called ‘lopsided’ Lovász local lemma. Later work \[[33](#bib.bib33)\] involving the authors showed that the conditions under which Bernshteyn’s analysis applies follow from local occupancy.

### Random independent sets in cover graphs

The idea of considering a random independent set YY in HH, distributed according to the hard-core model at fugacity λ\\lambda, is the main conceptual breakthrough that connects local occupancy with proper colourings. Only for very large λ\\lambda might we expect to gain information about saturating independent sets in HH, but for the best results we are forced to handle smaller values of λ\\lambda and find a smaller independent set which allows for an application of Theorem [5\.1](#S5.Thmtheorem1 "Theorem 5.1 (‘The finishing blow’) ‣ Saturating independent sets ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory"). This is the reason for some ‘mild additional technical conditions’ in the colouring aspects of local occupancy mentioned in Section [1](#S1 "1 Introduction ‣ 8The hard-core model in graph theory"). We make the following standing assumptions for the remainder of this section:

- •

  G=(VG,EG)G=(V\_{G},E\_{G}) is a graph of maximum degree Δ\\Delta;

- •

  XX is a random independent set of GG chosen according to the hard-core model at fugacity λ\\lambda, and XX has local (β,γ)(\\beta,\\gamma)\-occupancy as per the Key Definition;

- •

  ℋ=(L,H)\\mathscr{H}=(L,H) is a cover of GG with \|L⁡(v)\|=q\|L(v)\|=q for all v∈VGv\\in V\_{G}, and u∈VGu\\in V\_{G} is an arbitrary fixed vertex; and

- •

  YY is a random independent set of HH chosen according to the hard-core model at fugacity λ\\lambda, and Y′Y^{\\prime} is YY conditioned on u∈V⁡(GY)u\\in V(G\_{Y}).

This section is focused on showing that, with suitable parameter choices, there is positive probability that the leftover – that is, the cover ℋY\\mathscr{H}\_{Y} together with the graph GYG\_{Y} – satisfies the conditions of Theorem [5\.1](#S5.Thmtheorem1 "Theorem 5.1 (‘The finishing blow’) ‣ Saturating independent sets ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory"). Since we only need to know about LY​(u)L\_{Y}(u) and deg∗⁡(x)\\deg^{\*}(x) for x∈L⁡(u)x\\in L(u) when u∈V⁡(GY)u\\in V(G\_{Y}), we can afford to condition on u∈V⁡(GY)u\\in V(G\_{Y}) in the probabilistic analysis. That is why we can fix uu and consider the random independent set Y′Y^{\\prime}, which by the spatial Markov property (Theorem [3\.1](#S3.Thmtheorem1 "Theorem 3.1 (Spatial Markov property of the hard-core model) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")) is distributed according to the hard-core model on H′=H−L⁡(u)H^{\\prime}=H-L(u).

We start with the observation that local occupancy for XX gives us useful information akin to local occupancy for Y′Y^{\\prime} from the perspective of each x∈L⁡(u)x\\in L(u).

###### Theorem 5\.2 (Local occupancy in the cover graph)

Let x∈L⁡(u)x\\in L(u) and let F=H′​\[NH​(x)∖N⁡(Y′∖NH​(x))\]F=H^{\\prime}\[N\_{H}(x)\\setminus N(Y^{\\prime}\\setminus N\_{H}(x))\], where H′=H−L⁡(u)H^{\\prime}=H-L(u). Then

 | ℙ⁡(x∈LY′​(u)∣F)\\displaystyle\\mathbb{P}(x\\in L\_{Y^{\\prime}}(u)\\mid F) | =1ZF​(λ).\\displaystyle=\\frac{1}{Z\_{F}(\\lambda)}. |  | (8.8)

Moreover, conditioned on any realization of Y′∖NH​(x)Y^{\\prime}\\setminus N\_{H}(x),

 | β​λ1\+λ​ℙ​(x∈LY′​(u))\+γ​𝔼​\|NH​(x)∩Y′\|≥1.\\beta\\frac{\\lambda}{1+\\lambda}\\mathbb{P}(x\\in L\_{Y^{\\prime}}(u))+\\gamma\\mathbb{E}\|N\_{H}(x)\\cap Y^{\\prime}\|\\geq 1\. |  | (8.9)

In some sense, the graph FF here is the neighbourhood of xx uncovered by Y′Y^{\\prime}, although one must take care with the definition since we condition on u∈GYu\\in G\_{Y} and we do not wish to include vertices of L⁡(u)L(u) in this neighbourhood.

To see how Theorem [5\.2](#S5.Thmtheorem2 "Theorem 5.2 (Local occupancy in the cover graph) ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") holds, we note that x∈LY′​(u)x\\in L\_{Y^{\\prime}}(u) if and only if Y′∩NH​(x)=∅Y^{\\prime}\\cap N\_{H}(x)=\\varnothing, and also that the set NH​(x)∩Y′N\_{H}(x)\\cap Y^{\\prime} of occupied neighbours of xx is simply the set of occupied vertices in FF. Then the spatial Markov property (Theorem [3\.1](#S3.Thmtheorem1 "Theorem 3.1 (Spatial Markov property of the hard-core model) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")) gives

|  | ℙ⁡(x∈LY′​(u)∣F)\\displaystyle\\mathbb{P}(x\\in L\_{Y^{\\prime}}(u)\\mid F) | =1ZF​(λ)and𝔼\[\|NH(x)∩Y′\|∣F\]=λ​ZF′​(λ)ZF​(λ),\\displaystyle=\\frac{1}{Z\_{F}(\\lambda)}\\hskip 10\.00002pt\\text{and}\\hskip 10\.00002pt\\mathbb{E}\[\|N\_{H}(x)\\cap Y^{\\prime}\|\\mid F\]=\\frac{\\lambda Z\_{F}^{\\prime}(\\lambda)}{Z\_{F}(\\lambda)}, |  |
| --- | --- | --- | --- |

as required for the equation ([8\.8](#S5.E8 "In Theorem 5.2 (Local occupancy in the cover graph) ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory")). But H′​\[NH​(x)\]H^{\\prime}\[N\_{H}(x)\] is isomorphic to an induced subgraph of G⁡\[N⁡(u)\]G\[N(u)\], and hence FF is too, for any realization of Y′∖NH​(x)Y^{\\prime}\\setminus N\_{H}(x). This permits an application of the local occupancy condition that we assume for XX, and the inequality ([8\.9](#S5.E9 "In Theorem 5.2 (Local occupancy in the cover graph) ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory")) now follows from the inequality ([8\.5](#S3.E5 "In Key Definition ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")).

Theorem [5\.2](#S5.Thmtheorem2 "Theorem 5.2 (Local occupancy in the cover graph) ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") clearly requires the additional power of the condition in the Key Definition, in comparison with the weaker conditions in Theorem [3\.2](#S3.Thmtheorem2 "Theorem 3.2 ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"). Under the weaker conditions for XX, it is unclear how one could conclude anything useful about the hard-core model on a cover of GG. For the remainder of this section, we make no further reference to XX, save for the consequences that it has for Y′Y^{\\prime} as per Theorem [5\.2](#S5.Thmtheorem2 "Theorem 5.2 (Local occupancy in the cover graph) ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory").

The following result gives a lower bound on the quantity 𝔼​\|LY′​(u)\|\\mathbb{E}\|L\_{Y^{\\prime}}(u)\|, the expected size of a list in the leftover cover, and implies an upper bound on the quantity 𝔼​degℋY′∗⁡(x)\\mathbb{E}\\deg^{\*}\_{\\mathscr{H}\_{Y^{\\prime}}}(x), the expected colour degree of any vertex xx in the leftover cover. This shows that on the level of the first moment the setup of Theorem [5\.1](#S5.Thmtheorem1 "Theorem 5.1 (‘The finishing blow’) ‣ Saturating independent sets ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") is attainable. We will subsequently establish concentration.

For clarity, we state the first moment result with no additional conditioning beyond u∈V⁡(GY)u\\in V(G\_{Y}), but crucially we will also observe that they hold conditioned on any realization of Y′∖L⁡(N⁡(u))Y^{\\prime}\\setminus L(N(u)). Avoiding explicit conditioning in the proof considerably lightens the notation.

###### Theorem 5\.3

Under the standing assumptions,

|  | 𝔼​\|LY′​(u)\|≥1\+λβ​λ​(q−γ​Δ)\\mathbb{E}\|L\_{Y^{\\prime}}(u)\|\\geq\\frac{1+\\lambda}{\\beta\\lambda}(q-\\gamma\\Delta) |  |
| --- | --- | --- |

and, for any x∈L⁡(u)x\\in L(u) and any d≥0d\\geq 0, conditioned also on x∈LY′​(u)x\\in L\_{Y^{\\prime}}(u),

 | ℙ⁡(degℋY′∗⁡(x)≥d)≤maxF⊆G⁡\[N⁡(u)\],\|V⁡(F)\|=d⁡1ZF​(λ).\\mathbb{P}(\\deg^{\*}\_{\\mathscr{H}\_{Y^{\\prime}}}(x)\\geq d)\\leq\\max\_{\\begin{subarray}{c}F\\subseteq G\[N(u)\],\\\\ \|V(F)\|=d\\end{subarray}}\\frac{1}{Z\_{F}(\\lambda)}. |  | (8.10)

Moreover, the same bounds hold when additionally conditioning on any realization of Y′∖L⁡(N⁡(u))Y^{\\prime}\\setminus L(N(u)).

Given the identity 𝔼​R=∑d=1∞ℙ⁡(R≥d)\\mathbb{E}R=\\sum\_{d=1}^{\\infty}\\mathbb{P}(R\\geq d), which holds for random variables RR supported on the non-negative integers with finite mean, it follows immediately from ([8\.10](#S5.E10 "In Theorem 5.3 ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory")) that

|  | 𝔼⁡\[degℋY′∗⁡(x)\]≤∑d=1ΔmaxF⊆G⁡\[N⁡(u)\],\|V⁡(F)\|=d⁡1ZF​(λ).\\mathbb{E}\[\\deg^{\*}\_{\\mathscr{H}\_{Y^{\\prime}}}(x)\]\\leq\\sum\_{d=1}^{\\Delta}\\max\_{\\begin{subarray}{c}F\\subseteq G\[N(u)\],\\\\ \|V(F)\|=d\\end{subarray}}\\frac{1}{Z\_{F}(\\lambda)}. |  |
| --- | --- | --- |

Due to the rather general setup, it is challenging to interpret the implications of Theorem [5\.3](#S5.Thmtheorem3 "Theorem 5.3 ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory"). We can substitute in bounds on the ZF​(λ)Z\_{F}(\\lambda) terms subject to local information. In the setting discussed in Section [1](#S1 "1 Introduction ‣ 8The hard-core model in graph theory"), we needed to allow for complete graphs FF and hence we could only ensure that ZF​(λ)≥1\+d​λZ\_{F}(\\lambda)\\geq 1+d\\lambda for \|V⁡(F)\|=d\|V(F)\|=d. But in the setting of triangle-free graphs, FF contains no edges and we may use the stronger bound ZF​(λ)≥(1\+λ)dZ\_{F}(\\lambda)\\geq(1+\\lambda)^{d}. In either case, we see that Theorem [5\.3](#S5.Thmtheorem3 "Theorem 5.3 ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") provides an understanding of the first moment of quantities relevant to Theorem [5\.1](#S5.Thmtheorem1 "Theorem 5.1 (‘The finishing blow’) ‣ Saturating independent sets ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory").

To see why Theorem [5\.3](#S5.Thmtheorem3 "Theorem 5.3 ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") holds, the first inequality follows from Theorem [5\.2](#S5.Thmtheorem2 "Theorem 5.2 (Local occupancy in the cover graph) ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory"). For, if we sum the inequality ([8\.9](#S5.E9 "In Theorem 5.2 (Local occupancy in the cover graph) ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory")) over all vertices x∈L⁡(u)x\\in L(u) we get

|  | β​λ1\+λ​𝔼​\|LY′​(u)\|\+γ​∑x∈L⁡(u)𝔼​\|NH​(x)∩Y′\|≥q.\\beta\\frac{\\lambda}{1+\\lambda}\\mathbb{E}\|L\_{Y^{\\prime}}(u)\|+\\gamma\\sum\_{x\\in L(u)}\\mathbb{E}\|N\_{H}(x)\\cap Y^{\\prime}\|\\geq q. |  |
| --- | --- | --- |

Here, the sum over x∈L⁡(u)x\\in L(u) simply counts the expected number of neighbours vv of uu (in GG) which satisfy \|Y′∩L⁡(v)\|=1\|Y^{\\prime}\\cap L(v)\|=1, and this is clearly at most Δ\\Delta. Rearranging, we have the required bound on 𝔼​\|LY′​(u)\|\\mathbb{E}\|L\_{Y^{\\prime}}(u)\|.

By Theorem [5\.2](#S5.Thmtheorem2 "Theorem 5.2 (Local occupancy in the cover graph) ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") again, we have the equality ([8\.8](#S5.E8 "In Theorem 5.2 (Local occupancy in the cover graph) ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory")), which states that ℙ⁡(x∈LY′​(u)∣F)=1/ZF​(λ)\\mathbb{P}(x\\in L\_{Y^{\\prime}}(u)\\mid F)=1/Z\_{F}(\\lambda) when F=H′​\[NH​(x)∖(Y′∖NH​(x))\]F=H^{\\prime}\[N\_{H}(x)\\setminus(Y^{\\prime}\\setminus N\_{H}(x))\]. Thus, for the probability bound, it suffices to ensure that whenever \|V⁡(F)\|≥d\|V(F)\|\\geq d, we have that ZF​(λ)Z\_{F}(\\lambda) is large enough. But since all such FF are isomorphic to subgraphs of G⁡\[N⁡(u)\]G\[N(u)\], and since ZF​(λ)≤ZF′​(λ)Z\_{F}(\\lambda)\\leq Z\_{F^{\\prime}}(\\lambda) whenever F⊆F′F\\subseteq F^{\\prime}, this is guaranteed by the statement of the theorem.

The same bounds also hold subject to the additional conditioning on Y′∖L⁡(N⁡(u))Y^{\\prime}\\setminus L(N(u)) because all we need is a property of all subgraphs FF that arise as subgraphs of G⁡\[N⁡(u)\]G\[N(u)\]. In particular, Theorem [5\.2](#S5.Thmtheorem2 "Theorem 5.2 (Local occupancy in the cover graph) ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") holds subject to such conditioning, and this establishes Theorem [5\.3](#S5.Thmtheorem3 "Theorem 5.3 ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory").

Concentration is a simple matter in our setup: we show that a Chernoff bound applies for the list size in the leftover, and we use a union bound for the colour degrees.

###### Theorem 5\.4

|  | ℙ⁡(\|LY′​(u)\|≤1\+λ2​β​λ​(q−γ​Δ))≤exp⁡(−1\+λ8​β​λ​(q−γ​Δ)).\\mathbb{P}\\left(\|L\_{Y^{\\prime}}(u)\|\\leq\\frac{1+\\lambda}{2\\beta\\lambda}(q-\\gamma\\Delta)\\right)\\leq\\exp\\left(-\\frac{1+\\lambda}{8\\beta\\lambda}(q-\\gamma\\Delta)\\right). |  |
| --- | --- | --- |

For any fixed dd, the probability that there exists some x∈LY′​(u)x\\in L\_{Y^{\\prime}}(u) with degℋY∗⁡(x)≥d\\deg^{\*}\_{\\mathscr{H}\_{Y}}(x)\\geq d is at most

|  | q​maxF⊆G⁡\[N⁡(u)\],\|V⁡(F)\|=d​1ZF​(λ).q\\max\_{\\begin{subarray}{c}F\\subseteq G\[N(u)\],\\\\ \|V(F)\|=d\\end{subarray}}\\frac{1}{Z\_{F}(\\lambda)}. |  |
| --- | --- | --- |

Moreover, we have the same bounds conditioned on any realization of Y′∖L⁡(N⁡(u))Y^{\\prime}\\setminus L(N(u)).

The first bound is an application of a well-known Chernoff bound for negatively correlated random variables. Since \|LY′​(u)\|\|L\_{Y^{\\prime}}(u)\| is the sum of the indicator random variables ZxZ\_{x} that x∈LY′​(u)x\\in L\_{Y^{\\prime}}(u), it suffices to show that Zx′=1−ZxZ^{\\prime}\_{x}=1-Z\_{x} over x∈L⁡(u)x\\in L(u) are negatively correlated. We might expect negative correlation, by the heuristic that if x=(u,i)x=(u,i) is in x∈LY′​(u)x\\in L\_{Y^{\\prime}}(u), then Y′Y^{\\prime} cannot signify the colour ii being used on N⁡(u)N(u), and hence other colours are more likely to be used on N⁡(u)N(u) and so not appear in LY′​(u)L\_{Y^{\\prime}}(u).

It is enough to show, for all x∈L⁡(u)x\\in L(u) and S⊆L⁡(u)∖{x}S\\subseteq L(u)\\setminus\\{x\\}, that

|  | ℙ⁡(x∉LY′​(u)∣S∩LY′​(u)=∅)≤ℙ⁡(x∈LY′​(u)),\\mathbb{P}(x\\notin L\_{Y^{\\prime}}(u)\\mid S\\cap L\_{Y^{\\prime}}(u)=\\varnothing)\\leq\\mathbb{P}(x\\in L\_{Y^{\\prime}}(u)), |  |
| --- | --- | --- |

which is equivalent to

|  | ℙ⁡(Y′∩NH​(y)≠∅ for all y∈S\|Y′∩NH​(x)=∅)≥ℙ⁡(S∩LY′​(u)=∅).\\mathbb{P}\\big(\\text{$Y^{\\prime}\\cap N\_{H}(y)\\neq\\varnothing$ for all $y\\in S\\mid Y^{\\prime}\\cap N\_{H}(x)=\\varnothing$}\\big)\\geq\\mathbb{P}(S\\cap L\_{Y^{\\prime}}(u)=\\varnothing). |  |
| --- | --- | --- |

In the triangle-free case this holds because the sets NH​(x)∖L​(u)N\_{H}(x)\\setminus L(u) and NH​(S)∖L​(u)N\_{H}(S)\\setminus L(u) are disjoint, and in the general case negative correlation can be established with a more involved argument.

The second bound in Theorem [5\.4](#S5.Thmtheorem4 "Theorem 5.4 ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") follows from the inequality ([8\.10](#S5.E10 "In Theorem 5.3 ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory")) and a union bound over the qq elements x∈L⁡(u)x\\in L(u).

### Putting it all together

###### Theorem 5\.5 (Chromatic number via local occupancy)

Suppose that the hard-core model on GG at fugacity λ\\lambda has local (β,γ)(\\beta,\\gamma)\-occupancy, and that for q\>0q\>0 there is some d≥2e​log⁡(2​e​Δ3)d\\geq\\frac{2}{e}\\log(2e\\Delta^{3}) such that

 | 1\+λβ​λ​(q−γ​Δ)\\displaystyle\\frac{1+\\lambda}{\\beta\\lambda}(q-\\gamma\\Delta) | ≥4edand\\displaystyle\\geq 4ed\\hskip 10\.00002pt\\text{and} |  | (8.11)

 | maxu∈VG⁡maxF⊆G⁡\[N⁡(u)\],\|V⁡(F)\|=d​1ZF​(λ)\\displaystyle\\max\_{u\\in V\_{G}}\\max\_{\\begin{subarray}{c}F\\subseteq G\[N(u)\],\\\\ \|V(F)\|=d\\end{subarray}}\\frac{1}{Z\_{F}(\\lambda)} | ≤12​e​q​Δ3.\\displaystyle\\leq\\frac{1}{2eq\\Delta^{3}}. |  | (8.12)

Then χ⁡(G)≤q\\chi(G)\\leq q.

To see this, we use the Lovász local lemma to guarantee an independent set II in HH for which the conditions of Theorem [5\.1](#S5.Thmtheorem1 "Theorem 5.1 (‘The finishing blow’) ‣ Saturating independent sets ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") hold in ℋI\\mathscr{H}\_{I}. For u∈VGu\\in V\_{G}, let AuA\_{u} be the bad event that u∈V⁡(GY)u\\in V(G\_{Y}) and \|LY​(u)\|\<2​e​d\|L\_{Y}(u)\|\<2ed, and let BuB\_{u} be the bad event that u∈V⁡(GY)u\\in V(G\_{Y}) and there exists some x∈LY​(u)x\\in L\_{Y}(u) with degℋY∗⁡(x)\>d\\deg^{\*}\_{\\mathscr{H}\_{Y}}(x)\>d. We consider the family of events Cu=Au∪BuC\_{u}=A\_{u}\\cup B\_{u} in the local lemma. Note that CuC\_{u} is independent of CvC\_{v} for any v∈VG∖N3​\[u\]v\\in V\_{G}\\setminus N^{3}\[u\]. This is because the bad events are all properties of the list LY​(u)L\_{Y}(u) of uu in the leftover cover, and this is fixed by the intersection of YY with NH​(L​(u))N\_{H}(L(u)). If the distance in GG between uu and vv is at least 44, then NH​(L​(u))N\_{H}(L(u)) and NH​(L​(v))N\_{H}(L(v)) are disjoint. Since \|N3​\[u\]\|≤Δ3\|N^{3}\[u\]\|\\leq\\Delta^{3}, it suffices to show that ℙ⁡(Au),ℙ⁡(Bu)≤1/(2​e​Δ3)\\mathbb{P}(A\_{u}),\\mathbb{P}(B\_{u})\\leq 1/(2e\\Delta^{3}).

The bound ℙ⁡(Au)≤1/(2​e​Δ3)\\mathbb{P}(A\_{u})\\leq 1/(2e\\Delta^{3}) follows from Theorem [5\.4](#S5.Thmtheorem4 "Theorem 5.4 ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory"), the condition ([8\.11](#S5.E11 "In Theorem 5.5 (Chromatic number via local occupancy) ‣ Putting it all together ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory")) and the lower bound on dd. The bound ℙ⁡(Bu)≤1/(2​e​Δ3)\\mathbb{P}(B\_{u})\\leq 1/(2e\\Delta^{3}) follows from Theorem [5\.4](#S5.Thmtheorem4 "Theorem 5.4 ‣ Random independent sets in cover graphs ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") and the condition ([8\.12](#S5.E12 "In Theorem 5.5 (Chromatic number via local occupancy) ‣ Putting it all together ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory")). This establishes Theorem [5\.5](#S5.Thmtheorem5 "Theorem 5.5 (Chromatic number via local occupancy) ‣ Putting it all together ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory").

The astute reader may already have noticed that the setup above straightforwardly generalizes to list colouring, and so we can obtain the following results mainly as consequences of the local occupancy analyses of Section [4](#S4 "4 Local occupancy examples ‣ 8The hard-core model in graph theory"). The first of these is Molloy’s theorem \[[62](#bib.bib62)\], while the second and third are smooth generalizations of Molloy’s theorem as shown in \[[33](#bib.bib33)\].

###### Corollary

Let GG be a graph of maximum degree Δ\\Delta.

1. (a)

   If GG is triangle-free, then χℓ​(G)≤(1\+o⁡(1))​Δ/log⁡Δ\\chi\_{\\ell}(G)\\leq(1+o(1))\\Delta/\\log\\Delta.

2. (b)

   If each vertex of GG is contained in at most tt triangles for some t≤o⁡(Δ2)t\\leq o(\\Delta^{2}), then χℓ​(G)≤(1\+o⁡(1))​Δ/log⁡(Δ/1\+t)\\chi\_{\\ell}(G)\\leq(1+o(1))\\Delta/\\log(\\Delta/\\sqrt{1+t}).

3. (c)

   If GG is CkC\_{k}\-free for 3≤k≤o⁡(Δ)3\\leq k\\leq o(\\Delta), then χℓ​(G)≤(1\+o⁡(1))​Δ/log⁡(Δ/k)\\chi\_{\\ell}(G)\\leq(1+o(1))\\Delta/\\log(\\Delta/k).

We established the fractional variants of these upper bounds in Section [4](#S4 "4 Local occupancy examples ‣ 8The hard-core model in graph theory"). To see the above corollary, what remains is to show that the ‘mild’ additional conditions of Theorem [5\.5](#S5.Thmtheorem5 "Theorem 5.5 (Chromatic number via local occupancy) ‣ Putting it all together ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") hold, and to study the asymptotic growth of the resulting bounds on the list chromatic number. In each case we have a bound ρ\\rho on the average degree in any subgraph of a neighbourhood in GG, and we can thus apply Theorems [4\.3](#S4.Thmtheorem3 "Theorem 4.3 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory") and [4\.4](#S4.Thmtheorem4 "Theorem 4.4 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory"). For convenience, we have stated conditions which guarantee that ρ=o⁡(Δ)\\rho=o(\\Delta).

For part [(a)](#S5.I3.i1 "item (a) ‣ Corollary ‣ Putting it all together ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory"), the triangle-free case is ρ=0\\rho=0. Suppose that FF is a subgraph of a neighbourhood in GG with at least dd vertices. Then 1/ZF​(λ)≤1/bd{1}/{Z\_{F}(\\lambda)}\\leq{1}/{b^{d}}, where b=1\+λb=1+\\lambda. To satisfy inequality ([8\.12](#S5.E12 "In Theorem 5.5 (Chromatic number via local occupancy) ‣ Putting it all together ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory")) we can choose any dd such that d≥logb⁡(2​e​q​Δ3)d\\geq\\log\_{b}(2eq\\Delta^{3}), and since the desired list chromatic number bound follows from a simple greedy argument when q≥Δ\+1q\\geq\\Delta+1, it suffices to set d=logb⁡(2​e​Δ4)d=\\log\_{b}(2e\\Delta^{4}). It remains to show that there is some q=(1\+o⁡(1))​Δ/log⁡(Δ/ρ)q=(1+o(1))\\Delta/\\log(\\Delta/\\rho) satisfying ([8\.11](#S5.E11 "In Theorem 5.5 (Chromatic number via local occupancy) ‣ Putting it all together ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory")). Rearranging, we want

|  | q≥4​e​d​λ1\+λ​(β\+Δ′​γ),q\\geq\\frac{4ed\\lambda}{1+\\lambda}(\\beta+\\Delta^{\\prime}\\gamma), |  |
| --- | --- | --- |

where Δ′=(1\+λ)​Δ/(4​e​d​λ)\\Delta^{\\prime}=(1+\\lambda)\\Delta/(4ed\\lambda). Theorem [4\.2](#S4.Thmtheorem2 "Theorem 4.2 ‣ Triangle-free graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory") tells us that if we can choose λ\\lambda such that λ=o⁡(1)\\lambda=o(1) and log⁡(1/λ)=o⁡(log⁡Δ′)\\log(1/\\lambda)=o(\\log\\Delta^{\\prime}) as Δ→∞\\Delta\\to\\infty, then there are suitable choices of β\\beta and γ\\gamma such that β\+Δ′​γ∼Δ′/log⁡Δ′\\beta+\\Delta^{\\prime}\\gamma\\sim\\Delta^{\\prime}/\\log\\Delta^{\\prime}. With the choices λ=1/log⁡Δ\\lambda=1/\\log\\Delta and dd as above, we have that Δ′=Θ⁡(Δ/log⁡Δ)\\Delta^{\\prime}=\\Theta(\\Delta/\\log\\Delta), which gives us what we require. Then

|  | 4​e​d​λ1\+λ​(β\+Δ′​γ)∼4​e​d​λ1\+λ​Δ′log⁡Δ′=Δlog⁡Δ\+log⁡1\+λ4​e​d​λ∼Δlog⁡Δ.\\displaystyle\\frac{4ed\\lambda}{1+\\lambda}(\\beta+\\Delta^{\\prime}\\gamma)\\sim\\frac{4ed\\lambda}{1+\\lambda}\\frac{\\Delta^{\\prime}}{\\log\\Delta^{\\prime}}=\\frac{\\Delta}{\\log\\Delta+\\log\\frac{1+\\lambda}{4ed\\lambda}}\\sim\\frac{\\Delta}{\\log\\Delta}. |  |
| --- | --- | --- |

The case ρ\>0\\rho\>0 is similar. Without loss of generality, we may assume that ρ≥1\\rho\\geq 1. When FF is a subgraph of a neighbourhood in GG with at least dd vertices, Theorem [4\.3](#S4.Thmtheorem3 "Theorem 4.3 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory") implies that 1/ZF​(λ)≤1/bd{1}/{Z\_{F}(\\lambda)}\\leq{1}/{b^{d}}, with log⁡b=(1−(1\+λ)−ρ)/ρ\\log b=(1-(1+\\lambda)^{-\\rho})/\\rho. Again, we set d=logb⁡(2​e​Δ4)d=\\log\_{b}(2e\\Delta^{4}), and minimize the lower bound,

|  | 4​e​d​λ1\+λ​(β\+Δ′​γ),\\frac{4ed\\lambda}{1+\\lambda}(\\beta+\\Delta^{\\prime}\\gamma), |  |
| --- | --- | --- |

that we require on qq, where Δ′=(1\+λ)​Δ/(4​e​d​λ)\\Delta^{\\prime}=(1+\\lambda)\\Delta/(4ed\\lambda).

Theorem [4\.4](#S4.Thmtheorem4 "Theorem 4.4 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory") tells us that if we can choose λ\\lambda such that λ=o⁡(1)\\lambda=o(1) and log⁡(ρ/λ)=o⁡(log⁡(Δ′))\\log(\\rho/\\lambda)=o(\\log(\\Delta^{\\prime})) as Δ→∞\\Delta\\to\\infty, then there are suitable choices of β\\beta and γ\\gamma such that β\+Δ′​γ∼Δ′/log⁡(Δ′/ρ)\\beta+\\Delta^{\\prime}\\gamma\\sim\\Delta^{\\prime}/\\log(\\Delta^{\\prime}/\\rho). Using that ρ≥1\\rho\\geq 1 and ρ=o⁡(Δ)\\rho=o(\\Delta), with the choices 1/λ=ρ​log⁡(Δ/ρ)1/\\lambda=\\rho\\log(\\Delta/\\rho) and dd as above, we deduce that Δ′=Θ⁡(Δ/log⁡Δ)\\Delta^{\\prime}=\\Theta(\\Delta/\\log\\Delta) and hence that log⁡(ρ/λ)=log⁡(log⁡(Δ/ρ))=o⁡(log⁡(Δ′))\\log(\\rho/\\lambda)=\\log(\\log(\\Delta/\\rho))=o(\\log(\\Delta^{\\prime})), as required. Then

|  | 4​e​d​λ1\+λ​(β\+Δ′​γ)∼4​e​d​λ1\+λ​Δ′log⁡(Δ′/ρ)=Δlog⁡(Δ/ρ)\+log⁡1\+λ4​e​d​λ∼Δlog⁡(Δ/ρ).\\displaystyle\\frac{4ed\\lambda}{1+\\lambda}(\\beta+\\Delta^{\\prime}\\gamma)\\sim\\frac{4ed\\lambda}{1+\\lambda}\\frac{\\Delta^{\\prime}}{\\log(\\Delta^{\\prime}/\\rho)}=\\frac{\\Delta}{\\log(\\Delta/\\rho)+\\log\\frac{1+\\lambda}{4ed\\lambda}}\\sim\\frac{\\Delta}{\\log(\\Delta/\\rho)}. |  |
| --- | --- | --- |

The result now follows because we can take ρ=2​t\\rho=\\sqrt{2t} for part [(b)](#S5.I3.i2 "item (b) ‣ Corollary ‣ Putting it all together ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory") and ρ=k−3\\rho=k-3 for part [(c)](#S5.I3.i3 "item (c) ‣ Corollary ‣ Putting it all together ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory"). The final detail is to argue that log⁡(Δ/2​t)∼log⁡(Δ/1\+t)\\log(\\Delta/\\sqrt{2t})\\sim\\log(\\Delta/\\sqrt{1+t}) and log⁡(Δ/(k−3))∼log⁡(Δ/k)\\log(\\Delta/(k-3))\\sim\\log(\\Delta/k) under the present assumptions, and this is simple asymptotic analysis.

## 6 The occupancy fraction of regular graphs

In this section, we change tack slightly by seeking upper bounds on the occupancy fraction αG​(λ)\\alpha\_{G}(\\lambda) over families of graphs GG. It is immediately apparent that this is not an interesting problem for bounded-degree graphs, because

|  | ℙ⁡(u∈X)≤λ1\+λ​ℙ​(\|X∩N⁡(u)\|=0)≤λ1\+λ\\mathbb{P}(u\\in X)\\leq\\frac{\\lambda}{1+\\lambda}\\mathbb{P}(\|X\\cap N(u)\|=0)\\leq\\frac{\\lambda}{1+\\lambda} |  |
| --- | --- | --- |

for any vertex uu in any graph, and this bound is tight when uu is an isolated vertex. For this reason, we impose the stronger condition of dd\-regularity instead of merely an upper bound on the degrees.

As we have already carried out the requisite analysis in the hard-core model, it remains to carefully optimize them in different classes of graphs. We start with a result from \[[30](#bib.bib30)\], although we give an alternative proof of Perkins that was published in Zhao’s survey \[[80](#bib.bib80)\].

###### Theorem 6\.1

For any λ\>0\\lambda\>0 and any dd\-regular graph G=(V,E)G=(V,E),

|  | αG​(λ)≤αKd,d​(λ) and ZG​(λ)1/\|V⁡(G)\|≤ZKd,d​(λ)1/(2​d).\\displaystyle\\alpha\_{G}(\\lambda)\\leq\\alpha\_{K\_{d,d}}(\\lambda)\\hskip 10\.00002pt\\text{ and }\\hskip 10\.00002ptZ\_{G}(\\lambda)^{1/\|V(G)\|}\\leq Z\_{K\_{d,d}}(\\lambda)^{1/(2d)}. |  |
| --- | --- | --- |

To see why this result holds, we write n=\|V\|n=\|V\| and recall that αG​(λ)=1n​∑u∈Vℙ⁡(u∈X)\\alpha\_{G}(\\lambda)=\\frac{1}{n}\\sum\_{u\\in V}\\mathbb{P}(u\\in X), where XX is distributed according to the hard-core model on GG at fugacity λ\\lambda. We reveal Yu=\|X∩N⁡(u)\|Y\_{u}=\|X\\cap N(u)\| and observe that

|  | αG​(λ)=1n​∑u∈Vλ1\+λ​ℙ​(Yu=0)=1d​n​∑u∈V𝔼​Yu,\\alpha\_{G}(\\lambda)=\\frac{1}{n}\\sum\_{u\\in V}\\frac{\\lambda}{1+\\lambda}\\mathbb{P}(Y\_{u}=0)=\\frac{1}{dn}\\sum\_{u\\in V}\\mathbb{E}Y\_{u}, |  |
| --- | --- | --- |

by a calculation from Section [1](#S1 "1 Introduction ‣ 8The hard-core model in graph theory"). Here, the first equality follows from the spatial Markov property and the second equality uses the fact that each vertex appears dd times in the double sum ∑u∈V∑v∈N⁡(u)ℙ⁡(v∈X)=∑u∈V𝔼​Yu\\sum\_{u\\in V}\\sum\_{v\\in N(u)}\\mathbb{P}(v\\in X)=\\sum\_{u\\in V}\\mathbb{E}Y\_{u}. We can further simplify our expressions for αG​(λ)\\alpha\_{G}(\\lambda), by defining YY to be YuY\_{u} for a uniformly random choice of uu and writing qi=ℙ⁡(Y=i)q\_{i}=\\mathbb{P}(Y=i). By linearity of expectation, we have

|  | αG​(λ)\\displaystyle\\alpha\_{G}(\\lambda) | =λ1\+λ​ℙ​(Y=0)=1d​𝔼​Y=λ1\+λ​q0=1d​∑i=1di​qi.\\displaystyle=\\frac{\\lambda}{1+\\lambda}\\mathbb{P}(Y=0)=\\frac{1}{d}\\mathbb{E}Y=\\frac{\\lambda}{1+\\lambda}q\_{0}=\\frac{1}{d}\\sum\_{i=1}^{d}iq\_{i}. |  |
| --- | --- | --- | --- |

The ‘objective function’ αG​(λ)\\alpha\_{G}(\\lambda) is clearly linear in the graph-dependent variables qiq\_{i}, and we have linear constraints: qi≥0q\_{i}\\geq 0, ∑iqi=1\\sum\_{i}q\_{i}=1, and the equality above.

The main idea now is to relax the above optimization problem, which formally is over all probability vectors 𝐪=(q0,q1,…,qd)\\mathbf{q}=(q\_{0},q\_{1},\\dotsc,q\_{d}) that arise as the distribution of YY on a dd\-regular graph, to a linear program over all real vectors 𝐪∈ℝd\+1\\mathbf{q}\\in\\mathbb{R}^{d+1}. For high-quality bounds, we need a definition of YY that reveals enough graph structure to capture the class of interest, and we want to include as many valid linear constraints as possible in order to reduce the difference between the true optimum and the optimum of the relaxation. Thus far, we are missing some important constraints. Rather like the constraint used to establish the condition in ([8\.7](#S4.E7 "In Fractional version of Reed’s conjecture ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory")), for i≥1i\\geq 1 we can take any realization of the random independent set XX and random vertex uu which yields Y=iY=i, and form X′X^{\\prime} by removing any vertex in X∩N⁡(u)X\\cap N(u). This gives a pair (X′,u)(X^{\\prime},u) for which we would find Y=i−1Y=i-1. The important thing here is to take into account both any overcounting and the change in size \|X\|=\|X′\|\+1\|X\|=\|X^{\\prime}\|+1 which entails a factor of λ\\lambda in the probabilities. Each such X′X^{\\prime} can be found by removing a vertex from at most d−i−1d-i-1 different XXs, and each XX can have a vertex removed in ii ways, yielding the constraint

 | (d−i−1)​qi−1​λ≥i​qi.(d-i-1)q\_{i-1}\\lambda\\geq iq\_{i}. |  | (8.13)

Intuitively, these constraints help to reduce the maximum of the linear program, as, for i≥2i\\geq 2, making qiq\_{i} smaller and qjq\_{j} larger, for some 1≤j\<i1\\leq j\<i, reduces αG​(λ)\\alpha\_{G}(\\lambda) via the expression as 𝔼​Y/d\\mathbb{E}Y/d.

It remains to solve the relaxed program and find that things work out perfectly: the optimum of the relaxed program is attainable by a graph in our class – namely, Kd,dK\_{d,d}. While standard duality techniques make this somewhat straightforward, for completeness we give an elementary analysis.

We start by proving that if a vector 𝐪\\mathbf{q} achieves the maximum, then the inequality ([8\.13](#S6.E13 "In 6 The occupancy fraction of regular graphs ‣ 8The hard-core model in graph theory")) must hold with equality for 2≤i≤d2\\leq i\\leq d; this follows by a simple re-weighting argument. If for i≥2i\\geq 2 we have strict inequality, then for a small enough ε\>0\\varepsilon\>0 we can increase q0q\_{0} by ε\\varepsilon, decrease qi−1q\_{i-1} by (d​λ1\+λ\+i)​ε\\left(\\frac{d\\lambda}{1+\\lambda}+i\\right)\\varepsilon and increase qiq\_{i} by (d​λ1\+λ\+i−1)​ε\\left(\\frac{d\\lambda}{1+\\lambda}+i-1\\right)\\varepsilon, while maintaining all the constraints. But since we have increased q0q\_{0} we have also increased the objective value, which is a contradiction. It is now a simple, if tedious, calculation to show that there is precisely one vector 𝐪\\mathbf{q} that achieves equality in ([8\.13](#S6.E13 "In 6 The occupancy fraction of regular graphs ‣ 8The hard-core model in graph theory")) for 2≤i≤d2\\leq i\\leq d, while satisfying all the other constraints, and that the vector 𝐪\\mathbf{q} is exactly the distribution of YY when the graph is Kd,dK\_{d,d}.

Recalling ([8\.3](#S3.E3 "In 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")), we then integrate 𝔼​\|X\|/λ\\mathbb{E}\|X\|/\\lambda to obtain an estimate on log⁡ZG​(λ)\\log Z\_{G}(\\lambda) for the second assertion. This establishes Theorem [6\.1](#S6.Thmtheorem1 "Theorem 6.1 ‣ 6 The occupancy fraction of regular graphs ‣ 8The hard-core model in graph theory").

The above ideas can be applied to a setting with much more challenging graph structure. Recall that, given a graph G=(V,E)G=(V,E), the *line graph* L⁡(G)L(G) is a graph with vertex-set EE, where we connect two edges of GG in L⁡(G)L(G) if they share a common vertex. As the line graph of a dd\-regular simple graph is 2​(d−1)2(d-1)\-regular, it turns out that if we tolerate a slight change in the parameter we can then ask for a version of Theorem [6\.1](#S6.Thmtheorem1 "Theorem 6.1 ‣ 6 The occupancy fraction of regular graphs ‣ 8The hard-core model in graph theory") over the class of line graphs of regular graphs. For d≥3d\\geq 3, the graph Kd,dK\_{d,d} is not a line graph, and so we might hope for an improved upper bound. The following tight result from \[[30](#bib.bib30)\] establishes that L⁡(Kd,d)L(K\_{d,d}) is the extremal graph.

###### Theorem 6\.2

For any λ\>0\\lambda\>0 and any dd\-regular graph G=(V,E)G=(V,E),

|  | αL⁡(G)​(λ)≤αL⁡(Kd,d)​(λ) and ZL⁡(G)​(λ)1/\|E\|≤ZL⁡(Kd,d)​(λ)1/d2.\\displaystyle\\alpha\_{L(G)}(\\lambda)\\leq\\alpha\_{L(K\_{d,d})}(\\lambda)\\hskip 10\.00002pt\\text{ and }\\hskip 10\.00002ptZ\_{L(G)}(\\lambda)^{1/\|E\|}\\leq Z\_{L(K\_{d,d})}(\\lambda)^{1/d^{2}}. |  |
| --- | --- | --- |

The proof of this result is similar to the above, but in the line graph we take a random independent set XX from the hard-core model and reveal the graph structure on FN⁡\[e\]F\_{N\[e\]}, instead of merely \|X∩N⁡(e)\|\|X\\cap N(e)\|; this gives us more room to express constraints on the distributions involved. The solution of the resulting linear program is also significantly more involved. We note that, whereas there are alternative and sometimes more general proofs of the partition function bound in Theorem [6\.1](#S6.Thmtheorem1 "Theorem 6.1 ‣ 6 The occupancy fraction of regular graphs ‣ 8The hard-core model in graph theory"), using the entropy method of Kahn \[[52](#bib.bib52)\], \[[79](#bib.bib79)\] or Hölder-type inequalities (see \[[61](#bib.bib61)\], \[[68](#bib.bib68)\] and \[[69](#bib.bib69)\]), we know of no alternative proof of the partition function bound in Theorem [6\.2](#S6.Thmtheorem2 "Theorem 6.2 ‣ 6 The occupancy fraction of regular graphs ‣ 8The hard-core model in graph theory"). We can also observe consequences of the additional strength of occupancy fraction bounds over partition function bounds in some circumstances. It was shown in \[[31](#bib.bib31)\] that one can integrate the bound on occupancy fraction in triangle-free graphs to get the best-known lower bound on the total number ZG​(1)Z\_{G}(1) of independent sets in nn\-vertex triangle-free graphs GG. The analogous result for the hard-sphere model in \[[50](#bib.bib50)\] gives a lower bound on the entropy (roughly, the quantity) of sphere packings, rather than just their density.

## 7 Barriers

Our main goal in this chapter has been to show the main principles behind the utility of the hard-core model in graph theory, especially via the local occupancy framework. Early on, in our discussion shortly following ([8\.2](#S1.E2 "In A toy example ‣ 1 Introduction ‣ 8The hard-core model in graph theory")), we mentioned that the condition we use cannot be improved in general. Put in another, perhaps blatantly obvious, way, the local occupancy condition is sharp for cliques in the most general (bounded-degree) circumstances, in which neighbourhoods are permitted maximum density.

We next discuss sharpness and barriers nearer the opposite end with respect to local density – that is, triangle-free graphs. We first recap our analysis for triangle-free graphs. We established local (β,γ)(\\beta,\\gamma)\-occupancy with specific functions β\\beta and γ\\gamma of λ\\lambda, whereby the optimization for a suitable choice of λ\\lambda tells us that β\+γ​Δ\\beta+\\gamma\\Delta can be as small as (1\+o⁡(1))​Δ/log⁡Δ(1+o(1))\\Delta/\\log\\Delta as Δ→∞\\Delta\\to\\infty. As corollaries of Theorem [3\.3](#S3.Thmtheorem3 "Theorem 3.3 (Occupancy fraction via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), Theorem [3\.4](#S3.Thmtheorem4 "Theorem 3.4 (Fractional chromatic number via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"), and Theorem [5\.5](#S5.Thmtheorem5 "Theorem 5.5 (Chromatic number via local occupancy) ‣ Putting it all together ‣ 5 The local lemma and graph colouring ‣ 8The hard-core model in graph theory"), we deduced the following statements, for any triangle-free GG of maximum degree Δ\\Delta, in increasing order of strength, as Δ→∞\\Delta\\to\\infty:

|  | α⁡(G)≳n​log⁡ΔΔ,χf​(G)≲Δlog⁡Δ,χ⁡(G)≲Δlog⁡Δ.\\displaystyle\\alpha(G)\\gtrsim\\frac{n\\log\\Delta}{\\Delta},\\hskip 20\.00003pt\\chi\_{f}(G)\\lesssim\\frac{\\Delta}{\\log\\Delta},\\hskip 20\.00003pt\\chi(G)\\lesssim\\frac{\\Delta}{\\log\\Delta}. |  |
| --- | --- | --- |

We next recall the off-diagonal Ramsey numbers and the asymptotic lower bound R⁡(3,k)≳k2/(4​log⁡k)R(3,k)\\gtrsim k^{2}/(4\\log k). We outlined how Shearer’s bound on the independence number of triangle-free graphs of bounded maximum degree directly yields the best-known asymptotic upper bound, R⁡(3,k)≲k2/log⁡kR(3,k)\\lesssim k^{2}/\\log k. As such, the local occupancy optimization for triangle-free graphs is sharp up to an asymptotic factor of at most 44, and this is essentially due to the ultimate graph in the triangle-free process (see \[[14](#bib.bib14)\], \[[16](#bib.bib16)\], and \[[40](#bib.bib40)\]). It is known that this (random) triangle-free graph has expected average degree Θ⁡(n​log⁡n)\\Theta(\\sqrt{n\\log n}).

The bounded-degree independence number bound, however, is more general than the Ramsey number bound, and it is matched more closely by other constructions in a regime with lower edge-density. We take p=p⁡(n)p=p(n) so that d=n​pd=np satisfies d=ω⁡(log⁡n)d=\\omega(\\log n) and d=o⁡(n1/3)d=o(n^{1/3}), and consider the binomial random graph 𝔾n,p{\\mathbb{G}}\_{n,p}. Classic first moment estimates (see, for example, \[[10](#bib.bib10)\]) show that Δ⁡(𝔾n,p)≲d\\Delta({\\mathbb{G}}\_{n,p})\\lesssim d, that α⁡(𝔾n,p)≲(2​n​log⁡d)/d\\alpha({\\mathbb{G}}\_{n,p})\\lesssim(2n\\log d)/d, and that 𝔾n,p{\\mathbb{G}}\_{n,p} has o⁡(n)o(n) triangles, with probability tending to 11 as n→∞n\\to\\infty. Thus, there is some triangle-free induced subgraph G=(V,E)G=(V,E) of 𝔾n,p{\\mathbb{G}}\_{n,p} of maximum degree Δ∼d\\Delta\\sim d with \|V\|∼n\|V\|\\sim n, for which α⁡(G)≲(2​\|V\|​log⁡Δ)/Δ\\alpha(G)\\lesssim(2\|V\|\\log\\Delta)/\\Delta with probability tending to 11 as n→∞n\\to\\infty. This triangle-free construction shows how, over this range of densities, the triangle-free local occupancy optimization is sharp up to an asymptotic factor of at most 22.

As an aside, this specific factor 22 is perhaps not unrelated to an entrenched asymptotic factor 22 in a longstanding open problem in random graph theory. For any fixed ε\>0\\varepsilon\>0, there is a simple polynomial-time algorithm to find, with probability tending to 11 as n→∞n\\to\\infty, an independent set of size (1−ε)​(n​log⁡d)/d(1-\\varepsilon)(n\\log d)/d in 𝔾n,p{\\mathbb{G}}\_{n,p} as above. But in 1976, Karp \[[55](#bib.bib55)\] essentially asked what happens if we replace the factor 1−ε1-\\varepsilon by 1\+ε1+\\varepsilon. (In fact, Karp asked this in the dense case p=12p=\\frac{1}{2}, but the problem is well founded and is just as difficult in sparser regimes for p=p⁡(n)p=p(n).) The ‘polynomial-time’ aspect of the problem is crucial, as there are non-constructive methods that succeed even if we replace the factor 1−ε1-\\varepsilon by 2−ε2-\\varepsilon (see \[[54](#bib.bib54)\] and \[[28](#bib.bib28)\] for further background). It is relevant to note that the local occupancy framework is ‘algorithmic’ subject to efficient local sampling from the hard-core model \[[32](#bib.bib32)\]. As such, the framework must contend with the ‘algorithmic barrier’ for independent sets and colourings in random graphs.

In fact, it is nearly the most ‘tree-like’ regime for triangle-free graphs in which we see the barriers in our framework even more clearly. Recall that the optimization for triangle-free graphs and Theorem [3\.3](#S3.Thmtheorem3 "Theorem 3.3 (Occupancy fraction via local occupancy) ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory") show that with λ=λ⁡(Δ)=1/log⁡Δ\\lambda=\\lambda(\\Delta)=1/\\log\\Delta (say) the hard-core model at fugacity λ\\lambda on a triangle-free graph GG of maximum degree Δ\\Delta has occupancy fraction satisfying

|  | αG​(λ)≳log⁡ΔΔ\\displaystyle\\alpha\_{G}(\\lambda)\\gtrsim\\frac{\\log\\Delta}{\\Delta} |  |
| --- | --- | --- |

as Δ→∞\\Delta\\to\\infty, where XX is the random independent set. As the occupancy fraction is monotone increasing in terms of λ\\lambda, we maintain the same occupancy fraction guarantee when XX is a uniformly random independent set:

|  | αG​(1)≥(1\+oΔ​(1))​log⁡ΔΔ.\\displaystyle\\alpha\_{G}(1)\\geq(1+o\_{\\Delta}(1))\\frac{\\log\\Delta}{\\Delta}. |  |
| --- | --- | --- |

Now, for fixed Δ≥3\\Delta\\geq 3, consider the hard-core model at fugacity λ\\lambda on 𝔾n,Δ{\\mathbb{G}}\_{n,\\Delta}, the random Δ\\Delta\-regular graph. By the work of Bhatnagar, Sly and Tetali \[[13](#bib.bib13)\], its occupancy fraction is related to the unique translation-invariant hard-core measure on the infinite Δ\\Delta\-regular tree, for all sufficiently large Δ\\Delta. From this, it follows that

|  | α𝔾n,Δ​(1)=(1\+oΔ​(1))​log⁡ΔΔ\\displaystyle\\alpha\_{{\\mathbb{G}}\_{n,\\Delta}}(1)=(1+o\_{\\Delta}(1))\\frac{\\log\\Delta}{\\Delta} |  |
| --- | --- | --- |

with probability tending to 11 as n→∞n\\to\\infty. Moreover, it is a well-known fact that 𝔾n,Δ{\\mathbb{G}}\_{n,\\Delta} is triangle-free (and even of large fixed girth) with positive probability as n→∞n\\to\\infty. Thus, the random Δ\\Delta\-regular graph conditioned on being triangle-free shows how, in the regime of constant edge-density and at λ=1\\lambda=1, the triangle-free local occupancy optimization is asymptotically sharp as Δ→∞\\Delta\\to\\infty (see \[[30](#bib.bib30)\] for more details on this discussion).

At the risk of over-generalization, one might discern a pattern through the applications described in this chapter, and perhaps even in the discussion of sharpness constructions in this section. While the local occupancy method gives interesting results for independent sets and colourings over a wide array of settings, it has its limitations and gives better quality results when the problem under consideration is better characterized by local structure.

To illustrate this, here is an important related problem where we would be delighted to make significant improvements through such methods, but have been unable to do so. Let GG be a bipartite graph of maximum degree Δ\\Delta. How large, as a function of Δ\\Delta, can the list chromatic number χℓ​(G)\\chi\_{\\ell}(G) of GG be? The rub here is that, while GG is necessarily triangle-free and thus has excellent local structure, the methods that we have used in this chapter do not ‘see’ (and so cannot take advantage of) the assumed global structure, the division of the vertex-set into two independent sets. Alon and Krivelevich \[[9](#bib.bib9)\] have boldly conjectured that the answer to the above question is at most O⁡(log⁡Δ)O(\\log\\Delta) – a quantity that is drastically smaller than Θ⁡(Δ/log⁡Δ)\\Theta(\\Delta/\\log\\Delta) which we have in the triangle-free case. Unfortunately, ‘non-local’ methods have not made much headway either (see \[[8](#bib.bib8)\] and \[[18](#bib.bib18)\] for recent progress).

More subtly, let us recall two of the applications described in Section [4](#S4 "4 Local occupancy examples ‣ 8The hard-core model in graph theory"). The corollaries following Theorems [4\.5](#S4.Thmtheorem5 "Theorem 4.5 ‣ Bounded local triangle count ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory") and [4\.6](#S4.Thmtheorem6 "Theorem 4.6 ‣ Excluded cycle length ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory") each smoothly generalize the triangle-free case, and thus skirt close to the barriers, but these bounds deteriorate as they stray from the triangle-free case. More precisely, they become no better than the trivial bounds if, respectively, we forbid having tt edges induced in any neighbourhood for some t=Ω⁡(Δ2)t=\\Omega(\\Delta^{2}), or we forbid as a subgraph a cycle CkC\_{k} of length k=Ω⁡(Δ)k=\\Omega(\\Delta). Thus, the local occupancy method seems to break down with non-vanishing local edge-density. On the other hand, we still know decent bounds in this regime – that is, there is a proper colouring using at most (1−ε)​Δ(1-\\varepsilon)\\Delta colours for some positive fixed ε\\varepsilon, where ε\\varepsilon depends on the local edge-density bound. It might come as a surprise that a seemingly blunter method succeeds in this case: the so-called ‘naïve colouring’ method, whereby each vertex is assigned a uniformly random colour from some ground set of colours and then conflicts (that is, monochromatic edges) are resolved by a simple follow-up recolouring procedure. See \[[63](#bib.bib63)\] for a broader treatment of this method, and \[[48](#bib.bib48)\] for the most recent developments along such lines.

## 8 Open problems

We conclude by highlighting some open problems near the limits of local occupancy.

The first problem concerns occupancy fraction. Given λ\>0\\lambda\>0, let fλ​(d)=λ/(1\+(d\+1)​λ)f\_{\\lambda}(d)=\\lambda/(1+(d+1)\\lambda). We showed in Section [1](#S1 "1 Introduction ‣ 8The hard-core model in graph theory") that, given a graph GG of maximum degree Δ\\Delta, the occupancy fraction of the hard-core model at fugacity λ\\lambda satisfies αG​(λ)≥fλ​(Δ)\\alpha\_{G}(\\lambda)\\geq f\_{\\lambda}(\\Delta), and that this is sharp when GG is a disjoint union of KΔ\+1K\_{\\Delta+1}s. We propose the following conjecture.

###### Conjecture A

With fλf\_{\\lambda} as above, let XX be a random independent set in a graph G=(V,E)G=(V,E), chosen according to the hard-core model at fugacity λ\\lambda. Then

|  | 𝔼​\|X\|≥∑v∈Vfλ​(deg⁡(v)).\\displaystyle\\mathbb{E}\|X\|\\geq\\sum\_{v\\in V}f\_{\\lambda}(\\deg(v)). |  |
| --- | --- | --- |

As fλf\_{\\lambda} is convex, this summation is bounded from below by fλ​(deg¯​(G))​\|V\|f\_{\\lambda}(\\overline{\\deg}(G))\|V\|, where deg¯​(G)\\overline{\\deg}(G) is the average degree of GG. Thus, Conjecture [A](#Thmconjecture1 "Conjecture A ‣ 8 Open problems ‣ 8The hard-core model in graph theory") is a stronger form of the first occupancy fraction bound we gave, while remaining sharp when GG is a disjoint union of complete graphs. Its proof would moreover simultaneously refine and strengthen the bound in ([8\.6](#S4.E6 "In Theorem 4.3 ‣ Locally sparse graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory")), the Caro–Wei theorem (see \[[26](#bib.bib26)\] and \[[78](#bib.bib78)\]), and an analogous lower bound on log⁡ZG​(λ)\\log Z\_{G}(\\lambda) given by Sah, Sawhney, Stoner and Zhao \[[68](#bib.bib68), Theorem 1.7\]. Conjecture [A](#Thmconjecture1 "Conjecture A ‣ 8 Open problems ‣ 8The hard-core model in graph theory") implies the latter result by integration (see ([8\.3](#S3.E3 "In 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"))).

The second problem concerns the relationship between occupancy fraction and the independence number. We have already observed how, in the complete graph KΔ\+1K\_{\\Delta+1}, the average size of an independent set is (Δ\+1)/(Δ\+2)(\\Delta+1)/(\\Delta+2), while the independence number is 11, and so their ratio approaches 11 as Δ→∞\\Delta\\to\\infty. Because of the barriers discussed above, it is impossible to improve upon Shearer’s bound R⁡(3,k)≲k2/log⁡kR(3,k)\\lesssim k^{2}/\\log k by a naïve application of Theorem [4\.2](#S4.Thmtheorem2 "Theorem 4.2 ‣ Triangle-free graphs ‣ 4 Local occupancy examples ‣ 8The hard-core model in graph theory"), which requires small λ\\lambda for the best quantitative bounds. But there remains a route to move further beyond local occupancy – that is, if, for all triangle-free graphs GG, the ratio between α⁡(G)\\alpha(G) and the average size of an independent set in GG is bounded above 11, then one obtains an improvement to the constant factor in Shearer’s bound. The following conjecture from \[[31](#bib.bib31)\] asserts that, in triangle-free graphs, the ratio approaches 22 as the minimum degree grows. By a simple argument that removes small-degree vertices, the following conjecture if true would imply that R⁡(3,k)≲k2/(2​log⁡k)R(3,k)\\lesssim k^{2}/(2\\log k).

###### Conjecture B

If GG is a triangle-free graph of minimum degree dd, then as d→∞d\\to\\infty

|  | α⁡(G)αG​(1)​\|V​(G)\|≥2−od​(1).\\displaystyle\\frac{\\alpha(G)}{\\alpha\_{G}(1)\|V(G)\|}\\geq 2-o\_{d}(1). |  |
| --- | --- | --- |

Last, let GG be a K4K\_{4}\-free graph of maximum degree Δ\\Delta, so that every neighbourhood of GG induces a triangle-free graph. Under this constraint, there may still be non-trivial edge-density in neighbourhoods, and this falls into more difficult territory; however, in any case a suitable local occupancy optimization (see \[[33](#bib.bib33)\]) yields an independent set of size (1\+oΔ​(1))​(n​log⁡Δ)/(Δ​log⁡log⁡Δ)(1+o\_{\\Delta}(1))(n\\log\\Delta)/(\\Delta\\log\\log\\Delta), which is currently the best bound. There is some distance to cover, as the longstanding conjecture of Ajtai, Erdős, Komlós and Szemerédi \[[2](#bib.bib2)\] posits much more.

###### Conjecture C

Given a K4K\_{4}\-free graph GG of maximum degree Δ\\Delta on nn vertices, there is an independent set of size at least (c​n​log⁡Δ)/Δ(cn\\log\\Delta)/\\Delta for some absolute constant c\>0c\>0.

#### Acknowledgements

Ewan Davies was supported in part by NSF grant CCF-2309707. Ross Kang was supported by Vidi (639.032.614) and Open Competition (OCENW.M20.009) grants of the Dutch Research Council (NWO) as well as the Gravitation programme NETWORKS (024.002.003) of the Dutch Ministry of Education, Culture and Science (OCW).

#### Notes added

We posted a version of this book chapter in a public preprint repository in January of 2025\. Not long afterwards came a number of interesting related developments.

In March 2025 Buys, van den Heuvel and Kang \[[20](#bib.bib20)\] generalized Shearer’s proof \[[71](#bib.bib71)\] that any nn\-vertex triangle-free graph of average degree dd contains an independent set of size (1−o⁡(1))​n​log⁡(d)/d(1-o(1))n\\log(d)/d to the partition function of the hard-core model. This yields the lower bound that the number of independent sets (of all sizes) in such a graph must be at least

|  | exp⁡((1−o⁡(1))​(log⁡d)22​d​n),\\exp\\left((1-o(1))\\frac{(\\log d)^{2}}{2d}n\\right), |  |
| --- | --- | --- |

which is best possible (keeping in mind ([8\.3](#S3.E3 "In 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory"))).

In April 2025 Klartag \[[59](#bib.bib59)\] defined a randomized construction of a large origin-symmetric ellipsoid in ℝd\\mathbb{R}^{d} containing no points of ℤd\\mathbb{Z}^{d} other than the origin. His analysis of the volume of this ellipsoid gives the existence of lattice-based sphere packings that certify the new density lower bound θ⁡(d)≥Ω⁡(d2⋅2−d)\\theta(d)\\geq\\Omega(d^{2}\\cdot 2^{-d}), improving on the result in \[[24](#bib.bib24)\].

While Shearer’s remains the state of the art for upper bounds on R⁡(3,k)R(3,k), in May 2025 Campos, Jenssen, Michelen and Sahasrabudhe \[[25](#bib.bib25)\] improved the lower bound on R⁡(3,k)R(3,k) to (1/3−o⁡(1))​k2/log⁡k(1/3-o(1))k^{2}/\\log k as k→∞k\\to\\infty by analyzing a variant of the triangle-free process that starts from a somewhat structured graph. It seems that starting the process carefully and steering it along a simpler trajectory is easier to analyze and yields a better bound.

Also in May 2025, Davies, Sandhu and Tan \[[34](#bib.bib34)\] showed that bounds of the form ([8\.5](#S3.E5 "In Key Definition ‣ 3 Random independent sets: a balancing act ‣ 8The hard-core model in graph theory")) can be used to make progress on Conjecture A. They established the conjecture in graphs of maximum degree Δ\\Delta for values λ≤3/(Δ\+1)2\\lambda\\leq 3/(\\Delta+1)^{2} (alternatively, for each n≥1n\\geq 1 the conjecture holds in all nn\-vertex graphs for λ≤3/n2\\lambda\\leq 3/n^{2}).

## References

- 2\. M. Ajtai, P. Erdős, J. Komlós and E. Szemerédi, On Turán’s theorem for sparse graphs, *Combinatorica* 1 (1981), 313–317.

- 3\. M. Ajtai, J. Komlós and E. Szemerédi, A note on Ramsey numbers, *J. Combin. Theory (A)* 29 (1980), 354–360.

- 4\. M. Ajtai, J. Komlós and E. Szemerédi, A dense infinite Sidon sequence, *Eur. J. Combin.* 2 (1981), 1–11.

- 5\. N. Alon, The linear arboricity of graphs, *Israel J. Math.* 62 (1988), 311–325.

- 6\. N. Alon, Independent sets in regular graphs and sum-free subsets of finite groups, *Israel J. Math.* 73 (1991), 247–256.

- 7\. N. Alon, Independence numbers of locally sparse graphs and a Ramsey type problem, *Random Structures Algorithms* 9 (1996), 271–278.

- 8\. N. Alon, S. Cambie and R. J. Kang, Asymmetric list sizes in bipartite graphs, *Ann. Comb.* 25 (2021), 913–933.

- 9\. N. Alon and M. Krivelevich, The choice number of random bipartite graphs, *Ann. Comb.* 2 (1998), 291–297.

- 10\. N. Alon and J. H. Spencer, *The Probabilistic Method*, 4th edn., Wiley Series in Discrete Mathematics and Optimization, Wiley, 2016\.

- 11\. J. van den Berg and J. E. Steif, Percolation and the hard-core lattice gas model, *Stochastic Process. Appl.* 49 (1994), 179–197.

- 12\. A. Bernshteyn, The Johansson‐Molloy theorem for DP‐coloring, *Random Structures Algorithms* 54 (2019), 653–664.

- 13\. N. Bhatnagar, A. Sly and P. Tetali, Decay of correlations for the hardcore model on the dd\-regular random graph, *Electron. J. Probab.* 21 (2016), 1–42.

- 14\. T. Bohman, The triangle-free process, *Adv. Math.* 221 (2009), 1653–1677.

- 15\. T. Bohman and R. Holzman, On a list coloring conjecture of Reed, *J. Graph Theory* 41 (2002), 106–109.

- 16\. T. Bohman and P. Keevash, Dynamic concentration of the triangle-free process, *Random Structures Algorithms* 58 (2021), 221–293.

- 17\. M. Bonamy, T. Kelly, P. Nelson and L. Postle, Bounding χ\\chi by a fraction of Δ\\Delta for graphs without large cliques, *J. Combin Theory (B)* 157 (2022), 263–282.

- 18\. P. Bradshaw, *Graph Colorings with Local Restrictions*, Ph.D. thesis, Simon Fraser University, 2022\.

- 19\. R. L. Brooks, On colouring the nodes of a network, *Math. Proc. Cambridge Philos. Soc.* 37 (1941), 194–197.

- 20\. P. Buys, J. v. d. Heuvel and R. J. Kang, Triangle-free graphs with the fewest independent sets, 2025\.

- 21\. N. J. Calkin, On the number of sum-free sets, *Bull. Lond. Math. Soc.* 22 (1990), 141–144.

- 22\. P. J. Cameron, Portrait of a typical sum-free set, *Surveys in Combinatorics* 123, Cambridge Univ. Press, 1987, 13–42.

- 23\. P. J. Cameron and P. Erdős, On the number of sets of integers with various properties, *Number Theory (Banff, AB, 1988)* De Gruyter, 1990, 61–79.

- 24\. M. Campos, M. Jenssen, M. Michelen and J. Sahasrabudhe, A new lower bound for sphere packing, 2023, arXiv:2312.10026 \[math\].

- 25\. M. Campos, M. Jenssen, M. Michelen and J. Sahasrabudhe, A new lower bound for the Ramsey numbers R⁡(3,k)R(3,k), 2025\.

- 26\. Y. Caro, New Results on the Independence Number, Technical report, Tel-Aviv University, 1979\.

- 27\. H. Cohn, A. Kumar, S. Miller, D. Radchenko and M. Viazovska, The sphere packing problem in dimension 2424, *Ann. of Math. (2)* 185 (2017), 1017–1033.

- 28\. A. Coja-Oghlan and C. Efthymiou, On independent sets in random graphs, *Random Structures Algorithms* 47 (2015), 436–486.

- 29\. R. M. Corless, G. H. Gonnet, D. E. G. Hare, D. J. Jeffrey and D. E. Knuth, On the Lambert WW function, *Adv. Comput. Math.* 5 (1996), 329–359.

- 30\. E. Davies, M. Jenssen, W. Perkins and B. Roberts, Independent sets, matchings, and occupancy fractions, *J. Lond. Math. Soc. (2)* 96 (2017), 47–66.

- 31\. E. Davies, M. Jenssen, W. Perkins and B. Roberts, On the average size of independent sets in triangle-free graphs, *Proc. Amer. Math. Soc.* 146 (2018), 111–124.

- 32\. E. Davies, R. J. Kang, F. Pirot and J.-S. Sereni, An algorithmic framework for colouring locally sparse graphs, *arXiv:2004.07151* (2020), to appear in Theory of Computing.

- 33\. E. Davies, R. J. Kang, F. Pirot and J.-S. Sereni, Graph structure via local occupancy, *arXiv:2003.14361 \[math\]* (2020), , arXiv: 2003\.14361.

- 34\. E. Davies, J. S. Sandhu and B. Tan, On expectations and variances in the hard-core model on bounded degree graphs, 2025, arXiv:2505.13396 \[math\].

- 35\. E. Davies, R. de Joannis de Verclos, R. J. Kang and F. Pirot, Coloring triangle-free graphs with local list sizes, *Random Structures Algorithms* 57 (2020), 730–744.

- 36\. E. Davies, R. de Joannis de Verclos, R. J. Kang and F. Pirot, Occupancy fraction, fractional colouring, and triangle fraction, *J. Graph Theory* 97 (2021), 557–568.

- 37\. P. Erdős, Graph theory and probability II, *Can. J. Math.* 13 (1961), 346–352.

- 38\. P. Erdős and L. Lovász, Problems and results on 33\-chromatic hypergraphs and some related questions, *Infinite and finite sets (Colloq., Keszthely, 1973; dedicated to P. Erdős on his 60th birthday), Vol. II* North-Holland, Amsterdam, 1975, 609–627. Colloq. Math. Soc. János Bolyai, Vol. 10\.

- 39\. P. Erdős and T. Gallai, On maximal paths and circuits of graphs, *Acta Math. Acad. Sci. Hungar.* 10 (1959), 337–356.

- 40\. G. Fiz Pontiveros, S. Griffiths and R. Morris, The triangle-free process and the Ramsey number r⁡(3,k)r(3,k), *Mem. Amer. Math. Soc.* 263 (2020), 1–125.

- 41\. S. Friedli and Y. Velenik, *Statistical Mechanics of Lattice Systems: A Concrete Mathematical Introduction*, 1st edn., Cambridge Univ. Press, 2017\.

- 42\. D. Galvin and P. Tetali, On weighted graph homomorphisms, *Graphs, Morphisms and Statistical Physics* 63, Amer. Math. Soc., 2004, 97–104.

- 43\. H.-O. Georgii, *Gibbs Measures and Phase Transitions*, 2nd edn., De Gruyter Studies in Mathematics, 2011\.

- 44\. B. Grunbaum, Research problems: A problem in graph coloring, *Amer. Math. Monthly* 77 (1970), 1088–1092.

- 45\. T. Hales, A proof of the Kepler conjecture, *Ann. of Math. (2)* 162 (2005), 1065–1185.

- 46\. T. Hales, M. Adams, G. Bauer, T. D. Dang, J. Harrison, L. T. Hoang, C. Kaliszyk, V. Magron, S. Mclaughlin, T. T. Nguyen, Q. T. Nguyen, T. Nipkow, S. Obua, J. Pleso, J. Rute, A. Solovyev, T. H. A. Ta, N. T. Tran, T. D. Trieu, J. Urban, K. Vu and R. Zumkeller, A formal proof of the Kepler conjecture, *Forum Math. Pi* 5 (2017), e2.

- 47\. P. E. Haxell, A note on vertex list colouring, *Combin. Probab. Comput.* 10 (2001), 345–347.

- 48\. E. Hurley, R. De Joannis De Verclos and R. J. Kang, An improved procedure for colouring graphs of bounded local density, *Adv. Comb.* (2022), .

- 49\. T. R. Jensen and B. Toft, *Graph Coloring Problems*, Wiley, 1994\.

- 50\. M. Jenssen, F. Joos and W. Perkins, On the hard sphere model and sphere packings in high dimensions, *Forum Math. Sigma* 7 (2019), e1.

- 51\. A. Johansson, Asymptotic Choice Number for Triangle-Free Graphs, Technical report, DIMACS, 1996\.

- 52\. J. Kahn, An entropy approach to the hard-core model on bipartite graphs, *Combin. Probab. Comput.* 10 (2001), 219–237.

- 53\. J. Kahn, Entropy, independent sets and antichains: A new approach to Dedekind’s problem, *Proc. Amer. Math. Soc.* 130 (2002), 371–378.

- 54\. R. J. Kang and C. McDiarmid, Colouring random graphs, *Topics in Chromatic Graph Theory* 156, Cambridge Univ. Press, 2015, 199–229.

- 55\. R. M. Karp, The Probabilistic Analysis of Some Combinational Search Algorithms, Technical report, EECS Department, University of California, Berkeley, 1976\.

- 56\. J. Kepler, *Strena Seu De Niue Sexangula*, Gottfried Tampach, 1611, google-Books-ID: L3H73VJ\_P1EC.

- 57\. J. H. Kim, On Brooks’ theorem for sparse graphs, *Combin. Probab. Comput.* 4 (1995), 97–132.

- 58\. J. H. Kim, The Ramsey number R⁡(3,t)R(3,t) has order of magnitude t2/log⁡tt^{2}/\\log t, *Random Structures Algorithms* 7 (1995), 173–207.

- 59\. B. Klartag, Lattice packing of spheres in high dimensions using a stochastically evolving ellipsoid, 2025, arXiv:2504.05042 \[math\].

- 60\. M. Krivelevich, S. Litsyn and A. Vardy, A lower bound on the density of sphere packings via graph theory, *Int. Math. Res. Not.* 2004 (2004), 2271–2279.

- 61\. E. Lubetzky and Y. Zhao, On replica symmetry of large deviations in random graphs, *Random Structures Algorithms* 47 (2015), 109–146.

- 62\. M. Molloy, The list chromatic number of graphs with small clique number, *J. Combin. Theory (B)* 134 (2019), 264–284.

- 63\. M. Molloy and B. Reed, *Graph Colouring and the Probabilistic Method*, Algorithms and Combinatorics, Springer-Verlag, 2002\.

- 64\. R. A. Moser, A constructive proof of the Lovász local lemma, *Proc. 41st ACM Symp. on Theory of Computing*, STOC ’09, ACM, 2009, 343–350.

- 65\. F. P. Ramsey, On a problem of formal logic, *Proc. London Math. Soc. (2)* 30 (1930), 264–286.

- 66\. B. Reed, ω\\omega, Δ\\Delta, and χ\\chi, *J. Graph Theory* 27 (1998), 177–212.

- 67\. B. Reed and B. Sudakov, Asymptotically the list colouring constants are 1, *J. Combin. Theory (B)* 86 (2002), 27–37.

- 68\. A. Sah, M. Sawhney, D. Stoner and Y. Zhao, The number of independent sets in an irregular graph, *J. Combin Theory (B)* 138 (2019), 172–195.

- 69\. A. Sah, M. Sawhney, D. Stoner and Y. Zhao, A reverse Sidorenko inequality, *Invent. Math.* 221 (2020), .

- 70\. C. E. Shannon, A mathematical theory of communication, *Bell Syst. Tech. J.* 27 (1948), 379–423.

- 71\. J. B. Shearer, A note on the independence number of triangle-free graphs, *Discrete Math.* 46 (1983), 83–87.

- 72\. J. B. Shearer, On a problem of Spencer, *Combinatorica* 5 (1985), 241–245.

- 73\. J. B. Shearer, On the independence number of sparse graphs, *Random Structures Algorithms* 7 (1995), 269–271.

- 74\. J. B. Shearer, On the average size of independent sets in triangle-free graphs, 1998, presentation at Ninth SIAM Conference on Discrete Mathematics.

- 75\. J. Spencer, Asymptotic lower bounds for Ramsey functions, *Discrete Math.* 20 (1977), 69–76.

- 76\. M. Viazovska, The sphere packing problem in dimension 88, *Ann. of Math. (2)* 185 (2017), 991–1015.

- 77\. V. G. Vizing, Some unsolved problems in graph theory, *Russian Math. Surveys* 23 (1968), 125\.

- 78\. V. K. Wei, A Lower Bound on the Stability Number of a Simple Graph, Technical report, Bell Laboratories, 1981\.

- 79\. Y. Zhao, The number of independent sets in a regular graph, *Combin. Probab. Comput.* 19 (2010), 315–320.

- 80\. Y. Zhao, Extremal regular graphs: Independent sets and graph homomorphisms, *Amer. Math. Monthly* 124 (2017), 827\.

Experimental support, please [view the build logs](./2501.03379v2/__stdout.txt) for errors. Generated by [ L A T E xml ![[LOGO\]](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAsAAAAOCAYAAAD5YeaVAAAAAXNSR0IArs4c6QAAAAZiS0dEAP8A/wD/oL2nkwAAAAlwSFlzAAALEwAACxMBAJqcGAAAAAd0SU1FB9wKExQZLWTEaOUAAAAddEVYdENvbW1lbnQAQ3JlYXRlZCB3aXRoIFRoZSBHSU1Q72QlbgAAAdpJREFUKM9tkL+L2nAARz9fPZNCKFapUn8kyI0e4iRHSR1Kb8ng0lJw6FYHFwv2LwhOpcWxTjeUunYqOmqd6hEoRDhtDWdA8ApRYsSUCDHNt5ul13vz4w0vWCgUnnEc975arX6ORqN3VqtVZbfbTQC4uEHANM3jSqXymFI6yWazP2KxWAXAL9zCUa1Wy2tXVxheKA9YNoR8Pt+aTqe4FVVVvz05O6MBhqUIBGk8Hn8HAOVy+T+XLJfLS4ZhTiRJgqIoVBRFIoric47jPnmeB1mW/9rr9ZpSSn3Lsmir1fJZlqWlUonKsvwWwD8ymc/nXwVBeLjf7xEKhdBut9Hr9WgmkyGEkJwsy5eHG5vN5g0AKIoCAEgkEkin0wQAfN9/cXPdheu6P33fBwB4ngcAcByHJpPJl+fn54mD3Gg0NrquXxeLRQAAwzAYj8cwTZPwPH9/sVg8PXweDAauqqr2cDjEer1GJBLBZDJBs9mE4zjwfZ85lAGg2+06hmGgXq+j3+/DsixYlgVN03a9Xu8jgCNCyIegIAgx13Vfd7vdu+FweG8YRkjXdWy329+dTgeSJD3ieZ7RNO0VAXAPwDEAO5VKndi2fWrb9jWl9Esul6PZbDY9Go1OZ7PZ9z/lyuD3OozU2wAAAABJRU5ErkJggg==)](https://math.nist.gov/~BMiller/LaTeXML/) .

## Instructions for reporting errors

We are continuing to improve HTML versions of papers, and your feedback helps enhance accessibility and mobile support. To report errors in the HTML that will help us improve conversion and rendering, choose any of the methods listed below:

- Click the "Report Issue" () button, located in the page header.

**Tip:** You can select the relevant text first, to include it in your report.

Our team has already identified [the following issues](https://github.com/arXiv/html_feedback/issues). We appreciate your time reviewing and reporting rendering errors we may not have found yet. Your efforts will help us improve the HTML versions for all readers, because disability should not be a barrier to accessing research. Thank you for your continued support in championing open access for all.

Have a free development cycle? Help support accessibility at arXiv! Our collaborators at LaTeXML maintain a [list of packages that need conversion](https://github.com/brucemiller/LaTeXML/wiki/Porting-LaTeX-packages-for-LaTeXML), and welcome [developer contributions](https://github.com/brucemiller/LaTeXML/issues).

We gratefully acknowledge support from our **major funders**, [**member institutions**](https://info.arxiv.org/about/ourmembers.html), and all contributors.

[About](https://info.arxiv.org/about) [Help](https://info.arxiv.org/help) [Contact](https://info.arxiv.org/help/contact.html) [Subscribe](https://info.arxiv.org/help/subscribe) [Copyright](https://info.arxiv.org/help/license/index.html) [Privacy](https://info.arxiv.org/help/policies/privacy_policy.html) [Accessibility](https://info.arxiv.org/help/web_accessibility.html) [Operational Status (opens in new tab)](https://status.arxiv.org)

Major funding support from

[ ![Simons Foundation](/static/base/1.0.1/images/funders/simons-foundation.png)](https://www.simonsfoundation.org/) [ ![Simons Foundation International](/static/base/1.0.1/images/funders/simons-foundation-international.png)](https://www.sfi.org.bm/) [ ![Schmidt Sciences](/static/base/1.0.1/images/funders/schmidt-sciences.png)](https://www.schmidtsciences.org/)

[](javascript:toggleReadingMode\(\); "Disable reading mode, show header and footer")