# Mathematics, Statistics & Optimization (`317` walls · `302` code-provable [95.3%] · `15` informal-only · `122` Diamond S3)

> Counterexamples, paradoxes, false-proof obstructions & numerical traps  
> Pillar: [Computing, Math & Security](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (290)

### `MATH-003` — Algebraic Geometry / Scheme Morphisms (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a formally unramified, flat, finite-type morphism of schemes is étale or open without finite presentation.
- **WHEN:** Closed immersions Spec(A/I) -> Spec(A) over a non-Noetherian ring A (such as \prod_{n=1}^\infty \mathbb{F}_2) cut out by a non-finitely-generated ideal I.
- **WHY:** Closed immersions are always formally unramified and of finite type, and over a ring whose local rings are fields every module is flat; however, étale morphisms require local finite presentation (which fails because I is not finitely generated), and without Noetherianity or finite presentation a flat finite-type morphism need not be open.
- **PROOF:** For A = \prod_{n=1}^\infty \mathbb{F}_2 and any ideal I that is not finitely generated, Spec(A/I) -> Spec(A) is formally unramified, finite type, and flat, yet neither étale nor open. ([source](https://mathoverflow.net/a/29046))

### `MATH-004` — Algebraic Geometry / Scheme Theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume the connected components of an affine scheme Spec(A) are open subsets.
- **WHEN:** Non-Noetherian rings A (such as infinite direct products of fields) whose Zariski spectrum Spec(A) contains infinitely many open points.
- **WHY:** When Spec(A) has infinitely many open points, any connected component lying outside their union (a single point) cannot be open because every Zariski-open neighborhood of it intersects infinitely many of those open points.
- **PROOF:** For A = \prod_{n=1}^\infty \mathbb{F}_2, X = Spec(A) has infinitely many open points and consequently has non-open connected components. ([source](https://mathoverflow.net/a/29046))

### `MATH-007` — Commutative Algebra (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a Noetherian integral domain must have finite Krull dimension.
- **WHEN:** Domains formed by localizing an infinite-variable polynomial ring k[x_1, x_2, ...] at disjoint blocks of prime ideals of strictly increasing length 1, 2, 3, ...
- **WHY:** The Noetherian condition requires every ascending chain of ideals to terminate individually, not that prime chains across distinct maximal ideals share a finite uniform upper bound on length; disjoint variable blocks create prime chains of unbounded finite height simultaneously.
- **PROOF:** Nagata's counterexample localizes k[x_1, x_2, ...] at the prime ideals (x_1), (x_2, x_3), (x_4, x_5, x_6), ..., producing a Noetherian domain of infinite Krull dimension. ([source](https://mathoverflow.net/a/29076))

### `MATH-008` — Commutative Algebra / Scheme Theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT infer that a ring A (or scheme Spec(A)) is Noetherian merely because all of its local rings are Noetherian.
- **WHEN:** Non-Noetherian rings where idempotence (a^2 = a for all a in A) forces every localization at a prime ideal to collapse to a field.
- **WHY:** Noetherianity is not a stalk-local property without global finite generation of ideals: when a^2 = a globally, every local ring is a field (\mathbb{F}_2, trivially Noetherian), while global ideals in the infinite product fail to be finitely generated.
- **PROOF:** In A = \prod_{n=1}^\infty \mathbb{F}_2, every element satisfies a^2 = a so all local rings on Spec(A) are \mathbb{F}_2 (hence Noetherian), even though A itself is not Noetherian. ([source](https://mathoverflow.net/a/29046))

### `MATH-009` — complex_differential_equations (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a Fuchsian differential system w' = (sum_{j=1}^m A_j / (z - a_j)) w exists on the Riemann sphere for arbitrary prescribed singularities a_j and monodromy matrices of rank n >= 3 when none of the monodromy matrices is diagonalizable.
- **WHEN:** Solving Hilbert's 21st (Riemann-Hilbert) problem on the Riemann sphere for rank n >= 3 and m >= 4 singularities under non-generic monodromy representations where no monodromy matrix is diagonalizable.
- **WHY:** Higher-rank Fuchsian realization theorems rely on mild conditions such as at least one monodromy matrix being diagonalizable; inside the high-codimension locus where every monodromy matrix fails diagonalizability, those realization mechanisms break down and no Fuchsian system with constant A_j need exist.
- **PROOF:** Andrei Bolibrukh (1989) constructed a 3 x 3 Fuchsian-system counterexample with m = 4 singularities on the complex projective line, and counterexamples exist for every rank n >= 3. ([source](https://mathoverflow.net/a/368613))

### `MATH-013` — convex_quantum_optimization (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT assume that applying the sign function to the error matrix uniquely determines a dual certificate for every optimal solution in trace-distance-based optimal quantum state transformation.
- **WHEN:** Constructing or checking dual optimality certificates in convex quantum channel optimization for trace-distance-based optimal state transformation, even in 2-dimensional Hilbert spaces.
- **WHY:** The conjectured unique correspondence between optimal solutions and the sign function of the error matrix fails mathematically as early as dimension 2, so assuming uniqueness can reject valid optima or misverify duality.
- **PROOF:** arXiv:2512.22863v3 ("A Counterexample to the Optimality Conjecture in Convex Quantum Channel Optimization") constructs an explicit counterexample in a 2-dimensional Hilbert space that disproves the Coutts et al. (Quantum 5, 448, 2021) dual-certificate optimality conjecture. ([source](http://arxiv.org/abs/2512.22863v3))

### `MATH-018` — Differential Topology / Lie Groups (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume every connected closed smooth manifold is a homogeneous space G/H of a Lie group.
- **WHEN:** Smooth connected manifolds M (especially non-simply-connected manifolds) whose homotopy group \pi_n(M) is not finitely generated for some n >= 2.
- **WHY:** For any Lie group G, \pi_n(G) is finitely generated for all n >= 1 (and \pi_2(G) is trivial), which forces \pi_2(G/H) to embed into \pi_1(H) (isomorphic to \pi_1 of a maximal compact subgroup of the identity component of H) and forces \pi_n(G/H) to be finitely generated for all n >= 2. Any manifold with infinitely generated \pi_n (n >= 2) violates this obstruction and cannot be G/H.
- **PROOF:** The connected sum of two copies of S^1 x S^2 retracts onto a punctured S^1 x S^2 (homotopy equivalent to S^1 \vee S^2), whose universal cover is homotopy equivalent to an infinite wedge of S^2 spheres, giving an infinitely generated \pi_2. ([source](https://mathoverflow.net/a/89352))

### `MATH-020` — differential_geometry (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT treat a simply connected smooth n-manifold M^n as a Lie group homogeneous space or biquotient if chi(M^n) < 0 or the sum of its Betti numbers exceeds 2^n.
- **WHEN:** Evaluating simply connected smooth n-manifolds M^n (such as multi-summand connected sums of CP^2, S^2 x S^2, or S^3 x S^3) for transitive Lie group actions.
- **WHY:** Every connected Lie group is rationally homotopy equivalent to a product of odd-dimensional spheres, so the long exact homotopy sequence forces any simply connected homogeneous space or biquotient to be rationally elliptic (finite-dimensional total rational homotopy), which requires nonnegative Euler characteristic and total Betti-number sum <= 2^n.
- **PROOF:** Connected sums of more than two CP^2 or S^2 x S^2 factors, or several S^3 x S^3 factors, violate rational ellipticity (chi < 0 or sum of Betti numbers > 2^n) and cannot be homogeneous spaces or biquotients. ([source](https://mathoverflow.net/a/89359))

### `MATH-021` — differential_topology (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT attempt to construct a nontrivial or transitive compact Lie group action on a compact smooth spin manifold of dimension 4k whose A-hat-genus is nonzero.
- **WHEN:** Analyzing compact smooth spin manifolds of dimension 4k (such as certain 4-manifolds) with A-hat(M) != 0 for compact Lie group symmetries or homogeneous space structures.
- **WHY:** Applying the Atiyah-Bott Lefschetz fixed-point theorem to spin 4k-manifolds shows that a nonzero A-hat-genus topologically obstructs every nontrivial compact Lie group action, forcing any compact Lie symmetry to be trivial and ruling out homogeneous realizations.
- **PROOF:** Atiyah and Hirzebruch ("Spin Manifolds and Group Actions") proved via Atiyah and Bott's Lefschetz fixed point theorem that any compact smooth spin 4k-manifold with nonzero A-hat-genus admits no nontrivial compact Lie group action, let alone a transitive one. ([source](https://mathoverflow.net/a/89358))

### `MATH-023` — epistemic_logic (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT formulate the surprise exam conditions inside an Aumann partition knowledge model expecting a consistent state space.
- **WHEN:** When representing knowledge via a partition Pi over finite exam dates Omega = {1, 2, ..., T} where an agent knows event E at omega iff pi(omega) subseteq E, while requiring both (1) the student never knows the exact exam date and (2) by date t the student knows if no exam occurred on {1, ..., t-1}.
- **WHY:** By (1), some cell pi(t) is not a singleton; letting t' = max pi(t) implies t' > t. By (2) at t', {1, ..., t'-1} is a union of partition cells containing t, forcing pi(t) subseteq {1, ..., t'-1} and contradicting t' in pi(t).
- **PROOF:** If pi(t) is non-singleton with maximum element t' > t, condition (2) makes {1,...,t'-1} a union of Pi-cells containing t, forcing pi(t) subseteq {1,...,t'-1} and contradicting t' in pi(t). ([source](https://math.stackexchange.com/a/97344))

### `MATH-024` — Field Theory / Model Theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT apply the Cantor-Bernstein theorem (mutual injective embeddings imply isomorphism) to algebraic structures such as fields.
- **WHEN:** Fields K of infinite transcendence degree (such as \overline{\mathbb{Q}(x_1, x_2, ...)} or \mathbb{C}) compared against their pure transcendental extensions K(t).
- **WHY:** Mutual homomorphic injections preserve cardinality without preserving algebraic invariants: K embeds into K(t) by inclusion and K(t) embeds into K by mapping t to a transcendental element (shifting generators x_i -> x_{i+1}), yet K is algebraically closed while K(t) is not, precluding any field isomorphism.
- **PROOF:** The fields K = \overline{\mathbb{Q}(x_1, x_2, ...)} (or \mathbb{C}) and K(t) embed into each other, yet they are not isomorphic. ([source](https://mathoverflow.net/a/29076))

### `MATH-025` — fluid_transport_pdes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT treat spherical travelling wave patch solutions of the 3D Transport-Stokes system as dynamically stable under measure perturbations or surface deformations.
- **WHEN:** Analyzing or simulating spherical travelling wave solutions or axisymmetric perturbed patches of the Transport-Stokes system in R^3.
- **WHY:** A scaling argument renders spherical travelling waves unstable among probability measures in both the Wasserstein metric and L^1 norm, and linearized contour dynamics around perturbed surfaces admits positive eigenvalues that drive exponential growth of deformations.
- **PROOF:** arXiv:2311.14555v4 ("On the instability of travelling wave solutions for the transport-Stokes equation") proves instability in the Wasserstein metric and L^1 norm via a scaling argument, finds positive eigenvalues in the linearized axisymmetric contour-dynamics system, and reproduces the instability via FreeFem FEM simulations. ([source](http://arxiv.org/abs/2311.14555v4))

### `MATH-030` — Group Theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT infer that a group is abelian from the fact that every one of its subgroups is normal.
- **WHEN:** Non-abelian groups (specifically Hamiltonian/Dedekind 2-groups like Q_8) where every proper non-trivial subgroup either lies in the center or has index 2.
- **WHY:** Universal subgroup normality only forces conjugates of every element to remain in its generated cyclic subgroup, which holds whenever every proper non-trivial subgroup is central ({1, a^2} in Q) or has index 2 (<a>, <b>, <ab> in Q), even though generators fail to commute.
- **PROOF:** The quaternion group Q = <a, b | a^4 = 1, a^2 = b^2, ab = ba^3> is non-abelian (ab = ba^3 != ba), yet all of its subgroups are normal. ([source](https://mathoverflow.net/a/29031))

### `MATH-031` — Group Theory / Semigroup Theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a cancellative monoid embeds into a group once multiplication is noncommutative.
- **WHEN:** Noncommutative cancellative monoids whose defining relations entail additional equations under formal inversion that are not derivable in the monoid.
- **WHY:** Unlike the commutative case (where fraction construction always works), embedding <a, b, c, d, x, y, u, v : ax = by, cx = dy, au = bv> into a group forces cu = (cx)(y^-1 b^-1)(au) = dy y^-1 b^-1 bv = dv via inverses, an identity that cannot be derived inside the cancellative monoid itself.
- **PROOF:** Malcev's cancellative monoid <a, b, c, d, x, y, u, v : ax = by, cx = dy, au = bv> does not embed into any group. ([source](https://mathoverflow.net/a/29076))

### `MATH-042` — joint_risk_neutral_bounds (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT compute bounds on crash probability and conditional/unconditional crash loss separately one factor at a time and combine them into joint crash scenarios.
- **WHEN:** Constructing feasible risk-neutral crash probability and conditional depth regions from weekly SPX put bid-ask quotes.
- **WHY:** Factor-by-factor marginal bounds combine into probability-loss pairs that no single valid risk-neutral distribution pricing all quotes inside their spreads can simultaneously realize, leaving over a third of the marginal box infeasible.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): across 2013–2023 weekly SPX cross sections, joint linear-program bounds exclude a median 36.6% of the benchmark area formed from separate probability and unconditional-loss bounds (adjusted for 0 <= L <= Kp in probability-depth coordinates). ([source](http://arxiv.org/abs/2607.25353v5))

### `MATH-043` — lie_groups (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a Lie group G acting transitively and effectively on a compact 2-surface S^2_g of genus g >= 2 can have a proper normal subgroup K that acts non-transitively.
- **WHEN:** Testing whether a compact 2-dimensional surface S^2_g (genus g >= 2) can be realized as a homogeneous space G/H under any smooth effective Lie group action (without assuming G acts by isometries).
- **WHY:** Any proper normal subgroup K of G that does not act transitively on S^2_g must have 1-dimensional orbits K/(K intersect H) = S^1, forcing the quotient G/K to also be 1-dimensional and therefore a circle, which cannot project onto a higher-genus surface S^2_g.
- **PROOF:** If G/H = S^2_g with effective G-action and proper non-transitive normal K, then K/(K intersect H) = S^1 forces G/K = S^1, which is impossible for higher-genus surfaces S^2_g (reducing G to a simple Lie group, ruled out topologically). ([source](https://mathoverflow.net/a/89359))

### `MATH-044` — linear_programming_option_bounds (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** Do NOT approximate option-implied crash bounds on an arbitrary price grid when a strict quote interior condition holds across finitely many quoted strikes and a crash threshold.
- **WHEN:** Formulating linear programs to bound portfolios of threshold digital and put options from discrete strike quotes under strict quote interior conditions.
- **WHY:** Introducing an arbitrary price grid adds discretization error and forfeits exact static super-/sub-replication certificates, whereas partitioning directly at the quoted strikes and threshold yields an exact finite linear system projection.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): proves that partitioning at the quoted strikes and threshold represents the closed joint set as the exact projection of a finite linear system with no price grid, certified by static super- and sub-replicating portfolios of cash, forward, and quoted options. ([source](http://arxiv.org/abs/2607.25353v5))

### `MATH-048` — Noncommutative Ring Theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT treat the Noetherian property as left-right symmetric in noncommutative rings, or infer left-Noetherianity from right-Noetherianity.
- **WHEN:** Noncommutative matrix or subring constructions where distinct rings (such as \mathbb{Z} and \mathbb{Q}) act on the left and right of an off-diagonal entry.
- **WHY:** Right multiplication on the upper-right \mathbb{Q} entry scales by \mathbb{Q} (collapsing any nonzero entry to all of \mathbb{Q}), whereas left multiplication scales it only by \mathbb{Z}, permitting infinite strictly ascending chains of \mathbb{Z}-submodules of \mathbb{Q} as left ideals while right ideals remain finitely generated.
- **PROOF:** Lance Small's ring of 2x2 upper-triangular matrices [[a, b], [0, c]] with a in \mathbb{Z} and b, c in \mathbb{Q} is right Noetherian but not left Noetherian. ([source](https://mathoverflow.net/a/29016))

### `MATH-061` — numerical_pdes_mhd (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT allow even slight violations of the discrete divergence-free (DDF) condition in 2D conservative finite volume or discontinuous Galerkin (DG) Lax-Friedrichs schemes for ideal MHD, and do NOT assume the standard Euler Lax-Friedrichs positivity-splitting property holds for ideal MHD.
- **WHEN:** Solving 2D (or 3D) ideal magnetohydrodynamics (MHD) equations with conservative finite volume or discontinuous Galerkin schemes using Lax-Friedrichs (LF) flux on uniform Cartesian meshes.
- **WHY:** The standard LF splitting property fails for ideal MHD; positivity of density and pressure holds only through generalized LF splitting properties whose admissible states are tightly coupled to the DDF condition, so even a minor DDF violation breaks pressure positivity.
- **PROOF:** arXiv:1802.02278v2 ("Positivity-Preserving Analysis of Numerical Schemes for Ideal Magnetohydrodynamics") establishes generalized LF splitting properties coupled to the DDF condition and confirms in 2D numerical experiments that even slightly violating the proposed DDF condition causes failure to preserve pressure positivity. ([source](http://arxiv.org/abs/1802.02278v2))

### `MATH-062` — numerical_pdes_mhd (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT run first-order or high-order Lax-Friedrichs ideal MHD schemes without sufficient numerical viscosity, nor high-order schemes without a positivity-preserving (PP) limiter satisfying the generalized LF splitting conditions.
- **WHEN:** Integrating 1D or 2D ideal MHD equations with conservative finite volume or DG schemes using Lax-Friedrichs flux near low-density or low-pressure states.
- **WHY:** Insufficient numerical viscosity or un-limited high-order polynomial reconstructions violate the admissible state set required by generalized LF splitting, producing unphysical negative density or pressure.
- **PROOF:** arXiv:1802.02278v2 ("Positivity-Preserving Analysis of Numerical Schemes for Ideal Magnetohydrodynamics") proves positivity preservation in 1D/2D for first-order LF schemes only with proper numerical viscosity and for arbitrarily high-order schemes only under conditions enforced by a PP limiter. ([source](http://arxiv.org/abs/1802.02278v2))

### `MATH-068` — probability_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume one independent simple random walker on Z^d will ever hit a site previously visited by another walker (the "perfume property") when d >= 5.
- **WHEN:** Modeling delayed path intersection (whether one random walk trace intersects the historical trace of another independent walk) on Z^d in dimension d >= 5.
- **WHY:** While delayed trace intersection survives transience in dimensions 3 and 4 (occurring infinitely often), the threshold is exactly d <= 4; at d >= 5 the lattice dimensionality is high enough that two independent walk paths have positive probability of remaining completely disjoint forever.
- **PROOF:** The perfume property (one walker hitting a site previously visited by the other infinitely often) holds on Z^d if and only if d = 1, 2, 3, or 4; on Z^5 there is a positive probability the two walkers never cross each other's historical path. ([source](https://mathoverflow.net/a/181058))

### `MATH-079` — spectral_stability_evans_function (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT use naive direct shooting along multi-dimensional stable and unstable manifolds without exterior algebra when evaluating the Evans function for oscillatory edge bifurcations of gap solitary waves.
- **WHEN:** Computing discrete eigenvalues detaching from continuous-spectrum edges (edge bifurcations) via the Evans function for linearized spinor systems or optical coupled-mode gap solitons.
- **WHY:** Shooting along multi-dimensional stable and unstable manifolds without exterior-algebra stabilization suffers numerical instability and risks generating spurious unstable eigenvalues near continuous-spectrum edges.
- **PROOF:** arXiv:nlin/0408025v1 ("A robust numerical method to study oscillatory instability of gap solitary waves") shows that formulating the Evans-function shooting algorithm with exterior algebra enables stable shooting along multi-dimensional stable and unstable manifolds without producing spurious unstable eigenvalues at continuous-spectrum edges. ([source](http://arxiv.org/abs/nlin/0408025v1))

### `MATH-083` — order_theory_antichain_partitions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a partial order with no infinite antichains admits a chain C and an antichain partition whose every part meets C.
- **WHEN:** When working with infinite partial orders, even if the poset is countable and scattered (contains no suborder isomorphic to ℚ).
- **WHY:** Hollom's counterexample P_5 on ℕ³ has no infinite antichains and no ℚ-suborder, yet for every chain C infinitely many levels intersect C finitely (exists_finite_intersection), blocking any spinal map from P_5 to C whose fibers are all antichains.
- **PROOF:** AharoniKorman.lean: Hollom's partial order P_5 on ℕ³ (Hollom.no_infinite_antichain, exists_partition_iff_nonempty_spinalMap) ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/AharoniKorman.lean))

### `MATH-092` — finite_group_scheme_torsion (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT apply Deligne's theorem that a finite locally free group scheme of order n is killed by n to non-commutative group schemes.
- **WHEN:** When working with non-commutative finite locally free group schemes or Hopf algebras over a base ring where n = 0 but divisors of n are nonzero.
- **WHY:** Over R = ℤ[a, b]/(a³, b³, a²b + 2) (where 4 = 0 but 2 ≠ 0), the rank-4 coordinate Hopf algebra A = R[U, V]/(U² - abU + b²V, V² - a²V) with Δ(U) = U ⊗ 1 + λ ⊗ U has 4th convolution power sending U to (1 + λ + λ² + λ³)·U = 2bUV ≠ 0 (requiring the 8th power to vanish).
- **PROOF:** GrothendieckPower.lean: GrothendieckPower.R, GrothendieckPower.A, and GrothendieckPower.instHopfAlgebra ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/GrothendieckPower.lean))

### `MATH-134` — sierpinski_q_homeomorphism_collapse (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER treat prime-specific p-adic completions, arithmetic progressions, or finite powers of countable spaces as topological invariants distinguishing spaces from Q
- **WHEN:** When comparing countable metrizable spaces without isolated points such as Z with the Furstenberg topology, Z with the p-adic topology, Q, or Q x Q
- **WHY:** Because Sierpinski's theorem proves every countably infinite regular second-countable (or metrizable) space with no isolated points is homeomorphic to Q, the Furstenberg topology, all p-adic topologies on Z across distinct primes p, and Q x Q are mutually homeomorphic even though their metric completions and algebraic structures differ.
- **PROOF:** Rational numbers Q / Furstenberg and p-adic topologies on Z (pi-Base S000027; Counterexamples #30, #58, #59 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000027))

### `MATH-137` — anderson_kadec_banach_collapse (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume topological homeomorphism preserves Banach-space isomorphism, Hilbert inner-product structure, or Lp duality in infinite dimensions
- **WHEN:** When classifying infinite-dimensional separable Banach or Frechet spaces up to homeomorphism rather than linear isomorphism
- **WHY:** By the Anderson-Kadec theorem, R^omega, l^2, all sequence spaces l^p and function spaces L^p([0,1]) for 1 <= p < infinity, and C([0,1]) with the sup norm are all mutually homeomorphic, destroying all topological distinctions between Hilbert, reflexive, and non-reflexive Banach spaces.
- **PROOF:** Countable product of reals R^omega / Anderson-Kadec theorem (pi-Base S000030; Counterexample #36 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000030))

### `MATH-138` — infinite_dim_sphere_ball_homeomorphism (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER extrapolate finite-dimensional compactness, boundary, or sphere-homotopy distinctions to the unit ball, unit sphere, or half-space of l^2
- **WHEN:** When reasoning topologically about the unit sphere, closed unit ball, closed upper half-space, or cone over R^omega in separable infinite-dimensional Hilbert space l^2
- **WHY:** Unlike R^n where spheres and closed balls are compact and half-spaces retain a topological boundary, the unit sphere of l^2, closed unit ball of l^2, closed upper half-space {x_1 >= 0}, subspace with infinitely many nonzero entries, and cone over R^omega are all homeomorphic to R^omega itself, hence non-compact, contractible, and boundaryless up to homeomorphism.
- **PROOF:** Countable product of reals R^omega / Unit sphere, closed unit ball, and half-space of l^2 (pi-Base S000030; Bessaga-Pelczynski Ch. VI) ([source](https://topology.pi-base.org/spaces/S000030))

### `MATH-139` — kc_product_failure_weak_hausdorff (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume the KC property (every compact subset is closed) is preserved under finite products, or that Weak Hausdorff implies KC
- **WHEN:** When taking the Cartesian square X x X of a compact KC space X that fails to be Hausdorff, such as Q* = Q U {infinity}
- **WHY:** The diagonal Delta = {(x,x) : x in Q*} is homeomorphic to Q* and therefore compact in Q* x Q*, yet a space is Hausdorff if and only if its diagonal is closed in its square; because Q* is non-Hausdorff, Delta is a non-closed compact subset of Q* x Q*, breaking KC while remaining Weak Hausdorff.
- **PROOF:** Square of one-point compactification of Q (pi-Base S000031; Weak Hausdorff space not KC) ([source](https://topology.pi-base.org/spaces/S000031))

### `MATH-144` — topology_altered_long_ray_regularity (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that a Hausdorff (even Urysohn) extension of an open locally compact Hausdorff subspace by one point is regular (T3) or compact.
- **WHEN:** Attaching a point ∞ with neighborhoods U_α = {∞} ∪ ((ω₁ \ α) × (0,1)) that delete the boundary slice ω₁ × {0} of the long ray.
- **WHY:** Individual points ⟨β,t⟩ can be separated from ∞ by disjoint closed neighborhoods [0,⟨β+1,0⟩] and cl(U_{β+2}), so the space is Hausdorff and Urysohn (T2½). However, A = ω₁ × {0} is closed (its complement is (ω₁ × (0,1)) ∪ {∞}), and any open set V ⊇ A must contain intervals (⟨α,0⟩, ⟨α,ε_α⟩) for every α < ω₁, which intersect every neighborhood U_γ of ∞ at ⟨γ, ε_γ/2⟩, preventing separation of ∞ from A by disjoint open sets and breaking regularity (T3).
- **PROOF:** Altered long ray / Altered long line (pi-Base space S000040, Counterexample #47 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000040))

### `MATH-146` — topology_lexicographic_square_path_connectedness (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that a compact, connected, Hausdorff, and first-countable space is path-connected, even when every point has a countable neighborhood basis.
- **WHEN:** Assuming first-countability plus compact connected Hausdorffness guarantees arcwise or path connectedness on non-separable linear continua.
- **WHY:** Any continuous path γ: [0,1] → [0,1]²_lex from (0,0) to (1,1) has a connected image in a linear order and must therefore contain all of [0,1]². Because [0,1] is separable, its continuous image γ([0,1]) would have to be separable, contradicting the uncountable pairwise disjoint family of nonempty open sets {{x} × (0,1) : x ∈ [0,1]} and making it impossible to join (0,0) to (1,1) by a path.
- **PROOF:** Lexicographically ordered unit square [0,1]² (pi-Base space S000041, Counterexample #48 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000041))

### `MATH-163` — ring_theory_epimorphisms (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume an epimorphism in the category of rings must be a surjective homomorphism.
- **WHEN:** Working with categorical epimorphisms (right-cancellable morphisms) in the category of unital rings.
- **WHY:** The inclusion of the integers into the rationals is a non-surjective epimorphism because any two ring homomorphisms out of the rationals that agree on the integers must assign identical inverses to nonzero integers and therefore coincide everywhere.
- **PROOF:** Inclusion Z -> Q in the category of unital rings (MathOverflow: Counterexamples in algebra?) ([source](https://mathoverflow.net/questions/29006/counterexamples-in-algebra))

### `MATH-164` — incompressible_euler_weak_solutions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume L^2 weak solutions to the 2D incompressible Euler equations are unique or preserve zero initial data.
- **WHEN:** Analyzing weak solutions u(x,t) in L^2(R^2 x R) to the 2D incompressible Euler PDE without additional regularity or admissibility criteria.
- **WHY:** Without stronger regularity constraints, weak solutions can spontaneously nucleate from rest and vanish again: Scheffer constructed a nontrivial L^2 weak solution to 2D incompressible Euler with compact support inside |x|^2 + |t|^2 <= 1, meaning u is identically zero for t < -1, becomes nonzero around t = 0, and vanishes identically again for t > 1.
- **PROOF:** V. Scheffer, "An inviscid flow with compact support in space-time", Journal of Geometric Analysis, vol. 3 (1993), pp. 343-401 ([source](https://mathoverflow.net/questions/68680/counterexamples-in-pde))

### `MATH-165` — discrete_geometry_cube_tilings (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER extrapolate low-dimensional face-sharing guarantees in unit-cube tilings of R^n to dimensions n >= 8.
- **WHEN:** Studying Keller's conjecture or assuming any tiling of R^n by unit cubes must contain two cubes sharing a full (n-1)-dimensional face.
- **WHY:** Dimension-dependent obstructions change qualitatively at dimension 8: every unit-cube tiling of R^n contains a face-sharing pair for all n <= 6 (and for n = 7 via the 2019 computer-assisted proof arXiv:1910.03740), yet Keller's conjecture fails for all n >= 8, where tilings exist with no two cubes sharing a full face.
- **PROOF:** Disproof of Keller's conjecture for n >= 8 vs affirmative resolution for n <= 7 (arXiv:1910.03740; MathOverflow: Results true in a dimension and false for higher dimensions) ([source](https://mathoverflow.net/questions/180846/results-true-in-a-dimension-and-false-for-higher-dimensions))

### `MATH-166` — algebraic_topology_singular_homology (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume the singular homology groups H_k(X) of a compact subset X of R^{n+1} vanish for k > n + 1 when n >= 2.
- **WHEN:** Computing singular homology of non-manifold or infinitely wild compact subspaces embedded in Euclidean space R^{n+1} with n >= 2.
- **WHY:** Local topological wildness at an accumulation point breaks dimensional vanishing bounds: the n-dimensional Hawaiian earring H_n = union_{k=1}^infty S(k) in R^{n+1} (spheres of radius 1/(2k) centered at (1/(2k))e_1) for n >= 2 is compact yet possesses nonzero singular homology in arbitrarily high dimensions.
- **PROOF:** Barratt and Milnor, "An Example of Anomalous Singular Homology" (n-dimensional Hawaiian earring in R^{n+1}, n >= 2) ([source](https://mathoverflow.net/questions/189323/can-a-subset-of-the-plane-have-nontrivial-h-2-or-pi-2))

### `MATH-167` — differential_equations_riemann_hilbert (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a conjecture or PDE existence result proven generically (on a dense G_delta set) or in dimension 2 holds for all n >= 3.
- **WHEN:** Solving the Riemann-Hilbert problem (constructing a Fuchsian system w' = A(z)w on the Riemann sphere with prescribed poles a_j and monodromy) in rank n >= 3.
- **WHY:** Counterexamples can reside on a positive-codimension locus missed by generic arguments: Plemelj (1908) proved existence for generic monodromy, and existence holds for n = 2 or whenever at least one monodromy matrix is diagonalizable, yet Bolibrukh (1989) constructed a 3 x 3 counterexample with m = 4 singularities (and counterexamples exist for every n >= 3) where no Fuchsian system realizes the monodromy.
- **PROOF:** A. A. Bolibrukh, "The Riemann-Hilbert problem on the complex projective line", Mat. Zametki 46 (1989), no. 3, 118-120 ([source](https://mathoverflow.net/questions/368606/counterexamples-against-all-odds))

### `MATH-169` — differential_topology_sards_theorem (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply Sard's theorem to conclude that the critical values of a C^1 function f: R^2 -> R have Lebesgue measure zero.
- **WHEN:** Working with maps f: R^n -> R^m whose smoothness falls below the Sard threshold C^k with k > max(n - m, 0), specifically C^1 maps from R^2 to R.
- **WHY:** Because the Koch curve parametrization kappa: [0,1] -> K subset R^2 is alpha-Holder with alpha = log(3)/log(4) < 1, its inverse phi: K -> [0,1] is (1/alpha)-Holder with exponent > 1 and satisfies |phi(x) - phi(y)| = o(|x - y|) uniformly on K. By the C^1 Whitney extension theorem with the zero gradient field on K, phi extends to a C^1 map f: R^2 -> R whose critical points include all of K and whose critical values contain the full interval [0,1] of positive measure.
- **PROOF:** Whitney C^1 extension of the inverse Koch curve parametrization (MathOverflow: A counterexample for Sard's theorem in C^1 regularity) ([source](https://mathoverflow.net/questions/258141/a-counterexample-for-sards-theorem-in-c1-regularity))

### `MATH-170` — group_theory_commensurability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a subgroup K of finite index in both H_1 and H_2 contains a finite-index subgroup simultaneously normal in both H_1 and H_2.
- **WHEN:** Analyzing a commensurated pair of subgroups H_1, H_2 inside an ambient group G with K <= H_1 intersect H_2 of finite index in each.
- **WHY:** Although each H_i alone admits a finite-index normal core of K in H_i, intersecting cores across both groups forces normality in the generated group <H_1, H_2>. In the simple group G = PSL_d(Q_p), taking maximal open profinite subgroups H_1 = PSL_d(Z_p) and a distinct conjugate H_2 = H_1^g yields finite-index K = H_1 intersect H_2 in both, yet <H_1, H_2> = G is simple, so K contains no nontrivial normal subgroup of <H_1, H_2>.
- **PROOF:** Maximal compact open subgroups H_1 = PSL_d(Z_p) and H_2 = H_1^g in simple PSL_d(Q_p) (MathOverflow: Existence of simultaneously normal finite index subgroups) ([source](https://mathoverflow.net/questions/34592/existence-of-simultaneously-normal-finite-index-subgroups))

### `MATH-175` — control_systems_causality (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER infer the absence of causal influence from zero correlation when observing an actively controlled or regulated system.
- **WHEN:** Evaluating observational correlations involving a state variable maintained near a target setpoint by a controller.
- **WHY:** Successful regulation requires strong causal actuation to cancel external disturbances and hold the target variable constant; because a constant quantity has zero variance, its correlation with both the disturbances and the control inputs driving it vanishes precisely because causality is active.
- **PROOF:** Feedback-controlled system counterexample where active regulation holds the output constant and drives correlation with its causal drivers to zero ([source](https://stats.stackexchange.com/questions/221936/does-no-correlation-imply-no-causality))

### `MATH-182` — model_selection_cv (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER use leave-one-out cross-validation (LOO-CV) for consistent true-model selection or causal mechanism discovery.
- **WHEN:** Using cross-validation to select variables for recovering the true linear data-generating model rather than minimizing prediction error.
- **WHY:** LOO-CV is asymptotically equivalent to AIC (Stone 1977) and optimizes predictive efficiency rather than model-selection consistency, whereas consistent linear model selection requires leave-k-out CV with k/n -> 1 as n -> infinity (Shao 1993); furthermore, even consistent CV only identifies predictive correlation, not causal direction.
- **PROOF:** Stone (1977) LOO-CV/AIC asymptotic equivalence vs. Shao (1993) "Linear Model Selection by Cross-Validation" requiring k/n -> 1 ([source](https://stats.stackexchange.com/questions/3893/can-cross-validation-be-used-for-causal-inference))

### `MATH-183` — causal_faithfulness (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER deduce zero interventional effect P(Y | do(X)) = P(Y) from exact marginal statistical independence P(Y | X) = P(Y).
- **WHEN:** Testing whether X causes Y by checking marginal statistical independence in a multivariate normal structural system with confounders.
- **WHY:** A direct causal effect X -> Y of strength b and a backdoor path X <- Z -> Y of product ac can cancel exactly so Cov(X, Y) = b - ac = 0; under joint normality this yields exact independence P(Y | X) = P(Y) even though intervening on X shifts the mean via E[Y | do(X=x)] = bx.
- **PROOF:** Multivariate normal unfaithfulness counterexample (a=0.2, b=0.1, c=0.5 yielding Cov(x,y) = b - ac = 0 while E[Y|do(x)] = 0.1x) ([source](https://stats.stackexchange.com/questions/357255/does-statistical-independence-mean-lack-of-causation))

### `MATH-185` — causal_mediation_identification (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER use standard regression to decompose direct and indirect causal effects when unobserved subject differences confound both the mediator and the outcome.
- **WHEN:** Analyzing observational mediation problems with three variables where unmeasured traits plausibly drive both mediator selection and final outcome.
- **WHY:** Conditioning on the mediator opens confounding paths through unmeasured applicant differences that jointly affect department choice and admission probability, rendering direct and indirect effect decompositions unidentifiable and misleading policy.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) on 1970s graduate admissions gender discrimination, showing standard regression estimates the total effect but cannot separate direct and indirect effects due to unobserved applicant confounders. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-197` — fork_deconfounding_independent_noise (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT expect conditioning on common cause Z to deconfound a causal fork (X <- Z -> Y) unless X and Y possess independent unexplained noise variation (E_X, E_Y).
- **WHEN:** Stratifying by common cause Z in a causal fork to isolate and test the conditional independence or direct effect between X and Y.
- **WHY:** Stratifying by Z works by isolating independent residual variation from E_X and E_Y; if X and Y were deterministic copies of Z without independent noise, conditioning on Z would collapse all variation in X and make deconfounding impossible.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) adding independent error nodes E_X and E_Y to the fork DAG and explaining that independent variation within levels of Z is what allows analyses to deconfound X and Y. ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-201` — generalized_linear_models_interactions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER treat predictors in an additive generalized linear model as non-interacting on the outcome scale when any predictor can push predictions toward 0 or 1.
- **WHEN:** When specifying or interpreting multi-predictor generalized linear models that omit explicit product interaction terms in the linear predictor.
- **WHY:** Even without explicit product terms in the linear predictor, passing the additive sum through a bounded non-linear link couples all predictors: once one variable pushes the expected outcome toward 0 or 1, the marginal effect of every other predictor is compressed toward zero.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): explains that a structural feature of GLMs is that all predictor variables interact automatically because any variable pushing the probability toward 0 or 1 alters the effect of every other predictor. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-204` — causal_inference_collider_bias (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER stratify or condition on a mediating choice variable (like department D or police stop Z) to isolate direct discrimination when an unobserved confound U affects both mediator and outcome.
- **WHEN:** When attempting to estimate a direct causal effect (e.g., gender bias in admissions or ethnic bias in police assault) by adjusting for an intermediate selection step (department choice or police stop) while ability or suspicion U is unmeasured.
- **WHY:** The mediator is a collider on the path from exposure to unobserved confound to outcome (G -> D <- U -> A); conditioning on the collider opens a non-causal backdoor path through U, inducing spurious correlation between G and U that offsets and hides true direct discrimination.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): proves via the grad admissions simulation (G -> D <- U -> A with 20% discrimination in Dept 2) and policing assault DAG (X -> Z <- U -> Y with unobserved 'acting suspicious' U) that conditioning on D or Z opens a non-causal collider path that masks real discrimination. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-205` — causal_inference_estimand_selection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT abandon estimating the total causal effect of an exposure just because a mediator-to-outcome path is confounded by an unmeasured variable U.
- **WHEN:** When deciding which causal estimand is identifiable from observational data where an unmeasured variable U confounds a mediator-to-outcome edge (D -> A).
- **WHY:** While the direct effect requiring stratification on D is ruined by collider bias through U, the unstratified model leaves the collider D closed; trying to 'control for everything' destroys an identifiable total-effect estimate by activating the unobserved confound.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): shows that even though unobserved ability U confounds the D -> A relationship, Model 1 (which omits D) still accurately estimates the total causal effect of gender G, whereas Model 2 (stratifying on D) becomes confounded. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-206` — causal_inference_compensatory_selection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT conclude a stratum is free of discrimination merely because disadvantaged-group members inside that stratum achieve high or equal success rates.
- **WHEN:** When comparing conditional outcome rates across subgroups inside a selective institution, department, or pipeline where applicants self-select based on private knowledge of their own qualifications.
- **WHY:** When disadvantaged individuals expect discrimination and only enter if they possess unusually high unmeasured ability U, the stratum's disadvantaged cohort is positively selected on U; their elevated ability compensates for the discrimination penalty and hides it in conditional averages.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): demonstrates that in Dept 2 (which imposes a 20% penalty on gender 1), high-ability gender-1 applicants still apply thinking they can overcome the barrier, making their average unobserved ability U higher than gender-2 applicants and raising their observed admission rate enough to mask the penalty. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-220` — fri_proximity_gaps (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER size FRI, DEEP-FRI, STIR, or WHIR query and grinding parameters assuming the strong proximity gaps conjecture up to capacity 1 - rho.
- **WHEN:** When selecting code rate rho, field size, and query counts for Reed-Solomon proximity-based STARKs.
- **WHY:** Near list-decoding capacity, list sizes can blow up exponentially instead of polynomially, invalidating aggressive conjectured soundness margins.
- **PROOF:** Diamond & Gruen (ePrint 2025/2010) and Crites & Stewart (ePrint 2025/2046) formally disproved strong Reed-Solomon proximity gaps conjectures up to capacity. ([source](https://ethresear.ch/t/when-lists-go-super-saiyan-a-numerical-example-above-the-elias-bound/23533))

### `MATH-221` — randomized_trial_forensics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER treat near-identical baseline group means in a randomized controlled trial's Table 1 as proof of rigorous randomization.
- **WHEN:** Screening Table 1 baseline patient characteristics (age, height, weight) across randomized arms in clinical trials.
- **WHY:** True random allocation yields uniformly distributed P-values across baseline comparisons; fabricated tables systematically over-suppress variance to look balanced or over-disperse means, clustering combined trial P-values abnormally close to 0 or 1.
- **PROOF:** In Carlisle (2017, Anaesthesia 72(8):944-952, PMID 28580651) across 5,087 RCTs (72,261 means of 29,789 variables), 43% (31/72) of subsequently retracted trials had combined baseline P-values within 0.05 of 0 or 1 (vs. 10% expected, p = 1.03e-10), and 43 unretracted trials exhibited probabilities under 1 in 10^15. ([source](https://pubmed.ncbi.nlm.nih.gov/28580651/))

### `MATH-222` — statistical_forensics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER declare data fabrication solely from a single trial's extreme Carlisle-Stouffer-Fisher Table 1 P-value without modeling variable correlation and stratification.
- **WHEN:** Applying Stouffer-Fisher P-value combination to published Table 1 summary statistics to flag suspected RCT fraud.
- **WHY:** Anthropometric and clinical baseline variables are correlated rather than independent, and stratified or minimized randomization intentionally reduces between-arm variance, producing extreme combined P-values in honest trials.
- **PROOF:** Mascha, Vetter, & Pittet (2017, Anesth Analg 125(4):1381-1385, PMID 28786843) documented 10 structural limitations in Carlisle's single-trial method, showing correlated baseline variables, stratified/block randomization treated as simple randomization, and small P-value counts distort combined distributions and create false positives. ([source](https://pubmed.ncbi.nlm.nih.gov/28786843/))

### `MATH-231` — numerical_summation_precision (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER accumulate millions of same-scale terms sequentially in a low-precision (FP16 or FP32) accumulator assuming random-walk rounding yields O(1/sqrt(N)) accuracy.
- **WHEN:** When summing 10^6+ Monte Carlo samples, reduction tiles, or gradient micro-batches without pairwise summation, FMA compensation, or wider accumulators.
- **WHY:** Truncation error scales relative to the growing accumulator rather than individual summands, producing relative error O(ε·sqrt(N)) instead of O(ε·sqrt(log2 N)); in FP16, 4×10^6 additions reach 100% relative uncertainty.
- **PROOF:** Lafage (2020, arXiv:2012.02492v1, Section 3.4): demonstrates naive summation of 4×10^6 comparable terms suffers O(ε·sqrt(N)) relative error—yielding 100% relative uncertainty in an IEEE binary16 (FP16) accumulator and leaving at most 4 significant digits in single precision. ([source](https://arxiv.org/html/2012.02492v1))

### `MATH-232` — numerical_optimization_precision (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER expect numerical minimization of a smooth objective evaluated in precision ε to resolve the argmin x* to machine precision ε.
- **WHEN:** When running gradient-free search, line search, or scientific objective minimization in FP64, FP32, or FP16 and inspecting parameter coordinates.
- **WHY:** By Taylor's theorem around a non-degenerate minimum x0, f(x0 + h) differs from f(x0) by O(h^2); perturbations smaller than O(sqrt(ε)) fall below 1 ULP of f(x0) and become indistinguishable, halving the effective coordinate precision.
- **PROOF:** Lafage (2020, arXiv:2012.02492v1, Section 3.11): proves the unobservable coordinate floor δx0 ~ O(sqrt(ε)) restricts minimum localization to single precision when f is evaluated in double precision, half precision when evaluated in single precision, and fewer than 2 significant figures in FP16. ([source](https://arxiv.org/html/2012.02492v1))

### `MATH-234` — nonconvex_saddle_escape (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER rely on unperturbed deterministic gradient descent with random initialization to escape strict saddle points in polynomial time.
- **WHEN:** When optimizing high-dimensional non-convex objectives with chained saddle points using vanilla GD without isotropic perturbation or negative-curvature steps.
- **WHY:** Although GD almost surely avoids strict saddles asymptotically, trajectories passing near the stable manifold of sequential saddles can hug near-zero gradient directions for exponentially many iterations in dimension d before negative curvature amplifies enough to escape.
- **PROOF:** Jin, Ge, Netrapalli, Kakade & Jordan (2019, arXiv:1902.04811v2, Section 3, p. 11, citing Du et al. 2017): shows that even on non-pathological smooth functions with natural random initialization, unperturbed GD takes exponential time to escape saddle points, whereas Perturbed GD (PGD) achieves O~(ℓ(f(x0)-f*)/ε^2) polylogarithmic-in-d complexity (Theorem 13). ([source](https://arxiv.org/pdf/1902.04811))

### `MATH-235` — accelerated_optimization_divergence (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume Polyak's Heavy-Ball momentum achieves acceleration or guaranteed convergence on general smooth strongly convex or PL functions using quadratic-tuned parameters.
- **WHEN:** When deploying constant-hyperparameter Heavy-Ball momentum with step sizes and momentum factors derived solely from quadratic condition-number formulas.
- **WHY:** Unlike convex quadratics where Heavy-Ball matches optimal eigenvalue damping, nonlinear curvature variations violate the integral quadratic constraints governing momentum stability, causing iterates to overshoot, lose acceleration, or outright diverge.
- **PROOF:** Gupta & Wojtowytsch (2025, arXiv:2410.08395v3, Section 1 Introduction, citing Lessard et al. 2016 and Goujaud et al. 2023): documents that Polyak's heavy-ball method does not generally achieve accelerated convergence for smooth strongly convex functions and may even diverge, and notes (citing Yue et al. 2023) that convexity cannot be weakened to the PL condition ||∇f||^2 >= 2μ(f - inf f) for acceleration. ([source](https://arxiv.org/html/2410.08395v3))

### `MATH-238` — fourier_series_convergence (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a Fourier series with absolutely summable O(n^{-2}) coefficients is differentiable almost everywhere or anywhere beyond sparse rationals.
- **WHEN:** Inferring differentiability of a continuous Fourier series from absolute convergence of sum |a_n| or naive O(n^{-2}) termwise bounds.
- **WHY:** Quadratic phases exp(i n^2 x) exhibit coherent square-root cancellation across dyadic blocks (size sqrt(N) rather than N), shifting the critical differentiability threshold from alpha = 2 to alpha = 5/2 and creating fractal graphs of dimension 2 + (1/2)(1/2 - alpha) for 1 <= alpha <= 5/2.
- **PROOF:** For Riemann's function f(x;alpha) = sum_{n=1}^infinity n^{-alpha} exp(i n^2 x), Gerver (1970) proved sum_{n=1}^infinity sin(n^2 x)/n^2 is differentiable at k*pi when k = (2p+1)/(2q+1), while Hardy and Chamizo-Córdoba showed f(x;alpha) is not differentiable at irrationals for alpha < 5/2 (critical exponent 5/2, not 2, due to Weyl-differencing bound sqrt(N) on quadratic Gauss sums). ([source](https://mathoverflow.net/questions/314574/differentiability-of-fourier-series))

### `MATH-242` — measure_theory_integration (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER weaken limsup to liminf in the minorant integral bound when proving Fatou's lemma for weakly converging or finite measures.
- **WHEN:** Checking lower-bound minorant hypotheses g_n <= f_n to invoke Fatou's lemma under weak convergence of measures.
- **WHY:** If a minorant g_n oscillates on dyadic subintervals so that liminf_{s'->s} g_n(s') < limsup_{s'->s} g_n(s') = 0, replacing limsup with liminf allows g_n to satisfy the integral lower bound while failing to prevent -2^n mass in f_n from escaping to infinity.
- **PROOF:** Feinberg, Kasyanov & Liang (arXiv:1807.07931v3, Example 3.3) construct on ([0,infinity), 2^{-s} ds) the functions f_n(s) = -2^n 1_{[n,n+1)}(s) with dyadic minorants g_n <= f_n satisfying -infinity < int liminf_{n->infinity, s'->s} g_n(s') dmu = -1/ln(2) <= liminf int g_n dmu, yet Fatou's inequality fails: liminf int f_n dmu = -1/(2 ln 2) < 0 = int liminf_{n->infinity, s'->s} f_n(s') dmu. ([source](https://arxiv.org/pdf/1807.07931))

### `MATH-244` — descriptive_set_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume iterated projections or complements of analytic sets remain Lebesgue measurable in ZFC without extra set-theoretic axioms.
- **WHEN:** Analyzing measurability of quantifier-alternating sets (projections of co-analytic sets or co-projections of analytic sets) in real analysis
- **WHY:** Alternating existential and universal projections on Borel sets climbs the projective hierarchy to Sigma^1_2 and Pi^1_2, where ZFC neither proves nor refutes Lebesgue measurability; assuming measurability implicitly invokes large-cardinal or projective determinacy axioms beyond ZFC.
- **PROOF:** In ZFC, every analytic (Sigma^1_1) and co-analytic (Pi^1_1) set is universally/Lebesgue measurable, but at the next projective level, Godel showed that in the constructible universe L there exist Sigma^1_2 (PCA: projection of a co-analytic set) subsets of R that are not Lebesgue measurable. ([source](https://mathoverflow.net/questions/356214/is-the-co-projection-of-the-projection-of-a-borel-set-lebesgue-measurable))

### `MATH-245` — product_measures_integration (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT infer joint product measurability or equality of iterated integrals of a bounded function f(x,y) from separate measurability of all x- and y-sections.
- **WHEN:** Applying Fubini/Tonelli to a function shown to be measurable in each coordinate separately rather than jointly measurable on the product sigma-algebra
- **WHY:** Separate measurability in each variable does not imply joint measurability with respect to the product sigma-algebra (nor its completion), and under CH or weaker cardinal assumptions (Joseph Shipman, Trans. AMS 1990) iterated integrals of separately measurable [0,1]-valued functions can disagree.
- **PROOF:** Under the Continuum Hypothesis (CH), Waclaw Sierpinski constructed a subset S of [0,1]^2 (from a well-ordering of order type omega_1) whose horizontal sections are countable and vertical sections are co-countable; f = 1_S is separately Lebesgue-measurable on every slice yet has iterated integrals 0 and 1. ([source](https://mathoverflow.net/questions/319895/fubini-without-ch))

### `MATH-251` — probability_measure_extensions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER invoke the Kolmogorov extension theorem for an infinite projective family of probability measures on arbitrary measurable spaces without Polish, standard Borel, or perfect-measure hypotheses.
- **WHEN:** Constructing stochastic processes or infinite-product measures over abstract measurable state spaces lacking inner regularity or standard Borel structure
- **WHY:** Countable additivity of the projective limit relies on inner approximation by compact sets (via Prokhorov/Polish topology or Marczewski perfectness) so that nested decreasing cylinder sets with positive measure have nonempty intersection; without this, the intersection can be empty and countable additivity fails.
- **PROOF:** Andersen and Jessen constructed a consistent projective family of probability measures on an infinite product of non-standard measurable spaces whose finitely additive cylinder set function cannot be extended to a countably additive probability measure on the product sigma-algebra. ([source](https://mathoverflow.net/questions/118636/topological-conditions-of-kolmogorov-extension-theorem))

### `MATH-252` — differentiation_and_covering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER substitute shrinking axis-aligned rectangles of arbitrary aspect ratio for Euclidean balls or cubes in the Lebesgue differentiation theorem for general L^1(R^d) functions.
- **WHEN:** Differentiating integrals or bounding maximal operators over multi-parameter families of anisotropic rectangles or tubes in R^d (d >= 2)
- **WHY:** Vitali's 5r-covering lemma relies on comparable aspect ratios (doubling balls/cubes); highly eccentric rectangles can overlap in logarithmic patterns (hyperbolic cross / Perron-tree geometry) that destroy weak-(1,1) control and break pointwise differentiation in L^1.
- **PROOF:** While centered ball averages converge a.e. for all f in L^1(R^d) via Vitali covering and weak-(1,1) Hardy-Littlewood bounds, the strong maximal operator over arbitrary axis-parallel rectangles fails weak-type (1,1), and L^1 differentiation along rectangles fails (requiring L(log L)^{d-1} integrability by Jessen-Marcinkiewicz-Zygmund). ([source](https://terrytao.wordpress.com/2026/10/02/247a-notes-2-the-hardy-littlewood-maximal-function-and-applications/))

### `MATH-253` — differentiation_and_covering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT rely on the Besicovitch covering theorem or the Besicovitch-Federer projection theorem in infinite-dimensional Banach spaces or step-2 Carnot/Heisenberg groups.
- **WHEN:** Extending geometric measure theory differentiation, rectifiability, or covering proofs from R^n to Banach spaces or sub-Riemannian Carnot metrics
- **WHY:** Euclidean Besicovitch bounded-multiplicity ball coverings depend on finite-dimensional Euclidean angle/cone geometry; in infinite dimensions or Carnot-Caratheodory metrics, balls lack bounded overlap multiplicity, breaking measure differentiation and rectifiability projections.
- **PROOF:** David Bate, Marianna Csornyei, and Bobby Wilson (arXiv:1506.08431) constructed in every infinite-dimensional separable Banach space X a purely unrectifiable set of finite H^1-measure whose image under every nonzero x* in X* has positive Lebesgue measure, refuting Besicovitch-Federer; Preiss-Tiser and Rigot similarly showed Besicovitch covering fails in infinite-dimensional Hilbert spaces and Carnot/Heisenberg groups. ([source](https://arxiv.org/html/1506.08431v1))

### `MATH-254` — ergodic_theory_subsequences (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER extrapolate Bourgain's pointwise ergodic theorem for polynomial subsequences from L^p (p > 1) down to the endpoint space L^1.
- **WHEN:** Proving pointwise almost-everywhere convergence of sparse or polynomial-time Birkhoff averages (such as n^2 or primes) for L^1 observables
- **WHY:** Unlike full Cesaro averages (where Birkhoff's maximal inequality is weak-type (1,1)), sparse arithmetic subsequences lack weak-(1,1) maximal bounds, allowing L^1 spikes to produce almost-everywhere oscillation and divergence despite convergence for every p > 1.
- **PROOF:** Jean Bourgain (1988) proved pointwise a.e. convergence of (1/N) sum_{n=1}^N f(T^{n^2} x) for all f in L^p (p > 1), but Zoltan Buczolich and R. Daniel Mauldin (Annals of Mathematics, Vol. 171, 2010) proved the squares are L^1-universally bad by constructing an ergodic system and f in L^1 whose square averages diverge almost everywhere. ([source](https://annals.math.princeton.edu/2010/171-3/p02))

### `MATH-255` — infinite_ergodic_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume Birkhoff averages on an infinite-measure conservative ergodic system can be stabilized to a finite nonzero a.e. limit by deterministic norming constants b_n.
- **WHEN:** Studying long-time Cesaro averages or recurrence of sigma-finite dynamical systems with mu(X) = infinity
- **WHY:** In infinite measure, return times have infinite expectation and heavy-tailed excursions dominate finite windows, so deterministic constants b_n either overshoot almost always (limit 0) or undershoot infinitely often (limsup infinity); only ratios S_n f / S_n g converge a.e.
- **PROOF:** Jon Aaronson's non-normalization theorem proves that for any conservative ergodic infinite-measure-preserving transformation T and any positive sequence b_n, Birkhoff sums S_n f / b_n of positive L^1 functions satisfy either liminf = 0 a.e. or limsup = infinity a.e. (necessitating Hopf's ratio ergodic theorem instead), and Poincare recurrence fails on any dissipative wandering part. ([source](https://mathoverflow.net/questions/242811/normalization-in-birkhoffs-theorem-and-its-failure-in-infinite-measure-spaces))

### `MATH-267` — smooth_vs_ck_manifolds (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER identify the tangent space T_p M of a C^k manifold (1 <= k < infinity) with the space of point derivations on germs of C^k functions at p.
- **WHEN:** When defining or computing tangent vectors via algebraic derivations on finite-differentiability C^k manifolds.
- **WHY:** Unlike C^infinity or C^omega, the maximal ideal m_p of C^k germs vanishing at p is not generated by coordinate functions modulo m_p^2: every product in m_p^2 gains extra differentiability (k+1 derivatives at p), leaving an infinite-dimensional space of non-geometric derivations.
- **PROOF:** MathOverflow Q23478/61238 (answer citing Newns & Walker 1956, J. Lond. Math. Soc. 31, 400-406; Abraham-Marsden-Ratiu 1988; comment by Ilya Zakharevich): T_p M is isomorphic to derivations of C^k germs only for k = infinity or k = omega, failing for all finite k >= 1. ([source](https://mathoverflow.net/questions/23478/examples-of-common-false-beliefs-in-mathematics/61238))

### `MATH-272` — regular_sequence_permutation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER permute elements of a regular sequence in a non-local or ungraded ring and assume the permuted sequence remains regular.
- **WHEN:** Reordering Koszul or regular sequences in polynomial rings or non-local Noetherian rings to compute depth or quotients
- **WHY:** Permutation invariance of regular sequences requires either a Noetherian local ring (with elements in the maximal ideal) or a positively graded setting; globally, components away from the intersection locus allow later elements to act as zero-divisors when moved earlier.
- **PROOF:** In the non-local Noetherian ring k[x, y, z], (x, y(1-x), z(1-x)) is a regular sequence (since k[x, y, z]/(x) is k[y, z] where y, z is regular), whereas permuting to (y(1-x), z(1-x), x) fails regularity because in k[x, y, z]/(y(1-x)) the element z(1-x) annihilates the nonzero residue class of y. ([source](https://stacks.math.columbia.edu/tag/0AUH))

### `MATH-277` — grunwald_wang_special_case (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER deduce global n-th power existence from being an n-th power locally at almost all primes without checking Grunwald-Wang 2-power special cases.
- **WHEN:** Applying local-global principles for n-th powers or cyclic extensions when 2^k divides n and prime 2 is excluded or omitted
- **WHY:** In the special case where the 2-adic cyclotomic extension fails to be cyclic (such as 8th powers over Q), local solvability at every odd prime is forced by quadratic-residue arithmetic while still failing at p = 2 and globally.
- **PROOF:** Wilhelm Grunwald's 1933 local-global theorem was refuted by Shianghao Wang (1948), who proved 16 = 2^4 is an 8th power in Q_p for every odd prime p (since at least one of -1, 2, -2 is a square mod p), yet v_2(16) = 4 is not divisible by 8 so 16 is not an 8th power in Q_2 or Q. ([source](https://www.ihes.fr/~rzhang/files/HonorsThesis.pdf))

### `MATH-279` — noetherian_infinite_krull_dimension (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a Noetherian ring has finite Krull dimension when it is not local or finitely generated over a field or Z.
- **WHEN:** Running induction on Krull dimension for arbitrary commutative Noetherian rings without localizing at a prime first
- **WHY:** Although every prime ideal in a Noetherian ring has finite height by Krull's height theorem, the supremum of heights over all maximal ideals can diverge to infinity unless the ring is local or semi-local.
- **PROOF:** Masayoshi Nagata constructed a Noetherian ring of infinite Krull dimension by localizing S = k[x_1, x_2, ...] at S \ union p_i, where the prime ideals p_i are generated by disjoint blocks of variables of strictly growing sizes m_{i+1} - m_i; every ideal lies in only finitely many maximal ideals, yet their heights are unbounded. ([source](https://mathoverflow.net/questions/21067/noetherian-rings-of-infinite-krull-dimension))

### `MATH-282` — nonnormal_spectral_analysis (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT infer transient stability or uniform smallness of \|e^{tA}\| or \|A^k\| solely from eigenvalues lying strictly in the stable region
- **WHEN:** Bounding finite-time amplification or linearized fluid/control stability for dynamical systems driven by non-normal matrices (A^*A != AA^*)
- **WHY:** Non-normal matrices can have skewed, nearly collinear eigenvectors whose initial destructive cancellation breaks down over intermediate times, producing huge energy amplification before asymptotic decay takes over; peak transient growth is governed by the \varepsilon-pseudospectrum and Kreiss Matrix Theorem, not eigenvalues alone.
- **PROOF:** L. N. Trefethen and M. Embree ("Spectra and Pseudospectra", Princeton University Press, 2005) and Oxford/SIAM fluid-stability analyses show that linearized shear-flow operators (e.g., pipe Poiseuille and boundary layers) have all eigenvalues in the left half-plane yet exhibit \varepsilon-pseudospectra protruding into the right half-plane, driving massive transient growth that triggers turbulence. ([source](https://people.maths.ox.ac.uk/trefethen/papers.html))

### `MATH-283` — unbounded_operators_domains (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT deduce that two self-adjoint operators strongly commute (have commuting spectral projections or unitary groups) solely from ABx = BAx on a dense invariant domain
- **WHEN:** Constructing joint spectral resolutions or integrating Lie-algebraic commutation relations of unbounded operators in quantum mechanics or PDEs
- **WHY:** Formal commutation on a dense core does not control domain boundaries or closure extensions; the generated one-parameter unitary groups e^{itA} and e^{isB} can fail to commute unless stronger joint analytic-vector or resolvent commutation hypotheses hold.
- **PROOF:** Edward Nelson's 1959 counterexample ("Analytic vectors", Reed & Simon Section VIII.5) exhibits two essentially self-adjoint operators A and B that commute algebraically on a common invariant dense domain of vectors analytic for each operator separately, yet their unitary groups e^{itA} and e^{isB} fail to commute. ([source](https://mathoverflow.net/questions/386622/local-commutativity-of-self-adjoint-operators))

### `MATH-284` — weak_topologies_convergence (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT extrapolate reflexive-space weak-nullity intuitions (such as e_n -> 0 weakly in \ell^p for 1 < p < \infty) to the sequence space \ell^1
- **WHEN:** Assuming bounded sequences in \ell^1 (or standard basis vectors) have weakly convergent subsequences or converge weakly to zero
- **WHY:** Because (\ell^1)^* = \ell^\infty is rich enough to separate any sliding hump from zero, \ell^1 has Schur's property: every weakly convergent sequence in \ell^1 is already norm convergent, so no sequence bounded away from zero in norm can converge weakly to zero.
- **PROOF:** By Schur's theorem (proved via a sliding-hump construction in \ell^\infty), weak and norm convergence of sequences coincide in \ell^1, so the standard unit basis (e_n) with \|e_n\|_{\ell^1} = 1 fails to converge weakly to 0 in \ell^1 even though e_n -> 0 weakly in every \ell^p for 1 < p < \infty (Joel Shapiro functional analysis notes). ([source](https://joelshapiro.org/Pubvit/Downloads/joel_weaktop.pdf))

### `MATH-287` — hahn_banach_duality (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT invoke Hahn-Banach extension or hyperplane separation theorems on topological vector spaces that lack local convexity
- **WHEN:** Constructing separating continuous linear functionals or nontrivial dual pairings on quasi-normed or F-spaces such as L^p([0,1]) for 0 < p < 1
- **WHY:** Hahn-Banach requires convex absorbing neighborhoods to bound sublinear Minkowski functionals; without local convexity, the convex hull of every nonempty open neighborhood can be the entire space, collapsing the topological dual to \{0\}.
- **PROOF:** For 0 < p < 1, L^p([0,1]) is a complete metric topological vector space that fails to be locally convex and has a trivial continuous dual (L^p([0,1]))^* = \{0\}, possessing no nonzero continuous linear functionals to separate points or extend (Day's normed spaces / L^p counterexamples). ([source](https://www.scribd.com/document/350432458/An-Introduction-to-Banach-Space-Theory-R-E-Megginson-pdf))

### `MATH-289` — operator_theory_spectrum (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume the spectral radius T -> r(T) or spectrum T -> \sigma(T) is continuous in the operator norm topology on B(H)
- **WHEN:** Passing a norm-convergent sequence of bounded operators T_n -> T on a Hilbert or Banach space through spectral-radius limits
- **WHY:** While r(T) is upper semicontinuous in norm, it fails lower semicontinuity in non-commutative operator algebras B(H); norm limits of nilpotent blocks can assemble infinite products of weights via Gelfand's formula that force r(T) > 0 despite r(T_n) = 0 for every n.
- **PROOF:** Shizuo Kakutani's weighted-shift construction (detailed in Halmos's "A Hilbert Space Problem Book" and Aupetit's "A Primer on Spectral Theory") exhibits a sequence of nilpotent weighted shifts T_n on \ell^2 with r(T_n) = 0 converging in operator norm to an operator T with r(T) > 0. ([source](https://matwbn.icm.edu.pl/ksiazki/bcp/bcp30/bcp3014.pdf))

### `MATH-291` — banach_space_foundations (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume every separable (or even separable reflexive) Banach space has a Schauder basis or the Approximation Property
- **WHEN:** Expanding vectors of an arbitrary separable Banach space into norm-convergent basis series or approximating compact operators by finite-rank operators
- **WHY:** Unlike Hilbert spaces, separable reflexive Banach spaces need not admit finite-rank approximations of the identity uniformly on compact sets, so compact operators on such spaces need not be norm limits of finite-rank operators and Schauder bases need not exist.
- **PROOF:** Per Enflo's 1973 Acta Mathematica paper ("A counterexample to the approximation problem in Banach spaces") constructed a separable reflexive Banach space (realizable as a subspace of c_0) that fails the Approximation Property and therefore possesses no Schauder basis. ([source](https://mathoverflow.net/questions/212566/is-there-a-quotient-of-c-0-without-the-approximation-property))

### `MATH-292` — operator_theory_subspaces (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume every bounded linear operator on an infinite-dimensional complex Banach space has a non-trivial closed invariant subspace
- **WHEN:** Decomposing general bounded Banach-space operators into invariant blocks or proper closed subspaces without compactness or Hilbert-space structure
- **WHY:** While compact operators admit invariant subspaces by Lomonosov's theorem, general bounded operators on Banach spaces (even \ell^1) can generate dense orbits from every nonzero vector, leaving \{0\} and the whole space as their only closed invariant subspaces.
- **PROOF:** Per Enflo (Acta Mathematica 158, 1987) and Charles J. Read (BLMS 16, 1984; BLMS 17, 1985, specifically on \ell^1) constructed explicit bounded linear operators on separable Banach spaces—including the classical space \ell^1—with no non-trivial closed invariant subspaces. ([source](https://perenflo.com/math))

### `MATH-294` — martingale_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT conclude a local martingale is a true martingale merely because the fixed-time family {M_t : t >= 0} is L^2-bounded or uniformly integrable.
- **WHEN:** Checking whether a local martingale satisfies the martingale identity E[M_t | F_s] = M_s using fixed-t integrability bounds.
- **WHY:** True martingality of a local martingale is equivalent to Class DL—uniform integrability across all bounded stopping times τ <= T—not merely across deterministic times t, where mass can escape via stopped extreme paths M_{t ∧ τ_n}.
- **PROOF:** In RiskHub §5–7, M_t = 1/|B_t| in R^3 with |B_0|=1 satisfies E[M_t^2] <= 1.28 for all t >= 0 (bounded in L^2, hence fixed-time UI), yet E[M_1] = 2Φ(1) - 1 = 0.68269 (31.73% lost) and P(sup_{s<=1} M_s >= y) ~ 0.317/y gives E[sup_{s<=1} M_s] = ∞. ([source](https://riskhub.org/blogs/local-martingales-vs-true-martingales))

### `MATH-295` — filtration_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume projecting a continuous local martingale onto a coarser filtration preserves path continuity or cures strict local martingality.
- **WHEN:** Taking optional projections onto restricted filtrations in filtering, partial-information control, or bubble models.
- **WHY:** Filtration shrinkage removes stopping times of the richer filtration G, turning remaining F-stopping times into totally inaccessible times where the projected strict local martingale develops jumps while retaining its expectation leak.
- **PROOF:** Philip Protter (2014, arXiv:1307.2436v3, 'Strict Local Martingales With Jumps') constructs strict local martingales with totally inaccessible jumps by projecting continuous Delbaen-Shirakawa strict local martingales onto a smaller filtration F (unlike Lévy processes, none of which can be strict local martingales). ([source](https://arxiv.org/html/1307.2436v3))

### `MATH-300` — conditional_probability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER condition a probability distribution on a probability-zero set like {X = Y} without specifying the generating σ-algebra or limiting neighborhood family.
- **WHEN:** Computing conditional distributions on zero-measure manifolds, great circles, or equality constraints in continuous spaces.
- **WHY:** P(A|B) = P(A ∩ B)/P(B) is undefined as 0/0 on null events, and two coordinate functions sharing the same zero-level set generate distinct sub-σ-algebras and distinct ε-strip limits with different Jacobians, producing contradictory conditional densities.
- **PROOF:** MathOverflow #118160 shows that for i.i.d. standard normal (X, Y), conditioning on the measure-zero line {X = Y} yields different conditional laws for X depending on whether one conditions on Z_1 = X - Y = 0 versus Z_2 = X/Y = 1 (the Borel-Kolmogorov paradox). ([source](https://mathoverflow.net/questions/118160/which-limit-to-take-as-a-key-applied-math-decision))

### `MATH-305` — causal_inference (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT treat all pre-treatment covariates as unconditionally safe to adjust for without checking whether an observed covariate sits as a collider on an M-shaped path.
- **WHEN:** When selecting baseline adjustment sets in observational studies or automated covariate-selection pipelines.
- **WHY:** A pre-treatment variable can still be a common effect of two unmeasured confounders (one affecting treatment, one affecting outcome), so adjusting for it introduces collider bias rather than removing confounding.
- **PROOF:** Ding & Miratrix (2015, Journal of Causal Inference 3(1): 41-57) analyzed M-bias (A <- U1 -> C <- U2 -> Y), proving conditioning on pre-treatment C opens a spurious back-door path between U1 and U2, while also showing sensitivity analysis is needed because mild direct confounding between A and Y via C often outweighs pure M-bias. ([source](https://arxiv.org/abs/1408.0324))

### `MATH-307` — causal_inference (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT expect baseline-adjusted ANCOVA and unadjusted change-score regressions to agree on group effects in non-randomized pre-post studies.
- **WHEN:** When modeling pre-test/post-test observational cohorts or non-equivalent control group designs.
- **WHY:** Because baseline status differs between pre-existing groups, regression to the mean and structural causal links between group and baseline cause ANCOVA and difference-in-means to diverge systematically without an explicit causal model.
- **PROOF:** Lord (1967), Holland & Rubin (1983/1986), and Pearl (2016, Journal of Causal Inference, "Lord's Paradox Revisited") showed two statisticians analyzing the same dining-hall weight data reach opposite conclusions via ANCOVA vs gain scores because each answers a distinct causal question depending on the unobservable causal graph linking group assignment to baseline. ([source](https://ftp.cs.ucla.edu/pub/stat_ser/r436-reprint-aop.pdf))

### `MATH-308` — epidemiology_measures (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER diagnose confounding or compare marginal versus conditional causal estimates using changes in an odds ratio or hazard ratio after covariate adjustment.
- **WHEN:** When running logistic or Cox proportional-hazards regressions with and without prognostic covariates.
- **WHY:** Noncollapsibility changes the conditional odds ratio strictly by nonlinear Jensen-like averaging over baseline risk heterogeneity, misleading analysts into claiming confounding where none exists or misinterpreting marginal effects.
- **PROOF:** Greenland, Pearl, & Robins (1999, Statistical Science 14(1): 29-46, "Confounding and Collapsibility in Causal Inference") proved that unlike risk differences and risk ratios, the odds ratio and hazard ratio are mathematically noncollapsible: adjusting for a baseline covariate strictly unrelated to treatment still shifts the odds ratio away from the marginal value. ([source](https://projecteuclid.org/journals/statistical-science/volume-14/issue-1/Confounding-and-Collapsibility-in-Causal-Inference/10.1214/ss/1009211805.short))

### `MATH-309` — decision_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume the coordinate-wise sample mean or MLE is admissible under total squared-error loss when estimating three or more parameters simultaneously.
- **WHEN:** When proving optimality/admissibility of multi-parameter estimators or designing joint estimation losses in d >= 3.
- **WHY:** In dimension three or higher, radial noise inflates ||X||^2 disproportionately, so shrinking independent estimates toward a common origin or grand mean uniformly reduces aggregate squared error regardless of independence.
- **PROOF:** Stein (1956) and James & Stein (1961) proved that for X ~ N(theta, I_d) with d >= 3, the sample mean X is inadmissible under sum-of-squares loss; the James-Stein shrinkage estimator (1 - c / ||X||^2)X strictly achieves lower total MSE for every true theta in R^d, even across completely unrelated quantities (contrast d = 1, 2 where X is admissible). ([source](https://www.statslab.cam.ac.uk/~rjs57/SteinParadox.pdf))

### `MATH-311` — ergodicity_probability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER optimize sequential single-trajectory decisions by maximizing the one-step ensemble expected value in a multiplicative or non-ergodic process.
- **WHEN:** When modeling compounding wealth, leverage, biological fitness, or iterative multiplicative random processes.
- **WHY:** Multiplicative dynamics break ergodicity: rare exponentially lucky ensemble paths pull the cross-sectional mean upward while almost every individual time-series trajectory experiences ruin.
- **PROOF:** Peters (2011, Quantitative Finance 11(11): 1593-1602, arXiv:0902.2965; 2019 Nature Physics) analyzed a fair coin toss giving +50% (x1.5) on heads and -40% (x0.6) on tails: the ensemble average gains +5% per round, yet any single player's time average multiplies by 1.5 x 0.6 = 0.9 every two flips and decays exponentially to zero. ([source](https://arxiv.org/abs/0902.2965))

### `MATH-312` — panel_econometrics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER interpret a standard Two-Way Fixed Effects regression coefficient as a convex average treatment effect under staggered adoption timing.
- **WHEN:** When specifying difference-in-differences panel estimators across units treated at different calendar dates.
- **WHY:** Using already-treated cohorts as controls subtracts changes in their own evolving treatment effect, contaminating the pooled slope with negative weights under treatment-effect heterogeneity.
- **PROOF:** Goodman-Bacon (2021, Journal of Econometrics, "Difference-in-Differences with Variation in Treatment Timing") proved algebraically that TWFE decomposes into all 2x2 DiD pairs—including early-treated units acting as controls for later-treated units—assigning negative weights when dynamic treatment effects evolve, which can invert a strictly positive true effect into a negative estimate. ([source](https://econpapers.repec.org/RePEc:eee:econom:v:225:y:2021:i:2:p:254-277))

### `MATH-314` — measure_theoretic_probability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER define a conditional probability distribution on a measure-zero event in continuous spaces solely by the geometric subset without specifying its limiting parameterization.
- **WHEN:** When deriving exact conditional densities on continuous manifolds, Bayesian coordinate transformations, or probabilistic programming constraints.
- **WHY:** A single probability-zero event corresponds to incompatible limits of positive-probability neighborhoods under different coordinate charts or sigma-algebras, making the conditional density ill-defined without the ambient coordinate map.
- **PROOF:** The Borel-Kolmogorov paradox shows that conditioning a continuous uniform distribution on a sphere onto a measure-zero great circle produces completely different conditional densities depending on whether the limiting zero-width strip is parameterized by latitude circles or longitudinal meridians. ([source](https://arxiv.org/pdf/2603.27038))

### `MATH-322` — coordinate_descent_convergence (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume exact cyclic coordinate descent on a continuously differentiable (C^1) function converges to a stationary point with nabla f = 0.
- **WHEN:** Proving global convergence of alternating minimization or cyclic coordinate search on nonconvex C^1 multivariable objectives.
- **WHY:** Even with exact 1D line searches along every coordinate axis and continuous differentiability, iterates in three or more variables can converge to a closed non-stationary limit cycle where the gradient remains strictly bounded away from zero unless convexity or block-uniqueness holds.
- **PROOF:** M. J. D. Powell (1973), 'On search directions for minimization algorithms', Math. Programming 4: 193-201 (USP reference): constructs a C^1 function of 3 variables where exact cyclic coordinate descent converges to a closed loop of non-stationary points. ([source](https://users.ime.usp.br/~egbirgin/publications/bmcoor.pdf))

### `MATH-323` — operator_splitting_admm (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT extend 2-block ADMM convergence proofs to 3-block or multi-block convex separable problems without strong convexity, proximal terms, or restricted step sizes.
- **WHEN:** Applying direct Gauss-Seidel multi-block Alternating Direction Method of Multipliers to linearly constrained convex optimization with m >= 3 blocks.
- **WHY:** While 2-block ADMM is globally convergent for any penalty parameter gamma > 0, adding a third sequential block breaks Fejér monotonicity of the primal-dual iterate error and causes iterates to diverge or cycle away from optimality even on simple convex objectives.
- **PROOF:** Chen, He, Ye & Yuan (2016), 'The Direct Extension of ADMM for Multi-Block Convex Minimization Problems is Not Necessarily Convergent', Math. Programming (Stanford PDF): constructs an explicit 3-block linearly constrained convex counterexample where direct e-ADMM diverges. ([source](https://web.stanford.edu/~yyye/ADMM-final.pdf))

### `MATH-328` — multivariable_second_order (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER deduce that x* is a multivariable local minimum from proving that every 1D straight-line restriction t -> f(x* + t*d) has a strict local minimum at t = 0.
- **WHEN:** Proving local optimality in R^n (n >= 2) or function spaces by analyzing scalar restrictions along individual lines through a critical point.
- **WHY:** Every straight line through the origin leaves the parabolic horn x^2 < y < 2x^2 outside a small enough 1D neighborhood of t = 0, so a function can be strictly positive near 0 on every line while taking strictly negative values along curved paths arbitrarily close to the origin.
- **PROOF:** Giuseppe Peano's counterexample f(x, y) = (y - x^2)(y - 2x^2): along every straight line y = mx (and x = 0), f has a strict local minimum at (0,0), yet along the parabola y = (3/2)x^2, f(x, 1.5 x^2) = -(1/4)x^4 < 0 arbitrarily close to (0,0). ([source](https://math.stackexchange.com/questions/3358931/let-fx-y-y-x2y-2x2-show-that-on-any-straight-line-through-0-0))

### `MATH-329` — infinite_dimensional_optimality (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume f'(0) = 0 and f''(0)(d, d) > 0 for all d != 0 in an infinite-dimensional Hilbert space implies 0 is a local minimum.
- **WHEN:** Establishing second-order sufficient optimality conditions in infinite-dimensional Hilbert or Banach spaces without uniform coercivity alpha ||d||^2.
- **WHY:** In infinite dimensions, strictly positive Hessian eigenvalues 1/k -> 0 lack a uniform positive lower bound, allowing cubic or higher-order terms along high-index basis vectors (1/n) e_n to dominate the shrinking quadratic term arbitrarily close to zero.
- **PROOF:** Hilbert space l^2 counterexample f(x) = sum_{k=1}^inf (x_k^2 / k - 2 x_k^3): nabla f(0) = 0 and f''(0)(d, d) = sum (2/k) d_k^2 > 0 for all d != 0, yet along e_n / n we have f(e_n / n) = 1/n^3 - 2/n^3 = -1/n^3 < 0 with ||e_n / n|| = 1/n -> 0. ([source](https://math.stackexchange.com/questions/4667283/does-strictly-positive-definite-imply-local-minimum))

### `MATH-330` — lavrentiev_phenomenon (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume smooth or Lipschitz trial functions approximate the Sobolev infimum, or that C^inf superlinear strictly convex integrands yield Euler-Lagrange minimizers.
- **WHEN:** Applying the direct method, finite-element discretization, or Euler-Lagrange necessary equations to variational integrals on Sobolev spaces W^{1,p}.
- **WHY:** The Lavrentiev phenomenon creates a strict gap inf_{Lip} I(u) > inf_{W^{1,p}} I(u) even for smooth superlinear strictly convex Lagrangians, trapping piecewise-smooth approximations at a higher energy and preventing rough Sobolev minimizers from satisfying weak Euler-Lagrange equations.
- **PROOF:** B. Manià (1934) I(u) = int_0^1 (t^3 - u)^2 (u')^6 dt (u(0)=0, u(1)=1) has W^{1,1} infimum 0 vs strictly positive Lipschitz infimum; J. M. Ball & V. J. Mizel (1985, Arch. Rational Mech. Anal.) constructed C^inf superlinear strictly convex integrands exhibiting the same Lavrentiev gap and Euler-Lagrange failure. ([source](https://arxiv.org/html/2612.25529v1))

### `MATH-331` — multidimensional_variational_convexity (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER substitute the Legendre-Hadamard (rank-one convexity) condition for Morrey's quasiconvexity when proving weak* lower semicontinuity of vector-valued variational integrals.
- **WHEN:** Applying Tonelli's direct method to multidimensional vector-valued integral functionals int_Omega f(nabla u) dx for m >= 3, n >= 2.
- **WHY:** For vector-valued mappings, sequential weak* lower semicontinuity is equivalent to quasiconvexity rather than rank-one convexity; Šverák's counterexample shows rank-one convex integrands can still lower energy under multidimensional gradient oscillations.
- **PROOF:** Vladimír Šverák (1992, Proc. Roy. Soc. Edinburgh): constructed a quartic polynomial integrand on M^{m x n} (m >= 3, n >= 2) that is rank-one convex (satisfying Legendre-Hadamard) yet fails Morrey's quasiconvexity, refuting Morrey's conjecture. ([source](https://sites.pitt.edu/~lewicka/3020/SverakQuasiconvexity.pdf))

### `MATH-336` — hyperbolic_pdes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume the entropy or local energy inequality guarantees uniqueness for weak solutions of multi-D hyperbolic conservation laws
- **WHEN:** Proving well-posedness or uniqueness for bounded weak solutions of multi-dimensional Euler or compressible gas dynamics systems
- **WHY:** Unlike 1D scalar laws where Oleinik's condition suffices, multi-D systems admit convex-integration subsolutions generating infinitely many oscillatory weak solutions satisfying all entropy inequalities.
- **PROOF:** De Lellis and Szekelyhidi (arXiv:0712.3288, 2009) and Chiodaroli-De Lellis-Kreml constructed infinitely many admissible weak solutions satisfying local and global energy/entropy inequalities from identical Riemann or compactly supported initial data for multi-dimensional Euler equations. ([source](https://arxiv.org/abs/0712.3288))

### `MATH-337` — parabolic_pdes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER claim uniqueness for the Cauchy problem of the heat equation on unbounded domains without an explicit spatial growth bound
- **WHEN:** Solving linear parabolic PDEs such as u_t = u_xx on R x [0, T] from given initial data u(0, x)
- **WHY:** Energy and maximum-principle uniqueness fail when heat energy leaks in from spatial infinity faster than exp(c x^2), admitting nonzero smooth solutions with identically zero initial data.
- **PROOF:** Andrey Tychonoff (1935) constructed a smooth nonzero solution u(t,x) = sum_{k>=0} psi^(k)(t) x^{2k}/(2k)! with psi(t) = exp(-t^{-nu}) (nu > 1 for t > 0, 0 for t <= 0) satisfying u_t = u_xx and u(0,x) = 0; uniqueness holds only under growth |u(t,x)| <= C exp(c x^2). ([source](https://arxiv.org/pdf/1006.5300))

### `MATH-338` — dynamical_systems (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a center manifold of a C^infinity or real-analytic vector field is unique, analytic, or even C^infinity smooth
- **WHEN:** Reducing a smooth or analytic dynamical system to its center manifold near a non-hyperbolic fixed point
- **WHY:** Spectral gap ratios cap the finite differentiability C^k of center manifolds, and distinct manifolds differ by infinitely flat exp(-1/x^2) terms invisible to formal Taylor series.
- **PROOF:** Sebastian van Strien (Math. Z. 166, 1979, "Center Manifolds are not C^infinity") proved smooth/analytic systems need not admit C^infinity center manifolds; Carr (1981) and Sijbrand (TAMS, 1985) showed x' = x^2, y' = -y has infinitely many center manifolds differing by flat exp(-1/x) terms. ([source](https://arxiv.org/html/2612.00767v2))

### `MATH-339` — dynamical_systems (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER infer asymptotic stability of a nonlinear time-varying ODE from strictly negative Lyapunov exponents of its linearization without verifying Lyapunov regularity
- **WHEN:** Certifying stability of non-autonomous dynamical systems via first-approximation Lyapunov exponents
- **WHY:** Without Lyapunov's regularity condition on the time-varying linear system, non-uniform transient growth overwhelms negative characteristic exponents under small nonlinear perturbations.
- **PROOF:** Oskar Perron (1930) constructed a non-autonomous system whose linear first approximation has strictly negative Lyapunov exponents along the trivial solution, yet the zero solution of the original nonlinear system is Lyapunov unstable—known as the Perron effect. ([source](https://scispace.com/pdf/time-varying-linearization-and-the-perron-effects-2aibyyngmu.pdf))

### `MATH-344` — riemannian_geometry (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply Gauss's Theorema Egregium or C^2 curvature obstructions to C^1 isometric embeddings or immersions
- **WHEN:** Ruling out isometric embeddings of Riemannian surfaces or manifolds into low-codimension Euclidean space
- **WHY:** Gauss curvature requires second derivatives (C^2); dropping regularity to C^1 lets convex-integration corrugations absorb metric deficits and violate C^2 rigidity completely.
- **PROOF:** John Nash and Nicolaas Kuiper proved any short smooth embedding into R^{n+1} can be uniformly approximated by a C^1 isometric embedding—allowing a flat torus T^2 to embed C^1-isometrically inside an arbitrarily small epsilon-ball in R^3, evading Hilbert's C^2 curvature obstruction. ([source](https://arxiv.org/pdf/1808.01157))

### `MATH-345` — linear_pdes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume every smooth-coefficient linear PDE admits local solutions even in the sense of distributions
- **WHEN:** Invoking Cauchy-Kovalevskaya local solvability intuition for linear PDEs whose coefficients are C^infinity but not real-analytic
- **WHY:** Cauchy-Kovalevskaya strictly requires real-analyticity; non-analytic smooth right-hand sides can violate local solvability conditions and destroy even distributional solutions on every open set.
- **PROOF:** Hans Lewy (Annals of Mathematics 66, 1957) constructed a first-order linear PDE with polynomial/smooth coefficients on R^3 and a C^infinity right-hand side f for which no solution exists—even as a distribution—on any open neighborhood. ([source](https://arxiv.org/pdf/math/0304335))

### `MATH-346` — elliptic_pdes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume the unique continuation property holds for second-order uniformly elliptic PDEs with merely Holder-continuous coefficients
- **WHEN:** Proving zero-set rigidity or Cauchy uniqueness for elliptic equations in dimension n >= 3 with non-Lipschitz leading coefficients
- **WHY:** Carleman estimates and Garofalo-Lin monotonicity require Lipschitz leading coefficients; below Lipschitz (even C^{0,alpha} for every alpha < 1), oscillating constructions produce nontrivial solutions vanishing on open sets.
- **PROOF:** A. Plis (1963) for non-divergence form and V. G. Miller (1974) for divergence-form uniformly elliptic PDEs in n >= 3 constructed Holder-continuous coefficients breaking unique continuation; N. Mandache extended failure to coefficients Holder of every order alpha in (0,1), matching Garofalo-Lin's (1986) sharp Lipschitz threshold. ([source](https://arxiv.org/pdf/2507.23614))

### `MATH-351` — hamiltonian_dynamics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER infer eternal action-variable stability from KAM invariant tori in >= 3 degrees of freedom or when det(d^2 H_0/dI^2) degenerates
- **WHEN:** Analyzing long-term stability of near-integrable Hamiltonian systems with n >= 3 degrees of freedom
- **WHY:** For n >= 3, n-dimensional KAM tori no longer disconnect the (2n-1)-dimensional energy surface, allowing transition chains along resonant webs (Arnold diffusion) to drift O(1) in action space.
- **PROOF:** Unlike 2-DOF systems where 2-tori trap trajectories inside 3D energy shells, Arnold's mechanism in n >= 3 DOF constructs transition chains of whiskered tori along resonant NHIMs causing O(1) action drift; additionally, Kolmogorov non-degeneracy det(d^2 H_0/dI^2) != 0 is required for tori persistence. ([source](https://arxiv.org/html/1812.05430v1))

### `MATH-356` — extremal_graph_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER extrapolate small-k chromatic-to-clique-subdivision theorems to assume chi(G) >= k forces a K_k subdivision for large k
- **WHEN:** Inferring topological K_k subdivisions from chromatic number lower bounds chi(G) >= k beyond k <= 4
- **WHY:** Chromatic number bounds force topological clique subdivisions for small k, but by k = 7 dense blown-up cycle/clique structures achieve chi(G) >= 7 without enough vertex-disjoint paths to realize a K_7 subdivision.
- **PROOF:** Paul A. Catlin (1979, 'Hajós' graph-coloring conjecture: Variations and counterexamples') disproved Hajós's conjecture for all k >= 7, constructing a 15-vertex counterexample (the Catlin graph) with chi(G) = 7 and no K_7 subdivision. ([source](https://iuuk.mff.cuni.cz/~ipenev/KG2S2021Lecture04.pdf))

### `MATH-358` — graph_coloring (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume graph tensor product chromatic number satisfies chi(G x H) = min(chi(G), chi(H)) for arbitrary chromatic numbers
- **WHEN:** Bounding chromatic numbers of graph tensor (categorical) products G x H by projecting factor colorings
- **WHY:** While projecting a proper coloring of G or H gives chi(G x H) <= min(chi(G), chi(H)), non-projective product colorings in high-chromatic graphs can exploit simultaneous adjacency requirements in both factors to achieve strictly fewer colors.
- **PROOF:** Stephen Hedetniemi (1966) conjectured chi(G x H) = min(chi(G), chi(H)), which resisted proof for 53 years until Yaroslav Shitov (Annals of Mathematics, 2019) published a 3-page counterexample proving chi(G x H) < min(chi(G), chi(H)) for sufficiently large chromatic numbers. ([source](https://arxiv.org/abs/1905.02167))

### `MATH-359` — discrete_geometry (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER extrapolate low-dimensional discrete-geometry partition bounds like d+1 into high dimensions without checking exponential combinatorial constructions
- **WHEN:** Proving diameter-reducing partition upper bounds or Helly/Ramsey-type geometric decompositions in arbitrary dimension d
- **WHY:** Low-dimensional geometric intuition (where d+1 holds for d <= 3) breaks down completely in high dimensions, where set-system intersection obstructions create rigid configurations whose maximum-diameter pairs resist linear-in-d partitioning.
- **PROOF:** Karol Borsuk (1932) conjectured every bounded set in R^d of positive diameter splits into d+1 sets of smaller diameter; Jeff Kahn and Gil Kalai (Bull. AMS 1993, math/9307229) disproved it using Frankl-Wilson forbidden-intersection theorems, showing f(d) >= (1.2)^sqrt(d) for large d (originally d=1325). ([source](https://arxiv.org/abs/math/9307229))

### `MATH-370` — homological_algebra (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume inverse limits of Mittag-Leffler epimorphic systems are exact in an AB4* abelian category unless the category also has a set of generators.
- **WHEN:** When proving lim^1 = 0 or exactness of countable inverse limits of epimorphisms in an abstract abelian category.
- **WHY:** Even when infinite products are exact (AB4*), the absence of a generating set allows projective towers of epimorphisms whose derived inverse limit lim^1 does not vanish, silently invalidating Mittag-Leffler arguments.
- **PROOF:** MathOverflow #291151 & Amnon Neeman (Invent. Math. 2002, appendix by Deligne): Neeman constructed an abelian category satisfying AB4 and AB4* (exact products) lacking a generator, together with an inverse system of epimorphisms having lim^1 != 0—refuting Roos's 1961 claim after 41 years until Roos (2006) added AB3 + a generator. ([source](https://mathoverflow.net/questions/291151/what-was-the-error-in-the-proof-of-roos-theorem))

### `MATH-380` — axiom_of_choice (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a partition of a set into disjoint nonempty subsets has at most as many parts as the set has elements without the Axiom of Choice
- **WHEN:** Bounding quotient cardinalities, equivalence-class partitions, or fiber counts in choice-free ZF or determinacy models
- **WHY:** Proving |P| <= |X| for a partition P of X requires picking one representative per part via Choice; without AC, a quotient can strictly exceed its base set—when all sets of reals are Lebesgue measurable, 2^omega can be partitioned into strictly more than 2^omega disjoint nonempty sets.
- **PROOF:** MathOverflow 22927 ("Why worry about the Axiom of Choice?", Post 2) states that if all sets of reals are Lebesgue measurable, 2^omega can be partitioned into strictly more than 2^omega pairwise disjoint nonempty sets. ([source](https://mathoverflow.net/questions/22927/why-worry-about-the-axiom-of-choice))

### `MATH-383` — provability_logic (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume Gödel's Second Incompleteness Theorem or Henkin's self-provability problem is invariant under co-extensional changes to the provability predicate
- **WHEN:** Defining arithmetic provability predicates Prov_F(x), consistency sentences Con(F), or reflection principles
- **WHY:** Following Feferman (1960), while the First Theorem is extensional, the Second Theorem and Henkin's problem ("I am provable") are intensional: co-extensional predicates violating Löb's derivability conditions D1-D3 can make F prove its own consistency formula Con*(F).
- **PROOF:** SEP ("Gödel's Incompleteness Theorems", §§3.2-3.3, 4.3, citing Feferman 1960, Löb 1955, Henkin 1952, Kreisel) shows Rosser's Prov*(x) and Feferman's intensional codings yield co-extensional predicates where Con*(F) is provable in F or Henkin sentences flip truth value. ([source](https://plato.stanford.edu/entries/goedel-incompleteness/))

### `MATH-384` — constructive_mathematics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER treat a proof using the Cantor-Bernstein-Schröder theorem as constructively valid or algorithmically extractable just because it avoids the Axiom of Choice
- **WHEN:** Constructing bijections from mutual injections in type theory, realizability, or computable mathematics
- **WHY:** König's proof requires deciding whether backward chains terminate or run infinitely; Pradic and Brown (2019) proved Cantor-Bernstein implies the Law of Excluded Middle constructively, and computable injections exist between N and {n : phi_n(0) diverges} with no computable bijection.
- **PROOF:** MathOverflow 225819 and MO 451785 cite Pradic & Brown (arXiv:1904.09193, "Cantor-Bernstein implies Excluded Middle") proving full CBS is equivalent to LEM in constructive set theory; MO 123482 (Post 1) gives computable injections N <-> {n : phi_n(0) diverges} with no computable bijection. ([source](https://mathoverflow.net/questions/225819/how-strong-is-cantor-bernstein-schr%C3%B6der))

### `MATH-385` — constructive_mathematics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT add the Axiom of Choice to an intuitionistic type theory, topos, or constructive set theory expecting to preserve constructive witness extraction
- **WHEN:** Adding choice principles to intuitionistic set theory (IZF/CZF), type theories, or elementary toposes
- **WHY:** By Diaconescu's Theorem (1975), the Axiom of Choice in intuitionistic set theory or an elementary topos forces every subset to be detachable and derives the full Law of Excluded Middle, collapsing constructive existence and disjunction properties.
- **PROOF:** SEP ("The Axiom of Choice", citing Diaconescu 1975) proves AC derives detachability of arbitrary subsets U of A and thereby the full Law of Excluded Middle inside intuitionistic set theory (IST). ([source](https://plato.stanford.edu/archives/win2021/entries/axiom-choice/))

### `MATH-390` — higher_category_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume strict associativity and strict unit laws in higher-dimensional categories can model arbitrary homotopy types
- **WHEN:** Formalizing Grothendieck's homotopy hypothesis or replacing weak infinity-groupoids with strict n-groupoids to simplify coherence proofs
- **WHY:** Strict interchange and associativity collapse non-trivial Whitehead products and Postnikov k-invariants in dimension >= 3, making strict n-groupoids strictly less expressive than homotopy n-types and invalidating the theorem itself—not merely a lemma.
- **PROOF:** Kapranov and Voevodsky (1989/1991) claimed strict infinity-groupoids model all homotopy types; Carlos Simpson constructed a counterexample for strict 3-groupoids (arXiv 1998/2003), which Voevodsky conceded in Fall 2013 in his 2014 IAS/ASC lecture, motivating Univalent Foundations. ([source](https://www.math.ias.edu/vladimir/sites/math.ias.edu.vladimir/files/2014_08_ASC_lecture.pdf))

### `MATH-391` — anabelian_geometry (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER identify abstract isomorphic copies of ordered 1D real vector spaces across non-canonical links without tracking their concrete scaling factors
- **WHEN:** Comparing Arakelov degrees or arithmetic heights across two different categorical universes connected by an abstract isomorphism like the Theta-link
- **WHY:** An abstract isomorphism between prime strips forgets concrete embeddings and quadratic j^2 torsion-point scaling factors; forcing concrete pilot objects to agree along the same identification either turns the target inequality into a tautology or leaves unbridged quadratic scaling gaps.
- **PROOF:** Peter Scholze and Jakob Stix ('Why abc is still a conjecture', 2018) showed that Step (xi) of Mochizuki's IUTT-3 Corollary 3.12 conflates abstract and concrete Theta-pilot and q-pilot objects across two Hodge theaters, leaving no valid proof of -|log(q)| <= -|log(Theta)|. ([source](https://www.math.uni-bonn.de/people/scholze/WhyABCisStillaConjecture.pdf))

### `MATH-392` — descriptive_set_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume projection maps commute with countable decreasing intersections when proving closure of Borel or measurable sigma-algebras
- **WHEN:** Applying monotone-class or transfinite-induction arguments to prove that projections or continuous images preserve Borel sets
- **WHY:** While projections commute with countable unions, pi(intersection S_n) can be strictly smaller than intersection pi(S_n)—for example S_n = R x (n, inf) has empty intersection yet every projection is R—so projections of Borel sets form analytic (Sigma^1_1) sets, strictly larger than Borel sets.
- **PROOF:** Henri Lebesgue's 1905 memoir erroneously assumed pi(cap S_n) = cap pi(S_n) to claim projections of Borel sets in R^2 are Borel; Mikhail Suslin disproved this in 1917, founding descriptive set theory and analytic sets. ([source](https://almostsuremath.com/2018/12/24/analytic-sets/))

### `MATH-393` — dynamical_systems (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER deduce finiteness of zeros or fixed points of an analytic-on-(0, delta] return map solely from having an infinite asymptotic expansion at 0
- **WHEN:** Analyzing Poincare return maps near polycycles or non-elementary singularities to bound limit cycles in planar differential equations
- **WHY:** A function phi(x) = x + g(x) analytic on (0, delta] can possess a valid infinite asymptotic series at 0 while g(x) is non-zero and flat (zero asymptotic expansion at 0), allowing infinitely many oscillatory fixed points accumulating at x = 0.
- **PROOF:** Henri Dulac's 143-page 1923 memoir on Hilbert's 16th problem fell at its final step by ignoring flat terms in the Poincare map; spotted around 1980-81 and resolved by Yulij Ilyashenko (1991) and Jean Ecalle (1992). ([source](https://mathoverflow.net/questions/481015/has-the-mathematics-research-community-ever-been-led-astray-by-a-dumb-mistake))

### `MATH-395` — analytic_number_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER treat numerical verification up to astronomical N as evidence against slow log-log-log oscillatory blowup in analytic number theory
- **WHEN:** Conjecturing global pointwise bounds on summatory arithmetic functions such as M(n) = sum_{k<=n} mu(k) from empirical tables
- **WHY:** Sums over non-trivial Riemann zeta zeros oscillate with amplitudes proportional to 1/|rho * zeta'(rho)| whose phases align via Diophantine approximation only at doubly or triply exponential scales, breaking bounds like |M(n)| < sqrt(n) long past computable ranges.
- **PROOF:** Franz Mertens conjectured |M(n)| < sqrt(n) in 1897; Andrew Odlyzko and Herman te Riele (Crelle, 1985) used LLL lattice reduction and zeta zeros to prove limsup M(n)/sqrt(n) > 1.06 and liminf < -1.009, with the first counterexample below exp(1.59e40) despite holding past 10^16. ([source](https://planetmath.org/mertensconjecture))

### `MATH-396` — analytic_number_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER infer a permanent inequality sign between prime-counting functions from every directly computable value of x
- **WHEN:** Bounding pi(x) against li(x) or comparing asymptotic error terms driven by complex conjugate pairs of zeta zeros
- **WHY:** The first-order bias (-sqrt(x)/log(x)) dominates for all humanly reachable x, masking higher-order oscillatory sums over zeta zeros whose phases constructively align near 10^316 to reverse the sign infinitely often.
- **PROOF:** For all directly countable x, pi(x) < li(x), yet Littlewood (1914) proved pi(x) - li(x) changes sign infinitely often, Skewes gave an upper bound ~ 10^(10^(10^964)), and Bays and Hudson (Math. Comp. 2000) proved at least 10^153 integers near 1.39822 x 10^316 satisfy pi(x) > li(x). ([source](https://math.ucr.edu/home/baez/mathematical/skewes/skewes.html))

### `MATH-397` — analytic_number_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER generalize parity biases of prime-factor counts observed below 10^8 to all positive integers
- **WHEN:** Working with the summatory Liouville function L(n) = sum_{k<=n} (-1)^{Omega(k)} or sign-definiteness of Dirichlet series partial sums
- **WHY:** Subleading negative poles and zeta-zero contributions create a transient bias L(n) <= 0 across hundreds of millions of integers before complex-zero resonances push L(n) positive infinitely often.
- **PROOF:** George Polya (1919) conjectured L(n) <= 0 for all n > 1; C. Brian Haselgrove disproved it in 1958, R. Sherman Lehman found 906,180,359 in 1960, and Minoru Tanaka found the minimal counterexample n = 906,150,257 in 1980. ([source](https://mathworld.wolfram.com/PolyaConjecture.html))

### `MATH-398` — convex_geometry (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER extrapolate volume-comparison theorems from central hyperplane sections in R^2, R^3, or R^4 to arbitrary dimension n
- **WHEN:** Comparing convex bodies via hyperplane section areas, spherical Radon transforms, or intersection-body characterizations
- **WHY:** Sectional volume domination implies total volume domination iff every symmetric convex body is an intersection body, which holds in R^n for n <= 4 but fails for all n >= 5 (and even in R^4 a flawed Radon-transform proof led the same author to publish opposite Annals papers).
- **PROOF:** Larman and Rogers (1975) refuted Busemann-Petty for n >= 12 (later tightened to all n >= 5); Gaoyong Zhang published in Annals of Mathematics (1994) that the R^4 cube is not an intersection body, then after Alexander Koldobsky's 1997 Fourier disproof published the opposite positive theorem for n=4 in Annals. ([source](https://mathoverflow.net/questions/35468/widely-accepted-mathematical-results-that-were-later-shown-to-be-wrong))

### `MATH-399` — combinatorial_geometry (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume linear dimension bounds d + 1 for partitioning bounded sets into smaller-diameter pieces survive high-dimensional concentration
- **WHEN:** Decomposing high-dimensional polytopes or point sets in R^d by Euclidean diameter without checking extremal set-intersection lower bounds
- **WHY:** Using Frankl-Wilson modular intersection theorems on {0,1}-vector indicator sets, pairwise orthogonal or restricted-intersection constraints force the minimum number of smaller-diameter parts to grow exponentially rather than linearly in d.
- **PROOF:** Karol Borsuk (1933) conjectured every bounded set in R^d splits into at most d+1 sets of strictly smaller diameter; Jeff Kahn and Gil Kalai (Bull. AMS / arXiv:math/9307229, 1993) disproved it by constructing exponential lower bounds for large d. ([source](https://arxiv.org/abs/math/9307229))

### `MATH-400` — algebraic_number_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply a Hasse local-global n-th power principle without explicitly isolating the special cyclotomic extension case at p = 2
- **WHEN:** Deducing global n-th powers or solving Grunwald-type cyclic embedding problems in number fields from local solubility at almost all primes
- **WHY:** When 4 divides n and the base field misses enough 2-power roots of unity, local units at p = 2 behave non-uniformly so an element can be an n-th power at all odd primes yet fail at p = 2 and globally.
- **PROOF:** Wilhelm Grunwald (1933) claimed an element of a number field is an n-th power if it is one locally almost everywhere; Shianghaw Wang (Annals of Mathematics, 1948) showed 16 is an 8th power p-adically for all odd primes p but not 2-adically or in Q (2-adic valuation 4 is not divisible by 8). ([source](https://arxiv.org/pdf/2603.04201))

### `MATH-405` — differential_equations (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER conclude that functions are linearly dependent from W(f_1, ..., f_n) = 0 identically without requiring analyticity or a shared differential equation
- **WHEN:** Testing linear independence of solutions or differentiable families on an interval via vanishing Wronskian determinants
- **WHY:** Linearly independent C^1 (and even C^infinity via Bocher) functions can vanish on complementary subintervals or switch signs cleanly at an isolated point so all determinants vanish identically everywhere without global linear dependence.
- **PROOF:** Giuseppe Peano disproved the converse of the Wronskian test using f_1(x) = x^2 and f_2(x) = x|x|, which are C^1 and linearly independent on R yet satisfy W(f_1, f_2)(x) = 0 for all x; Bocher later showed analyticity rescues the converse. ([source](https://mathoverflow.net/questions/35468/widely-accepted-mathematical-results-that-were-later-shown-to-be-wrong))

### `MATH-406` — probability_theory (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume unimodality is closed under convolution of arbitrary non-symmetric probability distributions
- **WHEN:** Analyzing sums of independent random variables or stable-law limit theorems by transferring unimodality from summands to convolutions
- **WHY:** Asymmetric skewed unimodal densities can create separated local peaks when convolved, invalidating monotone-tail inductions and identities used in classical limit-distribution proofs.
- **PROOF:** Gnedenko and Kolmogorov's influential 1949 monograph (Theorem 3, Section 32, originating from Lapin 1947) claimed convolutions of unimodal distributions are unimodal; Kai Lai Chung constructed a counterexample in 1953, and Appendix II of the 1954 English edition acknowledged two errors in the proof. ([source](https://mathoverflow.net/questions/481015/has-the-mathematics-research-community-ever-been-led-astray-by-a-dumb-mistake))

### `MATH-413` — concentration_inequalities (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT condition on a global high-probability good event Gamma before applying McDiarmid's or Azuma's inequality to independent variables.
- **WHEN:** When bounding concentration of a function whose Lipschitz bounded-difference property holds only on a typical high-probability subset Gamma.
- **WHY:** Conditioning on a global event Gamma destroys coordinate-wise independence among X_1,...,X_n, so flipping a single coordinate can globally alter the conditional distribution of all remaining coordinates and invalidate martingale difference bounds.
- **PROOF:** Lutz Warnke (2016, arXiv:1212.5796), "On the Method of Typical Bounded Differences", documented that directly conditioning on a global good event Gamma breaks product-space independence in Doob martingales and introduced localized exposure filtrations instead. ([source](https://arxiv.org/pdf/1212.5796))

### `MATH-417` — cryptographic_reductions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that the existence of average-case hard problems in NP automatically yields cryptographic one-way functions.
- **WHEN:** When claiming that generating hard-to-solve random NP instances over a samplable distribution suffices to construct symmetric cryptography.
- **WHY:** Hard random instances without an efficient forward map that generates planted solved (instance, witness) pairs leave no mechanism to sample an instance together with its secret preimage, separating average-case NP hardness from one-way functions.
- **PROOF:** Russell Impagliazzo (1995), "A Personal View of Average-Case Complexity", identified "Pessiland" as a consistent world where NP is hard on average over samplable distributions yet no one-way functions exist. ([source](https://arxiv.org/html/2606.27139v1))

### `MATH-418` — network_flow (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume the Ford-Fulkerson augmenting-path algorithm terminates or converges to the max flow when edge capacities are irrational.
- **WHEN:** When proving termination or correctness of generic augmenting-path max-flow algorithms without restricting capacities to integers/rationals or specifying shortest/fattest path selection.
- **WHY:** With irrational capacities and adversarial augmenting path choices, flow increments decay geometrically in an infinite cycle whose limit is strictly smaller than the true maximum flow value.
- **PROOF:** Uri Zwick (Theoretical Computer Science, 1995), "The smallest networks on which the Ford-Fulkerson maximum flow procedure may fail to terminate", proved a 6-vertex, 8-edge planar acyclic network with irrational capacities loops infinitely and converges below max flow. ([source](https://cris.tau.ac.il/en/publications/the-smallest-networks-on-which-the-ford-fulkerson-maximum-flow-pr/))

### `MATH-002` — algebra_exponents (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT evaluate a^(p/q) as (root_q(a))^p or root_q(a^p) directly from an unreduced even-denominator fraction when a < 0 (e.g., writing a^(6/10) = (root_10(a))^6 or root_10(a^6)).
- **WHEN:** When working under the real-exponent convention that permits a != 0 for rational exponents p/q possessing an odd-denominator equivalent representation.
- **WHY:** Although a^(6/10) is well-defined via its odd-denominator equivalent a^(3/5) = (root_5(a))^3, its unreduced even-denominator form makes root_10(a) undefined in the reals for a < 0 and makes root_10(a^6) erase the negative sign of a.
- **PROOF:** Under the odd-denominator convention, a^(3/5) = (root_5(a))^3 = a^(9/15) is valid, whereas writing a^(6/10) = (root_10(a))^6 or root_10(a^6) is invalid; one must first select an equivalent fraction with an odd denominator. ([source](https://math.stackexchange.com/a/1628806))

### `MATH-006` — causal_inference_survival_analysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT treat a post-treatment continuous mark variable as defined or meaningful on censored observations when identifying mark-specific causal effects on failure time.
- **WHEN:** Estimating or testing mark-specific treatment effects on failure time in censored survival data with a post-treatment continuous mark variable.
- **WHY:** Because the mark is generated after treatment and is undefined/not meaningful whenever the failure time is censored, including or conditioning on censored marks corrupts causal identification of the mark-specific treatment effect.
- **PROOF:** arXiv paper 'Causal inference for censored data with continuous marks' (arXiv:2601.01854v2) shows in potential-outcomes survival modeling and Antibody Mediated Prevention trial evaluations that marks observed post-treatment carry no valid meaning when failure time is censored, requiring explicit potential-outcomes identifying conditions. ([source](http://arxiv.org/abs/2601.01854v2))

### `MATH-027` — Geometric Measure Theory / Vector Calculus (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT evaluate the boundary integral in Green's theorem via classical arc-length parameterization on a fractal boundary of infinite length.
- **WHEN:** Planar regions bounded by pathological curves of infinite length that admit polygonal approximations, such as the interior of the Koch snowflake.
- **WHY:** Infinite boundary length makes direct line integration along the boundary curve undefined; recovering a boundary side requires defining it as a limit of integrals over polygonal approximations, which succeeds only for restricted classes of vector fields rather than all C^1 fields.
- **PROOF:** Harrison and Norton (1992, The Gauss-Green theorem for fractal boundaries, Duke Math. J. 67) extend Green's theorem to fractal boundaries like the Koch snowflake only via limits of polygonal approximations for restricted vector fields. ([source](https://mathoverflow.net/a/358608))

### `MATH-029` — geometry_measure (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that small local perturbations to a shape or boundary leave its 2D arc length or 3D surface area bounded or close to the original.
- **WHEN:** When modifying a curve or surface inside an arbitrarily small box of side length d, or when inferring perimeter/surface area bounds from finite enclosed area/volume (such as the Koch snowflake).
- **WHY:** Arc length in 2D and surface area in 3D are not continuous with respect to small changes in shape. Inside any box of side d intersecting a boundary, inserting a scaled copy of y = sin^2(n*pi*x) (which traverses [0,1] n times on [0,1] for arc length >= 2n) achieves arbitrarily large arc length >= l while remaining visually identical outside the box and keeping enclosed area finite.
- **PROOF:** y = sin^2(n*pi*x) on [0,1] stays inside [0,1]x[0,1] with arc length >= 2n; scaling a curve of length l/d by d fits arc length >= l inside any d-by-d box without altering the shape outside it. ([source](https://math.stackexchange.com/a/2681236))

### `MATH-032` — group_theory_cryptanalysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** Do NOT rely on an arbitrary or unknown sampling distribution over a finite group or subgroup to prevent an adversary from sampling a generating set.
- **WHEN:** Cryptographic hardness assumptions or homomorphic schemes whose security depends on hiding subgroup structure behind an arbitrary, unknown element-sampling distribution.
- **WHY:** Sampling elements from a finite (sub-)group with respect to an arbitrary, unknown distribution still yields generating sets with sufficient probability to satisfy the paper's quantum attack condition and break IND-CPA security.
- **PROOF:** "General Impossibility of Group Homomorphic Encryption in the Quantum World" (arXiv:1401.2417v2) proves a probability bound on sampling generating sets of finite (sub-)groups even when sampling follows an arbitrary, unknown distribution, enabling its general quantum attack. ([source](http://arxiv.org/abs/1401.2417v2))

### `MATH-036` — Homological Algebra / Module Theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a short exact sequence of modules or abelian groups splits merely because the first two terms are free or torsion-free.
- **WHEN:** Short exact sequences 0 -> A -> B -> C -> 0 over a non-field PID such as \mathbb{Z} where the middle term B is torsion-free and the quotient C has torsion.
- **WHY:** Splitting requires a section C -> B (equivalently B \cong A \oplus C), which cannot exist when C contains nonzero torsion (\mathbb{Z}/2\mathbb{Z}) and B is torsion-free (\mathbb{Z}), because every homomorphism from a torsion group into a torsion-free group maps every element to zero.
- **PROOF:** The short exact sequence 0 -> \mathbb{Z} -> \mathbb{Z} -> \mathbb{Z}/2\mathbb{Z} -> 0, where the first map is multiplication by 2, does not split. ([source](https://mathoverflow.net/a/29010))

### `MATH-049` — nonparametric_causal_estimation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT estimate or hypothesis-test continuous mark-specific causal effects using unsmoothed pointwise stratification at exact mark values.
- **WHEN:** Estimating causal effects on failure time while controlling a continuous post-treatment mark at specific point values or within an interval.
- **WHY:** Continuous marks leave observations sparse at any single exact mark value, causing unsmoothed pointwise estimators and standard pointwise critical values to fail asymptotically and invalidating hypothesis tests.
- **PROOF:** arXiv paper 'Causal inference for censored data with continuous marks' (arXiv:2601.01854v2) demonstrates in simulation studies and Antibody Mediated Prevention trial data that sparse observations at exact continuous marks require a local smoothing estimator and Gaussian approximation for test critical values. ([source](http://arxiv.org/abs/2601.01854v2))

### `MATH-064` — pde_constrained_optimization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT use explicit numerical differentiation of noisy trajectory data when identifying latent reduced-order dynamics for gradient-based time-dependent PDE-constrained optimization.
- **WHEN:** Learning parametric reduced-order latent dynamics from noisy trajectory data to compute direct-sensitivity or adjoint gradients for time-dependent PDE-constrained optimization.
- **WHY:** Explicit numerical differentiation amplifies measurement or simulation noise in training trajectories, corrupting the learned latent dynamics and degrading optimization sensitivity gradients, whereas weak-form identification integrates against test functions to remain noise-robust.
- **PROOF:** arXiv:2605.20639v1 ("Time-Dependent PDE-Constrained Optimization via Weak-Form Latent Dynamics") demonstrates on thermal radiative transfer, Vlasov-Poisson two-stream instability, and inviscid Burgers benchmarks that avoiding explicit trajectory differentiation via weak-form latent identification (WLaSDI) yields noise-robust surrogate dynamics and accurate optimal designs at up to 5 orders of magnitude speedup. ([source](http://arxiv.org/abs/2605.20639v1))

### `MATH-067` — probability_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume two independent simple random walkers on the integer lattice Z^d will eventually meet at the same site simultaneously when d >= 3.
- **WHEN:** Modeling simultaneous collision or meeting times of two independent simple random walkers on Z^d for spatial dimension d >= 3.
- **WHY:** Guaranteed eventual meeting depends on the recurrence of random walks in dimension d <= 2; in d >= 3 the random walk is transient, allowing the two walkers to drift away with positive probability without ever occupying the same lattice site at once.
- **PROOF:** Recurrence of simple random walk guarantees two independent walkers meet on Z^2, whereas in Z^3 (and higher dimensions) simultaneous meeting fails. ([source](https://mathoverflow.net/a/181058))

### `MATH-075` — set_limits (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER compute the limiting state of a sequence of sets of uniquely identified objects by taking the limit of their cardinalities.
- **WHEN:** When elements have distinct identities and objects are continually added and removed over infinitely many steps (as in the Ross-Littlewood labeled-ball paradox where the count at each finite step grows).
- **WHY:** Because each object has a unique identity, the system state is a set rather than a scalar count, and cardinality is only derived from the limiting set. Even though the box size increases at every finite step, every labeled ball is removed at a finite step, so the set-theoretic limit of the sequence of sets is the empty set (size 0), not infinity.
- **PROOF:** In the labeled-ball removal game, the limit of the sequence of sets is the empty set, which has size 0, despite the cardinality of the box growing at every finite step. ([source](https://math.stackexchange.com/a/1159))

### `MATH-077` — set_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume in naive set theory that no set can contain itself (A not in A) or that membership has no infinite decreasing chains.
- **WHEN:** When working in naive set theory or any axiom system omitting the Axiom of Regularity (well-foundedness of membership).
- **WHY:** Without the Axiom of Regularity (which under the Axiom of Choice forbids infinite chains x_{n+1} in x_n and implies A not in A), it is consistent relative to the remaining ZFC axioms for self-containing sets with x in x—and even infinitely many sets satisfying x = {x}—to exist, so naive set theory can neither prove nor disprove their existence.
- **PROOF:** Models containing sets with x = {x} (hence x in x) are consistent relative to the other ZFC axioms; excluding self-membership and infinite decreasing in-chains specifically requires assuming the Axiom of Regularity. ([source](https://math.stackexchange.com/a/1046882))

### `MATH-082` — Vector Calculus / Differential Topology (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT apply Green's theorem to an unbounded planar region without requiring rapid decay of the vector field F(v) -> 0 as v -> infinity.
- **WHEN:** Smooth vector fields F integrated over unbounded planar regions such as the upper half-plane y > 0.
- **WHY:** Without rapid decay at infinity, F fails to extend smoothly across the point at infinity under stereographic projection to S^2 (which maps y > 0 to a hemisphere bounded by the great circle from y = 0), so Stokes' theorem on the sphere cannot be pulled back to relate the area and finite boundary integrals.
- **PROOF:** Green's theorem extends to the unbounded half-plane y > 0 via stereographic projection to a hemisphere of S^2 only for smooth vector fields satisfying F(v) -> 0 rapidly as v -> infinity. ([source](https://mathoverflow.net/a/358608))

### `MATH-091` — type_theory_universe_consistency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT allow impredicative universe self-containment (Type u : Type u) or Π-types closing (Type u → Type u) back into Type u with β-reduction.
- **WHEN:** When designing type-theoretic foundations, universe hierarchies, or axiomatic extensions of Lean's Π and app constructors.
- **WHY:** Given pi : (Type u → Type u) → Type u with lam, app, and beta, Hurkens' construction defines U = pi F and embeds Set (Set U) via τ and σ with s ∈ σ (τ S) ↔ {x | τ (σ x) ∈ s} ∈ S, letting the Russell-like predicate {y | ¬δ (σ y)} derive False.
- **PROOF:** Girard.lean: Counterexample.girard (Hurkens' simplification of Girard's paradox) ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/Girard.lean))

### `MATH-100` — lean4_typeclass_hierarchy_ordered_monoid (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT combine IsOrderedCancelAddMonoid (or IsStrictOrderedRing) with BoundedOrder (or CompleteLattice) on a nontrivial type.
- **WHEN:** When authoring Lean 4 typeclass signatures or algebraic structures that assume both cancellative ordered addition and top/bottom bounds over a nontrivial carrier α.
- **WHY:** Nontriviality gives ⊥ < ⊤, which under IsOrderedCancelAddMonoid forces ⊤ to be strictly positive (0 < ⊤ via pos_of_lt_add_right on ⊥ + ⊥ < ⊤ + ⊥); adding ⊤ to the upper bound ⊤ + ⊤ ≤ ⊤ (le_top) via lt_add_of_le_of_pos yields ⊤ + ⊤ < ⊤ + ⊤, collapsing the structure to False unless ⊥ = x = ⊤ for all x.
- **PROOF:** Mathlib4 Counterexamples/OrderedCancelAddCommMonoidWithBounds.lean proving [AddCommMonoid α] [PartialOrder α] [IsOrderedCancelAddMonoid α] [BoundedOrder α] [Nontrivial α] → False. ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/OrderedCancelAddCommMonoidWithBounds.lean))

### `MATH-114` — vacuous_separation_without_t0 (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT infer T0, T1, or Hausdorff (T2) separation from normality, regularity, compactness, or path-connectedness
- **WHEN:** Applying separation implications (such as T3 or T4 implying Hausdorff) without an explicit T0 or T1 hypothesis
- **WHY:** When the only open and closed sets are empty and the whole space, there are no disjoint nonempty closed sets and no points outside proper nonempty closed sets, so normality and regularity hold vacuously while distinct points share every neighborhood and fail even T0
- **PROOF:** pi-Base S000004 (Indiscrete topology on {0,1}; Steen & Seebach #4), whose only closed sets are empty and {0,1}, satisfying regularity and normality vacuously while failing T0 ([source](https://topology.pi-base.org/spaces/S000004))

### `MATH-115` — zero_dimensional_not_totally_disconnected (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a zero-dimensional space with a clopen basis is totally disconnected or Hausdorff when T0 fails
- **WHEN:** Inferring single-point connected components from the existence of a basis of clopen sets in non-T0 spaces
- **WHY:** A partition basis of multi-point sets {2k-1, 2k} makes every basis element clopen (zero-dimensional) and second-countable, yet each two-point block inherits the indiscrete topology and cannot be separated by open sets, yielding two-point connected components instead of singletons
- **PROOF:** pi-Base S000005 (Odd-Even Topology on N; Steen & Seebach #6, homeomorphic to S2 x S4), generated by clopen pairs {2k-1, 2k} that remain connected indiscrete blocks ([source](https://topology.pi-base.org/spaces/S000005))

### `MATH-116` — finite_t0_fails_normality (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a finite, compact, path-connected T0 space is normal or regular even on three points
- **WHEN:** Checking separation axioms on finite T0 spaces or assuming finite compact T0 spaces satisfy T3 or T4
- **WHY:** With open sets defined by containing p=0 or being empty, every nonempty open set contains 0 so no two nonempty open sets are disjoint; meanwhile {1} and {2} omit 0 and are disjoint closed sets, making open separation impossible despite finiteness and T0
- **PROOF:** pi-Base S000007 (Particular point topology on a three-point set {0,1,2}; Steen & Seebach #8), where {1} and {2} are disjoint closed sets that cannot be separated by open sets ([source](https://topology.pi-base.org/spaces/S000007))

### `MATH-117` — hyperconnected_fails_compactness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume hyperconnectedness (every nonempty open set dense) implies compactness or countable compactness on infinite T0 spaces
- **WHEN:** Extending finite-space or Zariski-like irreducibility intuitions to infinite T0 second-countable spaces
- **WHY:** Because every nonempty open set contains 0, every nonempty open set intersects every other and is dense (hyperconnected), yet each basic open set {0,n} covers only one nonzero element of omega, so the countable open cover {{0,n} : n in omega} admits no finite subcover
- **PROOF:** pi-Base S000008 (Particular point topology on a countably infinite set omega; Steen & Seebach #9), where every nonempty open set contains 0 yet {{0,n} : n in omega} has no finite subcover ([source](https://topology.pi-base.org/spaces/S000008))

### `MATH-118` — separable_first_countable_fails_lindelof (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a separable, first-countable T0 space is Lindelof, second-countable, or hereditarily separable
- **WHEN:** Inferring Lindelofness, second-countability, or subspace separability from separability and first-countability without regularity or metrizability
- **WHY:** A single focal point 0 can belong to every nonempty open set (making {0} dense) while each point x has smallest open neighborhood {0,x} (first-countable), yet the open cover {{0,x} : x in R} has no countable subcover and the closed subspace R\{0} is uncountable discrete
- **PROOF:** pi-Base S000009 (Particular point topology on R; Steen & Seebach #10), where {0} is a one-point dense set and {0,x} is a local basis at x, yet R\{0} is uncountable closed discrete ([source](https://topology.pi-base.org/spaces/S000009))

### `MATH-120` — normal_t0_fails_regularity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT infer regularity from normality paired with T0, compactness, and connectedness when T1 is absent
- **WHEN:** Deriving regularity from the normal separation of disjoint closed sets without verifying that singletons are closed (T1)
- **WHY:** Because every nonempty closed set contains the excluded point 0, no two nonempty closed sets are disjoint and normality holds vacuously; however, {0} is closed and 1 is not in {0}, yet the sole open neighborhood of 0 is the entire space X, which contains 1
- **PROOF:** pi-Base S000011 (Excluded Point Topology on a Three-Point Set {0,1,2}; Steen & Seebach #13), where every nonempty closed set contains 0, making normality vacuous while 1 and closed {0} cannot be separated ([source](https://topology.pi-base.org/spaces/S000011))

### `MATH-121` — compact_connected_first_countable_nonseparable (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a compact, connected, first-countable T0 space is separable, or that compactness or Lindelofness passes to open subspaces
- **WHEN:** Assuming global compactness or connectedness restricts open subspaces or enforces separability in non-T1 first-countable spaces
- **WHY:** Requiring every open set containing 0 to equal R forces every open cover to contain R (making X compact and connected with {X} a local basis at 0), while every singleton {x} for x != 0 is open, forcing any dense set to contain all of R\{0} and making the open subspace R\{0} uncountable discrete
- **PROOF:** pi-Base S000013 (Excluded point topology on R; Steen & Seebach #15), where any open cover must include R to cover 0, yet the open subspace R\{0} is uncountable discrete ([source](https://topology.pi-base.org/spaces/S000013))

### `MATH-124` — compact_separable_t1_not_first_countable (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT infer first-countability, second-countability, or metrizability from compactness, separability, and T1 on uncountable spaces
- **WHEN:** Assuming countable dense subsets and compactness ensure countable local bases or sequential tractability in uncountable T1 spaces
- **WHY:** Any countably infinite subset meets every cofinite open set (giving separability), but the intersection of countably many cofinite neighborhoods of x omits only countably many points of R and thus contains some y != x, so no countable family of open neighborhoods of x can sit inside the open neighborhood R\{y}
- **PROOF:** pi-Base S000016 (Cofinite topology on R; Steen & Seebach #19), which is compact, T1, and separable via any countably infinite subset, yet admits no countable local neighborhood basis at any point ([source](https://topology.pi-base.org/spaces/S000016))

### `MATH-126` — lindelof_t1_fails_compactness_separability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a Lindelof T1 space is countably compact, compact, separable, or capable of containing infinite compact subsets
- **WHEN:** Concluding countable compactness, separability, or existence of nontrivial compact sets from the Lindelof and T1 properties
- **WHY:** In cocountable R, any nonempty open cover element misses only countably many points so a countable subcover always exists, yet every countable subset A is closed (blocking separability) and discrete, enabling a countable open cover {(R\A) union {a} : a in A} with no finite subcover and restricting compact subsets to finite sets
- **PROOF:** pi-Base S000017 (Cocountable topology on R; Steen & Seebach #20), where one nonempty open set leaves countably many points to cover (Lindelof), yet every countable subset is closed and discrete, forcing all compact sets to be finite ([source](https://topology.pi-base.org/spaces/S000017))

### `MATH-127` — compact_t1_non_hausdorff (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a compact T1 topology on R that is strictly coarser than Euclidean R must be Hausdorff or have closed compact sets
- **WHEN:** When defining a topology on R whose nonempty open sets are complements of Euclidean-compact sets
- **WHY:** Every nonempty open set has a Euclidean-compact (hence bounded) complement, so the intersection of any two nonempty open sets has bounded complement and is nonempty; thus no two distinct points have disjoint neighborhoods (failing T2), while unbounded sets like Z are compact yet not closed because R \ Z does not have compact complement.
- **PROOF:** Compact Complement Topology for the Euclidean Real Numbers (pi-Base S000019; Counterexample #22 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000019))

### `MATH-128` — hilbert_weak_topology_unbounded (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume nonempty weakly open neighborhoods in an infinite-dimensional separable Hilbert space are norm-bounded or separate the origin from the unit sphere
- **WHEN:** When working with the weak topology on an infinite-dimensional separable real Hilbert space H (isomorphic to l^2)
- **WHY:** Each basic weak neighborhood {y in H : |<y - x, x_i>| < epsilon for i = 1..n} constrains only finitely many inner products, leaving the infinite-dimensional orthogonal complement span(x_1,...,x_n)^perp completely unconstrained; consequently every nonempty weakly open set contains vectors of arbitrarily large norm, 0 lies in the weak closure of the unit sphere, and the topology fails first-countability and metrizability.
- **PROOF:** Weak topology on separable Hilbert space (pi-Base S000021; Functional Analysis Def. 5.1.1) ([source](https://topology.pi-base.org/spaces/S000021))

### `MATH-129` — lindelof_non_sequential_closure (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER infer from p being a non-isolated closure point of X \ {p} in a Lindelof T4 space that any sequence in X \ {p} converges to p
- **WHEN:** When using the one-point Lindelofication of an uncountable discrete space (distinguished point p with cocountable open neighborhoods)
- **WHY:** Every cocountable neighborhood of p meets the uncountable set R \ {p}, so p lies in the closure of R \ {p}; however, for any countable subset S of R \ {p}, the complement X \ S is cocountable and contains p, making X \ S an open neighborhood of p disjoint from S and preventing any sequence in R \ {p} from converging to p.
- **PROOF:** Fortissimo space on R (pi-Base S000022; Counterexample #25 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000022))

### `MATH-130` — countable_t4_non_sequential (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a countable, separable, normal (T4) space is first-countable, Frechet-Urysohn, or sequential
- **WHEN:** When working on a countable grid N x N where singletons outside (0,0) are open and neighborhoods of (0,0) contain cofinitely many points in cofinitely many columns
- **WHY:** Any sequence in X \ {(0,0)} either visits some single column infinitely often (which an open neighborhood of (0,0) can omit in full) or meets every column finitely often (whose entire complement is open at (0,0)); thus no nontrivial sequence converges to (0,0) even though (0,0) lies in the closure of X \ {(0,0)}, making X \ {(0,0)} sequentially closed but not closed.
- **PROOF:** Arens-Fort Space (pi-Base S000023; Counterexample #26 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000023))

### `MATH-131` — compact_t1_union_hausdorff_failure (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a finite union of compact Hausdorff subspaces is Hausdorff, or that a compact T1 space has unique sequential limits or closed compact sets
- **WHEN:** When attaching two points infinity_1 and infinity_2 with cofinite neighborhoods to an uncountable discrete space R
- **WHY:** Although each subspace R U {infinity_i} is a compact Hausdorff Fort space, it is compact in X without being closed (its complement {infinity_j} is not open), every pair of cofinite neighborhoods of infinity_1 and infinity_2 intersects, and every injective sequence in R converges simultaneously to both infinity_1 and infinity_2.
- **PROOF:** Modified Fort space on R (pi-Base S000024; Counterexample #27 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000024))

### `MATH-133` — sorgenfrey_rationals_metrizable (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume the Sorgenfrey half-open interval topology [p,q) produces a non-metrizable or non-second-countable space on every dense linear order
- **WHEN:** When restricting the half-open interval basis [p,q) to a countable dense set such as Q instead of the uncountable real line R
- **WHY:** Unlike the Sorgenfrey line on R (which fails second-countability and metrizability), the Sorgenfrey topology on Q is countably infinite, regular, second-countable, and without isolated points, so by Sierpinski's characterization it collapses up to homeomorphism to Euclidean Q and is metrizable.
- **PROOF:** Rational numbers Q / Sorgenfrey topology on Q (pi-Base S000027; Sierpinski characterization) ([source](https://topology.pi-base.org/spaces/S000027))

### `MATH-135` — topological_completeness_irrationals (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER infer from the incompleteness of the inherited Euclidean metric on R \ Q that the irrational numbers fail to be completely metrizable
- **WHEN:** When analyzing the subspace topology on R \ Q induced by the standard Euclidean metric on R
- **WHY:** Although Euclidean-Cauchy sequences of irrationals can converge to rational numbers outside R \ Q, the subspace R \ Q is homeomorphic to the Baire space omega^omega (Z^Z), a countable product of discrete (hence completely metrizable) spaces that therefore admits an equivalent complete metric.
- **PROOF:** Irrational numbers R \ Q / Baire space omega^omega (pi-Base S000028; Counterexamples #31 and #102 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000028))

### `MATH-140` — omega1_countably_compact_non_compact (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a countably compact, sequentially compact, first-countable, normal (T4) space must be compact, Lindelof, paracompact, or metrizable
- **WHEN:** When working with the open ordinal space [0, omega_1) of all countable ordinals endowed with the order topology
- **WHY:** Every countable subset of omega_1 has a countable supremum alpha < omega_1, so every sequence lies in a compact metrizable initial segment [0, alpha] and converges (giving countable and sequential compactness, first-countability, and T4), yet the open cover {[0, alpha) : alpha < omega_1} has no countable subcover, breaking compactness, Lindelofness, paracompactness, separability, and metrizability.
- **PROOF:** Ordinal space omega_1 (pi-Base S000035; Counterexample #42 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000035))

### `MATH-141` — topology_us_vs_hausdorff_kc (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that unique sequential limits (US) imply Hausdorffness (T2) or that compact subsets are closed (KC) in non-first-countable spaces.
- **WHEN:** Reasoning about sequential convergence or separation axioms on spaces with uncountable-cofinality points like [0,ω₁] ∪ {ω'₁}.
- **WHY:** Because every countable sequence in [0,ω₁) has a countable supremum β < ω₁, no sequence in [0,ω₁) can converge to either doubled endpoint ω₁ or ω'₁; every convergent sequence therefore has a unique limit (US holds). Yet every neighborhood (α,ω₁] of ω₁ meets every neighborhood (β,ω₁)∪{ω'₁} of ω'₁ on (max(α,β),ω₁), breaking T2, and the compact subspace [0,ω₁] has ω'₁ in its closure and is therefore not closed (breaking KC).
- **PROOF:** pi-Base space S000037 (ω₁+1 with endpoint doubled; Example 1 in MathSE 4268177) ([source](https://topology.pi-base.org/spaces/S000037))

### `MATH-142` — topology_long_ray_compactness_metrizability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that a locally Euclidean, Hausdorff, normal, sequentially compact, and countably compact space is compact, Lindelof, separable, paracompact, or metrizable.
- **WHEN:** Working with 1-manifolds or linearly ordered spaces where second-countability is not assumed, such as ω₁ × [0,1) with the lexicographic order topology.
- **WHY:** Every countable sequence in ω₁ × [0,1) has first coordinates bounded below some countable α < ω₁ and thus stays inside a compact metrizable initial segment [⟨0,0⟩, ⟨α,0⟩], making the space sequentially compact and countably compact while remaining locally Euclidean and normal. However, the open cover {[⟨0,0⟩, ⟨α,0⟩) : α < ω₁} admits no countable subcover (failing Lindelof and compactness), and the uncountable disjoint open family {(⟨α,0⟩, ⟨α+1,0⟩) : α < ω₁} destroys ccc, separability, second-countability, paracompactness, and metrizability.
- **PROOF:** Long ray / Long line (pi-Base space S000038, Counterexample #45 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000038))

### `MATH-143` — topology_closed_long_ray_path_connectedness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that a compact, connected, Hausdorff, linearly ordered space that is locally Euclidean away from a single point is path-connected or first-countable.
- **WHEN:** Checking global path-connectedness or countable local bases in compactifications of uncountable ordinal-length spaces like ω₁ × [0,1) ∪ {⟨ω₁,0⟩}.
- **WHY:** No countable family of intervals (⟨α_n,0⟩, ⟨ω₁,0⟩] can form a neighborhood basis at ⟨ω₁,0⟩ because sup_n α_n < ω₁, breaking first-countability. Moreover, any continuous path [0,1] → X connecting ⟨0,0⟩ to ⟨ω₁,0⟩ in a linear order must hit every intermediate point and cover the whole space, forcing the space to be separable as a continuous image of [0,1]—contradicting the uncountable disjoint open family {(⟨α,0⟩, ⟨α+1,0⟩) : α < ω₁}.
- **PROOF:** Closed long ray / Extended long line (pi-Base space S000039, Counterexample #46 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000039))

### `MATH-145` — topology_lexicographic_square_separability_metrizability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that a compact, connected, Hausdorff, and first-countable space is separable, ccc, second-countable, or metrizable.
- **WHEN:** Inferring countable-basis, separability, or metrizability properties from compactness plus first-countability on ordered products like [0,1]² with lexicographical order.
- **WHY:** Because [0,1]² under the lexicographical order is a complete linear order without jumps, it is compact, connected, and Hausdorff, and every point has a countable local basis (using 1/n-shrinking vertical intervals and adjacent columns at y ∈ {0,1}). Yet the uncountable family {{x} × (0,1) : x ∈ [0,1]} consists of pairwise disjoint nonempty open sets, destroying the countable chain condition (ccc), separability, second-countability, and metrizability.
- **PROOF:** Lexicographically ordered unit square [0,1]² (pi-Base space S000041, Counterexample #48 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000041))

### `MATH-149` — topology_sorgenfrey_line_local_compactness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that a separable, normal, zero-dimensional topology on ℝ built from bounded half-open intervals [a,b) is locally compact.
- **WHEN:** Reasoning about compact neighborhoods on ℝ equipped with the lower-limit basis {[a,b) : a < b}.
- **WHY:** Every neighborhood of x contains a basic interval [x,b) with b > x, and [x,b) is closed because its complement (-∞,x) ∪ [b,∞) is open. Yet any interval [a,b) with a < b is covered by the strictly increasing countable open family {[a, b - 1/n) : n ≥ 1, a < b - 1/n} with no finite subcover, so no [a,b) is compact and any larger compact set containing [x,b) would make its closed subset [x,b) compact—proving no point has a compact neighborhood.
- **PROOF:** Sorgenfrey line / Right half-open interval topology (pi-Base space S000043, Counterexample #51 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000043))

### `MATH-150` — topology_nested_interval_compactness_fip (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that a locally compact, second-countable, hyperconnected, and ultraconnected space—or one where every finite family of nonempty closed sets intersects—is compact or T0.
- **WHEN:** Testing compactness or separation on countable nested topologies like (0,1) with open sets {∅, X} ∪ {(0, n/(n+1)) : n ≥ 1}.
- **WHY:** Every x ∈ (0,1) has a compact open neighborhood (0, n/(n+1)) (any open cover contains some (0, m/(m+1)) with m ≥ n or X, yielding a 1-set subcover), and every finite family of nonempty closed sets [n/(n+1), 1) has nonempty intersection (ultraconnected). Yet {(0, n/(n+1)) : n ≥ 1} covers (0,1) with no finite subcover (equivalently, ⋂_n [n/(n+1), 1) = ∅ despite the finite intersection property), failing compactness; meanwhile all points in (0, 1/2) share identical open neighborhoods, failing T0.
- **PROOF:** Nested interval topology (pi-Base space S000044, Counterexample #52 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000044))

### `MATH-151` — topology_overlapping_interval_t0_hyperconnected_vs_t1_ultraconnected (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume that a compact, second-countable, path-connected, T0, and hyperconnected space is T1, Hausdorff, or ultraconnected.
- **WHEN:** Working with topologies on [-1,1] generated by overlapping rays [-1,b) (b > 0) and (a,1] (a < 0) that all contain a shared interior point 0.
- **WHY:** Because the topology is coarser than Euclidean [-1,1], it inherits compactness and path-connectedness, and T0 holds via (x,1] for x < y ≤ 0 and [-1,y) for 0 ≤ x < y. However, every subbasic set contains 0, so every nonempty open set contains 0—making the space hyperconnected and {0} dense, which breaks T1 and T2—while the complements [-1, -1/2] of (-1/2, 1] and [1/2, 1] of [-1, 1/2) are disjoint nonempty closed sets, proving hyperconnected spaces need not be ultraconnected.
- **PROOF:** Overlapping interval topology (pi-Base space S000045, Counterexample #53 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000045))

### `MATH-168` — real_analysis_leibniz_integral_rule (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT equate d/dx integral(f(x,y) dy) with integral(df/dx(x,y) dy) at a point merely because both expressions exist and are finite.
- **WHEN:** Differentiating under the integral sign on a bounded domain (e.g., y in [-1, 1]) without verifying absolute continuity in x and integrability or domination of df/dx.
- **WHY:** Pointwise existence of both sides fails to prevent a boundary-layer mass shift from escaping the pointwise partial derivative: for f(x,y) = sgn(x)(x^2 - y^2)/x^2 on 0 < |y| < |x| and 0 otherwise, integral_{-1}^1 f(x,y) dy = 4x/3 yields derivative 4/3 at x = 0, whereas df/dx(0,y) = 0 identically for all y, giving integral 0.
- **PROOF:** Piecewise rational counterexample f(x,y) = sgn(x)(x^2-y^2)/x^2 on 0 < |y| < |x| (MathOverflow: Counterexamples to differentiation under integral sign?) ([source](https://mathoverflow.net/questions/105769/counterexamples-to-differentiation-under-integral-sign))

### `MATH-171` — algebraic_number_theory_invariants (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT treat the triple (degree, class number, discriminant) as a complete isomorphism invariant for number fields.
- **WHEN:** Classifying or distinguishing algebraic number fields, even at low degree (degree 4) and class number 1.
- **WHY:** Multiple non-isomorphic number fields can share the exact same degree, class number, and discriminant while differing in finer arithmetic invariants such as their regulators and splitting fields. Specifically, John Jones's number field tables show that the three quartic fields defined by x^4 - 6, x^4 - 24, and x^4 - 12x^2 - 16x + 12 all have degree 4, class number 1, and discriminant -2^{11} * 3^3 yet are pairwise non-isomorphic.
- **PROOF:** Quartic fields defined by x^4-6, x^4-24, and x^4-12x^2-16x+12 in John Jones's number field tables (MathOverflow: Are there two non-isomorphic number fields with the same degree, class number and discriminant?) ([source](https://mathoverflow.net/questions/3448/are-there-two-non-isomorphic-number-fields-with-the-same-degree-class-number-an))

### `MATH-172` — diophantine_geometry_even_curves (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume pairwise distinctness of x-coordinates alpha_i != alpha_j suffices when the auxiliary variety depends only on alpha_i^2.
- **WHEN:** Bounding Mordell-Weil ranks or ruling out low-genus curves on determinantal auxiliary varieties W_n associated with even-degree models y^2 = ax^4 + bx^2 + c.
- **WHY:** When the defining determinantal equations of W_n depend strictly on even powers alpha_i^2 and alpha_i^4, opposite pairs alpha_i = -alpha_j satisfy alpha_i != alpha_j yet collapse to identical columns (alpha_i^2 = alpha_j^2), introducing extra genus-0 curves on W_n and invalidating boundedness arguments that omit the stronger hypothesis alpha_i^2 != alpha_j^2.
- **PROOF:** Counterexample to Theorem 4.2 and Theorem 1.3 on y^2 = ax^4 + bx^2 + c via alpha_i^2 = alpha_j^2 degeneracy (MathOverflow: Possible counterexample to a theorem assuming Lang's conjecture) ([source](https://mathoverflow.net/questions/164495/possible-counterexample-to-a-theorem-assuming-langs-conjecture))

### `MATH-176` — graphical_models (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER claim a unique causal DAG direction purely from observational conditional independencies within a Markov equivalence class.
- **WHEN:** Inferring causal edge orientations over variables A, B, and C from passive observational data via d-separation.
- **WHY:** The three distinct DAGs A -> B -> C, A <- B -> C, and A <- B <- C entail the exact same d-separation statement (A independent of C given B) and induce identical observational probability distributions, leaving causal interpretations indistinguishable without interventional experiments or prior structural knowledge.
- **PROOF:** Markov equivalence of A -> B -> C, A <- B -> C, and A <- B <- C sharing d-separation (A indep C | B) and Dawid's "Beware of the DAG" ([source](https://stats.stackexchange.com/questions/26437/criticism-of-pearls-theory-of-causality))

### `MATH-184` — counterfactual_causality (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER conclude absence of individual counterfactual causation from a null population-level interventional effect P(Y | do(x)) = P(Y).
- **WHEN:** Inferring individual-level causal irrelevance after observing that intervening on X leaves the marginal population distribution of Y unchanged.
- **WHY:** Associations, interventions, and counterfactuals form a strict causal hierarchy where invariance at the interventional rung does not imply counterfactual invariance; opposing individual responses to X can cancel in aggregate so P(Y | do(x)) = P(Y) holds while every unit's outcome Y would differ under counterfactual X.
- **PROOF:** Pearl's three-level causal hierarchy separation between interventional invariance P(Y | do(x)) = P(Y) and individual counterfactual dependence ([source](https://stats.stackexchange.com/questions/357255/does-statistical-independence-mean-lack-of-causation))

### `MATH-187` — ordered_categorical_metric_scaling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT model ordered categorical ratings such as 1-to-7 survey scales as metric continuous outcomes with equal intervals between adjacent values.
- **WHEN:** Estimating treatment effects on bounded Likert or ordinal judgment scales where stimuli shift responses between middle and extreme categories.
- **WHY:** Adjacent numerical steps carry unequal psychological distances—shifting a respondent from neutral 4 to 5 takes far less stimulus change than pushing from 6 to ceiling 7—so equal-interval regression systematically distorts effect sizes across the scale.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) on analyzing 9,930 moral appropriateness ratings (1-to-7 scale) across 30 trolley scenarios. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-188` — ordered_categorical_cumulative_link (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT model ordered discrete responses as unordered nominal categories without imposing a cumulative probability structure across response levels.
- **WHEN:** Converting discrete ranked survey counts whose raw histogram peaks sharply in the middle into a probability distribution for statistical inference.
- **WHY:** Unordered categorical models discard the ordering constraint while raw frequency bars fail to match any standard probability distribution due to midpoint piling; stacking responses cumulatively restores the monotonic structure required for valid inference.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) contrasting unordered categories (cat, dog, chicken) against 1-to-7 trolley ratings that must be stacked cumulatively for valid inference. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-190` — experimental_competing_causes_precision (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT omit strong competing non-confounding causes from an experimental model merely because randomized treatment assignment prevents confounding.
- **WHEN:** Estimating causal treatment effects in factorial experiments where story elements or subject traits strongly influence outcome variance.
- **WHY:** Although competing causes do not bias randomized treatment assignment, leaving them out dumps large deterministic variation into the residual error term, drowning out treatment precision and hiding structured individual variation.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) on including story identity and respondent demographics (age, gender, education) alongside randomized action, intention, and contact treatments in the trolley study. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-199` — generalized_linear_models_interpretation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER interpret raw parameters or slopes inside a generalized linear model directly as outcome-scale effects instead of pushing them out into predictions and contrasts.
- **WHEN:** When analyzing fitted generalized linear models (such as logistic or count models with non-linear link functions) and reading `precis` parameter tables.
- **WHY:** A GLM maps an additive linear combination of parameters through a non-linear link function to the observable outcome distribution, so individual parameters act like hidden gears whose isolated numerical values do not directly reflect the magnitude or behavior of predicted outcomes.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): compares GLM parameters and link functions to the internal gears and pulleys of Baron Kelvin's tide prediction engine, noting that staring at raw `precis` log-odds output obscures real effects unless you compute explicit outcome predictions and contrasts. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-200` — generalized_linear_models_marginal_effects (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume a uniform 1-unit change in a predictor produces a uniform change in the predicted outcome anywhere along a generalized linear model's scale.
- **WHEN:** When predicting how a unit intervention or shift in a predictor variable x changes an outcome probability or rate in a generalized linear model.
- **WHY:** Because the link function is non-linear, the slope of the outcome with respect to x depends on the absolute baseline value of x; effects compress near floor/ceiling bounds (e.g., x = -2 to -1) and amplify in the steep middle regime (e.g., x = 0 to 1).
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): demonstrates on a logistic curve that shifting a predictor from -2 to -1 barely changes event probability, whereas a 1-unit shift from 0 to 1 produces a dramatically larger change in probability. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-202` — generalized_linear_models_uncertainty (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT report or assume symmetric uncertainty intervals on the outcome scale for generalized linear model predictions.
- **WHEN:** When transforming parameter posterior distributions or standard errors into outcome-scale predictions and credible intervals in a generalized linear model.
- **WHY:** Symmetric uncertainty on the unconstrained linear/log-odds scale becomes skewed and bounded when mapped through a non-linear link function toward outcome limits like 0 or 1, causing symmetric outcome intervals to misrepresent tail risk and coverage.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): warns that pushing posterior parameter uncertainty through a GLM link function produces highly asymmetric predictive distributions that require explicit attention. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-224` — probability_independence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER infer mutual independence or joint normality of random variables solely from pairwise independence and standard normal marginals.
- **WHEN:** When analyzing sums, joint tail events, or control-chart/Monte-Carlo statistics over marginally Gaussian variables whose pairwise distributions are independent.
- **WHY:** Pairwise independence constrains only 2-dimensional marginals and leaves 3-way sign/parity couplings unconstrained; non-jointly-normal triples with N(0,1) marginals can assign zero probability to orthants that mutual independence predicts have probability 1/8.
- **PROOF:** Romano & Siegel (1986, Section 2.12), reproduced as Counterexample 3.3 in Pennings (TU Eindhoven, 2022): for i.i.d. N(0,1) variables X, Y, Z0, defining Z = |Z0|·sgn(XY) yields Z ~ N(0,1) and pairwise independence for (X,Y), (X,Z), (Y,Z), yet P(X < 0, Y < 0, Z < 0) = 0 != 1/8 = P(X < 0)P(Y < 0)P(Z < 0). ([source](https://pure.tue.nl/ws/files/308027710/Thesis_BTW_bep-gijs-pennings.pdf))

### `MATH-226` — convex_optimization_kkt (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER assume a global minimizer of a convex differentiable problem satisfies KKT stationarity unless a constraint qualification such as Slater's condition holds.
- **WHEN:** When formulating convex programs with tangent or singleton feasible sets (e.g., inequality constraints that can only hold with equality) and solving via primal-dual KKT systems.
- **WHY:** Without a strictly feasible point (Slater's condition), active constraint gradients can vanish at the boundary optimum, making it impossible to express -∇f0(x*) as a conic combination of active constraint gradients and causing the dual optimum to be unattained at finite multipliers.
- **PROOF:** Northeastern CS6140 Optimization Notes (based on Boyd & Vandenberghe Ch. 5, Section 7.4, p. 14): for convex min f(w) = w s.t. g(w) = w^2 <= 0, the sole feasible global minimum is w* = 0 (p* = 0), yet stationarity f'(0) + α·g'(0) = 1 + 0 = 0 fails for every α >= 0 and the dual θ(α) = -1/(4α) approaches p* = 0 only as α -> infinity. ([source](https://www.ccs.neu.edu/home/vip/teach/MLcourse/6_SVM_kernels/lecture_notes/optimization/OPTIMIZATION_claude_1006.pdf))

### `MATH-227` — nonlinear_optimization_cq (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT rely on KKT stationarity searches to find or certify local minima at cusps where active constraint gradients are linearly dependent (LICQ fails).
- **WHEN:** When optimizing nonlinear inequality-constrained systems where two curved boundaries meet tangentially to pinch off the feasible region.
- **WHY:** At a boundary cusp where active constraint gradients become collinear or anti-parallel, their span collapses to a lower-dimensional subspace; if -∇f has a component orthogonal to that subspace, no finite Lagrange multipliers exist and KKT solvers reject the true global optimum.
- **PROOF:** APMonitor Engineering Optimization Ch. 11 (Example 11.6, Listing 11.5, pp. 170-171): minimizing f = -x subject to g1 = y - (1-x)^3 <= 0 and g2 = -y <= 0 has global minimum at (1, 0) with f = -1.00, where ∇f = (-1, 0), ∇g1 = (0, 1), and ∇g2 = (0, -1); the first component of ∇f + λ1·∇g1 + λ2·∇g2 is -1 for all λ1, λ2. ([source](https://apmonitor.com/apps/books/course/engineering-optimization/pdf/solutions/ch11-kkt.pdf))

### `MATH-239` — fourier_series_convergence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER expect pointwise differentiability of a lacunary trigonometric series sum a_k sin(n_k x) unless a_k n_k -> 0.
- **WHEN:** Analyzing differentiability of uniformly convergent lacunary (exponentially gapped frequency) Fourier or Weierstrass-type series.
- **WHY:** Exponentially separated frequencies n_{k+1}/n_k > lambda > 1 cannot cancel each other's slopes locally; whenever a_k n_k fails to vanish, difference quotients diverge at every single point despite rapid uniform convergence of the series itself.
- **PROOF:** Theorem of Hardy (cited in MathOverflow 314574): an integrable periodic function with lacunary Fourier series sum a_k sin(n_k x) satisfying n_{k+1}/n_k > lambda > 1 is differentiable at a point only if lim_{k->infinity} a_k n_k = 0; otherwise it is nowhere differentiable. ([source](https://mathoverflow.net/questions/314574/differentiability-of-fourier-series))

### `MATH-240` — fourier_series_convergence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume an everywhere-convergent trigonometric series is the Fourier series of an L^1-integrable function.
- **WHEN:** Identifying an everywhere-convergent trigonometric series sum (a_n cos nx + b_n sin nx) with the Fourier expansion of an integrable function g in L^1.
- **WHY:** Pointwise convergence of slowly decaying sine coefficients (like 1/ln n via Dirichlet/Abel summation) is strictly weaker than integrability of the limit function; the limit can fail to belong to L^1([0,2*pi]), violating the necessary condition sum (c_n - c_{-n})/n < infinity.
- **PROOF:** f(x) = sum_{n=2}^infinity sin(nx)/ln(n) converges everywhere by Abel summation, yet cannot be the Fourier series of any g in L^1([0, 2*pi]) because L^1 Fourier coefficients must satisfy convergence of sum_{n=1}^infinity (c_n - c_{-n})/n, whereas sum_{n=2}^infinity 1/(n ln n) diverges. ([source](https://www.mathcounterexamples.net/tag/fourier/))

### `MATH-241` — measure_theory_integration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply the converse of Dominated Convergence or signed Fatou's lemma without verifying uniform integrability of the negative parts f_n^-.
- **WHEN:** Extending nonnegative Fatou or Dominated Convergence converse theorems to real-valued (signed) sequences of functions.
- **WHY:** Opposing +n and -n spikes on shrinking intervals [-1/n,0) and (0,1/n] can cancel in the total integral (keeping int f_n = 0) while hiding non-uniformly integrable negative mass that breaks lower-semicontinuity bounds upon truncation or perturbation.
- **PROOF:** Feinberg, Kasyanov & Liang (arXiv:1807.07931v3, Example 3.2, cp. Kamihigashi) show f_n(s) = -n on [-1/n, 0), +n on (0, 1/n], 0 elsewhere on [-1,1] has int f_n dmu = 0 = int limsup f_n dmu, yet int f_n 1_{f_n <= -K} dmu = -1 for all K > 0, so {f_n^-} is not asymptotically u.i. and the signed converse to Serfozo's DCT fails. ([source](https://arxiv.org/pdf/1807.07931))

### `MATH-243` — descriptive_set_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume the coordinate projection or continuous image of a Borel set is Borel, or that projection commutes with countable decreasing intersections.
- **WHEN:** Proving measurability of a projected set, level-set image, or continuous image of a Borel set in Polish spaces
- **WHY:** While projections commute with countable unions, they fail to commute with countable intersections unless fiber compactness or injectivity holds; an intersection of decreasing Borel sets can collapse its fibers nonuniformly, producing a strictly analytic (Sigma^1_1 \ Borel) set whose complement (co-analytic) is also non-Borel.
- **PROOF:** Henri Lebesgue's 1905 memoir famously asserted that projections of Borel sets are Borel, erroneously commuting projections with countable intersections of nested sets; Mikhail Suslin (1917) constructed analytic (Sigma^1_1) projections of Borel subsets of R^2 that are non-Borel, founding descriptive set theory. ([source](https://blog.plover.com/math/major-screwups-6.html))

### `MATH-246` — formalization_measure_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume every slice x -> f(x,y) of a Lebesgue-measurable function on R^2 is Lebesgue-measurable for every x, or equate product completion with Borel product.
- **WHEN:** Formalizing or proving slice-wise properties of completed product measures such as Lebesgue measure on R^m x R^n
- **WHY:** The completion of mu x nu contains subsets of null rectangles whose sections along null coordinates are completely arbitrary non-measurable sets; Fubini's theorem on completed product spaces only guarantees slice measurability for almost every coordinate, never all coordinates.
- **PROOF:** If N subset R has Lebesgue measure zero and V subset R is non-measurable, N x V is a null set in the completed Lebesgue measure on R^2 (hence Lebesgue-measurable), yet its slice at any x in N is the non-measurable set V; Lean's Mathlib4 separates MeasurableSet from NullMeasurableSet to guard against this slice-measurability trap. ([source](https://leanprover-community.github.io/mathlib4_docs/Mathlib/MeasureTheory/Measure/NullMeasurable.html))

### `MATH-247` — lp_spaces_convergence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT upgrade weak L^p convergence or a.e. convergence of an L^p-bounded sequence to strong norm convergence without ruling out escape to infinity, concentration, and oscillation.
- **WHEN:** Extracting a strongly convergent subsequence in L^p or L^1 from weak convergence or uniform norm bounds in PDEs and calculus of variations
- **WHY:** Weak convergence averages against fixed test functions and is blind to mass fleeing to infinity, spiking onto sets of vanishing measure, or canceling via rapid phase oscillation; norm convergence fails strictly whenever any of these three defect profiles persists.
- **PROOF:** On L^p(R^n), phi(x - x_n) with |x_n| -> infinity escapes to infinity, n^{n/p} phi(nx) concentrates at the origin, and sin(nx) on [0,1] oscillates; all converge weakly to 0 while ||f_n||_{L^p} stays strictly positive, and Dunford-Pettis requires equi-integrability and tightness for L^1 weak compactness while Brezis-Lieb tracks the norm defect ||f_n||_p^p - ||f_n - f||_p^p -> ||f||_p^p. ([source](https://terrytao.wordpress.com/2010/10/02/245a-notes-4-modes-of-convergence/comment-page-1/))

### `MATH-248` — null_sets_and_topology (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER commute almost-everywhere quantifiers with uncountable unions/intersections, and NEVER equate full-measure sets with dense-interior or co-meager sets.
- **WHEN:** Inferring global sample-path equality, uncountable essential suprema, or topological interior properties from pointwise a.e. conditions
- **WHY:** Sigma-algebras and null ideals are closed only under countable operations; uncountable unions of null sets (or intersections of full-measure sets) escape measurability or accumulate full measure, and Baire category smallness (meager) is orthogonal to measure-theoretic smallness (null).
- **PROOF:** For continuous-time stochastic processes, P(X_t = Y_t) = 1 for every t >= 0 (modification) does not imply P(for all t >= 0, X_t = Y_t) = 1 (indistinguishability) because an uncountable intersection of full-measure sets need not be measurable; furthermore, R partitions into a meager set and a Lebesgue null set, so a full-measure set can have empty interior and be topologically meager. ([source](https://terrytao.wordpress.com/2009/02/01/245b-notes-9-the-baire-category-theorem-and-its-banach-space-consequences/))

### `MATH-249` — signed_measures_radon_nikodym (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER deduce the existence of a Radon-Nikodym derivative d(nu)/d(mu) solely from absolute continuity nu << mu when mu is not sigma-finite or localizable.
- **WHEN:** Representing one measure as an integral density against a non-sigma-finite reference measure (such as Hausdorff or counting measure on uncountable spaces)
- **WHY:** When mu is non-sigma-finite and non-localizable, singletons or measurable pieces can carry infinite mu-discrepancy while hiding nu-mass across uncountably many mu-atoms of infinite/unit size, defeating the Hahn/Lebesgue decomposition into a single measurable density.
- **PROOF:** On ([0,1], Borel), let mu be counting measure and nu be Lebesgue measure; mu(E) = 0 implies E = empty so nu(E) = 0 (hence nu << mu), yet no Borel function f satisfies nu(E) = sum_{x in E} f(x) because nu({x}) = 0 forces f(x) = 0 everywhere, yielding integral 0 instead of 1 on [0,1]. ([source](https://mathoverflow.net/questions/258936/radon-nikodym-theorem-for-non-sigma-finite-measures))

### `MATH-250` — measure_extension_foundations (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume the Caratheodory extension of a pre-measure from an algebra to its generated sigma-algebra is unique unless the pre-measure is sigma-finite on the algebra.
- **WHEN:** Proving two measures on a sigma-algebra are equal because they agree on a generating algebra or pi-system without verifying sigma-finiteness on the generator
- **WHY:** Uniqueness via Dynkin's pi-lambda theorem requires exhausting the space by countably many sets of finite measure inside the generating algebra; when every nonempty generator has infinite measure, distinct extensions remain indistinguishable on the algebra.
- **PROOF:** Terence Tao's Caratheodory extension notes document that existence via outer measure holds unconditionally for any pre-measure on a Boolean algebra A, but uniqueness on sigma(A) fails without sigma-finiteness: e.g., for the algebra A generated by half-open intervals (a,b] in R, the pre-measure assigning 0 to empty and infinity to nonempty sets admits both counting measure and 2x counting measure on Borel(R). ([source](https://terrytao.wordpress.com/tag/caratheodory-extension-theorem/))

### `MATH-256` — compactness_vs_sequential (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER extract a convergent subsequence from a compact topological space without verifying first-countability or metrizability.
- **WHEN:** When working with uncountable product topologies, weak topologies, function spaces, or Stone-Cech compactifications.
- **WHY:** Open-cover compactness only guarantees convergence of subnets or ultrafilters; in non-first-countable compact Hausdorff spaces, countable sequences lack enough neighborhood bases to force a convergent subsequence.
- **PROOF:** Terence Tao, Math 245B Notes 10 (Theorem 10 & Remark 5) and Notes 13 (Remark 2): the uncountable product {0,1}^{{0,1}^N} is compact by Tychonoff's theorem yet not sequentially compact (the evaluation sequence e_n(a) = a_n has no pointwise convergent subsequence), and the Stone-Cech compactification beta(N) is compact Hausdorff with N sequentially closed inside it. ([source](https://terrytao.wordpress.com/2009/02/09/245b-notes-10-compactness-in-topological-spaces/))

### `MATH-257` — compactness_vs_sequential (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER conclude a topological space is compact merely because every sequence in it has a convergent subsequence.
- **WHEN:** When proving compactness in non-metrizable order topologies, ordinal spaces, or non-second-countable spaces via sequential arguments.
- **WHY:** Without metrizability or the Lindelof property, countable sequences cannot probe uncountable cofinalities; every sequence stays bounded below a countable ordinal and converges while an uncountable open cover fails to admit a finite subcover.
- **PROOF:** Terence Tao, Math 245B Notes 8 (Exercise 9): the first uncountable ordinal space [0, omega_1) with the order topology is sequentially compact (every countable sequence has a countable supremum < omega_1 and thus a lim sup), yet it is not compact because the open cover {[0, alpha) : alpha < omega_1} has no finite subcover. ([source](https://terrytao.wordpress.com/2009/01/30/254a-notes-8-a-quick-review-of-point-set-topology/))

### `MATH-258` — sequential_convergence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER characterize closed sets or continuous maps via convergent sequences outside first-countable or sequential spaces.
- **WHEN:** When proving closedness of sets or continuity of maps in cocountable topologies, uncountable products, or weak* spaces.
- **WHY:** Countable sequences can freeze into triviality in topologies whose open sets are cocountable or uncountably generated, causing every function to become vacuously sequentially continuous and non-closed sets to contain all their sequential limits.
- **PROOF:** Terence Tao, Math 245B Notes 8 (Remark 3 on the cocountable topology): on an uncountable set X with the cocountable topology, the only convergent sequences are eventually constant, so every subset contains its sequentially adherent points and every map from X is sequentially continuous despite non-closed sets and discontinuous maps existing. ([source](https://terrytao.wordpress.com/2009/01/30/254a-notes-8-a-quick-review-of-point-set-topology/))

### `MATH-259` — product_topologies (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply Cantor diagonalization to extract a convergent subsequence from an uncountable product of sequentially compact spaces.
- **WHEN:** When constructing a limit function or convergent subsequence in an uncountable product space X^I with the product topology.
- **WHY:** The sequential Tychonoff diagonalization argument only handles at most countably many coordinates; over an uncountable index set I, any subsequence leaves uncountably many coordinates unconstrained to oscillate indefinitely.
- **PROOF:** Terence Tao, Math 245B Notes 10 (Proposition 9 & Remark 3): {0,1}^{{0,1}^N} is an uncountable product of sequentially compact discrete spaces {0,1}, yet the sequence of evaluation maps e_n(a) = a_n has no convergent subsequence because for any subsequence (n_k), choosing a_{n_k} = k mod 2 prevents convergence at coordinate a. ([source](https://terrytao.wordpress.com/2009/02/09/245b-notes-10-compactness-in-topological-spaces/))

### `MATH-260` — quotient_spaces (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a quotient space X/~ or orbit space M/G inherits the Hausdorff property from X without checking closedness of ~ or properness of the action.
- **WHEN:** When forming projective quotients, gluing manifolds along open subsets, or taking quotients by Lie group actions.
- **WHY:** Quotient maps need not separate orbits or non-closed equivalence classes; points whose neighborhoods intersect in every saturated open set collapse into inseparable points where sequences can converge to distinct limits simultaneously.
- **PROOF:** Eleny Ionel & Andrew Lin, Stanford Math 215B Notes (Example 2, Example 9, Fact 58) & John Morgan, Columbia Manifolds Background (Remark 1.4): gluing two copies of R along R\{0} gives the non-Hausdorff line with two origins, C^{n+1}/C^* without removing 0 is non-Hausdorff, and a free smooth Lie group action yields a Hausdorff manifold M/G only when the action is proper. ([source](https://web.stanford.edu/~lindrew/math215B.pdf))

### `MATH-261` — measure_and_density (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER conclude that an open dense subset of R^n equals the full space or even has full Lebesgue measure.
- **WHEN:** When upgrading a generic open-dense condition (such as regular points or complements of nowhere-dense closed sets) to an almost-everywhere or full-space claim.
- **WHY:** Every point x is arbitrarily close to points u in U, but the radius of the open ball contained in U around u shrinks to zero as u approaches x outside U, allowing the complement R \ U to retain arbitrarily large measure.
- **PROOF:** Tim Gowers, MathOverflow Q23478/61238 (opening question): an open dense subset U of R need not be R—covering each rational q_n by (q_n - eps/2^{n+1}, q_n + eps/2^{n+1}) yields an open dense set of measure at most eps, refuting the false argument that every x lies in a ball around a nearby u in U. ([source](https://mathoverflow.net/questions/23478/examples-of-common-false-beliefs-in-mathematics/61238))

### `MATH-262` — countability_and_separation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume the Lindelof or normality property passes to arbitrary subspaces or finite products outside metrizable spaces.
- **WHEN:** When working with product spaces X x Y, subspaces of compact spaces, or non-metrizable first-countable spaces.
- **WHY:** While Lindelof, separable, and second-countable coincide in metric spaces, R_l x R_l creates an uncountable closed discrete anti-diagonal blocking countable subcovers and normal separation, and compact non-metrizable order spaces can harbor uncountably covered open subspaces.
- **PROOF:** ETSU Munkres Section 30 Notes (Examples 3, 4, 5): the Sorgenfrey line R_l is separable and Lindelof yet not second-countable; the Sorgenfrey plane R_l^2 is not Lindelof because the anti-diagonal L = {(x,-x)} is closed and uncountable discrete; and the compact ordered square I_0^2 contains the non-Lindelof subspace A = [0,1] x (0,1). ([source](https://faculty.etsu.edu/gardnerr/5357/notes/Munkres-30.pdf))

### `MATH-263` — manifold_axioms (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER omit second-countability or paracompactness when defining a manifold or assuming partitions of unity and Riemannian metrics exist.
- **WHEN:** When patching local constructions via partitions of unity, constructing Riemannian metrics, or embedding locally Euclidean spaces into R^N.
- **WHY:** A space can be Hausdorff and locally homeomorphic to R^n everywhere while having uncountable cofinality omega_1, which destroys paracompactness, countable exhaustion functions, metrizability, and global partitions of unity.
- **PROOF:** John Morgan, Columbia Manifolds Background (Remark 1.4) & Stanford Math 215B Notes (Example 2): the Long Line (built from omega_1 copies of [0,1)) is Hausdorff and locally Euclidean of dimension 1, yet is neither second-countable nor paracompact and carries no Riemannian metric. ([source](https://www.math.columbia.edu/~jmorgan/Algebraic_Topology_2026/Manifolds_background.pdf))

### `MATH-264` — differential_topology_maps (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER upgrade a local diffeomorphism (invertible differential df_p everywhere) to a global diffeomorphism or covering map without proving bijectivity or properness.
- **WHEN:** When applying the Inverse Function Theorem globally to smooth maps f: M -> N between equal-dimensional manifolds.
- **WHY:** Invertibility of df_p only guarantees local inverses on small neighborhoods; globally, a local diffeomorphism can wrap infinitely many times over the target or fail surjectivity and properness, preventing global invertibility or evenly covered fibers.
- **PROOF:** Hamster's Hideout Smooth Manifolds Part 3 (Fact 6 & Corollary 8) and MathOverflow Q23478/61238 (comment on matrix exponential): t -> e^{it} and exp: C -> C* are local diffeomorphisms failing global injectivity, while the matrix exponential exp: gl_n(C) -> GL_n(C) fails both surjectivity and local diffeomorphism. ([source](https://renrenthehamster.wordpress.com/2022/03/25/introduction-to-smooth-manifolds-part-3-submersions-immersions-and-other-special-maps/))

### `MATH-265` — geometric_topology_embeddings (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER generalize the 2D Jordan-Schoenflies theorem to topological embeddings S^{n-1} -> S^n in dimension n >= 3 without requiring local flatness (a collar neighborhood) or smoothness.
- **WHEN:** When claiming the complementary components of a topologically embedded codimension-1 sphere in R^n or S^n are homeomorphic to balls D^n.
- **WHY:** In dimension >= 3, wild fractal embeddings can interlock horns ad infinitum; Alexander duality still guarantees two components, but the closure of a component can fail to be a manifold and its complement can have a non-trivial, non-finitely-generated fundamental group.
- **PROOF:** Andrew Putman, "The generalized Schoenflies theorem" (p. 1, Introduction) & UCR Math 205B Notes: Alexander's 1924 horned sphere alpha: S^2 -> S^3 is a topological embedding whose unbounded complementary component is not simply connected and whose closure is not a manifold with boundary (requiring Brown/Mazur's collar hypothesis). ([source](https://academicweb.nd.edu/~andyp/notes/Schoenflies.pdf))

### `MATH-266` — fiber_bundles_and_submersions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER deduce that a smooth submersion pi: E -> B is a locally trivial fiber bundle (or has diffeomorphic fibers) without verifying properness of pi.
- **WHEN:** When invoking Ehresmann's fibration theorem to prove fibers are diffeomorphic or to build local trivializations over a base manifold.
- **WHY:** Surjectivity of differentials only provides local product charts around individual points in E, not a uniform trivializing neighborhood around an entire fiber pi^{-1}(b); non-proper submersions can drop points or change fiber topology abruptly.
- **PROOF:** Eleny Ionel & Andrew Lin, Stanford Math 215B Notes (Theorem 56 & Remark 57): Ehresmann's theorem requires properness—without it, the inclusion R^n \ {0} -> R^n is a smooth submersion everywhere yet fails to be locally trivial because of the missing point over 0. ([source](https://web.stanford.edu/~lindrew/math215B.pdf))

### `MATH-268` — smooth_structures_and_boundaries (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a topological manifold carries a unique smooth structure up to diffeomorphism in dimension >= 4, or that products of manifolds with boundary remain manifolds with boundary.
- **WHEN:** When upgrading topological homeomorphisms to diffeomorphisms in dimension >= 4 or forming Cartesian products of manifolds with nonempty boundary.
- **WHY:** While every C^1 atlas admits a unique smooth sub-atlas, C^0 homeomorphism diverges from diffeomorphism in dimension >= 4 (yielding exotic R^4 and S^7 structures), and products of nonempty boundaries produce corner singularities lacking half-space H^n charts.
- **PROOF:** Terence Tao, Math 285G Lecture 0 (Remark 2) & Eleny Ionel / Andrew Lin, Stanford Math 215B Notes (Section 1 & Section 2): S^7 admits exotic non-diffeomorphic smooth structures, R^4 admits infinitely many non-diffeomorphic smooth structures (Taubes), and [0,1] x [0,1] is a manifold with corners rather than a smooth manifold with boundary. ([source](https://web.stanford.edu/~lindrew/math215B.pdf))

### `MATH-269` — gauss_lemma_non_ufd (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply Gauss's Lemma to infer that primitive polynomials multiply to primitive polynomials or that R[x]-irreducibles stay irreducible in Frac(R)[x] over non-UFDs.
- **WHEN:** Factoring polynomials over an integral domain R by passing to its fraction field Frac(R)[x] without checking R is a UFD or GCD domain
- **WHY:** Gauss's Lemma relies on clearing denominators with prime elements; when R has non-prime irreducibles or lacks integral closure, primitive polynomials can multiply into non-primitive ones and Frac(R)[x] factors can fail to clear denominators back into R[x].
- **PROOF:** In Z[sqrt(-5)][x], f(x) = 2x + (1+sqrt(-5)) and g(x) = 2x + (1-sqrt(-5)) are both primitive (units are +/-1 and 2 does not divide 1+/-sqrt(-5)), yet their product f(x)g(x) has coefficients divisible by the non-unit 2; similarly in Z[sqrt(-3)][t], t^2 + t + 1 is irreducible over Z[sqrt(-3)] yet splits over Q(sqrt(-3)). ([source](https://math.stackexchange.com/questions/2974813/is-content-multiplicative-if-the-ring-is-only-integrally-closed))

### `MATH-270` — projective_vs_free_modules (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER equate finitely generated projective modules with free modules over non-local rings or non-PIDs.
- **WHEN:** Constructing global bases or splitting exact sequences of finitely generated modules over non-local Dedekind domains or orders
- **WHY:** Every finitely generated projective module is locally free, so rank-1 projectives form the Picard group Pic(R); wherever the ideal class group is nontrivial, non-principal ideals are direct summands of R^2 without admitting any free basis.
- **PROOF:** In Z[sqrt(-5)], the ideal I = (2, 1+sqrt(-5)) is a finitely generated projective module of rank 1 representing the order-2 element in Pic(Z[sqrt(-5)]) isomorphic to Z/2Z, yet I is non-principal (hence not free) because a generator x would need N(x) | gcd(4, 6) = 2, and a^2 + 5b^2 = 2 has no integer solutions. ([source](https://math.stackexchange.com/questions/1067769/picard-group-of-mathbb-z-sqrt-5))

### `MATH-271` — flat_vs_projective_modules (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume flat modules are projective when finite presentation or Artinian/perfect base-ring hypotheses are absent.
- **WHEN:** Lifting surjections or splitting exact sequences using only flatness of an infinitely generated module over a Noetherian ring
- **WHY:** Flatness equates to projectivity for finitely presented modules (or finitely generated modules over Noetherian rings), but infinitely generated direct limits of free modules like Q stay flat while failing projectivity due to divisible or inverse-limit obstructions.
- **PROOF:** Over Z, Q = S^{-1}Z is flat because localization is an exact functor, yet Q is not projective: any Z-module homomorphism Q -> direct_sum Z vanishes since Q is divisible while Z contains no nonzero divisible elements, so Q cannot be a direct summand of a free Z-module. ([source](https://mathworld.wolfram.com/FlatModule.html))

### `MATH-273` — inseparable_primitive_element (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER invoke the Primitive Element Theorem for finite field extensions in characteristic p > 0 without verifying separability.
- **WHEN:** Claiming a finite extension L/K is simple (L = K(alpha)) or has only finitely many intermediate fields in characteristic p > 0
- **WHY:** In characteristic p over imperfect fields with transcendence degree >= 2, Frobenius p-th power maps collapse every single element into a subfield of degree at most p, preventing any single generator from spanning degree p^2 and breaking Galois correspondence finiteness.
- **PROOF:** Over the imperfect field K = F_p(s, t), the finite purely inseparable extension L = F_p(s^{1/p}, t^{1/p}) has degree [L : K] = p^2, yet every alpha in L satisfies alpha^p in K, bounding [K(alpha) : K] <= p < p^2 and leaving L with infinitely many intermediate subfields and no primitive element. ([source](https://mathoverflow.net/questions/21/finite-extension-of-fields-with-no-primitive-element))

### `MATH-274` — characteristic_2_bilinear_forms (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER equate symmetric with skew-symmetric vs. alternating bilinear forms or assume nondegenerate trace forms in characteristic 2 or p.
- **WHEN:** Diagonalizing quadratic/symmetric bilinear forms, dividing by 2, or taking trace pairings in characteristic 2 or p
- **WHY:** The polarization identity q(x+y) - q(x) - q(y) cannot recover q(x) = b(x,x)/2 when 2 = 0, so symmetric bilinear forms split into alternating (un-diagonalizable) and non-alternating classes, and Frobenius kills trace pairings on inseparable extensions.
- **PROOF:** In characteristic 2, -1 = 1 collapses skew-symmetric b(x, y) = -b(y, x) into symmetric, whereas alternating (b(x, x) = 0) is strictly stronger and admits no orthogonal basis; moreover, for an inseparable extension L/K in characteristic p, Tr_{L/K}(xy) is identically zero, only remaining non-alternating and nondegenerate when L/K is separable. ([source](https://math.stackexchange.com/questions/3534461/existence-of-orthogonal-base-for-finite-galois-extension-over-characteristic-2))

### `MATH-275` — non_integrally_closed_orders (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER treat a 1-dimensional Noetherian integral domain as integrally closed or Dedekind without verifying it equals its integral closure.
- **WHEN:** Factoring ideals into prime ideals or applying Dedekind domain theorems in non-maximal orders like Z[sqrt(-3)] or Z[2i]
- **WHY:** Without integral closure, ideals in the conductor (such as ideals dividing the index [O_K : R]) fail to be invertible and cannot factor uniquely into prime ideals, silently breaking fractional ideal cancellation and class-group arguments.
- **PROOF:** The Noetherian domain Z[sqrt(-3)] has fraction field Q(sqrt(-3)) containing zeta_6 = (1+sqrt(-3))/2, which satisfies the monic Z-polynomial X^2 - X + 1 = 0 yet lies outside Z[sqrt(-3)]; the true Dedekind ring of integers is the Eisenstein integers Z[(1+sqrt(-3))/2]. ([source](http://math.uchicago.edu/~amathew/chintegrality.pdf))

### `MATH-276` — dedekind_kummer_index_divisor (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER read prime ideal factorization of (p) from f(x) mod p via the Dedekind-Kummer theorem when p divides the index [O_K : Z[alpha]].
- **WHEN:** Decomposing rational primes (p) in O_K by factoring a single minimal polynomial f(x) modulo p
- **WHY:** Dedekind-Kummer strictly requires p not to divide [O_K : Z[alpha]]; when p is a common index divisor, no monogenic generator alpha avoids p dividing the index, so f(x) mod p exhibits spurious repeated factors that mispredict ramification and inertia degrees.
- **PROOF:** Richard Dedekind (1871) showed for f(x) = x^3 - x^2 - 2x - 8 defining K = Q(alpha) that p = 2 is a common index divisor (dividing [O_K : Z[beta]] for every primitive integer beta, with [O_K : Z[alpha]] = 2 and (alpha + alpha^2)/2 in O_K); although f(x) = x^2(x-1) mod 2 suggests ramification, (2) = p_1 p_2 p_3 actually splits completely in O_K. ([source](https://projecteuclid.org/journals/arkiv-for-matematik/volume-6/issue-3/Quelques-r%C3%A9sultats-sur-les-diviseurs-fixes-de-lindex-des-nombres/10.1007/BF02592033.pdf))

### `MATH-278` — hasse_principle_failure (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume the Hasse local-global principle holds for degree >= 3 Diophantine equations or genus >= 1 curves.
- **WHEN:** Proving rational solvability of homogeneous equations of degree >= 3 from real and p-adic solvability at all primes p
- **WHY:** While the Hasse-Minkowski theorem guarantees local-global equivalence for quadratic forms, cubic and higher-degree varieties encounter nontrivial Tate-Shafarevich and Brauer-Manin obstructions that block rational points despite local solutions everywhere.
- **PROOF:** Ernst Selmer (1954) proved the smooth cubic 3x^3 + 4y^3 + 5z^3 = 0 has nontrivial local solutions in R and in Q_p for every prime p (via Hensel's lemma), yet admits only the trivial solution (0, 0, 0) over Q by infinite descent in cubic number fields. ([source](https://kconrad.math.uconn.edu/blurbs/gradnumthy/selmerexample.pdf))

### `MATH-280` — hom_localization_finitely_presented (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER commute localization S^{-1}(-) with Hom_A(M, N) unless M is finitely presented (finitely generated alone is insufficient).
- **WHEN:** Passing Hom_A(M, N) to stalks or localizations S^{-1}Hom_A(M, N) -> Hom_{S^{-1}A}(S^{-1}M, S^{-1}N)
- **WHY:** Maps between localized modules may require inverting infinitely many denominators from S simultaneously, which cannot be cleared by a single common denominator unless M admits a finite presentation (finite generators and finite relations).
- **PROOF:** For A = Z, S = Z \ {0} (so S^{-1}A = Q), M = Q, and N = Z, every Z-homomorphism Q -> Z vanishes (since n*f(q/n) = f(q) forces f(q) divisible by all n), giving S^{-1}Hom_Z(Q, Z) = 0, whereas Hom_Q(S^{-1}Q, S^{-1}Z) = Hom_Q(Q, Q) isomorphic to Q != 0 (Vakil, Example 1.6.10). ([source](https://math.stackexchange.com/questions/4950771/hom-doesnt-always-commute-with-localization-counterexample))

### `MATH-281` — mccoy_theorem_noncommutative (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply McCoy's polynomial zero-divisor theorem (f(x)g(x) = 0 => rf(x) = 0 for nonzero scalar r) to non-commutative polynomial rings R[x].
- **WHEN:** Deducing scalar annihilators or zero-divisor structure of polynomial factors in R[x] over non-commutative rings
- **WHY:** The inductive coefficient-cancellation proof of McCoy's theorem relies on commutativity to commute leading annihilators past lower coefficients; matrix rings violate this and split into right-McCoy, left-McCoy, and non-McCoy classes.
- **PROOF:** Neal McCoy (1942) proved that over a commutative ring R, f(x)g(x) = 0 with g(x) != 0 implies rf(x) = 0 for some 0 != r in R, but this fails over non-commutative rings such as 2x2 matrix rings M_2(k), where non-commuting nilpotent/idempotent matrix coefficients annihilate products without any nonzero constant scalar annihilating all coefficients of f(x). ([source](https://mathdept.byu.edu/~pace/McCoyPlacement_web.pdf))

### `MATH-285` — weak_topologies_convergence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT extract a weak-* convergent subsequence from a bounded sequence in X^* via Banach-Alaoglu unless X is separable (or satisfies sequential criteria)
- **WHEN:** Applying Banach-Alaoglu compactness to pass to a sequential limit in the dual of a non-separable Banach space such as (\ell^\infty)^*
- **WHY:** Banach-Alaoglu guarantees topological compactness via nets and open covers, not metrizability of the weak-* topology on B_{X^*}; when X is non-separable, B_{X^*} need not be weak-* sequentially compact and sequences can lack any weak-* convergent subsequence.
- **PROOF:** Because \ell^\infty is non-separable, the closed unit ball of (\ell^\infty)^* is weak-* compact by Banach-Alaoglu yet fails to be weak-* sequentially compact, allowing bounded sequences of functionals in (\ell^\infty)^* to have no weak-* convergent subsequence (MathOverflow Banach-Alaoglu sequential compactness counterexamples). ([source](https://mathoverflow.net/questions/tagged/banach-spaces?tab=Newest))

### `MATH-286` — hahn_banach_duality (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume a norm-preserving Hahn-Banach extension of a bounded linear functional is unique unless the dual space X^* is strictly convex
- **WHEN:** Defining canonical subgradients, adjoint extensions, or unique dual representatives from a subspace Y \subset X to a general Banach space X
- **WHY:** When the unit sphere of X^* contains flat faces (fails strict convexity), distinct norm-preserving supporting hyperplanes can coincide on Y while diverging off Y, forming a nontrivial convex set of valid Hahn-Banach extensions.
- **PROOF:** The Taylor-Foguel theorem proves that every continuous linear functional on every subspace of X has a unique norm-preserving extension to X if and only if X^* is strictly convex; explicit non-unique extensions arise whenever X^* lacks strict convexity (unlike L^p for 1 < p < \infty). ([source](https://scispace.com/pdf/uniqueness-of-hahn-banach-extensions-and-unique-best-1udkm1lyqr.pdf))

### `MATH-288` — numerical_linear_algebra_conditioning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume the Moore-Penrose pseudoinverse map A -> A^\dagger is continuous under norm perturbations A_n -> A
- **WHEN:** Taking limits of pseudoinverse solutions A_n^\dagger b or analyzing stability of rank-deficient least-squares problems without a constant-rank guarantee
- **WHY:** The map A -> A^\dagger is continuous only when restricted to matrices of fixed rank k; if an arbitrarily small perturbation \varepsilon lifts a zero singular value to \varepsilon > 0 (increasing rank), the pseudoinverse gains a 1/\varepsilon term and blows up discontinuously.
- **PROOF:** Perturbing A = diag(1, 0) to A_\varepsilon = diag(1, \varepsilon) satisfies A_\varepsilon -> A as \varepsilon -> 0, yet A_\varepsilon^\dagger = diag(1, 1/\varepsilon) diverges instead of converging to A^\dagger = diag(1, 0), showing continuity requires constant rank (MathOverflow discontinuity of Moore-Penrose pseudoinverse). ([source](https://mathoverflow.net/questions/457128/continuity-of-moore-penrose-generalized-inversion))

### `MATH-290` — unbounded_operators_domains (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT attempt to define an unbounded symmetric (or self-adjoint) operator on the entire Hilbert space D(T) = H
- **WHEN:** Specifying differential, momentum, or unbounded self-adjoint operators on Hilbert spaces without restricting them to a proper dense subspace
- **WHY:** By the Hellinger-Toeplitz theorem (a direct consequence of the Closed Graph Theorem), any symmetric linear operator defined on all of a Hilbert space H automatically has a closed graph and is bounded, rendering an everywhere-defined unbounded symmetric operator mathematically impossible.
- **PROOF:** Terence Tao's exposition of the spectral theorem for unbounded symmetric operators proves via the Closed Graph Theorem that any everywhere-defined symmetric operator on a Hilbert space is automatically bounded (Hellinger-Toeplitz theorem), making a proper dense domain D(T) \subsetneq H mandatory for unbounded observables. ([source](https://terrytao.wordpress.com/2011/12/20/the-spectral-theorem-and-its-converses-for-unbounded-symmetric-operators/))

### `MATH-293` — stochastic_calculus (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a driftless Itô diffusion or continuous local martingale is a true martingale without verifying Class DL or an integrable supremum.
- **WHEN:** Proving martingality of a continuous process by showing its dt drift term vanishes under Itô's lemma.
- **WHY:** Zero drift only proves local martingality. By Fatou's lemma on stopped martingales, a nonnegative local martingale is a supermartingale whose expectation strictly leaks away along rare paths approaching a singularity or infinity.
- **PROOF:** In MathOverflow #380564 (Mateusz Kwaśnicki), for 3D Brownian motion B_t and x ∈ R^3\{0}, Y_t = 1/|B_t + x| is well-defined a.s. and driftless by Itô's formula (Δ(1/|y|)=0), yet E[Y_t] -> 0 as t -> ∞ by dominated convergence, so E[Y_t] < Y_0. ([source](https://mathoverflow.net/questions/380564/local-martingale-but-not-martingale))

### `MATH-296` — stochastic_integration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER set E[∫_0^T H_s dW_s] = 0 from pathwise square-integrability ∫_0^T H_s^2 ds < ∞ a.s. without verifying finite expected energy E[∫_0^T H_s^2 ds] < ∞.
- **WHEN:** Computing expectations of Itô stochastic integrals for progressively measurable integrands H_s.
- **WHY:** Pathwise finite quadratic variation only yields a localizing sequence on which stopped integrals are L^2-martingales; without E[∫_0^T H_s^2 ds] < ∞ or BDG L^1 control, the unfenced stochastic integral can be a strict local martingale.
- **PROOF:** Clinical Biostats Tutorial 121 proves that ∫_0^T H_s^2 ds < ∞ a.s. only localizes ∫ H dB via τ_n = inf{t : ∫_0^t H_s^2 ds >= n}; taking H_s = -B_s/|B_s|^3 in R^3 gives ∫_0^t H_s·dB_s = 1/|B_t| - 1/|B_0| with nonzero negative expectation. ([source](https://www.clinicalbiostats.com/tutorials/graduate-mathematics-stochastic-calculus/when-a-local-stochastic-integral-is-a-true-martingale/))

### `MATH-297` — change_of_measure (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER use a Doléans-Dade stochastic exponential Z_t = E(M)_t as a Girsanov density dQ/dP without proving E[Z_T] = 1 via Novikov, Kazamaki, or Föllmer measure.
- **WHEN:** Applying Girsanov's theorem with unbounded or state-dependent drifts to construct an equivalent probability measure Q.
- **WHY:** Every nonnegative continuous stochastic exponential is automatically a local martingale and hence a supermartingale with E[Z_T] <= 1; if Novikov and Kazamaki fail, Z can be a strict local martingale with E[Z_T] < 1, yielding a defective sub-probability measure.
- **PROOF:** arXiv:1111.5583 ('A new proof for the conditions of Novikov and Kazamaki') establishes via Föllmer's measure that a nonnegative stochastic exponential Z_t is a true martingale iff E[Z_T] = 1, giving Novikov (E[exp(½<M>_T)] < ∞) and Kazamaki (UI of exp(½M_t)) as sharp sufficient checks. ([source](https://arxiv.org/abs/1111.5583))

### `MATH-298` — stochastic_calculus (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a continuous local martingale lacking E[sup_{s<=t} |M_s|] < ∞ can still be a true martingale if even L^alpha integrability (0 < alpha < 1) of its supremum fails.
- **WHEN:** Checking martingality of stochastic integrals or SDE flows via fractional moments of the running supremum.
- **WHY:** The Elworthy-Li-Yor W^{1,1} criterion E[F(sup_{s<=t} M_s)] < ∞ iff ∫_ε^∞ F'(y)/y dy < ∞ forces any continuous local martingale whose running maximum lacks L^alpha moments for some alpha ∈ (0,1) to lose mass and be strictly local.
- **PROOF:** Xue-Mei Li (2017, arXiv:1609.00935v2, 'Strict Local Martingales: Examples', citing Elworthy-Li-Yor 1999 Prop. 2.3) proves that a continuous local martingale is a strict local martingale if sup_{s<=t} M_s ∉ L^alpha for some alpha ∈ (0,1), yielding non-Bessel strict local martingales. ([source](https://arxiv.org/html/1609.00935v2))

### `MATH-299` — martingale_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT apply Doob's Optional Stopping Theorem from uniform integrability of {X_n} and P(N < ∞) = 1 without verifying uniform integrability of the stopped process {X_{n ∧ N}}.
- **WHEN:** Stopping a uniformly integrable sequence or martingale at an unbounded almost-surely finite stopping time N.
- **WHY:** Uniform integrability of unstopped {X_n} does not prevent N from harvesting arbitrarily large tail realizations whose slow probability decay makes X_N non-integrable, destroying uniform integrability of {X_{n ∧ N}} and invalidating Optional Stopping.
- **PROOF:** Math.SE #1732198 ('Counterexample for uniform integrability of a stopped process'): let X_n be i.i.d. Exp(1) (uniformly integrable), Y >= 0 independent with E[Y] = ∞, and N = inf{n : X_n >= Y}; by Borel-Cantelli P(N < ∞) = 1, yet X_N >= Y forces E[X_N] >= E[Y] = ∞. ([source](https://math.stackexchange.com/questions/1732198/counterexample-for-uniform-integrability-of-a-stopped-process))

### `MATH-301` — measure_theoretic_probability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a regular conditional probability P(A|C)(ω) equals 1_A(ω) almost surely when A ∉ C or when the conditioning σ-algebra C is not countably generated.
- **WHEN:** Evaluating Markov kernels / regular conditional distributions pointwise on general measurable spaces.
- **WHY:** The Radon-Nikodym identity ∫_C 1_A dP = ∫_C P(A|C) dP for C ∈ C forces P(A|C) = 1_A a.s. only when A ∈ C; outside C or without countable generation, regular conditional probabilities can be improper even on sets of full measure.
- **PROOF:** Seidenfeld, Schervish & Kadane (2001, Ann. Probab. 29(4):1612–1624, 'Improper regular conditional distributions', analyzed in MathOverflow #508585) prove that improperness P(A|C)(ω) ≠ 1 for ω ∈ A can hold on non-null sets and even P-almost everywhere. ([source](https://mathoverflow.net/questions/508585/improperness-of-regular-conditional-probabilities))

### `MATH-302` — zero_one_laws (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER invoke Kolmogorov's zero-one law for sequences of random variables that are merely pairwise independent rather than mutually independent.
- **WHEN:** Applying Kolmogorov's 0-1 law to tail events of sequences constructed with pairwise-independent hashing or algebraic shifts.
- **WHY:** Unlike the second Borel-Cantelli lemma (which survives under pairwise independence or Petrov's P(A_n ∩ A_k) <= c P(A_n)P(A_k) bound), Kolmogorov's 0-1 law depends critically on full mutual independence across arbitrary finite tail blocks.
- **PROOF:** MathOverflow #65712 constructs pairwise independent sequences over Z/nZ by starting with independent X_0, X_2, X_4,... and setting X_{2i-1} = X_{2i} + X_0, forcing tail events to have probability 1/n ∈ (0,1), violating Kolmogorov's 0-1 law. ([source](https://mathoverflow.net/questions/65712/to-what-extent-can-the-following-zero-one-laws-be-relaxed))

### `MATH-303` — stochastic_processes (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT equate two continuous-time processes pathwise (indistinguishability) from fixed-t a.s. equality (modification) without right- or left-continuity.
- **WHEN:** Deduction of pathwise sample-function equality P(∀t, X_t = Y_t) = 1 from marginal equality P(X_t = Y_t) = 1 for all t.
- **WHY:** Each t can carry a distinct P-null disagreement set N_t, and an uncountable union ∪_{t >= 0} N_t can have positive or full probability (or even be non-measurable) unless sample-path continuity reduces agreement to a countable dense set.
- **PROOF:** Math.SE #972211 ('About modifications of right-continuous stochastic processes') and #1613202 show that modification allows t-dependent null sets whose uncountable union over t ∈ I need not be null, whereas right-continuity (or left-continuity) restricts comparison to countable rationals to force indistinguishability. ([source](https://math.stackexchange.com/questions/972211/about-modifications-of-right-continuous-stochastic-processes))

### `MATH-304` — measure_theoretic_probability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume an arbitrary probability space (X, Σ, m) is a measurable pushforward of Lebesgue measure on [0,1] without standard Borel hypotheses.
- **WHEN:** Constructing couplings, Skorokhod representations, or measurable parameterizations on general uncountable probability spaces.
- **WHY:** Any measurable map from [0,1] can hit at most continuum-many points 2^{ℵ_0}; on spaces with larger cardinality where small subsets carry zero measure, the entire image of [0,1] is an m-null set, breaking pushforward equivalence.
- **PROOF:** MathOverflow #282744 constructs X of cardinality > 2^{ℵ_0} with σ-algebra Σ of sets of cardinality <= 2^{ℵ_0} and their complements, and m(E)=0 iff |E| <= 2^{ℵ_0}; every f:[0,1]->X has image A = f([0,1]) with |A| <= 2^{ℵ_0}, so m(A) = 0 ≠ 1 = μ(f^{-1}(A)). ([source](https://mathoverflow.net/questions/282744/is-every-probability-measure-a-pushforward-of-lebesgue-measure))

### `MATH-306` — causal_inference (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER decide whether to pool or stratify contingency tables by statistical association alone without specifying the causal direction of the stratifying variable.
- **WHEN:** When evaluating subgroup versus aggregate rates in observational data or observational A/B breakdowns.
- **WHY:** Joint probability tables do not distinguish confounders from mediators or colliders; conditioning blindly can either eliminate confounding or invert the true causal effect.
- **PROOF:** Bickel, Hammel, & O'Connell (1975, Science 187(4175): 398-404) showed Fall 1973 UC Berkeley graduate admissions appeared biased against women in aggregate yet favored women or showed no bias within most departments (Simpson's paradox); Pearl (2000) proved via the Back-Door Criterion that identical contingency tables require opposite conditioning choices depending on whether the third variable is a confounder or mediator. ([source](https://pubmed.ncbi.nlm.nih.gov/17835295/))

### `MATH-310` — post_selection_inference (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER apply unconditional Wald or Gaussian confidence intervals to coefficients surviving Lasso or forward stepwise selection without conditioning on the selection event.
- **WHEN:** When computing p-values or confidence intervals after sparse l1-penalized regression or greedy model selection.
- **WHY:** Conditional on being selected, the distribution of a coefficient estimate is a truncated Gaussian rather than normal, causing naive intervals to fail nominal coverage severely.
- **PROOF:** Lee, Sun, Sun, & Taylor (2016, The Annals of Statistics 44(3)) and Taylor & Tibshirani (2015, PNAS 112(25)) proved that exact post-selection inference for the Lasso requires conditioning the Gaussian response on the affine polyhedral selection set {y : M y <= b} defining the chosen active model. ([source](https://projecteuclid.org/journals/annals-of-statistics/volume-44/issue-3/Exact-post-selection-inference-with-application-to-the-lasso/10.1214/15-AOS1371.full))

### `MATH-313` — multiple_testing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER apply the standard Benjamini-Hochberg step-up threshold under arbitrary or negative test correlation without verifying PRDS or applying the harmonic correction.
- **WHEN:** When controlling False Discovery Rate across correlated hypotheses such as pairwise contrasts or genomic/neural features.
- **WHY:** Arbitrary or negative dependencies among test statistics break the supermartingale/PRDS monotonicity needed by standard BH, allowing the realized false discovery proportion to exceed alpha.
- **PROOF:** Benjamini & Yekutieli (2001, The Annals of Statistics 29(4): 1165-1188) proved that Benjamini-Hochberg controls FDR under Positive Regression Dependency on each true null (PRDS), whereas arbitrary dependency structures can violate FDR control unless thresholds are deflated by the harmonic series sum_{i=1}^m (1/i). ([source](https://projecteuclid.org/journals/annals-of-statistics/volume-29/issue-4/The-control-of-the-false-discovery-rate-in-multiple-testing/10.1214/aos/1013699998.full))

### `MATH-315` — kkt_constraint_qualifications (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT assume KKT stationarity is necessary for optimality in smooth convex programs when Slater's condition fails, even if the duality gap is zero.
- **WHEN:** Proving necessary optimality conditions or extracting Lagrange multipliers for convex inequality constraints with no strictly feasible point.
- **WHY:** Even with an affine objective, convex quadratic constraint, and zero duality gap (p* = d* = 0), the dual supremum may only be approached as lambda -> +infinity and never attained by any finite multiplier, making KKT stationarity nabla f_0(x*) + lambda nabla g_1(x*) = 0 unsolvable.
- **PROOF:** Convex program min x s.t. x^2 <= 0 has unique minimizer x* = 0 with p* = d* = 0, dual g(lambda) = -1/(4*lambda) for lambda > 0, and KKT stationarity yields 1 + lambda*(0) = 1 != 0, proving no finite multiplier exists (TTIC optimization notes). ([source](https://zhiyuanli.ttic.edu/convex-optimization-site/slides/lecture05_slides.pdf))

### `MATH-316` — convex_duality_slater (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER assert strong duality (p* = d*) solely from convexity of the objective, constraints, and non-empty primal-dual feasibility without verifying Slater's CQ.
- **WHEN:** Formulating Lagrangian duals or certifying optimality bounds in nonlinear convex programs where inequality constraints cannot hold strictly.
- **WHY:** When all feasible points lie on the boundary g(x) = 0, taking the Lagrangian infimum over the open domain can decouple the active boundary constraint from the objective, collapsing the dual optimal value strictly below the primal optimum.
- **PROOF:** Boyd & Vandenberghe style convex problem min e^{-x} s.t. x^2/y <= 0 on domain y > 0: feasibility forces x = 0 so p* = 1, while inf_{y>0}(e^{-x} + lambda x^2/y) = 0 for all lambda >= 0 gives d* = 0 and a strict duality gap p* - d* = 1. ([source](https://math.stackexchange.com/questions/4188964/problem-5-21-in-boyds-convex-optimization-about-strong-duality-failing))

### `MATH-317` — semidefinite_programming_duality (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT extrapolate linear programming strong duality to semidefinite programs (SDPs); primal and dual feasibility do not guarantee zero duality gap without strict feasibility.
- **WHEN:** Applying Lagrangian duality or primal-dual optimality assumptions to semidefinite programs with boundary-degenerate PSD cone constraints.
- **WHY:** Unlike polyhedral cones in linear programming, the positive semidefinite cone is non-polyhedral and can yield non-closed images under linear maps, so failing Slater's condition permits a strict positive duality gap unless facial reduction or Ramana's extended dual is used.
- **PROOF:** M. V. Ramana's 3x3 SDP counterexample (min X_11 s.t. X_22 = 0, 2X_13 + X_23 = 1, X >= 0) fails dual strict feasibility via the 2x2 block [[-y_2, -y_1],[-y_1, 0]] >= 0 forcing y_1 = 0 (d* = 0), producing a positive duality gap p* - d* = 1 > 0. ([source](https://arxiv.org/pdf/2205.13596))

### `MATH-318` — kkt_constraint_qualifications (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER treat Mangasarian-Fromovitz CQ (MFCQ) as merely a sufficient regularity technicality when bounded KKT multipliers or dual stability are required.
- **WHEN:** Proving sensitivity bounds, penalty convergence, or SQP stability from KKT multiplier sets in nonconvex nonlinear programming.
- **WHY:** By Gauvin's 1977 theorem, MFCQ is both necessary and sufficient for the KKT multiplier set Lambda(x*) to be nonempty and bounded; whenever MFCQ fails, even if weaker CQs hold, valid multipliers can form an unbounded ray and destroy dual stability.
- **PROOF:** Jacques Gauvin (1977), 'A necessary and sufficient regularity condition to have bounded multipliers in nonconvex programming' (UW-Madison): proves the KKT multiplier set Lambda(x*) is nonempty and compact if and only if MFCQ holds at local minimizer x*. ([source](https://pages.cs.wisc.edu/~solodov/mvs10eORMS-CQs.pdf))

### `MATH-319` — second_order_optimality (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT require the Hessian of the Lagrangian z^T nabla^2_xx L(x*, lambda) z >= 0 on the critical cone to hold for every valid KKT multiplier when only MFCQ holds.
- **WHEN:** Verifying strong second-order necessary conditions in nonlinear programs where active constraint gradients are linearly dependent (LICQ fails).
- **WHY:** Under MFCQ without LICQ (or Constant Rank CQ), the KKT multiplier set is a non-singleton polyhedron; different valid multipliers weight constraint curvatures differently, allowing specific multipliers to violate positive semidefiniteness on the critical cone at a true local minimizer.
- **PROOF:** Arutyunov's second-order pathology (analyzed in Unicamp optimization literature): constructs smooth constraints satisfying MFCQ (but violating LICQ) where the Lagrangian Hessian has a negative eigenvalue on the critical cone for specific valid multipliers in Lambda(x*). ([source](https://www.ime.unicamp.br/~andreani/papers/aes.pdf))

### `MATH-320` — generalized_convexity_kkt (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER conclude that KKT stationarity is sufficient for optimality when the objective is merely quasiconvex rather than convex or pseudoconvex.
- **WHEN:** Certifying global or local optimality from first-order KKT conditions in fractional, economic, or quasiconvex optimization problems.
- **WHY:** Quasiconvexity only guarantees convex sublevel sets, permitting flat terraces and horizontal inflection points where nabla f(x*) = 0 without local minimality; Arrow-Enthoven showed extra conditions like non-vanishing gradient or pseudoconvexity are required.
- **PROOF:** Counterexample f(x) = x^3 on R has convex sublevel sets {x : x <= alpha^{1/3}} (quasiconvex) and satisfies KKT stationarity f'(0) = 0, yet x* = 0 is a strictly increasing inflection point; Arrow & Enthoven (1961) and Mangasarian require nabla f(x*) != 0 or pseudoconvexity. ([source](https://www.cs.ubbcluj.ro/journal/studia-mathematica/archive/2008-2/amir-nou.pdf))

### `MATH-321` — nonsmooth_optimization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT use objective-decrease stopping rules or line-search descent assumptions with subgradient steps x_{k+1} = x_k - alpha_k g_k on nonsmooth convex functions.
- **WHEN:** Designing or proving convergence for first-order subgradient algorithms at nondifferentiable corners of convex objectives.
- **WHY:** At a nondifferentiable corner, a negative subgradient -g_k need not point in a descent direction for the actual function f over any finite step size, so objective values f(x_k) frequently increase and only Euclidean distance to x* decreases monotonically.
- **PROOF:** Stanford EE364b subgradient method notes: proves negative subgradients are not guaranteed descent directions at kinks, f(x_k) can increase on finite steps, and convergence requires tracking the running best value f_{best,k} = min_{0 <= i <= k} f(x_i). ([source](https://web.stanford.edu/class/ee364b/lectures/subgrad_method_notes.pdf))

### `MATH-324` — accelerated_first_order_methods (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER treat Nesterov's Accelerated Gradient (NAG) as a monotone descent method or terminate on an iteration where f(x_{k+1}) > f(x_k).
- **WHEN:** Analyzing or implementing momentum-accelerated O(1/k^2) convex optimization schemes governed by time-varying damping.
- **WHY:** In its continuous-time ODE limit X'' + (3/t)X' + nabla f(X) = 0, the decaying damping coefficient 3/t transitions the trajectory from overdamped to underdamped, causing momentum-driven overshooting and non-monotone objective oscillations around the minimizer.
- **PROOF:** Su, Boyd & Candès and O'Donoghue & Candès (arXiv): continuous-time ODE X'' + (3/t)X' + nabla f(X) = 0 shows NAG becomes underdamped as 3/t shrinks, producing characteristic objective overshoot and ripples unless adaptive restart is applied. ([source](https://arxiv.org/html/1503.01243v2))

### `MATH-325` — nonconvex_saddle_points (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT claim gradient descent avoids all saddle points almost surely; measure-zero escape theorems require the strict saddle property (lambda_min(nabla^2 f) < 0).
- **WHEN:** Proving almost-sure convergence to local minimizers for gradient descent on nonconvex landscapes with degenerate critical points.
- **WHY:** The stable-manifold proof relies on a strictly negative Hessian eigenvalue to repel iterates; at non-strict (monkey) saddles where both nabla f(0) = 0 and nabla^2 f(0) = 0, second-order linearization gives zero repulsion and standard escape guarantees break down.
- **PROOF:** Lee, Simchowitz, Jordan & Recht (2016/2019), 'Gradient Descent Converges to Minimizers' (arXiv:1602.04915): proves Lebesgue measure-zero stable manifolds only for strict saddles; monkey saddle f(x,y) = x^3 - 3xy^2 has nabla^2 f(0,0) = 0 and fails strict-saddle assumptions. ([source](https://arxiv.org/abs/1602.04915))

### `MATH-326` — subdifferential_calculus (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply the convex subdifferential sum rule partial(f + g)(x) = partial f(x) + partial g(x) without verifying Rockafellar's relative interior qualification condition.
- **WHEN:** Computing subgradients of sums of proper convex functions whose effective domains intersect only on their boundaries.
- **WHY:** When ri(dom f) intersect ri(dom g) = empty, one function can exhibit a vertical tangent slope with an empty subdifferential at the boundary while the sum is finite only at that singleton, producing strict inclusion empty = partial f + partial g strictly inside partial(f + g) = R.
- **PROOF:** Rockafellar convex analysis counterexample on R: f(x) = -sqrt(x) on [0, inf) (+inf on x<0) and g(x) = indicator of (-inf, 0]; at x=0, partial f(0) = empty so partial f(0) + partial g(0) = empty, whereas f+g = indicator_{0} has partial(f+g)(0) = R. ([source](https://math.stackexchange.com/questions/4433966/strict-inclusion-in-subdifferential-sum-rule-partialfx-partialgx-subs))

### `MATH-327` — minimax_nonsmooth_analysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT differentiate f(x) = max_{z in Z} phi(x, z) via nabla_x phi(x, z*) as a classical gradient unless the maximizer z* in Z_0(x) is proven to be a singleton.
- **WHEN:** Computing derivatives of dual functions, minimax value functions, or robust envelopes over compact maximization sets Z.
- **WHY:** Whenever Z_0(x) = argmax_z phi(x, z) contains multiple maximizers, Danskin's theorem yields only directional derivatives max_{z in Z_0(x)} r^T nabla_x phi(x,z) and a multi-valued subdifferential conv{nabla_x phi(x,z)}, creating a nondifferentiable kink.
- **PROOF:** Danskin's theorem counterexample f(x) = max_{z in {-1, 1}} (z*x) = |x|: at x = 0, argmax Z_0(0) = {-1, 1} is not a singleton, f has directional derivative |r| and subdifferential [-1, 1], and classical gradient nabla f(0) fails to exist (PMLR). ([source](http://proceedings.mlr.press/v119/deng20a/deng20a-supp.pdf))

### `MATH-332` — weak_vs_strong_extrema (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT conclude an extremal satisfying the Euler-Lagrange and Legendre weak-neighborhood tests is a strong (C^0) local minimum without checking the Weierstrass condition.
- **WHEN:** Certifying local optimality of variational extremals when competing curves may stay C^0-close while exhibiting large derivative spikes.
- **WHY:** An extremal can minimize J(y) over all curves close in C^1 norm (||y - y_bar||_{1,inf} < delta) while high-slope sawtooth perturbations with arbitrarily small C^0 amplitude ||y_n - y_bar||_inf -> 0 access negative integrand regions and make J(y_n) < J(y_bar).
- **PROOF:** EPFL / Giaquinta-Modica variational counterexample J(y) = int_0^1 ((y')^2 - (y')^4) dx with y(0)=y(1)=0: y_bar = 0 is a weak local minimum for ||y'||_inf < 1 (J >= 0), yet C^0-small sawtooth spikes with |y'| > 1 achieve J(y_n) < 0, failing strong local minimality. ([source](https://www.epfl.ch/labs/la/wp-content/uploads/2018/08/ic-32_lectures-9-16.pdf))

### `MATH-333` — variational_existence_relaxation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a bounded-below variational functional attains its infimum in L^1 or W^{1,p} when the derivative integrand is nonconvex.
- **WHEN:** Proving existence of classical minimizers via the direct method for double-well variational problems without convexification or relaxation.
- **WHY:** Nonconvexity in the derivative or control variable destroys sequential weak lower semicontinuity: minimizing sequences oscillate ever faster (like Rademacher functions) so the state converges uniformly to 0 while the derivative energy drops to 0, leaving no classical minimizer outside Young-measure relaxation.
- **PROOF:** Oskar Bolza counterexample J(f) = int_0^1 (y_f(w)^2 + (f(w)^2 - 1)^2) dw with y_f(w) = int_0^w f: Rademacher oscillations yield inf J = 0, but J(f) = 0 requires y_f = 0 (f = 0 a.e.) and |f| = 1 a.e., attained only by the Young measure (1/2)(delta_{-1} + delta_1). ([source](https://webspace.science.uu.nl/~balde101/lyoungm.pdf))

### `MATH-334` — infinite_dimensional_duality (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply finite-dimensional Farkas' lemma or Fenchel-Rockafellar strong duality in Banach spaces without checking closedness of linear images of cones or domains.
- **WHEN:** Proving theorems of the alternative, hyperplane separation, or Fenchel-Rockafellar duality in infinite-dimensional Hilbert or Banach spaces.
- **WHY:** Unlike finite dimensions where finitely generated cones are automatically closed, linear images of closed convex cones in l^2 or L^p can fail to be closed, leaving limit points b in cl(C) \ C that break strict separation and create duality gaps unless Attouch-Brezis closedness holds.
- **PROOF:** Infinite-dimensional l^2 Farkas/separation failure (HAL convex analysis notes): constructing a non-closed image cone C = A(K) in l^2 leaves boundary elements b in cl(C) \ C that cannot be separated from C with the sign properties required by Farkas' alternative. ([source](https://hal.science/hal-05548185/file/Version_Farkas.pdf))

### `MATH-335` — dynamical_systems (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume asymptotic series for stable and unstable manifolds of a periodic orbit intersect cleanly without homoclinic tangles
- **WHEN:** Proving long-term orbital stability or integrability in near-integrable Hamiltonian or n-body dynamical systems
- **WHY:** Transverse intersections of stable and unstable manifolds force infinitely many homoclinic crossings in a dense tangle, generating Smale horseshoe chaos and destroying naive stability predictions.
- **PROOF:** Henri Poincare's 1889 King Oscar II prize memoir claimed 3-body stability; Lars Edvard Phragmen caught the asymptotic manifold intersection error before Acta Mathematica release, forcing Poincare to pay over twice the prize to suppress the print run and rewrite the 1890 memoir discovering the homoclinic tangle. ([source](https://www.actamathematica.org/library/prize-competition/))

### `MATH-340` — asymptotic_analysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER sum a formal perturbation series to infinity or ignore exponentially small exp(-c/eps) terms across Stokes lines
- **WHEN:** Applying matched asymptotics, WKB, or regular/singular perturbation expansions in a small parameter eps -> 0
- **WHY:** Poincare asymptotic series typically diverge for every fixed eps != 0, and exponentially subdominant terms invisible to all algebraic orders abruptly activate across Stokes lines.
- **PROOF:** In singular perturbation PDEs and WKB problems, formal series sum a_n(x) eps^n diverge factorially for all eps != 0 (optimal truncation leaves O(exp(-c/eps)) remainder), and the Stokes phenomenon switches on subdominant exponential terms across Stokes rays. ([source](https://arxiv.org/html/2303.07866v2))

### `MATH-341` — elliptic_pdes (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume bounded minimizing sequences in a critical Sobolev space H^1 -> L^{2n/(n-2)} converge strongly or preserve positivity in the weak limit
- **WHEN:** Solving variational elliptic PDEs at the critical Sobolev exponent (such as Yamabe or Brezis-Nirenberg problems)
- **WHY:** The critical embedding H^1 -> L^{2n/(n-2)} is continuous but not compact; minimizing sequences can concentrate energy at a point into a bubble and fail to weakly attain the infimum.
- **PROOF:** Hidehiko Yamabe (1960) claimed constant scalar curvature metrics exist in every conformal class, but Neil Trudinger (1968) exposed a critical gap from non-compactness at Sobolev exponent 2n/(n-2); full resolution required Aubin (1976) and Schoen (1984) via the Positive Energy Theorem. ([source](https://www.math.mcgill.ca/gantumur/math580f12/Yamabe.pdf))

### `MATH-342` — nonlinear_pdes (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume smooth, arbitrarily small, compactly supported initial data guarantees global-in-time existence for nonlinear PDEs
- **WHEN:** Analyzing nonlinear reaction-diffusion, chemotaxis, or inviscid fluid PDEs without a priori global subcritical bounds
- **WHY:** Nonlinear self-amplification, characteristic crossing, or mass concentration can outpace diffusion or dispersion and form singularities in finite time even from arbitrarily small smooth data.
- **PROOF:** Fujita (1966) proved every nontrivial non-negative solution of u_t = Delta u + u^p blows up in finite time for 1 < p < 1 + 2/d regardless of smallness; 2D Keller-Segel blows up above critical mass 8pi, and Burgers u_t + u u_x = 0 forms gradient shocks whenever inf u_0'(x) < 0. ([source](https://arxiv.org/pdf/2610.06544))

### `MATH-343` — riemannian_geometry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply the Hopf-Rinow equivalences (minimizing geodesics, geodesic completeness, metric completeness) without finite dimensionality and metric completeness
- **WHEN:** Proving existence of shortest geodesics or global extendability of geodesics on Riemannian or infinite-dimensional Hilbert manifolds
- **WHY:** Removing even one point breaks finite-D completeness so geodesics terminate in finite time, while infinite-dimensional Hilbert manifolds lose local compactness and break all Hopf-Rinow implications.
- **PROOF:** Chris J. Atkin (Bull. LMS, 1975) proved metric completeness neither implies surjectivity of exp_p nor follows from geodesic completeness on Hilbert manifolds; V. Grossman constructed a simply connected complete Hilbert ellipsoid with point pairs lacking any minimizing geodesic. ([source](https://arxiv.org/pdf/math/0304256))

### `MATH-347` — differential_topology (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER invoke Sard's theorem (measure-zero critical values) for C^k maps f: R^m -> R^n unless k >= max(m - n + 1, 1)
- **WHEN:** Applying regular-value transversality or level-set manifold theorems to low-regularity C^1 maps
- **WHY:** When differentiability falls below m - n + 1, a C^1 map can stay non-constant along a connected arc of critical points, creating positive-measure critical values.
- **PROOF:** Hassler Whitney (Duke Math. J. 1, 1935) constructed a C^1 function f: R^2 -> R that is non-constant on a connected arc of critical points, directly demonstrating why Arthur Sard's 1942 theorem requires C^k with k >= m - n + 1. ([source](https://mathoverflow.net/questions/258141/a-counterexample-for-sards-theorem-in-c1-regularity))

### `MATH-348` — nonlinear_analysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply the Banach Inverse Function Theorem to C^infinity Frechet spaces when inverting the linearization loses derivatives
- **WHEN:** Solving nonlinear PDEs or geometric diffeomorphism problems via Newton iteration on smooth function spaces
- **WHY:** Frechet spaces lack a single contracting norm and fail the Open Mapping inverse bound; losing d derivatives at every Newton step collapses regularity to zero and diverges.
- **PROOF:** On C^infinity([-1,1]), maps P with DP(0) = I can lack any smooth local inverse near 0 when [DP(f)]^{-1} maps C^k -> C^{k-d} (loss of derivatives); solving requires Nash-Moser tame Frechet smoothing operators S_theta at every iteration step. ([source](https://mathoverflow.net/questions/135189/intuition-for-failure-of-implicit-function-theorem-on-frechet-manifolds))

### `MATH-349` — sobolev_spaces (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume functions in the critical Sobolev space W^{1,n}(Omega) are bounded or continuous for dimension n >= 2
- **WHEN:** Controlling L^infinity sup-norms of PDE solutions in dimension n >= 2 using only W^{1,n} gradient energy
- **WHY:** The critical exponent p = n sits on the exact boundary of Morrey's inequality; radial log-log singularities have L^n-integrable gradients yet diverge to infinity at a point.
- **PROOF:** For n >= 2 on B_1(0) subset R^n, u(x) = chi(x) log log(K + 1/|x|) belongs to W^{1,n}(B_1) because |nabla u|^n r^{n-1} ~ r^{-1} (log(1/r))^{-n} is integrable, yet u(x) -> +infinity as x -> 0 (only BMO and Trudinger-Moser exponential integrability hold). ([source](https://mathoverflow.net/questions/124028/what-goes-wrong-for-the-sobolev-embeddings-at-k-n-p))

### `MATH-350` — riemannian_geometry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER equate total Gaussian curvature to 2pi chi(M) on non-compact surfaces or apply Cohn-Vossen without completeness
- **WHEN:** Relating the curvature integral int_M K dA to Euler characteristic chi(M) on open, punctured, or incomplete 2-manifolds
- **WHY:** Asymptotic ends and incomplete boundary punctures leak curvature mass to infinity, making int_M K dA strictly less than 2pi chi(M) or violating Cohn-Vossen's upper bound entirely.
- **PROOF:** Stefan Cohn-Vossen proved complete non-compact surfaces with K >= 0 satisfy only int_M K dA <= 2pi chi(M); rotationally symmetric metrics ds^2 = dr^2 + m(r)^2 dtheta^2 on R^2 achieve strict inequality < 2pi, while dropping completeness breaks even the upper bound. ([source](https://mathoverflow.net/questions/363964/gauss-bonnet-theorem-on-noncompact-surface-without-boundary))

### `MATH-352` — sobolev_spaces (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT apply the Sobolev trace theorem or integration by parts on irregular domains without verifying Lipschitz/segment regularity or compact support
- **WHEN:** Restricting W^{1,p}(Omega) functions to boundary values or invoking Stokes' theorem on irregular or non-compact manifolds
- **WHY:** Inward cusps and rooms-and-hallways geometries destroy local cone/Lipschitz conditions so boundary traces fail to be bounded, while non-compact Stokes' theorem leaks non-zero boundary terms at infinity.
- **PROOF:** MathOverflow analyses of Sobolev trace counterexamples show that domains violating the local Lipschitz or segment condition (inward-pointing cusps or rooms-and-hallways) fail W^{1,p}(Omega) -> L^p(partial Omega) boundedness, and Stokes' theorem fails without compact support or decay on non-compact manifolds. ([source](https://mathoverflow.net/questions/507394/necessary-and-sufficient-conditions-for-sobolev-trace-operator))

### `MATH-353` — graph_coloring (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER flip two intersecting Kempe chains independently around a degree-5 vertex to free a color in 4-coloring arguments
- **WHEN:** Proving planar graph 4-colorability or chromatic bounds via alternating two-color chain recolorings around degree-5 vertices
- **WHY:** While Kempe chains remain valid for a single swap (which suffices for the Five Color Theorem), two chains sharing colors around a degree-5 vertex can cross or merge so that recoloring the first chain breaks the disjointness or boundary preconditions of the second, creating monochromatic adjacent vertices.
- **PROOF:** Alfred Kempe's 1879 Four Color Theorem proof relied on simultaneous Red-Green and Red-Yellow chain swaps around a degree-5 vertex with repeated Blue neighbors; Percy John Heawood (1890) constructed explicit counterexample graphs showing the chains interfere and invalidate the second swap. ([source](https://arxiv.org/html/0911.1587v3))

### `MATH-354` — combinatorial_optimization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT extrapolate polynomial-time solvability or matroid closure from 2-matroid intersection to 3-matroid intersection
- **WHEN:** Formulating multi-constraint combinatorial optimization problems as intersections of multiple matroid constraints
- **WHY:** Matroids are not closed under intersection; while two-matroid augmenting-path algorithms remain tractable in P, adding a third matroid constraint immediately crosses an NP-completeness phase transition capable of encoding Hamiltonian cycle.
- **PROOF:** TU Berlin combinatorial optimization notes establish that while 2-matroid intersection M1 cap M2 is polynomial-time solvable (though not itself a matroid), 3-matroid intersection M1 cap M2 cap M3 is NP-complete via reductions from Hamiltonian cycle and 3-dimensional matching. ([source](https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/Schrijver-41:MatIntersection.pdf))

### `MATH-355` — combinatorial_optimization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume a greedoid supports greedy optimality for all linear weight functions just because it generalizes matroids
- **WHEN:** Replacing matroid axioms with greedoid axioms in proofs of greedy algorithm optimality over ordered selections
- **WHY:** Dropping subset-closedness prevents arbitrary weight functions from guiding local greedy steps to global optima unless extra structural axioms (such as the interval or strong exchange property) constrain how weights interact with feasible prefixes.
- **PROOF:** Korte and Lovasz's greedoid framework relaxes the downward-closed hereditary property of matroids, and greedoid theory shows that arbitrary linear objective optimality fails outside restricted subclasses such as interval greedoids or antimatroids satisfying strong exchange conditions. ([source](https://arxiv.org/pdf/2411.15363))

### `MATH-357` — hamiltonian_graph_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume 3-connectivity, planarity, and 3-regularity together guarantee a Hamiltonian cycle in graph coloring reductions
- **WHEN:** Reducing planar cubic graph coloring or spanning problems via an assumed Hamiltonian cycle existence lemma
- **WHY:** Combining 3-connectedness, planarity, and cubic regularity still permits asymmetric triangular gadgets (Tutte fragments) that force any cycle traversing all vertices to leave at least one edge-exit parity impossible to close globally.
- **PROOF:** P. G. Tait (1880) conjectured every 3-connected planar cubic graph is Hamiltonian as an attempted route to the Four Color Theorem, until W. T. Tutte (1946) constructed the 46-vertex non-Hamiltonian planar 3-connected cubic Tutte graph from Tutte fragments. ([source](https://arxiv.org/html/2510.08310v1))

### `MATH-360` — infinite_combinatorics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply Hall's Marriage Theorem to an infinite bipartite graph using only the finite-subset Hall condition without enforcing local finiteness
- **WHEN:** Extending finite matching or transversal theorems to infinite bipartite graphs via finite-subset conditions
- **WHY:** Without local finiteness (finite degree for every vertex in X) to enable compactness/Tychonoff/Rado selection arguments, an infinite-degree vertex can satisfy every finite neighborhood inequality while exhausting a mandatory unique neighbor in any global assignment.
- **PROOF:** In the countable bipartite graph X = {0,1,2,...}, Y = {1,2,3,...} with 0 adjacent to all of Y and each i >= 1 adjacent only to i in Y, every finite subset S of X satisfies |N(S)| >= |S|, yet no matching covers X because matching 0 steals a unique neighbor needed by some i >= 1. ([source](https://mat.unb.br/ayala/TeoremaHallGraphs.pdf))

### `MATH-361` — infinite_combinatorics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume Menger's naive cardinality minimax duality (min separator size = max disjoint paths) holds unchanged on infinite graphs
- **WHEN:** Transferring finite network-flow or path-separator minimax theorems to infinite graphs or digraphs
- **WHY:** Infinite cardinalities collapse distinct path-packing capacities and topological end accumulations, so finite min-cut/max-flow cardinality equality fails unless reformulated via a transversal of an explicit separation structure.
- **PROOF:** Ron Aharoni and Eli Berger (Inventiones Mathematicae, 2009) resolved the infinite Menger problem by replacing naive cardinality duality—which breaks under infinite topological limits and path accumulation—with a structural disjoint-paths plus separator-transversal formulation. ([source](https://mathoverflow.net/questions/417812/common-well-known-results-with-natural-and-or-useful-reformulations))

### `MATH-362` — probabilistic_method (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER conflate a non-constructive Lovasz Local Lemma existence proof with an efficient or explicit construction algorithm
- **WHEN:** Claiming algorithmic constructibility or polynomial-time witnessing directly from an existential probabilistic bound
- **WHY:** An exponentially small positive probability guarantees existence in the sample space while giving rejection sampling exponential runtime; constructive realization demands a separate algorithmic argument (such as resampling or entropy compression) satisfying stronger or explicit variable-dependency conditions.
- **PROOF:** Classical probabilistic method and Lovasz Local Lemma proofs establish Pr[avoid all bad events] > 0 without producing an instance; turning LLL constructive required Robin A. Moser and Gabor Tardos (2010) to prove expected polynomial-time termination of local resampling via witness trees and entropy compression. ([source](https://arxiv.org/abs/0903.0544))

### `MATH-363` — random_structures (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER equate the naive first-moment expectation threshold p_E with the actual sharp threshold p_c of an increasing random property
- **WHEN:** Estimating random-graph or hypergraph phase transitions solely from the probability where expected substructure count hits 1
- **WHY:** Clustering and overlapping dependencies among witness structures delay the true threshold beyond the naive expectation threshold by up to a logarithmic factor, causing first-moment heuristics to systematically underestimate p_c.
- **PROOF:** The Kahn-Kalai Conjecture (2006), proved as the Park-Pham Theorem (2022/2024), establishes that the threshold p_c for an increasing subset family can exceed its expectation threshold p_E by up to a logarithmic factor in the maximum generator size l. ([source](https://ieee-focs.org/FOCS-2022-Papers/pdfs/FOCS2022-4Bu7jGV9xIcveUWYj3oWoi/551900a636/551900a636.pdf))

### `MATH-364` — polyhedral_combinatorics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER accept local angular sign-change counting on a deformed polyhedral graph without verifying global spherical circuit lemmas
- **WHEN:** Combining Euler-characteristic sign-change upper bounds with spherical or planar angle-deformation arguments
- **WHY:** Tracking only local sign flips (+/-/0) around individual vertices can overlook subtle edge-case configurations in the spherical projection of the edge graph, invalidating the upper bound on sign variations unless the global circuit geometry is rigorously established.
- **PROOF:** Augustin-Louis Cauchy's 1813 global rigidity proof for convex polyhedra contained a genuine gap later identified by Ernst Steinitz in Cauchy's angular sign-change lemma across spherical projections of vertex circuits, requiring modern topological and algebraic patching. ([source](https://tangente-mag.com/en/articles/the-rigidity-theorem))

### `MATH-365` — algebraic_geometry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER infer that a regular scheme remains regular or reduced after base change along an arbitrary field or finite ring extension.
- **WHEN:** When working over imperfect fields of characteristic p > 0 or base-changing arithmetic schemes along ramified or inseparable extensions.
- **WHY:** Regularity is a local ring property rather than a geometric property stable under base change: inseparable extensions introduce nilpotents via repeated roots, and ramified base changes create singular crossings on arithmetic surfaces.
- **PROOF:** MathOverflow #258919 (and imperfect-field base-change counterexamples): for X_0 = Spec Z[sqrt(2)] -> Spec Z (regular, flat, projective), base change to S' = Spec Z[sqrt(2)] yields Spec Z[sqrt(2)][X]/(X^2 - 2), which is singular in characteristic 2; similarly, regular Spec F_p(t)[x]/(x^p - t) becomes non-reduced Spec F_p(t^{1/p})[x]/(x - t^{1/p})^p upon inseparable extension. ([source](https://mathoverflow.net/questions/258919/regularity-of-schemes-under-base-change))

### `MATH-366` — homological_algebra (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER conclude a module M over a Noetherian ring A is flat solely from Tor_1^A(M, k(p)) = 0 for all residue fields k(p) without checking higher Tor or finite generation.
- **WHEN:** When testing flatness of an infinitely generated module over a Noetherian ring via local residue-field Tor vanishing.
- **WHY:** While Tor_1(M, k) = 0 implies flatness for finitely generated modules over local Noetherian rings, an infinitely generated module can have vanishing Tor_1 against every residue field while retaining non-zero Tor_2, violating exactness of - \\otimes_A M.
- **PROOF:** MathOverflow #20413: take A = k[x,y] and M = k[a,b] where x acts as d/da and y as d/db (a D-module supported at the origin). For all primes p != (x,y), Tor_i^A(M, k(p)) = 0; at (x,y), Tor_i^A(M, k) computes the de Rham cohomology of A^2, giving Tor_1^A(M, k) = 0 while Tor_2^A(M, k) = k != 0, so M is not flat. ([source](https://mathoverflow.net/questions/20413/flatness-of-modules-via-tor))

### `MATH-367` — algebraic_geometry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER deduce that a morphism of finite type between locally Noetherian schemes is flat merely because all fibers have constant dimension.
- **WHEN:** When checking flatness of a morphism between varieties or locally Noetherian schemes using fiber-dimension counts alone.
- **WHY:** Flatness requires local algebraic regularity across the total space and base (such as regular target and Cohen-Macaulay source); without those hypotheses, embedded points or singular targets let fiber dimensions stay constant while Tor_1 or Hilbert polynomials jump.
- **PROOF:** Uni-Dusseldorf flatness notes (flatness_tag.pdf): constant fiber dimension does not imply flatness when source Cohen-Macaulayness or target regularity fails, e.g., projecting the union of a plane and a transversal line or pinch-point/cusp degenerations where fiber dimension stays constant while embedded components or Tor_1 obstructions break flatness. ([source](https://www.math.uni-duesseldorf.de/~zock/flatness_tag.pdf))

### `MATH-368` — scheme_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume the pushforward f_* F of a quasi-coherent sheaf is quasi-coherent unless f is both quasi-compact and quasi-separated.
- **WHEN:** When pushing forward quasi-coherent sheaves along morphisms of arbitrary (especially non-Noetherian) schemes.
- **WHY:** Without quasi-compactness, sections over D(a) form an infinite product of localizations strictly larger than the localization of the product; without quasi-separatedness, infinite open intersections create spurious glued sections outside the localized module.
- **PROOF:** Stacks Project Tag 078C (Lemma 110.30.1): (1) for f: \\coprod_{n\\in N} Spec Z -> Spec Z (separated, non-qc), (1, 1/2, 1/4, ...) lies in \\prod Z_2 = f_* O_X(D(2)) but not (\\prod Z)_2; (2) gluing two copies of Spec k[t,z,x_1,...]/(tx_1z, t^2x_2^2z,...) along \\bigcup D(x_i) yields a qc non-qs morphism whose f_* O_X fails quasi-coherence over D(t). ([source](https://stacks.math.columbia.edu/tag/078C))

### `MATH-369` — algebraic_geometry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER equate u^* R^q f_* F with R^q f'_* u'^* F merely from f being proper and F being flat without checking base-change surjectivity or cohomology vanishing.
- **WHEN:** When commuting higher direct images R^q f_* F with arbitrary base change u: S' -> S in proper flat families.
- **WHY:** Properness and flatness only ensure semicontinuity and a natural comparison morphism, not an isomorphism; cohomology dimensions can still jump at special fibers unless the base-change map on fibers is surjective or higher derived obstructions vanish.
- **PROOF:** MathOverflow #402746: the derived composition Lu^* \\circ Rf_* is a Fourier-Mukai functor with kernel K \\in D(X \\times S') satisfying H^{>0}(K) = 0 and H^0(K) \\cong O_{X \\times_S S'}; the cone obstructing base change u^* R^q f_* F -> R^q f'_* u'^* F is controlled by the non-zero negative cohomology sheaves H^{<0}(K). ([source](https://mathoverflow.net/questions/402746/what-s-the-obstruction-to-base-change))

### `MATH-371` — homological_algebra (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER conclude that an inverse or direct limit of split short exact sequences remains split without stabilization or finite-presentation hypotheses.
- **WHEN:** When passing an infinite tower of module or sheaf splittings X \\cong M_1 \\oplus ... \\oplus M_i \\oplus S_i to a limit or intersection.
- **WHY:** Even when every finite truncation splits compatibly, the canonical map (\\bigoplus M_i) \\oplus (\\bigcap S_i) -> X can fail to be surjective because infinite products strictly exceed direct sums while the tail intersection vanishes.
- **PROOF:** MathOverflow #353231: let X = \\prod_{i \\ge 1} M_i of non-zero modules and S_i = \\prod_{j > i} M_j. Every finite stage splits as X \\cong M_1 \\oplus ... \\oplus M_i \\oplus S_i, yet in the limit S = \\bigcap S_i = 0 and M = \\sum M_i = \\bigoplus M_i is strictly smaller than X, so X != M \\oplus S. ([source](https://mathoverflow.net/questions/353231/limit-of-split-short-exact-sequences))

### `MATH-372` — derived_categories (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER treat the mapping cone in a triangulated category as a functor on morphisms or assume a commutative square uniquely determines the cone morphism.
- **WHEN:** When lifting commutative diagrams or constructing natural transformations in homotopy categories K(A) or derived categories D(A).
- **WHY:** TR3 guarantees existence but not uniqueness of morphisms between distinguished triangles; non-zero extension classes in Hom(X, Y[1]) create ambiguities between cone maps, and forcing functoriality collapses any idempotent-complete triangulated category to semisimple abelian.
- **PROOF:** MathOverflow #255094 & #442083 (Verdier's thesis): any idempotent-complete triangulated category with a functorial cone Ar(T) -> T must be semisimple abelian, so D(Z) and D(k[x]/(x^2)) have no functorial cone; explicitly, the natural functor K(A^{[1]}) -> K(A)^{[1]} from complexes of arrows to arrows in the homotopy category is not faithful. ([source](https://mathoverflow.net/questions/255094/derivators-diagrams-in-homotopy-category-of-chain-complexes))

### `MATH-373` — homological_algebra (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply d_tot = d^h + (-1)^p d^v to a double complex whose squares commute without verifying whether anticommuting or commuting sign conventions govern d_tot^2 = 0.
- **WHEN:** When forming total complexes Tot(C^{p,q}), mapping cones of chain maps, or chasing spectral sequences of bicomplexes.
- **WHY:** Whether d_tot^2 vanishes depends on matching the sign twist (-1)^p in d_tot with the square relation (d^h d^v = d^v d^h vs d^h d^v = -d^v d^h); mixing commuting squares with untwisted d_tot or anticommuting squares with twisted d_tot leaves a non-zero 2 d^h d^v cross term.
- **PROOF:** MathOverflow #230887: representing a chain map \\phi: F -> G as a two-column double complex C requires d_tot = d^h + (-1)^p d^v when elementary squares commute (so (-1)^p + (-1)^{p+1} = 0 cancels cross terms) versus d_tot = d^h + d^v when squares anticommute; mismatching conventions leaves d_tot^2 = 2 d^h d^v != 0. ([source](https://mathoverflow.net/questions/230887/definition-of-the-differential-of-the-cone-of-a-morphism-of-complexes))

### `MATH-374` — homological_algebra (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER interchange Tot^\\bigoplus and Tot^\\prod on an unbounded double complex or assume Tot^\\prod commutes with countable filtered colimits.
- **WHEN:** When totalizing unbounded bicomplexes (not first-quadrant or bounded diagonals) or commuting totalization with colimits.
- **WHY:** Outside bounded diagonals, Tot^\\bigoplus and Tot^\\prod diverge in cohomology, and Tot^\\prod embeds infinite products so commuting it with filtered colimits is impossible in any non-zero abelian category.
- **PROOF:** MathOverflow #28263: testing whether Tot^\\prod commutes with colimits on double complexes with zero differentials supported on a single diagonal reduces to whether countable filtered colimits commute with countable products; in any abelian category where both exist and commute, every object is zero. ([source](https://mathoverflow.net/questions/28263/tot-and-colimits))

### `MATH-375` — sheaf_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER construct sheafification of C-valued presheaves via stalks and germs (espace etale) without checking C is concrete and filtered colimits commute with finite limits in C.
- **WHEN:** When defining sheafification for presheaves valued in an abstract category C rather than Set or R-Mod.
- **WHY:** Germs and stalks rely on set-theoretic elements and filtered colimits commuting with equalizers; in non-concrete categories or categories without exact filtered colimits, stalkwise sheafification is undefined or fails the universal property.
- **PROOF:** MathOverflow #4474: the espace etale / germ construction of sheafification fails whenever the target category C is non-concrete (lacking elements); even the site-theoretic P^{++} construction requires C to have enough limits for covering sieves and filtered colimits that commute with finite limits. ([source](https://mathoverflow.net/questions/4474/assumptions-on-the-category-c-for-sheafification-of-c-valued-presheaves))

### `MATH-376` — category_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume the naive image F(C) of a functor F: C -> D forms a subcategory of D without verifying injectivity on objects or closing under composition.
- **WHEN:** When factoring a functor through its image or reasoning about compositions F(g) \\circ F(f) in a target category.
- **WHY:** If F maps two distinct objects X != Y to the same object Z = F(X) = F(Y), then morphisms F(f): A -> Z and F(g): Z -> B become composable in D even though f and g were not composable in C, so F(g) \\circ F(f) need not lie in F(Mor(C)).
- **PROOF:** MathOverflow #47515: the naive image of a functor fails to be closed under composition on a 3-object finite counterexample (even when connected) whenever F identifies two distinct objects, showing that one must pass to the essential image or the subcategory generated by F(C). ([source](https://mathoverflow.net/questions/23478/examples-of-common-false-beliefs-in-mathematics/47515))

### `MATH-377` — category_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER derive a quasi-inverse functor G: D -> C from a fully faithful, essentially surjective functor F: C -> D without Global Choice or explicit inverse data.
- **WHEN:** When formalizing equivalences of large categories in constructive settings or proof assistants without global choice.
- **WHY:** Essential surjectivity only asserts existence of an object C with F(C) \\cong D for each D; assembling those existential witnesses into a functor G across a proper class of objects requires Global Choice or an explicit cleavage.
- **PROOF:** MathOverflow #4179: proving that every weak equivalence (full, faithful, essentially surjective) is a strong equivalence (admitting G with 1 \\cong GF and FG \\cong 1) requires choosing a preimage object and isomorphism for every object of D, which fails for large categories without the Axiom of Choice. ([source](https://mathoverflow.net/questions/4179/how-to-distinguish-between-natural-and-unnatural-equivalences-of-categories))

### `MATH-378` — homological_algebra (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER apply the Snake Lemma in a non-abelian category such as Grp without verifying that the vertical morphisms have normal images and well-defined cokernels.
- **WHEN:** When chasing a 3x2 commutative diagram with exact rows in the category of non-abelian groups or semi-abelian categories.
- **WHY:** When the image of a vertical homomorphism is not normal, its cokernel does not exist as a group, leaving the connecting map ker(c) -> coker(a) undefined unless vertical normality or pointed-set coset conventions are imposed.
- **PROOF:** MathOverflow #53124: unlike the Nine/Five Lemma which holds in Grp, the Snake Lemma fails in general in Grp because images of arbitrary group homomorphisms need not be normal subgroups; it recovers exactness only when all three vertical maps have normal images (or cokernels are weakened to pointed sets of cosets). ([source](https://mathoverflow.net/questions/53124/snake-lemma-in-category-of-groups))

### `MATH-379` — ultrafilter_and_bpi (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT treat proofs using non-principal ultrafilters, Stone representation, or first-order compactness as constructive or choice-free just because they avoid Zorn's Lemma
- **WHEN:** Constructing non-principal ultrafilters, ultraproducts, algebraic closures of arbitrary fields, or models via compactness
- **WHY:** The Boolean Prime Ideal Theorem (BPI)—equivalent to the Ultrafilter Lemma, Stone Representation, and First-Order Compactness—is strictly weaker than full AC (Halpern & Levy 1971) yet remains unprovable in ZF and already implies Lebesgue nonmeasurable sets, so no non-principal ultrafilter can be constructed constructively.
- **PROOF:** SEP ("The Axiom of Choice") cites Halpern & Levy (1971) showing BPI is strictly weaker than AC yet proves Stone Representation (1936), First-Order Compactness (Gödel 1930 / Malcev 1937), and Vitali's Lebesgue nonmeasurable set (1905); MO 46566 notes Banaschewski (1992) reduces algebraic closure existence to the Ultrafilter Lemma. ([source](https://plato.stanford.edu/archives/win2021/entries/axiom-choice/))

### `MATH-381` — internal_category_logic (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER transport a set-theoretic proof that splits surjections or picks arbitrary maximal ideals directly into topological, Lie, or sheaf categories
- **WHEN:** Internalizing Bourbaki-style algebraic proofs to topological groups, smooth manifolds, or sheaf/topos semantics
- **WHY:** In the internal logic of categories of topological spaces, Lie groups, or sheaves, epimorphisms (surjections) generally do not split continuously or smoothly, so classical proofs relying on AC or non-geometric steps fail when interpreted internally.
- **PROOF:** MathOverflow 22927 (Post 1, citing Mike Shulman) shows AC is internal epimorphism splitting which fails for topological spaces and smooth manifolds; MO 7025 (Post 3) cites Coquand-Lombardi and Barr's theorem for why classical maximal-ideal proofs must be de-Noetherianized into geometric/equational logic. ([source](https://mathoverflow.net/questions/22927/why-worry-about-the-axiom-of-choice))

### `MATH-382` — measure_and_dependent_choice (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT extrapolate Solovay-model universal measurability from Polish/metrizable spaces to non-metrizable locally compact groups or to ZF without Dependent Choice
- **WHEN:** Transferring universal Lebesgue measurability to Haar measures on general locally compact abelian groups or choice-free models
- **WHY:** Solovay-model measurability transfers to Polish spaces only via Borel isomorphism (Kechris 17.41), which depends on Dependent Choice (DC); on non-metrizable locally compact groups, Haar measure is natively defined on Baire sets and its extension to Borel sets need not even be unique.
- **PROOF:** MathOverflow 70547 ("Haar measures in Solovay's model", Posts 1-2) proves Polish measure transfer uses Borel isomorphism (Kechris 17.41) plus Dependent Choice (DC), and notes that on non-metrizable LCA groups Baire Haar measures may have non-unique Borel extensions. ([source](https://mathoverflow.net/questions/70547/haar-measures-in-solovays-model))

### `MATH-386` — reverse_mathematics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assume double-negation translation of a classical proof or First-Order Completeness for countable languages yields a computable witness or infinite path
- **WHEN:** Extracting programs from classical existence proofs via negative translation or applying FOL Completeness in computable mathematics
- **WHY:** Double-negation translation yields only ~~exists x P(x) without an algorithm producing x; similarly, countable FOL Completeness is equivalent over RCA_0 to Weak König's Lemma (WKL_0), which fails computably because there exists a computable infinite binary tree with no computable infinite path.
- **PROOF:** MathOverflow 381908 (Posts 1 & 3) states double-negation translations rarely produce constructively meaningful witnesses and countable FOL Completeness is equivalent over RCA_0 to WKL_0, failing on a computable infinite binary tree with no computable infinite path. ([source](https://mathoverflow.net/questions/381908/how-to-rewrite-mathematics-constructively))

### `MATH-387` — implicit_premise_omission (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT translate informal textbook domain phrases like 'open set' literally without encoding implicit mathematical conventions such as connectedness.
- **WHEN:** Autoformalizing analysis, topology, or algebra theorems from textbook prose into Lean or Coq.
- **WHY:** Informal textbooks routinely leave connectedness, non-degeneracy, or non-emptiness unstated; omitting IsPreconnected lets a holomorphic function take distinct constants on separate components and falsify the formal theorem.
- **PROOF:** An, Min, Si & Bastani ("Ground False", NeurIPS) audited all 367 ProofNet problems, finding 56% (204) unfaithful and 28-29% mathematically false—exemplified by Shakarchi 1.13a omitting IsPreconnected Omega so disconnected open sets falsify it. ([source](https://openreview.net/attachment?id=l0dHSybfie&name=pdf))

### `MATH-388` — bottom_filter_vacuity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT state limit or eventual-property theorems over an arbitrary Filter in Lean Mathlib without requiring a Filter.NeBot instance on the domain filter.
- **WHEN:** Formalizing limits, convergence, or asymptotic properties via Filter.Tendsto or Filter.Eventually in Lean Mathlib.
- **WHY:** Mathlib's Filter forms a complete lattice whose bottom element bot contains every subset including the empty set, making Filter.Eventually p bot and Filter.Tendsto f bot l vacuously true for all predicates and functions.
- **PROOF:** Lean Mathlib defines tendsto_bot : Tendsto f ⊥ l as unconditionally true for every function f and target filter l because ∅ ∈ ⊥, requiring explicit Filter.NeBot assumptions to avoid vacuous limit statements. ([source](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Order/Filter/Tendsto.html))

### `MATH-389` — empty_infimum_and_pow_junk_values (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER invoke sInf, Real.rpow, or x ^ 0 in formal analysis specifications without explicit non-emptiness or base-positivity hypotheses.
- **WHEN:** Formalizing real exponentiation, infima/suprema, or lattice bounds in Lean Mathlib.
- **WHY:** To keep operators total on R and lattices, Mathlib sets 0 ^ 0 = 1, sInf empty = 0, and assigns arbitrary values on negative-base fractional powers, causing unguarded boundary theorems to depend on convention artifacts.
- **PROOF:** Mathlib defines sInf_empty : sInf (∅ : Set Cardinal) = 0 and Real.rpow_zero (0 ^ 0 = 1), assigning deliberate junk values to negative-base fractional powers unless restricted by 0 <= x and non-emptiness hypotheses. ([source](https://leanprover-community.github.io/mathlib4_docs/Mathlib/Analysis/SpecialFunctions/Pow/Real.html))

### `MATH-394` — algebraic_geometry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER rely on geometric general-position intuition or classical dimension counts without scheme-theoretic nilpotents and characteristic guards
- **WHEN:** Proving completeness of characteristic linear systems, unirationality of moduli spaces, or birational invariants on algebraic surfaces and varieties
- **WHY:** Classical geometric arguments silently overlook non-reduced scheme structures, obstructed deformations, and positive-characteristic ramification pathologies, leading to decades-long controversies and false theorems like universal unirationality of M_g.
- **PROOF:** Severi and Enriques' 1921-1949 dispute over completeness of the characteristic linear system required Mumford's 1966 scheme-theoretic proof, while Severi's conjecture that M_g is unirational for all g was disproved by Harris and Mumford showing M_g is of general type for g >= 24. ([source](https://mathoverflow.net/questions/17352/italian-school-of-algebraic-geometry-and-rigorous-proofs))

### `MATH-401` — graph_theory (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER compose two independent alternating-color Kempe-chain swaps simultaneously without proving the chains remain vertex-disjoint after the first swap
- **WHEN:** Executing local recoloring reductions around degree-5 vertices in planar graph coloring proofs
- **WHY:** Swapping colors along one Kempe chain alters the topology of the complementary two-color subgraph, allowing the second chain to merge or cross and restore the forbidden color on a neighbor, breaking the induction step.
- **PROOF:** Alfred Kempe's 1879 proof of the Four Color Theorem stood for 11 years until Percy John Heawood (1890) exhibited a 25-vertex counterexample where Kempe's two simultaneous chain swaps collide, rescuing only the Five Color Theorem. ([source](https://blogs.ams.org/mathgradblog/2014/06/29/color-theorem/))

### `MATH-402` — complex_dynamics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER accept an unproved 'intuitively evident' planar connectedness claim for preimages of disjoint domains in transcendental dynamics
- **WHEN:** Bounding the number of completely invariant Fatou components or invariant domains of entire transcendental functions
- **WHY:** Infinite-degree transcendental maps can fold and intertwine preimages across essential singularities in ways that violate naive finite-connectivity intuition, enabling disjoint domains with connected preimages.
- **PROOF:** Irvine Noel Baker's 3-page 1970 paper claimed at most one completely invariant Fatou component for transcendental entire functions and was cited for 48 years until Julien Duval found an elementary geometric flaw in 2018, followed the same year by a counterexample. ([source](https://mathoverflow.net/questions/481015/has-the-mathematics-research-community-ever-been-led-astray-by-a-dumb-mistake))

### `MATH-403` — geometric_topology (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER assert that an algorithmic curve-construction procedure outputs pairwise disjoint curves without explicitly verifying intersection numbers on concrete base cases
- **WHEN:** Constructing infinitely many independent generators or subgroup relations on surfaces in mapping class group proofs
- **WHY:** Even subtle combinatorial overlap in the constructed surface curves invalidates the non-finite-generation obstruction—and can mislead an entire subfield into believing a finitely generated group is infinitely generated.
- **PROOF:** Daniel Biss and Benson Farb (Invent. Math. 163, 2006) claimed the Johnson kernel K_g is not finitely generated via an algorithm purporting to construct disjoint curves; Masatoshi Sato drew the curves explicitly and proved they intersect, and Ershov-He (Duke Math. J. 2018) later proved K_g IS finitely generated. ([source](https://mathoverflow.net/questions/481015/has-the-mathematics-research-community-ever-been-led-astray-by-a-dumb-mistake))

### `MATH-404` — cryptographic_reductions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER compose two reduction-based security lemmas F = G o H without exact type-level equality between H's post-condition and G's pre-condition
- **WHEN:** Proving AEAD security of block-cipher modes of operation by factoring the reduction through an intermediate tweakable block cipher
- **WHY:** A tiny domain/tag mismatch between what the inner construction H actually achieves and what the outer reduction G requires invalidates the entire security guarantee, permitting trivial forgery or plaintext breaks even when the underlying block cipher is ideal.
- **PROOF:** Phil Rogaway's OCB2 mode became an ISO standard with ~600 citations until Inoue and Minematsu (2018) found an efficient full break exploiting the mismatch between H's tweakable block cipher output and G's tagged tweakable block cipher precondition. ([source](https://mathoverflow.net/questions/481015/has-the-mathematics-research-community-ever-been-led-astray-by-a-dumb-mistake))

### `MATH-407` — diophantine_equations (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER conjecture universal Diophantine lower bounds on the number of k-th powers required to sum to a k-th power by extrapolating from k = 3
- **WHEN:** Generalizing Fermat's Last Theorem or Waring-type power-sum obstructions to higher exponents k >= 4
- **WHY:** Higher-degree polynomial identities and lattice structures introduce sparse non-trivial cancellations inaccessible to small-number hand searches, refuting naive induction from cubic obstructions.
- **PROOF:** Leonhard Euler (1769) conjectured at least n n-th powers are needed to sum to an n-th power; L. J. Lander and T. R. Parkin (Bull. AMS, 1966) disproved it on a CDC 6600 with 27^5 + 84^5 + 110^5 + 133^5 = 144^5. ([source](https://fermatslibrary.com/s/counterexample-to-eulers-conjecture-on-sums-of-like-powers))

### `MATH-408` — circuit_complexity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER try to prove superpolynomial general circuit lower bounds for NP using properties that are both constructive and large.
- **WHEN:** When proving NP not in P/poly or superpolynomial circuit lower bounds via combinatorial properties of Boolean truth tables.
- **WHY:** A property holding for a non-negligible fraction of Boolean functions and decidable in time polynomial in the 2^n truth-table size acts as an efficient distinguisher separating hard functions from random ones, contradicting cryptographic one-way functions.
- **PROOF:** Alexander Razborov and Steven Rudich (1993/1997), "Natural Proofs", proved that any combinatorial lower-bound proof satisfying constructivity and largeness against P/poly yields an efficient distinguisher that breaks standard cryptographic pseudorandom generators and one-way functions. ([source](https://knowen.org/nodes/36597?path=33049-36574-36578-36585-36597))

### `MATH-409` — complexity_barriers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT assume non-relativizing arithmetization techniques bypass all proof barriers to resolve P vs. NP or NEXP vs. P/poly.
- **WHEN:** When applying interactive proof techniques, low-degree polynomial extensions, or multilinear arithmetization to open separations.
- **WHY:** Although arithmetization escapes Baker-Gill-Solovay relativization, proofs invariant under augmenting oracles with low-degree extensions over finite fields still algebrize and fail across algebrizing oracle separations.
- **PROOF:** Scott Aaronson and Avi Wigderson (2008/2009), "Algebrization: A New Barrier in Complexity Theory", proved that standard arithmetization-based techniques algebrize and therefore cannot resolve P vs. NP, NP vs. BPP, or NEXP vs. P/poly. ([source](https://www.math.ias.edu/~avi/PUBLICATIONS/ABSTRACT/aw08ab.pdf))

### `MATH-410` — circuit_complexity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT lift monotone circuit approximator lower bounds to general circuits without testing against sandwiched polytime functions.
- **WHEN:** When extending Razborov-style monotone circuit approximation arguments to general Boolean circuits containing NOT gates.
- **WHY:** If a structural reduction transfers monotone approximation bounds directly to general circuits, it forces superpolynomial general-circuit lower bounds onto monotone functions like Tardos' function that are actually computable in P.
- **PROOF:** Norbert Blum's August 2017 P != NP preprint (Theorem 6) claimed monotone CNF-DNF approximators transfer to general circuits, which experts refuted via Tardos' function (exponential monotone complexity, polynomial general circuits in P), forcing withdrawal. ([source](https://arxiv.org/abs/1708.03486))

### `MATH-411` — descriptive_complexity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER invoke the Immerman-Vardi equivalence between FO(LFP) and P on finite structures lacking a full total linear order.
- **WHEN:** When combining Hanf-Gaifman locality lower bounds with descriptive complexity characterizations of polynomial time.
- **WHY:** Locality arguments collapse in the presence of a global linear order because diameter shrinks to one, yet removing or weakening the total order strips FO(LFP) of the power to simulate arbitrary polynomial-time Turing machines.
- **PROOF:** In Vinay Deolalikar's August 2010 P != NP attempt, Neil Immerman showed that replacing full lexicographical total order with a restricted successor-like relation R_E to preserve Hanf-Gaifman locality invalidated the FO(LFP) = P bridge. ([source](https://rjlipton.com/2010/08/12/fatal-flaws-in-deolalikars-proof/))

### `MATH-412` — streaming_algorithms (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT reuse a randomized linear sketch's dimension bounds across queries chosen adaptively from prior sketch outputs.
- **WHEN:** When proving streaming or linear-sketch approximation guarantees in interactive settings where future updates depend on past outputs.
- **WHY:** Observing prior sketch outputs leaks information about the kernel of the random linear map S, enabling an adaptive adversary with unbounded time to iteratively steer inputs into the nullspace and defeat norm estimation regardless of sketch size up to n - o(n).
- **PROOF:** Moritz Hardt and David P. Woodruff (2012/2013, arXiv:1211.1056), "How Robust are Linear Sketches to Adaptive Inputs?", proved no linear sketch S: R^n -> R^d can approximate l_p norms within a constant factor over poly(n) adaptive queries even for d = n - o(n). ([source](https://arxiv.org/abs/1211.1056))

### `MATH-414` — probabilistic_method (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER omit an edge from a Lovasz Local Lemma dependency graph merely because two bad events are pairwise independent.
- **WHEN:** When constructing dependency graphs G = (V, E) to prove the existence of combinatorial objects avoiding bad events via the LLL.
- **WHY:** The Lovász Local Lemma requires each event A_i to be mutually independent of the entire joint collection of its non-neighbors simultaneously; conditioning on a conjunction of pairwise-independent events can still force A_i with altered or unit probability.
- **PROOF:** Standard 3-event pairwise-independent counterexamples satisfy Pr[A_i | A_j] = Pr[A_i] for every pair while Pr[A_1 | not A_2 and not A_3] differs from Pr[A_1], invalidating product-rule LLL conditioning when non-neighbor edges are dropped. ([source](https://math.stackexchange.com/questions/3632062/mutual-independence-in-the-local-lemma))

### `MATH-415` — randomized_algorithms (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT apply standard Chernoff bounds to negatively correlated variables without proving joint Negative Association.
- **WHEN:** When proving exponential concentration bounds for balls-into-bins loads, occupancy counts, or constrained allocation variables.
- **WHY:** Pairwise negative correlation (Cov <= 0) does not guarantee moment-generating-function sub-multiplicativity E[prod e^(t X_i)] <= prod E[e^(t X_i)]; exponential tails require Negative Association across all monotone functions on disjoint variable subsets.
- **PROOF:** Devdatt Dubhashi and Desh Ranjan (BRICS RS-96-25, 1996; RSA 1998), "Balls and Bins: A Study in Negative Dependence", proved bin loads satisfy Negative Association (not just pairwise negative correlation) to legitimize direct Chernoff tail bounds. ([source](https://tidsskrift.dk/brics/article/view/20006))

### `MATH-416` — computational_models (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** DO NOT equate polynomial-time decidability in the infinite-precision Real RAM model with polynomial-time bit complexity on Turing machines.
- **WHEN:** When transferring Real RAM algorithms for computational geometry, equilibria, or algebraic sums to discrete bit-complexity bounds.
- **WHY:** Real RAM charges unit cost per exact real comparison regardless of algebraic root separation, hiding exponential bit-precision blowup needed to distinguish nearly equal sums of radicals or iterated algebraic expressions.
- **PROOF:** The Square-Root Sum problem (deciding whether sum(sqrt(a_i)) <= t) takes O(k) operations in the unit-cost Real RAM yet requires exponentially many bits of precision in Turing models, sitting in PSPACE with membership in P or NP still open. ([source](https://arxiv.org/html/0802.2831v1))

### `MATH-419` — cryptographic_reductions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER treat a security proof in the idealized Random Oracle Model as guaranteeing security when instantiated with any concrete hash function.
- **WHEN:** When proving cryptographic signatures or encryption schemes secure by modeling SHA-256 or another concrete hash as an ideal random oracle.
- **WHY:** A concrete hash function has a short Turing machine description that a protocol or adversary can evaluate on its own code (diagonalization), allowing schemes that remain secure against an unstructured random oracle to break completely for every concrete instantiation.
- **PROOF:** Ran Canetti, Oded Goldreich, and Shai Halevi (STOC 1998 / JACM 2004, arXiv:cs/0010019), "The Random Oracle Methodology, Revisited", constructed signature and encryption schemes provably secure in the Random Oracle Model that become completely insecure under every concrete polynomial-time hash function. ([source](https://arxiv.org/abs/cs/0010019))

### `MATH-010` — computational_complexity_lower_bounds (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat full characterization of truthful mechanisms as a mandatory prerequisite before proving computational impossibility results in algorithmic mechanism design.
- **WHEN:** Proving query or polynomial-time lower bounds for truthful randomized or truthful-in-expectation mechanisms where characterization is intractable.
- **WHY:** Characterization of truthful mechanisms (especially truthful-in-expectation) is notoriously intractable and historically blocked impossibility proofs; direct hardness eliminates that bottleneck.
- **PROOF:** arXiv:1011.1830v1 ("An Impossibility Result for Truthful Combinatorial Auctions with Submodular Valuations") introduces a direct-hardness method that completely bypasses the characterization step, yielding the first lower bounds on polynomial-time truthful-in-expectation mechanisms. ([source](http://arxiv.org/abs/1011.1830v1))

### `MATH-019` — differential_equations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate a theorem proved for a dense G_delta (generic) or probability-1 set, or verified in dimension n = 2, to all instances when its proof relies on conditions that fail on a large-codimension subset.
- **WHEN:** Assessing global validity of conjectures in dimension n >= 3 whose positive proofs require mild regularity/diagonalizability conditions holding generically (dense G_delta or probability 1) or unconditionally in n = 2.
- **WHY:** Sufficiency conditions that hold on an open dense or probability-1 locus can fail simultaneously on a nonempty large-codimension stratum in higher dimensions (n >= 3), allowing genuine counterexamples that are invisible to generic-case and n = 2 analyses.
- **PROOF:** Josip Plemelj (1908) proved the Riemann-Hilbert problem for generic monodromy and it holds for n = 2, yet Andrei Bolibrukh (1989) constructed a 3 x 3 counterexample with m = 4 singularities, with counterexamples existing for every n >= 3. ([source](https://mathoverflow.net/a/368613))

### `MATH-194` — statistical_model_without_scientific_model (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER interpret a statistical regression model without pairing it with a separate scientific causal model representing the underlying generative forces.
- **WHEN:** Moving from fitting associations in observational data to interpreting regression coefficients or deciding which variables to stratify by.
- **WHY:** Statistical models alone only summarize joint distributions and cannot distinguish causal paths from structural confounds like forks, pipes, colliders, and descendants, leading to reversed signs or spurious effect claims.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) arguing that no statistical model can be understood without a separate scientific model built from the four elemental confounds (fork, pipe, collider, descendant). ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

## Tier A — Empirical Failure Modes & Postmortems (25)

### `MATH-180` — treatment_effect_estimation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume additive OLS adjustment yields an unbiased marginal ATE solely because backdoor sufficiency, positivity, and SUTVA hold.
- **WHEN:** Regressing a continuous outcome Y on treatment A and a fully measured sufficient adjustment set X without measurement error.
- **WHY:** Even when ignorability, positivity, and SUTVA are satisfied, an additive linear regression still returns a biased marginal ATE unless the treatment effect is constant across all levels of confounders X and the linear specification matches the true conditional expectation of Y given X.
- **PROOF:** Backdoor-sufficient linear regression ATE bias under heterogeneous treatment effects or nonlinear outcome-confounder surfaces ([source](https://stats.stackexchange.com/questions/544926/why-do-we-do-matching-for-causal-inference-vs-regressing-on-confounders))

### `MATH-213` — subjective_causal_modeling (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exclude subjective expert opinion from causal modeling in an attempt to make a research workflow appear purely objective.
- **WHEN:** Constructing causal models or evaluating competing causal explanations in academic or industry research.
- **WHY:** Causal models and scientific theories inherently depend on individual expert judgment; suppressing subjective domain assumptions leaves the analysis without a valid causal structure and forces blind reliance on mechanical procedures that cannot distinguish causal truth.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 3) emphasizes that causal models and theories are inherently subjective because individuals differ in expert opinion, and argues that subjective opinions can be correct while objective consensus can be wrong. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-178` — propensity_matching (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER use linear regression covariate adjustment to estimate counterfactual treatment effects for strata absent from the treated group.
- **WHEN:** Estimating treatment effects when positivity fails for a subpopulation, such as male-only enrollees compared against male and female controls.
- **WHY:** Whereas matching refuses to pair untreated women with nonexistent treated women and excludes them from the estimand, OLS with treatment and sex indicators uses all observations and silently fabricates counterfactual treated outcomes for women by linearly extrapolating across empty support.
- **PROOF:** Worker training program counterexample with all-male enrollees and mixed-sex controls under OLS versus propensity score matching ([source](https://stats.stackexchange.com/questions/8604/how-are-propensity-scores-different-from-adding-covariates-in-a-regression-and))

### `MATH-179` — covariate_adjustment (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER throw all measured covariates into a multivariable regression without separating confounders from mediators and colliders.
- **WHEN:** Selecting adjustment variables for a multivariable regression estimating the total causal effect of an exposure on an outcome.
- **WHY:** Statistical software treats every predictor symmetrically in a regression formula; conditioning on a mediator blocks part of the causal pathway from exposure to outcome while conditioning on a collider opens a spurious backdoor path, biasing the estimate unless restricted to a minimal sufficient adjustment set.
- **PROOF:** DAG backdoor-path analysis demonstrating that regression software treats exposure, confounders, mediators, and colliders identically ([source](https://stats.stackexchange.com/questions/445578/how-do-dags-help-to-reduce-bias-in-causal-inference))

### `MATH-181` — collider_bias (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER interpret a predictor with zero marginal correlation becoming significant in multiple regression as proof of a direct causal effect.
- **WHEN:** Observing an unconditionally uncorrelated predictor X (r approx 0 with Y) become a significant partial predictor alongside correlated covariates A, B, C.
- **WHY:** Under collider (Berkson's) bias, two unconditionally independent causes X and Y both influence a common descendant Z; conditioning on Z or a related covariate inside multiple regression opens the collider path and induces spurious conditional dependence between X and Y.
- **PROOF:** Zero bivariate correlation (r = -0.01) becoming statistically significant in multiple regression via Berkson's collider bias ([source](https://stats.stackexchange.com/questions/33888/x-and-y-are-not-correlated-but-x-is-significant-predictor-of-y-in-multiple-regr))

### `MATH-186` — causal_estimand_feasibility (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT force a statistical model to estimate a target causal quantity once structural causal analysis shows the available data cannot identify it.
- **WHEN:** Conducting observational research where standard regression commands run without error despite unmeasured confounding blocking causal decomposition.
- **WHY:** Blindly running regression produces deceptively precise numbers for an unidentifiable estimand instead of halting the analysis, wasting research effort and propagating invalid policy conclusions.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) noting that recognizing when we cannot get the direct/indirect admissions decomposition is a victory that prevents wasted time and misleading policy. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-191` — demographic_covariate_causal_ordering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT enter demographic covariates like age, gender, and education as flat symmetric predictors without modeling the causal DAG among them.
- **WHEN:** Investigating how respondent demographics moderate outcomes in behavioral or survey data alongside experimental treatments.
- **WHY:** Demographic variables causally drive one another (e.g., age and gender both influence educational attainment), so treating them as causally flat covariates conflates direct and mediated demographic effects and misattributes variance across predictors.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) noting in the trolley study DAG that age causes education ("babies have not completed college") and gender norms shape educational choices. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-207` — statistical_inference_contrasts (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT inspect raw model summary tables (`precis` output) alone to evaluate group differences in a multi-level or categorical generalized linear model.
- **WHEN:** When comparing two groups across multiple categories or strata (such as genders across departments) after fitting a generalized linear model.
- **WHY:** Raw parameter tables report individual intercept/slope offsets on the link scale relative to reference levels rather than the difference between groups within each stratum, making it easy to misjudge or overlook group disparities without computing explicit posterior contrasts.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): notes that even when discrimination exists, inspecting `precis` log-odds outputs (around -2 vs. -0.8 or -1) makes differences hard to read, requiring explicit within-department contrasts between genders instead. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-223` — statistical_forensics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT evaluate suspicious Table 1 baseline distributions paper-by-paper in isolation when a single first or corresponding author has multiple RCTs.
- **WHEN:** Triage-screening medical journal archives or author publication portfolios for systemic clinical trial fabrication.
- **WHY:** An isolated outlier trial may arise from clerical error or stratified allocation, whereas repeated p < 0.01 baseline uniformity anomalies across multiple independent trials by the same author strongly distinguish systemic fabrication from noise.
- **PROOF:** Carlisle (2017, PMID 28580651) showed that requiring a baseline probability below 1 in 100 across two or more trials by the same author flagged three major retracted fraudsters (Boldt, Fujii, and Reuben) plus 21 first or corresponding authors of 65 unretracted trials. ([source](https://pubmed.ncbi.nlm.nih.gov/28580651/))

### `MATH-225` — stochastic_processes_residuals (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER treat a proof of serial independence (X_i independent of X_{i+1}) as sufficient for mutual independence of sequential residuals or self-starting statistics.
- **WHEN:** When deriving run-length distributions, stopping-time false-alarm rates, or sequential hypothesis tests from recursively updated statistics.
- **WHY:** Serial independence only guarantees adjacent pairs are independent while permitting multi-step dependencies across X_i and X_{i+2} or full history; false-alarm and run-length calculations calibrated to i.i.d. product measures fail when non-adjacent terms correlate.
- **PROOF:** Pennings (TU Eindhoven, 2022, Abstract & Definition 3.4, pp. 9-10): demonstrates that prior proofs for self-starting control-chart statistics only established weaker serial independence (X_i ⊥ X_{i+1}) rather than mutual independence, requiring a separate proof via Theorem 3.5 for joint independence. ([source](https://pure.tue.nl/ws/files/308027710/Thesis_BTW_bep-gijs-pennings.pdf))

### `MATH-228` — variational_analysis_cones (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER equate the first-order linearized cone L_X(x*) with the true tangent cone T_X(x*) for nonlinear constraints unless Guignard CQ is verified.
- **WHEN:** When proving KKT necessity or applying Farkas' lemma to linearized active inequality constraints in general nonlinear programming.
- **WHY:** Only the inclusion T_X(x) ⊆ L_X(x) holds universally; the reverse inclusion L_X(x*) ⊆ co T_X(x*) (Guignard CQ) can fail for nonlinear constraints, admitting spurious linearized feasible directions that break the polar-cone inclusion N_X(x*) ⊆ L_X(x*)° needed by Farkas' lemma.
- **PROOF:** Kyoto University Operations Research Advanced Class 3 (Theorem 1 & Definitions 1-2, pp. 1-3): proves KKT necessity via Farkas' lemma strictly under Guignard CQ (L_X(x*) ⊆ co T_X(x*)), noting T_X(x) ⊆ L_X(x) always holds while L_X(x) ⊆ T_X(x) (Abadie CQ) holds automatically only for affine constraints (Proposition 1). ([source](https://www-optima.amp.i.kyoto-u.ac.jp/~ellen/or_advanced/class3.pdf))

### `MATH-229` — sensitivity_active_sets (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** DO NOT assume an active inequality constraint (g_i(x*) = 0) forces a strictly positive Lagrange multiplier or controls first-order sensitivity.
- **WHEN:** When using active-set status to prune design constraints, estimate shadow prices, or apply strict-complementarity second-order sufficiency tests.
- **WHY:** When the unconstrained minimum coincides with the constraint boundary, the constraint is weakly active with λ_i = 0: relaxing it yields zero first-order objective improvement, and arbitrarily small data perturbations flip it between active (λ_i > 0) and inactive, invalidating second-order checks.
- **PROOF:** APMonitor Engineering Optimization Ch. 11 (Section 11.7 Case 1 & Listing 11.5, pp. 170-171): minimizing (x-3)^2 + 2(y-2)^2 with x + y - b <= 0 at b = 5 puts the unconstrained optimum (3, 2) on the boundary with g1 = 0, ∇f = (0, 0), and λ1 = 0; perturbing b below or above 5 flips the active set and breaks strict complementarity. ([source](https://apmonitor.com/apps/books/course/engineering-optimization/pdf/solutions/ch11-kkt.pdf))

### `MATH-230` — lagrange_duality_lp (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:z3_smt`)
- **DON'T:** NEVER assume strong duality holds unconditionally for every linear program without verifying that at least one of the primal or dual problem is feasible.
- **WHEN:** When relying on primal-dual LP gap bounds or weak-Slater certificates in automated solvers and infeasibility detectors.
- **WHY:** Refined Slater's condition for affine constraints reduces to mere feasibility, so strong duality holds whenever primal or dual is feasible; however, when both primal and dual LPs are simultaneously infeasible, p* = +infinity and d* = -infinity, creating an infinite duality gap.
- **PROOF:** Boyd & Vandenberghe, Convex Optimization (2004, Section 5.2.3 eq. 5.27 & Section 5.2.4 "Lagrange dual of LP", p. 227): proves refined Slater guarantees d* = p* if either primal or dual LP is feasible, explicitly identifying simultaneous primal-and-dual infeasibility (Exercise 5.23) as the pathological LP case where strong duality fails. ([source](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf))

### `MATH-233` — computational_geometry_cancellation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER compute triangle area or relativistic kinematic factors via textbook Heron's formula sqrt(p(p-a)(p-b)(p-c)) on obtuse or needle-like triangles.
- **WHEN:** When computing areas, normals, or determinant-like phase-space factors where side lengths span large ratios (e.g., needle-like triangles with c << a ≈ b).
- **WHY:** Computing the semiperimeter p = (a+b+c)/2 rounds away small-edge bits against large edges before subtraction, causing catastrophic cancellation in (p-a) or (p-c) even where the true area Δ(a,b,c) is mathematically well-conditioned.
- **PROOF:** Kahan & Darcy (JAVAhurt.pdf, pp. 64-65) and Lafage (2020, arXiv:2012.02492v1, Section 3.8, Eq. 9-10): Heron's formula fails across a thickened boundary layer of needle-like triangles (and relativistic boson-electron squared mass ratios of 10^10); sorting a > b > c into (1/4)sqrt([a+(b+c)][c-(a-b)][c+(a-b)][a+(b-c)]) eliminates the cancellation. ([source](https://people.eecs.berkeley.edu/~wkahan/JAVAhurt.pdf))

### `MATH-236` — hessian_ill_conditioning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT tune first-order gradient descent step sizes without accounting for the top Hessian eigenvalue λ1, nor expect first-order methods to match O(ε^-1.5) saddle-escape scaling.
- **WHEN:** When optimizing ill-conditioned non-convex matrix factorization or deep objectives whose Hessian exhibits large top-eigenvalue spectral gaps.
- **WHY:** Vanilla gradient descent is forced to use step size ~ 1/λ1 to avoid oscillation along the sharpest eigendirection, inflating non-convex first-order complexity to O((λ1/ε^2)·F0) and leaving ε^-2 saddle-escape scaling inferior to cubic-regularized Newton's O(ε^-1.5).
- **PROOF:** Doikov, Stich & Jaggi (2024, arXiv:2402.04843, Section 1 table) and Tripuraneni et al. (2018, arXiv:1711.02838v2, Section 1.1.1): basic GD suffers O((λ1/ε^2)·F0) non-convex complexity (vs. O((λ_{τ+1}/ε^2 + L^(1/2)/ε^(3/2))·F0) with rank-τ spectral preconditioning), while Nesterov-Polyak cubic regularization achieves O(ε^-1.5) Hessian oracle complexity vs. O~(ε^-2) for perturbed GD. ([source](https://arxiv.org/html/2402.04843))

### `MATH-237` — root_finding_convergence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume that continuity of both f'(x) and the Newton map N(x) = x - f(x)/f'(x) guarantees a convergent neighborhood around a root z.
- **WHEN:** When designing damped or undamped Newton root-finders and relying on continuity of the iteration map near degenerate or oscillatory roots.
- **WHY:** Even when N(z) := z restores continuity at a zero where f(z) = f'(z) = 0, oscillatory terms in f' can prevent N(x) from approaching a limit or make Newton fail to converge arbitrarily close to z, whereas Secant iteration can converge on intervals where Newton fails.
- **PROOF:** Kahan (2016, RealRoots.pdf, Overview p. 2 & §7 p. 27, Lemma 7.1): exhibits f(x) = ∫_0^x t·sin^2(1/t) dt where f'(0) = f(0) = 0 causes N(x) to oscillate wildly without a limit as x -> 0, and notes on p. 4 that the convergence theorem connecting Newton to Secant has no converse—Secant can converge everywhere on an interval where Newton does not. ([source](https://people.eecs.berkeley.edu/~wkahan/Math128/RealRoots.pdf))

### `MATH-196` — dag_generative_simulation_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT stop at drawing a qualitative DAG without filling in explicit functional equations and simulating synthetic data to test your deconfounding logic.
- **WHEN:** Designing an identification or stratification plan from a causal diagram before running statistical models on empirical data.
- **WHY:** A bare DAG omits functional forms, effect magnitudes, and noise distributions; without simulating synthetic datasets and verifying cross-tabs or regressions on known ground truth, subtle specification or identification failures go undetected.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) noting that DAGs are heuristic causal models requiring explicit functions (implemented via Bernoulli coin-flip simulation and R cross-tabs) to verify deconfounding. ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-203` — bayesian_workflow_generative_simulation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fit statistical models to observational data suspected of unobserved confounding before running a forward generative simulation of the causal DAG.
- **WHEN:** When designing statistical estimators for observational data (such as admissions or policing datasets) where unmeasured variables may influence mediators and outcomes.
- **WHY:** Without simulating synthetic data from known structural equations (exogenous parents first, then descendants), you have no ground truth to detect whether your regression specification recovers the intended causal estimand or silently collapses under confounding or collider bias.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): builds a 2,000-applicant generative simulation (sampling exogenous G and Bernoulli U=0.1 first, then D and acceptance matrices) before fitting m1 and m2 to verify whether each model actually recovers its target estimand. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-208` — statistical_methodology_heuristics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER select statistical tests or models by mechanically following a textbook branching flowchart based solely on superficial dataset features.
- **WHEN:** When choosing an analytical procedure for an empirical research dataset by matching variable types (continuous vs. categorical) against a generic decision tree.
- **WHY:** Superficial features of a dataset (variable type, sample size) are vague inputs that omit the causal structure and scientific context; following a ritual flowchart without understanding the generative model produces scientifically unjustified inferences whose limitations the analyst cannot diagnose.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 20 (Horoscopes): compares scientific 'choose your statistical test' branching diagrams to horoscopes, tarot draws, and tea-leaf reading—intricate internal logics where users follow rituals without knowing the underlying principles, severely limiting valid inference. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-211` — causal_inference_model_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat the Bayesian-versus-frequentist paradigm debate as the primary problem when trying to extract scientific meaning from data.
- **WHEN:** Designing or critiquing a statistical analysis intended to draw scientific conclusions from empirical data.
- **WHY:** Focusing on whether an estimator uses Bayesian or frequentist mechanics distracts from causal inference; without a valid causal model of how the data arose, either paradigm will still extract misleading or meaningless effects.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 3) states that the classical battle between Bayes and frequentism is largely irrelevant to extracting meaning from data and that causal inference is the more important problem to deal with. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-212` — statistical_objectivity_vs_truth (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER equate procedural objectivity—such as deterministic software execution or rigid rules in a traditional statistical test table—with scientific truth.
- **WHEN:** Selecting statistical tests from standardized decision tables or trusting an analysis because the computer runs the same algorithm for everyone.
- **WHY:** Procedural objectivity only guarantees inter-subjective agreement ("we all agree"), not accuracy; an entire community can uniformly apply an objective statistical rule and still arrive at a completely wrong conclusion, whereas subjective expert judgment can be right.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 3) warns against trusting rigid rules in a traditional statistical table just because computers run them identically for everyone, explaining that objective only means people agree, has nothing to do with truth, and objective opinions can be wrong. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-215` — estimand_specification_timing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER defer defining your exact target estimand until after you have run the data analysis and inspected the results.
- **WHEN:** Starting a quantitative research project before building estimators, fitting models, or summarizing outputs.
- **WHY:** Choosing what you are trying to estimate after seeing what the data analysis produces lets you fit the question to the output, enabling you to get almost any answer you want and destroying the inferential value of the study for everyone.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) uses his estimand/estimator/estimate ("porcupine cake") framework to warn that you must be clear at the beginning of a project what you are trying to estimate, because putting that step at the end after data analysis lets you get almost any answer you want. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-216` — estimator_assumption_bridging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT construct or apply a statistical estimator directly from a general estimand without first explicitly stating the assumptions required to bridge them.
- **WHEN:** Translating a high-level quantitative research goal (estimand) into a concrete statistical procedure or model (estimator).
- **WHY:** An estimand alone does not specify how it can be identified from observed data; skipping the explicit statement of constraints and assumptions (analogous to available ingredients and equipment) produces an unjustified recipe whose resulting estimate cannot be reliably linked back to the estimand.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) explains via the porcupine-cake recipe analogy that once an estimand is stated in general terms, you must explicitly state which assumptions make it possible to construct an estimator, analogous to constraints on available ingredients and equipment. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-217` — estimand_estimator_estimate_gap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT conflate the numerical estimate produced by your statistical procedure with the underlying target estimand itself.
- **WHEN:** Interpreting fitted model outputs and communicating quantitative findings to colleagues or decision-makers.
- **WHY:** An estimator is only a constrained recipe operating under imperfect assumptions and finite data, so the resulting estimate inevitably diverges from the true target estimand; mistaking the approximation for the exact target causes overconfidence in flawed or biased outputs.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) illustrates with the porcupine-cake cartoon that the estimand (target cake), estimator (recipe), and estimate (baked result) are distinct, noting that the final estimate is inevitably not exactly what you were after in the first place. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-219` — research_planning_dependencies (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat research planning steps—goals, theory, data justification, and shareable documentation—as additive tasks where rigor in one offsets neglect in another.
- **WHEN:** Allocating effort across study design, modeling, documentation, and reporting during a quantitative research project.
- **WHY:** Planning elements act multiplicatively rather than additively because each multiplies the possibilities of the others; failing on goals, theory, or transparent documentation/reporting collapses the scientific utility of even a mathematically sophisticated statistical model.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) states that all elements of planning a research project (explicit goals, theory justifying data and analysis, and ethical documentation/sharing) are equally important because each multiplies the possibilities of the others. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `MATH-189` — ordered_categorical_anchor_heterogeneity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume heterogeneous individuals or cultural groups use identical cutpoints or psychological anchors on a fixed numeric rating scale.
- **WHEN:** Analyzing subjective ordinal ratings (e.g., 1-to-7 goodness or appropriateness scores) collected across diverse participants or cultures.
- **WHY:** Respondents disproportionately cluster on midpoint (4) and extreme (1, 7) anchors, avoid unlucky numbers, and partition identical latent distributions into harsher or more generous labels, burying true treatment signal unless individual/cultural cutpoint variation is modeled.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) illustrating heavy piling on midpoint anchor 4 ("meh") and cross-cultural cutpoint shifts (Americans vs Eastern Europeans) on the same latent normal distribution. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-209` — statistical_education_and_dogma (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat urgent, context-free statistical dogma (like 'always check residuals or the test is completely invalid') as precise scientific truth rather than vague pedagogical heuristics.
- **WHEN:** When applying generic intro-statistics checklists or methodological warnings across diverse real-world research designs without consulting study-specific details.
- **WHY:** From vague, context-free inputs, any logically sound rule must remain vague; treating exaggerated textbook warnings as absolute pass/fail gates diverts effort toward ritual compliance (like generic residual checks) while ignoring the actual causal and measurement structure of the study.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 20 (Horoscopes): explains that textbook rules derived from vague study inputs can only yield vague advice, and scientific traditions exaggerate their catastrophic urgency ('stressful danger... completely invalid') mainly so students pay attention. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))
