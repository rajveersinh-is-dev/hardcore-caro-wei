##### Report GitHub Issue

×

Title: Description:

Submit without GitHub Submit in GitHub

arXiv is now an independent nonprofit! [Learn more](https://info.arxiv.org/about) ×

[![arXiv logo](/static/base/1.0.1/images/arxiv-logo-primary-light.svg) Back to arXiv](/)

[Why HTML?](https://info.arxiv.org/about/accessible_HTML.html) [ Report Issue](# "Report an Issue") [ Back to Abstract](/abs/2605.05149v1 "Back to abstract page") [ Download PDF](/pdf/2605.05149v1 "Download PDF") [](javascript:toggleNavTOC\(\); "Toggle navigation") [](javascript:toggleReadingMode\(\); "Disable reading mode, show header and footer")

1. [Abstract.](#abstract1 "In Degree-sequence bounds for independent sets via multivariate local occupancy")

2. [1 Introduction](#S1 "In Degree-sequence bounds for independent sets via multivariate local occupancy")

   1. [1\.1 Techniques](#S1.SS1 "In 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")

   2. [1\.2 Organization](#S1.SS2 "In 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")

3. [2 A spectral understanding of multivariate local occupancy](#S2 "In Degree-sequence bounds for independent sets via multivariate local occupancy")

4. [3 Multivariate setting for general graphs](#S3 "In Degree-sequence bounds for independent sets via multivariate local occupancy")

5. [4 Univariate setting for bounded local mad graphs](#S4 "In Degree-sequence bounds for independent sets via multivariate local occupancy")

6. [5 Fractional coloring](#S5 "In Degree-sequence bounds for independent sets via multivariate local occupancy")

7. [6 Limitations of local occupancy](#S6 "In Degree-sequence bounds for independent sets via multivariate local occupancy")

8. [References](#bib "In Degree-sequence bounds for independent sets via multivariate local occupancy")

[ License: arXiv.org perpetual non-exclusive license](https://info.arxiv.org/help/license/index.html#licenses-available)

arXiv:2605.05149v1 \[math.CO\] 06 May 2026

# Degree-sequence bounds for independent sets via multivariate local occupancyThanks: E.D. supported in part by NSF grant CCF-2309707.Thanks: J.S. supported by Samsung STF Grant SSTF-BA2201-02 and the National Research Foundation of Korea (NRF) grant MSIT NRF-2022R1C1C1010300. This research was done while J.S. was visiting Caltech, hosted by David Conlon and supported by the BK21 FOUR Support Program for Outstanding Graduate Students’ International Joint Training.

Ewan Davies Address: Department of Computer Science, Colorado State University, Fort Collins CO, USA Email address: [research@ewandavies.org](mailto:research@ewandavies.org) , Juspreet Singh Sandhu Address: Department of Computer Science, Colorado State University, Fort Collins CO, USA Email address: [js.sandhu@colostate.edu](mailto:js.sandhu@colostate.edu) , Jaehyeon Seo Address: Department of Mathematics, Yonsei University, Seoul, South Korea Email address: [jaehyeonseo@yonsei.ac.kr](mailto:jaehyeonseo@yonsei.ac.kr) and Brian Tan Address: Department of Computer Science, Colorado State University, Fort Collins CO, USA Email address: [Brian.Tan@colostate.edu](mailto:Brian.Tan@colostate.edu)

Date: August 24, 2026

###### Abstract.

We present new degree-sequence lower bounds on the expected size of an independent set from the hard-core model. For arbitrary graphs, we establish a multivariate lower bound inspired by a conjecture of the first author and Kang and a recent bound on the multivariate partition function due to Lee and the third author. By applying a novel spectral analysis to the local occupancy linear program, our method successfully bypasses the convergence radius limitations of the cluster expansion and avoids induction. For graphs with bounded local maximum average degree, including triangle-free graphs, we prove a univariate bound extending prior work by a subset of the authors. In both cases our bounds require the fugacities to be upper bounded by c/Δc/\\Delta where Δ\\Delta is the maximum degree of the graph and cc is an absolute constant depending on the setting.

## 1\. Introduction

Problems related to understanding the size and number of independent sets in graphs have a long history and find applications in a variety of areas of mathematics and computer science. We are interested in results that give lower bounds on the independence number, the size α⁡(G)\\alpha(G) of a largest independent set in a graph GG, subject to local information such as degree and the sparsity of neighborhoods. Generally, we seek bounds in terms of local structure in the graph such as the maximum degree, average degree, or degree sequence and we consider local density conditions such as graphs having few triangles. A small family of proof techniques exist for such bounds: induction can be used to prove the Caro–Wei theorem \[[6](#bib.bib6), [35](#bib.bib35)\] (and generalizations \[[21](#bib.bib21)\]), and induction together with some convexity is the main idea in the proofs of Shearer’s well-known results for triangle-free graphs \[[31](#bib.bib31), [33](#bib.bib33)\], and recent developments thereof \[[24](#bib.bib24)\]. More probabilistic methods include analyzing a uniform random independent set \[[1](#bib.bib1), [34](#bib.bib34)\], and a generalization of this involves the so-called *hard-core model* that forms the basis of this work \[[12](#bib.bib12)\]. There are also other distributions on independent sets that give rise to results of the type we seek \[[2](#bib.bib2), [4](#bib.bib4), [24](#bib.bib24)\].

The hard-core model generalizes the uniform distribution on independent sets in such a way that a useful spatial independence property is preserved. Consider a graph G=(V,E)G=(V,E) and the set ℐ⁡(G)\\mathcal{I}(G) of independent sets in GG. For a *fugacity* vector 𝝀∈\[0,∞)V\\bm{\\lambda}\\in\[0,\\infty)^{V} we define for any I∈ℐ⁡(G)I\\in\\mathcal{I}(G) the measure

|  | ℙG,𝝀​(I)=1ZG​(𝝀)​∏v∈Iλv,\\mathbb{P}\_{G,\\bm{\\lambda}}(I)=\\frac{1}{Z\_{G}(\\bm{\\lambda})}\\prod\_{v\\in I}\\lambda\_{v}, |  |
| --- | --- | --- |

where ZG​(𝝀)=∑J∈ℐ⁡(G)∏v∈JλvZ\_{G}(\\bm{\\lambda})=\\sum\_{J\\in\\mathcal{I}(G)}\\prod\_{v\\in J}\\lambda\_{v} is the normalizing constant known as the *partition function* that makes this a probability measure. It is not too hard to show that distributions on ℐ⁡(G)\\mathcal{I}(G) with the spatial Markov property correspond to those described as hard-core models, and that setting 𝝀=𝟏=(1,…,1)\\bm{\\lambda}=\\bm{1}=(1,\\dotsc,1) yields the uniform distribution on ℐ⁡(G)\\mathcal{I}(G). We let 𝔼G,𝝀\\mathbb{E}\_{G,\\bm{\\lambda}} denote expectation with respect to the above hard-core measure and let X∼ℙG,𝝀X\\sim\\mathbb{P}\_{G,\\bm{\\lambda}} denote the random independent set. It is convenient to identify X∈ℐ⁡(G)X\\in\\mathcal{I}(G) with the indicator vector X∈{0,1}VX\\in\\{0,1\\}^{V} such that Xv=1X\_{v}=1 iff v∈Xv\\in X.

Perhaps because of the utility of spatial independence, or the fact that such distributions are entropy-maximizing subject to given marginals ℙ⁡(Xv)\\mathbb{P}(X\_{v}) for v∈Vv\\in V, the hard-core model is a useful tool in understanding the size and structure of independent sets in a surprising number of contexts. A substantial body of work shows that a sufficiently strong *local* understanding of marginals in the hard-core model can be one of the best-known tools to understand lower bounds on independence number \[[12](#bib.bib12), [13](#bib.bib13)\] and upper bounds on (fractional and list) chromatic number \[[9](#bib.bib9), [10](#bib.bib10), [25](#bib.bib25)\] of locally sparse graphs. Further applications include determining the location of computational thresholds \[[17](#bib.bib17), [16](#bib.bib16)\] and establishing algorithms for finding large independent sets \[[23](#bib.bib23)\] or colorings \[[14](#bib.bib14)\].

We are interested in pushing these methods further in the context of extremal bounds motivated by Ramsey theory and classic extremal graph theory. The independence number α⁡(G)\\alpha(G) is the size of a largest independent set in GG, and to estimate the Ramsey number R⁡(3,k)R(3,k) is equivalent to estimating the minimum of α⁡(G)\\alpha(G) over all nn\-vertex triangle-free graphs GG. A local analysis of the hard-core model yields asymptotically the best-known upper bound R⁡(3,k)≤(1\+o⁡(1))​k2/log⁡kR(3,k)\\leq(1+o(1))k^{2}/\\log k \[[12](#bib.bib12)\], though the earlier method of Shearer \[[31](#bib.bib31)\] gives better lower-order terms. The key idea of this local analysis of the hard-core model, often called *local occupancy*, is to consider an appropriate boundary in the graph and invoke spatial independence to show that for any vertex u∈Vu\\in V either ℙ⁡(u∈X)\\mathbb{P}(u\\in X) or 𝔼​\|N⁡(u)∩X\|\\mathbb{E}\\lvert N(u)\\cap X\\rvert is large. Given an objective, such as to minimize or maximize 𝔼G,𝝀​\|X\|\\mathbb{E}\_{G,\\bm{\\lambda}}\\lvert X\\rvert over graphs GG in some class 𝒢\\mathcal{G}, and 𝝀\\bm{\\lambda} satisfying some condition, one writes the objective as an optimization problem constrained by facts that follow from the assumption that XX is sampled from a hard-core model at fugacity 𝝀\\bm{\\lambda} on a graph in the class.

Our main contribution is to generalize several prior results on the expected size of an independent set from the hard-core model to give lower bounds in terms of degree sequence instead of maximum degree. For this, we write dud\_{u} for the degree of a vertex uu when the graph is clear from context. We are also able to handle the multivariate setting in some of our bounds. Our first result handles arbitrary graphs with a given degree sequence, and is inspired by the Caro–Wei theorem \[[6](#bib.bib6), [35](#bib.bib35)\] and a conjecture of the first author and Kang \[[13](#bib.bib13)\].

###### Theorem 1.

Let GG be a graph of maximum degree Δ\\Delta. Let 𝛌∈\[0,∞)V⁡(G)\\bm{\\lambda}\\in\[0,\\infty)^{V(G)} be such that λu\<1/Δ\\lambda\_{u}\<1/\\Delta for all u∈V⁡(G)u\\in V(G). Then

|  | 𝔼G,𝝀​\|I\|≥∑u∈V⁡(G)λu1\+(du\+1)​λu.\\mathbb{E}\_{G,\\bm{\\lambda}}\\lvert I\\rvert\\geq\\sum\_{u\\in V(G)}\\frac{\\lambda\_{u}}{1+(d\_{u}+1)\\lambda\_{u}}. |  |
| --- | --- | --- |

[Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") gives the best-known progress towards a conjecture of the first author and Kang \[[13](#bib.bib13), Conj. A\] which states that the bound holds when 𝝀=λ​𝟏\\bm{\\lambda}=\\lambda\\bm{1} for any λ\>0\\lambda\>0. In the limit λ→∞\\lambda\\to\\infty the conjecture reduces to the Caro–Wei theorem: α⁡(G)≥∑u∈V⁡(G)1du\+1\\alpha(G)\\geq\\sum\_{u\\in V(G)}\\frac{1}{d\_{u}+1}. Strengthening the conjecture, we believe that the multivariate version should hold for any 𝝀\\bm{\\lambda} in the positive orthant. The bound in [Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") is tight by the example of a disjoint union of complete graphs (such that 𝝀\\bm{\\lambda} is constant on each component), though we believe that the upper bound on the entries of 𝝀\\bm{\\lambda} can be removed. Integrating the bound, one recovers the lower bound on the multivariate partition function of Lee and the third author \[[22](#bib.bib22), Thm. 1.1\], which in turn generalizes the univariate bound of Sah, Sawhney, Stoner and Zhao \[[27](#bib.bib27), Thm. 1.7\]. Those results hold for all (nonnegative real) fugacities, however, so via [Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") one only recovers these bounds subject to the stated upper bound on the fugacities.

Further motivation for [Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") and our proof technique comes from the local greedy fractional coloring bound of Kelly and Postle \[[21](#bib.bib21)\] and the prospect of generalizing local occupancy to their notion of local demands in fractional coloring. It turns out that the upper bound on the entries of 𝝀\\bm{\\lambda} prevents us from recovering this result from the proof of [Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"). In [Section 5](#S5 "5. Fractional coloring ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") we discuss this and give a generalization of the key lemma that derives fractional coloring bounds from local occupancy that handles the multivariate setting and local demands.

Our second result handles locally sparse graphs with the following natural condition. Suppose that for each vertex u∈V⁡(G)u\\in V(G) and subgraph F⊆G⁡\[N⁡(u)\]F\\subseteq G\[N(u)\] of the neighborhood of uu we have an average degree bound bb on the graph FF. We can express this succinctly as saying that the *maximum average degree* mad⁡(G⁡\[N⁡(u)\])\\mad(G\[N(u)\]) is bounded by bb, where

|  | mad⁡(H)=maxF⊆H,\|V⁡(F)\|\>0⁡2​\|E⁡(F)\|\|V⁡(F)\|.\\mad(H)=\\max\_{F\\subseteq H,\\lvert V(F)\\rvert\>0}\\frac{2\\lvert E(F)\\rvert}{\\lvert V(F)\\rvert}. |  |
| --- | --- | --- |

If b=0b=0 this assumption is equivalent to assuming that GG is triangle-free, and in general the condition implies that each vertex uu of GG is contained in at most b​du/2bd\_{u}/2 triangles. Let W:(0,∞)→(0,∞)W\\colon(0,\\infty)\\to(0,\\infty) be the principal branch of the *Lambert WW\-function* restricted to (0,∞)(0,\\infty), which is the inverse of x↦x​exx\\mapsto xe^{x} in its range.

###### Theorem 2.

Let GG be a graph of maximum degree Δ\\Delta with no isolated vertices. Let b∈{0}∪\[1,∞)b\\in\\{0\\}\\cup\[1,\\infty) and assume mad⁡(G⁡\[N⁡(u)\])≤b\\mad(G\[N(u)\])\\leq b for each u∈V⁡(G)u\\in V(G). Then there exists c=c⁡(b)∈(0,1)c=c(b)\\in(0,1) such that the following holds. Let 0\<λ\<c/Δ0\<\\lambda\<c/\\Delta and

|  | Du:=du​(1\+λ)b​log⁡(1\+λ),\\displaystyle D\_{u}:=d\_{u}(1+\\lambda)^{b}\\log(1+\\lambda), |  |
| --- | --- | --- |
|  | βu:=1\+λλ​DuW⁡(Du)​(1\+W⁡(Du)),γu:=1\+λλ​Dudu​(1\+W⁡(Du)).\\displaystyle\\beta\_{u}:=\\frac{1+\\lambda}{\\lambda}\\frac{D\_{u}}{W(D\_{u})(1+W(D\_{u}))},\\qquad\\gamma\_{u}:=\\frac{1+\\lambda}{\\lambda}\\frac{D\_{u}}{d\_{u}(1+W(D\_{u}))}. |  |

Then

|  | 𝔼G,λ​𝟏​\|I\|≥∑u∈V⁡(G)1βu\+du​γu.\\mathbb{E}\_{G,\\lambda\\bm{1}}\\lvert I\\rvert\\geq\\sum\_{u\\in V(G)}\\frac{1}{\\beta\_{u}+d\_{u}\\gamma\_{u}}. |  |
| --- | --- | --- |

In particular, one can choose c⁡(0)=0\.109597c(0)=0.109597 and for b≥1b\\geq 1, c⁡(b)=0\.0896883/bc(b)=0.0896883/b.

This result is inspired by a lower bound due to Shearer \[[33](#bib.bib33)\] on the independence number of a triangle-free graph in terms of its degree sequence, though due to the upper bound on λ\\lambda our result does not give comparable bounds on the independence number. For the case b=0b=0 of triangle-free graphs, integrating the bound in [Theorem 2](#Thmtheorem2 "Theorem 2. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") along a straight line from 𝝀=𝟎\\bm{\\lambda}=\\bm{0} and using standard properties of the Lambert WW\-function \[[8](#bib.bib8)\], we obtain the lower bound

|  | log⁡ZG​(𝝀)≥∑u∈V⁡(G)12​du​\[W​(du​log⁡(1\+λ))2\+2​W​(du​log⁡(1\+λ))\].\\log Z\_{G}(\\bm{\\lambda})\\geq\\sum\_{u\\in V(G)}\\frac{1}{2d\_{u}}\\left\[W(d\_{u}\\log(1+\\lambda))^{2}+2W(d\_{u}\\log(1+\\lambda))\\right\]. |  |
| --- | --- | --- |

This can be compared to a recent result of Buys, van den Heuvel and Kang \[[5](#bib.bib5)\] who gave a lower bound on log⁡ZG​(𝝀)\\log Z\_{G}(\\bm{\\lambda}) in terms of the average degree for the univariate case 𝝀=λ​𝟏\\bm{\\lambda}=\\lambda\\bm{1} with λ∈\[0,1\]\\lambda\\in\[0,1\]. [Theorems 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") and [2](#Thmtheorem2 "Theorem 2. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") give degree-sequence generalizations of previous occupancy fraction bounds \[[10](#bib.bib10), [12](#bib.bib12), [13](#bib.bib13)\]. Again, we are motivated by fractional coloring and note that a method for removing the upper bound on λ\\lambda would likely yield an alternative proof of the local fractional Shearer bound of Martinsson and Steiner \[[24](#bib.bib24)\]. We discuss this further below.

### 1\.1. Techniques

A subset of the authors used induction and local occupancy to prove a univariate version of [Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") subject to the stronger condition λ≤O⁡(1/Δ2)\\lambda\\leq O(1/\\Delta^{2}) \[[18](#bib.bib18)\]. Similarly, they established the case b=0b=0 of [Theorem 2](#Thmtheorem2 "Theorem 2. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") up to λ≤O⁡(1/Δ4)\\lambda\\leq O(1/\\Delta^{4}). Our analysis significantly simplifies theirs and gives stronger results due to relaxed upper bounds on the fugacity and, in the case of [Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"), the generalization to the multivariate case. One of our technical contributions is to streamline the method, obviating the need for induction and some of the mundane Taylor approximation of the previous work. While the third author \[[30](#bib.bib30)\] showed that the induction technique gives the univariate version of [Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") up to λ=c/Δ\\lambda=c/\\Delta for some absolute constant cc, the analysis is not straightforward and we do not see how to get cc close to 11.

The cluster expansion is a general technique for handling hard-core models under suitable “small fugacity” assumptions. The method corresponds to a combinatorial interpretation of the multivariate Taylor expansions (in 𝝀\\bm{\\lambda}) of functions such as log⁡ZG​(𝝀)\\log Z\_{G}(\\bm{\\lambda}) and ℙG,𝝀​(u∈X)\\mathbb{P}\_{G,\\bm{\\lambda}}(u\\in X). In these expansions, the coefficient terms of order kk in 𝝀\\bm{\\lambda} correspond to counts of connected subgraphs on at most kk vertices in GG. For more details, see the survey of Jenssen \[[20](#bib.bib20)\]. Analogous to the work of the first author, Jenssen and Perkins \[[11](#bib.bib11)\] and a follow-up due to Borbényi and Csikvári \[[3](#bib.bib3)\], one might expect that the cluster expansion can be used to prove our main theorems. For [Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"), one could use the fact that a disjoint union of complete graphs maximizes the number of triangles subject to a given degree sequence, and for [Theorem 2](#Thmtheorem2 "Theorem 2. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") one could compare terms of order 44 with the Taylor expansion of the lower bound. In the univariate case 𝝀=λ​𝟏\\bm{\\lambda}=\\lambda\\bm{1}, tight general results on the radius of convergence of the cluster expansion \[[32](#bib.bib32), [29](#bib.bib29)\] would limit such an analysis to the smaller range

|  | λ\<(Δ−1)Δ−1ΔΔ∼1e​Δ.\\lambda\<\\frac{(\\Delta-1)^{\\Delta-1}}{\\Delta^{\\Delta}}\\sim\\frac{1}{e\\Delta}. |  |
| --- | --- | --- |

Even then, to get a result up to λ=Ω⁡(Δ−1)\\lambda=\\Omega(\\Delta^{-1}) requires understanding arbitrarily many terms of the expansion, and for triangle-free graphs the fact that given two different graphs one can only see a gap at terms of order at least 44 means that naive tail bounds limit the analysis to λ\<O⁡(Δ−2)\\lambda\<O(\\Delta^{-2}).

Our main technical contribution is to generalize local occupancy for the hard-core model to the multivariate setting, i.e. where 𝝀\\bm{\\lambda} is not necessarily a scalar multiple of 𝟏\\bm{1}. For this, we make the following natural definition (cf. \[[13](#bib.bib13)\] where a hierarchy of such conditions of various strengths is discussed).

###### Definition 3.

Given a graph GG and 𝜷,𝜸,𝝀∈\[0,∞)V⁡(G)\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda}\\in\[0,\\infty)^{V(G)}, we say that GG has local (𝜷,𝜸,𝝀)(\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda})\-occupancy if, for each vertex u∈V⁡(G)u\\in V(G) it holds that

|  | βu​ℙG,𝝀​(Xu)\+γu​∑v∈NG​(u)ℙG,𝝀​(Xv)≥1,\\beta\_{u}\\mathbb{P}\_{G,\\bm{\\lambda}}(X\_{u})+\\gamma\_{u}\\sum\_{v\\in N\_{G}(u)}\\mathbb{P}\_{G,\\bm{\\lambda}}(X\_{v})\\geq 1, |  |
| --- | --- | --- |

where XuX\_{u} is the indicator random variable for the event that uu is occupied.

There are a number of settings in which tight or asymptotically tight local occupancy parameters can be found that, despite the inherent locality of the method, give rise to best-known or essentially tight bounds on global properties of GG.

Given a graph GG and 𝜷,𝜸,𝝀∈(0,∞)V⁡(G)\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda}\\in(0,\\infty)^{V(G)} such that GG has local (𝜷,𝜸,𝝀)(\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda})\-occupancy, we can write xv=ℙG,𝝀​(Xv)x\_{v}=\\mathbb{P}\_{G,\\bm{\\lambda}}(X\_{v}) and observe that the definition of local occupancy means that the vector 𝐱\\mathbf{x} is feasible in the following linear program (LP).

(1) |  |  | min∑u∈Vxu,\\displaystyle\\min\\sum\_{u\\in V}x\_{u}, |

 |  | 0≤xu\\displaystyle 0\\leq x\_{u} |  | ∀u∈V\\displaystyle\\forall u\\in V |

 |  | βu​xu\+γu​∑v∈N⁡(u)xv≥1\\displaystyle\\beta\_{u}x\_{u}+\\gamma\_{u}\\sum\_{v\\in N(u)}x\_{v}\\geq 1 |  | ∀u∈V\\displaystyle\\forall u\\in V |

It is convenient to express this in compact form using matrices. Let B=diag⁡(𝜷)B=\\diag(\\bm{\\beta}), Γ=diag⁡(𝜸)\\Gamma=\\diag(\\bm{\\gamma}) and let AA be the adjacency matrix of GG. Then the general local occupancy LP is

(2) |  |  | min⁡𝟏𝖳​𝐱,\\displaystyle\\min\\bm{1}^{\\mathsf{T}}\\mathbf{x}, |

 |  | 𝟎≤𝐱\\displaystyle\\bm{0}\\leq\\mathbf{x} |

 |  | (B\+Γ​A)​𝐱≥𝟏.\\displaystyle(B+\\Gamma A)\\mathbf{x}\\geq\\bm{1}. |

Note that the objective 𝟏𝖳​𝐱\\bm{1}^{\\mathsf{T}}\\mathbf{x} is exactly 𝔼G,𝝀​\|X\|\\mathbb{E}\_{G,\\bm{\\lambda}}\\lvert X\\rvert. It may be that feasible 𝐱\\mathbf{x} do not correspond to a hard-core model on a graph, but nonetheless one of the key ideas of local occupancy is to use this LP to give a lower bound on expectations in the hard-core model. Versions of this idea for maximization are also of interest.

The first cases considered were dd\-regular graphs or graphs of maximum degree Δ\\Delta in the simple setting where 𝜷,𝜸,𝝀\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda} are parallel to 𝟏\\bm{1}. In such cases we can exploit symmetry, project the LP to one dimension, and solve for the minimum x\>0x\>0 such that β​x\+Δ​γ​x≥1\\beta x+\\Delta\\gamma x\\geq 1 for reals β,γ\>0\\beta,\\gamma\>0, obtaining x=(β\+Δ​γ)−1x=(\\beta+\\Delta\\gamma)^{-1}. This gives rise to the fundamental graph theory problem involving local occupancy: find parameters such that local occupancy holds and β\+Δ​γ\\beta+\\Delta\\gamma is minimized. Our main contribution is to give a novel and general perspective on the LP which allows us to handle bounds involving the degree sequence of GG and cases where we do not assume that 𝜷,𝜸,𝝀\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda} are parallel to 𝟏\\bm{1}. The analysis brings aspects of spectral graph theory to bear on local occupancy in the hard-core model.

We defer details of our results on fractional coloring to [Section 5](#S5 "5. Fractional coloring ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"), but note here that the method involves an LP analogous to the dual of the above LP, except that the constraint matrix is not transposed when taking the dual. For the required background on linear programming, see e.g. the textbook of Schrijver \[[28](#bib.bib28)\].

### 1\.2. Organization

In [Section 2](#S2 "2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") we develop a general understanding of local occupancy in the multivariate setting and show how to exploit the main LP ([2](#S1.E2 "Equation 2 ‣ 1.1. Techniques ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")) via spectral properties of the constraint matrix derived from the graph and bounds on the entries of 𝝀\\bm{\\lambda}. In the two subsequent sections we apply this analysis to prove [Theorems 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") and [2](#Thmtheorem2 "Theorem 2. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"). In [Section 5](#S5 "5. Fractional coloring ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") we turn to local fractional coloring and observe that developing an understanding of this via local occupancy is analogous to solving the dual of LP ([2](#S1.E2 "Equation 2 ‣ 1.1. Techniques ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")) (though the constraint matrix involved is the original constraint matrix B\+Γ​AB+\\Gamma A rather than the transpose that one would expect from taking the dual). Finally, in [Section 6](#S6 "6. Limitations of local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") we show that to improve substantially upon our results requires more than the LP ([2](#S1.E2 "Equation 2 ‣ 1.1. Techniques ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")) by giving an example which shows that the relaxation to the LP is too loose.

## 2\. A spectral understanding of multivariate local occupancy

Suppose that a fixed graph G=(V,E)G=(V,E) on nn vertices and 𝜷,𝜸,𝝀∈(0,∞)V\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda}\\in(0,\\infty)^{V} are given such that GG has local (𝜷,𝜸,𝝀)(\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda})\-occupancy. We write XX for a random independent set in GG distributed according to the hard-core model at fugacity 𝝀\\bm{\\lambda}. For each u∈Vu\\in V, we use βu\\beta\_{u} to denote the entry of 𝜷\\bm{\\beta} which corresponds to uu, and similarly denote entries of vectors indexed by VV.

We may assume that GG is connected and n\>1n\>1 because log⁡ZG​(𝝀)\\log Z\_{G}(\\bm{\\lambda}) and 𝔼G,𝝀​\|X\|\\mathbb{E}\_{G,\\bm{\\lambda}}\\lvert X\\rvert are additive over the connected components of GG and the hard-core model on K1K\_{1} is trivial.

Throughout, we let AA be the adjacency matrix of GG, and let DD be the diagonal matrix indexed by V×VV\\times V with Du​u=duD\_{uu}=d\_{u} for each u∈V⁡(G)u\\in V(G), and as is standard we write dud\_{u} for the degree of uu. Let

|  | B:=diag⁡(𝜷),Γ:=diag⁡(𝜸),H:=B\+D​Γ,B:=\\diag(\\bm{\\beta}),\\qquad\\Gamma:=\\diag(\\bm{\\gamma}),\\qquad H:=B+D\\Gamma, |  |
| --- | --- | --- |

and let L:=D−AL:=D-A be the combinatorial Laplacian of GG. Note that by the assumption βu,γu\>0\\beta\_{u},\\gamma\_{u}\>0 for all u∈V⁡(G)u\\in V(G), and that GG has no isolated vertices, the matrices BB, Γ\\Gamma, DD, and HH are invertible.

We recall some basic facts from linear algebra. For a real square matrix TT, let ρ⁡(T)\\rho(T) be its spectral radius (i.e. the maximum absolute value of any eigenvalue of TT). Let ∥T∥op:=sup𝐱≠𝟎∥T​𝐱∥2/∥𝐱∥2\\lVert T\\rVert\_{\\mathrm{op}}:=\\sup\_{\\mathbf{x}\\neq\\bm{0}}\\lVert T\\mathbf{x}\\rVert\_{2}/\\lVert\\mathbf{x}\\rVert\_{2} be the operator norm of TT, which satisfies ρ⁡(T)≤∥T∥op\\rho(T)\\leq\\lVert T\\rVert\_{\\mathrm{op}}. Note that if TT is symmetric, ρ⁡(T)=∥T∥op=sup𝐱≠𝟎\|𝐱𝖳​T​𝐱\|/∥𝐱∥22\\rho(T)=\\lVert T\\rVert\_{\\mathrm{op}}=\\sup\_{\\mathbf{x}\\neq\\bm{0}}\\lvert\\mathbf{x}^{\\mathsf{T}}T\\mathbf{x}\\rvert/\\lVert\\mathbf{x}\\rVert\_{2}^{2}. We also record a proposition on the Neumann series of a matrix. For this result and further basic facts from linear algebra, we refer the reader to a textbook \[[19](#bib.bib19)\].

###### Proposition 4.

Let TT be a real square matrix with ρ⁡(T)\<1\\rho(T)\<1. Then I−TI-T is invertible and the inverse can be represented as a Neumann series of TT convergent in the operator norm:

|  | (I−T)−1=∑k≥0Tk.(I-T)^{-1}=\\sum\_{k\\geq 0}T^{k}. |  |
| --- | --- | --- |

We also record a proposition giving a multivariate version of known general local occupancy parameters. The proof is identical to the univariate setting, but we give it for completeness. For the univariate proof and details on the spatial Markov property, see the survey of the first author and Kang \[[13](#bib.bib13)\].

###### Proposition 5.

Let G=(V,E)G=(V,E) be a graph and for 𝛌∈(0,∞)V\\bm{\\lambda}\\in(0,\\infty)^{V} set βu=1\+1/λu\\beta\_{u}=1+1/\\lambda\_{u} and 𝛄=𝟏\\bm{\\gamma}=\\bm{1}. Then GG has local (𝛃,𝛄,𝛌)(\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda})\-occupancy.

###### Proof.

Fix u∈Vu\\in V and let Y=\|N⁡(u)∩X\|Y=\\lvert N(u)\\cap X\\rvert. Then by the spatial Markov property we have

|  | ℙG,𝝀​(u∈X)=λu1\+λu​ℙ​(Y=0)\\mathbb{P}\_{G,\\bm{\\lambda}}(u\\in X)=\\frac{\\lambda\_{u}}{1+\\lambda\_{u}}\\mathbb{P}(Y=0) |  |
| --- | --- | --- |

and by Markov’s inequality and the fact that YY takes values in the nonnegative integers we have

|  | 𝔼G,𝝀​\|N⁡(u)∩X\|=𝔼​Y≥1−ℙ⁡(Y=0).\\mathbb{E}\_{G,\\bm{\\lambda}}\\lvert N(u)\\cap X\\rvert=\\mathbb{E}Y\\geq 1-\\mathbb{P}(Y=0). |  |
| --- | --- | --- |

Note that this is tight if and only if YY is supported on {0,1}\\{0,1\\}, which holds if and only if N⁡(u)N(u) is a clique in GG. Our choice of parameters now means that

|  | βu​ℙG,𝝀​(u∈X)\+γu​∑v∈N⁡(u)ℙG,𝝀​(v∈X)≥ℙ⁡(Y=0)\+1−ℙ⁡(Y=0)=1.∎\\beta\_{u}\\mathbb{P}\_{G,\\bm{\\lambda}}(u\\in X)+\\gamma\_{u}\\sum\_{v\\in N(u)}\\mathbb{P}\_{G,\\bm{\\lambda}}(v\\in X)\\geq\\mathbb{P}(Y=0)+1-\\mathbb{P}(Y=0)=1.\\qed |  |
| --- | --- | --- |

To prove [Theorems 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") and [2](#Thmtheorem2 "Theorem 2. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"), our goal is the following. For a graph GG which has local (𝜷,𝜸,𝝀)(\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda})\-occupancy, we recall the LP ([2](#S1.E2 "Equation 2 ‣ 1.1. Techniques ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")):

|  |  | min⁡𝟏𝖳​𝐱,\\displaystyle\\min\\bm{1}^{\\mathsf{T}}\\mathbf{x}, |  |
| --- | --- | --- | --- |
|  |  | 𝟎≤𝐱\\displaystyle\\bm{0}\\leq\\mathbf{x} |  |
|  |  | (B\+Γ​A)​𝐱≥𝟏.\\displaystyle(B+\\Gamma A)\\mathbf{x}\\geq\\bm{1}. |  |

We prove that the LP has optimum value at least ∑u∈V⁡(G)1βu\+du​γu=𝟏𝖳​H−1​𝟏\\sum\_{u\\in V(G)}\\frac{1}{\\beta\_{u}+d\_{u}\\gamma\_{u}}=\\bm{1}^{\\mathsf{T}}H^{-1}\\bm{1}. We proceed in the natural way, showing that some dual-feasible vector has optimum at least 𝟏𝖳​H−1​𝟏\\bm{1}^{\\mathsf{T}}H^{-1}\\bm{1} in the dual LP.

The dual LP is

(3) |  |  | max⁡𝟏𝖳​𝐲,\\displaystyle\\max\\bm{1}^{\\mathsf{T}}\\mathbf{y}, |

 |  | 𝟎≤𝐲\\displaystyle\\bm{0}\\leq\\mathbf{y} |

 |  | (B\+A​Γ)​𝐲≤𝟏,\\displaystyle(B+A\\Gamma)\\mathbf{y}\\leq\\bm{1}, |

and the goal is equivalent to finding a feasible solution 𝐲′\\mathbf{y}^{\\prime} of ([3](#S2.E3 "Equation 3 ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")) such that

(4) |  | 𝟏𝖳​𝐲′≥𝟏𝖳​H−1​𝟏.\\bm{1}^{\\mathsf{T}}\\mathbf{y}^{\\prime}\\geq\\bm{1}^{\\mathsf{T}}H^{-1}\\bm{1}. |

Before we give our novel method, we point out that the formalism developed thus far allows a neat interpretation of existing proofs. If GG is dd\-regular and 𝜷=β​𝟏\\bm{\\beta}=\\beta\\bm{1}, 𝜸=γ​𝟏\\bm{\\gamma}=\\gamma\\bm{1}, 𝝀=λ​𝟏\\bm{\\lambda}=\\lambda\\bm{1} then 𝟏\\bm{1} is an eigenvector of AA of eigenvalue dd, and hence 𝟏\\bm{1} is an eigenvector of the constraint matrix B\+A​ΓB+A\\Gamma with eigenvalue β\+d​γ\\beta+d\\gamma. Then we can take 𝐲′=𝟏/(β\+d​γ)\\mathbf{y}^{\\prime}=\\bm{1}/(\\beta+d\\gamma) and see that 𝐲′\\mathbf{y}^{\\prime} is dual-feasible with objective 𝟏𝖳​H−1​𝟏\\bm{1}^{\\mathsf{T}}H^{-1}\\bm{1}. The case of a graph GG of maximum degree Δ\\Delta is slightly more complex as one has to use nonnegativity of the entries of AA and B\+A​ΓB+A\\Gamma, but essentially the same argument shows that 𝐲′=𝟏/(β\+Δ​γ)\\mathbf{y}^{\\prime}=\\bm{1}/(\\beta+\\Delta\\gamma) is dual-feasible. Together with a suitable analysis of local occupancy parameters in different graph classes \[[9](#bib.bib9), [10](#bib.bib10), [15](#bib.bib15)\], this sketch encompasses most applications of local occupancy to the problem of giving lower bounds on the expected size 𝔼G,𝝀​\|X\|\\mathbb{E}\_{G,\\bm{\\lambda}}\\lvert X\\rvert of an independent set from the hard-core model. A notable exception is the work of Perarnau and Perkins \[[26](#bib.bib26)\] which requires a more general understanding of local occupancy based on larger portions of GG than neighborhoods.

To prove [Theorems 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") and [2](#Thmtheorem2 "Theorem 2. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"), we show that B\+A​ΓB+A\\Gamma is invertible under our assumptions and choose 𝐲′=(B\+A​Γ)−1​𝟏\\mathbf{y}^{\\prime}=(B+A\\Gamma)^{-1}\\bm{1}. [Lemma 6](#Thmtheorem6 "Lemma 6. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") states that given the conditions on the local occupancy parameters, this 𝐲′\\mathbf{y}^{\\prime} is well-defined and is a feasible solution of ([3](#S2.E3 "Equation 3 ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")). It also provides a bound on the spectral radius of L​Γ​H−1L\\Gamma H^{-1}, which will be used later to show ([4](#S2.E4 "Equation 4 ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")).

###### Lemma 6.

Let GG be a graph with no isolated vertices. Suppose GG has local (𝛃,𝛄,𝛌)(\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda})\-occupancy such that for all u∈V⁡(G)u\\in V(G),

(5) |  | βu,γu,λu\>0,du​γuβu\<1,∑v∈N⁡(u)γvβv≤1.\\beta\_{u},\\gamma\_{u},\\lambda\_{u}\>0,\\qquad d\_{u}\\frac{\\gamma\_{u}}{\\beta\_{u}}\<1,\\qquad\\sum\_{v\\in N(u)}\\frac{\\gamma\_{v}}{\\beta\_{v}}\\leq 1\. |

Then B\+A​ΓB+A\\Gamma is invertible and (B\+A​Γ)−1​𝟏(B+A\\Gamma)^{-1}\\bm{1} is a feasible solution of ([3](#S2.E3 "Equation 3 ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")). Moreover, ρ⁡(L​Γ​H−1)\<1\\rho(L\\Gamma H^{-1})\<1.

###### Proof.

We first show that B\+A​ΓB+A\\Gamma is invertible. Since BB is invertible and B\+A​Γ=B⁡(I\+B−1​A​Γ)B+A\\Gamma=B(I+B^{-1}A\\Gamma), it suffices to show that I\+B−1​A​ΓI+B^{-1}A\\Gamma is invertible. This follows from ρ⁡(B−1​A​Γ)\<1\\rho(B^{-1}A\\Gamma)\<1, which we show in the following claim.

###### Claim 7.

ρ⁡(B−1​A​Γ)\<1\\rho(B^{-1}A\\Gamma)\<1.

Let Q:=B−1​A​ΓQ:=B^{-1}A\\Gamma and T:=(B​Γ)1/2T:=(B\\Gamma)^{1/2}. Then,

|  | S:=TQT−1=(BΓ)1/2Q(BΓ)−1/2=B−1/2Γ1/2AB−1/2Γ1/2,S:=TQT^{-1}=(B\\Gamma)^{1/2}Q(B\\Gamma)^{-1/2}=B^{-1/2}\\Gamma^{1/2}AB^{-1/2}\\Gamma^{1/2}, |  |
| --- | --- | --- |

so SS is symmetric. Also, SS is similar to QQ, so

|  | ρ⁡(Q)=ρ⁡(S)=∥S∥op.\\rho(Q)=\\rho(S)=\\lVert S\\rVert\_{\\mathrm{op}}. |  |
| --- | --- | --- |

Let W:=B−1/2Γ1/2W:=B^{-1/2}\\Gamma^{1/2} so that S=W​A​WS=WAW. Since L=D−AL=D-A and D\+AD+A are PSD, as the latter is the signless Laplacian, we have −D⪯A⪯D\-D\\preceq A\\preceq D, which gives

|  | −W​D​W⪯S=W​A​W⪯W​D​W.\-WDW\\preceq S=WAW\\preceq WDW. |  |
| --- | --- | --- |

Hence, for every 𝐱∈ℝV⁡(G)\\mathbf{x}\\in\\mathbb{R}^{V(G)},

|  | \|𝐱𝖳​S​𝐱\|≤𝐱𝖳​W​D​W​𝐱≤∥W​D​W∥op​∥𝐱∥22.\\lvert\\mathbf{x}^{\\mathsf{T}}S\\mathbf{x}\\rvert\\leq\\mathbf{x}^{\\mathsf{T}}WDW\\mathbf{x}\\leq\\lVert WDW\\rVert\_{\\mathrm{op}}\\lVert\\mathbf{x}\\rVert\_{2}^{2}. |  |
| --- | --- | --- |

It follows that, since SS is symmetric and W​D​WWDW is diagonal with entries du​γu/βud\_{u}\\gamma\_{u}/\\beta\_{u},

|  | ∥S∥op≤∥W​D​W∥op=maxu∈V⁡(G)⁡du​γuβu\<1.\\lVert S\\rVert\_{\\mathrm{op}}\\leq\\lVert WDW\\rVert\_{\\mathrm{op}}=\\max\_{u\\in V(G)}d\_{u}\\frac{\\gamma\_{u}}{\\beta\_{u}}\<1\. |  |
| --- | --- | --- |

Therefore, ρ⁡(Q)\<1\\rho(Q)\<1 as desired. ∎

Let 𝐲′:=(B\+A​Γ)−1​𝟏\\mathbf{y}^{\\prime}:=(B+A\\Gamma)^{-1}\\bm{1} and note that the constraint (B\+A​Γ)​𝐲′≤1(B+A\\Gamma)\\mathbf{y}^{\\prime}\\leq 1 is trivially satisfied with equality. Next, we show 𝐲′≥𝟎\\mathbf{y}^{\\prime}\\geq\\bm{0}, which completes the proof that 𝐲′\\mathbf{y}^{\\prime} is dual-feasible.

###### Claim 8.

𝐲′≥𝟎\\mathbf{y}^{\\prime}\\geq\\bm{0}.

(B\+A​Γ)−1(B+A\\Gamma)^{-1} has a convergent series representation

|  | (B\+A​Γ)−1=(I\+B−1​A​Γ)−1​B−1=∑k≥0(−B−1​A​Γ)k​B−1=∑k≥0(B−1​A​Γ)2​k​(I−B−1​A​Γ)​B−1.(B+A\\Gamma)^{-1}=(I+B^{-1}A\\Gamma)^{-1}B^{-1}=\\sum\_{k\\geq 0}(-B^{-1}A\\Gamma)^{k}B^{-1}=\\sum\_{k\\geq 0}(B^{-1}A\\Gamma)^{2k}(I-B^{-1}A\\Gamma)B^{-1}. |  |
| --- | --- | --- |

Here, the first series is a standard Neumann series of (I\+B−1​A​Γ)−1(I+B^{-1}A\\Gamma)^{-1} where we are using ρ⁡(B−1​A​Γ)\<1\\rho(B^{-1}A\\Gamma)\<1 given by [Claim 7](#Thmtheorem7 "Claim 7. ‣ Proof. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"). The second series follows from (−B−1​A​Γ)2​k\+(−B−1​A​Γ)2​k\+1=(B−1​A​Γ)2​k​(I−B−1​A​Γ)(-B^{-1}A\\Gamma)^{2k}+(-B^{-1}A\\Gamma)^{2k+1}=(B^{-1}A\\Gamma)^{2k}(I-B^{-1}A\\Gamma) for each k≥0k\\geq 0. From this,

|  | 𝐲′=(B\+A​Γ)−1​𝟏=∑k≥0(B−1​A​Γ)2​k​(I−B−1​A​Γ)​B−1​𝟏.\\mathbf{y}^{\\prime}=(B+A\\Gamma)^{-1}\\bm{1}=\\sum\_{k\\geq 0}(B^{-1}A\\Gamma)^{2k}(I-B^{-1}A\\Gamma)B^{-1}\\bm{1}. |  |
| --- | --- | --- |

Since B−1​A​ΓB^{-1}A\\Gamma is entrywise nonnegative, to show that 𝐲′≥𝟎\\mathbf{y}^{\\prime}\\geq\\bm{0}, it suffices to show that (I−B−1​A​Γ)​B−1​𝟏≥𝟎(I-B^{-1}A\\Gamma)B^{-1}\\bm{1}\\geq\\bm{0}. Indeed, the entry of (I−B−1​A​Γ)​B−1​𝟏(I-B^{-1}A\\Gamma)B^{-1}\\bm{1} which corresponds to each u∈V⁡(G)u\\in V(G) is

|  | 1βu​(1−∑v∈N⁡(u)γvβv)≥0.∎\\frac{1}{\\beta\_{u}}\\Biggl(1-\\sum\_{v\\in N(u)}\\frac{\\gamma\_{v}}{\\beta\_{v}}\\Biggr)\\geq 0\.\\qed |  |
| --- | --- | --- |

To complete the proof of [Lemma 6](#Thmtheorem6 "Lemma 6. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"), we show that ρ⁡(L​Γ​H−1)\<1\\rho(L\\Gamma H^{-1})\<1.

###### Claim 9.

ρ⁡(L​Γ​H−1)\<1\\rho(L\\Gamma H^{-1})\<1.

Let K:=Γ​H−1K:=\\Gamma H^{-1}. Since KK is diagonal with positive diagonal, K1/2K^{1/2} is well-defined. Let

|  | M:=K1/2LK1/2=K1/2(LΓH−1)K−1/2.M:=K^{1/2}LK^{1/2}=K^{1/2}(L\\Gamma H^{-1})K^{-1/2}. |  |
| --- | --- | --- |

Then ρ⁡(L​Γ​H−1)=ρ⁡(M)≤∥M∥op\\rho(L\\Gamma H^{-1})=\\rho(M)\\leq\\lVert M\\rVert\_{\\mathrm{op}}. Let ℒ=D−1/2LD−1/2\\mathcal{L}=D^{-1/2}LD^{-1/2} be the normalized Laplacian of GG, which is PSD and ∥ℒ∥op≤2\\lVert\\mathcal{L}\\rVert\_{\\mathrm{op}}\\leq 2; see e.g. \[[7](#bib.bib7), Lemma 1\.7\]. For each u∈V⁡(G)u\\in V(G), let ru:=du​γu/(βu\+du​γu)r\_{u}:=d\_{u}\\gamma\_{u}/(\\beta\_{u}+d\_{u}\\gamma\_{u}), and let R:=diag(ru:u∈V(G))=DΓH−1=DKR:=\\diag(r\_{u}:u\\in V(G))=D\\Gamma H^{-1}=DK. Then M=R1/2​ℒ​R1/2M=R^{1/2}\\mathcal{L}R^{1/2}, whence

|  | ∥M∥op≤∥R1/2∥op2​∥ℒ∥op≤2​maxu∈V⁡(G)​ru.\\lVert M\\rVert\_{\\mathrm{op}}\\leq\\lVert R^{1/2}\\rVert\_{\\mathrm{op}}^{2}\\,\\lVert\\mathcal{L}\\rVert\_{\\mathrm{op}}\\leq 2\\max\_{u\\in V(G)}r\_{u}. |  |
| --- | --- | --- |

The assumption du​γu/βu\<1d\_{u}\\gamma\_{u}/\\beta\_{u}\<1 gives ru=1/(βu/(du​γu)\+1)\<1/2r\_{u}=1/(\\beta\_{u}/(d\_{u}\\gamma\_{u})+1)\<1/2 for all u∈V⁡(G)u\\in V(G), whence ∥M∥op\<1\\lVert M\\rVert\_{\\mathrm{op}}\<1. Therefore, ρ⁡(L​Γ​H−1)\<1\\rho(L\\Gamma H^{-1})\<1 as desired. ∎

This completes the proof of [Lemma 6](#Thmtheorem6 "Lemma 6. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"). ∎

## 3\. Multivariate setting for general graphs

In this section, we prove [Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") using [Lemma 6](#Thmtheorem6 "Lemma 6. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") and the local occupancy parameters of [Proposition 5](#Thmtheorem5 "Proposition 5. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"). We may assume 𝝀∈(0,∞)V⁡(G)\\bm{\\lambda}\\in(0,\\infty)^{V(G)}, since the full case of 𝝀∈\[0,∞)V⁡(G)\\bm{\\lambda}\\in\[0,\\infty)^{V(G)} can be covered using a simple limiting argument. Recall that for 𝝀∈(0,∞)V⁡(G)\\bm{\\lambda}\\in(0,\\infty)^{V(G)} if we take 𝜷:=(1\+1/λu:u∈V(G))\\bm{\\beta}:=(1+1/\\lambda\_{u}:u\\in V(G)) and 𝜸:=𝟏\\bm{\\gamma}:=\\bm{1}, then GG has local (𝜷,𝜸,𝝀)(\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda})\-occupancy.

###### Proof of [Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy").

We start by observing that the assumption λu\<1/Δ\\lambda\_{u}\<1/\\Delta for all uu means that the parameters satisfy ([5](#S2.E5 "Equation 5 ‣ Lemma 6. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")). This follows from the fact that γu/βu\<λu\<1/Δ\\gamma\_{u}/\\beta\_{u}\<\\lambda\_{u}\<1/\\Delta for all u∈V⁡(G)u\\in V(G). Applying [Lemma 6](#Thmtheorem6 "Lemma 6. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"), it suffices to show that 𝐲′:=(B\+A​Γ)−1​𝟏\\mathbf{y}^{\\prime}:=(B+A\\Gamma)^{-1}\\bm{1} of ([3](#S2.E3 "Equation 3 ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")) satisfies

|  | 𝟏𝖳​𝐲′≥𝟏𝖳​H−1​𝟏.\\bm{1}^{\\mathsf{T}}\\mathbf{y}^{\\prime}\\geq\\bm{1}^{\\mathsf{T}}H^{-1}\\bm{1}. |  |
| --- | --- | --- |

Using B\+A​Γ=H−L​ΓB+A\\Gamma=H-L\\Gamma and ρ⁡(L​Γ​H−1)\<1\\rho(L\\Gamma H^{-1})\<1 from [Lemma 6](#Thmtheorem6 "Lemma 6. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"), we see that the Neumann series for (I−L​Γ​H−1)−1(I-L\\Gamma H^{-1})^{-1} is well-defined, which gives

(6) |  | 𝐲′=(B\+A​Γ)−1​𝟏=H−1​(I−L​Γ​H−1)−1​𝟏=H−1​𝟏\+H−1​∑k≥1(L​Γ​H−1)k​𝟏.\\mathbf{y}^{\\prime}=(B+A\\Gamma)^{-1}\\bm{1}=H^{-1}(I-L\\Gamma H^{-1})^{-1}\\bm{1}=H^{-1}\\bm{1}+H^{-1}\\sum\_{k\\geq 1}(L\\Gamma H^{-1})^{k}\\bm{1}. |

So it remains to show that for each k≥1k\\geq 1,

|  | 𝟏𝖳​H−1​(L​Γ​H−1)k​𝟏≥0.\\bm{1}^{\\mathsf{T}}H^{-1}(L\\Gamma H^{-1})^{k}\\bm{1}\\geq 0\. |  |
| --- | --- | --- |

Since Γ=I\\Gamma=I, we have

|  | 𝟏𝖳H−1(LΓH−1)k𝟏=(H−1/2𝟏)𝖳(H−1/2LH−1/2)k(H−1/2𝟏),\\bm{1}^{\\mathsf{T}}H^{-1}(L\\Gamma H^{-1})^{k}\\bm{1}=(H^{-1/2}\\bm{1})^{\\mathsf{T}}\\,(H^{-1/2}LH^{-1/2})^{k}\\,(H^{-1/2}\\bm{1}), |  |
| --- | --- | --- |

and H−1/2LH−1/2H^{-1/2}LH^{-1/2} is PSD as LL is. This completes the proof. ∎

## 4\. Univariate setting for bounded local mad graphs

In this section, we prove [Theorem 2](#Thmtheorem2 "Theorem 2. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy") on graphs with bounded local mad, again using [Lemma 6](#Thmtheorem6 "Lemma 6. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"). In the proof of [Theorem 1](#Thmtheorem1 "Theorem 1. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"), we show that the series ∑k≥1𝟏𝖳​H−1​(L​Γ​H−1)k​𝟏\\sum\_{k\\geq 1}\\bm{1}^{\\mathsf{T}}H^{-1}(L\\Gamma H^{-1})^{k}\\bm{1} is termwise nonnegative, which is not true in general for the local occupancy parameters in [Theorem 2](#Thmtheorem2 "Theorem 2. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"). Instead, we show that the first term of the series is positive and dominates the remaining series. Throughout the proof, we frequently use 0\<W⁡(x)\<x0\<W(x)\<x for x\>0x\>0, which follows from x=W⁡(x)​eW⁡(x)\>W⁡(x)x=W(x)e^{W(x)}\>W(x).

###### Proof of [Theorem 2](#Thmtheorem2 "Theorem 2. ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy").

Recall that for each u∈V⁡(G)u\\in V(G),

|  | Du:=du​(1\+λ)b​log⁡(1\+λ),\\displaystyle D\_{u}:=d\_{u}(1+\\lambda)^{b}\\log(1+\\lambda), |  |
| --- | --- | --- |
|  | βu:=1\+λλ​DuW⁡(Du)​(1\+W⁡(Du)),γu:=1\+λλ​Dudu​(1\+W⁡(Du)).\\displaystyle\\beta\_{u}:=\\frac{1+\\lambda}{\\lambda}\\frac{D\_{u}}{W(D\_{u})(1+W(D\_{u}))},\\qquad\\gamma\_{u}:=\\frac{1+\\lambda}{\\lambda}\\frac{D\_{u}}{d\_{u}(1+W(D\_{u}))}. |  |

Let 𝜷:=(βu:u∈V)\\bm{\\beta}:=(\\beta\_{u}:u\\in V) and 𝜸:=(γu:u∈V)\\bm{\\gamma}:=(\\gamma\_{u}:u\\in V), then GG has local (𝜷,𝜸,λ​𝟏)(\\bm{\\beta},\\bm{\\gamma},\\lambda\\bm{1})\-occupancy by \[[15](#bib.bib15), Lemma 21\]. Let 0\<λ\<c/Δ0\<\\lambda\<c/\\Delta where c∈(0,1)c\\in(0,1) and c\<1/bc\<1/b if b≥1b\\geq 1.

First, we check that the parameters satisfy ([5](#S2.E5 "Equation 5 ‣ Lemma 6. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")), for which it suffices to show that γu/βu=W⁡(Du)/du\\gamma\_{u}/\\beta\_{u}=W(D\_{u})/d\_{u} is less than 1/Δ1/\\Delta for all u∈V⁡(G)u\\in V(G). If b=0b=0, then from log⁡(1\+λ)\<λ\<1/Δ\\log(1+\\lambda)\<\\lambda\<1/\\Delta,

|  | W⁡(Du)du=DueW⁡(Du)​du=log⁡(1\+λ)eW⁡(Du)\<1Δ.\\frac{W(D\_{u})}{d\_{u}}=\\frac{D\_{u}}{e^{W(D\_{u})}d\_{u}}=\\frac{\\log(1+\\lambda)}{e^{W(D\_{u})}}\<\\frac{1}{\\Delta}. |  |
| --- | --- | --- |

Suppose now that b≥1b\\geq 1. Since WW is strictly increasing, W⁡(Du)/du\<1/ΔW(D\_{u})/d\_{u}\<1/\\Delta is equivalent to

|  | Du\<W−1​(du/Δ)=duΔ​edu/Δ.D\_{u}\<W^{-1}(d\_{u}/\\Delta)=\\frac{d\_{u}}{\\Delta}e^{d\_{u}/\\Delta}. |  |
| --- | --- | --- |

Substituting Du=du​(1\+λ)b​log⁡(1\+λ)D\_{u}=d\_{u}(1+\\lambda)^{b}\\log(1+\\lambda) reduces this to

|  | (1\+λ)b​log⁡(1\+λ)\<1Δ​edu/Δ,(1+\\lambda)^{b}\\log(1+\\lambda)\<\\frac{1}{\\Delta}e^{d\_{u}/\\Delta}, |  |
| --- | --- | --- |

which holds since λ\<1/(b​Δ)\\lambda\<1/(b\\Delta) by the assumption so that

|  | (1\+λ)b​log⁡(1\+λ)≤eb​λ​λ\<e1/Δ​1b​Δ≤e1/Δ​1Δ≤1Δ​edu/Δ.(1+\\lambda)^{b}\\log(1+\\lambda)\\leq e^{b\\lambda}\\lambda\<e^{1/\\Delta}\\frac{1}{b\\Delta}\\leq e^{1/\\Delta}\\frac{1}{\\Delta}\\leq\\frac{1}{\\Delta}e^{d\_{u}/\\Delta}. |  |
| --- | --- | --- |

Applying [Lemma 6](#Thmtheorem6 "Lemma 6. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"), it suffices to show that 𝐲′:=(B\+A​Γ)−1​𝟏\\mathbf{y}^{\\prime}:=(B+A\\Gamma)^{-1}\\bm{1} satisfies

|  | 𝟏𝖳​𝐲′≥𝟏𝖳​H−1​𝟏,\\bm{1}^{\\mathsf{T}}\\mathbf{y}^{\\prime}\\geq\\bm{1}^{\\mathsf{T}}H^{-1}\\bm{1}, |  |
| --- | --- | --- |

where recall H=B\+D​ΓH=B+D\\Gamma. Analogously to ([6](#S3.E6 "Equation 6 ‣ Proof of . ‣ 3. Multivariate setting for general graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")),

|  | 𝐲′=(B\+A​Γ)−1​𝟏=H−1​(I−L​Γ​H−1)−1​𝟏=H−1​𝟏\+H−1​∑k≥1(L​Γ​H−1)k​𝟏.\\mathbf{y}^{\\prime}=(B+A\\Gamma)^{-1}\\bm{1}=H^{-1}(I-L\\Gamma H^{-1})^{-1}\\bm{1}=H^{-1}\\bm{1}+H^{-1}\\sum\_{k\\geq 1}(L\\Gamma H^{-1})^{k}\\bm{1}. |  |
| --- | --- | --- |

So it remains to show that

(7) |  | ∑k≥1𝟏𝖳​H−1​(L​Γ​H−1)k​𝟏≥0.\\sum\_{k\\geq 1}\\bm{1}^{\\mathsf{T}}H^{-1}(L\\Gamma H^{-1})^{k}\\bm{1}\\geq 0\. |

Let Sk:=𝟏𝖳​H−1​(L​Γ​H−1)k​𝟏S\_{k}:=\\bm{1}^{\\mathsf{T}}H^{-1}(L\\Gamma H^{-1})^{k}\\bm{1}. As promised in the beginning of the section, we lower bound S1S\_{1}, upper bound the absolute value of ∑k≥2Sk\\sum\_{k\\geq 2}S\_{k}, and compare them to obtain the desired inequality ∑k≥1Sk≥0\\sum\_{k\\geq 1}S\_{k}\\geq 0.

Basics. Let T:=Γ​H−1T:=\\Gamma H^{-1} and 𝐡:=H−1​𝟏\\mathbf{h}:=H^{-1}\\bm{1} so that Sk=𝐡𝖳​(L​T)k​𝟏S\_{k}=\\mathbf{h}^{\\mathsf{T}}(LT)^{k}\\bm{1}. Let s:=(1\+λ)b​log⁡(1\+λ)s:=(1+\\lambda)^{b}\\log(1+\\lambda). Then λ​(1\+λ)−1\<log⁡(1\+λ)\<λ\\lambda(1+\\lambda)^{-1}\<\\log(1+\\lambda)\<\\lambda gives

(8) |  | λ​(1\+λ)−1\<s\<λ​(1\+λ)b.\\lambda(1+\\lambda)^{-1}\<s\<\\lambda(1+\\lambda)^{b}. |

Let 𝝉\\bm{\\tau} be such that T=diag⁡(𝝉)T=\\diag(\\bm{\\tau}), and w⁡(x):=W⁡(s​x)w(x):=W(sx) so that W⁡(Du)=w⁡(du)W(D\_{u})=w(d\_{u}). Define the functions hh and τ\\tau as follows:

|  |  | hu=1βu\+du​γu=λ1\+λ​W⁡(Du)Du=h⁡(du),\\displaystyle h\_{u}=\\frac{1}{\\beta\_{u}+d\_{u}\\gamma\_{u}}=\\frac{\\lambda}{1+\\lambda}\\frac{W(D\_{u})}{D\_{u}}=h(d\_{u}), |  | h⁡(x):=λ(1\+λ)​s​w⁡(x)x;\\displaystyle h(x):=\\frac{\\lambda}{(1+\\lambda)s}\\frac{w(x)}{x}; |  |
| --- | --- | --- | --- | --- | --- |
|  |  | τu=γuβu\+du​γu=W⁡(Du)du​(1\+W⁡(Du))=τ⁡(du),\\displaystyle\\tau\_{u}=\\frac{\\gamma\_{u}}{\\beta\_{u}+d\_{u}\\gamma\_{u}}=\\frac{W(D\_{u})}{d\_{u}(1+W(D\_{u}))}=\\tau(d\_{u}), |  | τ⁡(x):=w⁡(x)x⁡(1\+w⁡(x)).\\displaystyle\\tau(x):=\\frac{w(x)}{x(1+w(x))}. |  |

Estimate h′h^{\\prime} and τ′\\tau^{\\prime}. The standard derivative formula for WW gives W′​(z)=W⁡(z)z⁡(1\+W⁡(z))W^{\\prime}(z)=\\frac{W(z)}{z(1+W(z))}, whence w′​(x)=s​W′​(s​x)=w⁡(x)x⁡(1\+w⁡(x))w^{\\prime}(x)=sW^{\\prime}(sx)=\\frac{w(x)}{x(1+w(x))}. Using this, one can compute that

|  | h′​(x)=−λ(1\+λ)​s​w​(x)2x2​(1\+w​(x)),τ′​(x)=−w​(x)2​(2\+w⁡(x))x2​(1\+w⁡(x))3.h^{\\prime}(x)=-\\frac{\\lambda}{(1+\\lambda)s}\\frac{w(x)^{2}}{x^{2}(1+w(x))},\\qquad\\tau^{\\prime}(x)=-\\frac{w(x)^{2}(2+w(x))}{x^{2}(1+w(x))^{3}}. |  |
| --- | --- | --- |

Suppose that 1≤x≤Δ1\\leq x\\leq\\Delta. Let C:=c​(1\+c)bC:=c(1+c)^{b} so that C≥c\>λC\\geq c\>\\lambda and

|  | 0\<w⁡(x)=W⁡(s​x)\<s​x≤s​Δ\<λ​(1\+λ)b⋅Δ\<c​(1\+λ)b≤C,0\<w(x)=W(sx)\<sx\\leq s\\Delta\<\\lambda(1+\\lambda)^{b}\\cdot\\Delta\<c(1+\\lambda)^{b}\\leq C, |  |
| --- | --- | --- |

which in particular gives

(9) |  | w⁡(x)/x\<s,w⁡(x)\<C,s​Δ\<C.w(x)/x\<s,\\qquad w(x)\<C,\\qquad s\\Delta\<C. |

Also, w⁡(x)/x\>s​e−Cw(x)/x\>se^{-C} as

|  | w⁡(x)=W⁡(s​x)=s​x​e−W⁡(s​x)=s​x​e−w⁡(x)\>s​x​e−C,w(x)=W(sx)=sxe^{-W(sx)}=sxe^{-w(x)}\>sxe^{-C}, |  |
| --- | --- | --- |

and s\>λ​(1\+λ)−1\>λ​(1\+C)−1s\>\\lambda(1+\\lambda)^{-1}\>\\lambda(1+C)^{-1} by ([8](#S4.E8 "Equation 8 ‣ Proof of . ‣ 4. Univariate setting for bounded local mad graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")). Using these together with ([8](#S4.E8 "Equation 8 ‣ Proof of . ‣ 4. Univariate setting for bounded local mad graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")),

|  | −h′​(x)\\displaystyle-h^{\\prime}(x) | \>λ1\+λ​s​e−2​C1\+C\>λ2(1\+λ)2​e−2​C1\+C\>λ2​e−2​C(1\+C)3,\\displaystyle\>\\frac{\\lambda}{1+\\lambda}\\frac{se^{-2C}}{1+C}\>\\frac{\\lambda^{2}}{(1+\\lambda)^{2}}\\frac{e^{-2C}}{1+C}\>\\frac{\\lambda^{2}e^{-2C}}{(1+C)^{3}}, |  |
| --- | --- | --- | --- |
|  | −h′​(x)\\displaystyle-h^{\\prime}(x) | \<λ1\+λ​1s​(w⁡(x)x)2\<λ1\+λ​s\<λ2​(1\+λ)b−1,\\displaystyle\<\\frac{\\lambda}{1+\\lambda}\\frac{1}{s}\\biggl(\\frac{w(x)}{x}\\biggr)^{2}\<\\frac{\\lambda}{1+\\lambda}s\<\\lambda^{2}(1+\\lambda)^{b-1}, |  |
|  | −τ′​(x)\\displaystyle-\\tau^{\\prime}(x) | =(w⁡(x)x)2​2\+w⁡(x)(1\+w⁡(x))3\>(λ​(1\+C)−1​e−C)2​2(1\+C)3=2​λ2​e−2​C(1\+C)5,\\displaystyle=\\biggl(\\frac{w(x)}{x}\\biggr)^{2}\\frac{2+w(x)}{(1+w(x))^{3}}\>(\\lambda(1+C)^{-1}e^{-C})^{2}\\frac{2}{(1+C)^{3}}=\\frac{2\\lambda^{2}e^{-2C}}{(1+C)^{5}}, |  |
|  | −τ′​(x)\\displaystyle-\\tau^{\\prime}(x) | \<2​s2\<2​λ2​(1\+λ)2​b.\\displaystyle\<2s^{2}\<2\\lambda^{2}(1+\\lambda)^{2b}. |  |

Thus,

(10) |  | λ2​e−2​C(1\+C)3\<−h′​(x)\<λ2​(1\+λ)b−1,2​λ2​e−2​C(1\+C)5\<−τ′​(x)\<2​λ2​(1\+λ)2​b.\\frac{\\lambda^{2}e^{-2C}}{(1+C)^{3}}\<\-h^{\\prime}(x)\<\\lambda^{2}(1+\\lambda)^{b-1},\\qquad\\frac{2\\lambda^{2}e^{-2C}}{(1+C)^{5}}\<\-\\tau^{\\prime}(x)\<2\\lambda^{2}(1+\\lambda)^{2b}. |

In particular, hh and τ\\tau are strictly decreasing.

Bound ∥T1/2​L​T1/2∥op\\lVert T^{1/2}LT^{1/2}\\rVert\_{\\mathrm{op}}. ([9](#S4.E9 "Equation 9 ‣ Proof of . ‣ 4. Univariate setting for bounded local mad graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")) gives

|  | τ⁡(x)=w⁡(x)x⁡(1\+w⁡(x))\<w⁡(x)x\<s,\\tau(x)=\\frac{w(x)}{x(1+w(x))}\<\\frac{w(x)}{x}\<s, |  |
| --- | --- | --- |

so τu=τ⁡(du)\<s\\tau\_{u}=\\tau(d\_{u})\<s for all u∈V⁡(G)u\\in V(G). Thus,

(11) |  | ∥T1/2​L​T1/2∥op≤∥T∥op​∥L∥op≤maxu⁡τu⋅2​Δ\<s⋅2​Δ\<2​C.\\lVert T^{1/2}LT^{1/2}\\rVert\_{\\mathrm{op}}\\leq\\lVert T\\rVert\_{\\mathrm{op}}\\lVert L\\rVert\_{\\mathrm{op}}\\leq\\max\_{u}\\tau\_{u}\\cdot 2\\Delta\<s\\cdot 2\\Delta\<2C. |

Here, the second inequality uses ∥T∥op=maxu⁡τu\\lVert T\\rVert\_{\\mathrm{op}}=\\max\_{u}\\tau\_{u} and the standard fact that ∥L∥op≤2​Δ\\lVert L\\rVert\_{\\mathrm{op}}\\leq 2\\Delta which follows from ∥L∥op≤∥D−A∥op≤∥D∥op\+∥A∥op\\lVert L\\rVert\_{\\mathrm{op}}\\leq\\lVert D-A\\rVert\_{\\mathrm{op}}\\leq\\lVert D\\rVert\_{\\mathrm{op}}+\\lVert A\\rVert\_{\\mathrm{op}}, and the last inequality uses s​Δ\<Cs\\Delta\<C from ([9](#S4.E9 "Equation 9 ‣ Proof of . ‣ 4. Univariate setting for bounded local mad graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")).

Estimate S1S\_{1}. Write

|  | S1=𝐡𝖳​L​𝝉=∑u​v∈E⁡(G)(hu−hv)​(τu−τv).S\_{1}=\\mathbf{h}^{\\mathsf{T}}L\\bm{\\tau}=\\sum\_{uv\\in E(G)}(h\_{u}-h\_{v})(\\tau\_{u}-\\tau\_{v}). |  |
| --- | --- | --- |

Here and throughout, ∑u​v∈E⁡(G)\\sum\_{uv\\in E(G)} denotes the sum over unordered edges of GG. Since hh and τ\\tau are decreasing, hu−hvh\_{u}-h\_{v} and τu−τv\\tau\_{u}-\\tau\_{v} have the same sign. By the mean value theorem and ([10](#S4.E10 "Equation 10 ‣ Proof of . ‣ 4. Univariate setting for bounded local mad graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")),

(12) |  | S1=∑u​v∈E⁡(G)\|hu−hv\|​\|τu−τv\|≥∑u​v∈E⁡(G)λ2​e−2​C(1\+C)3​\|du−dv\|⋅2​λ2​e−2​C(1\+C)5​\|du−dv\|=2​λ4​e−4​C(1\+C)8​ℰd,S\_{1}=\\sum\_{uv\\in E(G)}\\lvert h\_{u}-h\_{v}\\rvert\\lvert\\tau\_{u}-\\tau\_{v}\\rvert\\geq\\sum\_{uv\\in E(G)}\\frac{\\lambda^{2}e^{-2C}}{(1+C)^{3}}\\lvert d\_{u}-d\_{v}\\rvert\\cdot\\frac{2\\lambda^{2}e^{-2C}}{(1+C)^{5}}\\lvert d\_{u}-d\_{v}\\rvert=\\frac{2\\lambda^{4}e^{-4C}}{(1+C)^{8}}\\mathcal{E}\_{d}, |

where ℰd:=∑u​v∈E⁡(G)(du−dv)2\\mathcal{E}\_{d}:=\\sum\_{uv\\in E(G)}(d\_{u}-d\_{v})^{2}.

Estimate ∑k≥2Sk\\sum\_{k\\geq 2}S\_{k}. Let

|  | M:=T1/2LT1/2,𝐮:=T−1/2𝐡,𝐯:=T1/2𝟏.M:=T^{1/2}LT^{1/2},\\qquad\\mathbf{u}:=T^{-1/2}\\mathbf{h},\\qquad\\mathbf{v}:=T^{1/2}\\bm{1}. |  |
| --- | --- | --- |

Since LL is PSD, so is MM. We claim that for each k≥1k\\geq 1

(13) |  | \|𝐮𝖳​Mk​𝐯\|≤∥M∥opk−1​(𝐮𝖳​M​𝐮​𝐯𝖳​M​𝐯)1/2.\\lvert\\mathbf{u}^{\\mathsf{T}}M^{k}\\mathbf{v}\\rvert\\leq\\lVert M\\rVert\_{\\mathrm{op}}^{k-1}\\bigl(\\mathbf{u}^{\\mathsf{T}}M\\mathbf{u}\\,\\mathbf{v}^{\\mathsf{T}}M\\mathbf{v}\\bigr)^{1/2}. |

To see this, let M=Q​diag⁡(𝝁)​Q𝖳M=Q\\diag(\\bm{\\mu})Q^{\\mathsf{T}} be the spectral decomposition of MM where QQ is orthogonal. Since MM is PSD, 𝝁=(μv:v∈V(G))\\bm{\\mu}=(\\mu\_{v}:v\\in V(G)) satisfies 0≤μv≤ρ⁡(M)=∥M∥op0\\leq\\mu\_{v}\\leq\\rho(M)=\\lVert M\\rVert\_{\\mathrm{op}} for each vv. Then

|  | Mk=Qdiag(μvk:v∈V(G))QT⪯Q(∥M∥opk−1diag(𝝁))QT=∥M∥opk−1M.M^{k}=Q\\diag(\\mu\_{v}^{k}:v\\in V(G))Q^{T}\\preceq Q(\\lVert M\\rVert\_{\\mathrm{op}}^{k-1}\\diag(\\bm{\\mu}))Q^{T}=\\lVert M\\rVert\_{\\mathrm{op}}^{k-1}M. |  |
| --- | --- | --- |

The Cauchy–Schwarz inequality for the PSD form induced by MkM^{k} gives

|  | \|𝐮𝖳​Mk​𝐯\|2≤(𝐮𝖳​Mk​𝐮)​(𝐯𝖳​Mk​𝐯),\\lvert\\mathbf{u}^{\\mathsf{T}}M^{k}\\mathbf{v}\\rvert^{2}\\leq(\\mathbf{u}^{\\mathsf{T}}M^{k}\\mathbf{u})(\\mathbf{v}^{\\mathsf{T}}M^{k}\\mathbf{v}), |  |
| --- | --- | --- |

and applying Mk⪯∥M∥opk−1​MM^{k}\\preceq\\lVert M\\rVert\_{\\mathrm{op}}^{k-1}M to each factor derives ([13](#S4.E13 "Equation 13 ‣ Proof of . ‣ 4. Univariate setting for bounded local mad graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")).

Now observe M=T1/2(LT)T−1/2M=T^{1/2}(LT)T^{-1/2}, and hence Mk=T1/2(LT)kT−1/2M^{k}=T^{1/2}(LT)^{k}T^{-1/2}. Therefore

|  | Sk=𝐡𝖳​(L​T)k​𝟏=𝐮𝖳​Mk​𝐯.S\_{k}=\\mathbf{h}^{\\mathsf{T}}(LT)^{k}\\bm{1}=\\mathbf{u}^{\\mathsf{T}}M^{k}\\mathbf{v}. |  |
| --- | --- | --- |

Moreover,

|  | 𝐮𝖳​M​𝐮=𝐡𝖳​L​𝐡,𝐯𝖳​M​𝐯=𝟏𝖳​T​L​T​𝟏=𝝉𝖳​L​𝝉,\\mathbf{u}^{\\mathsf{T}}M\\mathbf{u}=\\mathbf{h}^{\\mathsf{T}}L\\mathbf{h},\\qquad\\mathbf{v}^{\\mathsf{T}}M\\mathbf{v}=\\bm{1}^{\\mathsf{T}}TLT\\bm{1}=\\bm{\\tau}^{\\mathsf{T}}L\\bm{\\tau}, |  |
| --- | --- | --- |

where we used T​𝟏=𝝉T\\bm{1}=\\bm{\\tau}. Thus, by ([13](#S4.E13 "Equation 13 ‣ Proof of . ‣ 4. Univariate setting for bounded local mad graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")),

|  | \|Sk\|≤∥M∥opk−1​(𝐡𝖳​L​𝐡​𝝉𝖳​L​𝝉)1/2.\\lvert S\_{k}\\rvert\\leq\\lVert M\\rVert\_{\\mathrm{op}}^{k-1}(\\mathbf{h}^{\\mathsf{T}}L\\mathbf{h}\\,\\bm{\\tau}^{\\mathsf{T}}L\\bm{\\tau})^{1/2}. |  |
| --- | --- | --- |

By the mean value theorem and ([10](#S4.E10 "Equation 10 ‣ Proof of . ‣ 4. Univariate setting for bounded local mad graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")),

|  | 𝐡𝖳​L​𝐡=∑u​v∈E⁡(G)(hu−hv)2≤∑u​v∈E⁡(G)(λ2​(1\+λ)b−1)2​(du−dv)2=(λ2​(1\+λ)b−1)2​ℰd,\\mathbf{h}^{\\mathsf{T}}L\\mathbf{h}=\\sum\_{uv\\in E(G)}(h\_{u}-h\_{v})^{2}\\leq\\sum\_{uv\\in E(G)}(\\lambda^{2}(1+\\lambda)^{b-1})^{2}(d\_{u}-d\_{v})^{2}=(\\lambda^{2}(1+\\lambda)^{b-1})^{2}\\mathcal{E}\_{d}, |  |
| --- | --- | --- |

and similarly

|  | 𝝉𝖳​L​𝝉≤(2​λ2​(1\+λ)2​b)2​ℰd.\\bm{\\tau}^{\\mathsf{T}}L\\bm{\\tau}\\leq(2\\lambda^{2}(1+\\lambda)^{2b})^{2}\\mathcal{E}\_{d}. |  |
| --- | --- | --- |

Combining the above inequalities together with ∥M∥op\<2​C\\lVert M\\rVert\_{\\mathrm{op}}\<2C from ([11](#S4.E11 "Equation 11 ‣ Proof of . ‣ 4. Univariate setting for bounded local mad graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")),

|  | \|Sk\|\\displaystyle\\lvert S\_{k}\\rvert | ≤∥M∥opk−1​(𝐡𝖳​L​𝐡​𝝉𝖳​L​𝝉)1/2\\displaystyle\\leq\\lVert M\\rVert\_{\\mathrm{op}}^{k-1}(\\mathbf{h}^{\\mathsf{T}}L\\mathbf{h}\\,\\bm{\\tau}^{\\mathsf{T}}L\\bm{\\tau})^{1/2} |  |
| --- | --- | --- | --- |
|  |  | ≤(2​C)k−1⋅λ2​(1\+λ)b−1⋅2​λ2​(1\+λ)2​b⋅ℰd\\displaystyle\\leq(2C)^{k-1}\\cdot\\lambda^{2}(1+\\lambda)^{b-1}\\cdot 2\\lambda^{2}(1+\\lambda)^{2b}\\cdot\\mathcal{E}\_{d} |  |
|  |  | =(2​C)k−1​2​λ4​(1\+λ)3​b−1​ℰd\\displaystyle=(2C)^{k-1}2\\lambda^{4}(1+\\lambda)^{3b-1}\\mathcal{E}\_{d} |  |
|  |  | ≤(2​C)k−1​2​λ4​(1\+c)(3​b−1)\+​ℰd,\\displaystyle\\leq(2C)^{k-1}2\\lambda^{4}(1+c)^{(3b-1)\_{+}}\\mathcal{E}\_{d}, |  |

where (3​b−1)\+:=max⁡{3​b−1,0}(3b-1)\_{+}:=\\max\\{3b-1,0\\}. Thus, assuming C\<1/2C\<1/2 (which will follow from the eventual choice of cc),

(14) |  | \|∑k≥2Sk\|≤2​λ4​(1\+c)(3​b−1)\+​2​C1−2​C​ℰd.\\bigg\\lvert\\sum\_{k\\geq 2}S\_{k}\\bigg\\rvert\\leq 2\\lambda^{4}(1+c)^{(3b-1)\_{+}}\\frac{2C}{1-2C}\\mathcal{E}\_{d}. |

Estimate ∑k≥1Sk\\sum\_{k\\geq 1}S\_{k}. Combining ([12](#S4.E12 "Equation 12 ‣ Proof of . ‣ 4. Univariate setting for bounded local mad graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")) and ([14](#S4.E14 "Equation 14 ‣ Proof of . ‣ 4. Univariate setting for bounded local mad graphs ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")),

|  | ∑k≥1Sk≥2​λ4​(e−4​C(1\+C)8−(1\+c)(3​b−1)\+​2​C1−2​C)​ℰd.\\sum\_{k\\geq 1}S\_{k}\\geq 2\\lambda^{4}\\biggl(\\frac{e^{-4C}}{(1+C)^{8}}-(1+c)^{(3b-1)\_{+}}\\frac{2C}{1-2C}\\biggr)\\mathcal{E}\_{d}. |  |
| --- | --- | --- |

Thus, it suffices to have

|  | f⁡(c):=e−4​C(1\+C)8≥(1\+c)(3​b−1)\+​2​C1−2​C=:g⁡(c).f(c):=\\frac{e^{-4C}}{(1+C)^{8}}\\geq(1+c)^{(3b-1)\_{+}}\\frac{2C}{1-2C}=:g(c). |  |
| --- | --- | --- |

Since C=c​(1\+c)bC=c(1+c)^{b} is strictly increasing in cc, in the range of cc where C\<1/2C\<1/2, f⁡(c)f(c) is strictly decreasing while g⁡(c)g(c) is strictly increasing. In addition, both ff and gg are continuous, f⁡(0)=1\>0=g⁡(0)f(0)=1\>0=g(0), and g⁡(c)→∞g(c)\\to\\infty as C→1/2C\\to 1/2. Thus, there is a unique admissible cc such that f⁡(c)=g⁡(c)f(c)=g(c).

Finally, we estimate c⁡(b)c(b).

Case b=0b=0. The condition becomes

|  | e−4​C(1\+C)8=2​C1−2​C,\\frac{e^{-4C}}{(1+C)^{8}}=\\frac{2C}{1-2C}, |  |
| --- | --- | --- |

whose solution is C≈0\.1095972C\\approx 0\.1095972. Since C=c​(1\+c)b=cC=c(1+c)^{b}=c, the optimal cc is ≈0\.1095972\\approx 0\.1095972.

Case b≥1b\\geq 1. The condition becomes

|  | e−4​C(1\+C)8=(1\+c)3​b−1​2​C1−2​C.\\frac{e^{-4C}}{(1+C)^{8}}=(1+c)^{3b-1}\\frac{2C}{1-2C}. |  |
| --- | --- | --- |

Set c=η/bc=\\eta/b where η\>0\\eta\>0 will be chosen later. Then

|  | b​c≤η,(1\+c)b≤eb​c≤eη,C=c​(1\+c)b≤η​eη.bc\\leq\\eta,\\qquad(1+c)^{b}\\leq e^{bc}\\leq e^{\\eta},\\qquad C=c(1+c)^{b}\\leq\\eta e^{\\eta}. |  |
| --- | --- | --- |

Clearly, the right-hand side is increasing on 0\<C\<1/20\<C\<1/2. The left-hand side is decreasing on C\>0C\>0, since for x\>0x\>0,

|  | dd​x​e−4​x(1\+x)8=−4​(x\+3)​e−4​x(1\+x)9\<0.\\frac{d}{dx}\\frac{e^{-4x}}{(1+x)^{8}}=-\\frac{4(x+3)e^{-4x}}{(1+x)^{9}}\<0\. |  |
| --- | --- | --- |

Thus, it suffices to have

|  | e−4​u(1\+u)8≥e3​η​2​u1−2​u,u:=η​eη,\\frac{e^{-4u}}{(1+u)^{8}}\\geq e^{3\\eta}\\frac{2u}{1-2u},\\qquad u:=\\eta e^{\\eta}, |  |
| --- | --- | --- |

and solving this gives η≈0\.08968838\\eta\\approx 0\.08968838. Note that if η\<0\.08968838\\eta\<0\.08968838, then C≤η​eη\<1/2C\\leq\\eta e^{\\eta}\<1/2. ∎

## 5\. Fractional coloring

The main result of this section gives a generalization of the main fractional coloring result derived via local occupancy, the case r=1r=1 of \[[9](#bib.bib9), Lemma 3\]. We also give the generalization to fractional coloring with local demands in the sense of Kelly and Postle \[[21](#bib.bib21)\]. The idea traces back to Molloy and Reed \[[25](#bib.bib25), §21.3\] who studied a uniform random maximum independent set (the limit as a univariate fugacity tends to infinity). The first author, de Joannis de Verclos, Kang and Pirot \[[9](#bib.bib9)\] gave the generalization to arbitrary finite univariate fugacity, and they noted a certain locality property that is distinct from the local demands definition of Kelly and Postle. We define these concepts below and connect them to local occupancy.

Given a graph G=(V,E)G=(V,E), let Ind⁡(G)⊆ℝV\\ind(G)\\subseteq\\mathbb{R}^{V} be the *independence polytope* given by the convex hull of the indicator vectors of independent sets in GG. That is, for each independent set I∈ℐ⁡(G)I\\in\\mathcal{I}(G) we let 𝐱I\\mathbf{x}^{I} be given by 𝐱vI=1\\mathbf{x}^{I}\_{v}=1 for v∈Iv\\in I and 𝐱vI=0\\mathbf{x}^{I}\_{v}=0 otherwise, and set Ind⁡(G)\\ind(G) to be the convex hull of the 𝐱I\\mathbf{x}^{I}. Clearly, points in Ind⁡(G)\\ind(G) correspond to probability distributions on the independent sets of GG. A fractional kk\-coloring of GG is a vector 𝐪∈Ind⁡(G)\\mathbf{q}\\in\\ind(G) such that for each vertex v∈Vv\\in V we have qv≥1/kq\_{v}\\geq 1/k. Kelly and Postle \[[21](#bib.bib21)\] gave a natural local version of this and defined, for a function f:V→\[0,1\]∩ℚf:V\\to\[0,1\]\\cap\\mathbb{Q}, a *fractional coloring with demand ff* to be a vector 𝐪∈Ind⁡(G)\\mathbf{q}\\in\\ind(G) such that for each vv we have qv≥f⁡(v)q\_{v}\\geq f(v). As an example, they gave several proofs of the “local fractional greedy bound” which states that for all graphs GG, the vector 𝐪\\mathbf{q} with qv=1dv\+1q\_{v}=\\frac{1}{d\_{v}+1} is in Ind⁡(G)\\ind(G). Via local occupancy, we describe a simple linear condition of dimension \|V\|\\lvert V\\rvert that suffices for a vector to be in Ind⁡(G)\\ind(G).

###### Theorem 10.

Let G=(V,E)G=(V,E) be a graph and suppose that there exist 𝛃,𝛄,𝛌∈(0,∞)V\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda}\\in(0,\\infty)^{V} such that all induced subgraphs H⊆GH\\subseteq G have local (𝛃,𝛄,𝛌)(\\bm{\\beta},\\bm{\\gamma},\\bm{\\lambda})\-occupancy. Let B=diag⁡(𝛃)B=\\diag(\\bm{\\beta}), Γ=diag⁡(𝛄)\\Gamma=\\diag(\\bm{\\gamma}), and let AA be the adjacency matrix of GG. Then for any vector 𝐪≥𝟎\\mathbf{q}\\geq\\bm{0} such that (B\+Γ​A)​𝐪≤𝟏(B+\\Gamma A)\\mathbf{q}\\leq\\bm{1} we have 𝐪∈Ind⁡(G)\\mathbf{q}\\in\\ind(G).

Given local occupancy, this result reduces the problem of finding a fractional coloring with demand ff to showing that the vector 𝐪\\mathbf{q} with qv=f⁡(v)q\_{v}=f(v) satisfies the constraint (B\+Γ​A)​𝐪≤𝟏(B+\\Gamma A)\\mathbf{q}\\leq\\bm{1}. This is straightforward when 𝟏\\bm{1} is an eigenvector of B\+Γ​AB+\\Gamma A, which holds when GG is dd\-regular, and when GG has maximum degree Δ\\Delta we choose parameters such that (B\+Γ​A)​𝟏≤maxv∈V⁡(βv\+Δ​γv)​𝟏(B+\\Gamma A)\\bm{1}\\leq\\max\_{v\\in V}(\\beta\_{v}+\\Delta\\gamma\_{v})\\bm{1}. Prior results \[[9](#bib.bib9), [10](#bib.bib10), [15](#bib.bib15)\] essentially proceed in this manner. Analogous to the proofs in preceding sections, subject to a condition on 𝝀\\bm{\\lambda} that makes B\+Γ​AB+\\Gamma A invertible, one can compute (B\+Γ​A)−1​𝟏(B+\\Gamma A)^{-1}\\bm{1} to obtain fractional colorings from local occupancy. We omit the details, however, as the restriction on 𝝀\\bm{\\lambda} we make to push this through seems to preclude interesting consequences for the independence polytope of GG.

###### Proof of [Theorem 10](#Thmtheorem10 "Theorem 10. ‣ 5. Fractional coloring ‣ Degree-sequence bounds for independent sets via multivariate local occupancy").

It is convenient to write μ\\mu for the hard-core model on GG at fugacity 𝝀\\bm{\\lambda}, and for an (induced) subgraph H⊆GH\\subseteq G we write μH\\mu\_{H} for the hard-core model on HH with fugacity obtained from 𝝀\\bm{\\lambda} by deleting entries corresponding to vertices not in HH. We also extend the notation so that

|  | μH(v)=∑I∈ℐ⁡(H):v∈IμH(I)\\mu\_{H}(v)=\\sum\_{I\\in\\mathcal{I}(H):v\\in I}\\mu\_{H}(I) |  |
| --- | --- | --- |

is the marginal of a vertex vv.

For continuous time t≥0t\\geq 0, consider a weight vector 𝐰t∈\[0,∞)ℐ⁡(G)\\mathbf{w}\_{t}\\in\[0,\\infty)^{\\mathcal{I}(G)} defined as follows. Initialize 𝐰0=0\\mathbf{w}\_{0}=0 and write wtIw^{I}\_{t} for the component of 𝐰t\\mathbf{w}\_{t} corresponding to the independent set I∈ℐ⁡(G)I\\in\\mathcal{I}(G). For each vertex v∈Vv\\in V let 𝐰t​(v)=∑I∋vwtI\\mathbf{w}\_{t}(v)=\\sum\_{I\\ni v}w^{I}\_{t} be the weight of independent sets containing vv, and define 𝐰t​(G)=∑I∈ℐ⁡(G)wtI\\mathbf{w}\_{t}(G)=\\sum\_{I\\in\\mathcal{I}(G)}w\_{t}^{I} to be the total weight. Write UtU\_{t} for the “active set” of vertices vv such that 𝐰t​(v)\<𝐪v\\mathbf{w}\_{t}(v)\<\\mathbf{q}\_{v}. Then U0=VU\_{0}=V.

It is convenient to suppose that 𝐰t\\mathbf{w}\_{t} evolves with time according to the differential equation

|  | d​𝐰tId​t=μG⁡\[Ut\]​(I).\\frac{d\\mathbf{w}\_{t}^{I}}{dt}=\\mu\_{G\[U\_{t}\]}(I). |  |
| --- | --- | --- |

The right-hand side is not continuous, however, and we prove that there is a solution by constructing it manually following discrete time steps11 1 This is analogous to previous discrete-time versions of the proof \[[25](#bib.bib25), [9](#bib.bib9)\], though we find the continuous-time intuition makes the proof more approachable.. Intuitively, while a vertex vv is in UtU\_{t} its weight is monotone increasing with rate bounded away from zero since

|  | d​𝐰t​(v)d​t=∑I∋vd​wtId​t=∑I∋vμG⁡\[Ut\]​(I)=μG⁡\[Ut\]​(v)≥λvZG​(𝝀).\\frac{d\\mathbf{w}\_{t}(v)}{dt}=\\sum\_{I\\ni v}\\frac{dw^{I}\_{t}}{dt}=\\sum\_{I\\ni v}\\mu\_{G\[U\_{t}\]}(I)=\\mu\_{G\[U\_{t}\]}(v)\\geq\\frac{\\lambda\_{v}}{Z\_{G}(\\bm{\\lambda})}. |  |
| --- | --- | --- |

Thus, we can construct each wtIw\_{t}^{I} as a piecewise-linear function with finitely many discontinuities.

Fix I∈ℐ⁡(G)I\\in\\mathcal{I}(G). Starting from w0I=0w\_{0}^{I}=0 and t=0t=0, suppose that wtjw\_{t\_{j}} and UtjU\_{t\_{j}} have been defined such that Utj≠∅U\_{t\_{j}}\\neq\\emptyset. On a time interval beginning at tjt\_{j}, define

|  | wtI=wtjI\+(t−tj)​μG⁡\[Utj\]​(I).w\_{t}^{I}=w\_{t\_{j}}^{I}+(t-t\_{j})\\mu\_{G\[U\_{t\_{j}}\]}(I). |  |
| --- | --- | --- |

For v∈Utjv\\in U\_{t\_{j}}, as justified above, the rate of increase of wt​(v)w\_{t}(v) is strictly positive, while vertices outside UtjU\_{t\_{j}} have rate 00. Hence there is a first time tj\+1\>tjt\_{j+1}\>t\_{j} at which some vertex of UtjU\_{t\_{j}} reaches its target value qvq\_{v}. At time tj\+1t\_{j+1} the cardinality of the active set decreases by at least one. Since V⁡(G)V(G) is finite, this construction takes finitely many steps until we reach Ut=∅U\_{t}=\\emptyset and all weights are subsequently constant. This process therefore defines a piecewise-linear absolutely continuous function wtw\_{t}, satisfying for almost every tt

|  | d​wtId​t=μG⁡\[Ut\]​(I).\\frac{dw\_{t}^{I}}{dt}=\\mu\_{G\[U\_{t}\]}(I). |  |
| --- | --- | --- |

For each vertex vv, let TvT\_{v} be the first time at which 𝐰t​(v)=qv\\mathbf{w}\_{t}(v)=q\_{v}, and let TT be the first time at which Ut=∅U\_{t}=\\emptyset. By the above arguments, these times exist and are finite.

Note that by linearity and the fact that probabilities sum to 11 we have for all t\<Tt\<T

|  | d​𝐰t​(G)d​t=1.\\frac{d\\mathbf{w}\_{t}(G)}{dt}=1. |  |
| --- | --- | --- |

Then 𝐰1​(G)≤1\\mathbf{w}\_{1}(G)\\leq 1 and hence there is a probability distribution ν\\nu on ℐ⁡(G)\\mathcal{I}(G) with ν⁡(I)≥w1I\\nu(I)\\geq w\_{1}^{I}. To complete the proof is equivalent to showing that the marginals ν⁡(v)\\nu(v) are at least qvq\_{v}, which is implied by the fact Tu≤1T\_{u}\\leq 1 for all uu that we establish below.

For all t∈\[0,T)t\\in\[0,T), the local occupancy property in the induced subgraph G⁡\[Ut\]G\[U\_{t}\] of GG gives for all u∈Utu\\in U\_{t} that

|  | βu​d​𝐰t​(u)d​t\+γu​∑v∈N⁡(u)∩Utd​𝐰t​(v)d​t≥1.\\beta\_{u}\\frac{d\\mathbf{w}\_{t}(u)}{dt}+\\gamma\_{u}\\sum\_{v\\in N(u)\\cap U\_{t}}\\frac{d\\mathbf{w}\_{t}(v)}{dt}\\geq 1\. |  |
| --- | --- | --- |

Fixing u∈Vu\\in V and integrating the above inequality over t∈\[0,Tu)t\\in\[0,T\_{u}) we have

(15) |  | βu​qu\+γu​∑v∈N⁡(u)qv≥βu​qu\+γu​∑v∈N⁡(u)𝐰min⁡{Tu,Tv}​(v)≥Tu.\\beta\_{u}q\_{u}+\\gamma\_{u}\\sum\_{v\\in N(u)}q\_{v}\\geq\\beta\_{u}q\_{u}+\\gamma\_{u}\\sum\_{v\\in N(u)}\\mathbf{w}\_{\\min\\{T\_{u},T\_{v}\\}}(v)\\geq T\_{u}. |

Hence it suffices to have for each uu that

|  | βu​qu\+γu​∑v∈N⁡(u)qv≤1.\\beta\_{u}q\_{u}+\\gamma\_{u}\\sum\_{v\\in N(u)}q\_{v}\\leq 1\. |  |
| --- | --- | --- |

This is the condition (B\+Γ​A)​𝐪≤𝟏(B+\\Gamma A)\\mathbf{q}\\leq\\bm{1} from the statement of the theorem. ∎

There may be substantial slack in the final inequality in ([15](#S5.E15 "Equation 15 ‣ Proof of . ‣ 5. Fractional coloring ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")) in cases where neighbors vv of uu have Tv\<TuT\_{v}\<T\_{u}. It appears hard to avoid this loss with these methods, and this lends credence to the idea that local occupancy performs better when we have homogeneous behavior, e.g. of marginals.

Note that a previous result deriving fractional colorings from local occupancy \[[9](#bib.bib9), Lem. 3\] handles a case of uniform demands 𝐪=q​𝟏\\mathbf{q}=q\\bm{1} where q=1/maxu∈V⁡(G)⁡{βu\+γu​du}q=1/\\max\_{u\\in V(G)}\\{\\beta\_{u}+\\gamma\_{u}d\_{u}\\}, but gives an additional guarantee that is equivalent (in our setup) to the statement that Tu≤(βu\+du​γu)​q≤1T\_{u}\\leq(\\beta\_{u}+d\_{u}\\gamma\_{u})q\\leq 1. Since our proof is a generalization of those techniques, one can easily guarantee that property here—see ([15](#S5.E15 "Equation 15 ‣ Proof of . ‣ 5. Fractional coloring ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")). We prefer to emphasize the setting of local demands, however.

## 6\. Limitations of local occupancy

One cannot rely on the local occupancy LP ([2](#S1.E2 "Equation 2 ‣ 1.1. Techniques ‣ 1. Introduction ‣ Degree-sequence bounds for independent sets via multivariate local occupancy")) alone for arbitrarily large fugacities. The smallest graph which is not a union of complete graphs is G=K1,2G=K\_{1,2}, and this already provides a counterexample. For 𝝀=(7/5,7/5,7/5)\\bm{\\lambda}=(7/5,7/5,7/5) and the local occupancy parameters from [Proposition 5](#Thmtheorem5 "Proposition 5. ‣ 2. A spectral understanding of multivariate local occupancy ‣ Degree-sequence bounds for independent sets via multivariate local occupancy"), it is easy to check that when the vertex of degree 22 is first in the indexing order, 𝐱=(1,0,0)𝖳\\mathbf{x}=(1,0,0)^{\\mathsf{T}} is feasible in the LP built from K1,2K\_{1,2} (in fact, it is optimal). At this 𝐱\\mathbf{x} the objective value is 11, but the function we hope to show is a lower bound on the expected size of an independent set evaluates to 497/494\>1497/494\>1. Overcoming this loss in the LP relaxation in the case of heterogeneous degrees and large fugacities is a problem for future work.

## References

- \[1\] N. Alon. Independence numbers of locally sparse graphs and a Ramsey type problem. Random Structures & Algorithms, 9(3):271–278, 1996\. [doi:10.1002/(SICI)1098-2418(199610)9:3\<271::AID-RSA1\>3\.0.CO;2-U](https://dx.doi.org/10.1002/\(SICI\)1098-2418\(199610\)9:3<271::AID-RSA1>3.0.CO;2-U).

- \[2\] N. Alon and J. H. Spencer. The Probabilistic Method. Wiley Publishing, 4th edition, 2016\.

- \[3\] M. Borbényi and P. Csikvari. Matchings in regular graphs: minimizing the partition function. Transactions on Combinatorics, 10(2):73–95, 2021\. [doi:10.22108/toc.2020.123763.1742](https://dx.doi.org/10.22108/toc.2020.123763.1742).

- \[4\] D. Bradač, J. Fox, R. Steiner, B. Sudakov, and S. Zhang. Coloring small locally sparse degenerate graphs and related problems, 2026, [arXiv:2601.15245](https://arxiv.org/abs/2601.15245). [doi:10.48550/arXiv.2601.15245](https://dx.doi.org/10.48550/arXiv.2601.15245).

- \[5\] P. Buys, J. van den Heuvel, and R. J. Kang. Triangle-free graphs with the fewest independent sets, 2025, [arXiv:2503.10002](https://arxiv.org/abs/2503.10002). [doi:10.48550/arXiv.2503.10002](https://dx.doi.org/10.48550/arXiv.2503.10002).

- \[6\] Y. Caro. New results on the independence number. Tech Report, Tel Aviv University, 1979\.

- \[7\] F. Chung. Spectral Graph Theory, volume 92 of CBMS Regional Conference Series in Mathematics. American Mathematical Society, 1996\. [doi:10.1090/cbms/092](https://dx.doi.org/10.1090/cbms/092).

- \[8\] R. M. Corless, G. H. Gonnet, D. E. G. Hare, D. J. Jeffrey, and D. E. Knuth. On the Lambert WW function. Advances in Computational Mathematics, 5(1):329–359, 1996\. [doi:10.1007/BF02124750](https://dx.doi.org/10.1007/BF02124750).

- \[9\] E. Davies, R. de Joannis de Verclos, R. J. Kang, and F. Pirot. Coloring triangle-free graphs with local list sizes. Random Structures & Algorithms, 57(3):730–744, 2020\. [doi:10.1002/rsa.20945](https://dx.doi.org/10.1002/rsa.20945).

- \[10\] E. Davies, R. de Joannis de Verclos, R. J. Kang, and F. Pirot. Occupancy fraction, fractional colouring, and triangle fraction. Journal of Graph Theory, 97(4):557–568, 2021\. [doi:10.1002/jgt.22671](https://dx.doi.org/10.1002/jgt.22671).

- \[11\] E. Davies, M. Jenssen, and W. Perkins. A proof of the upper matching conjecture for large graphs. Journal of Combinatorial Theory, Series B, 151:393–416, 2021\. [doi:10.1016/j.jctb.2021.07.005](https://dx.doi.org/10.1016/j.jctb.2021.07.005).

- \[12\] E. Davies, M. Jenssen, W. Perkins, and B. Roberts. On the average size of independent sets in triangle-free graphs. Proceedings of the American Mathematical Society, 146(1):111–124, 2017\. [doi:10.1090/proc/13728](https://dx.doi.org/10.1090/proc/13728).

- \[13\] E. Davies and R. J. Kang. The hard-core model in graph theory, 2025, [arXiv:2501.03379](https://arxiv.org/abs/2501.03379). [doi:10.48550/arXiv.2501.03379](https://dx.doi.org/10.48550/arXiv.2501.03379).

- \[14\] E. Davies, R. J. Kang, F. Pirot, and J.-S. Sereni. An algorithmic framework for colouring locally sparse graphs, 2020, [arXiv:2004.07151](https://arxiv.org/abs/2004.07151). url:[http://arxiv.org/abs/2004.07151](http://arxiv.org/abs/2004.07151).

- \[15\] E. Davies, R. J. Kang, F. Pirot, and J.-S. Sereni. Graph structure via local occupancy, 2020, [arXiv:2003.14361](https://arxiv.org/abs/2003.14361). [doi:10.48550/arXiv.2003.14361](https://dx.doi.org/10.48550/arXiv.2003.14361).

- \[16\] E. Davies and O. LeBlanc. On the occupancy fraction of the antiferromagnetic Ising model, 2024, [arXiv:2412.18070](https://arxiv.org/abs/2412.18070). [doi:10.48550/arXiv.2412.18070](https://dx.doi.org/10.48550/arXiv.2412.18070).

- \[17\] E. Davies and W. Perkins. Approximately counting independent sets of a given size in bounded-degree graphs. SIAM Journal on Computing, 52(2):618–640, 2023\. [doi:10.1137/21M1466220](https://dx.doi.org/10.1137/21M1466220).

- \[18\] E. Davies, J. S. Sandhu, and B. Tan. On expectations and variances in the hard-core model on bounded degree graphs, 2025, [arXiv:2505.13396](https://arxiv.org/abs/2505.13396). [doi:10.48550/arXiv.2505.13396](https://dx.doi.org/10.48550/arXiv.2505.13396).

- \[19\] R. A. Horn and C. R. Johnson. Matrix Analysis. Cambridge University Press, 1 edition, 1985\. [doi:10.1017/CBO9780511810817](https://dx.doi.org/10.1017/CBO9780511810817).

- \[20\] M. Jenssen. The cluster expansion in combinatorics. In F. Fischer and R. Johnson, editors, Surveys in Combinatorics 2024, London Mathematical Society Lecture Note Series, pages 55–88. Cambridge University Press, Cambridge, 2024\. [doi:10.1017/9781009490559.004](https://dx.doi.org/10.1017/9781009490559.004).

- \[21\] T. Kelly and L. Postle. Fractional coloring with local demands and applications to degree-sequence bounds on the independence number. Journal of Combinatorial Theory, Series B, 169:298–337, 2024\. [doi:10.1016/j.jctb.2024.07.002](https://dx.doi.org/10.1016/j.jctb.2024.07.002).

- \[22\] J. Lee and J. Seo. Lower bounds for multivariate independence polynomials and their generalisations, 2026, [arXiv:2602.02450](https://arxiv.org/abs/2602.02450). [doi:10.48550/arXiv.2602.02450](https://dx.doi.org/10.48550/arXiv.2602.02450).

- \[23\] K. Liu, S. Mohanty, P. Raghavendra, A. Rajaraman, and D. X. Wu. Locally stationary distributions: A framework for analyzing slow-mixing Markov chains. In 2024 IEEE 65th Annual Symposium on Foundations of Computer Science (FOCS), pages 203–215, 2024\. [doi:10.1109/FOCS61266.2024.00022](https://dx.doi.org/10.1109/FOCS61266.2024.00022).

- \[24\] A. Martinsson and R. Steiner. Random independent sets in triangle-free graphs. Forum of Mathematics, Sigma, 13:e156, 2025\. [doi:10.1017/fms.2025.10112](https://dx.doi.org/10.1017/fms.2025.10112).

- \[25\] M. Molloy and B. Reed. Graph Colouring and the Probabilistic Method. Algorithms and Combinatorics. Springer-Verlag, Berlin Heidelberg, 2002\. [doi:10.1007/978-3-642-04016-0](https://dx.doi.org/10.1007/978-3-642-04016-0).

- \[26\] G. Perarnau and W. Perkins. Counting independent sets in cubic graphs of given girth. Journal of Combinatorial Theory, Series B, 133:211–242, 2018\. [doi:10.1016/j.jctb.2018.04.009](https://dx.doi.org/10.1016/j.jctb.2018.04.009).

- \[27\] A. Sah, M. Sawhney, D. Stoner, and Y. Zhao. The number of independent sets in an irregular graph. Journal of Combinatorial Theory, Series B, 138:172–195, 2019\. [doi:10.1016/j.jctb.2019.01.007](https://dx.doi.org/10.1016/j.jctb.2019.01.007).

- \[28\] A. Schrijver. Combinatorial optimization: polyhedra and efficiency. Number 24 in Algorithms and combinatorics. Springer, Berlin ; New York, 2003\.

- \[29\] A. D. Scott and A. D. Sokal. The repulsive lattice gas, the independent-set polynomial, and the Lovász local lemma. Journal of Statistical Physics, 118(5-6):1151–1261, 2005, [arXiv:cond-mat/0309352](https://arxiv.org/abs/cond-mat/0309352). [doi:10.1007/s10955-004-2055-4](https://dx.doi.org/10.1007/s10955-004-2055-4).

- \[30\] J. Seo. A lower bound on occupancy fractions, 2026\. url:[https://jaehyeonseo.com/assets/files/a-lower-bound-on-occupancy-fractions.pdf](https://jaehyeonseo.com/assets/files/a-lower-bound-on-occupancy-fractions.pdf).

- \[31\] J. B. Shearer. A note on the independence number of triangle-free graphs. Discrete Mathematics, 46(1):83–87, 1983\. [doi:10.1016/0012-365X(83)90273-X](https://dx.doi.org/10.1016/0012-365X\(83\)90273-X).

- \[32\] J. B. Shearer. On a problem of spencer. Combinatorica, 5(3):241–245, 1985\. [doi:10.1007/BF02579368](https://dx.doi.org/10.1007/BF02579368).

- \[33\] J. B. Shearer. A note on the independence number of triangle-free graphs, II. Journal of Combinatorial Theory, Series B, 53(2):300–307, 1991\. [doi:10.1016/0095-8956(91)90080-4](https://dx.doi.org/10.1016/0095-8956\(91\)90080-4).

- \[34\] J. B. Shearer. On the independence number of sparse graphs. Random Structures & Algorithms, 7(3):269–271, 1995\. [doi:10.1002/rsa.3240070305](https://dx.doi.org/10.1002/rsa.3240070305).

- \[35\] V. Wei. A lower bound on the stability number of a simple graph. Technical Memorandum, Bell Laboratories, Bell Laboratories Technical Memorandum Murray Hill, NJ, USA, 1981\.

Experimental support, please [view the build logs](./2605.05149v1/__stdout.txt) for errors. Generated by [ L A T E xml ![[LOGO\]](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAAsAAAAOCAYAAAD5YeaVAAAAAXNSR0IArs4c6QAAAAZiS0dEAP8A/wD/oL2nkwAAAAlwSFlzAAALEwAACxMBAJqcGAAAAAd0SU1FB9wKExQZLWTEaOUAAAAddEVYdENvbW1lbnQAQ3JlYXRlZCB3aXRoIFRoZSBHSU1Q72QlbgAAAdpJREFUKM9tkL+L2nAARz9fPZNCKFapUn8kyI0e4iRHSR1Kb8ng0lJw6FYHFwv2LwhOpcWxTjeUunYqOmqd6hEoRDhtDWdA8ApRYsSUCDHNt5ul13vz4w0vWCgUnnEc975arX6ORqN3VqtVZbfbTQC4uEHANM3jSqXymFI6yWazP2KxWAXAL9zCUa1Wy2tXVxheKA9YNoR8Pt+aTqe4FVVVvz05O6MBhqUIBGk8Hn8HAOVy+T+XLJfLS4ZhTiRJgqIoVBRFIoric47jPnmeB1mW/9rr9ZpSSn3Lsmir1fJZlqWlUonKsvwWwD8ymc/nXwVBeLjf7xEKhdBut9Hr9WgmkyGEkJwsy5eHG5vN5g0AKIoCAEgkEkin0wQAfN9/cXPdheu6P33fBwB4ngcAcByHJpPJl+fn54mD3Gg0NrquXxeLRQAAwzAYj8cwTZPwPH9/sVg8PXweDAauqqr2cDjEer1GJBLBZDJBs9mE4zjwfZ85lAGg2+06hmGgXq+j3+/DsixYlgVN03a9Xu8jgCNCyIegIAgx13Vfd7vdu+FweG8YRkjXdWy329+dTgeSJD3ieZ7RNO0VAXAPwDEAO5VKndi2fWrb9jWl9Esul6PZbDY9Go1OZ7PZ9z/lyuD3OozU2wAAAABJRU5ErkJggg==)](https://math.nist.gov/~BMiller/LaTeXML/) .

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