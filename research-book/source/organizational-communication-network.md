# Chapter 14. Departmental Mixing and Label-Blind Spectral Community Analysis

## Abstract

A directed email network of 1,005 anonymous nodes and 24,929 interpersonal edges exhibits 34.7% within-department links versus 4.8% under a degree-conditioned reference. A normalized spectral partition of the largest weak component achieves adjusted Rand index 0.415 against departments. Permutation and projection diagnostics investigate structural sensitivity; static adjacency cannot establish temporal behavior, relationships or causal effects.

## Research questions

How strongly are internal directed email connections organized by department relative to structural references? How well does a department-membership-blind spectral representation recover the recorded departments?

## Data and study scope

The SNAP Email-Eu-core network [1] contains 1,005 anonymized nodes, 25,571 directed edges (642 self-loops) and 42 departments. The observed edge signifies at least one email, not a message count. Use the full interpersonal network for mixing and its largest weak component for spectral fitting; no messages or individual profiles are published.

## Modeling and identification assumptions

- Node and edge identities, directed tie interpretation and departmental labels are accurately represented by the dataset.
- Degree-conditioned reference preserves departmental edge marginals; label permutation fixes graph and department sizes but not department degree profiles.
- Spectral analysis uses symmetrization and the known department count; zero-degree nodes are excluded by fitting largest weakly connected component.
- The static institution is the unit of evidence, not an independent sample of networks; department is not necessarily a social community.

## Mathematical formulation and model development

### Graph and null reference

Represent the SNAP email network by directed adjacency $A\in\{0,1\}^{n\times n}$, where $A_{ij}=1$ when the data record an edge from person $i$ to person $j$. Remove the 642 self-edges for interpersonal analysis, leaving $n=1{,}005$, $m=\sum_{ij}A_{ij}=24{,}929$. Let $g_i$ be the observed department and $d_i^{out}=\sum_j A_{ij}$, $d_i^{in}=\sum_j A_{ji}$.

The observed within-department edge fraction and directed degree-conditioned reference are

$$p_{obs}=\frac1m\sum_{ij}A_{ij}\mathbf1\{g_i=g_j\},$$

$$p_{deg}=\sum_c\frac{\sum_{i:g_i=c}d_i^{out}}m\,
\frac{\sum_{j:g_j=c}d_j^{in}}m.$$

Directed modularity for the given departmental partition is

$$Q=p_{obs}-p_{deg}=\frac1m\sum_{ij}\left(A_{ij}-\frac{d_i^{out}d_j^{in}}m\right)\mathbf1\{g_i=g_j\}.$$

