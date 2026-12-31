# Mathematics, Statistics & Optimization — Negative-Space Constraints (`82` verified)

> Counterexamples, paradoxes, false-proof obstructions, numerical & statistical traps  
> **Compressed constraints:** `82` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (82)

### `MATH-001` — algebra_exponents
- **DON'T:** NEVER apply the exponent law a^(bc) = (a^b)^c to negative bases using fractional factors with even denominators (e.g., rewriting (-1)^(2 * 1/2) as ((-1)^2)^(1/2)).
- **WHEN (Context/Regime):** When manipulating real rational exponents with base a <= 0.
- **WHY IT BREAKS:** In real arithmetic, either a^x is restricted strictly to a > 0, or a^(p/q) is restricted to a != 0 and rationals having an odd-denominator representation. Splitting 1 = 2 * (1/2) and regrouping squaring inside an even root turns -1 into ((-1)^2)^(1/2) = sqrt(1) = 1, destroying sign and yielding -1 = 1.
- **PROOF:** The chain -1 = (-1)^1 = (-1)^(2/2) = (-1)^(2 * 1/2) = ((-1)^2)^(1/2) = 1^(1/2) = 1 fails when regrouping (-1)^(2 * 1/2) into ((-1)^2)^(1/2) across a negative base. ([source](https://math.stackexchange.com/a/1628806))

### `MATH-002` — algebra_exponents
- **DON'T:** DO NOT evaluate a^(p/q) as (root_q(a))^p or root_q(a^p) directly from an unreduced even-denominator fraction when a < 0 (e.g., writing a^(6/10) = (root_10(a))^6 or root_10(a^6)).
- **WHEN (Context/Regime):** When working under the real-exponent convention that permits a != 0 for rational exponents p/q possessing an odd-denominator equivalent representation.
- **WHY IT BREAKS:** Although a^(6/10) is well-defined via its odd-denominator equivalent a^(3/5) = (root_5(a))^3, its unreduced even-denominator form makes root_10(a) undefined in the reals for a < 0 and makes root_10(a^6) erase the negative sign of a.
- **PROOF:** Under the odd-denominator convention, a^(3/5) = (root_5(a))^3 = a^(9/15) is valid, whereas writing a^(6/10) = (root_10(a))^6 or root_10(a^6) is invalid; one must first select an equivalent fraction with an odd denominator. ([source](https://math.stackexchange.com/a/1628806))

### `MATH-003` — Algebraic Geometry / Scheme Morphisms
- **DON'T:** DO NOT assume a formally unramified, flat, finite-type morphism of schemes is étale or open without finite presentation.
- **WHEN (Context/Regime):** Closed immersions Spec(A/I) -> Spec(A) over a non-Noetherian ring A (such as \prod_{n=1}^\infty \mathbb{F}_2) cut out by a non-finitely-generated ideal I.
- **WHY IT BREAKS:** Closed immersions are always formally unramified and of finite type, and over a ring whose local rings are fields every module is flat; however, étale morphisms require local finite presentation (which fails because I is not finitely generated), and without Noetherianity or finite presentation a flat finite-type morphism need not be open.
- **PROOF:** For A = \prod_{n=1}^\infty \mathbb{F}_2 and any ideal I that is not finitely generated, Spec(A/I) -> Spec(A) is formally unramified, finite type, and flat, yet neither étale nor open. ([source](https://mathoverflow.net/a/29046))

### `MATH-004` — Algebraic Geometry / Scheme Theory
- **DON'T:** DO NOT assume the connected components of an affine scheme Spec(A) are open subsets.
- **WHEN (Context/Regime):** Non-Noetherian rings A (such as infinite direct products of fields) whose Zariski spectrum Spec(A) contains infinitely many open points.
- **WHY IT BREAKS:** When Spec(A) has infinitely many open points, any connected component lying outside their union (a single point) cannot be open because every Zariski-open neighborhood of it intersects infinitely many of those open points.
- **PROOF:** For A = \prod_{n=1}^\infty \mathbb{F}_2, X = Spec(A) has infinitely many open points and consequently has non-open connected components. ([source](https://mathoverflow.net/a/29046))

### `MATH-005` — causal-inference-and-statistics
- **DON'T:** NEVER pool subgroup frequency data into a combined aggregate and interpret the resulting trend as causal without modeling confounding variables.
- **WHEN (Context/Regime):** Analyzing multi-group observational or frequency data in social or medical statistics where unmodeled confounders vary across groups.
- **WHY IT BREAKS:** A statistical trend that holds consistently within every individual subgroup can disappear or completely reverse direction when the groups are amalgamated, turning frequency correlations into false causal conclusions unless confounders and causal relations are explicitly modeled (e.g., via cluster analysis).
- **PROOF:** Simpson's paradox (Edward H. Simpson, 1951; earlier noted by Pearson, 1899, and Yule, 1903), famously demonstrated in the UC Berkeley graduate school admissions gender bias study where subgroup trends reversed upon aggregation. ([source](https://en.wikipedia.org/wiki/Simpson%27s_paradox))

### `MATH-006` — causal_inference_survival_analysis
- **DON'T:** Do NOT treat a post-treatment continuous mark variable as defined or meaningful on censored observations when identifying mark-specific causal effects on failure time.
- **WHEN (Context/Regime):** Estimating or testing mark-specific treatment effects on failure time in censored survival data with a post-treatment continuous mark variable.
- **WHY IT BREAKS:** Because the mark is generated after treatment and is undefined/not meaningful whenever the failure time is censored, including or conditioning on censored marks corrupts causal identification of the mark-specific treatment effect.
- **PROOF:** arXiv paper 'Causal inference for censored data with continuous marks' (arXiv:2601.01854v2) shows in potential-outcomes survival modeling and Antibody Mediated Prevention trial evaluations that marks observed post-treatment carry no valid meaning when failure time is censored, requiring explicit potential-outcomes identifying conditions. ([source](http://arxiv.org/abs/2601.01854v2))

### `MATH-007` — Commutative Algebra
- **DON'T:** DO NOT assume a Noetherian integral domain must have finite Krull dimension.
- **WHEN (Context/Regime):** Domains formed by localizing an infinite-variable polynomial ring k[x_1, x_2, ...] at disjoint blocks of prime ideals of strictly increasing length 1, 2, 3, ...
- **WHY IT BREAKS:** The Noetherian condition requires every ascending chain of ideals to terminate individually, not that prime chains across distinct maximal ideals share a finite uniform upper bound on length; disjoint variable blocks create prime chains of unbounded finite height simultaneously.
- **PROOF:** Nagata's counterexample localizes k[x_1, x_2, ...] at the prime ideals (x_1), (x_2, x_3), (x_4, x_5, x_6), ..., producing a Noetherian domain of infinite Krull dimension. ([source](https://mathoverflow.net/a/29076))

### `MATH-008` — Commutative Algebra / Scheme Theory
- **DON'T:** DO NOT infer that a ring A (or scheme Spec(A)) is Noetherian merely because all of its local rings are Noetherian.
- **WHEN (Context/Regime):** Non-Noetherian rings where idempotence (a^2 = a for all a in A) forces every localization at a prime ideal to collapse to a field.
- **WHY IT BREAKS:** Noetherianity is not a stalk-local property without global finite generation of ideals: when a^2 = a globally, every local ring is a field (\mathbb{F}_2, trivially Noetherian), while global ideals in the infinite product fail to be finitely generated.
- **PROOF:** In A = \prod_{n=1}^\infty \mathbb{F}_2, every element satisfies a^2 = a so all local rings on Spec(A) are \mathbb{F}_2 (hence Noetherian), even though A itself is not Noetherian. ([source](https://mathoverflow.net/a/29046))

### `MATH-009` — complex_differential_equations
- **DON'T:** DO NOT assume a Fuchsian differential system w' = (sum_{j=1}^m A_j / (z - a_j)) w exists on the Riemann sphere for arbitrary prescribed singularities a_j and monodromy matrices of rank n >= 3 when none of the monodromy matrices is diagonalizable.
- **WHEN (Context/Regime):** Solving Hilbert's 21st (Riemann-Hilbert) problem on the Riemann sphere for rank n >= 3 and m >= 4 singularities under non-generic monodromy representations where no monodromy matrix is diagonalizable.
- **WHY IT BREAKS:** Higher-rank Fuchsian realization theorems rely on mild conditions such as at least one monodromy matrix being diagonalizable; inside the high-codimension locus where every monodromy matrix fails diagonalizability, those realization mechanisms break down and no Fuchsian system with constant A_j need exist.
- **PROOF:** Andrei Bolibrukh (1989) constructed a 3 x 3 Fuchsian-system counterexample with m = 4 singularities on the complex projective line, and counterexamples exist for every rank n >= 3. ([source](https://mathoverflow.net/a/368613))

### `MATH-010` — computational_complexity_lower_bounds
- **DON'T:** Do not treat full characterization of truthful mechanisms as a mandatory prerequisite before proving computational impossibility results in algorithmic mechanism design.
- **WHEN (Context/Regime):** Proving query or polynomial-time lower bounds for truthful randomized or truthful-in-expectation mechanisms where characterization is intractable.
- **WHY IT BREAKS:** Characterization of truthful mechanisms (especially truthful-in-expectation) is notoriously intractable and historically blocked impossibility proofs; direct hardness eliminates that bottleneck.
- **PROOF:** arXiv:1011.1830v1 ("An Impossibility Result for Truthful Combinatorial Auctions with Submodular Valuations") introduces a direct-hardness method that completely bypasses the characterization step, yielding the first lower bounds on polynomial-time truthful-in-expectation mechanisms. ([source](http://arxiv.org/abs/1011.1830v1))

### `MATH-011` — conditional_probability
- **DON'T:** NEVER assign equal 50/50 probabilities to two remaining doors after a knowledgeable host deliberately opens an unchosen losing door.
- **WHEN (Context/Regime):** Choosing between keeping an initial selection and switching after an informed host reveals a goat behind an unchosen door in a three-door setup.
- **WHY IT BREAKS:** The initial 2/3 chance that the car is in the unchosen pair does not change when the host eliminates one unchosen goat door, concentrating the full 2/3 probability on the single unchosen unrevealed door; treating the final choice as a memoryless 50/50 pick discards the information added by the host's action.
- **PROOF:** Under standard Monty Hall rules (Steve Selvin 1975; Marilyn vos Savant 1990), switching yields a 2/3 probability of winning the car versus 1/3 for keeping the initial door. ([source](https://en.wikipedia.org/wiki/Monty_Hall_problem))

### `MATH-012` — conditional_probability
- **DON'T:** DO NOT apply the 2/3 Monty Hall switching probability without verifying the exact protocol governing how the host and contestant choose doors.
- **WHEN (Context/Regime):** Transferring the classic Monty Hall switching advantage to modified elimination games or real-world sequential reveal scenarios.
- **WHY IT BREAKS:** The 2/3 posterior probability depends on host knowledge and non-random elimination of a known losing door; altering the host's selection rule changes what information the reveal carries and invalidates the 2/3 vs. 1/3 split.
- **PROOF:** The Monty Hall analysis explicitly notes that the 2/3 and 1/3 probabilities depend on specific assumptions about how the host and contestant choose their doors. ([source](https://en.wikipedia.org/wiki/Monty_Hall_problem))

### `MATH-013` — convex_quantum_optimization
- **DON'T:** Do NOT assume that applying the sign function to the error matrix uniquely determines a dual certificate for every optimal solution in trace-distance-based optimal quantum state transformation.
- **WHEN (Context/Regime):** Constructing or checking dual optimality certificates in convex quantum channel optimization for trace-distance-based optimal state transformation, even in 2-dimensional Hilbert spaces.
- **WHY IT BREAKS:** The conjectured unique correspondence between optimal solutions and the sign function of the error matrix fails mathematically as early as dimension 2, so assuming uniqueness can reject valid optima or misverify duality.
- **PROOF:** arXiv:2512.22863v3 ("A Counterexample to the Optimality Conjecture in Convex Quantum Channel Optimization") constructs an explicit counterexample in a 2-dimensional Hilbert space that disproves the Coutts et al. (Quantum 5, 448, 2021) dual-certificate optimality conjecture. ([source](http://arxiv.org/abs/2512.22863v3))

### `MATH-014` — decision-theory-and-probability
- **DON'T:** DO NOT use expected monetary value as the sole decision criterion for lotteries or betting schemes with unbounded doubling payoffs.
- **WHEN (Context/Regime):** Valuing sequential-doubling or heavy-tailed gambles where theoretical expected payoff diverges despite finite real-world wealth and bounded counterparty capacity.
- **WHY IT BREAKS:** Infinite expectation is driven by vanishingly improbable astronomical payouts that no real casino possesses enough money to sustain indefinitely and no rational participant prices linearly, causing naïve EV maximization to recommend absurd stakes.
- **PROOF:** St. Petersburg paradox (Nicolas Bernoulli, 1713; Daniel Bernoulli, 1738), where a coin-flip game starting at \$2 and doubling on each tails has infinite expected value yet commands only a small real-world entry price. ([source](https://en.wikipedia.org/wiki/St._Petersburg_paradox))

### `MATH-015` — decision-theory-and-statistical-estimation
- **DON'T:** NEVER estimate three or more parameters separately when your objective is to minimize combined expected mean squared error across the parameter vector, even if the parameters are independent.
- **WHEN (Context/Regime):** Simultaneously estimating a vector of n >= 3 unknown parameters where aggregate expected mean squared error is the evaluation metric.
- **WHY IT BREAKS:** Optimizing combined MSE across n >= 3 dimensions differs fundamentally from optimizing each parameter's individual error independently, so separate estimators yield strictly higher expected combined MSE than a combined estimator.
- **PROOF:** Stein's example / Stein's phenomenon (Charles Stein, 1955), showing combined estimators strictly dominate separate estimation in expected MSE for n >= 3. ([source](https://en.wikipedia.org/wiki/Stein%27s_example))

### `MATH-016` — decision-theory-and-statistical-estimation
- **DON'T:** DO NOT use a combined multi-parameter estimator when your actual objective is minimizing estimation error for a single individual parameter.
- **WHEN (Context/Regime):** Estimating an individual parameter of specific interest from a multi-parameter problem rather than optimizing aggregate vector MSE.
- **WHY IT BREAKS:** Because combined estimators trade off individual accuracy to reduce aggregate error across the vector, applying them when only one parameter matters does not help and yields worse accuracy on that individual parameter.
- **PROOF:** Stein's example (Charles Stein, 1955): combined estimators improve average MSE over n >= 3 parameters but perform worse when evaluating an individual parameter. ([source](https://en.wikipedia.org/wiki/Stein%27s_example))

### `MATH-017` — decision_theory
- **DON'T:** NEVER evaluate whether to switch in the two-envelopes problem by treating the uninspected chosen envelope's value as fixed and assigning equal probabilities to doubling or halving it.
- **WHEN (Context/Regime):** Applying expected-value decision analysis to swap between two symmetric, uninspected envelopes where one holds twice the money of the other.
- **WHY IT BREAKS:** Treating the unknown selected amount as a fixed baseline with symmetric 2x and 0.5x outcomes creates an inconsistent expected-gain calculation that contradicts the underlying symmetry of the uninspected choice.
- **PROOF:** In the two envelopes (exchange) paradox, naive expected-value calculation claims switching risks halving the current amount to gain twice as much and is always beneficial, contradicting the exact symmetry of choosing between two identical uninspected envelopes. ([source](https://en.wikipedia.org/wiki/Two_envelopes_problem))

### `MATH-018` — Differential Topology / Lie Groups
- **DON'T:** DO NOT assume every connected closed smooth manifold is a homogeneous space G/H of a Lie group.
- **WHEN (Context/Regime):** Smooth connected manifolds M (especially non-simply-connected manifolds) whose homotopy group \pi_n(M) is not finitely generated for some n >= 2.
- **WHY IT BREAKS:** For any Lie group G, \pi_n(G) is finitely generated for all n >= 1 (and \pi_2(G) is trivial), which forces \pi_2(G/H) to embed into \pi_1(H) (isomorphic to \pi_1 of a maximal compact subgroup of the identity component of H) and forces \pi_n(G/H) to be finitely generated for all n >= 2. Any manifold with infinitely generated \pi_n (n >= 2) violates this obstruction and cannot be G/H.
- **PROOF:** The connected sum of two copies of S^1 x S^2 retracts onto a punctured S^1 x S^2 (homotopy equivalent to S^1 \vee S^2), whose universal cover is homotopy equivalent to an infinite wedge of S^2 spheres, giving an infinitely generated \pi_2. ([source](https://mathoverflow.net/a/89352))

### `MATH-019` — differential_equations
- **DON'T:** DO NOT extrapolate a theorem proved for a dense G_delta (generic) or probability-1 set, or verified in dimension n = 2, to all instances when its proof relies on conditions that fail on a large-codimension subset.
- **WHEN (Context/Regime):** Assessing global validity of conjectures in dimension n >= 3 whose positive proofs require mild regularity/diagonalizability conditions holding generically (dense G_delta or probability 1) or unconditionally in n = 2.
- **WHY IT BREAKS:** Sufficiency conditions that hold on an open dense or probability-1 locus can fail simultaneously on a nonempty large-codimension stratum in higher dimensions (n >= 3), allowing genuine counterexamples that are invisible to generic-case and n = 2 analyses.
- **PROOF:** Josip Plemelj (1908) proved the Riemann-Hilbert problem for generic monodromy and it holds for n = 2, yet Andrei Bolibrukh (1989) constructed a 3 x 3 counterexample with m = 4 singularities, with counterexamples existing for every n >= 3. ([source](https://mathoverflow.net/a/368613))

### `MATH-020` — differential_geometry
- **DON'T:** DO NOT treat a simply connected smooth n-manifold M^n as a Lie group homogeneous space or biquotient if chi(M^n) < 0 or the sum of its Betti numbers exceeds 2^n.
- **WHEN (Context/Regime):** Evaluating simply connected smooth n-manifolds M^n (such as multi-summand connected sums of CP^2, S^2 x S^2, or S^3 x S^3) for transitive Lie group actions.
- **WHY IT BREAKS:** Every connected Lie group is rationally homotopy equivalent to a product of odd-dimensional spheres, so the long exact homotopy sequence forces any simply connected homogeneous space or biquotient to be rationally elliptic (finite-dimensional total rational homotopy), which requires nonnegative Euler characteristic and total Betti-number sum <= 2^n.
- **PROOF:** Connected sums of more than two CP^2 or S^2 x S^2 factors, or several S^3 x S^3 factors, violate rational ellipticity (chi < 0 or sum of Betti numbers > 2^n) and cannot be homogeneous spaces or biquotients. ([source](https://mathoverflow.net/a/89359))

### `MATH-021` — differential_topology
- **DON'T:** DO NOT attempt to construct a nontrivial or transitive compact Lie group action on a compact smooth spin manifold of dimension 4k whose A-hat-genus is nonzero.
- **WHEN (Context/Regime):** Analyzing compact smooth spin manifolds of dimension 4k (such as certain 4-manifolds) with A-hat(M) != 0 for compact Lie group symmetries or homogeneous space structures.
- **WHY IT BREAKS:** Applying the Atiyah-Bott Lefschetz fixed-point theorem to spin 4k-manifolds shows that a nonzero A-hat-genus topologically obstructs every nontrivial compact Lie group action, forcing any compact Lie symmetry to be trivial and ruling out homogeneous realizations.
- **PROOF:** Atiyah and Hirzebruch ("Spin Manifolds and Group Actions") proved via Atiyah and Bott's Lefschetz fixed point theorem that any compact smooth spin 4k-manifold with nonzero A-hat-genus admits no nontrivial compact Lie group action, let alone a transitive one. ([source](https://mathoverflow.net/a/89358))

### `MATH-022` — empirical_distributions
- **DON'T:** NEVER model leading significant digits in multi-order-of-magnitude natural datasets as uniformly distributed (~11.1% each) or statistically independent.
- **WHEN (Context/Regime):** When analyzing numerical datasets spanning multiple orders of magnitude or generated by power-law processes (e.g., stock prices, populations, house prices, electricity bills, river lengths, street addresses).
- **WHY IT BREAKS:** Quantities uniform on a logarithmic scale obey Benford's law rather than uniform digit frequencies: leading digit 1 occurs ~30% of the time and 9 occurs <5%. Moreover, the 1995 generalization to joint leading-n digit distributions establishes that significant digits are statistically dependent.
- **PROOF:** Benford's law gives ~30% frequency for leading digit 1 and <5% for 9 (vs. 11.1% uniform), and its 1995 joint leading-n digit corollary proves significant digits are statistically dependent. ([source](https://en.wikipedia.org/wiki/Benford%27s_law))

### `MATH-023` — epistemic_logic
- **DON'T:** DO NOT formulate the surprise exam conditions inside an Aumann partition knowledge model expecting a consistent state space.
- **WHEN (Context/Regime):** When representing knowledge via a partition Pi over finite exam dates Omega = {1, 2, ..., T} where an agent knows event E at omega iff pi(omega) subseteq E, while requiring both (1) the student never knows the exact exam date and (2) by date t the student knows if no exam occurred on {1, ..., t-1}.
- **WHY IT BREAKS:** By (1), some cell pi(t) is not a singleton; letting t' = max pi(t) implies t' > t. By (2) at t', {1, ..., t'-1} is a union of partition cells containing t, forcing pi(t) subseteq {1, ..., t'-1} and contradicting t' in pi(t).
- **PROOF:** If pi(t) is non-singleton with maximum element t' > t, condition (2) makes {1,...,t'-1} a union of Pi-cells containing t, forcing pi(t) subseteq {1,...,t'-1} and contradicting t' in pi(t). ([source](https://math.stackexchange.com/a/97344))

### `MATH-024` — Field Theory / Model Theory
- **DON'T:** DO NOT apply the Cantor-Bernstein theorem (mutual injective embeddings imply isomorphism) to algebraic structures such as fields.
- **WHEN (Context/Regime):** Fields K of infinite transcendence degree (such as \overline{\mathbb{Q}(x_1, x_2, ...)} or \mathbb{C}) compared against their pure transcendental extensions K(t).
- **WHY IT BREAKS:** Mutual homomorphic injections preserve cardinality without preserving algebraic invariants: K embeds into K(t) by inclusion and K(t) embeds into K by mapping t to a transcendental element (shifting generators x_i -> x_{i+1}), yet K is algebraically closed while K(t) is not, precluding any field isomorphism.
- **PROOF:** The fields K = \overline{\mathbb{Q}(x_1, x_2, ...)} (or \mathbb{C}) and K(t) embed into each other, yet they are not isomorphic. ([source](https://mathoverflow.net/a/29076))

### `MATH-025` — fluid_transport_pdes
- **DON'T:** Do NOT treat spherical travelling wave patch solutions of the 3D Transport-Stokes system as dynamically stable under measure perturbations or surface deformations.
- **WHEN (Context/Regime):** Analyzing or simulating spherical travelling wave solutions or axisymmetric perturbed patches of the Transport-Stokes system in R^3.
- **WHY IT BREAKS:** A scaling argument renders spherical travelling waves unstable among probability measures in both the Wasserstein metric and L^1 norm, and linearized contour dynamics around perturbed surfaces admits positive eigenvalues that drive exponential growth of deformations.
- **PROOF:** arXiv:2311.14555v4 ("On the instability of travelling wave solutions for the transport-Stokes equation") proves instability in the Wasserstein metric and L^1 norm via a scaling argument, finds positive eigenvalues in the linearized axisymmetric contour-dynamics system, and reproduces the instability via FreeFem FEM simulations. ([source](http://arxiv.org/abs/2311.14555v4))

### `MATH-026` — game-theory-and-network-optimization
- **DON'T:** NEVER add shortcut capacity or new links to a congested network under decentralized self-interested routing without verifying the resulting equilibrium flow.
- **WHEN (Context/Regime):** Expanding road networks, electrical power grids, or routing topologies where individual agents independently select locally quickest paths.
- **WHY IT BREAKS:** When every agent makes a self-interested optimal decision, the new shortcut is over-selected by too many users, shifting the flow equilibrium so that overall network travel time increases—meaning network performance can actually improve by removing edges rather than adding them.
- **PROOF:** Braess's paradox (Dietrich Braess, 1968; building on Arthur Cecil Pigou, 1920), corroborated by traffic networks, electrical power grids, and real-world cases where closing major roads improved traffic flow. ([source](https://en.wikipedia.org/wiki/Braess%27s_paradox))

### `MATH-027` — Geometric Measure Theory / Vector Calculus
- **DON'T:** DO NOT evaluate the boundary integral in Green's theorem via classical arc-length parameterization on a fractal boundary of infinite length.
- **WHEN (Context/Regime):** Planar regions bounded by pathological curves of infinite length that admit polygonal approximations, such as the interior of the Koch snowflake.
- **WHY IT BREAKS:** Infinite boundary length makes direct line integration along the boundary curve undefined; recovering a boundary side requires defining it as a limit of integrals over polygonal approximations, which succeeds only for restricted classes of vector fields rather than all C^1 fields.
- **PROOF:** Harrison and Norton (1992, The Gauss-Green theorem for fractal boundaries, Duke Math. J. 67) extend Green's theorem to fractal boundaries like the Koch snowflake only via limits of polygonal approximations for restricted vector fields. ([source](https://mathoverflow.net/a/358608))

### `MATH-028` — geometry
- **DON'T:** NEVER assume an unbounded geometric solid with infinite surface area must have infinite volume, or that an infinitely long 2D figure must have infinite area.
- **WHEN (Context/Regime):** Estimating volume or area bounds for infinitely extended geometric shapes or recursive subdivisions.
- **WHY IT BREAKS:** Surface area (or length) and enclosed volume (or area) can behave differently in the infinite limit: cross-sectional dimensions can shrink fast enough for the enclosed integral or geometric series to converge while the boundary integral diverges.
- **PROOF:** Evangelista Torricelli (1643, De solido hyperbolico acuto) proved Gabriel's horn has infinite surface area yet finite volume, and Nicole Oresme (14th century) rearranged two squares of total area 2 via a geometric series into an infinitely long series of rectangles. ([source](https://en.wikipedia.org/wiki/Gabriel%27s_horn))

### `MATH-029` — geometry_measure
- **DON'T:** NEVER assume that small local perturbations to a shape or boundary leave its 2D arc length or 3D surface area bounded or close to the original.
- **WHEN (Context/Regime):** When modifying a curve or surface inside an arbitrarily small box of side length d, or when inferring perimeter/surface area bounds from finite enclosed area/volume (such as the Koch snowflake).
- **WHY IT BREAKS:** Arc length in 2D and surface area in 3D are not continuous with respect to small changes in shape. Inside any box of side d intersecting a boundary, inserting a scaled copy of y = sin^2(n*pi*x) (which traverses [0,1] n times on [0,1] for arc length >= 2n) achieves arbitrarily large arc length >= l while remaining visually identical outside the box and keeping enclosed area finite.
- **PROOF:** y = sin^2(n*pi*x) on [0,1] stays inside [0,1]x[0,1] with arc length >= 2n; scaling a curve of length l/d by d fits arc length >= l inside any d-by-d box without altering the shape outside it. ([source](https://math.stackexchange.com/a/2681236))

### `MATH-030` — Group Theory
- **DON'T:** DO NOT infer that a group is abelian from the fact that every one of its subgroups is normal.
- **WHEN (Context/Regime):** Non-abelian groups (specifically Hamiltonian/Dedekind 2-groups like Q_8) where every proper non-trivial subgroup either lies in the center or has index 2.
- **WHY IT BREAKS:** Universal subgroup normality only forces conjugates of every element to remain in its generated cyclic subgroup, which holds whenever every proper non-trivial subgroup is central ({1, a^2} in Q) or has index 2 (<a>, <b>, <ab> in Q), even though generators fail to commute.
- **PROOF:** The quaternion group Q = <a, b | a^4 = 1, a^2 = b^2, ab = ba^3> is non-abelian (ab = ba^3 != ba), yet all of its subgroups are normal. ([source](https://mathoverflow.net/a/29031))

### `MATH-031` — Group Theory / Semigroup Theory
- **DON'T:** DO NOT assume a cancellative monoid embeds into a group once multiplication is noncommutative.
- **WHEN (Context/Regime):** Noncommutative cancellative monoids whose defining relations entail additional equations under formal inversion that are not derivable in the monoid.
- **WHY IT BREAKS:** Unlike the commutative case (where fraction construction always works), embedding <a, b, c, d, x, y, u, v : ax = by, cx = dy, au = bv> into a group forces cu = (cx)(y^-1 b^-1)(au) = dy y^-1 b^-1 bv = dv via inverses, an identity that cannot be derived inside the cancellative monoid itself.
- **PROOF:** Malcev's cancellative monoid <a, b, c, d, x, y, u, v : ax = by, cx = dy, au = bv> does not embed into any group. ([source](https://mathoverflow.net/a/29076))

### `MATH-032` — group_theory_cryptanalysis
- **DON'T:** Do NOT rely on an arbitrary or unknown sampling distribution over a finite group or subgroup to prevent an adversary from sampling a generating set.
- **WHEN (Context/Regime):** Cryptographic hardness assumptions or homomorphic schemes whose security depends on hiding subgroup structure behind an arbitrary, unknown element-sampling distribution.
- **WHY IT BREAKS:** Sampling elements from a finite (sub-)group with respect to an arbitrary, unknown distribution still yields generating sets with sufficient probability to satisfy the paper's quantum attack condition and break IND-CPA security.
- **PROOF:** "General Impossibility of Group Homomorphic Encryption in the Quantum World" (arXiv:1401.2417v2) proves a probability bound on sampling generating sets of finite (sub-)groups even when sampling follows an arbitrary, unknown distribution, enabling its general quantum attack. ([source](http://arxiv.org/abs/1401.2417v2))

### `MATH-033` — harmonic-analysis-and-signal-processing
- **DON'T:** DO NOT attempt to eliminate overshoot or ringing around a jump discontinuity by simply increasing the truncation order N of a partial Fourier series.
- **WHEN (Context/Regime):** Approximating or reconstructing a piecewise continuously differentiable periodic function across a jump discontinuity using the Nth partial sum of its lowest constituent sinusoids.
- **WHY IT BREAKS:** Although the infinite Fourier series converges almost everywhere, the peak oscillatory overshoot and undershoot adjacent to the jump do not decay to zero as N grows, instead converging to a persistent limit of approximately 9% of the full jump magnitude.
- **PROOF:** Gibbs phenomenon (Josiah Willard Gibbs), which causes ringing artifacts in signal processing and was initially mistaken by experimental physicists for measuring-apparatus imperfections. ([source](https://en.wikipedia.org/wiki/Gibbs_phenomenon))

### `MATH-034` — high-dimensional-data-and-machine-learning
- **DON'T:** DO NOT rely on low-dimensional proximity or similarity-based grouping strategies to organize or search high-dimensional datasets.
- **WHEN (Context/Regime):** Organizing, clustering, or querying high-dimensional databases where standard similarity-group detection is assumed to separate nearby from distant points.
- **WHY IT BREAKS:** In high-dimensional sparse spaces, all objects appear sparse and mutually dissimilar in many ways, causing standard proximity-based grouping and search strategies to break down.
- **PROOF:** Curse of dimensionality in machine learning, data mining, and databases (Richard E. Bellman). ([source](https://en.wikipedia.org/wiki/Curse_of_dimensionality))

### `MATH-035` — high-dimensional-statistics-and-numerical-analysis
- **DON'T:** DO NOT apply fixed or sub-exponential sample budgets when scaling numerical analysis, dynamic programming, or sampling tasks to higher dimensions.
- **WHEN (Context/Regime):** Analyzing or sampling spaces where the number of datapoints is small relative to the intrinsic dimension of the data.
- **WHY IT BREAKS:** Space volume expands so rapidly with dimension that fixed datasets become extremely sparse, forcing the sample count required for reliable results to grow exponentially with dimensionality.
- **PROOF:** Curse of dimensionality (coined by Richard E. Bellman in dynamic programming). ([source](https://en.wikipedia.org/wiki/Curse_of_dimensionality))

### `MATH-036` — Homological Algebra / Module Theory
- **DON'T:** DO NOT assume a short exact sequence of modules or abelian groups splits merely because the first two terms are free or torsion-free.
- **WHEN (Context/Regime):** Short exact sequences 0 -> A -> B -> C -> 0 over a non-field PID such as \mathbb{Z} where the middle term B is torsion-free and the quotient C has torsion.
- **WHY IT BREAKS:** Splitting requires a section C -> B (equivalently B \cong A \oplus C), which cannot exist when C contains nonzero torsion (\mathbb{Z}/2\mathbb{Z}) and B is torsion-free (\mathbb{Z}), because every homomorphism from a torsion group into a torsion-free group maps every element to zero.
- **PROOF:** The short exact sequence 0 -> \mathbb{Z} -> \mathbb{Z} -> \mathbb{Z}/2\mathbb{Z} -> 0, where the first map is multiplication by 2, does not split. ([source](https://mathoverflow.net/a/29010))

### `MATH-037` — infinite_series
- **DON'T:** NEVER cancel or subtract a variable x representing a divergent infinite series from both sides of an algebraic equation.
- **WHEN (Context/Regime):** When the partial sums s_n of a series diverge to infinity (e.g., x = 1 + 2 + 4 + 8 + ... with lim_{n->infty} s_n = infty), even in the extended reals.
- **WHY IT BREAKS:** An infinite sum is the limit of its partial sums s_n. Although 2*infty = infty and infty - 1 = infty hold in the extended reals (making 2x = x - 1 read infty = infty), subtracting x from both sides yields 2*infty - infty = infty - 1 - infty, where infty - infty is undetermined rather than 0, falsely yielding x = -1.
- **PROOF:** For x = 1+2+4+..., lim_{n->infty} s_n = infty; rewriting 2x = x - 1 and subtracting x produces infty - infty, which is undetermined even in the extended reals and does not equal 0. ([source](https://math.stackexchange.com/a/37329))

### `MATH-038` — infinite_series
- **DON'T:** NEVER conclude an infinite series converges solely because its individual terms approach zero.
- **WHEN (Context/Regime):** Testing convergence of an infinite series whose n-th term satisfies lim_{n->infty} a_n = 0.
- **WHY IT BREAKS:** Terms approaching zero is only a necessary condition for convergence, not a sufficient one; partial sums can still fail to approach a finite limit and grow without bound.
- **PROOF:** The harmonic series 1 + 1/2 + 1/3 + 1/4 + 1/5 + ... = sum_{n=1}^infty 1/n has terms approaching zero yet diverges, as proven by Nicole Oresme. ([source](https://en.wikipedia.org/wiki/Divergent_series))

### `MATH-039` — infinite_series
- **DON'T:** DO NOT treat a summability value (such as a Cesaro sum) as a standard partial-sum limit, or assume a summation method applies to every divergent series.
- **WHEN (Context/Regime):** Assigning finite values to divergent series via averaging methods (e.g., Cesaro summation) or analytic continuation in specialized contexts.
- **WHY IT BREAKS:** By definition a divergent series' sequence of partial sums has no finite limit, and a summability method is only a partial function that assigns values via averaging or continuation rather than partial-sum convergence.
- **PROOF:** Cesaro summation averages the partial sums of Grandi's divergent series 1 - 1 + 1 - 1 + ... to assign the value 1/2, and summation methods are defined only as partial functions from series to values. ([source](https://en.wikipedia.org/wiki/Divergent_series))

### `MATH-040` — infinite_series
- **DON'T:** NEVER permute or reorder the summation of an infinite series of real numbers without first confirming that the series is absolutely convergent.
- **WHEN (Context/Regime):** Rearranging terms of an infinite real series that converges conditionally (the series converges, but the sum of absolute values diverges).
- **WHY IT BREAKS:** By the Riemann series theorem, a real series is unconditionally convergent if and only if it is absolutely convergent; any conditionally convergent real series can be permuted to converge to any arbitrary real number or to diverge.
- **PROOF:** The conditionally convergent series 1 - 1 + 1/2 - 1/2 + 1/3 - 1/3 + ... sums to 0 while its absolute values sum to infinity; rearranging it to two positive terms per negative term (1 + 1/2 - 1 + 1/3 + 1/4 - 1/2 + ...) changes its sum to ln(2). ([source](https://en.wikipedia.org/wiki/Riemann_series_theorem))

### `MATH-041` — inverse_problems
- **DON'T:** NEVER assume a global optimization or inverse problem has solutions varying continuously with input parameters just because the objective function or forward PDE is smooth.
- **WHEN (Context/Regime):** Reconstructing prior states via inverse problems (e.g., inverse heat equation) or tracking global optima as parameters vary.
- **WHY IT BREAKS:** Smoothness of an objective or well-posedness of the forward model does not satisfy Hadamard's third well-posedness condition (continuous dependence on auxiliary conditions); tiny perturbations in final data or parameters can cause discontinuous or wildly amplified shifts in the recovered solution.
- **PROOF:** Under Jacques Hadamard's 1902 criteria, global optimization optima can jump discontinuously with objective parameters even when the objective is smooth, and the inverse heat equation is ill-posed because solutions are highly sensitive to changes in final temperature data. ([source](https://en.wikipedia.org/wiki/Well-posed_problem))

### `MATH-042` — joint_risk_neutral_bounds
- **DON'T:** Do NOT compute bounds on crash probability and conditional/unconditional crash loss separately one factor at a time and combine them into joint crash scenarios.
- **WHEN (Context/Regime):** Constructing feasible risk-neutral crash probability and conditional depth regions from weekly SPX put bid-ask quotes.
- **WHY IT BREAKS:** Factor-by-factor marginal bounds combine into probability-loss pairs that no single valid risk-neutral distribution pricing all quotes inside their spreads can simultaneously realize, leaving over a third of the marginal box infeasible.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): across 2013–2023 weekly SPX cross sections, joint linear-program bounds exclude a median 36.6% of the benchmark area formed from separate probability and unconditional-loss bounds (adjusted for 0 <= L <= Kp in probability-depth coordinates). ([source](http://arxiv.org/abs/2607.25353v5))

### `MATH-043` — lie_groups
- **DON'T:** DO NOT assume a Lie group G acting transitively and effectively on a compact 2-surface S^2_g of genus g >= 2 can have a proper normal subgroup K that acts non-transitively.
- **WHEN (Context/Regime):** Testing whether a compact 2-dimensional surface S^2_g (genus g >= 2) can be realized as a homogeneous space G/H under any smooth effective Lie group action (without assuming G acts by isometries).
- **WHY IT BREAKS:** Any proper normal subgroup K of G that does not act transitively on S^2_g must have 1-dimensional orbits K/(K intersect H) = S^1, forcing the quotient G/K to also be 1-dimensional and therefore a circle, which cannot project onto a higher-genus surface S^2_g.
- **PROOF:** If G/H = S^2_g with effective G-action and proper non-transitive normal K, then K/(K intersect H) = S^1 forces G/K = S^1, which is impossible for higher-genus surfaces S^2_g (reducing G to a simple Lie group, ruled out topologically). ([source](https://mathoverflow.net/a/89359))

### `MATH-044` — linear_programming_option_bounds
- **DON'T:** Do NOT approximate option-implied crash bounds on an arbitrary price grid when a strict quote interior condition holds across finitely many quoted strikes and a crash threshold.
- **WHEN (Context/Regime):** Formulating linear programs to bound portfolios of threshold digital and put options from discrete strike quotes under strict quote interior conditions.
- **WHY IT BREAKS:** Introducing an arbitrary price grid adds discretization error and forfeits exact static super-/sub-replication certificates, whereas partitioning directly at the quoted strikes and threshold yields an exact finite linear system projection.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): proves that partitioning at the quoted strikes and threshold represents the closed joint set as the exact projection of a finite linear system with no price grid, certified by static super- and sub-replicating portfolios of cash, forward, and quoted options. ([source](http://arxiv.org/abs/2607.25353v5))

### `MATH-045` — logic_and_proof
- **DON'T:** DO NOT apply conditional algebraic steps (such as factor cancellation) uniformly across symbolic expressions without checking for parameter values where a cancelled factor or divisor equals zero.
- **WHEN (Context/Regime):** Deriving or verifying symbolic algebraic proofs where notation can conceal exceptional zero-divisor cases.
- **WHY IT BREAKS:** Algebraic rules like cancellation are conditional operations valid only outside exceptional sets (nonzero divisors); hiding a zero value behind algebraic notation applies the rule outside its domain of validity and breaks logical soundness, enabling arbitrary false conclusions.
- **PROOF:** Classical mathematical fallacies embed a concealed division by zero inside otherwise valid algebraic deduction steps to produce spurious proofs of obvious contradictions. ([source](https://en.wikipedia.org/wiki/Mathematical_fallacy))

### `MATH-046` — mathematical_foundations
- **DON'T:** NEVER treat "pathological" or "well-behaved" as formal mathematical properties or rely on them to exclude counterexamples in proofs.
- **WHEN (Context/Regime):** Stating theorem hypotheses, classifying edge-case objects, or dismissing counterexamples because they seem unnatural.
- **WHY IT BREAKS:** Neither "pathological" nor "well-behaved" has a rigorous mathematical definition; omitting explicit formal hypotheses in favor of informal intuition leaves proofs vulnerable to valid counterexamples that satisfy every stated axiom.
- **PROOF:** Mathematical literature uses "pathological" for intuition-violating phenomena and "well-behaved" or "nice" for intuition-matching ones only informally for teaching and research, with no strict mathematical definition. ([source](https://en.wikipedia.org/wiki/Pathological_%28mathematics%29))

### `MATH-047` — measure-theoretic-probability
- **DON'T:** DO NOT treat conditional probability distributions conditioned on a probability-zero event (null set) as coordinate-invariant.
- **WHEN (Context/Regime):** Conditioning a continuous probability distribution on a zero-probability lower-dimensional manifold (such as a great circle on a uniform unit sphere).
- **WHY IT BREAKS:** Conditioning on a null set depends on the specific coordinate parameterization used to define the zero-probability slice, producing contradictory conditional densities on geometrically identical subsets.
- **PROOF:** Borel–Kolmogorov paradox (Émile Borel and Andrey Kolmogorov), where conditioning a uniform sphere on an equator (\varphi = 0) yields uniform f(\lambda \mid \varphi = 0) = 1/(2\pi) whereas conditioning on a meridian (\lambda = 0) yields non-uniform f(\varphi \mid \lambda = 0) = (1/2)\cos\varphi. ([source](https://en.wikipedia.org/wiki/Borel%E2%80%93Kolmogorov_paradox))

### `MATH-048` — Noncommutative Ring Theory
- **DON'T:** DO NOT treat the Noetherian property as left-right symmetric in noncommutative rings, or infer left-Noetherianity from right-Noetherianity.
- **WHEN (Context/Regime):** Noncommutative matrix or subring constructions where distinct rings (such as \mathbb{Z} and \mathbb{Q}) act on the left and right of an off-diagonal entry.
- **WHY IT BREAKS:** Right multiplication on the upper-right \mathbb{Q} entry scales by \mathbb{Q} (collapsing any nonzero entry to all of \mathbb{Q}), whereas left multiplication scales it only by \mathbb{Z}, permitting infinite strictly ascending chains of \mathbb{Z}-submodules of \mathbb{Q} as left ideals while right ideals remain finitely generated.
- **PROOF:** Lance Small's ring of 2x2 upper-triangular matrices [[a, b], [0, c]] with a in \mathbb{Z} and b, c in \mathbb{Q} is right Noetherian but not left Noetherian. ([source](https://mathoverflow.net/a/29016))

### `MATH-049` — nonparametric_causal_estimation
- **DON'T:** Do NOT estimate or hypothesis-test continuous mark-specific causal effects using unsmoothed pointwise stratification at exact mark values.
- **WHEN (Context/Regime):** Estimating causal effects on failure time while controlling a continuous post-treatment mark at specific point values or within an interval.
- **WHY IT BREAKS:** Continuous marks leave observations sparse at any single exact mark value, causing unsmoothed pointwise estimators and standard pointwise critical values to fail asymptotically and invalidating hypothesis tests.
- **PROOF:** arXiv paper 'Causal inference for censored data with continuous marks' (arXiv:2601.01854v2) demonstrates in simulation studies and Antibody Mediated Prevention trial data that sparse observations at exact continuous marks require a local smoothing estimator and Gaussian approximation for test critical values. ([source](http://arxiv.org/abs/2601.01854v2))

### `MATH-050` — number_theory
- **DON'T:** DO NOT conclude that a universal number-theoretic inequality holds for all natural numbers solely because it passes empirical checks up to hundreds of millions.
- **WHEN (Context/Regime):** When evaluating conjectures over all natural numbers n > 1 via finite computation (subject to the strong law of small numbers).
- **WHY IT BREAKS:** Prime-factorization parity biases can persist across hundreds of millions of initial integers before reversing sign at larger scales. Pólya's problem—claiming at least half of natural numbers <= n have an odd number of prime factors counted with multiplicity—holds throughout vast small ranges yet fails universally.
- **PROOF:** Pólya's conjecture (1919) was disproved by C. Brian Haselgrove in 1958, with its smallest counterexample occurring at n = 906,150,257. ([source](https://en.wikipedia.org/wiki/P%C3%B3lya_conjecture))

### `MATH-051` — number_theory
- **DON'T:** NEVER treat extensive finite computational verification of a number-theoretic inequality as proof that the bound holds for all integers.
- **WHEN (Context/Regime):** Evaluating universal bounds on arithmetic functions (such as the Mertens function M(n)) supported only by numerical checks over finite prefixes.
- **WHY IT BREAKS:** Finite computation cannot rule out counterexamples occurring at scales far beyond reachable numerical searches, causing empirically unviolated conjectures to fail asymptotically.
- **PROOF:** The Mertens conjecture (Stieltjes 1885; Mertens 1897) accumulated a large amount of computational evidence in its favor before being disproven by Andrew Odlyzko and Herman te Riele in 1985. ([source](https://en.wikipedia.org/wiki/Mertens_conjecture))

### `MATH-052` — number_theory
- **DON'T:** NEVER assume pi(x) < li(x) holds everywhere from reachable numerical checks, and NEVER assume a known upper-bound crossing is the smallest crossing.
- **WHEN (Context/Regime):** Comparing prime-counting function pi(x) against the logarithmic integral li(x) or reporting upper bounds on first sign reversals.
- **WHY IT BREAKS:** Asymptotic sign changes in prime-counting errors can first occur around astronomical scales (~10^{316}) unreachable by direct enumeration, and establishing existence of a crossing near an upper bound does not preclude smaller crossings below it.
- **PROOF:** A crossing between pi(x) < li(x) and pi(x) > li(x) is known near e^{727.95133} ~ 1.3972 * 10^{316} (Skewes's number), and it is still unknown whether that crossing is the smallest one. ([source](https://en.wikipedia.org/wiki/Skewes%27s_number))

### `MATH-053` — number_theory
- **DON'T:** NEVER infer a general mathematical law or deep structural link solely from matching small numbers across a handful of initial cases.
- **WHEN (Context/Regime):** Generalizing patterns, formulas, or conjectures from matching outputs on small integers.
- **WHY IT BREAKS:** There are too few small integers to satisfy all mathematical demands placed on them, so unrelated expressions and sequences frequently collide on identical small numbers by sheer scarcity rather than underlying structure.
- **PROOF:** Richard K. Guy's strong law of small numbers (1980, 1988; 1989 AMA Lester R. Ford Award) documents numerous apparent mathematical coincidences caused solely because small numbers are scarce relative to the many contexts that produce them. ([source](https://en.wikipedia.org/wiki/Strong_law_of_small_numbers))

### `MATH-054` — numerical-analysis-and-approximation
- **DON'T:** DO NOT increase polynomial degree to improve interpolation accuracy across a fixed interval using equispaced sample points.
- **WHEN (Context/Regime):** Constructing an n-degree polynomial Pn(x) that interpolates a continuous function f(x) at n+1 equispaced points on an interval [a,b].
- **WHY IT BREAKS:** While the Weierstrass approximation theorem guarantees that some sequence of polynomials converges uniformly to f(x), forcing exact interpolation through equispaced nodes creates severe boundary oscillations at the edges of [a,b] that grow rather than shrink with higher polynomial degree.
- **PROOF:** Runge's phenomenon (Carl Runge), demonstrating divergence at interval boundaries despite the Weierstrass approximation theorem. ([source](https://en.wikipedia.org/wiki/Runge%27s_phenomenon))

### `MATH-055` — numerical-analysis-and-conditioning
- **DON'T:** DO NOT assume polynomial root perturbations scale linearly with coefficient error when a polynomial has repeated or multiple roots.
- **WHEN (Context/Regime):** Perturbing coefficients by small \epsilon on a polynomial possessing a multiple root (e.g., double root x^2 = 0).
- **WHY IT BREAKS:** Root displacement scales as a fractional power of the perturbation (\pm\sqrt{\epsilon} for a double root), which is vastly larger than \epsilon whenever \epsilon is small.
- **PROOF:** Wilkinson's perturbation analysis (1963) showing that perturbing x^2 (double root at 0) to x^2 - \epsilon shifts roots to \pm\sqrt{\epsilon}. ([source](https://en.wikipedia.org/wiki/Wilkinson%27s_polynomial))

### `MATH-056` — numerical-linear-algebra-and-root-finding
- **DON'T:** DO NOT compute the roots of high-degree polynomials directly from their expanded power-basis coefficients c_i under finite-precision arithmetic.
- **WHEN (Context/Regime):** Solving for roots of p(x) = \sum_{i=0}^{n} c_i x^i when coefficients c_i are subject to tiny rounding or measurement perturbations.
- **WHY IT BREAKS:** Mapping from monomial coefficients c_i to polynomial roots is severely ill-conditioned, so minuscule perturbations in c_i cause orders-of-magnitude shifts in root locations.
- **PROOF:** Wilkinson's polynomial w(x) = \prod_{i=1}^{20} (x - i) (James H. Wilkinson, 1963), used to prove extreme root sensitivity to coefficient perturbations. ([source](https://en.wikipedia.org/wiki/Wilkinson%27s_polynomial))

### `MATH-057` — numerical_analysis
- **DON'T:** NEVER set the time step above the Courant-Friedrichs-Lewy (CFL) upper bound for a fixed spatial increment when using explicit time integration.
- **WHEN (Context/Regime):** When numerically solving partial differential equations (typically hyperbolic PDEs) with explicit time-marching schemes on a fixed spatial grid.
- **WHY IT BREAKS:** The CFL condition is a necessary condition for convergence of explicit time-marching PDE solvers. Exceeding the spatial-increment-dependent upper bound on the time step violates this necessary convergence condition and causes the simulation to produce unstable or incorrect results.
- **PROOF:** Courant, Friedrichs, and Lewy (1928) showed that explicit time-integration schemes for hyperbolic PDEs require the time step to remain below a bound imposed by the spatial increment; otherwise the simulation becomes unstable or incorrect. ([source](https://en.wikipedia.org/wiki/Courant%E2%80%93Friedrichs%E2%80%93Lewy_condition))

### `MATH-058` — numerical_analysis
- **DON'T:** DO NOT integrate an ODE initial value problem without dedicated implicit, adaptive time-stepping methods when its stiffness criterion satisfies T*d*(div_u f)(u) << -1.
- **WHEN (Context/Regime):** Numerically integrating u_dot = f(u) with u(0) = u_0 over t in [0, T] where T*d*trace(f'(u)) << -1.
- **WHY IT BREAKS:** Strongly negative Jacobian divergence scaled by horizon T and dimension d signals stiff dynamics that prevent efficient numerical integration unless dedicated implicit and adaptive time-stepping solvers are used.
- **PROOF:** Computational mathematics characterizes stiff equations by the necessary condition T*d*(div_u f)(u) = T*d*trace(f'(u)) << -1, requiring dedicated implicit time-stepping methods and invariably using adaptive methods in practice. ([source](https://en.wikipedia.org/wiki/Stiff_equation))

### `MATH-059` — numerical_analysis
- **DON'T:** NEVER treat stiffness in a nonlinear ODE system u_dot = f(u) as a static global property determined solely at u_0.
- **WHEN (Context/Regime):** Evaluating stiffness or configuring solver behavior along trajectories of a nonlinear ODE system u_dot = f(u) rather than linear u_dot = Au.
- **WHY IT BREAKS:** Unlike constant-coefficient linear systems where divergence is constant globally, nonlinear stiffness varies in both space and time along the solution trajectory u(t), causing solver regimes tuned only at one point to fail elsewhere on the trajectory.
- **PROOF:** While constant-coefficient linear systems u_dot = Au have constant divergence (global stiffness), nonlinear systems have Jacobian trace f'(u) that varies in space and time along u(t), making T*d*(div_u f)(u) << -1 a local criterion. ([source](https://en.wikipedia.org/wiki/Stiff_equation))

### `MATH-060` — numerical_analysis
- **DON'T:** NEVER assume a Hadamard well-posed continuum model will remain numerically stable when discretized with finite precision or noisy data.
- **WHEN (Context/Regime):** Discretizing well-posed continuum equations (such as Laplace's equation or the forward heat equation) onto finite-precision computers with imperfect inputs.
- **WHY IT BREAKS:** Continuum well-posedness holds in exact arithmetic and exact limits, whereas numerical discretization interacts with finite machine precision and data errors in ways that can amplify errors into numerical instability.
- **PROOF:** Even when continuum solutions change continuously with initial conditions (as in well-posed problems), discretizing them can still suffer numerical instability when solved with finite precision or errors in the data. ([source](https://en.wikipedia.org/wiki/Well-posed_problem))

### `MATH-061` — numerical_pdes_mhd
- **DON'T:** Do NOT allow even slight violations of the discrete divergence-free (DDF) condition in 2D conservative finite volume or discontinuous Galerkin (DG) Lax-Friedrichs schemes for ideal MHD, and do NOT assume the standard Euler Lax-Friedrichs positivity-splitting property holds for ideal MHD.
- **WHEN (Context/Regime):** Solving 2D (or 3D) ideal magnetohydrodynamics (MHD) equations with conservative finite volume or discontinuous Galerkin schemes using Lax-Friedrichs (LF) flux on uniform Cartesian meshes.
- **WHY IT BREAKS:** The standard LF splitting property fails for ideal MHD; positivity of density and pressure holds only through generalized LF splitting properties whose admissible states are tightly coupled to the DDF condition, so even a minor DDF violation breaks pressure positivity.
- **PROOF:** arXiv:1802.02278v2 ("Positivity-Preserving Analysis of Numerical Schemes for Ideal Magnetohydrodynamics") establishes generalized LF splitting properties coupled to the DDF condition and confirms in 2D numerical experiments that even slightly violating the proposed DDF condition causes failure to preserve pressure positivity. ([source](http://arxiv.org/abs/1802.02278v2))

### `MATH-062` — numerical_pdes_mhd
- **DON'T:** Do NOT run first-order or high-order Lax-Friedrichs ideal MHD schemes without sufficient numerical viscosity, nor high-order schemes without a positivity-preserving (PP) limiter satisfying the generalized LF splitting conditions.
- **WHEN (Context/Regime):** Integrating 1D or 2D ideal MHD equations with conservative finite volume or DG schemes using Lax-Friedrichs flux near low-density or low-pressure states.
- **WHY IT BREAKS:** Insufficient numerical viscosity or un-limited high-order polynomial reconstructions violate the admissible state set required by generalized LF splitting, producing unphysical negative density or pressure.
- **PROOF:** arXiv:1802.02278v2 ("Positivity-Preserving Analysis of Numerical Schemes for Ideal Magnetohydrodynamics") proves positivity preservation in 1D/2D for first-order LF schemes only with proper numerical viscosity and for arbitrarily high-order schemes only under conditions enforced by a PP limiter. ([source](http://arxiv.org/abs/1802.02278v2))

### `MATH-063` — optimization-theory-and-machine-learning
- **DON'T:** DO NOT design or claim a general-purpose optimization or machine learning algorithm achieves superior average performance across all possible problems without problem-specific assumptions.
- **WHEN (Context/Regime):** Evaluating or comparing search and optimization algorithms averaged across the space of all possible objective functions without domain structure or priors.
- **WHY IT BREAKS:** Any two optimization algorithms are mathematically equivalent when their performance is averaged over all possible problems, so outperformance on one problem class must be paid for by equal underperformance elsewhere.
- **PROOF:** No free lunch (NFL) theorems for optimization and machine learning (David Wolpert and William Macready, 1997; 2005 clarification). ([source](https://en.wikipedia.org/wiki/No_free_lunch_theorem))

### `MATH-064` — pde_constrained_optimization
- **DON'T:** Do NOT use explicit numerical differentiation of noisy trajectory data when identifying latent reduced-order dynamics for gradient-based time-dependent PDE-constrained optimization.
- **WHEN (Context/Regime):** Learning parametric reduced-order latent dynamics from noisy trajectory data to compute direct-sensitivity or adjoint gradients for time-dependent PDE-constrained optimization.
- **WHY IT BREAKS:** Explicit numerical differentiation amplifies measurement or simulation noise in training trajectories, corrupting the learned latent dynamics and degrading optimization sensitivity gradients, whereas weak-form identification integrates against test functions to remain noise-robust.
- **PROOF:** arXiv:2605.20639v1 ("Time-Dependent PDE-Constrained Optimization via Weak-Form Latent Dynamics") demonstrates on thermal radiative transfer, Vlasov-Poisson two-stream instability, and inviscid Burgers benchmarks that avoiding explicit trajectory differentiation via weak-form latent identification (WLaSDI) yields noise-robust surrogate dynamics and accurate optimal designs at up to 5 orders of magnitude speedup. ([source](http://arxiv.org/abs/2605.20639v1))

### `MATH-065` — probability
- **DON'T:** NEVER increase or decrease predicted probabilities for an independent, equally probable event based on past streaks or by invoking regression toward the mean.
- **WHEN (Context/Regime):** Forecasting the next trial of an independent random process (such as dice rolls or roulette spins) after an observed frequency imbalance or streak.
- **WHY IT BREAKS:** Each trial is statistically independent with unchanged outcome probability; regression toward the mean describes aggregate sample behavior and does not alter the fixed odds of any individual random event.
- **PROOF:** On a fair die the probability of rolling '4' remains 1/6 regardless of prior scarcity, and in 1913 at the Monte Carlo Casino a roulette wheel spun black 26 times in succession. ([source](https://en.wikipedia.org/wiki/Gambler%27s_fallacy))

### `MATH-066` — probability
- **DON'T:** NEVER interpret a case-specific statistical test result (such as a DNA match) in isolation while ignoring the underlying population base rate.
- **WHEN (Context/Regime):** Assessing guilt, liability, or diagnostic truth from individual test evidence (e.g., DNA matches in court) without conditioning on general prevalence.
- **WHY IT BREAKS:** Base rate neglect (a form of extension neglect) omits prior prevalence from Bayes's theorem, causing case-specific likelihood evidence to yield invalid imputations of guilt or liability.
- **PROOF:** William C. Thompson and Edward Schumann (1987) documented how ignoring base rates in legal DNA and statistical test evidence produces the prosecutor's fallacy or defense attorney's fallacy. ([source](https://en.wikipedia.org/wiki/Base_rate_fallacy))

### `MATH-067` — probability_theory
- **DON'T:** DO NOT assume two independent simple random walkers on the integer lattice Z^d will eventually meet at the same site simultaneously when d >= 3.
- **WHEN (Context/Regime):** Modeling simultaneous collision or meeting times of two independent simple random walkers on Z^d for spatial dimension d >= 3.
- **WHY IT BREAKS:** Guaranteed eventual meeting depends on the recurrence of random walks in dimension d <= 2; in d >= 3 the random walk is transient, allowing the two walkers to drift away with positive probability without ever occupying the same lattice site at once.
- **PROOF:** Recurrence of simple random walk guarantees two independent walkers meet on Z^2, whereas in Z^3 (and higher dimensions) simultaneous meeting fails. ([source](https://mathoverflow.net/a/181058))

### `MATH-068` — probability_theory
- **DON'T:** DO NOT assume one independent simple random walker on Z^d will ever hit a site previously visited by another walker (the "perfume property") when d >= 5.
- **WHEN (Context/Regime):** Modeling delayed path intersection (whether one random walk trace intersects the historical trace of another independent walk) on Z^d in dimension d >= 5.
- **WHY IT BREAKS:** While delayed trace intersection survives transience in dimensions 3 and 4 (occurring infinitely often), the threshold is exactly d <= 4; at d >= 5 the lattice dimensionality is high enough that two independent walk paths have positive probability of remaining completely disjoint forever.
- **PROOF:** The perfume property (one walker hitting a site previously visited by the other infinitely often) holds on Z^d if and only if d = 1, 2, 3, or 4; on Z^5 there is a positive probability the two walkers never cross each other's historical path. ([source](https://mathoverflow.net/a/181058))

### `MATH-069` — probability_theory
- **DON'T:** NEVER apply the principle of indifference to an infinite domain of possibilities without specifying the exact random generation mechanism.
- **WHEN (Context/Regime):** When computing classical probabilities over continuous or infinite geometric spaces (e.g., selecting a "random chord" of a circle).
- **WHY IT BREAKS:** An infinite possibility space admits multiple equally natural uniform parameterizations (such as uniform random endpoints on the circumference vs. other chord constructions) that induce incompatible probability measures and yield different numerical probabilities for the exact same event.
- **PROOF:** In Bertrand's paradox (1889), three seemingly valid applications of the principle of indifference to choosing a random chord of a circle produce distinct probabilities that the chord exceeds the inscribed equilateral triangle's side. ([source](https://en.wikipedia.org/wiki/Bertrand_paradox_%28probability%29))

### `MATH-070` — probability_theory
- **DON'T:** NEVER add more independent voters to a majority-vote jury or binary decision ensemble when per-voter accuracy satisfies p < 1/2.
- **WHEN (Context/Regime):** When aggregating independent binary votes by simple majority where each voter independently chooses the correct outcome with probability p < 1/2.
- **WHY IT BREAKS:** Condorcet's jury theorem drives majority accuracy toward 1 as group size grows only when p > 1/2. When p < 1/2, each voter is more likely to vote incorrectly than correctly, so adding more voters compounds the error and reduces the probability of a correct majority outcome; the optimal jury size is 1.
- **PROOF:** Condorcet's jury theorem (1785) establishes that for independent voter accuracy p < 1/2, adding voters makes the majority decision worse and the optimal jury consists of a single voter. ([source](https://en.wikipedia.org/wiki/Condorcet%27s_jury_theorem))

### `MATH-071` — proof_theory_inference_rules
- **DON'T:** NEVER treat an inference rule (which is valid or invalid) as an object-level premise (which is true or false) inside a deduction.
- **WHEN (Context/Regime):** When formalizing deductive reasoning and attempting to justify how a conclusion follows from a set of premises.
- **WHY IT BREAKS:** Adding a premise asserting that the conclusion follows from the premises still requires a further inference rule to apply that new premise, creating an infinite regress in which the conclusion can never be deduced.
- **PROOF:** What the Tortoise Said to Achilles (Carroll's paradox): if a presumption must be made that a result can be deduced from premises, the result can never be deduced because encoding an inference rule as a premise causes an infinite regress. ([source](https://en.wikipedia.org/wiki/List_of_paradoxes))

### `MATH-072` — propositional_logic_conditionals
- **DON'T:** DO NOT conclude that if one of two simultaneous assumptions leads to a contradiction, the other simultaneous assumption is also disproved.
- **WHEN (Context/Regime):** When applying reductio ad absurdum or conditional elimination across two simultaneous assumptions in formal logic.
- **WHY IT BREAKS:** A contradiction derived from two simultaneous assumptions only refutes their conjunction (or shows one fails given the other), not the co-assumption independently; treating it as disproving the other yields invalid, paradoxical deductions.
- **PROOF:** Barbershop paradox: supposing that "if one of two simultaneous assumptions leads to a contradiction, the other assumption is also disproved" leads to paradoxical consequences. ([source](https://en.wikipedia.org/wiki/List_of_paradoxes))

### `MATH-073` — real_analysis
- **DON'T:** NEVER assume that a function continuous everywhere on [0,1] with derivative equal to zero almost everywhere must be constant or satisfy the Fundamental Theorem of Calculus.
- **WHEN (Context/Regime):** When integrating or analyzing continuous real functions on [0,1] whose derivative vanishes almost everywhere without verifying absolute continuity.
- **WHY IT BREAKS:** Continuity plus f'(x) = 0 almost everywhere does not imply absolute continuity. A singular function can concentrate all its growth on a measure-zero set—the Cantor function ("Devil's staircase") is continuous everywhere and has derivative 0 almost everywhere, yet increases monotonically from f(0) = 0 to f(1) = 1.
- **PROOF:** The Cantor function (1884) is continuous on [0,1] and has zero derivative almost everywhere, yet grows from 0 to 1, refuting Harnack's proposed extension of the Fundamental Theorem of Calculus (Scheeffer 1884). ([source](https://en.wikipedia.org/wiki/Cantor_function))

### `MATH-074` — set-theoretic-geometry-and-measure-theory
- **DON'T:** DO NOT assume rigid translations and rotations of finite decompositions preserve 3D volume for arbitrary non-solid point-set subsets.
- **WHEN (Context/Regime):** Partitioning a 3D solid into finitely many disjoint subsets that are infinite scatterings of points rather than traditional solids and reassembling them by rotations and translations without stretching, bending, or adding points.
- **WHY IT BREAKS:** Such subsets are not traditional volume-bearing solids, allowing rigid motions alone to double the original ball's volume or transform a pea-sized region into a Sun-sized one without violating set-theoretic geometry.
- **PROOF:** Banach–Tarski paradox ("pea and the Sun paradox"), proving a 3D solid ball can be split into as few as five disjoint subsets and rigidly reassembled into two identical copies of itself or into a ball of arbitrary size. ([source](https://en.wikipedia.org/wiki/Banach%E2%80%93Tarski_paradox))

### `MATH-075` — set_limits
- **DON'T:** NEVER compute the limiting state of a sequence of sets of uniquely identified objects by taking the limit of their cardinalities.
- **WHEN (Context/Regime):** When elements have distinct identities and objects are continually added and removed over infinitely many steps (as in the Ross-Littlewood labeled-ball paradox where the count at each finite step grows).
- **WHY IT BREAKS:** Because each object has a unique identity, the system state is a set rather than a scalar count, and cardinality is only derived from the limiting set. Even though the box size increases at every finite step, every labeled ball is removed at a finite step, so the set-theoretic limit of the sequence of sets is the empty set (size 0), not infinity.
- **PROOF:** In the labeled-ball removal game, the limit of the sequence of sets is the empty set, which has size 0, despite the cardinality of the box growing at every finite step. ([source](https://math.stackexchange.com/a/1159))

### `MATH-076` — set_theory
- **DON'T:** NEVER assume a "set of all sets" S exists in axiomatic set theory.
- **WHEN (Context/Regime):** When forming a putative universal set S closed under taking subsets and power sets 2^S.
- **WHY IT BREAKS:** By generalized Cantor's diagonal argument, every set S satisfies |S| < |2^S|. If S contained all sets, its power set 2^S would be a subset of S, forcing |2^S| <= |S| and creating the contradiction |S| < |2^S| <= |S|.
- **PROOF:** If S is the set of all sets, generalized Cantor's diagonal argument gives |S| < |2^S|, while 2^S subseteq S forces |2^S| <= |S|, a direct contradiction. ([source](https://math.stackexchange.com/a/171))

### `MATH-077` — set_theory
- **DON'T:** DO NOT assume in naive set theory that no set can contain itself (A not in A) or that membership has no infinite decreasing chains.
- **WHEN (Context/Regime):** When working in naive set theory or any axiom system omitting the Axiom of Regularity (well-foundedness of membership).
- **WHY IT BREAKS:** Without the Axiom of Regularity (which under the Axiom of Choice forbids infinite chains x_{n+1} in x_n and implies A not in A), it is consistent relative to the remaining ZFC axioms for self-containing sets with x in x—and even infinitely many sets satisfying x = {x}—to exist, so naive set theory can neither prove nor disprove their existence.
- **PROOF:** Models containing sets with x = {x} (hence x in x) are consistent relative to the other ZFC axioms; excluding self-membership and infinite decreasing in-chains specifically requires assuming the Axiom of Regularity. ([source](https://math.stackexchange.com/a/1046882))

### `MATH-078` — social_choice_theory
- **DON'T:** NEVER design a ranked-preference voting or group decision rule expecting it to satisfy Independence of Irrelevant Alternatives (IIA) and eliminate spoiler effects.
- **WHEN (Context/Regime):** When aggregating ordinal rankings across three or more alternatives via majority rule, plurality, instant-runoff voting, oligarchy, collective leadership, or consensus.
- **WHY IT BREAKS:** Arrow's impossibility theorem generalizes Condorcet's non-transitivity paradox to prove that no ordinal group-decision procedure satisfying rational-choice requirements can satisfy IIA (the condition that choosing between A and B cannot depend on a third option C). Consequently, every ranked voting rule admits spoilers, with plurality and instant-runoff being especially sensitive.
- **PROOF:** Arrow's impossibility theorem proves no ordinal-preference aggregation rule satisfies rational-choice axioms and IIA, showing all ranked voting rules must have spoilers. ([source](https://en.wikipedia.org/wiki/Arrow%27s_impossibility_theorem))

### `MATH-079` — spectral_stability_evans_function
- **DON'T:** Do NOT use naive direct shooting along multi-dimensional stable and unstable manifolds without exterior algebra when evaluating the Evans function for oscillatory edge bifurcations of gap solitary waves.
- **WHEN (Context/Regime):** Computing discrete eigenvalues detaching from continuous-spectrum edges (edge bifurcations) via the Evans function for linearized spinor systems or optical coupled-mode gap solitons.
- **WHY IT BREAKS:** Shooting along multi-dimensional stable and unstable manifolds without exterior-algebra stabilization suffers numerical instability and risks generating spurious unstable eigenvalues near continuous-spectrum edges.
- **PROOF:** arXiv:nlin/0408025v1 ("A robust numerical method to study oscillatory instability of gap solitary waves") shows that formulating the Evans-function shooting algorithm with exterior algebra enables stable shooting along multi-dimensional stable and unstable manifolds without producing spurious unstable eigenvalues at continuous-spectrum edges. ([source](http://arxiv.org/abs/nlin/0408025v1))

### `MATH-080` — statistical-sampling-and-graphical-models
- **DON'T:** NEVER infer a negative correlation between two traits from an observational sample conditioned on a shared selection criterion or outcome.
- **WHEN (Context/Regime):** Running statistical tests of proportions or correlation analyses on a study sample where members lacking both traits are unobserved or excluded (conditioning on a collider).
- **WHY IT BREAKS:** Endogenous selection bias removes observations where both properties are absent, triggering the Bayesian explaining-away effect so that two traits appear negatively correlated in the sample even when they are independent or positively correlated in the underlying population.
- **PROOF:** Berkson's paradox / collider bias (Joseph Berkson in medical statistics and biostatistics), where conditioning on a collider induces artificial negative association via explaining away. ([source](https://en.wikipedia.org/wiki/Berkson%27s_paradox))

### `MATH-081` — statistical_inference
- **DON'T:** NEVER equate a frequentist rejection of the null hypothesis with a Bayesian conclusion that the alternative hypothesis is more probable than the null.
- **WHEN (Context/Regime):** Comparing or substituting frequentist p-value hypothesis tests and Bayesian posterior hypothesis probabilities on the same dataset.
- **WHY IT BREAKS:** Frequentist tests condition solely on the null hypothesis (asking the probability of data as extreme or more if the null is true), whereas Bayesian tests compare how well the alternative versus the null fits the data to compute hypothesis probability given the data; answering different questions yields opposite decisions.
- **PROOF:** As documented by Harold Jeffreys (1939) and Dennis Lindley (1957), under the right circumstances a frequentist test rejects the null in a binary sense while a Bayesian test decides the null is still more likely than the alternative. ([source](https://en.wikipedia.org/wiki/Lindley%27s_paradox))

### `MATH-082` — Vector Calculus / Differential Topology
- **DON'T:** DO NOT apply Green's theorem to an unbounded planar region without requiring rapid decay of the vector field F(v) -> 0 as v -> infinity.
- **WHEN (Context/Regime):** Smooth vector fields F integrated over unbounded planar regions such as the upper half-plane y > 0.
- **WHY IT BREAKS:** Without rapid decay at infinity, F fails to extend smoothly across the point at infinity under stereographic projection to S^2 (which maps y > 0 to a hemisphere bounded by the great circle from y = 0), so Stokes' theorem on the sphere cannot be pulled back to relate the area and finite boundary integrals.
- **PROOF:** Green's theorem extends to the unbounded half-plane y > 0 via stereographic projection to a hemisphere of S^2 only for smooth vector fields satisfying F(v) -> 0 rapidly as v -> infinity. ([source](https://mathoverflow.net/a/358608))
