# Mathematics, Statistics & Optimization (`219` constraints)

> Counterexamples, paradoxes, false-proof obstructions & numerical traps  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (196)

### `MATH-001` — algebra_exponents (`PRIMARY`)
- **DON'T:** NEVER apply the exponent law a^(bc) = (a^b)^c to negative bases using fractional factors with even denominators (e.g., rewriting (-1)^(2 * 1/2) as ((-1)^2)^(1/2)).
- **WHEN:** When manipulating real rational exponents with base a <= 0.
- **WHY:** In real arithmetic, either a^x is restricted strictly to a > 0, or a^(p/q) is restricted to a != 0 and rationals having an odd-denominator representation. Splitting 1 = 2 * (1/2) and regrouping squaring inside an even root turns -1 into ((-1)^2)^(1/2) = sqrt(1) = 1, destroying sign and yielding -1 = 1.
- **PROOF:** The chain -1 = (-1)^1 = (-1)^(2/2) = (-1)^(2 * 1/2) = ((-1)^2)^(1/2) = 1^(1/2) = 1 fails when regrouping (-1)^(2 * 1/2) into ((-1)^2)^(1/2) across a negative base. ([source](https://math.stackexchange.com/a/1628806))

### `MATH-002` — algebra_exponents (`PRIMARY`)
- **DON'T:** DO NOT evaluate a^(p/q) as (root_q(a))^p or root_q(a^p) directly from an unreduced even-denominator fraction when a < 0 (e.g., writing a^(6/10) = (root_10(a))^6 or root_10(a^6)).
- **WHEN:** When working under the real-exponent convention that permits a != 0 for rational exponents p/q possessing an odd-denominator equivalent representation.
- **WHY:** Although a^(6/10) is well-defined via its odd-denominator equivalent a^(3/5) = (root_5(a))^3, its unreduced even-denominator form makes root_10(a) undefined in the reals for a < 0 and makes root_10(a^6) erase the negative sign of a.
- **PROOF:** Under the odd-denominator convention, a^(3/5) = (root_5(a))^3 = a^(9/15) is valid, whereas writing a^(6/10) = (root_10(a))^6 or root_10(a^6) is invalid; one must first select an equivalent fraction with an odd denominator. ([source](https://math.stackexchange.com/a/1628806))

### `MATH-003` — Algebraic Geometry / Scheme Morphisms (`PRIMARY`)
- **DON'T:** DO NOT assume a formally unramified, flat, finite-type morphism of schemes is étale or open without finite presentation.
- **WHEN:** Closed immersions Spec(A/I) -> Spec(A) over a non-Noetherian ring A (such as \prod_{n=1}^\infty \mathbb{F}_2) cut out by a non-finitely-generated ideal I.
- **WHY:** Closed immersions are always formally unramified and of finite type, and over a ring whose local rings are fields every module is flat; however, étale morphisms require local finite presentation (which fails because I is not finitely generated), and without Noetherianity or finite presentation a flat finite-type morphism need not be open.
- **PROOF:** For A = \prod_{n=1}^\infty \mathbb{F}_2 and any ideal I that is not finitely generated, Spec(A/I) -> Spec(A) is formally unramified, finite type, and flat, yet neither étale nor open. ([source](https://mathoverflow.net/a/29046))

### `MATH-004` — Algebraic Geometry / Scheme Theory (`PRIMARY`)
- **DON'T:** DO NOT assume the connected components of an affine scheme Spec(A) are open subsets.
- **WHEN:** Non-Noetherian rings A (such as infinite direct products of fields) whose Zariski spectrum Spec(A) contains infinitely many open points.
- **WHY:** When Spec(A) has infinitely many open points, any connected component lying outside their union (a single point) cannot be open because every Zariski-open neighborhood of it intersects infinitely many of those open points.
- **PROOF:** For A = \prod_{n=1}^\infty \mathbb{F}_2, X = Spec(A) has infinitely many open points and consequently has non-open connected components. ([source](https://mathoverflow.net/a/29046))

### `MATH-006` — causal_inference_survival_analysis (`PRIMARY`)
- **DON'T:** Do NOT treat a post-treatment continuous mark variable as defined or meaningful on censored observations when identifying mark-specific causal effects on failure time.
- **WHEN:** Estimating or testing mark-specific treatment effects on failure time in censored survival data with a post-treatment continuous mark variable.
- **WHY:** Because the mark is generated after treatment and is undefined/not meaningful whenever the failure time is censored, including or conditioning on censored marks corrupts causal identification of the mark-specific treatment effect.
- **PROOF:** arXiv paper 'Causal inference for censored data with continuous marks' (arXiv:2601.01854v2) shows in potential-outcomes survival modeling and Antibody Mediated Prevention trial evaluations that marks observed post-treatment carry no valid meaning when failure time is censored, requiring explicit potential-outcomes identifying conditions. ([source](http://arxiv.org/abs/2601.01854v2))

### `MATH-007` — Commutative Algebra (`PRIMARY`)
- **DON'T:** DO NOT assume a Noetherian integral domain must have finite Krull dimension.
- **WHEN:** Domains formed by localizing an infinite-variable polynomial ring k[x_1, x_2, ...] at disjoint blocks of prime ideals of strictly increasing length 1, 2, 3, ...
- **WHY:** The Noetherian condition requires every ascending chain of ideals to terminate individually, not that prime chains across distinct maximal ideals share a finite uniform upper bound on length; disjoint variable blocks create prime chains of unbounded finite height simultaneously.
- **PROOF:** Nagata's counterexample localizes k[x_1, x_2, ...] at the prime ideals (x_1), (x_2, x_3), (x_4, x_5, x_6), ..., producing a Noetherian domain of infinite Krull dimension. ([source](https://mathoverflow.net/a/29076))

### `MATH-008` — Commutative Algebra / Scheme Theory (`PRIMARY`)
- **DON'T:** DO NOT infer that a ring A (or scheme Spec(A)) is Noetherian merely because all of its local rings are Noetherian.
- **WHEN:** Non-Noetherian rings where idempotence (a^2 = a for all a in A) forces every localization at a prime ideal to collapse to a field.
- **WHY:** Noetherianity is not a stalk-local property without global finite generation of ideals: when a^2 = a globally, every local ring is a field (\mathbb{F}_2, trivially Noetherian), while global ideals in the infinite product fail to be finitely generated.
- **PROOF:** In A = \prod_{n=1}^\infty \mathbb{F}_2, every element satisfies a^2 = a so all local rings on Spec(A) are \mathbb{F}_2 (hence Noetherian), even though A itself is not Noetherian. ([source](https://mathoverflow.net/a/29046))

### `MATH-009` — complex_differential_equations (`PRIMARY`)
- **DON'T:** DO NOT assume a Fuchsian differential system w' = (sum_{j=1}^m A_j / (z - a_j)) w exists on the Riemann sphere for arbitrary prescribed singularities a_j and monodromy matrices of rank n >= 3 when none of the monodromy matrices is diagonalizable.
- **WHEN:** Solving Hilbert's 21st (Riemann-Hilbert) problem on the Riemann sphere for rank n >= 3 and m >= 4 singularities under non-generic monodromy representations where no monodromy matrix is diagonalizable.
- **WHY:** Higher-rank Fuchsian realization theorems rely on mild conditions such as at least one monodromy matrix being diagonalizable; inside the high-codimension locus where every monodromy matrix fails diagonalizability, those realization mechanisms break down and no Fuchsian system with constant A_j need exist.
- **PROOF:** Andrei Bolibrukh (1989) constructed a 3 x 3 Fuchsian-system counterexample with m = 4 singularities on the complex projective line, and counterexamples exist for every rank n >= 3. ([source](https://mathoverflow.net/a/368613))

### `MATH-010` — computational_complexity_lower_bounds (`PRIMARY`)
- **DON'T:** Do not treat full characterization of truthful mechanisms as a mandatory prerequisite before proving computational impossibility results in algorithmic mechanism design.
- **WHEN:** Proving query or polynomial-time lower bounds for truthful randomized or truthful-in-expectation mechanisms where characterization is intractable.
- **WHY:** Characterization of truthful mechanisms (especially truthful-in-expectation) is notoriously intractable and historically blocked impossibility proofs; direct hardness eliminates that bottleneck.
- **PROOF:** arXiv:1011.1830v1 ("An Impossibility Result for Truthful Combinatorial Auctions with Submodular Valuations") introduces a direct-hardness method that completely bypasses the characterization step, yielding the first lower bounds on polynomial-time truthful-in-expectation mechanisms. ([source](http://arxiv.org/abs/1011.1830v1))

### `MATH-013` — convex_quantum_optimization (`PRIMARY`)
- **DON'T:** Do NOT assume that applying the sign function to the error matrix uniquely determines a dual certificate for every optimal solution in trace-distance-based optimal quantum state transformation.
- **WHEN:** Constructing or checking dual optimality certificates in convex quantum channel optimization for trace-distance-based optimal state transformation, even in 2-dimensional Hilbert spaces.
- **WHY:** The conjectured unique correspondence between optimal solutions and the sign function of the error matrix fails mathematically as early as dimension 2, so assuming uniqueness can reject valid optima or misverify duality.
- **PROOF:** arXiv:2512.22863v3 ("A Counterexample to the Optimality Conjecture in Convex Quantum Channel Optimization") constructs an explicit counterexample in a 2-dimensional Hilbert space that disproves the Coutts et al. (Quantum 5, 448, 2021) dual-certificate optimality conjecture. ([source](http://arxiv.org/abs/2512.22863v3))

### `MATH-018` — Differential Topology / Lie Groups (`PRIMARY`)
- **DON'T:** DO NOT assume every connected closed smooth manifold is a homogeneous space G/H of a Lie group.
- **WHEN:** Smooth connected manifolds M (especially non-simply-connected manifolds) whose homotopy group \pi_n(M) is not finitely generated for some n >= 2.
- **WHY:** For any Lie group G, \pi_n(G) is finitely generated for all n >= 1 (and \pi_2(G) is trivial), which forces \pi_2(G/H) to embed into \pi_1(H) (isomorphic to \pi_1 of a maximal compact subgroup of the identity component of H) and forces \pi_n(G/H) to be finitely generated for all n >= 2. Any manifold with infinitely generated \pi_n (n >= 2) violates this obstruction and cannot be G/H.
- **PROOF:** The connected sum of two copies of S^1 x S^2 retracts onto a punctured S^1 x S^2 (homotopy equivalent to S^1 \vee S^2), whose universal cover is homotopy equivalent to an infinite wedge of S^2 spheres, giving an infinitely generated \pi_2. ([source](https://mathoverflow.net/a/89352))

### `MATH-019` — differential_equations (`PRIMARY`)
- **DON'T:** DO NOT extrapolate a theorem proved for a dense G_delta (generic) or probability-1 set, or verified in dimension n = 2, to all instances when its proof relies on conditions that fail on a large-codimension subset.
- **WHEN:** Assessing global validity of conjectures in dimension n >= 3 whose positive proofs require mild regularity/diagonalizability conditions holding generically (dense G_delta or probability 1) or unconditionally in n = 2.
- **WHY:** Sufficiency conditions that hold on an open dense or probability-1 locus can fail simultaneously on a nonempty large-codimension stratum in higher dimensions (n >= 3), allowing genuine counterexamples that are invisible to generic-case and n = 2 analyses.
- **PROOF:** Josip Plemelj (1908) proved the Riemann-Hilbert problem for generic monodromy and it holds for n = 2, yet Andrei Bolibrukh (1989) constructed a 3 x 3 counterexample with m = 4 singularities, with counterexamples existing for every n >= 3. ([source](https://mathoverflow.net/a/368613))

### `MATH-020` — differential_geometry (`PRIMARY`)
- **DON'T:** DO NOT treat a simply connected smooth n-manifold M^n as a Lie group homogeneous space or biquotient if chi(M^n) < 0 or the sum of its Betti numbers exceeds 2^n.
- **WHEN:** Evaluating simply connected smooth n-manifolds M^n (such as multi-summand connected sums of CP^2, S^2 x S^2, or S^3 x S^3) for transitive Lie group actions.
- **WHY:** Every connected Lie group is rationally homotopy equivalent to a product of odd-dimensional spheres, so the long exact homotopy sequence forces any simply connected homogeneous space or biquotient to be rationally elliptic (finite-dimensional total rational homotopy), which requires nonnegative Euler characteristic and total Betti-number sum <= 2^n.
- **PROOF:** Connected sums of more than two CP^2 or S^2 x S^2 factors, or several S^3 x S^3 factors, violate rational ellipticity (chi < 0 or sum of Betti numbers > 2^n) and cannot be homogeneous spaces or biquotients. ([source](https://mathoverflow.net/a/89359))

### `MATH-021` — differential_topology (`PRIMARY`)
- **DON'T:** DO NOT attempt to construct a nontrivial or transitive compact Lie group action on a compact smooth spin manifold of dimension 4k whose A-hat-genus is nonzero.
- **WHEN:** Analyzing compact smooth spin manifolds of dimension 4k (such as certain 4-manifolds) with A-hat(M) != 0 for compact Lie group symmetries or homogeneous space structures.
- **WHY:** Applying the Atiyah-Bott Lefschetz fixed-point theorem to spin 4k-manifolds shows that a nonzero A-hat-genus topologically obstructs every nontrivial compact Lie group action, forcing any compact Lie symmetry to be trivial and ruling out homogeneous realizations.
- **PROOF:** Atiyah and Hirzebruch ("Spin Manifolds and Group Actions") proved via Atiyah and Bott's Lefschetz fixed point theorem that any compact smooth spin 4k-manifold with nonzero A-hat-genus admits no nontrivial compact Lie group action, let alone a transitive one. ([source](https://mathoverflow.net/a/89358))

### `MATH-023` — epistemic_logic (`PRIMARY`)
- **DON'T:** DO NOT formulate the surprise exam conditions inside an Aumann partition knowledge model expecting a consistent state space.
- **WHEN:** When representing knowledge via a partition Pi over finite exam dates Omega = {1, 2, ..., T} where an agent knows event E at omega iff pi(omega) subseteq E, while requiring both (1) the student never knows the exact exam date and (2) by date t the student knows if no exam occurred on {1, ..., t-1}.
- **WHY:** By (1), some cell pi(t) is not a singleton; letting t' = max pi(t) implies t' > t. By (2) at t', {1, ..., t'-1} is a union of partition cells containing t, forcing pi(t) subseteq {1, ..., t'-1} and contradicting t' in pi(t).
- **PROOF:** If pi(t) is non-singleton with maximum element t' > t, condition (2) makes {1,...,t'-1} a union of Pi-cells containing t, forcing pi(t) subseteq {1,...,t'-1} and contradicting t' in pi(t). ([source](https://math.stackexchange.com/a/97344))

### `MATH-024` — Field Theory / Model Theory (`PRIMARY`)
- **DON'T:** DO NOT apply the Cantor-Bernstein theorem (mutual injective embeddings imply isomorphism) to algebraic structures such as fields.
- **WHEN:** Fields K of infinite transcendence degree (such as \overline{\mathbb{Q}(x_1, x_2, ...)} or \mathbb{C}) compared against their pure transcendental extensions K(t).
- **WHY:** Mutual homomorphic injections preserve cardinality without preserving algebraic invariants: K embeds into K(t) by inclusion and K(t) embeds into K by mapping t to a transcendental element (shifting generators x_i -> x_{i+1}), yet K is algebraically closed while K(t) is not, precluding any field isomorphism.
- **PROOF:** The fields K = \overline{\mathbb{Q}(x_1, x_2, ...)} (or \mathbb{C}) and K(t) embed into each other, yet they are not isomorphic. ([source](https://mathoverflow.net/a/29076))

### `MATH-025` — fluid_transport_pdes (`PRIMARY`)
- **DON'T:** Do NOT treat spherical travelling wave patch solutions of the 3D Transport-Stokes system as dynamically stable under measure perturbations or surface deformations.
- **WHEN:** Analyzing or simulating spherical travelling wave solutions or axisymmetric perturbed patches of the Transport-Stokes system in R^3.
- **WHY:** A scaling argument renders spherical travelling waves unstable among probability measures in both the Wasserstein metric and L^1 norm, and linearized contour dynamics around perturbed surfaces admits positive eigenvalues that drive exponential growth of deformations.
- **PROOF:** arXiv:2311.14555v4 ("On the instability of travelling wave solutions for the transport-Stokes equation") proves instability in the Wasserstein metric and L^1 norm via a scaling argument, finds positive eigenvalues in the linearized axisymmetric contour-dynamics system, and reproduces the instability via FreeFem FEM simulations. ([source](http://arxiv.org/abs/2311.14555v4))

### `MATH-027` — Geometric Measure Theory / Vector Calculus (`PRIMARY`)
- **DON'T:** DO NOT evaluate the boundary integral in Green's theorem via classical arc-length parameterization on a fractal boundary of infinite length.
- **WHEN:** Planar regions bounded by pathological curves of infinite length that admit polygonal approximations, such as the interior of the Koch snowflake.
- **WHY:** Infinite boundary length makes direct line integration along the boundary curve undefined; recovering a boundary side requires defining it as a limit of integrals over polygonal approximations, which succeeds only for restricted classes of vector fields rather than all C^1 fields.
- **PROOF:** Harrison and Norton (1992, The Gauss-Green theorem for fractal boundaries, Duke Math. J. 67) extend Green's theorem to fractal boundaries like the Koch snowflake only via limits of polygonal approximations for restricted vector fields. ([source](https://mathoverflow.net/a/358608))

### `MATH-029` — geometry_measure (`PRIMARY`)
- **DON'T:** NEVER assume that small local perturbations to a shape or boundary leave its 2D arc length or 3D surface area bounded or close to the original.
- **WHEN:** When modifying a curve or surface inside an arbitrarily small box of side length d, or when inferring perimeter/surface area bounds from finite enclosed area/volume (such as the Koch snowflake).
- **WHY:** Arc length in 2D and surface area in 3D are not continuous with respect to small changes in shape. Inside any box of side d intersecting a boundary, inserting a scaled copy of y = sin^2(n*pi*x) (which traverses [0,1] n times on [0,1] for arc length >= 2n) achieves arbitrarily large arc length >= l while remaining visually identical outside the box and keeping enclosed area finite.
- **PROOF:** y = sin^2(n*pi*x) on [0,1] stays inside [0,1]x[0,1] with arc length >= 2n; scaling a curve of length l/d by d fits arc length >= l inside any d-by-d box without altering the shape outside it. ([source](https://math.stackexchange.com/a/2681236))

### `MATH-030` — Group Theory (`PRIMARY`)
- **DON'T:** DO NOT infer that a group is abelian from the fact that every one of its subgroups is normal.
- **WHEN:** Non-abelian groups (specifically Hamiltonian/Dedekind 2-groups like Q_8) where every proper non-trivial subgroup either lies in the center or has index 2.
- **WHY:** Universal subgroup normality only forces conjugates of every element to remain in its generated cyclic subgroup, which holds whenever every proper non-trivial subgroup is central ({1, a^2} in Q) or has index 2 (<a>, <b>, <ab> in Q), even though generators fail to commute.
- **PROOF:** The quaternion group Q = <a, b | a^4 = 1, a^2 = b^2, ab = ba^3> is non-abelian (ab = ba^3 != ba), yet all of its subgroups are normal. ([source](https://mathoverflow.net/a/29031))

### `MATH-031` — Group Theory / Semigroup Theory (`PRIMARY`)
- **DON'T:** DO NOT assume a cancellative monoid embeds into a group once multiplication is noncommutative.
- **WHEN:** Noncommutative cancellative monoids whose defining relations entail additional equations under formal inversion that are not derivable in the monoid.
- **WHY:** Unlike the commutative case (where fraction construction always works), embedding <a, b, c, d, x, y, u, v : ax = by, cx = dy, au = bv> into a group forces cu = (cx)(y^-1 b^-1)(au) = dy y^-1 b^-1 bv = dv via inverses, an identity that cannot be derived inside the cancellative monoid itself.
- **PROOF:** Malcev's cancellative monoid <a, b, c, d, x, y, u, v : ax = by, cx = dy, au = bv> does not embed into any group. ([source](https://mathoverflow.net/a/29076))

### `MATH-032` — group_theory_cryptanalysis (`PRIMARY`)
- **DON'T:** Do NOT rely on an arbitrary or unknown sampling distribution over a finite group or subgroup to prevent an adversary from sampling a generating set.
- **WHEN:** Cryptographic hardness assumptions or homomorphic schemes whose security depends on hiding subgroup structure behind an arbitrary, unknown element-sampling distribution.
- **WHY:** Sampling elements from a finite (sub-)group with respect to an arbitrary, unknown distribution still yields generating sets with sufficient probability to satisfy the paper's quantum attack condition and break IND-CPA security.
- **PROOF:** "General Impossibility of Group Homomorphic Encryption in the Quantum World" (arXiv:1401.2417v2) proves a probability bound on sampling generating sets of finite (sub-)groups even when sampling follows an arbitrary, unknown distribution, enabling its general quantum attack. ([source](http://arxiv.org/abs/1401.2417v2))

### `MATH-036` — Homological Algebra / Module Theory (`PRIMARY`)
- **DON'T:** DO NOT assume a short exact sequence of modules or abelian groups splits merely because the first two terms are free or torsion-free.
- **WHEN:** Short exact sequences 0 -> A -> B -> C -> 0 over a non-field PID such as \mathbb{Z} where the middle term B is torsion-free and the quotient C has torsion.
- **WHY:** Splitting requires a section C -> B (equivalently B \cong A \oplus C), which cannot exist when C contains nonzero torsion (\mathbb{Z}/2\mathbb{Z}) and B is torsion-free (\mathbb{Z}), because every homomorphism from a torsion group into a torsion-free group maps every element to zero.
- **PROOF:** The short exact sequence 0 -> \mathbb{Z} -> \mathbb{Z} -> \mathbb{Z}/2\mathbb{Z} -> 0, where the first map is multiplication by 2, does not split. ([source](https://mathoverflow.net/a/29010))

### `MATH-037` — infinite_series (`PRIMARY`)
- **DON'T:** NEVER cancel or subtract a variable x representing a divergent infinite series from both sides of an algebraic equation.
- **WHEN:** When the partial sums s_n of a series diverge to infinity (e.g., x = 1 + 2 + 4 + 8 + ... with lim_{n->infty} s_n = infty), even in the extended reals.
- **WHY:** An infinite sum is the limit of its partial sums s_n. Although 2*infty = infty and infty - 1 = infty hold in the extended reals (making 2x = x - 1 read infty = infty), subtracting x from both sides yields 2*infty - infty = infty - 1 - infty, where infty - infty is undetermined rather than 0, falsely yielding x = -1.
- **PROOF:** For x = 1+2+4+..., lim_{n->infty} s_n = infty; rewriting 2x = x - 1 and subtracting x produces infty - infty, which is undetermined even in the extended reals and does not equal 0. ([source](https://math.stackexchange.com/a/37329))

### `MATH-042` — joint_risk_neutral_bounds (`PRIMARY`)
- **DON'T:** Do NOT compute bounds on crash probability and conditional/unconditional crash loss separately one factor at a time and combine them into joint crash scenarios.
- **WHEN:** Constructing feasible risk-neutral crash probability and conditional depth regions from weekly SPX put bid-ask quotes.
- **WHY:** Factor-by-factor marginal bounds combine into probability-loss pairs that no single valid risk-neutral distribution pricing all quotes inside their spreads can simultaneously realize, leaving over a third of the marginal box infeasible.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): across 2013–2023 weekly SPX cross sections, joint linear-program bounds exclude a median 36.6% of the benchmark area formed from separate probability and unconditional-loss bounds (adjusted for 0 <= L <= Kp in probability-depth coordinates). ([source](http://arxiv.org/abs/2607.25353v5))

### `MATH-043` — lie_groups (`PRIMARY`)
- **DON'T:** DO NOT assume a Lie group G acting transitively and effectively on a compact 2-surface S^2_g of genus g >= 2 can have a proper normal subgroup K that acts non-transitively.
- **WHEN:** Testing whether a compact 2-dimensional surface S^2_g (genus g >= 2) can be realized as a homogeneous space G/H under any smooth effective Lie group action (without assuming G acts by isometries).
- **WHY:** Any proper normal subgroup K of G that does not act transitively on S^2_g must have 1-dimensional orbits K/(K intersect H) = S^1, forcing the quotient G/K to also be 1-dimensional and therefore a circle, which cannot project onto a higher-genus surface S^2_g.
- **PROOF:** If G/H = S^2_g with effective G-action and proper non-transitive normal K, then K/(K intersect H) = S^1 forces G/K = S^1, which is impossible for higher-genus surfaces S^2_g (reducing G to a simple Lie group, ruled out topologically). ([source](https://mathoverflow.net/a/89359))

### `MATH-044` — linear_programming_option_bounds (`PRIMARY`)
- **DON'T:** Do NOT approximate option-implied crash bounds on an arbitrary price grid when a strict quote interior condition holds across finitely many quoted strikes and a crash threshold.
- **WHEN:** Formulating linear programs to bound portfolios of threshold digital and put options from discrete strike quotes under strict quote interior conditions.
- **WHY:** Introducing an arbitrary price grid adds discretization error and forfeits exact static super-/sub-replication certificates, whereas partitioning directly at the quoted strikes and threshold yields an exact finite linear system projection.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): proves that partitioning at the quoted strikes and threshold represents the closed joint set as the exact projection of a finite linear system with no price grid, certified by static super- and sub-replicating portfolios of cash, forward, and quoted options. ([source](http://arxiv.org/abs/2607.25353v5))

### `MATH-048` — Noncommutative Ring Theory (`PRIMARY`)
- **DON'T:** DO NOT treat the Noetherian property as left-right symmetric in noncommutative rings, or infer left-Noetherianity from right-Noetherianity.
- **WHEN:** Noncommutative matrix or subring constructions where distinct rings (such as \mathbb{Z} and \mathbb{Q}) act on the left and right of an off-diagonal entry.
- **WHY:** Right multiplication on the upper-right \mathbb{Q} entry scales by \mathbb{Q} (collapsing any nonzero entry to all of \mathbb{Q}), whereas left multiplication scales it only by \mathbb{Z}, permitting infinite strictly ascending chains of \mathbb{Z}-submodules of \mathbb{Q} as left ideals while right ideals remain finitely generated.
- **PROOF:** Lance Small's ring of 2x2 upper-triangular matrices [[a, b], [0, c]] with a in \mathbb{Z} and b, c in \mathbb{Q} is right Noetherian but not left Noetherian. ([source](https://mathoverflow.net/a/29016))

### `MATH-049` — nonparametric_causal_estimation (`PRIMARY`)
- **DON'T:** Do NOT estimate or hypothesis-test continuous mark-specific causal effects using unsmoothed pointwise stratification at exact mark values.
- **WHEN:** Estimating causal effects on failure time while controlling a continuous post-treatment mark at specific point values or within an interval.
- **WHY:** Continuous marks leave observations sparse at any single exact mark value, causing unsmoothed pointwise estimators and standard pointwise critical values to fail asymptotically and invalidating hypothesis tests.
- **PROOF:** arXiv paper 'Causal inference for censored data with continuous marks' (arXiv:2601.01854v2) demonstrates in simulation studies and Antibody Mediated Prevention trial data that sparse observations at exact continuous marks require a local smoothing estimator and Gaussian approximation for test critical values. ([source](http://arxiv.org/abs/2601.01854v2))

### `MATH-061` — numerical_pdes_mhd (`PRIMARY`)
- **DON'T:** Do NOT allow even slight violations of the discrete divergence-free (DDF) condition in 2D conservative finite volume or discontinuous Galerkin (DG) Lax-Friedrichs schemes for ideal MHD, and do NOT assume the standard Euler Lax-Friedrichs positivity-splitting property holds for ideal MHD.
- **WHEN:** Solving 2D (or 3D) ideal magnetohydrodynamics (MHD) equations with conservative finite volume or discontinuous Galerkin schemes using Lax-Friedrichs (LF) flux on uniform Cartesian meshes.
- **WHY:** The standard LF splitting property fails for ideal MHD; positivity of density and pressure holds only through generalized LF splitting properties whose admissible states are tightly coupled to the DDF condition, so even a minor DDF violation breaks pressure positivity.
- **PROOF:** arXiv:1802.02278v2 ("Positivity-Preserving Analysis of Numerical Schemes for Ideal Magnetohydrodynamics") establishes generalized LF splitting properties coupled to the DDF condition and confirms in 2D numerical experiments that even slightly violating the proposed DDF condition causes failure to preserve pressure positivity. ([source](http://arxiv.org/abs/1802.02278v2))

### `MATH-062` — numerical_pdes_mhd (`PRIMARY`)
- **DON'T:** Do NOT run first-order or high-order Lax-Friedrichs ideal MHD schemes without sufficient numerical viscosity, nor high-order schemes without a positivity-preserving (PP) limiter satisfying the generalized LF splitting conditions.
- **WHEN:** Integrating 1D or 2D ideal MHD equations with conservative finite volume or DG schemes using Lax-Friedrichs flux near low-density or low-pressure states.
- **WHY:** Insufficient numerical viscosity or un-limited high-order polynomial reconstructions violate the admissible state set required by generalized LF splitting, producing unphysical negative density or pressure.
- **PROOF:** arXiv:1802.02278v2 ("Positivity-Preserving Analysis of Numerical Schemes for Ideal Magnetohydrodynamics") proves positivity preservation in 1D/2D for first-order LF schemes only with proper numerical viscosity and for arbitrarily high-order schemes only under conditions enforced by a PP limiter. ([source](http://arxiv.org/abs/1802.02278v2))

### `MATH-064` — pde_constrained_optimization (`PRIMARY`)
- **DON'T:** Do NOT use explicit numerical differentiation of noisy trajectory data when identifying latent reduced-order dynamics for gradient-based time-dependent PDE-constrained optimization.
- **WHEN:** Learning parametric reduced-order latent dynamics from noisy trajectory data to compute direct-sensitivity or adjoint gradients for time-dependent PDE-constrained optimization.
- **WHY:** Explicit numerical differentiation amplifies measurement or simulation noise in training trajectories, corrupting the learned latent dynamics and degrading optimization sensitivity gradients, whereas weak-form identification integrates against test functions to remain noise-robust.
- **PROOF:** arXiv:2605.20639v1 ("Time-Dependent PDE-Constrained Optimization via Weak-Form Latent Dynamics") demonstrates on thermal radiative transfer, Vlasov-Poisson two-stream instability, and inviscid Burgers benchmarks that avoiding explicit trajectory differentiation via weak-form latent identification (WLaSDI) yields noise-robust surrogate dynamics and accurate optimal designs at up to 5 orders of magnitude speedup. ([source](http://arxiv.org/abs/2605.20639v1))

### `MATH-067` — probability_theory (`PRIMARY`)
- **DON'T:** DO NOT assume two independent simple random walkers on the integer lattice Z^d will eventually meet at the same site simultaneously when d >= 3.
- **WHEN:** Modeling simultaneous collision or meeting times of two independent simple random walkers on Z^d for spatial dimension d >= 3.
- **WHY:** Guaranteed eventual meeting depends on the recurrence of random walks in dimension d <= 2; in d >= 3 the random walk is transient, allowing the two walkers to drift away with positive probability without ever occupying the same lattice site at once.
- **PROOF:** Recurrence of simple random walk guarantees two independent walkers meet on Z^2, whereas in Z^3 (and higher dimensions) simultaneous meeting fails. ([source](https://mathoverflow.net/a/181058))

### `MATH-068` — probability_theory (`PRIMARY`)
- **DON'T:** DO NOT assume one independent simple random walker on Z^d will ever hit a site previously visited by another walker (the "perfume property") when d >= 5.
- **WHEN:** Modeling delayed path intersection (whether one random walk trace intersects the historical trace of another independent walk) on Z^d in dimension d >= 5.
- **WHY:** While delayed trace intersection survives transience in dimensions 3 and 4 (occurring infinitely often), the threshold is exactly d <= 4; at d >= 5 the lattice dimensionality is high enough that two independent walk paths have positive probability of remaining completely disjoint forever.
- **PROOF:** The perfume property (one walker hitting a site previously visited by the other infinitely often) holds on Z^d if and only if d = 1, 2, 3, or 4; on Z^5 there is a positive probability the two walkers never cross each other's historical path. ([source](https://mathoverflow.net/a/181058))

### `MATH-075` — set_limits (`PRIMARY`)
- **DON'T:** NEVER compute the limiting state of a sequence of sets of uniquely identified objects by taking the limit of their cardinalities.
- **WHEN:** When elements have distinct identities and objects are continually added and removed over infinitely many steps (as in the Ross-Littlewood labeled-ball paradox where the count at each finite step grows).
- **WHY:** Because each object has a unique identity, the system state is a set rather than a scalar count, and cardinality is only derived from the limiting set. Even though the box size increases at every finite step, every labeled ball is removed at a finite step, so the set-theoretic limit of the sequence of sets is the empty set (size 0), not infinity.
- **PROOF:** In the labeled-ball removal game, the limit of the sequence of sets is the empty set, which has size 0, despite the cardinality of the box growing at every finite step. ([source](https://math.stackexchange.com/a/1159))

### `MATH-076` — set_theory (`PRIMARY`)
- **DON'T:** NEVER assume a "set of all sets" S exists in axiomatic set theory.
- **WHEN:** When forming a putative universal set S closed under taking subsets and power sets 2^S.
- **WHY:** By generalized Cantor's diagonal argument, every set S satisfies |S| < |2^S|. If S contained all sets, its power set 2^S would be a subset of S, forcing |2^S| <= |S| and creating the contradiction |S| < |2^S| <= |S|.
- **PROOF:** If S is the set of all sets, generalized Cantor's diagonal argument gives |S| < |2^S|, while 2^S subseteq S forces |2^S| <= |S|, a direct contradiction. ([source](https://math.stackexchange.com/a/171))

### `MATH-077` — set_theory (`PRIMARY`)
- **DON'T:** DO NOT assume in naive set theory that no set can contain itself (A not in A) or that membership has no infinite decreasing chains.
- **WHEN:** When working in naive set theory or any axiom system omitting the Axiom of Regularity (well-foundedness of membership).
- **WHY:** Without the Axiom of Regularity (which under the Axiom of Choice forbids infinite chains x_{n+1} in x_n and implies A not in A), it is consistent relative to the remaining ZFC axioms for self-containing sets with x in x—and even infinitely many sets satisfying x = {x}—to exist, so naive set theory can neither prove nor disprove their existence.
- **PROOF:** Models containing sets with x = {x} (hence x in x) are consistent relative to the other ZFC axioms; excluding self-membership and infinite decreasing in-chains specifically requires assuming the Axiom of Regularity. ([source](https://math.stackexchange.com/a/1046882))

### `MATH-079` — spectral_stability_evans_function (`PRIMARY`)
- **DON'T:** Do NOT use naive direct shooting along multi-dimensional stable and unstable manifolds without exterior algebra when evaluating the Evans function for oscillatory edge bifurcations of gap solitary waves.
- **WHEN:** Computing discrete eigenvalues detaching from continuous-spectrum edges (edge bifurcations) via the Evans function for linearized spinor systems or optical coupled-mode gap solitons.
- **WHY:** Shooting along multi-dimensional stable and unstable manifolds without exterior-algebra stabilization suffers numerical instability and risks generating spurious unstable eigenvalues near continuous-spectrum edges.
- **PROOF:** arXiv:nlin/0408025v1 ("A robust numerical method to study oscillatory instability of gap solitary waves") shows that formulating the Evans-function shooting algorithm with exterior algebra enables stable shooting along multi-dimensional stable and unstable manifolds without producing spurious unstable eigenvalues at continuous-spectrum edges. ([source](http://arxiv.org/abs/nlin/0408025v1))

### `MATH-082` — Vector Calculus / Differential Topology (`PRIMARY`)
- **DON'T:** DO NOT apply Green's theorem to an unbounded planar region without requiring rapid decay of the vector field F(v) -> 0 as v -> infinity.
- **WHEN:** Smooth vector fields F integrated over unbounded planar regions such as the upper half-plane y > 0.
- **WHY:** Without rapid decay at infinity, F fails to extend smoothly across the point at infinity under stereographic projection to S^2 (which maps y > 0 to a hemisphere bounded by the great circle from y = 0), so Stokes' theorem on the sphere cannot be pulled back to relate the area and finite boundary integrals.
- **PROOF:** Green's theorem extends to the unbounded half-plane y > 0 via stereographic projection to a hemisphere of S^2 only for smooth vector fields satisfying F(v) -> 0 rapidly as v -> infinity. ([source](https://mathoverflow.net/a/358608))

### `MATH-083` — order_theory_antichain_partitions (`PRIMARY`)
- **DON'T:** DO NOT assume a partial order with no infinite antichains admits a chain C and an antichain partition whose every part meets C.
- **WHEN:** When working with infinite partial orders, even if the poset is countable and scattered (contains no suborder isomorphic to ℚ).
- **WHY:** Hollom's counterexample P_5 on ℕ³ has no infinite antichains and no ℚ-suborder, yet for every chain C infinitely many levels intersect C finitely (exists_finite_intersection), blocking any spinal map from P_5 to C whose fibers are all antichains.
- **PROOF:** AharoniKorman.lean: Hollom's partial order P_5 on ℕ³ (Hollom.no_infinite_antichain, exists_partition_iff_nonempty_spinalMap) ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/AharoniKorman.lean))

### `MATH-084` — ordered_semiring_monotonicity (`PRIMARY`)
- **DON'T:** DO NOT assume multiplication by a strictly positive element is injective or strictly monotone in a canonically ordered commutative semiring.
- **WHEN:** When generalizing order-cancellation or strict multiplication monotonicity from rings or ℕ to an arbitrary CanonicallyOrderedCommSemiring (even an AddCancelCommMonoid).
- **WHY:** In ℕ × ZMod 2 ordered by x ≤ y ↔ x = y ∨ x.1 < y.1, canonical ordering and additive cancellation hold, yet (2, 0) > 0 is not injective under multiplication because 2 = 0 in ZMod 2 makes 2 * (n, 0) = 2 * (n, 1) despite (n, 0) ≠ (n, 1).
- **PROOF:** CanonicallyOrderedCommSemiringTwoMul.lean: Nxzmod2 (preN2, csrN2, csrN21) on ℕ × ZMod 2 ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/CanonicallyOrderedCommSemiringTwoMul.lean))

### `MATH-085` — semiring_characteristic_equivalence (`PRIMARY`)
- **DON'T:** DO NOT equate CharP R 0 with CharZero R or infer Nat.cast injectivity from CharP R 0 without left-cancellative addition.
- **WHEN:** When proving characteristic-zero properties over a Semiring or AddMonoid with 1 that lacks AddLeftCancelMonoid.
- **WHY:** CharP R 0 only ensures n • 1 = 0 implies n = 0, whereas CharZero R requires n ↦ (n : R) to be injective; in the saturating semiring WithZero Unit ({0, 1} with 1 + 1 = 1), n • 1 ≠ 0 for all n > 0 so CharP R 0 holds, yet 1 + 1 = 0 + 1 violates CharZero.
- **PROOF:** CharPZeroNeCharZero.lean: withZero_unit_charP_zero and withZero_unit_not_charZero on WithZero Unit ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/CharPZeroNeCharZero.lean))

### `MATH-086` — clifford_algebra_pbw_injectivity (`PRIMARY`)
- **DON'T:** DO NOT assume the canonical algebraMap R (CliffordAlgebra Q) is injective or that every quadratic form arises from a bilinear form.
- **WHEN:** When working with Clifford algebras over a non-field commutative ring R (especially characteristic 2) and a non-free R-module L.
- **WHY:** For K = 𝔽₂[α, β, γ]/(α², β², γ²), L = ⟨x, y, z⟩/⟨αx + βy + γz⟩, and Q(ax + by + cz) = a² + b² + c², the module relation αx + βy + γz = 0 forces αβγ = 0 inside CliffordAlgebra Q even though αβγ ≠ 0 in K, breaking Clifford PBW injectivity.
- **PROOF:** CliffordAlgebraNotInjective.lean: Q60596 (K, L, Q) and BilinMap.not_forall_toQuadraticMap_surjective ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/CliffordAlgebraNotInjective.lean))

### `MATH-087` — cyclotomic_polynomial_coefficients (`PRIMARY`)
- **DON'T:** DO NOT assume all coefficients of the n-th cyclotomic polynomial cyclotomic n ℤ belong to {-1, 0, 1}.
- **WHEN:** When n has three or more distinct odd prime factors (starting at n = 105 = 3 · 5 · 7).
- **WHY:** While cyclotomic polynomials for products of at most two odd primes have coefficients in {-1, 0, 1}, the product of three odd primes at n = 105 aligns negative terms in the divisor-product identity ∏_{d ∣ 105} Φ_d = X^105 - 1, producing coeff (cyclotomic 105 ℤ) 7 = -2.
- **PROOF:** Cyclotomic105.lean: not_forall_coeff_cyclotomic_neg_one_zero_one and coeff_cyclotomic_105 ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/Cyclotomic105.lean))

### `MATH-088` — polynomial_ring_krull_dimension (`PRIMARY`)
- **DON'T:** DO NOT use the identity ringKrullDim R[X] = ringKrullDim R + 1 without verifying R is Noetherian (or satisfies the dimension formula).
- **WHEN:** When computing or bounding the Krull dimension of polynomial extensions R[X] over a non-Noetherian commutative ring R.
- **WHY:** For the non-Noetherian 1-dimensional local domain A = {f ∈ k(t)⟦Y⟧ | f(0) ∈ k}, ringKrullDim A = 1 because non-units have zero constant term or invert outside k, yet A[X] admits longer prime chains yielding ringKrullDim A[X] = 3 instead of 2.
- **PROOF:** DimensionPolynomial.lean: DimensionPolynomial.A, ringKrullDim_A_eq_one, and ringKrullDim A[X] = 3 ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/DimensionPolynomial.lean))

### `MATH-089` — semiring_module_direct_sum (`PRIMARY`)
- **DON'T:** DO NOT infer DirectSum.IsInternal from iSupIndep and iSup = ⊤ (or IsCompl) for submodules over a Semiring lacking additive negation.
- **WHEN:** When decomposing an M-module over a Semiring R (such as ℕ-submodules) rather than a Ring R.
- **WHY:** In Submodule ℕ ℤ, the submodules ℤ≥0 and ℤ≤0 are complements (IsCompl), iSupIndep, and span ℤ, yet the direct sum map sends (1, -1) ≠ (0, 0) to 1 + (-1) = 0; without Ring negation, x + y = 0 does not force x = -y ∈ M_i, so disjointness fails to imply injectivity.
- **PROOF:** DirectSumIsInternal.lean: withSign.isCompl, withSign.independent, withSign.iSup over Submodule ℕ ℤ ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/DirectSumIsInternal.lean))

### `MATH-090` — uniform_space_discrete_topology (`PRIMARY`)
- **DON'T:** DO NOT deduce that a UniformSpace has the discrete uniformity (⊥) or that its Cauchy sequences are eventually constant from DiscreteTopology alone.
- **WHEN:** When reasoning about Cauchy filters or sequences on a space whose induced topology is discrete (such as ℕ under a non-standard metric).
- **WHY:** DiscreteTopology only constrains open sets, whereas Cauchyness depends on the uniformity; distinct uniformities/metrics on ℕ induce the same discrete topology while allowing non-constant sequences (such as id : ℕ → ℕ) to be Cauchy, which is impossible under the discrete uniformity ⊥.
- **PROOF:** DiscreteTopologyNonDiscreteUniformity.lean: non-discrete metric/uniformity on ℕ inducing DiscreteTopology with Cauchy id ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/DiscreteTopologyNonDiscreteUniformity.lean))

### `MATH-091` — type_theory_universe_consistency (`PRIMARY`)
- **DON'T:** DO NOT allow impredicative universe self-containment (Type u : Type u) or Π-types closing (Type u → Type u) back into Type u with β-reduction.
- **WHEN:** When designing type-theoretic foundations, universe hierarchies, or axiomatic extensions of Lean's Π and app constructors.
- **WHY:** Given pi : (Type u → Type u) → Type u with lam, app, and beta, Hurkens' construction defines U = pi F and embeds Set (Set U) via τ and σ with s ∈ σ (τ S) ↔ {x | τ (σ x) ∈ s} ∈ S, letting the Russell-like predicate {y | ¬δ (σ y)} derive False.
- **PROOF:** Girard.lean: Counterexample.girard (Hurkens' simplification of Girard's paradox) ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/Girard.lean))

### `MATH-092` — finite_group_scheme_torsion (`PRIMARY`)
- **DON'T:** DO NOT apply Deligne's theorem that a finite locally free group scheme of order n is killed by n to non-commutative group schemes.
- **WHEN:** When working with non-commutative finite locally free group schemes or Hopf algebras over a base ring where n = 0 but divisors of n are nonzero.
- **WHY:** Over R = ℤ[a, b]/(a³, b³, a²b + 2) (where 4 = 0 but 2 ≠ 0), the rank-4 coordinate Hopf algebra A = R[U, V]/(U² - abU + b²V, V² - a²V) with Δ(U) = U ⊗ 1 + λ ⊗ U has 4th convolution power sending U to (1 + λ + λ² + λ³)·U = 2bUV ≠ 0 (requiring the 8th power to vanish).
- **PROOF:** GrothendieckPower.lean: GrothendieckPower.R, GrothendieckPower.A, and GrothendieckPower.instHopfAlgebra ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/GrothendieckPower.lean))

### `MATH-093` — graded_ring_homogeneous_prime (`PRIMARY`)
- **DON'T:** DO NOT treat a homogeneously prime ideal in a graded ring as prime unless the grading monoid is cancellative.
- **WHEN:** When grading a ring by a LinearOrderedAddCommMonoid ι that lacks add-cancellation (e.g., saturating monoids where a + b = c + b fails to imply a = c).
- **WHY:** When (ℤ/4ℤ)² is graded by the non-cancellative monoid {0, 1} (with 0 + 0 = 0 and _ + _ = 1) using {(a, a)} in grade 0 and {(0, b)} in grade 1, the homogeneous ideal I = span {(2, 2)} satisfies the prime condition on all homogeneous pairs yet fails primality on inhomogeneous elements.
- **PROOF:** HomogeneousPrimeNotPrime.lean: CounterexampleNotPrimeButHomogeneousPrime on (ℤ/4ℤ)² graded by Two = WithZero Unit ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/HomogeneousPrimeNotPrime.lean))

### `MATH-094` — picard_group_invertible_modules (`PRIMARY`)
- **DON'T:** DO NOT assume every invertible module (element of Pic S) over a commutative ring S is isomorphic to an ideal of S.
- **WHEN:** When S is a ring whose non-units are all zero divisors (so IsFractionRing S S holds), such as SqZeroExtQuotMax R for a ring R with Nontrivial (Pic R).
- **WHY:** In S = TrivSqZeroExt R (⨁ₘ R⧸m), every non-unit of R annihilates some R/m summand, making every non-unit of S a zero divisor; hence any invertible ideal I with I * J = S satisfies I = S, preventing the base change of a nontrivial M ∈ Pic R from being isomorphic to any ideal of S.
- **PROOF:** InvertibleModuleNotIdeal.lean: SqZeroExtQuotMax.not_exists_linearEquiv_ideal_of_invertible ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/InvertibleModuleNotIdeal.lean))

### `MATH-095` — real_exponentiation_irrationality (`PRIMARY`)
- **DON'T:** DO NOT assume a^b is irrational whenever both positive real base a and real exponent b are irrational.
- **WHEN:** When analyzing or proving irrationality of real powers a ^ b for 0 < a and Irrational a, Irrational b.
- **WHY:** Real exponentiation does not preserve irrationality: by the law of excluded middle on c = √2 ^ √2, either c is already rational with irrational base and exponent, or c is irrational and c ^ √2 = √2 ^ (√2 * √2) = 2 is rational.
- **PROOF:** IrrationalPowerOfIrrational.lean: Counterexample.not_irrational_rpow ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/IrrationalPowerOfIrrational.lean))

### `MATH-096` — ordered_ring_hom_floor_preservation (`PRIMARY`)
- **DON'T:** DO NOT assume an ordered ring homomorphism f : α →+*o β preserves floor or ceil without requiring StrictMono f or Archimedean α.
- **WHEN:** When transporting floor (⌊x⌋) or ceil (⌈x⌉) across a non-strictly-monotone ordered ring hom out of a non-Archimedean floor ring.
- **WHY:** A monotone ring hom can collapse positive infinitesimals to 0; for the lexicographically ordered floor ring ℤ[ε] and forgetEpsilons : ℤ[ε] → ℤ sending ε ↦ 0, -ε lies in (-1, 0) so ⌊-ε⌋ = -1, whereas ⌊forgetEpsilons (-ε)⌋ = ⌊0⌋ = 0, causing an off-by-one discrepancy.
- **PROOF:** MapFloor.lean: IntWithEpsilon (ℤ[ε]), forgetEpsilons_floor_lt, and lt_forgetEpsilons_ceil ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/MapFloor.lean))

### `MATH-097` — semiring_monic_polynomial_regularity (`PRIMARY`)
- **DON'T:** DO NOT assume a monic polynomial over a Semiring is regular (non-zero-divisor / injective under multiplication) without additive inverses (Ring R).
- **WHEN:** When working in R[X] where R is a CommSemiring lacking additive negation (so Polynomial.Monic.isRegular's Ring R hypothesis fails).
- **WHY:** Standard monic regularity uses subtraction to cancel leading terms; in the truncated semiring N₃ = {0, 1, 2, 3} (capping sums and products ≥ 3 at 3), multiplication by the monic polynomial X + C 2 collapses (X + 2)*(X + 2) and (X + 2)*(X + 3) both to X² + 3X + 3, violating injectivity.
- **PROOF:** MonicNonRegular.lean: Counterexample.NonRegular.N₃ and X_add_two_mul_X_add_two ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/MonicNonRegular.lean))

### `MATH-098` — lean4_real_analysis_differentiability (`PRIMARY`)
- **DON'T:** DO NOT assume uniform convergence of a series of smooth functions or global uniform continuity implies differentiability anywhere on ℝ.
- **WHEN:** When analyzing infinite series ∑' n, a^n * cos(b^n * π * x) where a ∈ (0, 1), b is a positive odd integer, and ab > 1 + (3/2)π (or ab ≥ 1 via Hardy's bound).
- **WHY:** Uniform convergence of the series (HasSumUniformlyOn and TendstoUniformly) preserves uniform continuity of the limit function on Set.univ, but because ab > 1 + (3/2)π, the geometric frequency growth b^n dominates the amplitude decay a^n, preventing difference quotients from converging at any x ∈ ℝ.
- **PROOF:** Mathlib4 Counterexamples/NowhereDifferentiable.lean (weierstrass a b, proved uniformly convergent via hasSumUniformlyOn_weierstrass yet differentiable nowhere for a ∈ (0, 1), positive odd integer b, and ab > 1 + 3/2 * π). ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/NowhereDifferentiable.lean))

### `MATH-099` — lean4_general_topology_normality (`PRIMARY`)
- **DON'T:** DO NOT assume the product of an order-topological space and a compact Hausdorff space preserves NormalSpace.
- **WHEN:** When taking topological products of ordinal order-topology spaces such as Iio ω₁ (Munkres's S_Ω) and its compactification Iic ω₁.
- **WHY:** In Iio ω₁ × Iic ω₁, the closed graph A = {(a, b) | inc a = b} and closed top slice B = {(a, b) | b = ⊤} are disjoint, yet because ω₁ is a successor limit cardinal (Cardinal.isSuccLimit_omega 1), any neighborhood V ∈ 𝓝 ⊤ disjoint from an open set U leaves arbitrarily large y : Iio ω₁ outside U (exists_lt_notMem_of_disjoint), preventing separation of A and B by disjoint open neighborhoods.
- **PROOF:** Mathlib4 theorem Counterexample.Omega1Space.not_normalSpace_Iio_prod_Iic_omega_one showing ¬ NormalSpace (Iio ω₁ × Iic ω₁) despite CompactSpace (Iic ω₁). ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/Omega1Space.lean))

### `MATH-100` — lean4_typeclass_hierarchy_ordered_monoid (`PRIMARY`)
- **DON'T:** DO NOT combine IsOrderedCancelAddMonoid (or IsStrictOrderedRing) with BoundedOrder (or CompleteLattice) on a nontrivial type.
- **WHEN:** When authoring Lean 4 typeclass signatures or algebraic structures that assume both cancellative ordered addition and top/bottom bounds over a nontrivial carrier α.
- **WHY:** Nontriviality gives ⊥ < ⊤, which under IsOrderedCancelAddMonoid forces ⊤ to be strictly positive (0 < ⊤ via pos_of_lt_add_right on ⊥ + ⊥ < ⊤ + ⊥); adding ⊤ to the upper bound ⊤ + ⊤ ≤ ⊤ (le_top) via lt_add_of_le_of_pos yields ⊤ + ⊤ < ⊤ + ⊤, collapsing the structure to False unless ⊥ = x = ⊤ for all x.
- **PROOF:** Mathlib4 Counterexamples/OrderedCancelAddCommMonoidWithBounds.lean proving [AddCommMonoid α] [PartialOrder α] [IsOrderedCancelAddMonoid α] [BoundedOrder α] [Nontrivial α] → False. ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/OrderedCancelAddCommMonoidWithBounds.lean))

### `MATH-101` — lean4_topology_dimension_invariance (`PRIMARY`)
- **DON'T:** DO NOT assume a continuous surjection between compact Hausdorff spaces cannot increase topological dimension.
- **WHEN:** When working with continuous maps f : C(X, Y) from a 1-dimensional interval like unitInterval I onto higher-dimensional compact spaces like I × I without requiring injectivity.
- **WHY:** The compact square I × I admits a continuous surjection from the closed Cantor set (exists_nat_bool_continuous_surjective_of_compact), which extends continuously to ℝ via Tietze extension (ContinuousMap.exists_restrict_eq) and restricts to a surjective Peano curve in C(I, I × I), bypassing dimension preservation whenever injectivity is absent.
- **PROOF:** Mathlib4 theorem exists_peano_curve in PeanoCurve.lean constructing a surjective f : C(I, I × I) via exists_nat_bool_continuous_surjective_of_compact and ContinuousMap.exists_restrict_eq. ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/PeanoCurve.lean))

### `MATH-102` — lean4_measure_theory_pettis_bochner (`PRIMARY`)
- **DON'T:** DO NOT assume a weakly measurable, norm-bounded function into a complete Banach space is Pettis-integrable or Bochner-integrable.
- **WHEN:** When integrating functions f : [0, 1] → B into a non-second-countable complete Banach space B assuming only scalar measurability (φ ∘ f measurable and integrable for all φ ∈ B*) and ‖f(x)‖ ≤ 1.
- **WHY:** Bochner integrability fails without second-countable range, and under the Continuum Hypothesis Sierpinski's pathological family yields a norm-1 weakly measurable function whose Dunford integral in the bidual B** does not lie in the canonical image of B, breaking Pettis integrability with respect to Lebesgue measure even though ‖f‖ is integrable.
- **PROOF:** Mathlib4 Counterexamples/Phillips.lean (Ralph S. Phillips 1940 Example 10.8, formalized via sierpinski_pathological_family on [0, 1] under the Continuum Hypothesis). ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/Phillips.lean))

### `MATH-103` — lean4_algebra_semiring_polynomials (`PRIMARY`)
- **DON'T:** DO NOT assume the polynomial semiring R[X] is a domain merely because the coefficient CommSemiring R satisfies IsDomain R.
- **WHEN:** When forming polynomial semirings R[X] over a commutative semiring R that lacks additive cancellation (¬ IsCancelAdd R), such as idempotent or max-plus semirings.
- **WHY:** Polynomial.isDomain_iff requires both IsDomain R and IsCancelAdd R; in NatMaxAdd (ℕ with multiplication and max as addition), multiplication is isomorphic to ℕ so there are no zero-divisors, yet 1 + 1 = 1 + 0 = 1 violates additive cancellation and prevents NatMaxAdd[X] from being a domain.
- **PROOF:** Mathlib4 theorem NatMaxAdd.not_isDomain_polynomial proving ¬ IsDomain NatMaxAdd[X] while IsDomain NatMaxAdd holds. ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/PolynomialIsDomain.lean))

### `MATH-104` — lean4_category_theory_pseudoelements (`PRIMARY`)
- **DON'T:** DO NOT assume pseudoelement pullback uniqueness or apply pseudoelement extensionality across projections in an abelian category.
- **WHEN:** When diagram-chasing in an abelian category (such as ModuleCat ℤ) using CategoryTheory.Abelian.Pseudoelement to equate two morphisms into a pullback or biproduct from agreement on projections.
- **WHY:** PseudoEqual permits independent epimorphic reparametrizations per component: in ℚ ⊞ ℚ (pullback over the terminal object), x : t ↦ (t, 2 * t) and y : t ↦ (t, t) satisfy PseudoEqual on both biprod.fst (via 𝟙 _) and biprod.snd (via 2 • 𝟙 _ as an epi on ℚ) while remaining distinct pseudoelements x ≠ y, refuting Borceux Proposition 1.9.5.
- **PROOF:** Mathlib4 theorem Counterexample.exist_ne_and_fst_eq_fst_and_snd_eq_snd in Pseudoelement.lean (on ℚ ⊞ ℚ in ModuleCat ℤ, refuting Borceux Vol. 2 Proposition 1.9.5). ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/Pseudoelement.lean))

### `MATH-105` — lean4_linear_algebra_quadratic_forms (`PRIMARY`)
- **DON'T:** DO NOT treat toQuadraticMap as injective on symmetric bilinear forms or identify QuadraticForm R M with Subtype IsSymm over general rings.
- **WHEN:** When working with BilinForm R M and QuadraticForm R M over a commutative semiring or field R of characteristic 2 (such as ZMod 2).
- **WHY:** In characteristic 2, the bilinear form B(x, y) = x₁y₂ + x₂y₁ on F × F is symmetric (isSymm_B) and nonzero (B (1, 0) (1, 1) = 1), yet alternating (B(x, x) = x₁x₂ + x₂x₁ = 0 by CharTwo.add_self_eq_zero), so toQuadraticMap maps both B and 0 to the zero quadratic form.
- **PROOF:** Mathlib4 theorem Counterexample.LinearMap.BilinForm.not_injOn_toQuadraticForm_isSymm using B(x, y) = x.1 * y.2 + x.2 * y.1 over ULift (ZMod 2). ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/QuadraticForm.lean))

### `MATH-106` — lean4_functional_analysis_seminorms (`PRIMARY`)
- **DON'T:** DO NOT apply lattice distributivity (p ⊔ q1) ⊓ (p ⊔ q2) ≤ p ⊔ (q1 ⊓ q2) when manipulating Seminorm lattices.
- **WHEN:** When simplifying suprema and infima in Seminorm ℝ E over a real vector space of dimension ≥ 2, such as Seminorm ℝ (ℝ × ℝ).
- **WHY:** The infimum q1 ⊓ q2 of seminorms is computed via infimal convolution ⨅ x, q1 x + q2 (v - x) rather than pointwise minimum; for p = max(|fst|, |snd|), q1 = 4|fst|, and q2 = 4|snd| on ℝ × ℝ, evaluating at (1, 1) gives (p ⊔ (q1 ⊓ q2))(1, 1) = 1 while ((p ⊔ q1) ⊓ (p ⊔ q2))(1, 1) ≥ 4 / 3 > 1.
- **PROOF:** Mathlib4 theorem Counterexample.SeminormNotDistrib.not_distrib showing ¬ (p ⊔ q1) ⊓ (p ⊔ q2) ≤ p ⊔ q1 ⊓ q2 on Seminorm ℝ (ℝ × ℝ) at (1, 1). ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/SeminormLatticeNotDistrib.lean))

### `MATH-107` — lean4_order_topology_countability (`PRIMARY`)
- **DON'T:** DO NOT assume SeparableSpace implies SecondCountableTopology in linear order topologies.
- **WHEN:** When working with a LinearOrder under OrderTopology that contains uncountably many covering pairs (CovBy), such as the lexicographic double line ℝ ×ₗ Bool.
- **WHY:** The countable set {toLex (q, false) | q : ℚ} is dense in ℝ ×ₗ Bool (making it SeparableSpace), yet every (x, false) ⋖ (x, true) is a covering pair; SecondCountableTopology would force {x | (ofLex x).2} to be countable via countable_setOfPred_covBy_left, contradicting the uncountability of ℝ.
- **PROOF:** Mathlib4 theorem RealProdLexBool.not_secondCountableTopology proving SeparableSpace (ℝ ×ₗ Bool) ∧ ¬ SecondCountableTopology (ℝ ×ₗ Bool). ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/SeparableNotSecondCountable.lean))

### `MATH-108` — lean4_general_topology_products (`PRIMARY`)
- **DON'T:** DO NOT assume the self-product X × X of a completely normal Hausdorff space is NormalSpace, or conclude metrizability from separability plus complete normality.
- **WHEN:** When taking topological products or inferring metrizability/second-countability for spaces with asymmetric interval bases like half-open intervals Set.Ico a b on ℝ (SorgenfreyLine ℝₗ).
- **WHY:** Although SorgenfreyLine ℝₗ is a completely normal Hausdorff space, its self-product ℝₗ × ℝₗ fails to be a normal space, which simultaneously proves that the half-open interval topology on ℝₗ is neither metrizable nor second countable.
- **PROOF:** Mathlib4 Counterexamples/SorgenfreyLine.lean proving SorgenfreyLine (ℝₗ generated by Set.Ico a b) is completely normal Hausdorff while ℝₗ × ℝₗ is not normal. ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/SorgenfreyLine.lean))

### `MATH-109` — lean4_topology_connectedness (`PRIMARY`)
- **DON'T:** DO NOT assume IsConnected implies IsPathConnected, or that the closure of a path-connected subset of ℝ² remains path-connected.
- **WHEN:** When analyzing closed subsets of ℝ × ℝ formed as closures of graphs oscillating infinitely near a boundary segment, such as T = S ∪ Z for y = sin(x⁻¹).
- **WHY:** For S = {(x, sin x⁻¹) | x > 0} and Z = {(0, y) | -1 ≤ y ≤ 1}, sequences xSeq y k → 0 satisfy sin (xSeq y k)⁻¹ = y for all y ∈ [-1, 1], placing Z in the closure of S so T = S ∪ Z is connected, yet no continuous path in T can connect Z to S, making T not path-connected.
- **PROOF:** Mathlib4 Counterexamples/TopologistsSineCurve.lean proving TopologistsSineCurve.isConnected_T alongside TopologistsSineCurve.not_isPathConnected_T. ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/TopologistsSineCurve.lean))

### `MATH-110` — lean4_algebra_monoid_algebras (`PRIMARY`)
- **DON'T:** DO NOT assume an AddMonoidAlgebra R A (or group algebra k[G]) over a field or domain lacks non-zero zero-divisors when A has torsion or periodic elements.
- **WHEN:** When forming AddMonoidAlgebra R A over a nontrivial ring R and an additive monoid A containing a non-zero periodic element (or additive group G with a non-zero torsion element).
- **WHY:** Whenever A contains an element a satisfying n • a = a with (n - 1) • a ≠ a (in particular, any non-zero torsion element in an additive group G), geometric-sum/cyclic relations built from a produce pairs of non-zero elements in R[A] whose product vanishes even when R is a field.
- **PROOF:** Mathlib4 lemmas zero_divisors_of_torsion and zero_divisors_of_periodic in ZeroDivisorsInAddMonoidAlgebras.lean. ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/ZeroDivisorsInAddMonoidAlgebras.lean))

### `MATH-111` — lean4_finsupp_lex_monotonicity (`PRIMARY`)
- **DON'T:** DO NOT assume lexicographic addition on finitely supported functions α →₀ N (Finsupp.Lex) is monotone when addition on N is merely monotone rather than strictly monotone.
- **WHEN:** When relying on Finsupp.Lex.addLeftStrictMono or Finsupp.Lex.addRightStrictMono for Finsupp.Lex α N where the codomain N has an absorbing or idempotent monotone addition (e.g. max on {0, 1}).
- **WHY:** In lexicographic order on F →₀ F over F = {0, 1} with 0 < 1 and max as addition, [0, 1] ≤ [1, 0] holds at index 0, but adding [1, 0] saturates index 0 to 1 + 0 = 1 + 1 = 1, shifting the tie-breaker to index 1 and reversing the inequality to [1, 1] > [1, 0].
- **PROOF:** Mathlib4 Counterexamples/ZeroDivisorsInAddMonoidAlgebras.lean counterexample on F = {0, 1} with max addition showing [0, 1] ≤ [1, 0] flips to [1, 1] > [1, 0] upon adding [1, 0]. ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/ZeroDivisorsInAddMonoidAlgebras.lean))

### `MATH-112` — metric_vs_topological_invariance (`PRIMARY`)
- **DON'T:** DO NOT treat metric-specific properties or distinct distance formulas as topological invariants or distinct topological spaces
- **WHEN:** Comparing or classifying metrizable spaces up to homeomorphism using explicit metric formulas d(x,y)
- **WHY:** Multiple non-isometric metrics can induce the exact same collection of open sets; on omega, both d(x,y)=1 and Sierpinski's metric d(x,y)=1+1/(x+y+2) isolate every singleton, so any property tied to exact distances rather than open-set structure fails to be invariant under homeomorphism
- **PROOF:** pi-Base S000002 (Discrete topology on omega / Sierpinski's metric space; Steen & Seebach #2 and #135), where d(x,y)=1 and Sierpinski's metric d(x,y)=1+1/(x+y+2) for x != y both generate the identical discrete topology on omega ([source](https://topology.pi-base.org/spaces/S000002))

### `MATH-113` — metrizable_countability_properties (`PRIMARY`)
- **DON'T:** DO NOT infer separability, Lindelofness, or second-countability from metrizability, first-countability, or paracompactness
- **WHEN:** Working with metrizable spaces of uncountable cardinality where local countability assumptions are unverified
- **WHY:** In an uncountable discrete space like R with all subsets open, every singleton {x} is open, forcing any dense subset to equal all of R and rendering the open cover {{x} : x in R} irreducible to any countable subcover despite the existence of the discrete metric d(x,y)=1
- **PROOF:** pi-Base S000003 (Discrete topology on R; Steen & Seebach #3, Uncountable Discrete Topology), which is metrizable yet lacks any countable dense subset or countable subcover of its singleton open cover ([source](https://topology.pi-base.org/spaces/S000003))

### `MATH-114` — vacuous_separation_without_t0 (`PRIMARY`)
- **DON'T:** DO NOT infer T0, T1, or Hausdorff (T2) separation from normality, regularity, compactness, or path-connectedness
- **WHEN:** Applying separation implications (such as T3 or T4 implying Hausdorff) without an explicit T0 or T1 hypothesis
- **WHY:** When the only open and closed sets are empty and the whole space, there are no disjoint nonempty closed sets and no points outside proper nonempty closed sets, so normality and regularity hold vacuously while distinct points share every neighborhood and fail even T0
- **PROOF:** pi-Base S000004 (Indiscrete topology on {0,1}; Steen & Seebach #4), whose only closed sets are empty and {0,1}, satisfying regularity and normality vacuously while failing T0 ([source](https://topology.pi-base.org/spaces/S000004))

### `MATH-115` — zero_dimensional_not_totally_disconnected (`PRIMARY`)
- **DON'T:** DO NOT assume a zero-dimensional space with a clopen basis is totally disconnected or Hausdorff when T0 fails
- **WHEN:** Inferring single-point connected components from the existence of a basis of clopen sets in non-T0 spaces
- **WHY:** A partition basis of multi-point sets {2k-1, 2k} makes every basis element clopen (zero-dimensional) and second-countable, yet each two-point block inherits the indiscrete topology and cannot be separated by open sets, yielding two-point connected components instead of singletons
- **PROOF:** pi-Base S000005 (Odd-Even Topology on N; Steen & Seebach #6, homeomorphic to S2 x S4), generated by clopen pairs {2k-1, 2k} that remain connected indiscrete blocks ([source](https://topology.pi-base.org/spaces/S000005))

### `MATH-116` — finite_t0_fails_normality (`PRIMARY`)
- **DON'T:** DO NOT assume a finite, compact, path-connected T0 space is normal or regular even on three points
- **WHEN:** Checking separation axioms on finite T0 spaces or assuming finite compact T0 spaces satisfy T3 or T4
- **WHY:** With open sets defined by containing p=0 or being empty, every nonempty open set contains 0 so no two nonempty open sets are disjoint; meanwhile {1} and {2} omit 0 and are disjoint closed sets, making open separation impossible despite finiteness and T0
- **PROOF:** pi-Base S000007 (Particular point topology on a three-point set {0,1,2}; Steen & Seebach #8), where {1} and {2} are disjoint closed sets that cannot be separated by open sets ([source](https://topology.pi-base.org/spaces/S000007))

### `MATH-117` — hyperconnected_fails_compactness (`PRIMARY`)
- **DON'T:** DO NOT assume hyperconnectedness (every nonempty open set dense) implies compactness or countable compactness on infinite T0 spaces
- **WHEN:** Extending finite-space or Zariski-like irreducibility intuitions to infinite T0 second-countable spaces
- **WHY:** Because every nonempty open set contains 0, every nonempty open set intersects every other and is dense (hyperconnected), yet each basic open set {0,n} covers only one nonzero element of omega, so the countable open cover {{0,n} : n in omega} admits no finite subcover
- **PROOF:** pi-Base S000008 (Particular point topology on a countably infinite set omega; Steen & Seebach #9), where every nonempty open set contains 0 yet {{0,n} : n in omega} has no finite subcover ([source](https://topology.pi-base.org/spaces/S000008))

### `MATH-118` — separable_first_countable_fails_lindelof (`PRIMARY`)
- **DON'T:** DO NOT assume a separable, first-countable T0 space is Lindelof, second-countable, or hereditarily separable
- **WHEN:** Inferring Lindelofness, second-countability, or subspace separability from separability and first-countability without regularity or metrizability
- **WHY:** A single focal point 0 can belong to every nonempty open set (making {0} dense) while each point x has smallest open neighborhood {0,x} (first-countable), yet the open cover {{0,x} : x in R} has no countable subcover and the closed subspace R\{0} is uncountable discrete
- **PROOF:** pi-Base S000009 (Particular point topology on R; Steen & Seebach #10), where {0} is a one-point dense set and {0,x} is a local basis at x, yet R\{0} is uncountable closed discrete ([source](https://topology.pi-base.org/spaces/S000009))

### `MATH-119` — finite_t0_compact_not_closed (`PRIMARY`)
- **DON'T:** DO NOT assume compact subsets of a T0 space are closed, or that finite T0 spaces are T1, symmetric (R0), or have unique sequential limits
- **WHEN:** Assuming compact sets are closed or limits are unique in T0 spaces that lack T1 or Hausdorff separation
- **WHY:** In {0,1} with open sets {empty, {0}, {0,1}}, {0} is finite and thus compact, yet its complement {1} is not open so its closure is the whole space; simultaneously every neighborhood of 1 is {0,1}, causing the constant sequence 0 to converge to both 0 and 1
- **PROOF:** pi-Base S000010 (Sierpinski space on {0,1} with open sets {empty, {0}, {0,1}}; Steen & Seebach #11), where singleton {0} is compact with closure {0,1} and constant sequence (0) converges to both 0 and 1 ([source](https://topology.pi-base.org/spaces/S000010))

### `MATH-120` — normal_t0_fails_regularity (`PRIMARY`)
- **DON'T:** DO NOT infer regularity from normality paired with T0, compactness, and connectedness when T1 is absent
- **WHEN:** Deriving regularity from the normal separation of disjoint closed sets without verifying that singletons are closed (T1)
- **WHY:** Because every nonempty closed set contains the excluded point 0, no two nonempty closed sets are disjoint and normality holds vacuously; however, {0} is closed and 1 is not in {0}, yet the sole open neighborhood of 0 is the entire space X, which contains 1
- **PROOF:** pi-Base S000011 (Excluded Point Topology on a Three-Point Set {0,1,2}; Steen & Seebach #13), where every nonempty closed set contains 0, making normality vacuous while 1 and closed {0} cannot be separated ([source](https://topology.pi-base.org/spaces/S000011))

### `MATH-121` — compact_connected_first_countable_nonseparable (`PRIMARY`)
- **DON'T:** DO NOT assume a compact, connected, first-countable T0 space is separable, or that compactness or Lindelofness passes to open subspaces
- **WHEN:** Assuming global compactness or connectedness restricts open subspaces or enforces separability in non-T1 first-countable spaces
- **WHY:** Requiring every open set containing 0 to equal R forces every open cover to contain R (making X compact and connected with {X} a local basis at 0), while every singleton {x} for x != 0 is open, forcing any dense set to contain all of R\{0} and making the open subspace R\{0} uncountable discrete
- **PROOF:** pi-Base S000013 (Excluded point topology on R; Steen & Seebach #15), where any open cover must include R to cover 0, yet the open subspace R\{0} is uncountable discrete ([source](https://topology.pi-base.org/spaces/S000013))

### `MATH-122` — t1_fails_hausdorff_and_unique_limits (`PRIMARY`)
- **DON'T:** DO NOT infer Hausdorff (T2) separation or uniqueness of sequential limits from T1, compactness, and second-countability
- **WHEN:** Assuming closed singletons (T1) and second-countability suffice to separate distinct points or make sequence limits unique
- **WHY:** In the cofinite topology on omega, finite sets are closed (yielding T1) and there are only countably many finite complements (yielding second-countability), yet any two nonempty open sets omit only finitely many integers and therefore overlap on an infinite set, so every injective sequence enters every neighborhood of every point
- **PROOF:** pi-Base S000015 (Cofinite topology on omega; Steen & Seebach #18), where singletons are closed and open sets are countable, yet any two nonempty open sets intersect infinitely and injective sequences converge to every point ([source](https://topology.pi-base.org/spaces/S000015))

### `MATH-123` — compact_not_closed_in_t1 (`PRIMARY`)
- **DON'T:** DO NOT assume compact subsets of a T1 space are closed when Hausdorff separation is absent
- **WHEN:** Replacing closedness checks with compactness arguments inside spaces verified only up to the T1 axiom
- **WHY:** In cofinite omega, any nonempty open set in a cover of a subset K leaves at most finitely many elements of K uncovered, so every subset K is compact; however, only finite subsets and all of omega are closed, leaving every infinite proper subset compact yet non-closed with closure omega
- **PROOF:** pi-Base S000015 (Cofinite topology on omega; Steen & Seebach #18), in which every subset of omega is compact, so any infinite proper subset such as the even integers is compact yet dense and non-closed ([source](https://topology.pi-base.org/spaces/S000015))

### `MATH-124` — compact_separable_t1_not_first_countable (`PRIMARY`)
- **DON'T:** DO NOT infer first-countability, second-countability, or metrizability from compactness, separability, and T1 on uncountable spaces
- **WHEN:** Assuming countable dense subsets and compactness ensure countable local bases or sequential tractability in uncountable T1 spaces
- **WHY:** Any countably infinite subset meets every cofinite open set (giving separability), but the intersection of countably many cofinite neighborhoods of x omits only countably many points of R and thus contains some y != x, so no countable family of open neighborhoods of x can sit inside the open neighborhood R\{y}
- **PROOF:** pi-Base S000016 (Cofinite topology on R; Steen & Seebach #19), which is compact, T1, and separable via any countably infinite subset, yet admits no countable local neighborhood basis at any point ([source](https://topology.pi-base.org/spaces/S000016))

### `MATH-125` — sequential_vs_topological_closure_t1 (`PRIMARY`)
- **DON'T:** DO NOT equate sequential continuity with continuity, or sequential closure with topological closure, in T1 spaces that are not first-countable or sequential
- **WHEN:** Testing continuity or point closure using sequences in uncountable T1 spaces whose neighborhoods are cocountable
- **WHY:** For any sequence (x_n) not eventually equal to x, the set {x_n : x_n != x} is countable, so its complement is an open neighborhood of x excluding infinitely many terms; hence only eventually constant sequences converge, rendering the discontinuous identity map to discrete R sequentially continuous and leaving 0 unreachable by sequences in (0,1)
- **PROOF:** pi-Base S000017 (Cocountable topology on R; Steen & Seebach #20), where convergent sequences are eventually constant, making every function sequentially continuous while 0 lies in the closure of (0,1) without any convergent sequence from (0,1) ([source](https://topology.pi-base.org/spaces/S000017))

### `MATH-126` — lindelof_t1_fails_compactness_separability (`PRIMARY`)
- **DON'T:** DO NOT assume a Lindelof T1 space is countably compact, compact, separable, or capable of containing infinite compact subsets
- **WHEN:** Concluding countable compactness, separability, or existence of nontrivial compact sets from the Lindelof and T1 properties
- **WHY:** In cocountable R, any nonempty open cover element misses only countably many points so a countable subcover always exists, yet every countable subset A is closed (blocking separability) and discrete, enabling a countable open cover {(R\A) union {a} : a in A} with no finite subcover and restricting compact subsets to finite sets
- **PROOF:** pi-Base S000017 (Cocountable topology on R; Steen & Seebach #20), where one nonempty open set leaves countably many points to cover (Lindelof), yet every countable subset is closed and discrete, forcing all compact sets to be finite ([source](https://topology.pi-base.org/spaces/S000017))

### `MATH-127` — compact_t1_non_hausdorff (`PRIMARY`)
- **DON'T:** NEVER assume a compact T1 topology on R that is strictly coarser than Euclidean R must be Hausdorff or have closed compact sets
- **WHEN:** When defining a topology on R whose nonempty open sets are complements of Euclidean-compact sets
- **WHY:** Every nonempty open set has a Euclidean-compact (hence bounded) complement, so the intersection of any two nonempty open sets has bounded complement and is nonempty; thus no two distinct points have disjoint neighborhoods (failing T2), while unbounded sets like Z are compact yet not closed because R \ Z does not have compact complement.
- **PROOF:** Compact Complement Topology for the Euclidean Real Numbers (pi-Base S000019; Counterexample #22 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000019))

### `MATH-128` — hilbert_weak_topology_unbounded (`PRIMARY`)
- **DON'T:** NEVER assume nonempty weakly open neighborhoods in an infinite-dimensional separable Hilbert space are norm-bounded or separate the origin from the unit sphere
- **WHEN:** When working with the weak topology on an infinite-dimensional separable real Hilbert space H (isomorphic to l^2)
- **WHY:** Each basic weak neighborhood {y in H : |<y - x, x_i>| < epsilon for i = 1..n} constrains only finitely many inner products, leaving the infinite-dimensional orthogonal complement span(x_1,...,x_n)^perp completely unconstrained; consequently every nonempty weakly open set contains vectors of arbitrarily large norm, 0 lies in the weak closure of the unit sphere, and the topology fails first-countability and metrizability.
- **PROOF:** Weak topology on separable Hilbert space (pi-Base S000021; Functional Analysis Def. 5.1.1) ([source](https://topology.pi-base.org/spaces/S000021))

### `MATH-129` — lindelof_non_sequential_closure (`PRIMARY`)
- **DON'T:** NEVER infer from p being a non-isolated closure point of X \ {p} in a Lindelof T4 space that any sequence in X \ {p} converges to p
- **WHEN:** When using the one-point Lindelofication of an uncountable discrete space (distinguished point p with cocountable open neighborhoods)
- **WHY:** Every cocountable neighborhood of p meets the uncountable set R \ {p}, so p lies in the closure of R \ {p}; however, for any countable subset S of R \ {p}, the complement X \ S is cocountable and contains p, making X \ S an open neighborhood of p disjoint from S and preventing any sequence in R \ {p} from converging to p.
- **PROOF:** Fortissimo space on R (pi-Base S000022; Counterexample #25 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000022))

### `MATH-130` — countable_t4_non_sequential (`PRIMARY`)
- **DON'T:** NEVER assume a countable, separable, normal (T4) space is first-countable, Frechet-Urysohn, or sequential
- **WHEN:** When working on a countable grid N x N where singletons outside (0,0) are open and neighborhoods of (0,0) contain cofinitely many points in cofinitely many columns
- **WHY:** Any sequence in X \ {(0,0)} either visits some single column infinitely often (which an open neighborhood of (0,0) can omit in full) or meets every column finitely often (whose entire complement is open at (0,0)); thus no nontrivial sequence converges to (0,0) even though (0,0) lies in the closure of X \ {(0,0)}, making X \ {(0,0)} sequentially closed but not closed.
- **PROOF:** Arens-Fort Space (pi-Base S000023; Counterexample #26 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000023))

### `MATH-131` — compact_t1_union_hausdorff_failure (`PRIMARY`)
- **DON'T:** NEVER assume a finite union of compact Hausdorff subspaces is Hausdorff, or that a compact T1 space has unique sequential limits or closed compact sets
- **WHEN:** When attaching two points infinity_1 and infinity_2 with cofinite neighborhoods to an uncountable discrete space R
- **WHY:** Although each subspace R U {infinity_i} is a compact Hausdorff Fort space, it is compact in X without being closed (its complement {infinity_j} is not open), every pair of cofinite neighborhoods of infinity_1 and infinity_2 intersects, and every injective sequence in R converges simultaneously to both infinity_1 and infinity_2.
- **PROOF:** Modified Fort space on R (pi-Base S000024; Counterexample #27 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000024))

### `MATH-132` — cantor_perfect_totally_disconnected (`PRIMARY`)
- **DON'T:** NEVER assume an uncountable, compact, metrizable, perfect subset of [0,1] must contain a non-degenerate interval or nontrivial connected component
- **WHEN:** When constructing a closed subset of [0,1] with no isolated points via iterative middle-thirds removal or taking the countable product 2^omega
- **WHY:** Removing all open intervals ((3k+1)/3^m, (3k+2)/3^m) eliminates every non-degenerate interval (leaving a totally disconnected, nowhere dense space), yet uncountably many limit points remain and every point is a limit of other points in 2^omega, yielding a compact metrizable perfect space with trivial connected components.
- **PROOF:** Cantor space 2^omega (pi-Base S000026; Counterexample #29 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000026))

### `MATH-133` — sorgenfrey_rationals_metrizable (`PRIMARY`)
- **DON'T:** NEVER assume the Sorgenfrey half-open interval topology [p,q) produces a non-metrizable or non-second-countable space on every dense linear order
- **WHEN:** When restricting the half-open interval basis [p,q) to a countable dense set such as Q instead of the uncountable real line R
- **WHY:** Unlike the Sorgenfrey line on R (which fails second-countability and metrizability), the Sorgenfrey topology on Q is countably infinite, regular, second-countable, and without isolated points, so by Sierpinski's characterization it collapses up to homeomorphism to Euclidean Q and is metrizable.
- **PROOF:** Rational numbers Q / Sorgenfrey topology on Q (pi-Base S000027; Sierpinski characterization) ([source](https://topology.pi-base.org/spaces/S000027))

### `MATH-134` — sierpinski_q_homeomorphism_collapse (`PRIMARY`)
- **DON'T:** NEVER treat prime-specific p-adic completions, arithmetic progressions, or finite powers of countable spaces as topological invariants distinguishing spaces from Q
- **WHEN:** When comparing countable metrizable spaces without isolated points such as Z with the Furstenberg topology, Z with the p-adic topology, Q, or Q x Q
- **WHY:** Because Sierpinski's theorem proves every countably infinite regular second-countable (or metrizable) space with no isolated points is homeomorphic to Q, the Furstenberg topology, all p-adic topologies on Z across distinct primes p, and Q x Q are mutually homeomorphic even though their metric completions and algebraic structures differ.
- **PROOF:** Rational numbers Q / Furstenberg and p-adic topologies on Z (pi-Base S000027; Counterexamples #30, #58, #59 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000027))

### `MATH-135` — topological_completeness_irrationals (`PRIMARY`)
- **DON'T:** NEVER infer from the incompleteness of the inherited Euclidean metric on R \ Q that the irrational numbers fail to be completely metrizable
- **WHEN:** When analyzing the subspace topology on R \ Q induced by the standard Euclidean metric on R
- **WHY:** Although Euclidean-Cauchy sequences of irrationals can converge to rational numbers outside R \ Q, the subspace R \ Q is homeomorphic to the Baire space omega^omega (Z^Z), a countable product of discrete (hence completely metrizable) spaces that therefore admits an equivalent complete metric.
- **PROOF:** Irrational numbers R \ Q / Baire space omega^omega (pi-Base S000028; Counterexamples #31 and #102 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000028))

### `MATH-136` — alexandroff_compactification_non_hausdorff (`PRIMARY`)
- **DON'T:** NEVER assume the Alexandroff one-point compactification Y* = Y U {infinity} of a Hausdorff or metrizable space Y is Hausdorff
- **WHEN:** When forming the one-point compactification of a Hausdorff space Y that fails local compactness, such as Q
- **WHY:** Open neighborhoods of infinity have the form (Q \ C) U {infinity} for compact C subset of Q; because Q is nowhere locally compact, every compact C subset of Q has empty interior in Q, so every open neighborhood U of q in Q fails to be contained in C and therefore intersects (Q \ C) U {infinity}, preventing separation of q and infinity.
- **PROOF:** One-point compactification of Q (pi-Base S000029; Counterexample #35 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000029))

### `MATH-137` — anderson_kadec_banach_collapse (`PRIMARY`)
- **DON'T:** NEVER assume topological homeomorphism preserves Banach-space isomorphism, Hilbert inner-product structure, or Lp duality in infinite dimensions
- **WHEN:** When classifying infinite-dimensional separable Banach or Frechet spaces up to homeomorphism rather than linear isomorphism
- **WHY:** By the Anderson-Kadec theorem, R^omega, l^2, all sequence spaces l^p and function spaces L^p([0,1]) for 1 <= p < infinity, and C([0,1]) with the sup norm are all mutually homeomorphic, destroying all topological distinctions between Hilbert, reflexive, and non-reflexive Banach spaces.
- **PROOF:** Countable product of reals R^omega / Anderson-Kadec theorem (pi-Base S000030; Counterexample #36 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000030))

### `MATH-138` — infinite_dim_sphere_ball_homeomorphism (`PRIMARY`)
- **DON'T:** NEVER extrapolate finite-dimensional compactness, boundary, or sphere-homotopy distinctions to the unit ball, unit sphere, or half-space of l^2
- **WHEN:** When reasoning topologically about the unit sphere, closed unit ball, closed upper half-space, or cone over R^omega in separable infinite-dimensional Hilbert space l^2
- **WHY:** Unlike R^n where spheres and closed balls are compact and half-spaces retain a topological boundary, the unit sphere of l^2, closed unit ball of l^2, closed upper half-space {x_1 >= 0}, subspace with infinitely many nonzero entries, and cone over R^omega are all homeomorphic to R^omega itself, hence non-compact, contractible, and boundaryless up to homeomorphism.
- **PROOF:** Countable product of reals R^omega / Unit sphere, closed unit ball, and half-space of l^2 (pi-Base S000030; Bessaga-Pelczynski Ch. VI) ([source](https://topology.pi-base.org/spaces/S000030))

### `MATH-139` — kc_product_failure_weak_hausdorff (`PRIMARY`)
- **DON'T:** NEVER assume the KC property (every compact subset is closed) is preserved under finite products, or that Weak Hausdorff implies KC
- **WHEN:** When taking the Cartesian square X x X of a compact KC space X that fails to be Hausdorff, such as Q* = Q U {infinity}
- **WHY:** The diagonal Delta = {(x,x) : x in Q*} is homeomorphic to Q* and therefore compact in Q* x Q*, yet a space is Hausdorff if and only if its diagonal is closed in its square; because Q* is non-Hausdorff, Delta is a non-closed compact subset of Q* x Q*, breaking KC while remaining Weak Hausdorff.
- **PROOF:** Square of one-point compactification of Q (pi-Base S000031; Weak Hausdorff space not KC) ([source](https://topology.pi-base.org/spaces/S000031))

### `MATH-140` — omega1_countably_compact_non_compact (`PRIMARY`)
- **DON'T:** NEVER assume a countably compact, sequentially compact, first-countable, normal (T4) space must be compact, Lindelof, paracompact, or metrizable
- **WHEN:** When working with the open ordinal space [0, omega_1) of all countable ordinals endowed with the order topology
- **WHY:** Every countable subset of omega_1 has a countable supremum alpha < omega_1, so every sequence lies in a compact metrizable initial segment [0, alpha] and converges (giving countable and sequential compactness, first-countability, and T4), yet the open cover {[0, alpha) : alpha < omega_1} has no countable subcover, breaking compactness, Lindelofness, paracompactness, separability, and metrizability.
- **PROOF:** Ordinal space omega_1 (pi-Base S000035; Counterexample #42 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000035))

### `MATH-141` — topology_us_vs_hausdorff_kc (`PRIMARY`)
- **DON'T:** NEVER assume that unique sequential limits (US) imply Hausdorffness (T2) or that compact subsets are closed (KC) in non-first-countable spaces.
- **WHEN:** Reasoning about sequential convergence or separation axioms on spaces with uncountable-cofinality points like [0,ω₁] ∪ {ω'₁}.
- **WHY:** Because every countable sequence in [0,ω₁) has a countable supremum β < ω₁, no sequence in [0,ω₁) can converge to either doubled endpoint ω₁ or ω'₁; every convergent sequence therefore has a unique limit (US holds). Yet every neighborhood (α,ω₁] of ω₁ meets every neighborhood (β,ω₁)∪{ω'₁} of ω'₁ on (max(α,β),ω₁), breaking T2, and the compact subspace [0,ω₁] has ω'₁ in its closure and is therefore not closed (breaking KC).
- **PROOF:** pi-Base space S000037 (ω₁+1 with endpoint doubled; Example 1 in MathSE 4268177) ([source](https://topology.pi-base.org/spaces/S000037))

### `MATH-142` — topology_long_ray_compactness_metrizability (`PRIMARY`)
- **DON'T:** NEVER assume that a locally Euclidean, Hausdorff, normal, sequentially compact, and countably compact space is compact, Lindelof, separable, paracompact, or metrizable.
- **WHEN:** Working with 1-manifolds or linearly ordered spaces where second-countability is not assumed, such as ω₁ × [0,1) with the lexicographic order topology.
- **WHY:** Every countable sequence in ω₁ × [0,1) has first coordinates bounded below some countable α < ω₁ and thus stays inside a compact metrizable initial segment [⟨0,0⟩, ⟨α,0⟩], making the space sequentially compact and countably compact while remaining locally Euclidean and normal. However, the open cover {[⟨0,0⟩, ⟨α,0⟩) : α < ω₁} admits no countable subcover (failing Lindelof and compactness), and the uncountable disjoint open family {(⟨α,0⟩, ⟨α+1,0⟩) : α < ω₁} destroys ccc, separability, second-countability, paracompactness, and metrizability.
- **PROOF:** Long ray / Long line (pi-Base space S000038, Counterexample #45 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000038))

### `MATH-143` — topology_closed_long_ray_path_connectedness (`PRIMARY`)
- **DON'T:** NEVER assume that a compact, connected, Hausdorff, linearly ordered space that is locally Euclidean away from a single point is path-connected or first-countable.
- **WHEN:** Checking global path-connectedness or countable local bases in compactifications of uncountable ordinal-length spaces like ω₁ × [0,1) ∪ {⟨ω₁,0⟩}.
- **WHY:** No countable family of intervals (⟨α_n,0⟩, ⟨ω₁,0⟩] can form a neighborhood basis at ⟨ω₁,0⟩ because sup_n α_n < ω₁, breaking first-countability. Moreover, any continuous path [0,1] → X connecting ⟨0,0⟩ to ⟨ω₁,0⟩ in a linear order must hit every intermediate point and cover the whole space, forcing the space to be separable as a continuous image of [0,1]—contradicting the uncountable disjoint open family {(⟨α,0⟩, ⟨α+1,0⟩) : α < ω₁}.
- **PROOF:** Closed long ray / Extended long line (pi-Base space S000039, Counterexample #46 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000039))

### `MATH-144` — topology_altered_long_ray_regularity (`PRIMARY`)
- **DON'T:** NEVER assume that a Hausdorff (even Urysohn) extension of an open locally compact Hausdorff subspace by one point is regular (T3) or compact.
- **WHEN:** Attaching a point ∞ with neighborhoods U_α = {∞} ∪ ((ω₁ \ α) × (0,1)) that delete the boundary slice ω₁ × {0} of the long ray.
- **WHY:** Individual points ⟨β,t⟩ can be separated from ∞ by disjoint closed neighborhoods [0,⟨β+1,0⟩] and cl(U_{β+2}), so the space is Hausdorff and Urysohn (T2½). However, A = ω₁ × {0} is closed (its complement is (ω₁ × (0,1)) ∪ {∞}), and any open set V ⊇ A must contain intervals (⟨α,0⟩, ⟨α,ε_α⟩) for every α < ω₁, which intersect every neighborhood U_γ of ∞ at ⟨γ, ε_γ/2⟩, preventing separation of ∞ from A by disjoint open sets and breaking regularity (T3).
- **PROOF:** Altered long ray / Altered long line (pi-Base space S000040, Counterexample #47 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000040))

### `MATH-145` — topology_lexicographic_square_separability_metrizability (`PRIMARY`)
- **DON'T:** NEVER assume that a compact, connected, Hausdorff, and first-countable space is separable, ccc, second-countable, or metrizable.
- **WHEN:** Inferring countable-basis, separability, or metrizability properties from compactness plus first-countability on ordered products like [0,1]² with lexicographical order.
- **WHY:** Because [0,1]² under the lexicographical order is a complete linear order without jumps, it is compact, connected, and Hausdorff, and every point has a countable local basis (using 1/n-shrinking vertical intervals and adjacent columns at y ∈ {0,1}). Yet the uncountable family {{x} × (0,1) : x ∈ [0,1]} consists of pairwise disjoint nonempty open sets, destroying the countable chain condition (ccc), separability, second-countability, and metrizability.
- **PROOF:** Lexicographically ordered unit square [0,1]² (pi-Base space S000041, Counterexample #48 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000041))

### `MATH-146` — topology_lexicographic_square_path_connectedness (`PRIMARY`)
- **DON'T:** NEVER assume that a compact, connected, Hausdorff, and first-countable space is path-connected, even when every point has a countable neighborhood basis.
- **WHEN:** Assuming first-countability plus compact connected Hausdorffness guarantees arcwise or path connectedness on non-separable linear continua.
- **WHY:** Any continuous path γ: [0,1] → [0,1]²_lex from (0,0) to (1,1) has a connected image in a linear order and must therefore contain all of [0,1]². Because [0,1] is separable, its continuous image γ([0,1]) would have to be separable, contradicting the uncountable pairwise disjoint family of nonempty open sets {{x} × (0,1) : x ∈ [0,1]} and making it impossible to join (0,0) to (1,1) by a path.
- **PROOF:** Lexicographically ordered unit square [0,1]² (pi-Base space S000041, Counterexample #48 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000041))

### `MATH-147` — topology_right_ray_reals_separation_hyperconnected (`PRIMARY`)
- **DON'T:** NEVER assume that a second-countable, T0, and connected topology on ℝ has closed singletons (T1), disjoint open neighborhoods (T2), or compact covers.
- **WHEN:** Working with one-sided ray topologies on ℝ generated by basic open sets B_y = {x ∈ ℝ : y < x}.
- **WHY:** Any two nonempty basic open sets B_{y₁} and B_{y₂} intersect in B_{max(y₁,y₂)} ≠ ∅, making the space hyperconnected and blocking Hausdorff (T2) separation. For any x < y, every open set B_z containing x has z < x < y and therefore also contains y, so cl({y}) = (-∞, y] and T1 fails; simultaneously, the countable open cover {B_{-n} : n ∈ ℕ} has no finite subcover, so compactness also fails despite second-countability from rational endpoints.
- **PROOF:** Right ray topology on the reals (pi-Base space S000042, Counterexample #50 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000042))

### `MATH-148` — topology_sorgenfrey_line_second_countable_metrizable (`PRIMARY`)
- **DON'T:** NEVER assume that a separable, first-countable, zero-dimensional, and normal space is second-countable or metrizable.
- **WHEN:** Checking metrizability or second-countability on half-open interval topologies like ℝ with basis {[a,b) : a,b ∈ ℝ}.
- **WHY:** Although ℚ is dense (separable), {[x, x+1/n) : n ≥ 1} is a countable local basis (first-countable), and every basic [a,b) is clopen (zero-dimensional), any basis B must contain for each x ∈ ℝ a basic open set B_x ⊆ [x, x+1) with x ∈ B_x, forcing min(B_x) = x. Injectivity of x ↦ B_x across uncountably many reals proves no countable basis exists, blocking second-countability and therefore metrizability (since separable metrizable spaces are second-countable).
- **PROOF:** Sorgenfrey line / Right half-open interval topology (pi-Base space S000043, Counterexample #51 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000043))

### `MATH-149` — topology_sorgenfrey_line_local_compactness (`PRIMARY`)
- **DON'T:** NEVER assume that a separable, normal, zero-dimensional topology on ℝ built from bounded half-open intervals [a,b) is locally compact.
- **WHEN:** Reasoning about compact neighborhoods on ℝ equipped with the lower-limit basis {[a,b) : a < b}.
- **WHY:** Every neighborhood of x contains a basic interval [x,b) with b > x, and [x,b) is closed because its complement (-∞,x) ∪ [b,∞) is open. Yet any interval [a,b) with a < b is covered by the strictly increasing countable open family {[a, b - 1/n) : n ≥ 1, a < b - 1/n} with no finite subcover, so no [a,b) is compact and any larger compact set containing [x,b) would make its closed subset [x,b) compact—proving no point has a compact neighborhood.
- **PROOF:** Sorgenfrey line / Right half-open interval topology (pi-Base space S000043, Counterexample #51 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000043))

### `MATH-150` — topology_nested_interval_compactness_fip (`PRIMARY`)
- **DON'T:** NEVER assume that a locally compact, second-countable, hyperconnected, and ultraconnected space—or one where every finite family of nonempty closed sets intersects—is compact or T0.
- **WHEN:** Testing compactness or separation on countable nested topologies like (0,1) with open sets {∅, X} ∪ {(0, n/(n+1)) : n ≥ 1}.
- **WHY:** Every x ∈ (0,1) has a compact open neighborhood (0, n/(n+1)) (any open cover contains some (0, m/(m+1)) with m ≥ n or X, yielding a 1-set subcover), and every finite family of nonempty closed sets [n/(n+1), 1) has nonempty intersection (ultraconnected). Yet {(0, n/(n+1)) : n ≥ 1} covers (0,1) with no finite subcover (equivalently, ⋂_n [n/(n+1), 1) = ∅ despite the finite intersection property), failing compactness; meanwhile all points in (0, 1/2) share identical open neighborhoods, failing T0.
- **PROOF:** Nested interval topology (pi-Base space S000044, Counterexample #52 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000044))

### `MATH-151` — topology_overlapping_interval_t0_hyperconnected_vs_t1_ultraconnected (`PRIMARY`)
- **DON'T:** NEVER assume that a compact, second-countable, path-connected, T0, and hyperconnected space is T1, Hausdorff, or ultraconnected.
- **WHEN:** Working with topologies on [-1,1] generated by overlapping rays [-1,b) (b > 0) and (a,1] (a < 0) that all contain a shared interior point 0.
- **WHY:** Because the topology is coarser than Euclidean [-1,1], it inherits compactness and path-connectedness, and T0 holds via (x,1] for x < y ≤ 0 and [-1,y) for 0 ≤ x < y. However, every subbasic set contains 0, so every nonempty open set contains 0—making the space hyperconnected and {0} dense, which breaks T1 and T2—while the complements [-1, -1/2] of (-1/2, 1] and [1/2, 1] of [-1, 1/2) are disjoint nonempty closed sets, proving hyperconnected spaces need not be ultraconnected.
- **PROOF:** Overlapping interval topology (pi-Base space S000045, Counterexample #53 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000045))

### `MATH-152` — topology_separation_regular_closure (`PRIMARY`)
- **DON'T:** DO NOT assume disjoint open neighborhoods O_a and O_b of distinct points automatically have disjoint closures, or that regularity gives disjoint closed neighborhoods without T2 separation
- **WHEN:** When proving two distinct points a, b in a regular (T_3) topological space admit neighborhoods with disjoint closures
- **WHY:** Disjoint open sets O_a and O_b only guarantee a is outside cl(O_b), not that cl(O_a) misses cl(O_b); you must first rely on T_3 implying T_2 to obtain disjoint open O_a, O_b so that a not-in cl(O_b), and then invoke regularity on a and the closed set cl(O_b) to shrink O_a to an open U with cl(U) disjoint from cl(O_b).
- **PROOF:** pi-Base Theorem T000033 (Counterexamples in Topology, zb:0386.54001 Fig. 1) ([source](https://github.com/pi-base/data/blob/main/theorems/T000033.md))

### `MATH-153` — topology_urysohn_preimage_gap (`PRIMARY`)
- **DON'T:** DO NOT partition [0,1] at a single midpoint like [0, 1/2) and (1/2, 1] when pulling back open sets from a continuous function f: X -> [0,1] to get disjoint closures
- **WHEN:** When using complete regularity (T_{3.5}, f(a)=0 and f(B)={1}) to construct open neighborhoods of a and closed B with disjoint closures
- **WHY:** Adjacent half-open intervals meeting at 1/2 allow boundary points in f^{-1}(1/2) to belong to the closures of both preimages; separating the preimages by a positive closed buffer—taking f^{-1}([0, 1/3)) and f^{-1}((2/3, 1])—ensures their closures lie inside disjoint closed sets f^{-1}([0, 1/3]) and f^{-1}([2/3, 1]).
- **PROOF:** pi-Base Theorem T000035 (Counterexamples in Topology, zb:0386.54001 Fig. 1) ([source](https://github.com/pi-base/data/blob/main/theorems/T000035.md))

### `MATH-154` — topology_ultraconnected_step_path (`PRIMARY`)
- **DON'T:** NEVER assume an ultraconnected space can fail to be path-connected or that a continuous path f: [0,1] -> X cannot be a three-value piecewise-constant step map
- **WHEN:** When checking path-connectedness or continuity of maps [0,1] -> X into a non-Hausdorff ultraconnected space where cl({a}) intersects cl({b})
- **WHY:** Because any two points a, b in an ultraconnected space satisfy cl({a}) intersect cl({b}) != empty, picking p in the intersection lets f([0, 1/2))={a}, f(1/2)=p, f((1/2, 1])={b} be continuous: every open neighborhood of p must contain both a and b, so every open set's preimage is [0,1], [0, 1/2), (1/2, 1], or empty.
- **PROOF:** pi-Base Theorem T000038 (Counterexamples in Topology, zb:0386.54001 p. 29) ([source](https://github.com/pi-base/data/blob/main/theorems/T000038.md))

### `MATH-155` — topology_scattered_t1_connectedness (`PRIMARY`)
- **DON'T:** DO NOT omit the T_1 separation hypothesis when claiming a scattered topological space has no nontrivial connected subsets or that nontrivial connected subsets are dense-in-itself
- **WHEN:** When deducing total disconnectedness (absence of nontrivial connected subsets) from the scattered property of a topological space X
- **WHY:** The proof that a scattered space cannot hold a nontrivial connected subset relies on the T_1 fact that any nontrivial connected subset is dense-in-itself; without T_1, singletons need not be closed, allowing isolated points inside a subset without disconnecting it.
- **PROOF:** pi-Base Theorem T000043 (Counterexamples in Topology, zb:0386.54001 Fig. 9) ([source](https://github.com/pi-base/data/blob/main/theorems/T000043.md))

### `MATH-156` — topology_clopen_closure_hausdorff_separation (`PRIMARY`)
- **DON'T:** DO NOT assume closures of open sets being clopen (P000049) suffices for total separation (P000048) without also requiring the space to be Hausdorff (P000003)
- **WHEN:** When constructing a clopen set cl(U_x) containing x and excluding y from an open neighborhood U_x of x
- **WHY:** Even if cl(U_x) is clopen by P000049, cl(U_x) will still swallow a distinct point y unless y is bounded away from U_x by an open neighborhood U_y disjoint from U_x; Hausdorffness (P000003) provides disjoint U_x and U_y so that y not-in cl(U_x).
- **PROOF:** pi-Base Theorem T000045 (Counterexamples in Topology, zb:0386.54001 Fig. 9) ([source](https://github.com/pi-base/data/blob/main/theorems/T000045.md))

### `MATH-157` — topology_totally_separated_subspaces (`PRIMARY`)
- **DON'T:** NEVER search for or assume the existence of a multi-point connected subset C inside a totally separated space X
- **WHEN:** When analyzing connected components or subspaces C containing at least two distinct points x, y in a totally separated ambient space X
- **WHY:** Total separation provides a global clopen separation X = U union V with x in U and y in V, which intersects C into nonempty disjoint relatively open subsets (C intersect U) and (C intersect V) whose union is C, immediately disconnecting C.
- **PROOF:** pi-Base Theorem T000046 (Counterexamples in Topology, zb:0386.54001 Fig. 9) ([source](https://github.com/pi-base/data/blob/main/theorems/T000046.md))

### `MATH-158` — topology_clopen_indicator_continuity (`PRIMARY`)
- **DON'T:** DO NOT assume separating points by a continuous real-valued function f: X -> [0,1] requires Urysohn-style intermediate values or normality in a totally separated space
- **WHEN:** When constructing a continuous function f: X -> [0,1] with f(a)=0 and f(b)=1 in a totally separated space
- **WHY:** Because total separation partitions X into disjoint open (hence clopen) sets U and V with a in U and b in V and X = U union V, the binary indicator f(U)={0} and f(V)={1} is already continuous without needing connected transitions or normality.
- **PROOF:** pi-Base Theorem T000048 (Counterexamples in Topology, zb:0386.54001 Fig. 9) ([source](https://github.com/pi-base/data/blob/main/theorems/T000048.md))

### `MATH-159` — topology_separable_hausdorff_cardinality_bound (`PRIMARY`)
- **DON'T:** NEVER attempt to construct a separable Hausdorff space with cardinality exceeding 2^(2^aleph_0), and DO NOT apply the Phi(x)(A) neighborhood-trace embedding without Hausdorffness
- **WHEN:** When bounding the size of a space X having a countable dense subset D via the trace map Phi: X -> 2^P(D) defined by Phi(x)(A)=1 iff A = D intersect U_x
- **WHY:** Hausdorffness forces distinct points x, y to have disjoint open neighborhoods U_x, U_y whose dense traces D intersect U_x and D intersect U_y differ, making Phi injective into 2^P(D) of cardinality 2^(2^aleph_0); without Hausdorffness, distinct points can share identical neighborhood traces on D and break injectivity.
- **PROOF:** pi-Base Theorem T000050 (Counterexamples in Topology, zb:0386.54001 p. 26) ([source](https://github.com/pi-base/data/blob/main/theorems/T000050.md))

### `MATH-160` — topology_hyperconnected_open_subsets (`PRIMARY`)
- **DON'T:** DO NOT assume an open subset of a hyperconnected space can be disconnected or partitioned into disjoint nonempty open pieces
- **WHEN:** When analyzing open subspaces U subset X or local disconnection properties inside a hyperconnected topological space X
- **WHY:** Any two nonempty relatively open subsets of an open set U are also nonempty open subsets of the ambient hyperconnected space X, so they cannot be disjoint; consequently every open subset of a hyperconnected space is necessarily connected.
- **PROOF:** pi-Base Theorem T000051 (Counterexamples in Topology, zb:0386.54001 p. 26) ([source](https://github.com/pi-base/data/blob/main/theorems/T000051.md))

### `MATH-161` — topology_totally_disconnected_singleton_edge (`PRIMARY`)
- **DON'T:** NEVER assert that a totally disconnected space is disconnected without explicitly excluding the one-point (singleton) space
- **WHEN:** When formalizing or applying the implication from total disconnectedness (P000047) to non-connectedness (P000036: false)
- **WHY:** A singleton space has no nontrivial connected subsets and is therefore vacuously totally disconnected, yet it has only one connected component and remains connected, breaking the implication unless non-singleton cardinality (P000125) is added.
- **PROOF:** pi-Base Theorem T000052 (Counterexamples in Topology, zb:0386.54001 p. 32) ([source](https://github.com/pi-base/data/blob/main/theorems/T000052.md))

### `MATH-162` — topology_zero_dimensional_complete_regularity (`PRIMARY`)
- **DON'T:** DO NOT assume Urysohn's lemma or normality is needed to upgrade regularity to complete regularity in a zero-dimensional topological space
- **WHEN:** When separating a point x from a closed complement X \ U by a continuous [0,1]-valued function in a zero-dimensional space X
- **WHY:** Zero-dimensionality directly yields a clopen neighborhood V with x in V subset U, and the two-valued function equal to 0 on V and 1 on X \ V is automatically continuous because both V and X \ V are open, achieving complete regularity without normality.
- **PROOF:** pi-Base Theorem T000054 (Counterexamples in Topology, zb:0386.54001 p. 33) ([source](https://github.com/pi-base/data/blob/main/theorems/T000054.md))

### `MATH-163` — ring_theory_epimorphisms (`PRIMARY`)
- **DON'T:** DO NOT assume an epimorphism in the category of rings must be a surjective homomorphism.
- **WHEN:** Working with categorical epimorphisms (right-cancellable morphisms) in the category of unital rings.
- **WHY:** The inclusion of the integers into the rationals is a non-surjective epimorphism because any two ring homomorphisms out of the rationals that agree on the integers must assign identical inverses to nonzero integers and therefore coincide everywhere.
- **PROOF:** Inclusion Z -> Q in the category of unital rings (MathOverflow: Counterexamples in algebra?) ([source](https://mathoverflow.net/questions/29006/counterexamples-in-algebra))

### `MATH-164` — incompressible_euler_weak_solutions (`PRIMARY`)
- **DON'T:** DO NOT assume L^2 weak solutions to the 2D incompressible Euler equations are unique or preserve zero initial data.
- **WHEN:** Analyzing weak solutions u(x,t) in L^2(R^2 x R) to the 2D incompressible Euler PDE without additional regularity or admissibility criteria.
- **WHY:** Without stronger regularity constraints, weak solutions can spontaneously nucleate from rest and vanish again: Scheffer constructed a nontrivial L^2 weak solution to 2D incompressible Euler with compact support inside |x|^2 + |t|^2 <= 1, meaning u is identically zero for t < -1, becomes nonzero around t = 0, and vanishes identically again for t > 1.
- **PROOF:** V. Scheffer, "An inviscid flow with compact support in space-time", Journal of Geometric Analysis, vol. 3 (1993), pp. 343-401 ([source](https://mathoverflow.net/questions/68680/counterexamples-in-pde))

### `MATH-165` — discrete_geometry_cube_tilings (`PRIMARY`)
- **DON'T:** NEVER extrapolate low-dimensional face-sharing guarantees in unit-cube tilings of R^n to dimensions n >= 8.
- **WHEN:** Studying Keller's conjecture or assuming any tiling of R^n by unit cubes must contain two cubes sharing a full (n-1)-dimensional face.
- **WHY:** Dimension-dependent obstructions change qualitatively at dimension 8: every unit-cube tiling of R^n contains a face-sharing pair for all n <= 6 (and for n = 7 via the 2019 computer-assisted proof arXiv:1910.03740), yet Keller's conjecture fails for all n >= 8, where tilings exist with no two cubes sharing a full face.
- **PROOF:** Disproof of Keller's conjecture for n >= 8 vs affirmative resolution for n <= 7 (arXiv:1910.03740; MathOverflow: Results true in a dimension and false for higher dimensions) ([source](https://mathoverflow.net/questions/180846/results-true-in-a-dimension-and-false-for-higher-dimensions))

### `MATH-166` — algebraic_topology_singular_homology (`PRIMARY`)
- **DON'T:** DO NOT assume the singular homology groups H_k(X) of a compact subset X of R^{n+1} vanish for k > n + 1 when n >= 2.
- **WHEN:** Computing singular homology of non-manifold or infinitely wild compact subspaces embedded in Euclidean space R^{n+1} with n >= 2.
- **WHY:** Local topological wildness at an accumulation point breaks dimensional vanishing bounds: the n-dimensional Hawaiian earring H_n = union_{k=1}^infty S(k) in R^{n+1} (spheres of radius 1/(2k) centered at (1/(2k))e_1) for n >= 2 is compact yet possesses nonzero singular homology in arbitrarily high dimensions.
- **PROOF:** Barratt and Milnor, "An Example of Anomalous Singular Homology" (n-dimensional Hawaiian earring in R^{n+1}, n >= 2) ([source](https://mathoverflow.net/questions/189323/can-a-subset-of-the-plane-have-nontrivial-h-2-or-pi-2))

### `MATH-167` — differential_equations_riemann_hilbert (`PRIMARY`)
- **DON'T:** DO NOT assume a conjecture or PDE existence result proven generically (on a dense G_delta set) or in dimension 2 holds for all n >= 3.
- **WHEN:** Solving the Riemann-Hilbert problem (constructing a Fuchsian system w' = A(z)w on the Riemann sphere with prescribed poles a_j and monodromy) in rank n >= 3.
- **WHY:** Counterexamples can reside on a positive-codimension locus missed by generic arguments: Plemelj (1908) proved existence for generic monodromy, and existence holds for n = 2 or whenever at least one monodromy matrix is diagonalizable, yet Bolibrukh (1989) constructed a 3 x 3 counterexample with m = 4 singularities (and counterexamples exist for every n >= 3) where no Fuchsian system realizes the monodromy.
- **PROOF:** A. A. Bolibrukh, "The Riemann-Hilbert problem on the complex projective line", Mat. Zametki 46 (1989), no. 3, 118-120 ([source](https://mathoverflow.net/questions/368606/counterexamples-against-all-odds))

### `MATH-168` — real_analysis_leibniz_integral_rule (`PRIMARY`)
- **DON'T:** DO NOT equate d/dx integral(f(x,y) dy) with integral(df/dx(x,y) dy) at a point merely because both expressions exist and are finite.
- **WHEN:** Differentiating under the integral sign on a bounded domain (e.g., y in [-1, 1]) without verifying absolute continuity in x and integrability or domination of df/dx.
- **WHY:** Pointwise existence of both sides fails to prevent a boundary-layer mass shift from escaping the pointwise partial derivative: for f(x,y) = sgn(x)(x^2 - y^2)/x^2 on 0 < |y| < |x| and 0 otherwise, integral_{-1}^1 f(x,y) dy = 4x/3 yields derivative 4/3 at x = 0, whereas df/dx(0,y) = 0 identically for all y, giving integral 0.
- **PROOF:** Piecewise rational counterexample f(x,y) = sgn(x)(x^2-y^2)/x^2 on 0 < |y| < |x| (MathOverflow: Counterexamples to differentiation under integral sign?) ([source](https://mathoverflow.net/questions/105769/counterexamples-to-differentiation-under-integral-sign))

### `MATH-169` — differential_topology_sards_theorem (`PRIMARY`)
- **DON'T:** NEVER apply Sard's theorem to conclude that the critical values of a C^1 function f: R^2 -> R have Lebesgue measure zero.
- **WHEN:** Working with maps f: R^n -> R^m whose smoothness falls below the Sard threshold C^k with k > max(n - m, 0), specifically C^1 maps from R^2 to R.
- **WHY:** Because the Koch curve parametrization kappa: [0,1] -> K subset R^2 is alpha-Holder with alpha = log(3)/log(4) < 1, its inverse phi: K -> [0,1] is (1/alpha)-Holder with exponent > 1 and satisfies |phi(x) - phi(y)| = o(|x - y|) uniformly on K. By the C^1 Whitney extension theorem with the zero gradient field on K, phi extends to a C^1 map f: R^2 -> R whose critical points include all of K and whose critical values contain the full interval [0,1] of positive measure.
- **PROOF:** Whitney C^1 extension of the inverse Koch curve parametrization (MathOverflow: A counterexample for Sard's theorem in C^1 regularity) ([source](https://mathoverflow.net/questions/258141/a-counterexample-for-sards-theorem-in-c1-regularity))

### `MATH-170` — group_theory_commensurability (`PRIMARY`)
- **DON'T:** DO NOT assume a subgroup K of finite index in both H_1 and H_2 contains a finite-index subgroup simultaneously normal in both H_1 and H_2.
- **WHEN:** Analyzing a commensurated pair of subgroups H_1, H_2 inside an ambient group G with K <= H_1 intersect H_2 of finite index in each.
- **WHY:** Although each H_i alone admits a finite-index normal core of K in H_i, intersecting cores across both groups forces normality in the generated group <H_1, H_2>. In the simple group G = PSL_d(Q_p), taking maximal open profinite subgroups H_1 = PSL_d(Z_p) and a distinct conjugate H_2 = H_1^g yields finite-index K = H_1 intersect H_2 in both, yet <H_1, H_2> = G is simple, so K contains no nontrivial normal subgroup of <H_1, H_2>.
- **PROOF:** Maximal compact open subgroups H_1 = PSL_d(Z_p) and H_2 = H_1^g in simple PSL_d(Q_p) (MathOverflow: Existence of simultaneously normal finite index subgroups) ([source](https://mathoverflow.net/questions/34592/existence-of-simultaneously-normal-finite-index-subgroups))

### `MATH-171` — algebraic_number_theory_invariants (`PRIMARY`)
- **DON'T:** DO NOT treat the triple (degree, class number, discriminant) as a complete isomorphism invariant for number fields.
- **WHEN:** Classifying or distinguishing algebraic number fields, even at low degree (degree 4) and class number 1.
- **WHY:** Multiple non-isomorphic number fields can share the exact same degree, class number, and discriminant while differing in finer arithmetic invariants such as their regulators and splitting fields. Specifically, John Jones's number field tables show that the three quartic fields defined by x^4 - 6, x^4 - 24, and x^4 - 12x^2 - 16x + 12 all have degree 4, class number 1, and discriminant -2^{11} * 3^3 yet are pairwise non-isomorphic.
- **PROOF:** Quartic fields defined by x^4-6, x^4-24, and x^4-12x^2-16x+12 in John Jones's number field tables (MathOverflow: Are there two non-isomorphic number fields with the same degree, class number and discriminant?) ([source](https://mathoverflow.net/questions/3448/are-there-two-non-isomorphic-number-fields-with-the-same-degree-class-number-an))

### `MATH-172` — diophantine_geometry_even_curves (`PRIMARY`)
- **DON'T:** DO NOT assume pairwise distinctness of x-coordinates alpha_i != alpha_j suffices when the auxiliary variety depends only on alpha_i^2.
- **WHEN:** Bounding Mordell-Weil ranks or ruling out low-genus curves on determinantal auxiliary varieties W_n associated with even-degree models y^2 = ax^4 + bx^2 + c.
- **WHY:** When the defining determinantal equations of W_n depend strictly on even powers alpha_i^2 and alpha_i^4, opposite pairs alpha_i = -alpha_j satisfy alpha_i != alpha_j yet collapse to identical columns (alpha_i^2 = alpha_j^2), introducing extra genus-0 curves on W_n and invalidating boundedness arguments that omit the stronger hypothesis alpha_i^2 != alpha_j^2.
- **PROOF:** Counterexample to Theorem 4.2 and Theorem 1.3 on y^2 = ax^4 + bx^2 + c via alpha_i^2 = alpha_j^2 degeneracy (MathOverflow: Possible counterexample to a theorem assuming Lang's conjecture) ([source](https://mathoverflow.net/questions/164495/possible-counterexample-to-a-theorem-assuming-langs-conjecture))

### `MATH-173` — nonlinear_causality (`PRIMARY`)
- **DON'T:** NEVER conclude absence of causality from zero Pearson correlation when the underlying mechanism can be nonlinear or symmetric.
- **WHEN:** Screening pairwise causal relationships between continuous variables X and Y using Pearson correlation.
- **WHY:** Pearson correlation only detects linear co-variation; when Y is a symmetric nonlinear function of X (such as a parabola with or without noise), positive and negative slopes cancel so Cov(X, Y) = 0 despite X fully causing Y and sharing high mutual information.
- **PROOF:** Parabolic Y = f(X) counterexample demonstrating zero linear correlation alongside high mutual information under full causation ([source](https://stats.stackexchange.com/questions/26300/does-causation-imply-correlation))

### `MATH-174` — structural_causal_models (`PRIMARY`)
- **DON'T:** NEVER treat an observational regression expectation E[Y | X] as equivalent to an interventional causal effect E[Y | do(X)].
- **WHEN:** Fitting linear regressions on observational multivariate normal data (Y, X, Z) to predict the effect of an intervention on X.
- **WHY:** A joint probability distribution uniquely defines every symmetric conditional expectation—E[Y | X], E[X | Y], E[Y | X, Z], and E[Z | Y, X]—without encoding causal direction; regression captures statistical constraints on observed densities, whereas interventional effects require asymmetric structural equations.
- **PROOF:** Multivariate normal (Y, X, Z) conditional expectation symmetry versus linear structural equation model (SEM) asymmetry ([source](https://stats.stackexchange.com/questions/376920/the-book-of-why-by-judea-pearl-why-is-he-bashing-statistics))

### `MATH-175` — control_systems_causality (`PRIMARY`)
- **DON'T:** NEVER infer the absence of causal influence from zero correlation when observing an actively controlled or regulated system.
- **WHEN:** Evaluating observational correlations involving a state variable maintained near a target setpoint by a controller.
- **WHY:** Successful regulation requires strong causal actuation to cancel external disturbances and hold the target variable constant; because a constant quantity has zero variance, its correlation with both the disturbances and the control inputs driving it vanishes precisely because causality is active.
- **PROOF:** Feedback-controlled system counterexample where active regulation holds the output constant and drives correlation with its causal drivers to zero ([source](https://stats.stackexchange.com/questions/221936/does-no-correlation-imply-no-causality))

### `MATH-176` — graphical_models (`PRIMARY`)
- **DON'T:** NEVER claim a unique causal DAG direction purely from observational conditional independencies within a Markov equivalence class.
- **WHEN:** Inferring causal edge orientations over variables A, B, and C from passive observational data via d-separation.
- **WHY:** The three distinct DAGs A -> B -> C, A <- B -> C, and A <- B <- C entail the exact same d-separation statement (A independent of C given B) and induce identical observational probability distributions, leaving causal interpretations indistinguishable without interventional experiments or prior structural knowledge.
- **PROOF:** Markov equivalence of A -> B -> C, A <- B -> C, and A <- B <- C sharing d-separation (A indep C | B) and Dawid's "Beware of the DAG" ([source](https://stats.stackexchange.com/questions/26437/criticism-of-pearls-theory-of-causality))

### `MATH-182` — model_selection_cv (`PRIMARY`)
- **DON'T:** NEVER use leave-one-out cross-validation (LOO-CV) for consistent true-model selection or causal mechanism discovery.
- **WHEN:** Using cross-validation to select variables for recovering the true linear data-generating model rather than minimizing prediction error.
- **WHY:** LOO-CV is asymptotically equivalent to AIC (Stone 1977) and optimizes predictive efficiency rather than model-selection consistency, whereas consistent linear model selection requires leave-k-out CV with k/n -> 1 as n -> infinity (Shao 1993); furthermore, even consistent CV only identifies predictive correlation, not causal direction.
- **PROOF:** Stone (1977) LOO-CV/AIC asymptotic equivalence vs. Shao (1993) "Linear Model Selection by Cross-Validation" requiring k/n -> 1 ([source](https://stats.stackexchange.com/questions/3893/can-cross-validation-be-used-for-causal-inference))

### `MATH-183` — causal_faithfulness (`PRIMARY`)
- **DON'T:** NEVER deduce zero interventional effect P(Y | do(X)) = P(Y) from exact marginal statistical independence P(Y | X) = P(Y).
- **WHEN:** Testing whether X causes Y by checking marginal statistical independence in a multivariate normal structural system with confounders.
- **WHY:** A direct causal effect X -> Y of strength b and a backdoor path X <- Z -> Y of product ac can cancel exactly so Cov(X, Y) = b - ac = 0; under joint normality this yields exact independence P(Y | X) = P(Y) even though intervening on X shifts the mean via E[Y | do(X=x)] = bx.
- **PROOF:** Multivariate normal unfaithfulness counterexample (a=0.2, b=0.1, c=0.5 yielding Cov(x,y) = b - ac = 0 while E[Y|do(x)] = 0.1x) ([source](https://stats.stackexchange.com/questions/357255/does-statistical-independence-mean-lack-of-causation))

### `MATH-184` — counterfactual_causality (`PRIMARY`)
- **DON'T:** NEVER conclude absence of individual counterfactual causation from a null population-level interventional effect P(Y | do(x)) = P(Y).
- **WHEN:** Inferring individual-level causal irrelevance after observing that intervening on X leaves the marginal population distribution of Y unchanged.
- **WHY:** Associations, interventions, and counterfactuals form a strict causal hierarchy where invariance at the interventional rung does not imply counterfactual invariance; opposing individual responses to X can cancel in aggregate so P(Y | do(x)) = P(Y) holds while every unit's outcome Y would differ under counterfactual X.
- **PROOF:** Pearl's three-level causal hierarchy separation between interventional invariance P(Y | do(x)) = P(Y) and individual counterfactual dependence ([source](https://stats.stackexchange.com/questions/357255/does-statistical-independence-mean-lack-of-causation))

### `MATH-185` — causal_mediation_identification (`PRIMARY`)
- **DON'T:** NEVER use standard regression to decompose direct and indirect causal effects when unobserved subject differences confound both the mediator and the outcome.
- **WHEN:** Analyzing observational mediation problems with three variables where unmeasured traits plausibly drive both mediator selection and final outcome.
- **WHY:** Conditioning on the mediator opens confounding paths through unmeasured applicant differences that jointly affect department choice and admission probability, rendering direct and indirect effect decompositions unidentifiable and misleading policy.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) on 1970s graduate admissions gender discrimination, showing standard regression estimates the total effect but cannot separate direct and indirect effects due to unobserved applicant confounders. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-187` — ordered_categorical_metric_scaling (`PRIMARY`)
- **DON'T:** DO NOT model ordered categorical ratings such as 1-to-7 survey scales as metric continuous outcomes with equal intervals between adjacent values.
- **WHEN:** Estimating treatment effects on bounded Likert or ordinal judgment scales where stimuli shift responses between middle and extreme categories.
- **WHY:** Adjacent numerical steps carry unequal psychological distances—shifting a respondent from neutral 4 to 5 takes far less stimulus change than pushing from 6 to ceiling 7—so equal-interval regression systematically distorts effect sizes across the scale.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) on analyzing 9,930 moral appropriateness ratings (1-to-7 scale) across 30 trolley scenarios. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-188` — ordered_categorical_cumulative_link (`PRIMARY`)
- **DON'T:** DO NOT model ordered discrete responses as unordered nominal categories without imposing a cumulative probability structure across response levels.
- **WHEN:** Converting discrete ranked survey counts whose raw histogram peaks sharply in the middle into a probability distribution for statistical inference.
- **WHY:** Unordered categorical models discard the ordering constraint while raw frequency bars fail to match any standard probability distribution due to midpoint piling; stacking responses cumulatively restores the monotonic structure required for valid inference.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) contrasting unordered categories (cat, dog, chicken) against 1-to-7 trolley ratings that must be stacked cumulatively for valid inference. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-190` — experimental_competing_causes_precision (`PRIMARY`)
- **DON'T:** DO NOT omit strong competing non-confounding causes from an experimental model merely because randomized treatment assignment prevents confounding.
- **WHEN:** Estimating causal treatment effects in factorial experiments where story elements or subject traits strongly influence outcome variance.
- **WHY:** Although competing causes do not bias randomized treatment assignment, leaving them out dumps large deterministic variation into the residual error term, drowning out treatment precision and hiding structured individual variation.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) on including story identity and respondent demographics (age, gender, education) alongside randomized action, intention, and contact treatments in the trolley study. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-192` — spurious_correlation_causal_inference (`PRIMARY`)
- **DON'T:** NEVER infer causality from a high bivariate correlation—even exceeding 99%—or expect ad-hoc statistical stratification to purge spurious links.
- **WHEN:** Observing strong statistical associations in regional, cross-sectional, or time-series observational datasets without a causal graph.
- **WHY:** Real-world data contain abundant non-causal correlations generated by unmodeled historical or geographic forces, and McElreath notes that spurious links like Waffle House vs divorce rate remain stubbornly hard to remove through arbitrary variable stratification.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) citing Waffle House per capita vs state divorce rates and the 99.26% time-series correlation between Maine divorce rates and per capita margarine consumption. ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-193` — pearson_correlation_independence_trap (`PRIMARY`)
- **DON'T:** DO NOT treat Pearson linear correlation as a general measure of statistical association or equate zero correlation with statistical independence.
- **WHEN:** Screening pairs of variables for statistical dependence or residual association in empirical datasets with potentially non-linear relationships.
- **WHY:** Linear correlation only captures straight-line covariation, so non-linear dependencies can yield near-zero correlation even when knowing one variable provides strong information about the other.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) warning that correlation is "a very narrow and weird measure of association" that is purely linear and does not generalize well. ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-194` — statistical_model_without_scientific_model (`PRIMARY`)
- **DON'T:** NEVER interpret a statistical regression model without pairing it with a separate scientific causal model representing the underlying generative forces.
- **WHEN:** Moving from fitting associations in observational data to interpreting regression coefficients or deciding which variables to stratify by.
- **WHY:** Statistical models alone only summarize joint distributions and cannot distinguish causal paths from structural confounds like forks, pipes, colliders, and descendants, leading to reversed signs or spurious effect claims.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) arguing that no statistical model can be understood without a separate scientific model built from the four elemental confounds (fork, pipe, collider, descendant). ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-195` — causal_fork_unstratified_confounding (`PRIMARY`)
- **DON'T:** NEVER evaluate the association between X and Y without stratifying on common cause Z when both variables sit downstream of a causal fork (X <- Z -> Y).
- **WHEN:** Estimating the relationship between two variables X and Y that share an upstream common cause Z driving both their distributions.
- **WHY:** Shared influence from Z induces strong marginal statistical dependence between X and Y even when they are causally unrelated, whereas conditioning on Z blocks the fork and recovers conditional independence within each stratum of Z.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) demonstrating a 1,000-observation Bernoulli fork simulation (P=0.1 at Z=0, P=0.9 at Z=1) where marginal correlation between X and Y is 0.63 despite zero causal link, vanishing once stratified by Z. ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-197` — fork_deconfounding_independent_noise (`PRIMARY`)
- **DON'T:** DO NOT expect conditioning on common cause Z to deconfound a causal fork (X <- Z -> Y) unless X and Y possess independent unexplained noise variation (E_X, E_Y).
- **WHEN:** Stratifying by common cause Z in a causal fork to isolate and test the conditional independence or direct effect between X and Y.
- **WHY:** Stratifying by Z works by isolating independent residual variation from E_X and E_Y; if X and Y were deterministic copies of Z without independent noise, conditioning on Z would collapse all variation in X and make deconfounding impossible.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) adding independent error nodes E_X and E_Y to the fork DAG and explaining that independent variation within levels of Z is what allows analyses to deconfound X and Y. ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-198` — causal_inference_fork_confounding (`PRIMARY`)
- **DON'T:** DO NOT interpret a strong bivariate regression slope between two variables X and Y as causal without first stratifying by plausible common causes Z.
- **WHEN:** When fitting bivariate regressions on observational data (such as US state marriage rates vs. divorce rates) where an unmodeled third factor may drive both variables.
- **WHY:** In a fork DAG (X <- Z -> Y), X and Y are marginally dependent because they share common cause Z; fitting an unstratified regression attributes Z's joint effect to a spurious relationship between X and Y that disappears once you condition on Z.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 05 (Elemental Confounds): demonstrates on both Bernoulli and continuous variables that an unstratified regression line shows a strong positive slope between X and Y caused solely by a common cause Z (fork), which completely vanishes inside the Z=0 and Z=1 strata, as in US state marriage rate vs. divorce rate or Waffle House correlations. ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-199` — generalized_linear_models_interpretation (`PRIMARY`)
- **DON'T:** NEVER interpret raw parameters or slopes inside a generalized linear model directly as outcome-scale effects instead of pushing them out into predictions and contrasts.
- **WHEN:** When analyzing fitted generalized linear models (such as logistic or count models with non-linear link functions) and reading `precis` parameter tables.
- **WHY:** A GLM maps an additive linear combination of parameters through a non-linear link function to the observable outcome distribution, so individual parameters act like hidden gears whose isolated numerical values do not directly reflect the magnitude or behavior of predicted outcomes.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): compares GLM parameters and link functions to the internal gears and pulleys of Baron Kelvin's tide prediction engine, noting that staring at raw `precis` log-odds output obscures real effects unless you compute explicit outcome predictions and contrasts. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-200` — generalized_linear_models_marginal_effects (`PRIMARY`)
- **DON'T:** DO NOT assume a uniform 1-unit change in a predictor produces a uniform change in the predicted outcome anywhere along a generalized linear model's scale.
- **WHEN:** When predicting how a unit intervention or shift in a predictor variable x changes an outcome probability or rate in a generalized linear model.
- **WHY:** Because the link function is non-linear, the slope of the outcome with respect to x depends on the absolute baseline value of x; effects compress near floor/ceiling bounds (e.g., x = -2 to -1) and amplify in the steep middle regime (e.g., x = 0 to 1).
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): demonstrates on a logistic curve that shifting a predictor from -2 to -1 barely changes event probability, whereas a 1-unit shift from 0 to 1 produces a dramatically larger change in probability. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-201` — generalized_linear_models_interactions (`PRIMARY`)
- **DON'T:** NEVER treat predictors in an additive generalized linear model as non-interacting on the outcome scale when any predictor can push predictions toward 0 or 1.
- **WHEN:** When specifying or interpreting multi-predictor generalized linear models that omit explicit product interaction terms in the linear predictor.
- **WHY:** Even without explicit product terms in the linear predictor, passing the additive sum through a bounded non-linear link couples all predictors: once one variable pushes the expected outcome toward 0 or 1, the marginal effect of every other predictor is compressed toward zero.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): explains that a structural feature of GLMs is that all predictor variables interact automatically because any variable pushing the probability toward 0 or 1 alters the effect of every other predictor. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-202` — generalized_linear_models_uncertainty (`PRIMARY`)
- **DON'T:** DO NOT report or assume symmetric uncertainty intervals on the outcome scale for generalized linear model predictions.
- **WHEN:** When transforming parameter posterior distributions or standard errors into outcome-scale predictions and credible intervals in a generalized linear model.
- **WHY:** Symmetric uncertainty on the unconstrained linear/log-odds scale becomes skewed and bounded when mapped through a non-linear link function toward outcome limits like 0 or 1, causing symmetric outcome intervals to misrepresent tail risk and coverage.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): warns that pushing posterior parameter uncertainty through a GLM link function produces highly asymmetric predictive distributions that require explicit attention. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-204` — causal_inference_collider_bias (`PRIMARY`)
- **DON'T:** NEVER stratify or condition on a mediating choice variable (like department D or police stop Z) to isolate direct discrimination when an unobserved confound U affects both mediator and outcome.
- **WHEN:** When attempting to estimate a direct causal effect (e.g., gender bias in admissions or ethnic bias in police assault) by adjusting for an intermediate selection step (department choice or police stop) while ability or suspicion U is unmeasured.
- **WHY:** The mediator is a collider on the path from exposure to unobserved confound to outcome (G -> D <- U -> A); conditioning on the collider opens a non-causal backdoor path through U, inducing spurious correlation between G and U that offsets and hides true direct discrimination.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): proves via the grad admissions simulation (G -> D <- U -> A with 20% discrimination in Dept 2) and policing assault DAG (X -> Z <- U -> Y with unobserved 'acting suspicious' U) that conditioning on D or Z opens a non-causal collider path that masks real discrimination. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-205` — causal_inference_estimand_selection (`PRIMARY`)
- **DON'T:** DO NOT abandon estimating the total causal effect of an exposure just because a mediator-to-outcome path is confounded by an unmeasured variable U.
- **WHEN:** When deciding which causal estimand is identifiable from observational data where an unmeasured variable U confounds a mediator-to-outcome edge (D -> A).
- **WHY:** While the direct effect requiring stratification on D is ruined by collider bias through U, the unstratified model leaves the collider D closed; trying to 'control for everything' destroys an identifiable total-effect estimate by activating the unobserved confound.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): shows that even though unobserved ability U confounds the D -> A relationship, Model 1 (which omits D) still accurately estimates the total causal effect of gender G, whereas Model 2 (stratifying on D) becomes confounded. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-206` — causal_inference_compensatory_selection (`PRIMARY`)
- **DON'T:** DO NOT conclude a stratum is free of discrimination merely because disadvantaged-group members inside that stratum achieve high or equal success rates.
- **WHEN:** When comparing conditional outcome rates across subgroups inside a selective institution, department, or pipeline where applicants self-select based on private knowledge of their own qualifications.
- **WHY:** When disadvantaged individuals expect discrimination and only enter if they possess unusually high unmeasured ability U, the stratum's disadvantaged cohort is positively selected on U; their elevated ability compensates for the discrimination penalty and hides it in conditional averages.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): demonstrates that in Dept 2 (which imposes a 20% penalty on gender 1), high-ability gender-1 applicants still apply thinking they can overcome the barrier, making their average unobserved ability U higher than gender-2 applicants and raising their observed admission rate enough to mask the penalty. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-005` — causal-inference-and-statistics (`ENCYC`)
- **DON'T:** NEVER pool subgroup frequency data into a combined aggregate and interpret the resulting trend as causal without modeling confounding variables.
- **WHEN:** Analyzing multi-group observational or frequency data in social or medical statistics where unmodeled confounders vary across groups.
- **WHY:** A statistical trend that holds consistently within every individual subgroup can disappear or completely reverse direction when the groups are amalgamated, turning frequency correlations into false causal conclusions unless confounders and causal relations are explicitly modeled (e.g., via cluster analysis).
- **PROOF:** Simpson's paradox (Edward H. Simpson, 1951; earlier noted by Pearson, 1899, and Yule, 1903), famously demonstrated in the UC Berkeley graduate school admissions gender bias study where subgroup trends reversed upon aggregation. ([source](https://en.wikipedia.org/wiki/Simpson%27s_paradox))

### `MATH-011` — conditional_probability (`ENCYC`)
- **DON'T:** NEVER assign equal 50/50 probabilities to two remaining doors after a knowledgeable host deliberately opens an unchosen losing door.
- **WHEN:** Choosing between keeping an initial selection and switching after an informed host reveals a goat behind an unchosen door in a three-door setup.
- **WHY:** The initial 2/3 chance that the car is in the unchosen pair does not change when the host eliminates one unchosen goat door, concentrating the full 2/3 probability on the single unchosen unrevealed door; treating the final choice as a memoryless 50/50 pick discards the information added by the host's action.
- **PROOF:** Under standard Monty Hall rules (Steve Selvin 1975; Marilyn vos Savant 1990), switching yields a 2/3 probability of winning the car versus 1/3 for keeping the initial door. ([source](https://en.wikipedia.org/wiki/Monty_Hall_problem))

### `MATH-012` — conditional_probability (`ENCYC`)
- **DON'T:** DO NOT apply the 2/3 Monty Hall switching probability without verifying the exact protocol governing how the host and contestant choose doors.
- **WHEN:** Transferring the classic Monty Hall switching advantage to modified elimination games or real-world sequential reveal scenarios.
- **WHY:** The 2/3 posterior probability depends on host knowledge and non-random elimination of a known losing door; altering the host's selection rule changes what information the reveal carries and invalidates the 2/3 vs. 1/3 split.
- **PROOF:** The Monty Hall analysis explicitly notes that the 2/3 and 1/3 probabilities depend on specific assumptions about how the host and contestant choose their doors. ([source](https://en.wikipedia.org/wiki/Monty_Hall_problem))

### `MATH-014` — decision-theory-and-probability (`ENCYC`)
- **DON'T:** DO NOT use expected monetary value as the sole decision criterion for lotteries or betting schemes with unbounded doubling payoffs.
- **WHEN:** Valuing sequential-doubling or heavy-tailed gambles where theoretical expected payoff diverges despite finite real-world wealth and bounded counterparty capacity.
- **WHY:** Infinite expectation is driven by vanishingly improbable astronomical payouts that no real casino possesses enough money to sustain indefinitely and no rational participant prices linearly, causing naïve EV maximization to recommend absurd stakes.
- **PROOF:** St. Petersburg paradox (Nicolas Bernoulli, 1713; Daniel Bernoulli, 1738), where a coin-flip game starting at \$2 and doubling on each tails has infinite expected value yet commands only a small real-world entry price. ([source](https://en.wikipedia.org/wiki/St._Petersburg_paradox))

### `MATH-015` — decision-theory-and-statistical-estimation (`ENCYC`)
- **DON'T:** NEVER estimate three or more parameters separately when your objective is to minimize combined expected mean squared error across the parameter vector, even if the parameters are independent.
- **WHEN:** Simultaneously estimating a vector of n >= 3 unknown parameters where aggregate expected mean squared error is the evaluation metric.
- **WHY:** Optimizing combined MSE across n >= 3 dimensions differs fundamentally from optimizing each parameter's individual error independently, so separate estimators yield strictly higher expected combined MSE than a combined estimator.
- **PROOF:** Stein's example / Stein's phenomenon (Charles Stein, 1955), showing combined estimators strictly dominate separate estimation in expected MSE for n >= 3. ([source](https://en.wikipedia.org/wiki/Stein%27s_example))

### `MATH-016` — decision-theory-and-statistical-estimation (`ENCYC`)
- **DON'T:** DO NOT use a combined multi-parameter estimator when your actual objective is minimizing estimation error for a single individual parameter.
- **WHEN:** Estimating an individual parameter of specific interest from a multi-parameter problem rather than optimizing aggregate vector MSE.
- **WHY:** Because combined estimators trade off individual accuracy to reduce aggregate error across the vector, applying them when only one parameter matters does not help and yields worse accuracy on that individual parameter.
- **PROOF:** Stein's example (Charles Stein, 1955): combined estimators improve average MSE over n >= 3 parameters but perform worse when evaluating an individual parameter. ([source](https://en.wikipedia.org/wiki/Stein%27s_example))

### `MATH-017` — decision_theory (`ENCYC`)
- **DON'T:** NEVER evaluate whether to switch in the two-envelopes problem by treating the uninspected chosen envelope's value as fixed and assigning equal probabilities to doubling or halving it.
- **WHEN:** Applying expected-value decision analysis to swap between two symmetric, uninspected envelopes where one holds twice the money of the other.
- **WHY:** Treating the unknown selected amount as a fixed baseline with symmetric 2x and 0.5x outcomes creates an inconsistent expected-gain calculation that contradicts the underlying symmetry of the uninspected choice.
- **PROOF:** In the two envelopes (exchange) paradox, naive expected-value calculation claims switching risks halving the current amount to gain twice as much and is always beneficial, contradicting the exact symmetry of choosing between two identical uninspected envelopes. ([source](https://en.wikipedia.org/wiki/Two_envelopes_problem))

### `MATH-022` — empirical_distributions (`ENCYC`)
- **DON'T:** NEVER model leading significant digits in multi-order-of-magnitude natural datasets as uniformly distributed (~11.1% each) or statistically independent.
- **WHEN:** When analyzing numerical datasets spanning multiple orders of magnitude or generated by power-law processes (e.g., stock prices, populations, house prices, electricity bills, river lengths, street addresses).
- **WHY:** Quantities uniform on a logarithmic scale obey Benford's law rather than uniform digit frequencies: leading digit 1 occurs ~30% of the time and 9 occurs <5%. Moreover, the 1995 generalization to joint leading-n digit distributions establishes that significant digits are statistically dependent.
- **PROOF:** Benford's law gives ~30% frequency for leading digit 1 and <5% for 9 (vs. 11.1% uniform), and its 1995 joint leading-n digit corollary proves significant digits are statistically dependent. ([source](https://en.wikipedia.org/wiki/Benford%27s_law))

### `MATH-026` — game-theory-and-network-optimization (`ENCYC`)
- **DON'T:** NEVER add shortcut capacity or new links to a congested network under decentralized self-interested routing without verifying the resulting equilibrium flow.
- **WHEN:** Expanding road networks, electrical power grids, or routing topologies where individual agents independently select locally quickest paths.
- **WHY:** When every agent makes a self-interested optimal decision, the new shortcut is over-selected by too many users, shifting the flow equilibrium so that overall network travel time increases—meaning network performance can actually improve by removing edges rather than adding them.
- **PROOF:** Braess's paradox (Dietrich Braess, 1968; building on Arthur Cecil Pigou, 1920), corroborated by traffic networks, electrical power grids, and real-world cases where closing major roads improved traffic flow. ([source](https://en.wikipedia.org/wiki/Braess%27s_paradox))

### `MATH-028` — geometry (`ENCYC`)
- **DON'T:** NEVER assume an unbounded geometric solid with infinite surface area must have infinite volume, or that an infinitely long 2D figure must have infinite area.
- **WHEN:** Estimating volume or area bounds for infinitely extended geometric shapes or recursive subdivisions.
- **WHY:** Surface area (or length) and enclosed volume (or area) can behave differently in the infinite limit: cross-sectional dimensions can shrink fast enough for the enclosed integral or geometric series to converge while the boundary integral diverges.
- **PROOF:** Evangelista Torricelli (1643, De solido hyperbolico acuto) proved Gabriel's horn has infinite surface area yet finite volume, and Nicole Oresme (14th century) rearranged two squares of total area 2 via a geometric series into an infinitely long series of rectangles. ([source](https://en.wikipedia.org/wiki/Gabriel%27s_horn))

### `MATH-033` — harmonic-analysis-and-signal-processing (`ENCYC`)
- **DON'T:** DO NOT attempt to eliminate overshoot or ringing around a jump discontinuity by simply increasing the truncation order N of a partial Fourier series.
- **WHEN:** Approximating or reconstructing a piecewise continuously differentiable periodic function across a jump discontinuity using the Nth partial sum of its lowest constituent sinusoids.
- **WHY:** Although the infinite Fourier series converges almost everywhere, the peak oscillatory overshoot and undershoot adjacent to the jump do not decay to zero as N grows, instead converging to a persistent limit of approximately 9% of the full jump magnitude.
- **PROOF:** Gibbs phenomenon (Josiah Willard Gibbs), which causes ringing artifacts in signal processing and was initially mistaken by experimental physicists for measuring-apparatus imperfections. ([source](https://en.wikipedia.org/wiki/Gibbs_phenomenon))

### `MATH-034` — high-dimensional-data-and-machine-learning (`ENCYC`)
- **DON'T:** DO NOT rely on low-dimensional proximity or similarity-based grouping strategies to organize or search high-dimensional datasets.
- **WHEN:** Organizing, clustering, or querying high-dimensional databases where standard similarity-group detection is assumed to separate nearby from distant points.
- **WHY:** In high-dimensional sparse spaces, all objects appear sparse and mutually dissimilar in many ways, causing standard proximity-based grouping and search strategies to break down.
- **PROOF:** Curse of dimensionality in machine learning, data mining, and databases (Richard E. Bellman). ([source](https://en.wikipedia.org/wiki/Curse_of_dimensionality))

### `MATH-035` — high-dimensional-statistics-and-numerical-analysis (`ENCYC`)
- **DON'T:** DO NOT apply fixed or sub-exponential sample budgets when scaling numerical analysis, dynamic programming, or sampling tasks to higher dimensions.
- **WHEN:** Analyzing or sampling spaces where the number of datapoints is small relative to the intrinsic dimension of the data.
- **WHY:** Space volume expands so rapidly with dimension that fixed datasets become extremely sparse, forcing the sample count required for reliable results to grow exponentially with dimensionality.
- **PROOF:** Curse of dimensionality (coined by Richard E. Bellman in dynamic programming). ([source](https://en.wikipedia.org/wiki/Curse_of_dimensionality))

### `MATH-038` — infinite_series (`ENCYC`)
- **DON'T:** NEVER conclude an infinite series converges solely because its individual terms approach zero.
- **WHEN:** Testing convergence of an infinite series whose n-th term satisfies lim_{n->infty} a_n = 0.
- **WHY:** Terms approaching zero is only a necessary condition for convergence, not a sufficient one; partial sums can still fail to approach a finite limit and grow without bound.
- **PROOF:** The harmonic series 1 + 1/2 + 1/3 + 1/4 + 1/5 + ... = sum_{n=1}^infty 1/n has terms approaching zero yet diverges, as proven by Nicole Oresme. ([source](https://en.wikipedia.org/wiki/Divergent_series))

### `MATH-039` — infinite_series (`ENCYC`)
- **DON'T:** DO NOT treat a summability value (such as a Cesaro sum) as a standard partial-sum limit, or assume a summation method applies to every divergent series.
- **WHEN:** Assigning finite values to divergent series via averaging methods (e.g., Cesaro summation) or analytic continuation in specialized contexts.
- **WHY:** By definition a divergent series' sequence of partial sums has no finite limit, and a summability method is only a partial function that assigns values via averaging or continuation rather than partial-sum convergence.
- **PROOF:** Cesaro summation averages the partial sums of Grandi's divergent series 1 - 1 + 1 - 1 + ... to assign the value 1/2, and summation methods are defined only as partial functions from series to values. ([source](https://en.wikipedia.org/wiki/Divergent_series))

### `MATH-040` — infinite_series (`ENCYC`)
- **DON'T:** NEVER permute or reorder the summation of an infinite series of real numbers without first confirming that the series is absolutely convergent.
- **WHEN:** Rearranging terms of an infinite real series that converges conditionally (the series converges, but the sum of absolute values diverges).
- **WHY:** By the Riemann series theorem, a real series is unconditionally convergent if and only if it is absolutely convergent; any conditionally convergent real series can be permuted to converge to any arbitrary real number or to diverge.
- **PROOF:** The conditionally convergent series 1 - 1 + 1/2 - 1/2 + 1/3 - 1/3 + ... sums to 0 while its absolute values sum to infinity; rearranging it to two positive terms per negative term (1 + 1/2 - 1 + 1/3 + 1/4 - 1/2 + ...) changes its sum to ln(2). ([source](https://en.wikipedia.org/wiki/Riemann_series_theorem))

### `MATH-041` — inverse_problems (`ENCYC`)
- **DON'T:** NEVER assume a global optimization or inverse problem has solutions varying continuously with input parameters just because the objective function or forward PDE is smooth.
- **WHEN:** Reconstructing prior states via inverse problems (e.g., inverse heat equation) or tracking global optima as parameters vary.
- **WHY:** Smoothness of an objective or well-posedness of the forward model does not satisfy Hadamard's third well-posedness condition (continuous dependence on auxiliary conditions); tiny perturbations in final data or parameters can cause discontinuous or wildly amplified shifts in the recovered solution.
- **PROOF:** Under Jacques Hadamard's 1902 criteria, global optimization optima can jump discontinuously with objective parameters even when the objective is smooth, and the inverse heat equation is ill-posed because solutions are highly sensitive to changes in final temperature data. ([source](https://en.wikipedia.org/wiki/Well-posed_problem))

### `MATH-045` — logic_and_proof (`ENCYC`)
- **DON'T:** DO NOT apply conditional algebraic steps (such as factor cancellation) uniformly across symbolic expressions without checking for parameter values where a cancelled factor or divisor equals zero.
- **WHEN:** Deriving or verifying symbolic algebraic proofs where notation can conceal exceptional zero-divisor cases.
- **WHY:** Algebraic rules like cancellation are conditional operations valid only outside exceptional sets (nonzero divisors); hiding a zero value behind algebraic notation applies the rule outside its domain of validity and breaks logical soundness, enabling arbitrary false conclusions.
- **PROOF:** Classical mathematical fallacies embed a concealed division by zero inside otherwise valid algebraic deduction steps to produce spurious proofs of obvious contradictions. ([source](https://en.wikipedia.org/wiki/Mathematical_fallacy))

### `MATH-046` — mathematical_foundations (`ENCYC`)
- **DON'T:** NEVER treat "pathological" or "well-behaved" as formal mathematical properties or rely on them to exclude counterexamples in proofs.
- **WHEN:** Stating theorem hypotheses, classifying edge-case objects, or dismissing counterexamples because they seem unnatural.
- **WHY:** Neither "pathological" nor "well-behaved" has a rigorous mathematical definition; omitting explicit formal hypotheses in favor of informal intuition leaves proofs vulnerable to valid counterexamples that satisfy every stated axiom.
- **PROOF:** Mathematical literature uses "pathological" for intuition-violating phenomena and "well-behaved" or "nice" for intuition-matching ones only informally for teaching and research, with no strict mathematical definition. ([source](https://en.wikipedia.org/wiki/Pathological_%28mathematics%29))

### `MATH-047` — measure-theoretic-probability (`ENCYC`)
- **DON'T:** DO NOT treat conditional probability distributions conditioned on a probability-zero event (null set) as coordinate-invariant.
- **WHEN:** Conditioning a continuous probability distribution on a zero-probability lower-dimensional manifold (such as a great circle on a uniform unit sphere).
- **WHY:** Conditioning on a null set depends on the specific coordinate parameterization used to define the zero-probability slice, producing contradictory conditional densities on geometrically identical subsets.
- **PROOF:** Borel–Kolmogorov paradox (Émile Borel and Andrey Kolmogorov), where conditioning a uniform sphere on an equator (\varphi = 0) yields uniform f(\lambda \mid \varphi = 0) = 1/(2\pi) whereas conditioning on a meridian (\lambda = 0) yields non-uniform f(\varphi \mid \lambda = 0) = (1/2)\cos\varphi. ([source](https://en.wikipedia.org/wiki/Borel%E2%80%93Kolmogorov_paradox))

### `MATH-050` — number_theory (`ENCYC`)
- **DON'T:** DO NOT conclude that a universal number-theoretic inequality holds for all natural numbers solely because it passes empirical checks up to hundreds of millions.
- **WHEN:** When evaluating conjectures over all natural numbers n > 1 via finite computation (subject to the strong law of small numbers).
- **WHY:** Prime-factorization parity biases can persist across hundreds of millions of initial integers before reversing sign at larger scales. Pólya's problem—claiming at least half of natural numbers <= n have an odd number of prime factors counted with multiplicity—holds throughout vast small ranges yet fails universally.
- **PROOF:** Pólya's conjecture (1919) was disproved by C. Brian Haselgrove in 1958, with its smallest counterexample occurring at n = 906,150,257. ([source](https://en.wikipedia.org/wiki/P%C3%B3lya_conjecture))

### `MATH-051` — number_theory (`ENCYC`)
- **DON'T:** NEVER treat extensive finite computational verification of a number-theoretic inequality as proof that the bound holds for all integers.
- **WHEN:** Evaluating universal bounds on arithmetic functions (such as the Mertens function M(n)) supported only by numerical checks over finite prefixes.
- **WHY:** Finite computation cannot rule out counterexamples occurring at scales far beyond reachable numerical searches, causing empirically unviolated conjectures to fail asymptotically.
- **PROOF:** The Mertens conjecture (Stieltjes 1885; Mertens 1897) accumulated a large amount of computational evidence in its favor before being disproven by Andrew Odlyzko and Herman te Riele in 1985. ([source](https://en.wikipedia.org/wiki/Mertens_conjecture))

### `MATH-052` — number_theory (`ENCYC`)
- **DON'T:** NEVER assume pi(x) < li(x) holds everywhere from reachable numerical checks, and NEVER assume a known upper-bound crossing is the smallest crossing.
- **WHEN:** Comparing prime-counting function pi(x) against the logarithmic integral li(x) or reporting upper bounds on first sign reversals.
- **WHY:** Asymptotic sign changes in prime-counting errors can first occur around astronomical scales (~10^{316}) unreachable by direct enumeration, and establishing existence of a crossing near an upper bound does not preclude smaller crossings below it.
- **PROOF:** A crossing between pi(x) < li(x) and pi(x) > li(x) is known near e^{727.95133} ~ 1.3972 * 10^{316} (Skewes's number), and it is still unknown whether that crossing is the smallest one. ([source](https://en.wikipedia.org/wiki/Skewes%27s_number))

### `MATH-053` — number_theory (`ENCYC`)
- **DON'T:** NEVER infer a general mathematical law or deep structural link solely from matching small numbers across a handful of initial cases.
- **WHEN:** Generalizing patterns, formulas, or conjectures from matching outputs on small integers.
- **WHY:** There are too few small integers to satisfy all mathematical demands placed on them, so unrelated expressions and sequences frequently collide on identical small numbers by sheer scarcity rather than underlying structure.
- **PROOF:** Richard K. Guy's strong law of small numbers (1980, 1988; 1989 AMA Lester R. Ford Award) documents numerous apparent mathematical coincidences caused solely because small numbers are scarce relative to the many contexts that produce them. ([source](https://en.wikipedia.org/wiki/Strong_law_of_small_numbers))

### `MATH-054` — numerical-analysis-and-approximation (`ENCYC`)
- **DON'T:** DO NOT increase polynomial degree to improve interpolation accuracy across a fixed interval using equispaced sample points.
- **WHEN:** Constructing an n-degree polynomial Pn(x) that interpolates a continuous function f(x) at n+1 equispaced points on an interval [a,b].
- **WHY:** While the Weierstrass approximation theorem guarantees that some sequence of polynomials converges uniformly to f(x), forcing exact interpolation through equispaced nodes creates severe boundary oscillations at the edges of [a,b] that grow rather than shrink with higher polynomial degree.
- **PROOF:** Runge's phenomenon (Carl Runge), demonstrating divergence at interval boundaries despite the Weierstrass approximation theorem. ([source](https://en.wikipedia.org/wiki/Runge%27s_phenomenon))

### `MATH-055` — numerical-analysis-and-conditioning (`ENCYC`)
- **DON'T:** DO NOT assume polynomial root perturbations scale linearly with coefficient error when a polynomial has repeated or multiple roots.
- **WHEN:** Perturbing coefficients by small \epsilon on a polynomial possessing a multiple root (e.g., double root x^2 = 0).
- **WHY:** Root displacement scales as a fractional power of the perturbation (\pm\sqrt{\epsilon} for a double root), which is vastly larger than \epsilon whenever \epsilon is small.
- **PROOF:** Wilkinson's perturbation analysis (1963) showing that perturbing x^2 (double root at 0) to x^2 - \epsilon shifts roots to \pm\sqrt{\epsilon}. ([source](https://en.wikipedia.org/wiki/Wilkinson%27s_polynomial))

### `MATH-056` — numerical-linear-algebra-and-root-finding (`ENCYC`)
- **DON'T:** DO NOT compute the roots of high-degree polynomials directly from their expanded power-basis coefficients c_i under finite-precision arithmetic.
- **WHEN:** Solving for roots of p(x) = \sum_{i=0}^{n} c_i x^i when coefficients c_i are subject to tiny rounding or measurement perturbations.
- **WHY:** Mapping from monomial coefficients c_i to polynomial roots is severely ill-conditioned, so minuscule perturbations in c_i cause orders-of-magnitude shifts in root locations.
- **PROOF:** Wilkinson's polynomial w(x) = \prod_{i=1}^{20} (x - i) (James H. Wilkinson, 1963), used to prove extreme root sensitivity to coefficient perturbations. ([source](https://en.wikipedia.org/wiki/Wilkinson%27s_polynomial))

### `MATH-057` — numerical_analysis (`ENCYC`)
- **DON'T:** NEVER set the time step above the Courant-Friedrichs-Lewy (CFL) upper bound for a fixed spatial increment when using explicit time integration.
- **WHEN:** When numerically solving partial differential equations (typically hyperbolic PDEs) with explicit time-marching schemes on a fixed spatial grid.
- **WHY:** The CFL condition is a necessary condition for convergence of explicit time-marching PDE solvers. Exceeding the spatial-increment-dependent upper bound on the time step violates this necessary convergence condition and causes the simulation to produce unstable or incorrect results.
- **PROOF:** Courant, Friedrichs, and Lewy (1928) showed that explicit time-integration schemes for hyperbolic PDEs require the time step to remain below a bound imposed by the spatial increment; otherwise the simulation becomes unstable or incorrect. ([source](https://en.wikipedia.org/wiki/Courant%E2%80%93Friedrichs%E2%80%93Lewy_condition))

### `MATH-058` — numerical_analysis (`ENCYC`)
- **DON'T:** DO NOT integrate an ODE initial value problem without dedicated implicit, adaptive time-stepping methods when its stiffness criterion satisfies T*d*(div_u f)(u) << -1.
- **WHEN:** Numerically integrating u_dot = f(u) with u(0) = u_0 over t in [0, T] where T*d*trace(f'(u)) << -1.
- **WHY:** Strongly negative Jacobian divergence scaled by horizon T and dimension d signals stiff dynamics that prevent efficient numerical integration unless dedicated implicit and adaptive time-stepping solvers are used.
- **PROOF:** Computational mathematics characterizes stiff equations by the necessary condition T*d*(div_u f)(u) = T*d*trace(f'(u)) << -1, requiring dedicated implicit time-stepping methods and invariably using adaptive methods in practice. ([source](https://en.wikipedia.org/wiki/Stiff_equation))

### `MATH-059` — numerical_analysis (`ENCYC`)
- **DON'T:** NEVER treat stiffness in a nonlinear ODE system u_dot = f(u) as a static global property determined solely at u_0.
- **WHEN:** Evaluating stiffness or configuring solver behavior along trajectories of a nonlinear ODE system u_dot = f(u) rather than linear u_dot = Au.
- **WHY:** Unlike constant-coefficient linear systems where divergence is constant globally, nonlinear stiffness varies in both space and time along the solution trajectory u(t), causing solver regimes tuned only at one point to fail elsewhere on the trajectory.
- **PROOF:** While constant-coefficient linear systems u_dot = Au have constant divergence (global stiffness), nonlinear systems have Jacobian trace f'(u) that varies in space and time along u(t), making T*d*(div_u f)(u) << -1 a local criterion. ([source](https://en.wikipedia.org/wiki/Stiff_equation))

### `MATH-060` — numerical_analysis (`ENCYC`)
- **DON'T:** NEVER assume a Hadamard well-posed continuum model will remain numerically stable when discretized with finite precision or noisy data.
- **WHEN:** Discretizing well-posed continuum equations (such as Laplace's equation or the forward heat equation) onto finite-precision computers with imperfect inputs.
- **WHY:** Continuum well-posedness holds in exact arithmetic and exact limits, whereas numerical discretization interacts with finite machine precision and data errors in ways that can amplify errors into numerical instability.
- **PROOF:** Even when continuum solutions change continuously with initial conditions (as in well-posed problems), discretizing them can still suffer numerical instability when solved with finite precision or errors in the data. ([source](https://en.wikipedia.org/wiki/Well-posed_problem))

### `MATH-063` — optimization-theory-and-machine-learning (`ENCYC`)
- **DON'T:** DO NOT design or claim a general-purpose optimization or machine learning algorithm achieves superior average performance across all possible problems without problem-specific assumptions.
- **WHEN:** Evaluating or comparing search and optimization algorithms averaged across the space of all possible objective functions without domain structure or priors.
- **WHY:** Any two optimization algorithms are mathematically equivalent when their performance is averaged over all possible problems, so outperformance on one problem class must be paid for by equal underperformance elsewhere.
- **PROOF:** No free lunch (NFL) theorems for optimization and machine learning (David Wolpert and William Macready, 1997; 2005 clarification). ([source](https://en.wikipedia.org/wiki/No_free_lunch_theorem))

### `MATH-065` — probability (`ENCYC`)
- **DON'T:** NEVER increase or decrease predicted probabilities for an independent, equally probable event based on past streaks or by invoking regression toward the mean.
- **WHEN:** Forecasting the next trial of an independent random process (such as dice rolls or roulette spins) after an observed frequency imbalance or streak.
- **WHY:** Each trial is statistically independent with unchanged outcome probability; regression toward the mean describes aggregate sample behavior and does not alter the fixed odds of any individual random event.
- **PROOF:** On a fair die the probability of rolling '4' remains 1/6 regardless of prior scarcity, and in 1913 at the Monte Carlo Casino a roulette wheel spun black 26 times in succession. ([source](https://en.wikipedia.org/wiki/Gambler%27s_fallacy))

### `MATH-066` — probability (`ENCYC`)
- **DON'T:** NEVER interpret a case-specific statistical test result (such as a DNA match) in isolation while ignoring the underlying population base rate.
- **WHEN:** Assessing guilt, liability, or diagnostic truth from individual test evidence (e.g., DNA matches in court) without conditioning on general prevalence.
- **WHY:** Base rate neglect (a form of extension neglect) omits prior prevalence from Bayes's theorem, causing case-specific likelihood evidence to yield invalid imputations of guilt or liability.
- **PROOF:** William C. Thompson and Edward Schumann (1987) documented how ignoring base rates in legal DNA and statistical test evidence produces the prosecutor's fallacy or defense attorney's fallacy. ([source](https://en.wikipedia.org/wiki/Base_rate_fallacy))

### `MATH-069` — probability_theory (`ENCYC`)
- **DON'T:** NEVER apply the principle of indifference to an infinite domain of possibilities without specifying the exact random generation mechanism.
- **WHEN:** When computing classical probabilities over continuous or infinite geometric spaces (e.g., selecting a "random chord" of a circle).
- **WHY:** An infinite possibility space admits multiple equally natural uniform parameterizations (such as uniform random endpoints on the circumference vs. other chord constructions) that induce incompatible probability measures and yield different numerical probabilities for the exact same event.
- **PROOF:** In Bertrand's paradox (1889), three seemingly valid applications of the principle of indifference to choosing a random chord of a circle produce distinct probabilities that the chord exceeds the inscribed equilateral triangle's side. ([source](https://en.wikipedia.org/wiki/Bertrand_paradox_%28probability%29))

### `MATH-070` — probability_theory (`ENCYC`)
- **DON'T:** NEVER add more independent voters to a majority-vote jury or binary decision ensemble when per-voter accuracy satisfies p < 1/2.
- **WHEN:** When aggregating independent binary votes by simple majority where each voter independently chooses the correct outcome with probability p < 1/2.
- **WHY:** Condorcet's jury theorem drives majority accuracy toward 1 as group size grows only when p > 1/2. When p < 1/2, each voter is more likely to vote incorrectly than correctly, so adding more voters compounds the error and reduces the probability of a correct majority outcome; the optimal jury size is 1.
- **PROOF:** Condorcet's jury theorem (1785) establishes that for independent voter accuracy p < 1/2, adding voters makes the majority decision worse and the optimal jury consists of a single voter. ([source](https://en.wikipedia.org/wiki/Condorcet%27s_jury_theorem))

### `MATH-071` — proof_theory_inference_rules (`ENCYC`)
- **DON'T:** NEVER treat an inference rule (which is valid or invalid) as an object-level premise (which is true or false) inside a deduction.
- **WHEN:** When formalizing deductive reasoning and attempting to justify how a conclusion follows from a set of premises.
- **WHY:** Adding a premise asserting that the conclusion follows from the premises still requires a further inference rule to apply that new premise, creating an infinite regress in which the conclusion can never be deduced.
- **PROOF:** What the Tortoise Said to Achilles (Carroll's paradox): if a presumption must be made that a result can be deduced from premises, the result can never be deduced because encoding an inference rule as a premise causes an infinite regress. ([source](https://en.wikipedia.org/wiki/List_of_paradoxes))

### `MATH-072` — propositional_logic_conditionals (`ENCYC`)
- **DON'T:** DO NOT conclude that if one of two simultaneous assumptions leads to a contradiction, the other simultaneous assumption is also disproved.
- **WHEN:** When applying reductio ad absurdum or conditional elimination across two simultaneous assumptions in formal logic.
- **WHY:** A contradiction derived from two simultaneous assumptions only refutes their conjunction (or shows one fails given the other), not the co-assumption independently; treating it as disproving the other yields invalid, paradoxical deductions.
- **PROOF:** Barbershop paradox: supposing that "if one of two simultaneous assumptions leads to a contradiction, the other assumption is also disproved" leads to paradoxical consequences. ([source](https://en.wikipedia.org/wiki/List_of_paradoxes))

### `MATH-073` — real_analysis (`ENCYC`)
- **DON'T:** NEVER assume that a function continuous everywhere on [0,1] with derivative equal to zero almost everywhere must be constant or satisfy the Fundamental Theorem of Calculus.
- **WHEN:** When integrating or analyzing continuous real functions on [0,1] whose derivative vanishes almost everywhere without verifying absolute continuity.
- **WHY:** Continuity plus f'(x) = 0 almost everywhere does not imply absolute continuity. A singular function can concentrate all its growth on a measure-zero set—the Cantor function ("Devil's staircase") is continuous everywhere and has derivative 0 almost everywhere, yet increases monotonically from f(0) = 0 to f(1) = 1.
- **PROOF:** The Cantor function (1884) is continuous on [0,1] and has zero derivative almost everywhere, yet grows from 0 to 1, refuting Harnack's proposed extension of the Fundamental Theorem of Calculus (Scheeffer 1884). ([source](https://en.wikipedia.org/wiki/Cantor_function))

### `MATH-074` — set-theoretic-geometry-and-measure-theory (`ENCYC`)
- **DON'T:** DO NOT assume rigid translations and rotations of finite decompositions preserve 3D volume for arbitrary non-solid point-set subsets.
- **WHEN:** Partitioning a 3D solid into finitely many disjoint subsets that are infinite scatterings of points rather than traditional solids and reassembling them by rotations and translations without stretching, bending, or adding points.
- **WHY:** Such subsets are not traditional volume-bearing solids, allowing rigid motions alone to double the original ball's volume or transform a pea-sized region into a Sun-sized one without violating set-theoretic geometry.
- **PROOF:** Banach–Tarski paradox ("pea and the Sun paradox"), proving a 3D solid ball can be split into as few as five disjoint subsets and rigidly reassembled into two identical copies of itself or into a ball of arbitrary size. ([source](https://en.wikipedia.org/wiki/Banach%E2%80%93Tarski_paradox))

### `MATH-078` — social_choice_theory (`ENCYC`)
- **DON'T:** NEVER design a ranked-preference voting or group decision rule expecting it to satisfy Independence of Irrelevant Alternatives (IIA) and eliminate spoiler effects.
- **WHEN:** When aggregating ordinal rankings across three or more alternatives via majority rule, plurality, instant-runoff voting, oligarchy, collective leadership, or consensus.
- **WHY:** Arrow's impossibility theorem generalizes Condorcet's non-transitivity paradox to prove that no ordinal group-decision procedure satisfying rational-choice requirements can satisfy IIA (the condition that choosing between A and B cannot depend on a third option C). Consequently, every ranked voting rule admits spoilers, with plurality and instant-runoff being especially sensitive.
- **PROOF:** Arrow's impossibility theorem proves no ordinal-preference aggregation rule satisfies rational-choice axioms and IIA, showing all ranked voting rules must have spoilers. ([source](https://en.wikipedia.org/wiki/Arrow%27s_impossibility_theorem))

### `MATH-080` — statistical-sampling-and-graphical-models (`ENCYC`)
- **DON'T:** NEVER infer a negative correlation between two traits from an observational sample conditioned on a shared selection criterion or outcome.
- **WHEN:** Running statistical tests of proportions or correlation analyses on a study sample where members lacking both traits are unobserved or excluded (conditioning on a collider).
- **WHY:** Endogenous selection bias removes observations where both properties are absent, triggering the Bayesian explaining-away effect so that two traits appear negatively correlated in the sample even when they are independent or positively correlated in the underlying population.
- **PROOF:** Berkson's paradox / collider bias (Joseph Berkson in medical statistics and biostatistics), where conditioning on a collider induces artificial negative association via explaining away. ([source](https://en.wikipedia.org/wiki/Berkson%27s_paradox))

### `MATH-081` — statistical_inference (`ENCYC`)
- **DON'T:** NEVER equate a frequentist rejection of the null hypothesis with a Bayesian conclusion that the alternative hypothesis is more probable than the null.
- **WHEN:** Comparing or substituting frequentist p-value hypothesis tests and Bayesian posterior hypothesis probabilities on the same dataset.
- **WHY:** Frequentist tests condition solely on the null hypothesis (asking the probability of data as extreme or more if the null is true), whereas Bayesian tests compare how well the alternative versus the null fits the data to compute hypothesis probability given the data; answering different questions yields opposite decisions.
- **PROOF:** As documented by Harold Jeffreys (1939) and Dennis Lindley (1957), under the right circumstances a frequentist test rejects the null in a binary sense while a Bayesian test decides the null is still more likely than the alternative. ([source](https://en.wikipedia.org/wiki/Lindley%27s_paradox))

## Tier A — Empirical Failure Modes & Postmortems (21)

### `MATH-177` — econometrics_endogeneity (`PRIMARY`)
- **DON'T:** NEVER interpret an OLS slope beta_1 causally unless reverse causality, error-to-X feedback, and common causes of X and epsilon are ruled out.
- **WHEN:** Using OLS on Y_i = beta_0 + beta_1 X_i + epsilon_i with observational data to estimate the counterfactual impact of increasing X by 1.
- **WHY:** Causal validity of beta_1 requires that epsilon does not cause X, Y does not cause X, and nothing causing epsilon also causes X; violating any of these induces E[epsilon | X] != 0 (distinct from, though closely linked to, Cov(X, epsilon) != 0) and biases beta_1, whereas pure E[Y | X] prediction has no endogeneity problem.
- **PROOF:** Causal exogeneity decomposition of OLS Y_i = beta_0 + beta_1 X_i + epsilon_i applied to wage returns to education ([source](https://stats.stackexchange.com/questions/59588/what-do-endogeneity-and-exogeneity-mean-substantively))

### `MATH-178` — propensity_matching (`PRIMARY`)
- **DON'T:** NEVER use linear regression covariate adjustment to estimate counterfactual treatment effects for strata absent from the treated group.
- **WHEN:** Estimating treatment effects when positivity fails for a subpopulation, such as male-only enrollees compared against male and female controls.
- **WHY:** Whereas matching refuses to pair untreated women with nonexistent treated women and excludes them from the estimand, OLS with treatment and sex indicators uses all observations and silently fabricates counterfactual treated outcomes for women by linearly extrapolating across empty support.
- **PROOF:** Worker training program counterexample with all-male enrollees and mixed-sex controls under OLS versus propensity score matching ([source](https://stats.stackexchange.com/questions/8604/how-are-propensity-scores-different-from-adding-covariates-in-a-regression-and))

### `MATH-179` — covariate_adjustment (`PRIMARY`)
- **DON'T:** NEVER throw all measured covariates into a multivariable regression without separating confounders from mediators and colliders.
- **WHEN:** Selecting adjustment variables for a multivariable regression estimating the total causal effect of an exposure on an outcome.
- **WHY:** Statistical software treats every predictor symmetrically in a regression formula; conditioning on a mediator blocks part of the causal pathway from exposure to outcome while conditioning on a collider opens a spurious backdoor path, biasing the estimate unless restricted to a minimal sufficient adjustment set.
- **PROOF:** DAG backdoor-path analysis demonstrating that regression software treats exposure, confounders, mediators, and colliders identically ([source](https://stats.stackexchange.com/questions/445578/how-do-dags-help-to-reduce-bias-in-causal-inference))

### `MATH-180` — treatment_effect_estimation (`PRIMARY`)
- **DON'T:** NEVER assume additive OLS adjustment yields an unbiased marginal ATE solely because backdoor sufficiency, positivity, and SUTVA hold.
- **WHEN:** Regressing a continuous outcome Y on treatment A and a fully measured sufficient adjustment set X without measurement error.
- **WHY:** Even when ignorability, positivity, and SUTVA are satisfied, an additive linear regression still returns a biased marginal ATE unless the treatment effect is constant across all levels of confounders X and the linear specification matches the true conditional expectation of Y given X.
- **PROOF:** Backdoor-sufficient linear regression ATE bias under heterogeneous treatment effects or nonlinear outcome-confounder surfaces ([source](https://stats.stackexchange.com/questions/544926/why-do-we-do-matching-for-causal-inference-vs-regressing-on-confounders))

### `MATH-181` — collider_bias (`PRIMARY`)
- **DON'T:** NEVER interpret a predictor with zero marginal correlation becoming significant in multiple regression as proof of a direct causal effect.
- **WHEN:** Observing an unconditionally uncorrelated predictor X (r approx 0 with Y) become a significant partial predictor alongside correlated covariates A, B, C.
- **WHY:** Under collider (Berkson's) bias, two unconditionally independent causes X and Y both influence a common descendant Z; conditioning on Z or a related covariate inside multiple regression opens the collider path and induces spurious conditional dependence between X and Y.
- **PROOF:** Zero bivariate correlation (r = -0.01) becoming statistically significant in multiple regression via Berkson's collider bias ([source](https://stats.stackexchange.com/questions/33888/x-and-y-are-not-correlated-but-x-is-significant-predictor-of-y-in-multiple-regr))

### `MATH-186` — causal_estimand_feasibility (`PRIMARY`)
- **DON'T:** DO NOT force a statistical model to estimate a target causal quantity once structural causal analysis shows the available data cannot identify it.
- **WHEN:** Conducting observational research where standard regression commands run without error despite unmeasured confounding blocking causal decomposition.
- **WHY:** Blindly running regression produces deceptively precise numbers for an unidentifiable estimand instead of halting the analysis, wasting research effort and propagating invalid policy conclusions.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) noting that recognizing when we cannot get the direct/indirect admissions decomposition is a victory that prevents wasted time and misleading policy. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-191` — demographic_covariate_causal_ordering (`PRIMARY`)
- **DON'T:** DO NOT enter demographic covariates like age, gender, and education as flat symmetric predictors without modeling the causal DAG among them.
- **WHEN:** Investigating how respondent demographics moderate outcomes in behavioral or survey data alongside experimental treatments.
- **WHY:** Demographic variables causally drive one another (e.g., age and gender both influence educational attainment), so treating them as causally flat covariates conflates direct and mediated demographic effects and misattributes variance across predictors.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) noting in the trolley study DAG that age causes education ("babies have not completed college") and gender norms shape educational choices. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-196` — dag_generative_simulation_verification (`PRIMARY`)
- **DON'T:** DO NOT stop at drawing a qualitative DAG without filling in explicit functional equations and simulating synthetic data to test your deconfounding logic.
- **WHEN:** Designing an identification or stratification plan from a causal diagram before running statistical models on empirical data.
- **WHY:** A bare DAG omits functional forms, effect magnitudes, and noise distributions; without simulating synthetic datasets and verifying cross-tabs or regressions on known ground truth, subtle specification or identification failures go undetected.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) noting that DAGs are heuristic causal models requiring explicit functions (implemented via Bernoulli coin-flip simulation and R cross-tabs) to verify deconfounding. ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-203` — bayesian_workflow_generative_simulation (`PRIMARY`)
- **DON'T:** DO NOT fit statistical models to observational data suspected of unobserved confounding before running a forward generative simulation of the causal DAG.
- **WHEN:** When designing statistical estimators for observational data (such as admissions or policing datasets) where unmeasured variables may influence mediators and outcomes.
- **WHY:** Without simulating synthetic data from known structural equations (exogenous parents first, then descendants), you have no ground truth to detect whether your regression specification recovers the intended causal estimand or silently collapses under confounding or collider bias.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): builds a 2,000-applicant generative simulation (sampling exogenous G and Bernoulli U=0.1 first, then D and acceptance matrices) before fitting m1 and m2 to verify whether each model actually recovers its target estimand. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-207` — statistical_inference_contrasts (`PRIMARY`)
- **DON'T:** DO NOT inspect raw model summary tables (`precis` output) alone to evaluate group differences in a multi-level or categorical generalized linear model.
- **WHEN:** When comparing two groups across multiple categories or strata (such as genders across departments) after fitting a generalized linear model.
- **WHY:** Raw parameter tables report individual intercept/slope offsets on the link scale relative to reference levels rather than the difference between groups within each stratum, making it easy to misjudge or overlook group disparities without computing explicit posterior contrasts.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): notes that even when discrimination exists, inspecting `precis` log-odds outputs (around -2 vs. -0.8 or -1) makes differences hard to read, requiring explicit within-department contrasts between genders instead. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-208` — statistical_methodology_heuristics (`PRIMARY`)
- **DON'T:** NEVER select statistical tests or models by mechanically following a textbook branching flowchart based solely on superficial dataset features.
- **WHEN:** When choosing an analytical procedure for an empirical research dataset by matching variable types (continuous vs. categorical) against a generic decision tree.
- **WHY:** Superficial features of a dataset (variable type, sample size) are vague inputs that omit the causal structure and scientific context; following a ritual flowchart without understanding the generative model produces scientifically unjustified inferences whose limitations the analyst cannot diagnose.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 20 (Horoscopes): compares scientific 'choose your statistical test' branching diagrams to horoscopes, tarot draws, and tea-leaf reading—intricate internal logics where users follow rituals without knowing the underlying principles, severely limiting valid inference. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-210` — applied_statistical_modeling (`PRIMARY`)
- **DON'T:** DO NOT stop data analysis at generic statistical best practices without incorporating the specific domain facts and causal details of the individual study.
- **WHEN:** When moving from general methodological guidelines to designing an actual analysis for a concrete scientific question and dataset.
- **WHY:** General statistical principles deliberately abstract away domain-specific mechanisms, measurement constraints, and causal paths; relying solely on context-free advice leaves out the exact scientific facts needed to make the model's estimates meaningful and accurate.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 20 (Horoscopes): emphasizes that while vague statistical advice can be valid, it is never sufficient because specialized statistical consulting and valid data interpretation require concrete details of the particular research context. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-211` — causal_inference_model_selection (`PRIMARY`)
- **DON'T:** DO NOT treat the Bayesian-versus-frequentist paradigm debate as the primary problem when trying to extract scientific meaning from data.
- **WHEN:** Designing or critiquing a statistical analysis intended to draw scientific conclusions from empirical data.
- **WHY:** Focusing on whether an estimator uses Bayesian or frequentist mechanics distracts from causal inference; without a valid causal model of how the data arose, either paradigm will still extract misleading or meaningless effects.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 3) states that the classical battle between Bayes and frequentism is largely irrelevant to extracting meaning from data and that causal inference is the more important problem to deal with. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-212` — statistical_objectivity_vs_truth (`PRIMARY`)
- **DON'T:** NEVER equate procedural objectivity—such as deterministic software execution or rigid rules in a traditional statistical test table—with scientific truth.
- **WHEN:** Selecting statistical tests from standardized decision tables or trusting an analysis because the computer runs the same algorithm for everyone.
- **WHY:** Procedural objectivity only guarantees inter-subjective agreement ("we all agree"), not accuracy; an entire community can uniformly apply an objective statistical rule and still arrive at a completely wrong conclusion, whereas subjective expert judgment can be right.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 3) warns against trusting rigid rules in a traditional statistical table just because computers run them identically for everyone, explaining that objective only means people agree, has nothing to do with truth, and objective opinions can be wrong. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-213` — subjective_causal_modeling (`PRIMARY`)
- **DON'T:** DO NOT exclude subjective expert opinion from causal modeling in an attempt to make a research workflow appear purely objective.
- **WHEN:** Constructing causal models or evaluating competing causal explanations in academic or industry research.
- **WHY:** Causal models and scientific theories inherently depend on individual expert judgment; suppressing subjective domain assumptions leaves the analysis without a valid causal structure and forces blind reliance on mechanical procedures that cannot distinguish causal truth.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 3) emphasizes that causal models and theories are inherently subjective because individuals differ in expert opinion, and argues that subjective opinions can be correct while objective consensus can be wrong. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-214` — empirical_study_validity (`PRIMARY`)
- **DON'T:** DO NOT judge or focus statistical quality control exclusively on the data-analysis algorithm while ignoring theory quality and data quality.
- **WHEN:** Reviewing, teaching, or auditing quantitative research outputs in academia or industry.
- **WHY:** Data quality is inherently tied to causal models and messy real-world lab execution; concentrating solely on the seemingly objective statistical computation masks fatal upstream flaws in theory and data generation that corrupt the final scientific conclusions.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 3) notes that statistics courses and literature over-focus on data analysis because it appears objective, ignoring equally decisive subjective elements like theory quality, data quality tied to causal models, and sloppy daily laboratory practice. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-215` — estimand_specification_timing (`PRIMARY`)
- **DON'T:** NEVER defer defining your exact target estimand until after you have run the data analysis and inspected the results.
- **WHEN:** Starting a quantitative research project before building estimators, fitting models, or summarizing outputs.
- **WHY:** Choosing what you are trying to estimate after seeing what the data analysis produces lets you fit the question to the output, enabling you to get almost any answer you want and destroying the inferential value of the study for everyone.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) uses his estimand/estimator/estimate ("porcupine cake") framework to warn that you must be clear at the beginning of a project what you are trying to estimate, because putting that step at the end after data analysis lets you get almost any answer you want. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-216` — estimator_assumption_bridging (`PRIMARY`)
- **DON'T:** DO NOT construct or apply a statistical estimator directly from a general estimand without first explicitly stating the assumptions required to bridge them.
- **WHEN:** Translating a high-level quantitative research goal (estimand) into a concrete statistical procedure or model (estimator).
- **WHY:** An estimand alone does not specify how it can be identified from observed data; skipping the explicit statement of constraints and assumptions (analogous to available ingredients and equipment) produces an unjustified recipe whose resulting estimate cannot be reliably linked back to the estimand.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) explains via the porcupine-cake recipe analogy that once an estimand is stated in general terms, you must explicitly state which assumptions make it possible to construct an estimator, analogous to constraints on available ingredients and equipment. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-217` — estimand_estimator_estimate_gap (`PRIMARY`)
- **DON'T:** DO NOT conflate the numerical estimate produced by your statistical procedure with the underlying target estimand itself.
- **WHEN:** Interpreting fitted model outputs and communicating quantitative findings to colleagues or decision-makers.
- **WHY:** An estimator is only a constrained recipe operating under imperfect assumptions and finite data, so the resulting estimate inevitably diverges from the true target estimand; mistaking the approximation for the exact target causes overconfidence in flawed or biased outputs.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) illustrates with the porcupine-cake cartoon that the estimand (target cake), estimator (recipe), and estimate (baked result) are distinct, noting that the final estimate is inevitably not exactly what you were after in the first place. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-218` — theory_justified_data_collection (`PRIMARY`)
- **DON'T:** NEVER acquire empirical data or select a statistical analysis method without an explicit theory justifying both how the data is gathered and how it is analyzed.
- **WHEN:** Planning study data collection protocols and choosing downstream analytical workflows in quantitative research.
- **WHY:** Data acquisition and statistical modeling are not theory-neutral; without an explicit theoretical justification linking data generation to analysis, collected measurements may fail to identify the causal question or be processed by an estimator whose assumptions the sampling design violates.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) lists theory as a core planning pillar specifically because of the things theory does in justifying how we acquire data and how we analyze it. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-219` — research_planning_dependencies (`PRIMARY`)
- **DON'T:** DO NOT treat research planning steps—goals, theory, data justification, and shareable documentation—as additive tasks where rigor in one offsets neglect in another.
- **WHEN:** Allocating effort across study design, modeling, documentation, and reporting during a quantitative research project.
- **WHY:** Planning elements act multiplicatively rather than additively because each multiplies the possibilities of the others; failing on goals, theory, or transparent documentation/reporting collapses the scientific utility of even a mathematically sophisticated statistical model.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) states that all elements of planning a research project (explicit goals, theory justifying data and analysis, and ethical documentation/sharing) are equally important because each multiplies the possibilities of the others. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `MATH-189` — ordered_categorical_anchor_heterogeneity (`PRIMARY`)
- **DON'T:** NEVER assume heterogeneous individuals or cultural groups use identical cutpoints or psychological anchors on a fixed numeric rating scale.
- **WHEN:** Analyzing subjective ordinal ratings (e.g., 1-to-7 goodness or appropriateness scores) collected across diverse participants or cultures.
- **WHY:** Respondents disproportionately cluster on midpoint (4) and extreme (1, 7) anchors, avoid unlucky numbers, and partition identical latent distributions into harsher or more generous labels, burying true treatment signal unless individual/cultural cutpoint variation is modeled.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) illustrating heavy piling on midpoint anchor 4 ("meh") and cross-cultural cutpoint shifts (Americans vs Eastern Europeans) on the same latent normal distribution. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-209` — statistical_education_and_dogma (`PRIMARY`)
- **DON'T:** DO NOT treat urgent, context-free statistical dogma (like 'always check residuals or the test is completely invalid') as precise scientific truth rather than vague pedagogical heuristics.
- **WHEN:** When applying generic intro-statistics checklists or methodological warnings across diverse real-world research designs without consulting study-specific details.
- **WHY:** From vague, context-free inputs, any logically sound rule must remain vague; treating exaggerated textbook warnings as absolute pass/fail gates diverts effort toward ritual compliance (like generic residual checks) while ignoring the actual causal and measurement structure of the study.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 20 (Horoscopes): explains that textbook rules derived from vague study inputs can only yield vague advice, and scientific traditions exaggerate their catastrophic urgency ('stressful danger... completely invalid') mainly so students pay attention. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))