Separately, 999 label shuffles over the fixed graph preserve department sizes but not degree profiles. The upper-tail reference proportion is $(1+\#\{p_{shuffle}\ge p_{obs}\})/1000$. These two reference constructions represent different null ideas and must not be conflated.

### Label-blind spectral model

For the largest weakly connected component (986 nodes), construct symmetric weighted adjacency $W=A+A^T$ on that component; reciprocal directed connections receive double weight. Define $D=\operatorname{diag}(W\mathbf1)$ and normalized adjacency

$$M=D^{-1/2}WD^{-1/2}.$$

Extract the 42 largest-algebraic eigenvectors of $M$ (equivalent to the 42 smallest eigenvectors of $I-M$), forming $U\in\mathbb R^{986\times42}$. Normalize each row $z_i=U_{i:}/\|U_{i:}\|_2$ and apply k-means with 42 centers:

$$\min_{c,\mu}\sum_i\|z_i-\mu_{c_i}\|_2^2.$$

The implementation uses a sparse eigensolver, 12 k-means++ restarts and 100 iteration limit, selecting the lowest embedding reconstruction loss without accessing department assignments. Department count fixes 42 clusters; department membership itself is withheld until evaluation. A binary symmetrization sensitivity check uses $W_{ij}=\mathbf1\{A_{ij}+A_{ji}>0\}$ and the same spectral pipeline.

### Agreement and scope

Observed department labels serve only as an external comparison of the spectral partition on the same graph, not as training targets. For partition contingency counts $n_{ab}$, let $A_p=\sum_{ab}{n_{ab}\choose2}$, $B_p=\sum_a{n_{a:}\choose2}$, $C_p=\sum_b{n_{:b}\choose2}$ and $N_p={n\choose2}$.

$$ARI=\frac{A_p-B_pC_p/N_p}{(B_p+C_p)/2-B_pC_p/N_p}.$$

For joint cell proportions $p_{ab}$ and marginals $p_a,p_b$, normalized mutual information is

$$NMI=\frac{2\sum_{a,b:p_{ab}>0}p_{ab}\log[p_{ab}/(p_ap_b)]}{H(p_a)+H(p_b)},\quad
H(p)=-\sum_j p_j\log p_j.$$

Within-department links are 34.7% versus degree-conditioned 4.8%; $Q=0.299$. Spectral ARI 0.415 and NMI 0.699 indicate partial correspondence; binary-projection ARI 0.417 checks sensitivity to edge weighting. This is a structural benchmark on one static graph, not out-of-sample person prediction. It cannot identify friendship, communication volume, causal departmental effects or employee performance.

## Theoretical justification and convergence

The normalized adjacency $M=D^{-1/2}WD^{-1/2}$ is symmetric, so it admits an orthonormal real eigensystem. Rayleigh–Ritz maximization of $\operatorname{tr}(U^TMU)$ subject to $U^TU=I$ selects the leading eigenvector subspace, motivating the spectral relaxation [2]. Directed modularity is separately a comparison of observed and degree-conditioned edge mass [3], not the spectral objective. Row normalization and k-means then discretize the relaxed embedding; alternating center and membership steps are non-increasing in reconstruction loss and reach a local solution, not a guaranteed global graph partition. Sparse eigensolver tolerance 1e-10 and successful local execution are evidence of computation; eigenvalue residuals and global-optimum proof were not reported.

## Results and diagnostic tests

Remove 642 self-messages; largest weak component contains 986 nodes (19 excluded). Directed reciprocity 71.1%; observed within-department share 34.68%, degree reference 4.77%, modularity 0.299. Size-preserving label-shuffle mean 4.67% with empirical 95% reference 4.16–5.25% and upper-tail proportion 0.001. The permutation samples a structural reference and is not a population-generalizable p-value.

![Observed study results and evaluation evidence. Original aggregate figure from the portfolio analysis.](/assets/organizational-communication-network/department_mixing.png)

## Sensitivity analysis

Across 12 prespecified spectral k-means starts, ARI 0.394–0.436; select minimum reconstruction loss, not maximum label agreement. Selected weighted projection ARI 0.415, NMI 0.699; binary-projection ARI 0.417 and NMI 0.694. K=42 is fixed from departmental count rather than estimated. No temporal alternative, external network or department-count sensitivity was evaluated. Local reproduction matched; official hosted reproduction remains unconfirmed.

## Discussion and conclusion

The network displays strong department-associated mixing relative to these references and partial structural correspondence. No personal relationship, employee performance or causal departmental interpretation is supported.

## References

1. SNAP. Email-Eu-core network [Dataset]. [Source](https://snap.stanford.edu/data/email-Eu-core.html)
2. von Luxburg, U. (2007). A tutorial on spectral clustering. Statistics and Computing. [Source](https://arxiv.org/abs/0711.0189)
3. Leicht, E. A., & Newman, M. E. J. (2008). Community structure in directed networks. Physical Review Letters, 100, 118703. [Source](https://doi.org/10.1103/PhysRevLett.100.118703)

**Numerical evidence:** [Portfolio case study](https://dela-ek.github.io/projects/organizational-communication-network.html) with public aggregate results, source-data links and scope. The implementation itself remains in the private source repository.
