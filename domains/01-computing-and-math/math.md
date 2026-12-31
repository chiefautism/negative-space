# Mathematics, Statistics & Optimization (`135` distilled walls · `55` Diamond S3)

> Counterexamples, paradoxes, false-proof obstructions & numerical traps  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (108)

### `MATH-003` — Algebraic Geometry / Scheme Morphisms (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a formally unramified, flat, finite-type morphism of schemes is étale or open without finite presentation.
- **WHEN:** Closed immersions Spec(A/I) -> Spec(A) over a non-Noetherian ring A (such as \prod_{n=1}^\infty \mathbb{F}_2) cut out by a non-finitely-generated ideal I.
- **WHY:** Closed immersions are always formally unramified and of finite type, and over a ring whose local rings are fields every module is flat; however, étale morphisms require local finite presentation (which fails because I is not finitely generated), and without Noetherianity or finite presentation a flat finite-type morphism need not be open.
- **PROOF:** For A = \prod_{n=1}^\infty \mathbb{F}_2 and any ideal I that is not finitely generated, Spec(A/I) -> Spec(A) is formally unramified, finite type, and flat, yet neither étale nor open. ([source](https://mathoverflow.net/a/29046))

### `MATH-004` — Algebraic Geometry / Scheme Theory (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume the connected components of an affine scheme Spec(A) are open subsets.
- **WHEN:** Non-Noetherian rings A (such as infinite direct products of fields) whose Zariski spectrum Spec(A) contains infinitely many open points.
- **WHY:** When Spec(A) has infinitely many open points, any connected component lying outside their union (a single point) cannot be open because every Zariski-open neighborhood of it intersects infinitely many of those open points.
- **PROOF:** For A = \prod_{n=1}^\infty \mathbb{F}_2, X = Spec(A) has infinitely many open points and consequently has non-open connected components. ([source](https://mathoverflow.net/a/29046))

### `MATH-007` — Commutative Algebra (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a Noetherian integral domain must have finite Krull dimension.
- **WHEN:** Domains formed by localizing an infinite-variable polynomial ring k[x_1, x_2, ...] at disjoint blocks of prime ideals of strictly increasing length 1, 2, 3, ...
- **WHY:** The Noetherian condition requires every ascending chain of ideals to terminate individually, not that prime chains across distinct maximal ideals share a finite uniform upper bound on length; disjoint variable blocks create prime chains of unbounded finite height simultaneously.
- **PROOF:** Nagata's counterexample localizes k[x_1, x_2, ...] at the prime ideals (x_1), (x_2, x_3), (x_4, x_5, x_6), ..., producing a Noetherian domain of infinite Krull dimension. ([source](https://mathoverflow.net/a/29076))

### `MATH-008` — Commutative Algebra / Scheme Theory (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT infer that a ring A (or scheme Spec(A)) is Noetherian merely because all of its local rings are Noetherian.
- **WHEN:** Non-Noetherian rings where idempotence (a^2 = a for all a in A) forces every localization at a prime ideal to collapse to a field.
- **WHY:** Noetherianity is not a stalk-local property without global finite generation of ideals: when a^2 = a globally, every local ring is a field (\mathbb{F}_2, trivially Noetherian), while global ideals in the infinite product fail to be finitely generated.
- **PROOF:** In A = \prod_{n=1}^\infty \mathbb{F}_2, every element satisfies a^2 = a so all local rings on Spec(A) are \mathbb{F}_2 (hence Noetherian), even though A itself is not Noetherian. ([source](https://mathoverflow.net/a/29046))

### `MATH-009` — complex_differential_equations (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a Fuchsian differential system w' = (sum_{j=1}^m A_j / (z - a_j)) w exists on the Riemann sphere for arbitrary prescribed singularities a_j and monodromy matrices of rank n >= 3 when none of the monodromy matrices is diagonalizable.
- **WHEN:** Solving Hilbert's 21st (Riemann-Hilbert) problem on the Riemann sphere for rank n >= 3 and m >= 4 singularities under non-generic monodromy representations where no monodromy matrix is diagonalizable.
- **WHY:** Higher-rank Fuchsian realization theorems rely on mild conditions such as at least one monodromy matrix being diagonalizable; inside the high-codimension locus where every monodromy matrix fails diagonalizability, those realization mechanisms break down and no Fuchsian system with constant A_j need exist.
- **PROOF:** Andrei Bolibrukh (1989) constructed a 3 x 3 Fuchsian-system counterexample with m = 4 singularities on the complex projective line, and counterexamples exist for every rank n >= 3. ([source](https://mathoverflow.net/a/368613))

### `MATH-013` — convex_quantum_optimization (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT assume that applying the sign function to the error matrix uniquely determines a dual certificate for every optimal solution in trace-distance-based optimal quantum state transformation.
- **WHEN:** Constructing or checking dual optimality certificates in convex quantum channel optimization for trace-distance-based optimal state transformation, even in 2-dimensional Hilbert spaces.
- **WHY:** The conjectured unique correspondence between optimal solutions and the sign function of the error matrix fails mathematically as early as dimension 2, so assuming uniqueness can reject valid optima or misverify duality.
- **PROOF:** arXiv:2512.22863v3 ("A Counterexample to the Optimality Conjecture in Convex Quantum Channel Optimization") constructs an explicit counterexample in a 2-dimensional Hilbert space that disproves the Coutts et al. (Quantum 5, 448, 2021) dual-certificate optimality conjecture. ([source](http://arxiv.org/abs/2512.22863v3))

### `MATH-018` — Differential Topology / Lie Groups (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume every connected closed smooth manifold is a homogeneous space G/H of a Lie group.
- **WHEN:** Smooth connected manifolds M (especially non-simply-connected manifolds) whose homotopy group \pi_n(M) is not finitely generated for some n >= 2.
- **WHY:** For any Lie group G, \pi_n(G) is finitely generated for all n >= 1 (and \pi_2(G) is trivial), which forces \pi_2(G/H) to embed into \pi_1(H) (isomorphic to \pi_1 of a maximal compact subgroup of the identity component of H) and forces \pi_n(G/H) to be finitely generated for all n >= 2. Any manifold with infinitely generated \pi_n (n >= 2) violates this obstruction and cannot be G/H.
- **PROOF:** The connected sum of two copies of S^1 x S^2 retracts onto a punctured S^1 x S^2 (homotopy equivalent to S^1 \vee S^2), whose universal cover is homotopy equivalent to an infinite wedge of S^2 spheres, giving an infinitely generated \pi_2. ([source](https://mathoverflow.net/a/89352))

### `MATH-020` — differential_geometry (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat a simply connected smooth n-manifold M^n as a Lie group homogeneous space or biquotient if chi(M^n) < 0 or the sum of its Betti numbers exceeds 2^n.
- **WHEN:** Evaluating simply connected smooth n-manifolds M^n (such as multi-summand connected sums of CP^2, S^2 x S^2, or S^3 x S^3) for transitive Lie group actions.
- **WHY:** Every connected Lie group is rationally homotopy equivalent to a product of odd-dimensional spheres, so the long exact homotopy sequence forces any simply connected homogeneous space or biquotient to be rationally elliptic (finite-dimensional total rational homotopy), which requires nonnegative Euler characteristic and total Betti-number sum <= 2^n.
- **PROOF:** Connected sums of more than two CP^2 or S^2 x S^2 factors, or several S^3 x S^3 factors, violate rational ellipticity (chi < 0 or sum of Betti numbers > 2^n) and cannot be homogeneous spaces or biquotients. ([source](https://mathoverflow.net/a/89359))

### `MATH-021` — differential_topology (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT attempt to construct a nontrivial or transitive compact Lie group action on a compact smooth spin manifold of dimension 4k whose A-hat-genus is nonzero.
- **WHEN:** Analyzing compact smooth spin manifolds of dimension 4k (such as certain 4-manifolds) with A-hat(M) != 0 for compact Lie group symmetries or homogeneous space structures.
- **WHY:** Applying the Atiyah-Bott Lefschetz fixed-point theorem to spin 4k-manifolds shows that a nonzero A-hat-genus topologically obstructs every nontrivial compact Lie group action, forcing any compact Lie symmetry to be trivial and ruling out homogeneous realizations.
- **PROOF:** Atiyah and Hirzebruch ("Spin Manifolds and Group Actions") proved via Atiyah and Bott's Lefschetz fixed point theorem that any compact smooth spin 4k-manifold with nonzero A-hat-genus admits no nontrivial compact Lie group action, let alone a transitive one. ([source](https://mathoverflow.net/a/89358))

### `MATH-023` — epistemic_logic (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT formulate the surprise exam conditions inside an Aumann partition knowledge model expecting a consistent state space.
- **WHEN:** When representing knowledge via a partition Pi over finite exam dates Omega = {1, 2, ..., T} where an agent knows event E at omega iff pi(omega) subseteq E, while requiring both (1) the student never knows the exact exam date and (2) by date t the student knows if no exam occurred on {1, ..., t-1}.
- **WHY:** By (1), some cell pi(t) is not a singleton; letting t' = max pi(t) implies t' > t. By (2) at t', {1, ..., t'-1} is a union of partition cells containing t, forcing pi(t) subseteq {1, ..., t'-1} and contradicting t' in pi(t).
- **PROOF:** If pi(t) is non-singleton with maximum element t' > t, condition (2) makes {1,...,t'-1} a union of Pi-cells containing t, forcing pi(t) subseteq {1,...,t'-1} and contradicting t' in pi(t). ([source](https://math.stackexchange.com/a/97344))

### `MATH-024` — Field Theory / Model Theory (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT apply the Cantor-Bernstein theorem (mutual injective embeddings imply isomorphism) to algebraic structures such as fields.
- **WHEN:** Fields K of infinite transcendence degree (such as \overline{\mathbb{Q}(x_1, x_2, ...)} or \mathbb{C}) compared against their pure transcendental extensions K(t).
- **WHY:** Mutual homomorphic injections preserve cardinality without preserving algebraic invariants: K embeds into K(t) by inclusion and K(t) embeds into K by mapping t to a transcendental element (shifting generators x_i -> x_{i+1}), yet K is algebraically closed while K(t) is not, precluding any field isomorphism.
- **PROOF:** The fields K = \overline{\mathbb{Q}(x_1, x_2, ...)} (or \mathbb{C}) and K(t) embed into each other, yet they are not isomorphic. ([source](https://mathoverflow.net/a/29076))

### `MATH-025` — fluid_transport_pdes (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT treat spherical travelling wave patch solutions of the 3D Transport-Stokes system as dynamically stable under measure perturbations or surface deformations.
- **WHEN:** Analyzing or simulating spherical travelling wave solutions or axisymmetric perturbed patches of the Transport-Stokes system in R^3.
- **WHY:** A scaling argument renders spherical travelling waves unstable among probability measures in both the Wasserstein metric and L^1 norm, and linearized contour dynamics around perturbed surfaces admits positive eigenvalues that drive exponential growth of deformations.
- **PROOF:** arXiv:2311.14555v4 ("On the instability of travelling wave solutions for the transport-Stokes equation") proves instability in the Wasserstein metric and L^1 norm via a scaling argument, finds positive eigenvalues in the linearized axisymmetric contour-dynamics system, and reproduces the instability via FreeFem FEM simulations. ([source](http://arxiv.org/abs/2311.14555v4))

### `MATH-030` — Group Theory (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT infer that a group is abelian from the fact that every one of its subgroups is normal.
- **WHEN:** Non-abelian groups (specifically Hamiltonian/Dedekind 2-groups like Q_8) where every proper non-trivial subgroup either lies in the center or has index 2.
- **WHY:** Universal subgroup normality only forces conjugates of every element to remain in its generated cyclic subgroup, which holds whenever every proper non-trivial subgroup is central ({1, a^2} in Q) or has index 2 (<a>, <b>, <ab> in Q), even though generators fail to commute.
- **PROOF:** The quaternion group Q = <a, b | a^4 = 1, a^2 = b^2, ab = ba^3> is non-abelian (ab = ba^3 != ba), yet all of its subgroups are normal. ([source](https://mathoverflow.net/a/29031))

### `MATH-031` — Group Theory / Semigroup Theory (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a cancellative monoid embeds into a group once multiplication is noncommutative.
- **WHEN:** Noncommutative cancellative monoids whose defining relations entail additional equations under formal inversion that are not derivable in the monoid.
- **WHY:** Unlike the commutative case (where fraction construction always works), embedding <a, b, c, d, x, y, u, v : ax = by, cx = dy, au = bv> into a group forces cu = (cx)(y^-1 b^-1)(au) = dy y^-1 b^-1 bv = dv via inverses, an identity that cannot be derived inside the cancellative monoid itself.
- **PROOF:** Malcev's cancellative monoid <a, b, c, d, x, y, u, v : ax = by, cx = dy, au = bv> does not embed into any group. ([source](https://mathoverflow.net/a/29076))

### `MATH-042` — joint_risk_neutral_bounds (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT compute bounds on crash probability and conditional/unconditional crash loss separately one factor at a time and combine them into joint crash scenarios.
- **WHEN:** Constructing feasible risk-neutral crash probability and conditional depth regions from weekly SPX put bid-ask quotes.
- **WHY:** Factor-by-factor marginal bounds combine into probability-loss pairs that no single valid risk-neutral distribution pricing all quotes inside their spreads can simultaneously realize, leaving over a third of the marginal box infeasible.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): across 2013–2023 weekly SPX cross sections, joint linear-program bounds exclude a median 36.6% of the benchmark area formed from separate probability and unconditional-loss bounds (adjusted for 0 <= L <= Kp in probability-depth coordinates). ([source](http://arxiv.org/abs/2607.25353v5))

### `MATH-043` — lie_groups (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a Lie group G acting transitively and effectively on a compact 2-surface S^2_g of genus g >= 2 can have a proper normal subgroup K that acts non-transitively.
- **WHEN:** Testing whether a compact 2-dimensional surface S^2_g (genus g >= 2) can be realized as a homogeneous space G/H under any smooth effective Lie group action (without assuming G acts by isometries).
- **WHY:** Any proper normal subgroup K of G that does not act transitively on S^2_g must have 1-dimensional orbits K/(K intersect H) = S^1, forcing the quotient G/K to also be 1-dimensional and therefore a circle, which cannot project onto a higher-genus surface S^2_g.
- **PROOF:** If G/H = S^2_g with effective G-action and proper non-transitive normal K, then K/(K intersect H) = S^1 forces G/K = S^1, which is impossible for higher-genus surfaces S^2_g (reducing G to a simple Lie group, ruled out topologically). ([source](https://mathoverflow.net/a/89359))

### `MATH-044` — linear_programming_option_bounds (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT approximate option-implied crash bounds on an arbitrary price grid when a strict quote interior condition holds across finitely many quoted strikes and a crash threshold.
- **WHEN:** Formulating linear programs to bound portfolios of threshold digital and put options from discrete strike quotes under strict quote interior conditions.
- **WHY:** Introducing an arbitrary price grid adds discretization error and forfeits exact static super-/sub-replication certificates, whereas partitioning directly at the quoted strikes and threshold yields an exact finite linear system projection.
- **PROOF:** Paper "The Risk-Neutral Crash Frontier: Sharp Joint Bounds on Crash Probability and Conditional Depth from Option Bid-Ask Quotes" (arXiv:2607.25353v5): proves that partitioning at the quoted strikes and threshold represents the closed joint set as the exact projection of a finite linear system with no price grid, certified by static super- and sub-replicating portfolios of cash, forward, and quoted options. ([source](http://arxiv.org/abs/2607.25353v5))

### `MATH-048` — Noncommutative Ring Theory (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat the Noetherian property as left-right symmetric in noncommutative rings, or infer left-Noetherianity from right-Noetherianity.
- **WHEN:** Noncommutative matrix or subring constructions where distinct rings (such as \mathbb{Z} and \mathbb{Q}) act on the left and right of an off-diagonal entry.
- **WHY:** Right multiplication on the upper-right \mathbb{Q} entry scales by \mathbb{Q} (collapsing any nonzero entry to all of \mathbb{Q}), whereas left multiplication scales it only by \mathbb{Z}, permitting infinite strictly ascending chains of \mathbb{Z}-submodules of \mathbb{Q} as left ideals while right ideals remain finitely generated.
- **PROOF:** Lance Small's ring of 2x2 upper-triangular matrices [[a, b], [0, c]] with a in \mathbb{Z} and b, c in \mathbb{Q} is right Noetherian but not left Noetherian. ([source](https://mathoverflow.net/a/29016))

### `MATH-061` — numerical_pdes_mhd (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT allow even slight violations of the discrete divergence-free (DDF) condition in 2D conservative finite volume or discontinuous Galerkin (DG) Lax-Friedrichs schemes for ideal MHD, and do NOT assume the standard Euler Lax-Friedrichs positivity-splitting property holds for ideal MHD.
- **WHEN:** Solving 2D (or 3D) ideal magnetohydrodynamics (MHD) equations with conservative finite volume or discontinuous Galerkin schemes using Lax-Friedrichs (LF) flux on uniform Cartesian meshes.
- **WHY:** The standard LF splitting property fails for ideal MHD; positivity of density and pressure holds only through generalized LF splitting properties whose admissible states are tightly coupled to the DDF condition, so even a minor DDF violation breaks pressure positivity.
- **PROOF:** arXiv:1802.02278v2 ("Positivity-Preserving Analysis of Numerical Schemes for Ideal Magnetohydrodynamics") establishes generalized LF splitting properties coupled to the DDF condition and confirms in 2D numerical experiments that even slightly violating the proposed DDF condition causes failure to preserve pressure positivity. ([source](http://arxiv.org/abs/1802.02278v2))

### `MATH-062` — numerical_pdes_mhd (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT run first-order or high-order Lax-Friedrichs ideal MHD schemes without sufficient numerical viscosity, nor high-order schemes without a positivity-preserving (PP) limiter satisfying the generalized LF splitting conditions.
- **WHEN:** Integrating 1D or 2D ideal MHD equations with conservative finite volume or DG schemes using Lax-Friedrichs flux near low-density or low-pressure states.
- **WHY:** Insufficient numerical viscosity or un-limited high-order polynomial reconstructions violate the admissible state set required by generalized LF splitting, producing unphysical negative density or pressure.
- **PROOF:** arXiv:1802.02278v2 ("Positivity-Preserving Analysis of Numerical Schemes for Ideal Magnetohydrodynamics") proves positivity preservation in 1D/2D for first-order LF schemes only with proper numerical viscosity and for arbitrarily high-order schemes only under conditions enforced by a PP limiter. ([source](http://arxiv.org/abs/1802.02278v2))

### `MATH-068` — probability_theory (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume one independent simple random walker on Z^d will ever hit a site previously visited by another walker (the "perfume property") when d >= 5.
- **WHEN:** Modeling delayed path intersection (whether one random walk trace intersects the historical trace of another independent walk) on Z^d in dimension d >= 5.
- **WHY:** While delayed trace intersection survives transience in dimensions 3 and 4 (occurring infinitely often), the threshold is exactly d <= 4; at d >= 5 the lattice dimensionality is high enough that two independent walk paths have positive probability of remaining completely disjoint forever.
- **PROOF:** The perfume property (one walker hitting a site previously visited by the other infinitely often) holds on Z^d if and only if d = 1, 2, 3, or 4; on Z^5 there is a positive probability the two walkers never cross each other's historical path. ([source](https://mathoverflow.net/a/181058))

### `MATH-079` — spectral_stability_evans_function (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT use naive direct shooting along multi-dimensional stable and unstable manifolds without exterior algebra when evaluating the Evans function for oscillatory edge bifurcations of gap solitary waves.
- **WHEN:** Computing discrete eigenvalues detaching from continuous-spectrum edges (edge bifurcations) via the Evans function for linearized spinor systems or optical coupled-mode gap solitons.
- **WHY:** Shooting along multi-dimensional stable and unstable manifolds without exterior-algebra stabilization suffers numerical instability and risks generating spurious unstable eigenvalues near continuous-spectrum edges.
- **PROOF:** arXiv:nlin/0408025v1 ("A robust numerical method to study oscillatory instability of gap solitary waves") shows that formulating the Evans-function shooting algorithm with exterior algebra enables stable shooting along multi-dimensional stable and unstable manifolds without producing spurious unstable eigenvalues at continuous-spectrum edges. ([source](http://arxiv.org/abs/nlin/0408025v1))

### `MATH-083` — order_theory_antichain_partitions (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a partial order with no infinite antichains admits a chain C and an antichain partition whose every part meets C.
- **WHEN:** When working with infinite partial orders, even if the poset is countable and scattered (contains no suborder isomorphic to ℚ).
- **WHY:** Hollom's counterexample P_5 on ℕ³ has no infinite antichains and no ℚ-suborder, yet for every chain C infinitely many levels intersect C finitely (exists_finite_intersection), blocking any spinal map from P_5 to C whose fibers are all antichains.
- **PROOF:** AharoniKorman.lean: Hollom's partial order P_5 on ℕ³ (Hollom.no_infinite_antichain, exists_partition_iff_nonempty_spinalMap) ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/AharoniKorman.lean))

### `MATH-092` — finite_group_scheme_torsion (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT apply Deligne's theorem that a finite locally free group scheme of order n is killed by n to non-commutative group schemes.
- **WHEN:** When working with non-commutative finite locally free group schemes or Hopf algebras over a base ring where n = 0 but divisors of n are nonzero.
- **WHY:** Over R = ℤ[a, b]/(a³, b³, a²b + 2) (where 4 = 0 but 2 ≠ 0), the rank-4 coordinate Hopf algebra A = R[U, V]/(U² - abU + b²V, V² - a²V) with Δ(U) = U ⊗ 1 + λ ⊗ U has 4th convolution power sending U to (1 + λ + λ² + λ³)·U = 2bUV ≠ 0 (requiring the 8th power to vanish).
- **PROOF:** GrothendieckPower.lean: GrothendieckPower.R, GrothendieckPower.A, and GrothendieckPower.instHopfAlgebra ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/GrothendieckPower.lean))

### `MATH-134` — sierpinski_q_homeomorphism_collapse (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat prime-specific p-adic completions, arithmetic progressions, or finite powers of countable spaces as topological invariants distinguishing spaces from Q
- **WHEN:** When comparing countable metrizable spaces without isolated points such as Z with the Furstenberg topology, Z with the p-adic topology, Q, or Q x Q
- **WHY:** Because Sierpinski's theorem proves every countably infinite regular second-countable (or metrizable) space with no isolated points is homeomorphic to Q, the Furstenberg topology, all p-adic topologies on Z across distinct primes p, and Q x Q are mutually homeomorphic even though their metric completions and algebraic structures differ.
- **PROOF:** Rational numbers Q / Furstenberg and p-adic topologies on Z (pi-Base S000027; Counterexamples #30, #58, #59 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000027))

### `MATH-137` — anderson_kadec_banach_collapse (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume topological homeomorphism preserves Banach-space isomorphism, Hilbert inner-product structure, or Lp duality in infinite dimensions
- **WHEN:** When classifying infinite-dimensional separable Banach or Frechet spaces up to homeomorphism rather than linear isomorphism
- **WHY:** By the Anderson-Kadec theorem, R^omega, l^2, all sequence spaces l^p and function spaces L^p([0,1]) for 1 <= p < infinity, and C([0,1]) with the sup norm are all mutually homeomorphic, destroying all topological distinctions between Hilbert, reflexive, and non-reflexive Banach spaces.
- **PROOF:** Countable product of reals R^omega / Anderson-Kadec theorem (pi-Base S000030; Counterexample #36 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000030))

### `MATH-138` — infinite_dim_sphere_ball_homeomorphism (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER extrapolate finite-dimensional compactness, boundary, or sphere-homotopy distinctions to the unit ball, unit sphere, or half-space of l^2
- **WHEN:** When reasoning topologically about the unit sphere, closed unit ball, closed upper half-space, or cone over R^omega in separable infinite-dimensional Hilbert space l^2
- **WHY:** Unlike R^n where spheres and closed balls are compact and half-spaces retain a topological boundary, the unit sphere of l^2, closed unit ball of l^2, closed upper half-space {x_1 >= 0}, subspace with infinitely many nonzero entries, and cone over R^omega are all homeomorphic to R^omega itself, hence non-compact, contractible, and boundaryless up to homeomorphism.
- **PROOF:** Countable product of reals R^omega / Unit sphere, closed unit ball, and half-space of l^2 (pi-Base S000030; Bessaga-Pelczynski Ch. VI) ([source](https://topology.pi-base.org/spaces/S000030))

### `MATH-139` — kc_product_failure_weak_hausdorff (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume the KC property (every compact subset is closed) is preserved under finite products, or that Weak Hausdorff implies KC
- **WHEN:** When taking the Cartesian square X x X of a compact KC space X that fails to be Hausdorff, such as Q* = Q U {infinity}
- **WHY:** The diagonal Delta = {(x,x) : x in Q*} is homeomorphic to Q* and therefore compact in Q* x Q*, yet a space is Hausdorff if and only if its diagonal is closed in its square; because Q* is non-Hausdorff, Delta is a non-closed compact subset of Q* x Q*, breaking KC while remaining Weak Hausdorff.
- **PROOF:** Square of one-point compactification of Q (pi-Base S000031; Weak Hausdorff space not KC) ([source](https://topology.pi-base.org/spaces/S000031))

### `MATH-144` — topology_altered_long_ray_regularity (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that a Hausdorff (even Urysohn) extension of an open locally compact Hausdorff subspace by one point is regular (T3) or compact.
- **WHEN:** Attaching a point ∞ with neighborhoods U_α = {∞} ∪ ((ω₁ \ α) × (0,1)) that delete the boundary slice ω₁ × {0} of the long ray.
- **WHY:** Individual points ⟨β,t⟩ can be separated from ∞ by disjoint closed neighborhoods [0,⟨β+1,0⟩] and cl(U_{β+2}), so the space is Hausdorff and Urysohn (T2½). However, A = ω₁ × {0} is closed (its complement is (ω₁ × (0,1)) ∪ {∞}), and any open set V ⊇ A must contain intervals (⟨α,0⟩, ⟨α,ε_α⟩) for every α < ω₁, which intersect every neighborhood U_γ of ∞ at ⟨γ, ε_γ/2⟩, preventing separation of ∞ from A by disjoint open sets and breaking regularity (T3).
- **PROOF:** Altered long ray / Altered long line (pi-Base space S000040, Counterexample #47 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000040))

### `MATH-146` — topology_lexicographic_square_path_connectedness (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that a compact, connected, Hausdorff, and first-countable space is path-connected, even when every point has a countable neighborhood basis.
- **WHEN:** Assuming first-countability plus compact connected Hausdorffness guarantees arcwise or path connectedness on non-separable linear continua.
- **WHY:** Any continuous path γ: [0,1] → [0,1]²_lex from (0,0) to (1,1) has a connected image in a linear order and must therefore contain all of [0,1]². Because [0,1] is separable, its continuous image γ([0,1]) would have to be separable, contradicting the uncountable pairwise disjoint family of nonempty open sets {{x} × (0,1) : x ∈ [0,1]} and making it impossible to join (0,0) to (1,1) by a path.
- **PROOF:** Lexicographically ordered unit square [0,1]² (pi-Base space S000041, Counterexample #48 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000041))

### `MATH-163` — ring_theory_epimorphisms (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume an epimorphism in the category of rings must be a surjective homomorphism.
- **WHEN:** Working with categorical epimorphisms (right-cancellable morphisms) in the category of unital rings.
- **WHY:** The inclusion of the integers into the rationals is a non-surjective epimorphism because any two ring homomorphisms out of the rationals that agree on the integers must assign identical inverses to nonzero integers and therefore coincide everywhere.
- **PROOF:** Inclusion Z -> Q in the category of unital rings (MathOverflow: Counterexamples in algebra?) ([source](https://mathoverflow.net/questions/29006/counterexamples-in-algebra))

### `MATH-164` — incompressible_euler_weak_solutions (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume L^2 weak solutions to the 2D incompressible Euler equations are unique or preserve zero initial data.
- **WHEN:** Analyzing weak solutions u(x,t) in L^2(R^2 x R) to the 2D incompressible Euler PDE without additional regularity or admissibility criteria.
- **WHY:** Without stronger regularity constraints, weak solutions can spontaneously nucleate from rest and vanish again: Scheffer constructed a nontrivial L^2 weak solution to 2D incompressible Euler with compact support inside |x|^2 + |t|^2 <= 1, meaning u is identically zero for t < -1, becomes nonzero around t = 0, and vanishes identically again for t > 1.
- **PROOF:** V. Scheffer, "An inviscid flow with compact support in space-time", Journal of Geometric Analysis, vol. 3 (1993), pp. 343-401 ([source](https://mathoverflow.net/questions/68680/counterexamples-in-pde))

### `MATH-165` — discrete_geometry_cube_tilings (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER extrapolate low-dimensional face-sharing guarantees in unit-cube tilings of R^n to dimensions n >= 8.
- **WHEN:** Studying Keller's conjecture or assuming any tiling of R^n by unit cubes must contain two cubes sharing a full (n-1)-dimensional face.
- **WHY:** Dimension-dependent obstructions change qualitatively at dimension 8: every unit-cube tiling of R^n contains a face-sharing pair for all n <= 6 (and for n = 7 via the 2019 computer-assisted proof arXiv:1910.03740), yet Keller's conjecture fails for all n >= 8, where tilings exist with no two cubes sharing a full face.
- **PROOF:** Disproof of Keller's conjecture for n >= 8 vs affirmative resolution for n <= 7 (arXiv:1910.03740; MathOverflow: Results true in a dimension and false for higher dimensions) ([source](https://mathoverflow.net/questions/180846/results-true-in-a-dimension-and-false-for-higher-dimensions))

### `MATH-166` — algebraic_topology_singular_homology (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume the singular homology groups H_k(X) of a compact subset X of R^{n+1} vanish for k > n + 1 when n >= 2.
- **WHEN:** Computing singular homology of non-manifold or infinitely wild compact subspaces embedded in Euclidean space R^{n+1} with n >= 2.
- **WHY:** Local topological wildness at an accumulation point breaks dimensional vanishing bounds: the n-dimensional Hawaiian earring H_n = union_{k=1}^infty S(k) in R^{n+1} (spheres of radius 1/(2k) centered at (1/(2k))e_1) for n >= 2 is compact yet possesses nonzero singular homology in arbitrarily high dimensions.
- **PROOF:** Barratt and Milnor, "An Example of Anomalous Singular Homology" (n-dimensional Hawaiian earring in R^{n+1}, n >= 2) ([source](https://mathoverflow.net/questions/189323/can-a-subset-of-the-plane-have-nontrivial-h-2-or-pi-2))

### `MATH-167` — differential_equations_riemann_hilbert (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a conjecture or PDE existence result proven generically (on a dense G_delta set) or in dimension 2 holds for all n >= 3.
- **WHEN:** Solving the Riemann-Hilbert problem (constructing a Fuchsian system w' = A(z)w on the Riemann sphere with prescribed poles a_j and monodromy) in rank n >= 3.
- **WHY:** Counterexamples can reside on a positive-codimension locus missed by generic arguments: Plemelj (1908) proved existence for generic monodromy, and existence holds for n = 2 or whenever at least one monodromy matrix is diagonalizable, yet Bolibrukh (1989) constructed a 3 x 3 counterexample with m = 4 singularities (and counterexamples exist for every n >= 3) where no Fuchsian system realizes the monodromy.
- **PROOF:** A. A. Bolibrukh, "The Riemann-Hilbert problem on the complex projective line", Mat. Zametki 46 (1989), no. 3, 118-120 ([source](https://mathoverflow.net/questions/368606/counterexamples-against-all-odds))

### `MATH-169` — differential_topology_sards_theorem (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER apply Sard's theorem to conclude that the critical values of a C^1 function f: R^2 -> R have Lebesgue measure zero.
- **WHEN:** Working with maps f: R^n -> R^m whose smoothness falls below the Sard threshold C^k with k > max(n - m, 0), specifically C^1 maps from R^2 to R.
- **WHY:** Because the Koch curve parametrization kappa: [0,1] -> K subset R^2 is alpha-Holder with alpha = log(3)/log(4) < 1, its inverse phi: K -> [0,1] is (1/alpha)-Holder with exponent > 1 and satisfies |phi(x) - phi(y)| = o(|x - y|) uniformly on K. By the C^1 Whitney extension theorem with the zero gradient field on K, phi extends to a C^1 map f: R^2 -> R whose critical points include all of K and whose critical values contain the full interval [0,1] of positive measure.
- **PROOF:** Whitney C^1 extension of the inverse Koch curve parametrization (MathOverflow: A counterexample for Sard's theorem in C^1 regularity) ([source](https://mathoverflow.net/questions/258141/a-counterexample-for-sards-theorem-in-c1-regularity))

### `MATH-170` — group_theory_commensurability (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a subgroup K of finite index in both H_1 and H_2 contains a finite-index subgroup simultaneously normal in both H_1 and H_2.
- **WHEN:** Analyzing a commensurated pair of subgroups H_1, H_2 inside an ambient group G with K <= H_1 intersect H_2 of finite index in each.
- **WHY:** Although each H_i alone admits a finite-index normal core of K in H_i, intersecting cores across both groups forces normality in the generated group <H_1, H_2>. In the simple group G = PSL_d(Q_p), taking maximal open profinite subgroups H_1 = PSL_d(Z_p) and a distinct conjugate H_2 = H_1^g yields finite-index K = H_1 intersect H_2 in both, yet <H_1, H_2> = G is simple, so K contains no nontrivial normal subgroup of <H_1, H_2>.
- **PROOF:** Maximal compact open subgroups H_1 = PSL_d(Z_p) and H_2 = H_1^g in simple PSL_d(Q_p) (MathOverflow: Existence of simultaneously normal finite index subgroups) ([source](https://mathoverflow.net/questions/34592/existence-of-simultaneously-normal-finite-index-subgroups))

### `MATH-175` — control_systems_causality (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER infer the absence of causal influence from zero correlation when observing an actively controlled or regulated system.
- **WHEN:** Evaluating observational correlations involving a state variable maintained near a target setpoint by a controller.
- **WHY:** Successful regulation requires strong causal actuation to cancel external disturbances and hold the target variable constant; because a constant quantity has zero variance, its correlation with both the disturbances and the control inputs driving it vanishes precisely because causality is active.
- **PROOF:** Feedback-controlled system counterexample where active regulation holds the output constant and drives correlation with its causal drivers to zero ([source](https://stats.stackexchange.com/questions/221936/does-no-correlation-imply-no-causality))

### `MATH-182` — model_selection_cv (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER use leave-one-out cross-validation (LOO-CV) for consistent true-model selection or causal mechanism discovery.
- **WHEN:** Using cross-validation to select variables for recovering the true linear data-generating model rather than minimizing prediction error.
- **WHY:** LOO-CV is asymptotically equivalent to AIC (Stone 1977) and optimizes predictive efficiency rather than model-selection consistency, whereas consistent linear model selection requires leave-k-out CV with k/n -> 1 as n -> infinity (Shao 1993); furthermore, even consistent CV only identifies predictive correlation, not causal direction.
- **PROOF:** Stone (1977) LOO-CV/AIC asymptotic equivalence vs. Shao (1993) "Linear Model Selection by Cross-Validation" requiring k/n -> 1 ([source](https://stats.stackexchange.com/questions/3893/can-cross-validation-be-used-for-causal-inference))

### `MATH-183` — causal_faithfulness (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER deduce zero interventional effect P(Y | do(X)) = P(Y) from exact marginal statistical independence P(Y | X) = P(Y).
- **WHEN:** Testing whether X causes Y by checking marginal statistical independence in a multivariate normal structural system with confounders.
- **WHY:** A direct causal effect X -> Y of strength b and a backdoor path X <- Z -> Y of product ac can cancel exactly so Cov(X, Y) = b - ac = 0; under joint normality this yields exact independence P(Y | X) = P(Y) even though intervening on X shifts the mean via E[Y | do(X=x)] = bx.
- **PROOF:** Multivariate normal unfaithfulness counterexample (a=0.2, b=0.1, c=0.5 yielding Cov(x,y) = b - ac = 0 while E[Y|do(x)] = 0.1x) ([source](https://stats.stackexchange.com/questions/357255/does-statistical-independence-mean-lack-of-causation))

### `MATH-185` — causal_mediation_identification (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER use standard regression to decompose direct and indirect causal effects when unobserved subject differences confound both the mediator and the outcome.
- **WHEN:** Analyzing observational mediation problems with three variables where unmeasured traits plausibly drive both mediator selection and final outcome.
- **WHY:** Conditioning on the mediator opens confounding paths through unmeasured applicant differences that jointly affect department choice and admission probability, rendering direct and indirect effect decompositions unidentifiable and misleading policy.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) on 1970s graduate admissions gender discrimination, showing standard regression estimates the total effect but cannot separate direct and indirect effects due to unobserved applicant confounders. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-197` — fork_deconfounding_independent_noise (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expect conditioning on common cause Z to deconfound a causal fork (X <- Z -> Y) unless X and Y possess independent unexplained noise variation (E_X, E_Y).
- **WHEN:** Stratifying by common cause Z in a causal fork to isolate and test the conditional independence or direct effect between X and Y.
- **WHY:** Stratifying by Z works by isolating independent residual variation from E_X and E_Y; if X and Y were deterministic copies of Z without independent noise, conditioning on Z would collapse all variation in X and make deconfounding impossible.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) adding independent error nodes E_X and E_Y to the fork DAG and explaining that independent variation within levels of Z is what allows analyses to deconfound X and Y. ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-201` — generalized_linear_models_interactions (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat predictors in an additive generalized linear model as non-interacting on the outcome scale when any predictor can push predictions toward 0 or 1.
- **WHEN:** When specifying or interpreting multi-predictor generalized linear models that omit explicit product interaction terms in the linear predictor.
- **WHY:** Even without explicit product terms in the linear predictor, passing the additive sum through a bounded non-linear link couples all predictors: once one variable pushes the expected outcome toward 0 or 1, the marginal effect of every other predictor is compressed toward zero.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): explains that a structural feature of GLMs is that all predictor variables interact automatically because any variable pushing the probability toward 0 or 1 alters the effect of every other predictor. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-204` — causal_inference_collider_bias (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER stratify or condition on a mediating choice variable (like department D or police stop Z) to isolate direct discrimination when an unobserved confound U affects both mediator and outcome.
- **WHEN:** When attempting to estimate a direct causal effect (e.g., gender bias in admissions or ethnic bias in police assault) by adjusting for an intermediate selection step (department choice or police stop) while ability or suspicion U is unmeasured.
- **WHY:** The mediator is a collider on the path from exposure to unobserved confound to outcome (G -> D <- U -> A); conditioning on the collider opens a non-causal backdoor path through U, inducing spurious correlation between G and U that offsets and hides true direct discrimination.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): proves via the grad admissions simulation (G -> D <- U -> A with 20% discrimination in Dept 2) and policing assault DAG (X -> Z <- U -> Y with unobserved 'acting suspicious' U) that conditioning on D or Z opens a non-causal collider path that masks real discrimination. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-205` — causal_inference_estimand_selection (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT abandon estimating the total causal effect of an exposure just because a mediator-to-outcome path is confounded by an unmeasured variable U.
- **WHEN:** When deciding which causal estimand is identifiable from observational data where an unmeasured variable U confounds a mediator-to-outcome edge (D -> A).
- **WHY:** While the direct effect requiring stratification on D is ruined by collider bias through U, the unstratified model leaves the collider D closed; trying to 'control for everything' destroys an identifiable total-effect estimate by activating the unobserved confound.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): shows that even though unobserved ability U confounds the D -> A relationship, Model 1 (which omits D) still accurately estimates the total causal effect of gender G, whereas Model 2 (stratifying on D) becomes confounded. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-206` — causal_inference_compensatory_selection (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT conclude a stratum is free of discrimination merely because disadvantaged-group members inside that stratum achieve high or equal success rates.
- **WHEN:** When comparing conditional outcome rates across subgroups inside a selective institution, department, or pipeline where applicants self-select based on private knowledge of their own qualifications.
- **WHY:** When disadvantaged individuals expect discrimination and only enter if they possess unusually high unmeasured ability U, the stratum's disadvantaged cohort is positively selected on U; their elevated ability compensates for the discrimination penalty and hides it in conditional averages.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): demonstrates that in Dept 2 (which imposes a 20% penalty on gender 1), high-ability gender-1 applicants still apply thinking they can overcome the barrier, making their average unobserved ability U higher than gender-2 applicants and raising their observed admission rate enough to mask the penalty. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-220` — fri_proximity_gaps (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER size FRI, DEEP-FRI, STIR, or WHIR query and grinding parameters assuming the strong proximity gaps conjecture up to capacity 1 - rho.
- **WHEN:** When selecting code rate rho, field size, and query counts for Reed-Solomon proximity-based STARKs.
- **WHY:** Near list-decoding capacity, list sizes can blow up exponentially instead of polynomially, invalidating aggressive conjectured soundness margins.
- **PROOF:** Diamond & Gruen (ePrint 2025/2010) and Crites & Stewart (ePrint 2025/2046) formally disproved strong Reed-Solomon proximity gaps conjectures up to capacity. ([source](https://ethresear.ch/t/when-lists-go-super-saiyan-a-numerical-example-above-the-elias-bound/23533))

### `MATH-221` — randomized_trial_forensics (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat near-identical baseline group means in a randomized controlled trial's Table 1 as proof of rigorous randomization.
- **WHEN:** Screening Table 1 baseline patient characteristics (age, height, weight) across randomized arms in clinical trials.
- **WHY:** True random allocation yields uniformly distributed P-values across baseline comparisons; fabricated tables systematically over-suppress variance to look balanced or over-disperse means, clustering combined trial P-values abnormally close to 0 or 1.
- **PROOF:** In Carlisle (2017, Anaesthesia 72(8):944-952, PMID 28580651) across 5,087 RCTs (72,261 means of 29,789 variables), 43% (31/72) of subsequently retracted trials had combined baseline P-values within 0.05 of 0 or 1 (vs. 10% expected, p = 1.03e-10), and 43 unretracted trials exhibited probabilities under 1 in 10^15. ([source](https://pubmed.ncbi.nlm.nih.gov/28580651/))

### `MATH-222` — statistical_forensics (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER declare data fabrication solely from a single trial's extreme Carlisle-Stouffer-Fisher Table 1 P-value without modeling variable correlation and stratification.
- **WHEN:** Applying Stouffer-Fisher P-value combination to published Table 1 summary statistics to flag suspected RCT fraud.
- **WHY:** Anthropometric and clinical baseline variables are correlated rather than independent, and stratified or minimized randomization intentionally reduces between-arm variance, producing extreme combined P-values in honest trials.
- **PROOF:** Mascha, Vetter, & Pittet (2017, Anesth Analg 125(4):1381-1385, PMID 28786843) documented 10 structural limitations in Carlisle's single-trial method, showing correlated baseline variables, stratified/block randomization treated as simple randomization, and small P-value counts distort combined distributions and create false positives. ([source](https://pubmed.ncbi.nlm.nih.gov/28786843/))

### `MATH-231` — numerical_summation_precision (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER accumulate millions of same-scale terms sequentially in a low-precision (FP16 or FP32) accumulator assuming random-walk rounding yields O(1/sqrt(N)) accuracy.
- **WHEN:** When summing 10^6+ Monte Carlo samples, reduction tiles, or gradient micro-batches without pairwise summation, FMA compensation, or wider accumulators.
- **WHY:** Truncation error scales relative to the growing accumulator rather than individual summands, producing relative error O(ε·sqrt(N)) instead of O(ε·sqrt(log2 N)); in FP16, 4×10^6 additions reach 100% relative uncertainty.
- **PROOF:** Lafage (2020, arXiv:2012.02492v1, Section 3.4): demonstrates naive summation of 4×10^6 comparable terms suffers O(ε·sqrt(N)) relative error—yielding 100% relative uncertainty in an IEEE binary16 (FP16) accumulator and leaving at most 4 significant digits in single precision. ([source](https://arxiv.org/html/2012.02492v1))

### `MATH-232` — numerical_optimization_precision (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER expect numerical minimization of a smooth objective evaluated in precision ε to resolve the argmin x* to machine precision ε.
- **WHEN:** When running gradient-free search, line search, or scientific objective minimization in FP64, FP32, or FP16 and inspecting parameter coordinates.
- **WHY:** By Taylor's theorem around a non-degenerate minimum x0, f(x0 + h) differs from f(x0) by O(h^2); perturbations smaller than O(sqrt(ε)) fall below 1 ULP of f(x0) and become indistinguishable, halving the effective coordinate precision.
- **PROOF:** Lafage (2020, arXiv:2012.02492v1, Section 3.11): proves the unobservable coordinate floor δx0 ~ O(sqrt(ε)) restricts minimum localization to single precision when f is evaluated in double precision, half precision when evaluated in single precision, and fewer than 2 significant figures in FP16. ([source](https://arxiv.org/html/2012.02492v1))

### `MATH-234` — nonconvex_saddle_escape (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on unperturbed deterministic gradient descent with random initialization to escape strict saddle points in polynomial time.
- **WHEN:** When optimizing high-dimensional non-convex objectives with chained saddle points using vanilla GD without isotropic perturbation or negative-curvature steps.
- **WHY:** Although GD almost surely avoids strict saddles asymptotically, trajectories passing near the stable manifold of sequential saddles can hug near-zero gradient directions for exponentially many iterations in dimension d before negative curvature amplifies enough to escape.
- **PROOF:** Jin, Ge, Netrapalli, Kakade & Jordan (2019, arXiv:1902.04811v2, Section 3, p. 11, citing Du et al. 2017): shows that even on non-pathological smooth functions with natural random initialization, unperturbed GD takes exponential time to escape saddle points, whereas Perturbed GD (PGD) achieves O~(ℓ(f(x0)-f*)/ε^2) polylogarithmic-in-d complexity (Theorem 13). ([source](https://arxiv.org/pdf/1902.04811))

### `MATH-235` — accelerated_optimization_divergence (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume Polyak's Heavy-Ball momentum achieves acceleration or guaranteed convergence on general smooth strongly convex or PL functions using quadratic-tuned parameters.
- **WHEN:** When deploying constant-hyperparameter Heavy-Ball momentum with step sizes and momentum factors derived solely from quadratic condition-number formulas.
- **WHY:** Unlike convex quadratics where Heavy-Ball matches optimal eigenvalue damping, nonlinear curvature variations violate the integral quadratic constraints governing momentum stability, causing iterates to overshoot, lose acceleration, or outright diverge.
- **PROOF:** Gupta & Wojtowytsch (2025, arXiv:2410.08395v3, Section 1 Introduction, citing Lessard et al. 2016 and Goujaud et al. 2023): documents that Polyak's heavy-ball method does not generally achieve accelerated convergence for smooth strongly convex functions and may even diverge, and notes (citing Yue et al. 2023) that convexity cannot be weakened to the PL condition ||∇f||^2 >= 2μ(f - inf f) for acceleration. ([source](https://arxiv.org/html/2410.08395v3))

### `MATH-002` — algebra_exponents (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT evaluate a^(p/q) as (root_q(a))^p or root_q(a^p) directly from an unreduced even-denominator fraction when a < 0 (e.g., writing a^(6/10) = (root_10(a))^6 or root_10(a^6)).
- **WHEN:** When working under the real-exponent convention that permits a != 0 for rational exponents p/q possessing an odd-denominator equivalent representation.
- **WHY:** Although a^(6/10) is well-defined via its odd-denominator equivalent a^(3/5) = (root_5(a))^3, its unreduced even-denominator form makes root_10(a) undefined in the reals for a < 0 and makes root_10(a^6) erase the negative sign of a.
- **PROOF:** Under the odd-denominator convention, a^(3/5) = (root_5(a))^3 = a^(9/15) is valid, whereas writing a^(6/10) = (root_10(a))^6 or root_10(a^6) is invalid; one must first select an equivalent fraction with an odd denominator. ([source](https://math.stackexchange.com/a/1628806))

### `MATH-006` — causal_inference_survival_analysis (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT treat a post-treatment continuous mark variable as defined or meaningful on censored observations when identifying mark-specific causal effects on failure time.
- **WHEN:** Estimating or testing mark-specific treatment effects on failure time in censored survival data with a post-treatment continuous mark variable.
- **WHY:** Because the mark is generated after treatment and is undefined/not meaningful whenever the failure time is censored, including or conditioning on censored marks corrupts causal identification of the mark-specific treatment effect.
- **PROOF:** arXiv paper 'Causal inference for censored data with continuous marks' (arXiv:2601.01854v2) shows in potential-outcomes survival modeling and Antibody Mediated Prevention trial evaluations that marks observed post-treatment carry no valid meaning when failure time is censored, requiring explicit potential-outcomes identifying conditions. ([source](http://arxiv.org/abs/2601.01854v2))

### `MATH-010` — computational_complexity_lower_bounds (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do not treat full characterization of truthful mechanisms as a mandatory prerequisite before proving computational impossibility results in algorithmic mechanism design.
- **WHEN:** Proving query or polynomial-time lower bounds for truthful randomized or truthful-in-expectation mechanisms where characterization is intractable.
- **WHY:** Characterization of truthful mechanisms (especially truthful-in-expectation) is notoriously intractable and historically blocked impossibility proofs; direct hardness eliminates that bottleneck.
- **PROOF:** arXiv:1011.1830v1 ("An Impossibility Result for Truthful Combinatorial Auctions with Submodular Valuations") introduces a direct-hardness method that completely bypasses the characterization step, yielding the first lower bounds on polynomial-time truthful-in-expectation mechanisms. ([source](http://arxiv.org/abs/1011.1830v1))

### `MATH-019` — differential_equations (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT extrapolate a theorem proved for a dense G_delta (generic) or probability-1 set, or verified in dimension n = 2, to all instances when its proof relies on conditions that fail on a large-codimension subset.
- **WHEN:** Assessing global validity of conjectures in dimension n >= 3 whose positive proofs require mild regularity/diagonalizability conditions holding generically (dense G_delta or probability 1) or unconditionally in n = 2.
- **WHY:** Sufficiency conditions that hold on an open dense or probability-1 locus can fail simultaneously on a nonempty large-codimension stratum in higher dimensions (n >= 3), allowing genuine counterexamples that are invisible to generic-case and n = 2 analyses.
- **PROOF:** Josip Plemelj (1908) proved the Riemann-Hilbert problem for generic monodromy and it holds for n = 2, yet Andrei Bolibrukh (1989) constructed a 3 x 3 counterexample with m = 4 singularities, with counterexamples existing for every n >= 3. ([source](https://mathoverflow.net/a/368613))

### `MATH-027` — Geometric Measure Theory / Vector Calculus (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT evaluate the boundary integral in Green's theorem via classical arc-length parameterization on a fractal boundary of infinite length.
- **WHEN:** Planar regions bounded by pathological curves of infinite length that admit polygonal approximations, such as the interior of the Koch snowflake.
- **WHY:** Infinite boundary length makes direct line integration along the boundary curve undefined; recovering a boundary side requires defining it as a limit of integrals over polygonal approximations, which succeeds only for restricted classes of vector fields rather than all C^1 fields.
- **PROOF:** Harrison and Norton (1992, The Gauss-Green theorem for fractal boundaries, Duke Math. J. 67) extend Green's theorem to fractal boundaries like the Koch snowflake only via limits of polygonal approximations for restricted vector fields. ([source](https://mathoverflow.net/a/358608))

### `MATH-029` — geometry_measure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that small local perturbations to a shape or boundary leave its 2D arc length or 3D surface area bounded or close to the original.
- **WHEN:** When modifying a curve or surface inside an arbitrarily small box of side length d, or when inferring perimeter/surface area bounds from finite enclosed area/volume (such as the Koch snowflake).
- **WHY:** Arc length in 2D and surface area in 3D are not continuous with respect to small changes in shape. Inside any box of side d intersecting a boundary, inserting a scaled copy of y = sin^2(n*pi*x) (which traverses [0,1] n times on [0,1] for arc length >= 2n) achieves arbitrarily large arc length >= l while remaining visually identical outside the box and keeping enclosed area finite.
- **PROOF:** y = sin^2(n*pi*x) on [0,1] stays inside [0,1]x[0,1] with arc length >= 2n; scaling a curve of length l/d by d fits arc length >= l inside any d-by-d box without altering the shape outside it. ([source](https://math.stackexchange.com/a/2681236))

### `MATH-032` — group_theory_cryptanalysis (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT rely on an arbitrary or unknown sampling distribution over a finite group or subgroup to prevent an adversary from sampling a generating set.
- **WHEN:** Cryptographic hardness assumptions or homomorphic schemes whose security depends on hiding subgroup structure behind an arbitrary, unknown element-sampling distribution.
- **WHY:** Sampling elements from a finite (sub-)group with respect to an arbitrary, unknown distribution still yields generating sets with sufficient probability to satisfy the paper's quantum attack condition and break IND-CPA security.
- **PROOF:** "General Impossibility of Group Homomorphic Encryption in the Quantum World" (arXiv:1401.2417v2) proves a probability bound on sampling generating sets of finite (sub-)groups even when sampling follows an arbitrary, unknown distribution, enabling its general quantum attack. ([source](http://arxiv.org/abs/1401.2417v2))

### `MATH-036` — Homological Algebra / Module Theory (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a short exact sequence of modules or abelian groups splits merely because the first two terms are free or torsion-free.
- **WHEN:** Short exact sequences 0 -> A -> B -> C -> 0 over a non-field PID such as \mathbb{Z} where the middle term B is torsion-free and the quotient C has torsion.
- **WHY:** Splitting requires a section C -> B (equivalently B \cong A \oplus C), which cannot exist when C contains nonzero torsion (\mathbb{Z}/2\mathbb{Z}) and B is torsion-free (\mathbb{Z}), because every homomorphism from a torsion group into a torsion-free group maps every element to zero.
- **PROOF:** The short exact sequence 0 -> \mathbb{Z} -> \mathbb{Z} -> \mathbb{Z}/2\mathbb{Z} -> 0, where the first map is multiplication by 2, does not split. ([source](https://mathoverflow.net/a/29010))

### `MATH-049` — nonparametric_causal_estimation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT estimate or hypothesis-test continuous mark-specific causal effects using unsmoothed pointwise stratification at exact mark values.
- **WHEN:** Estimating causal effects on failure time while controlling a continuous post-treatment mark at specific point values or within an interval.
- **WHY:** Continuous marks leave observations sparse at any single exact mark value, causing unsmoothed pointwise estimators and standard pointwise critical values to fail asymptotically and invalidating hypothesis tests.
- **PROOF:** arXiv paper 'Causal inference for censored data with continuous marks' (arXiv:2601.01854v2) demonstrates in simulation studies and Antibody Mediated Prevention trial data that sparse observations at exact continuous marks require a local smoothing estimator and Gaussian approximation for test critical values. ([source](http://arxiv.org/abs/2601.01854v2))

### `MATH-064` — pde_constrained_optimization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT use explicit numerical differentiation of noisy trajectory data when identifying latent reduced-order dynamics for gradient-based time-dependent PDE-constrained optimization.
- **WHEN:** Learning parametric reduced-order latent dynamics from noisy trajectory data to compute direct-sensitivity or adjoint gradients for time-dependent PDE-constrained optimization.
- **WHY:** Explicit numerical differentiation amplifies measurement or simulation noise in training trajectories, corrupting the learned latent dynamics and degrading optimization sensitivity gradients, whereas weak-form identification integrates against test functions to remain noise-robust.
- **PROOF:** arXiv:2605.20639v1 ("Time-Dependent PDE-Constrained Optimization via Weak-Form Latent Dynamics") demonstrates on thermal radiative transfer, Vlasov-Poisson two-stream instability, and inviscid Burgers benchmarks that avoiding explicit trajectory differentiation via weak-form latent identification (WLaSDI) yields noise-robust surrogate dynamics and accurate optimal designs at up to 5 orders of magnitude speedup. ([source](http://arxiv.org/abs/2605.20639v1))

### `MATH-067` — probability_theory (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume two independent simple random walkers on the integer lattice Z^d will eventually meet at the same site simultaneously when d >= 3.
- **WHEN:** Modeling simultaneous collision or meeting times of two independent simple random walkers on Z^d for spatial dimension d >= 3.
- **WHY:** Guaranteed eventual meeting depends on the recurrence of random walks in dimension d <= 2; in d >= 3 the random walk is transient, allowing the two walkers to drift away with positive probability without ever occupying the same lattice site at once.
- **PROOF:** Recurrence of simple random walk guarantees two independent walkers meet on Z^2, whereas in Z^3 (and higher dimensions) simultaneous meeting fails. ([source](https://mathoverflow.net/a/181058))

### `MATH-075` — set_limits (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER compute the limiting state of a sequence of sets of uniquely identified objects by taking the limit of their cardinalities.
- **WHEN:** When elements have distinct identities and objects are continually added and removed over infinitely many steps (as in the Ross-Littlewood labeled-ball paradox where the count at each finite step grows).
- **WHY:** Because each object has a unique identity, the system state is a set rather than a scalar count, and cardinality is only derived from the limiting set. Even though the box size increases at every finite step, every labeled ball is removed at a finite step, so the set-theoretic limit of the sequence of sets is the empty set (size 0), not infinity.
- **PROOF:** In the labeled-ball removal game, the limit of the sequence of sets is the empty set, which has size 0, despite the cardinality of the box growing at every finite step. ([source](https://math.stackexchange.com/a/1159))

### `MATH-077` — set_theory (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume in naive set theory that no set can contain itself (A not in A) or that membership has no infinite decreasing chains.
- **WHEN:** When working in naive set theory or any axiom system omitting the Axiom of Regularity (well-foundedness of membership).
- **WHY:** Without the Axiom of Regularity (which under the Axiom of Choice forbids infinite chains x_{n+1} in x_n and implies A not in A), it is consistent relative to the remaining ZFC axioms for self-containing sets with x in x—and even infinitely many sets satisfying x = {x}—to exist, so naive set theory can neither prove nor disprove their existence.
- **PROOF:** Models containing sets with x = {x} (hence x in x) are consistent relative to the other ZFC axioms; excluding self-membership and infinite decreasing in-chains specifically requires assuming the Axiom of Regularity. ([source](https://math.stackexchange.com/a/1046882))

### `MATH-082` — Vector Calculus / Differential Topology (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT apply Green's theorem to an unbounded planar region without requiring rapid decay of the vector field F(v) -> 0 as v -> infinity.
- **WHEN:** Smooth vector fields F integrated over unbounded planar regions such as the upper half-plane y > 0.
- **WHY:** Without rapid decay at infinity, F fails to extend smoothly across the point at infinity under stereographic projection to S^2 (which maps y > 0 to a hemisphere bounded by the great circle from y = 0), so Stokes' theorem on the sphere cannot be pulled back to relate the area and finite boundary integrals.
- **PROOF:** Green's theorem extends to the unbounded half-plane y > 0 via stereographic projection to a hemisphere of S^2 only for smooth vector fields satisfying F(v) -> 0 rapidly as v -> infinity. ([source](https://mathoverflow.net/a/358608))

### `MATH-091` — type_theory_universe_consistency (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT allow impredicative universe self-containment (Type u : Type u) or Π-types closing (Type u → Type u) back into Type u with β-reduction.
- **WHEN:** When designing type-theoretic foundations, universe hierarchies, or axiomatic extensions of Lean's Π and app constructors.
- **WHY:** Given pi : (Type u → Type u) → Type u with lam, app, and beta, Hurkens' construction defines U = pi F and embeds Set (Set U) via τ and σ with s ∈ σ (τ S) ↔ {x | τ (σ x) ∈ s} ∈ S, letting the Russell-like predicate {y | ¬δ (σ y)} derive False.
- **PROOF:** Girard.lean: Counterexample.girard (Hurkens' simplification of Girard's paradox) ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/Girard.lean))

### `MATH-100` — lean4_typeclass_hierarchy_ordered_monoid (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT combine IsOrderedCancelAddMonoid (or IsStrictOrderedRing) with BoundedOrder (or CompleteLattice) on a nontrivial type.
- **WHEN:** When authoring Lean 4 typeclass signatures or algebraic structures that assume both cancellative ordered addition and top/bottom bounds over a nontrivial carrier α.
- **WHY:** Nontriviality gives ⊥ < ⊤, which under IsOrderedCancelAddMonoid forces ⊤ to be strictly positive (0 < ⊤ via pos_of_lt_add_right on ⊥ + ⊥ < ⊤ + ⊥); adding ⊤ to the upper bound ⊤ + ⊤ ≤ ⊤ (le_top) via lt_add_of_le_of_pos yields ⊤ + ⊤ < ⊤ + ⊤, collapsing the structure to False unless ⊥ = x = ⊤ for all x.
- **PROOF:** Mathlib4 Counterexamples/OrderedCancelAddCommMonoidWithBounds.lean proving [AddCommMonoid α] [PartialOrder α] [IsOrderedCancelAddMonoid α] [BoundedOrder α] [Nontrivial α] → False. ([source](https://github.com/leanprover-community/mathlib4/blob/master/Counterexamples/OrderedCancelAddCommMonoidWithBounds.lean))

### `MATH-114` — vacuous_separation_without_t0 (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT infer T0, T1, or Hausdorff (T2) separation from normality, regularity, compactness, or path-connectedness
- **WHEN:** Applying separation implications (such as T3 or T4 implying Hausdorff) without an explicit T0 or T1 hypothesis
- **WHY:** When the only open and closed sets are empty and the whole space, there are no disjoint nonempty closed sets and no points outside proper nonempty closed sets, so normality and regularity hold vacuously while distinct points share every neighborhood and fail even T0
- **PROOF:** pi-Base S000004 (Indiscrete topology on {0,1}; Steen & Seebach #4), whose only closed sets are empty and {0,1}, satisfying regularity and normality vacuously while failing T0 ([source](https://topology.pi-base.org/spaces/S000004))

### `MATH-115` — zero_dimensional_not_totally_disconnected (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a zero-dimensional space with a clopen basis is totally disconnected or Hausdorff when T0 fails
- **WHEN:** Inferring single-point connected components from the existence of a basis of clopen sets in non-T0 spaces
- **WHY:** A partition basis of multi-point sets {2k-1, 2k} makes every basis element clopen (zero-dimensional) and second-countable, yet each two-point block inherits the indiscrete topology and cannot be separated by open sets, yielding two-point connected components instead of singletons
- **PROOF:** pi-Base S000005 (Odd-Even Topology on N; Steen & Seebach #6, homeomorphic to S2 x S4), generated by clopen pairs {2k-1, 2k} that remain connected indiscrete blocks ([source](https://topology.pi-base.org/spaces/S000005))

### `MATH-116` — finite_t0_fails_normality (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a finite, compact, path-connected T0 space is normal or regular even on three points
- **WHEN:** Checking separation axioms on finite T0 spaces or assuming finite compact T0 spaces satisfy T3 or T4
- **WHY:** With open sets defined by containing p=0 or being empty, every nonempty open set contains 0 so no two nonempty open sets are disjoint; meanwhile {1} and {2} omit 0 and are disjoint closed sets, making open separation impossible despite finiteness and T0
- **PROOF:** pi-Base S000007 (Particular point topology on a three-point set {0,1,2}; Steen & Seebach #8), where {1} and {2} are disjoint closed sets that cannot be separated by open sets ([source](https://topology.pi-base.org/spaces/S000007))

### `MATH-117` — hyperconnected_fails_compactness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume hyperconnectedness (every nonempty open set dense) implies compactness or countable compactness on infinite T0 spaces
- **WHEN:** Extending finite-space or Zariski-like irreducibility intuitions to infinite T0 second-countable spaces
- **WHY:** Because every nonempty open set contains 0, every nonempty open set intersects every other and is dense (hyperconnected), yet each basic open set {0,n} covers only one nonzero element of omega, so the countable open cover {{0,n} : n in omega} admits no finite subcover
- **PROOF:** pi-Base S000008 (Particular point topology on a countably infinite set omega; Steen & Seebach #9), where every nonempty open set contains 0 yet {{0,n} : n in omega} has no finite subcover ([source](https://topology.pi-base.org/spaces/S000008))

### `MATH-118` — separable_first_countable_fails_lindelof (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a separable, first-countable T0 space is Lindelof, second-countable, or hereditarily separable
- **WHEN:** Inferring Lindelofness, second-countability, or subspace separability from separability and first-countability without regularity or metrizability
- **WHY:** A single focal point 0 can belong to every nonempty open set (making {0} dense) while each point x has smallest open neighborhood {0,x} (first-countable), yet the open cover {{0,x} : x in R} has no countable subcover and the closed subspace R\{0} is uncountable discrete
- **PROOF:** pi-Base S000009 (Particular point topology on R; Steen & Seebach #10), where {0} is a one-point dense set and {0,x} is a local basis at x, yet R\{0} is uncountable closed discrete ([source](https://topology.pi-base.org/spaces/S000009))

### `MATH-120` — normal_t0_fails_regularity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT infer regularity from normality paired with T0, compactness, and connectedness when T1 is absent
- **WHEN:** Deriving regularity from the normal separation of disjoint closed sets without verifying that singletons are closed (T1)
- **WHY:** Because every nonempty closed set contains the excluded point 0, no two nonempty closed sets are disjoint and normality holds vacuously; however, {0} is closed and 1 is not in {0}, yet the sole open neighborhood of 0 is the entire space X, which contains 1
- **PROOF:** pi-Base S000011 (Excluded Point Topology on a Three-Point Set {0,1,2}; Steen & Seebach #13), where every nonempty closed set contains 0, making normality vacuous while 1 and closed {0} cannot be separated ([source](https://topology.pi-base.org/spaces/S000011))

### `MATH-121` — compact_connected_first_countable_nonseparable (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a compact, connected, first-countable T0 space is separable, or that compactness or Lindelofness passes to open subspaces
- **WHEN:** Assuming global compactness or connectedness restricts open subspaces or enforces separability in non-T1 first-countable spaces
- **WHY:** Requiring every open set containing 0 to equal R forces every open cover to contain R (making X compact and connected with {X} a local basis at 0), while every singleton {x} for x != 0 is open, forcing any dense set to contain all of R\{0} and making the open subspace R\{0} uncountable discrete
- **PROOF:** pi-Base S000013 (Excluded point topology on R; Steen & Seebach #15), where any open cover must include R to cover 0, yet the open subspace R\{0} is uncountable discrete ([source](https://topology.pi-base.org/spaces/S000013))

### `MATH-124` — compact_separable_t1_not_first_countable (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT infer first-countability, second-countability, or metrizability from compactness, separability, and T1 on uncountable spaces
- **WHEN:** Assuming countable dense subsets and compactness ensure countable local bases or sequential tractability in uncountable T1 spaces
- **WHY:** Any countably infinite subset meets every cofinite open set (giving separability), but the intersection of countably many cofinite neighborhoods of x omits only countably many points of R and thus contains some y != x, so no countable family of open neighborhoods of x can sit inside the open neighborhood R\{y}
- **PROOF:** pi-Base S000016 (Cofinite topology on R; Steen & Seebach #19), which is compact, T1, and separable via any countably infinite subset, yet admits no countable local neighborhood basis at any point ([source](https://topology.pi-base.org/spaces/S000016))

### `MATH-126` — lindelof_t1_fails_compactness_separability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a Lindelof T1 space is countably compact, compact, separable, or capable of containing infinite compact subsets
- **WHEN:** Concluding countable compactness, separability, or existence of nontrivial compact sets from the Lindelof and T1 properties
- **WHY:** In cocountable R, any nonempty open cover element misses only countably many points so a countable subcover always exists, yet every countable subset A is closed (blocking separability) and discrete, enabling a countable open cover {(R\A) union {a} : a in A} with no finite subcover and restricting compact subsets to finite sets
- **PROOF:** pi-Base S000017 (Cocountable topology on R; Steen & Seebach #20), where one nonempty open set leaves countably many points to cover (Lindelof), yet every countable subset is closed and discrete, forcing all compact sets to be finite ([source](https://topology.pi-base.org/spaces/S000017))

### `MATH-127` — compact_t1_non_hausdorff (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a compact T1 topology on R that is strictly coarser than Euclidean R must be Hausdorff or have closed compact sets
- **WHEN:** When defining a topology on R whose nonempty open sets are complements of Euclidean-compact sets
- **WHY:** Every nonempty open set has a Euclidean-compact (hence bounded) complement, so the intersection of any two nonempty open sets has bounded complement and is nonempty; thus no two distinct points have disjoint neighborhoods (failing T2), while unbounded sets like Z are compact yet not closed because R \ Z does not have compact complement.
- **PROOF:** Compact Complement Topology for the Euclidean Real Numbers (pi-Base S000019; Counterexample #22 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000019))

### `MATH-128` — hilbert_weak_topology_unbounded (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume nonempty weakly open neighborhoods in an infinite-dimensional separable Hilbert space are norm-bounded or separate the origin from the unit sphere
- **WHEN:** When working with the weak topology on an infinite-dimensional separable real Hilbert space H (isomorphic to l^2)
- **WHY:** Each basic weak neighborhood {y in H : |<y - x, x_i>| < epsilon for i = 1..n} constrains only finitely many inner products, leaving the infinite-dimensional orthogonal complement span(x_1,...,x_n)^perp completely unconstrained; consequently every nonempty weakly open set contains vectors of arbitrarily large norm, 0 lies in the weak closure of the unit sphere, and the topology fails first-countability and metrizability.
- **PROOF:** Weak topology on separable Hilbert space (pi-Base S000021; Functional Analysis Def. 5.1.1) ([source](https://topology.pi-base.org/spaces/S000021))

### `MATH-129` — lindelof_non_sequential_closure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER infer from p being a non-isolated closure point of X \ {p} in a Lindelof T4 space that any sequence in X \ {p} converges to p
- **WHEN:** When using the one-point Lindelofication of an uncountable discrete space (distinguished point p with cocountable open neighborhoods)
- **WHY:** Every cocountable neighborhood of p meets the uncountable set R \ {p}, so p lies in the closure of R \ {p}; however, for any countable subset S of R \ {p}, the complement X \ S is cocountable and contains p, making X \ S an open neighborhood of p disjoint from S and preventing any sequence in R \ {p} from converging to p.
- **PROOF:** Fortissimo space on R (pi-Base S000022; Counterexample #25 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000022))

### `MATH-130` — countable_t4_non_sequential (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a countable, separable, normal (T4) space is first-countable, Frechet-Urysohn, or sequential
- **WHEN:** When working on a countable grid N x N where singletons outside (0,0) are open and neighborhoods of (0,0) contain cofinitely many points in cofinitely many columns
- **WHY:** Any sequence in X \ {(0,0)} either visits some single column infinitely often (which an open neighborhood of (0,0) can omit in full) or meets every column finitely often (whose entire complement is open at (0,0)); thus no nontrivial sequence converges to (0,0) even though (0,0) lies in the closure of X \ {(0,0)}, making X \ {(0,0)} sequentially closed but not closed.
- **PROOF:** Arens-Fort Space (pi-Base S000023; Counterexample #26 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000023))

### `MATH-131` — compact_t1_union_hausdorff_failure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a finite union of compact Hausdorff subspaces is Hausdorff, or that a compact T1 space has unique sequential limits or closed compact sets
- **WHEN:** When attaching two points infinity_1 and infinity_2 with cofinite neighborhoods to an uncountable discrete space R
- **WHY:** Although each subspace R U {infinity_i} is a compact Hausdorff Fort space, it is compact in X without being closed (its complement {infinity_j} is not open), every pair of cofinite neighborhoods of infinity_1 and infinity_2 intersects, and every injective sequence in R converges simultaneously to both infinity_1 and infinity_2.
- **PROOF:** Modified Fort space on R (pi-Base S000024; Counterexample #27 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000024))

### `MATH-133` — sorgenfrey_rationals_metrizable (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume the Sorgenfrey half-open interval topology [p,q) produces a non-metrizable or non-second-countable space on every dense linear order
- **WHEN:** When restricting the half-open interval basis [p,q) to a countable dense set such as Q instead of the uncountable real line R
- **WHY:** Unlike the Sorgenfrey line on R (which fails second-countability and metrizability), the Sorgenfrey topology on Q is countably infinite, regular, second-countable, and without isolated points, so by Sierpinski's characterization it collapses up to homeomorphism to Euclidean Q and is metrizable.
- **PROOF:** Rational numbers Q / Sorgenfrey topology on Q (pi-Base S000027; Sierpinski characterization) ([source](https://topology.pi-base.org/spaces/S000027))

### `MATH-135` — topological_completeness_irrationals (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER infer from the incompleteness of the inherited Euclidean metric on R \ Q that the irrational numbers fail to be completely metrizable
- **WHEN:** When analyzing the subspace topology on R \ Q induced by the standard Euclidean metric on R
- **WHY:** Although Euclidean-Cauchy sequences of irrationals can converge to rational numbers outside R \ Q, the subspace R \ Q is homeomorphic to the Baire space omega^omega (Z^Z), a countable product of discrete (hence completely metrizable) spaces that therefore admits an equivalent complete metric.
- **PROOF:** Irrational numbers R \ Q / Baire space omega^omega (pi-Base S000028; Counterexamples #31 and #102 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000028))

### `MATH-140` — omega1_countably_compact_non_compact (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a countably compact, sequentially compact, first-countable, normal (T4) space must be compact, Lindelof, paracompact, or metrizable
- **WHEN:** When working with the open ordinal space [0, omega_1) of all countable ordinals endowed with the order topology
- **WHY:** Every countable subset of omega_1 has a countable supremum alpha < omega_1, so every sequence lies in a compact metrizable initial segment [0, alpha] and converges (giving countable and sequential compactness, first-countability, and T4), yet the open cover {[0, alpha) : alpha < omega_1} has no countable subcover, breaking compactness, Lindelofness, paracompactness, separability, and metrizability.
- **PROOF:** Ordinal space omega_1 (pi-Base S000035; Counterexample #42 in Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000035))

### `MATH-141` — topology_us_vs_hausdorff_kc (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that unique sequential limits (US) imply Hausdorffness (T2) or that compact subsets are closed (KC) in non-first-countable spaces.
- **WHEN:** Reasoning about sequential convergence or separation axioms on spaces with uncountable-cofinality points like [0,ω₁] ∪ {ω'₁}.
- **WHY:** Because every countable sequence in [0,ω₁) has a countable supremum β < ω₁, no sequence in [0,ω₁) can converge to either doubled endpoint ω₁ or ω'₁; every convergent sequence therefore has a unique limit (US holds). Yet every neighborhood (α,ω₁] of ω₁ meets every neighborhood (β,ω₁)∪{ω'₁} of ω'₁ on (max(α,β),ω₁), breaking T2, and the compact subspace [0,ω₁] has ω'₁ in its closure and is therefore not closed (breaking KC).
- **PROOF:** pi-Base space S000037 (ω₁+1 with endpoint doubled; Example 1 in MathSE 4268177) ([source](https://topology.pi-base.org/spaces/S000037))

### `MATH-142` — topology_long_ray_compactness_metrizability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that a locally Euclidean, Hausdorff, normal, sequentially compact, and countably compact space is compact, Lindelof, separable, paracompact, or metrizable.
- **WHEN:** Working with 1-manifolds or linearly ordered spaces where second-countability is not assumed, such as ω₁ × [0,1) with the lexicographic order topology.
- **WHY:** Every countable sequence in ω₁ × [0,1) has first coordinates bounded below some countable α < ω₁ and thus stays inside a compact metrizable initial segment [⟨0,0⟩, ⟨α,0⟩], making the space sequentially compact and countably compact while remaining locally Euclidean and normal. However, the open cover {[⟨0,0⟩, ⟨α,0⟩) : α < ω₁} admits no countable subcover (failing Lindelof and compactness), and the uncountable disjoint open family {(⟨α,0⟩, ⟨α+1,0⟩) : α < ω₁} destroys ccc, separability, second-countability, paracompactness, and metrizability.
- **PROOF:** Long ray / Long line (pi-Base space S000038, Counterexample #45 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000038))

### `MATH-143` — topology_closed_long_ray_path_connectedness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that a compact, connected, Hausdorff, linearly ordered space that is locally Euclidean away from a single point is path-connected or first-countable.
- **WHEN:** Checking global path-connectedness or countable local bases in compactifications of uncountable ordinal-length spaces like ω₁ × [0,1) ∪ {⟨ω₁,0⟩}.
- **WHY:** No countable family of intervals (⟨α_n,0⟩, ⟨ω₁,0⟩] can form a neighborhood basis at ⟨ω₁,0⟩ because sup_n α_n < ω₁, breaking first-countability. Moreover, any continuous path [0,1] → X connecting ⟨0,0⟩ to ⟨ω₁,0⟩ in a linear order must hit every intermediate point and cover the whole space, forcing the space to be separable as a continuous image of [0,1]—contradicting the uncountable disjoint open family {(⟨α,0⟩, ⟨α+1,0⟩) : α < ω₁}.
- **PROOF:** Closed long ray / Extended long line (pi-Base space S000039, Counterexample #46 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000039))

### `MATH-145` — topology_lexicographic_square_separability_metrizability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that a compact, connected, Hausdorff, and first-countable space is separable, ccc, second-countable, or metrizable.
- **WHEN:** Inferring countable-basis, separability, or metrizability properties from compactness plus first-countability on ordered products like [0,1]² with lexicographical order.
- **WHY:** Because [0,1]² under the lexicographical order is a complete linear order without jumps, it is compact, connected, and Hausdorff, and every point has a countable local basis (using 1/n-shrinking vertical intervals and adjacent columns at y ∈ {0,1}). Yet the uncountable family {{x} × (0,1) : x ∈ [0,1]} consists of pairwise disjoint nonempty open sets, destroying the countable chain condition (ccc), separability, second-countability, and metrizability.
- **PROOF:** Lexicographically ordered unit square [0,1]² (pi-Base space S000041, Counterexample #48 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000041))

### `MATH-149` — topology_sorgenfrey_line_local_compactness (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that a separable, normal, zero-dimensional topology on ℝ built from bounded half-open intervals [a,b) is locally compact.
- **WHEN:** Reasoning about compact neighborhoods on ℝ equipped with the lower-limit basis {[a,b) : a < b}.
- **WHY:** Every neighborhood of x contains a basic interval [x,b) with b > x, and [x,b) is closed because its complement (-∞,x) ∪ [b,∞) is open. Yet any interval [a,b) with a < b is covered by the strictly increasing countable open family {[a, b - 1/n) : n ≥ 1, a < b - 1/n} with no finite subcover, so no [a,b) is compact and any larger compact set containing [x,b) would make its closed subset [x,b) compact—proving no point has a compact neighborhood.
- **PROOF:** Sorgenfrey line / Right half-open interval topology (pi-Base space S000043, Counterexample #51 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000043))

### `MATH-150` — topology_nested_interval_compactness_fip (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that a locally compact, second-countable, hyperconnected, and ultraconnected space—or one where every finite family of nonempty closed sets intersects—is compact or T0.
- **WHEN:** Testing compactness or separation on countable nested topologies like (0,1) with open sets {∅, X} ∪ {(0, n/(n+1)) : n ≥ 1}.
- **WHY:** Every x ∈ (0,1) has a compact open neighborhood (0, n/(n+1)) (any open cover contains some (0, m/(m+1)) with m ≥ n or X, yielding a 1-set subcover), and every finite family of nonempty closed sets [n/(n+1), 1) has nonempty intersection (ultraconnected). Yet {(0, n/(n+1)) : n ≥ 1} covers (0,1) with no finite subcover (equivalently, ⋂_n [n/(n+1), 1) = ∅ despite the finite intersection property), failing compactness; meanwhile all points in (0, 1/2) share identical open neighborhoods, failing T0.
- **PROOF:** Nested interval topology (pi-Base space S000044, Counterexample #52 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000044))

### `MATH-151` — topology_overlapping_interval_t0_hyperconnected_vs_t1_ultraconnected (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that a compact, second-countable, path-connected, T0, and hyperconnected space is T1, Hausdorff, or ultraconnected.
- **WHEN:** Working with topologies on [-1,1] generated by overlapping rays [-1,b) (b > 0) and (a,1] (a < 0) that all contain a shared interior point 0.
- **WHY:** Because the topology is coarser than Euclidean [-1,1], it inherits compactness and path-connectedness, and T0 holds via (x,1] for x < y ≤ 0 and [-1,y) for 0 ≤ x < y. However, every subbasic set contains 0, so every nonempty open set contains 0—making the space hyperconnected and {0} dense, which breaks T1 and T2—while the complements [-1, -1/2] of (-1/2, 1] and [1/2, 1] of [-1, 1/2) are disjoint nonempty closed sets, proving hyperconnected spaces need not be ultraconnected.
- **PROOF:** Overlapping interval topology (pi-Base space S000045, Counterexample #53 in Steen & Seebach Counterexamples in Topology) ([source](https://topology.pi-base.org/spaces/S000045))

### `MATH-168` — real_analysis_leibniz_integral_rule (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT equate d/dx integral(f(x,y) dy) with integral(df/dx(x,y) dy) at a point merely because both expressions exist and are finite.
- **WHEN:** Differentiating under the integral sign on a bounded domain (e.g., y in [-1, 1]) without verifying absolute continuity in x and integrability or domination of df/dx.
- **WHY:** Pointwise existence of both sides fails to prevent a boundary-layer mass shift from escaping the pointwise partial derivative: for f(x,y) = sgn(x)(x^2 - y^2)/x^2 on 0 < |y| < |x| and 0 otherwise, integral_{-1}^1 f(x,y) dy = 4x/3 yields derivative 4/3 at x = 0, whereas df/dx(0,y) = 0 identically for all y, giving integral 0.
- **PROOF:** Piecewise rational counterexample f(x,y) = sgn(x)(x^2-y^2)/x^2 on 0 < |y| < |x| (MathOverflow: Counterexamples to differentiation under integral sign?) ([source](https://mathoverflow.net/questions/105769/counterexamples-to-differentiation-under-integral-sign))

### `MATH-171` — algebraic_number_theory_invariants (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat the triple (degree, class number, discriminant) as a complete isomorphism invariant for number fields.
- **WHEN:** Classifying or distinguishing algebraic number fields, even at low degree (degree 4) and class number 1.
- **WHY:** Multiple non-isomorphic number fields can share the exact same degree, class number, and discriminant while differing in finer arithmetic invariants such as their regulators and splitting fields. Specifically, John Jones's number field tables show that the three quartic fields defined by x^4 - 6, x^4 - 24, and x^4 - 12x^2 - 16x + 12 all have degree 4, class number 1, and discriminant -2^{11} * 3^3 yet are pairwise non-isomorphic.
- **PROOF:** Quartic fields defined by x^4-6, x^4-24, and x^4-12x^2-16x+12 in John Jones's number field tables (MathOverflow: Are there two non-isomorphic number fields with the same degree, class number and discriminant?) ([source](https://mathoverflow.net/questions/3448/are-there-two-non-isomorphic-number-fields-with-the-same-degree-class-number-an))

### `MATH-172` — diophantine_geometry_even_curves (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume pairwise distinctness of x-coordinates alpha_i != alpha_j suffices when the auxiliary variety depends only on alpha_i^2.
- **WHEN:** Bounding Mordell-Weil ranks or ruling out low-genus curves on determinantal auxiliary varieties W_n associated with even-degree models y^2 = ax^4 + bx^2 + c.
- **WHY:** When the defining determinantal equations of W_n depend strictly on even powers alpha_i^2 and alpha_i^4, opposite pairs alpha_i = -alpha_j satisfy alpha_i != alpha_j yet collapse to identical columns (alpha_i^2 = alpha_j^2), introducing extra genus-0 curves on W_n and invalidating boundedness arguments that omit the stronger hypothesis alpha_i^2 != alpha_j^2.
- **PROOF:** Counterexample to Theorem 4.2 and Theorem 1.3 on y^2 = ax^4 + bx^2 + c via alpha_i^2 = alpha_j^2 degeneracy (MathOverflow: Possible counterexample to a theorem assuming Lang's conjecture) ([source](https://mathoverflow.net/questions/164495/possible-counterexample-to-a-theorem-assuming-langs-conjecture))

### `MATH-176` — graphical_models (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER claim a unique causal DAG direction purely from observational conditional independencies within a Markov equivalence class.
- **WHEN:** Inferring causal edge orientations over variables A, B, and C from passive observational data via d-separation.
- **WHY:** The three distinct DAGs A -> B -> C, A <- B -> C, and A <- B <- C entail the exact same d-separation statement (A independent of C given B) and induce identical observational probability distributions, leaving causal interpretations indistinguishable without interventional experiments or prior structural knowledge.
- **PROOF:** Markov equivalence of A -> B -> C, A <- B -> C, and A <- B <- C sharing d-separation (A indep C | B) and Dawid's "Beware of the DAG" ([source](https://stats.stackexchange.com/questions/26437/criticism-of-pearls-theory-of-causality))

### `MATH-184` — counterfactual_causality (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER conclude absence of individual counterfactual causation from a null population-level interventional effect P(Y | do(x)) = P(Y).
- **WHEN:** Inferring individual-level causal irrelevance after observing that intervening on X leaves the marginal population distribution of Y unchanged.
- **WHY:** Associations, interventions, and counterfactuals form a strict causal hierarchy where invariance at the interventional rung does not imply counterfactual invariance; opposing individual responses to X can cancel in aggregate so P(Y | do(x)) = P(Y) holds while every unit's outcome Y would differ under counterfactual X.
- **PROOF:** Pearl's three-level causal hierarchy separation between interventional invariance P(Y | do(x)) = P(Y) and individual counterfactual dependence ([source](https://stats.stackexchange.com/questions/357255/does-statistical-independence-mean-lack-of-causation))

### `MATH-187` — ordered_categorical_metric_scaling (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT model ordered categorical ratings such as 1-to-7 survey scales as metric continuous outcomes with equal intervals between adjacent values.
- **WHEN:** Estimating treatment effects on bounded Likert or ordinal judgment scales where stimuli shift responses between middle and extreme categories.
- **WHY:** Adjacent numerical steps carry unequal psychological distances—shifting a respondent from neutral 4 to 5 takes far less stimulus change than pushing from 6 to ceiling 7—so equal-interval regression systematically distorts effect sizes across the scale.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) on analyzing 9,930 moral appropriateness ratings (1-to-7 scale) across 30 trolley scenarios. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-188` — ordered_categorical_cumulative_link (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT model ordered discrete responses as unordered nominal categories without imposing a cumulative probability structure across response levels.
- **WHEN:** Converting discrete ranked survey counts whose raw histogram peaks sharply in the middle into a probability distribution for statistical inference.
- **WHY:** Unordered categorical models discard the ordering constraint while raw frequency bars fail to match any standard probability distribution due to midpoint piling; stacking responses cumulatively restores the monotonic structure required for valid inference.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) contrasting unordered categories (cat, dog, chicken) against 1-to-7 trolley ratings that must be stacked cumulatively for valid inference. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-190` — experimental_competing_causes_precision (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT omit strong competing non-confounding causes from an experimental model merely because randomized treatment assignment prevents confounding.
- **WHEN:** Estimating causal treatment effects in factorial experiments where story elements or subject traits strongly influence outcome variance.
- **WHY:** Although competing causes do not bias randomized treatment assignment, leaving them out dumps large deterministic variation into the residual error term, drowning out treatment precision and hiding structured individual variation.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) on including story identity and respondent demographics (age, gender, education) alongside randomized action, intention, and contact treatments in the trolley study. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-194` — statistical_model_without_scientific_model (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER interpret a statistical regression model without pairing it with a separate scientific causal model representing the underlying generative forces.
- **WHEN:** Moving from fitting associations in observational data to interpreting regression coefficients or deciding which variables to stratify by.
- **WHY:** Statistical models alone only summarize joint distributions and cannot distinguish causal paths from structural confounds like forks, pipes, colliders, and descendants, leading to reversed signs or spurious effect claims.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) arguing that no statistical model can be understood without a separate scientific model built from the four elemental confounds (fork, pipe, collider, descendant). ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-199` — generalized_linear_models_interpretation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER interpret raw parameters or slopes inside a generalized linear model directly as outcome-scale effects instead of pushing them out into predictions and contrasts.
- **WHEN:** When analyzing fitted generalized linear models (such as logistic or count models with non-linear link functions) and reading `precis` parameter tables.
- **WHY:** A GLM maps an additive linear combination of parameters through a non-linear link function to the observable outcome distribution, so individual parameters act like hidden gears whose isolated numerical values do not directly reflect the magnitude or behavior of predicted outcomes.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): compares GLM parameters and link functions to the internal gears and pulleys of Baron Kelvin's tide prediction engine, noting that staring at raw `precis` log-odds output obscures real effects unless you compute explicit outcome predictions and contrasts. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-200` — generalized_linear_models_marginal_effects (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a uniform 1-unit change in a predictor produces a uniform change in the predicted outcome anywhere along a generalized linear model's scale.
- **WHEN:** When predicting how a unit intervention or shift in a predictor variable x changes an outcome probability or rate in a generalized linear model.
- **WHY:** Because the link function is non-linear, the slope of the outcome with respect to x depends on the absolute baseline value of x; effects compress near floor/ceiling bounds (e.g., x = -2 to -1) and amplify in the steep middle regime (e.g., x = 0 to 1).
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): demonstrates on a logistic curve that shifting a predictor from -2 to -1 barely changes event probability, whereas a 1-unit shift from 0 to 1 produces a dramatically larger change in probability. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-202` — generalized_linear_models_uncertainty (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT report or assume symmetric uncertainty intervals on the outcome scale for generalized linear model predictions.
- **WHEN:** When transforming parameter posterior distributions or standard errors into outcome-scale predictions and credible intervals in a generalized linear model.
- **WHY:** Symmetric uncertainty on the unconstrained linear/log-odds scale becomes skewed and bounded when mapped through a non-linear link function toward outcome limits like 0 or 1, causing symmetric outcome intervals to misrepresent tail risk and coverage.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): warns that pushing posterior parameter uncertainty through a GLM link function produces highly asymmetric predictive distributions that require explicit attention. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-224` — probability_independence (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER infer mutual independence or joint normality of random variables solely from pairwise independence and standard normal marginals.
- **WHEN:** When analyzing sums, joint tail events, or control-chart/Monte-Carlo statistics over marginally Gaussian variables whose pairwise distributions are independent.
- **WHY:** Pairwise independence constrains only 2-dimensional marginals and leaves 3-way sign/parity couplings unconstrained; non-jointly-normal triples with N(0,1) marginals can assign zero probability to orthants that mutual independence predicts have probability 1/8.
- **PROOF:** Romano & Siegel (1986, Section 2.12), reproduced as Counterexample 3.3 in Pennings (TU Eindhoven, 2022): for i.i.d. N(0,1) variables X, Y, Z0, defining Z = |Z0|·sgn(XY) yields Z ~ N(0,1) and pairwise independence for (X,Y), (X,Z), (Y,Z), yet P(X < 0, Y < 0, Z < 0) = 0 != 1/8 = P(X < 0)P(Y < 0)P(Z < 0). ([source](https://pure.tue.nl/ws/files/308027710/Thesis_BTW_bep-gijs-pennings.pdf))

### `MATH-226` — convex_optimization_kkt (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a global minimizer of a convex differentiable problem satisfies KKT stationarity unless a constraint qualification such as Slater's condition holds.
- **WHEN:** When formulating convex programs with tangent or singleton feasible sets (e.g., inequality constraints that can only hold with equality) and solving via primal-dual KKT systems.
- **WHY:** Without a strictly feasible point (Slater's condition), active constraint gradients can vanish at the boundary optimum, making it impossible to express -∇f0(x*) as a conic combination of active constraint gradients and causing the dual optimum to be unattained at finite multipliers.
- **PROOF:** Northeastern CS6140 Optimization Notes (based on Boyd & Vandenberghe Ch. 5, Section 7.4, p. 14): for convex min f(w) = w s.t. g(w) = w^2 <= 0, the sole feasible global minimum is w* = 0 (p* = 0), yet stationarity f'(0) + α·g'(0) = 1 + 0 = 0 fails for every α >= 0 and the dual θ(α) = -1/(4α) approaches p* = 0 only as α -> infinity. ([source](https://www.ccs.neu.edu/home/vip/teach/MLcourse/6_SVM_kernels/lecture_notes/optimization/OPTIMIZATION_claude_1006.pdf))

### `MATH-227` — nonlinear_optimization_cq (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on KKT stationarity searches to find or certify local minima at cusps where active constraint gradients are linearly dependent (LICQ fails).
- **WHEN:** When optimizing nonlinear inequality-constrained systems where two curved boundaries meet tangentially to pinch off the feasible region.
- **WHY:** At a boundary cusp where active constraint gradients become collinear or anti-parallel, their span collapses to a lower-dimensional subspace; if -∇f has a component orthogonal to that subspace, no finite Lagrange multipliers exist and KKT solvers reject the true global optimum.
- **PROOF:** APMonitor Engineering Optimization Ch. 11 (Example 11.6, Listing 11.5, pp. 170-171): minimizing f = -x subject to g1 = y - (1-x)^3 <= 0 and g2 = -y <= 0 has global minimum at (1, 0) with f = -1.00, where ∇f = (-1, 0), ∇g1 = (0, 1), and ∇g2 = (0, -1); the first component of ∇f + λ1·∇g1 + λ2·∇g2 is -1 for all λ1, λ2. ([source](https://apmonitor.com/apps/books/course/engineering-optimization/pdf/solutions/ch11-kkt.pdf))

## Tier A — Empirical Failure Modes & Postmortems (25)

### `MATH-180` — treatment_effect_estimation (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume additive OLS adjustment yields an unbiased marginal ATE solely because backdoor sufficiency, positivity, and SUTVA hold.
- **WHEN:** Regressing a continuous outcome Y on treatment A and a fully measured sufficient adjustment set X without measurement error.
- **WHY:** Even when ignorability, positivity, and SUTVA are satisfied, an additive linear regression still returns a biased marginal ATE unless the treatment effect is constant across all levels of confounders X and the linear specification matches the true conditional expectation of Y given X.
- **PROOF:** Backdoor-sufficient linear regression ATE bias under heterogeneous treatment effects or nonlinear outcome-confounder surfaces ([source](https://stats.stackexchange.com/questions/544926/why-do-we-do-matching-for-causal-inference-vs-regressing-on-confounders))

### `MATH-213` — subjective_causal_modeling (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT exclude subjective expert opinion from causal modeling in an attempt to make a research workflow appear purely objective.
- **WHEN:** Constructing causal models or evaluating competing causal explanations in academic or industry research.
- **WHY:** Causal models and scientific theories inherently depend on individual expert judgment; suppressing subjective domain assumptions leaves the analysis without a valid causal structure and forces blind reliance on mechanical procedures that cannot distinguish causal truth.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 3) emphasizes that causal models and theories are inherently subjective because individuals differ in expert opinion, and argues that subjective opinions can be correct while objective consensus can be wrong. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-178` — propensity_matching (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER use linear regression covariate adjustment to estimate counterfactual treatment effects for strata absent from the treated group.
- **WHEN:** Estimating treatment effects when positivity fails for a subpopulation, such as male-only enrollees compared against male and female controls.
- **WHY:** Whereas matching refuses to pair untreated women with nonexistent treated women and excludes them from the estimand, OLS with treatment and sex indicators uses all observations and silently fabricates counterfactual treated outcomes for women by linearly extrapolating across empty support.
- **PROOF:** Worker training program counterexample with all-male enrollees and mixed-sex controls under OLS versus propensity score matching ([source](https://stats.stackexchange.com/questions/8604/how-are-propensity-scores-different-from-adding-covariates-in-a-regression-and))

### `MATH-179` — covariate_adjustment (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER throw all measured covariates into a multivariable regression without separating confounders from mediators and colliders.
- **WHEN:** Selecting adjustment variables for a multivariable regression estimating the total causal effect of an exposure on an outcome.
- **WHY:** Statistical software treats every predictor symmetrically in a regression formula; conditioning on a mediator blocks part of the causal pathway from exposure to outcome while conditioning on a collider opens a spurious backdoor path, biasing the estimate unless restricted to a minimal sufficient adjustment set.
- **PROOF:** DAG backdoor-path analysis demonstrating that regression software treats exposure, confounders, mediators, and colliders identically ([source](https://stats.stackexchange.com/questions/445578/how-do-dags-help-to-reduce-bias-in-causal-inference))

### `MATH-181` — collider_bias (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER interpret a predictor with zero marginal correlation becoming significant in multiple regression as proof of a direct causal effect.
- **WHEN:** Observing an unconditionally uncorrelated predictor X (r approx 0 with Y) become a significant partial predictor alongside correlated covariates A, B, C.
- **WHY:** Under collider (Berkson's) bias, two unconditionally independent causes X and Y both influence a common descendant Z; conditioning on Z or a related covariate inside multiple regression opens the collider path and induces spurious conditional dependence between X and Y.
- **PROOF:** Zero bivariate correlation (r = -0.01) becoming statistically significant in multiple regression via Berkson's collider bias ([source](https://stats.stackexchange.com/questions/33888/x-and-y-are-not-correlated-but-x-is-significant-predictor-of-y-in-multiple-regr))

### `MATH-186` — causal_estimand_feasibility (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT force a statistical model to estimate a target causal quantity once structural causal analysis shows the available data cannot identify it.
- **WHEN:** Conducting observational research where standard regression commands run without error despite unmeasured confounding blocking causal decomposition.
- **WHY:** Blindly running regression produces deceptively precise numbers for an unidentifiable estimand instead of halting the analysis, wasting research effort and propagating invalid policy conclusions.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) noting that recognizing when we cannot get the direct/indirect admissions decomposition is a victory that prevents wasted time and misleading policy. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-191` — demographic_covariate_causal_ordering (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT enter demographic covariates like age, gender, and education as flat symmetric predictors without modeling the causal DAG among them.
- **WHEN:** Investigating how respondent demographics moderate outcomes in behavioral or survey data alongside experimental treatments.
- **WHY:** Demographic variables causally drive one another (e.g., age and gender both influence educational attainment), so treating them as causally flat covariates conflates direct and mediated demographic effects and misattributes variance across predictors.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) noting in the trolley study DAG that age causes education ("babies have not completed college") and gender norms shape educational choices. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-196` — dag_generative_simulation_verification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT stop at drawing a qualitative DAG without filling in explicit functional equations and simulating synthetic data to test your deconfounding logic.
- **WHEN:** Designing an identification or stratification plan from a causal diagram before running statistical models on empirical data.
- **WHY:** A bare DAG omits functional forms, effect magnitudes, and noise distributions; without simulating synthetic datasets and verifying cross-tabs or regressions on known ground truth, subtle specification or identification failures go undetected.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 05 - Elemental Confounds) noting that DAGs are heuristic causal models requiring explicit functions (implemented via Bernoulli coin-flip simulation and R cross-tabs) to verify deconfounding. ([source](https://www.youtube.com/watch?v=UpP-_mBvECI))

### `MATH-203` — bayesian_workflow_generative_simulation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT fit statistical models to observational data suspected of unobserved confounding before running a forward generative simulation of the causal DAG.
- **WHEN:** When designing statistical estimators for observational data (such as admissions or policing datasets) where unmeasured variables may influence mediators and outcomes.
- **WHY:** Without simulating synthetic data from known structural equations (exogenous parents first, then descendants), you have no ground truth to detect whether your regression specification recovers the intended causal estimand or silently collapses under confounding or collider bias.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): builds a 2,000-applicant generative simulation (sampling exogenous G and Bernoulli U=0.1 first, then D and acceptance matrices) before fitting m1 and m2 to verify whether each model actually recovers its target estimand. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-207` — statistical_inference_contrasts (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT inspect raw model summary tables (`precis` output) alone to evaluate group differences in a multi-level or categorical generalized linear model.
- **WHEN:** When comparing two groups across multiple categories or strata (such as genders across departments) after fitting a generalized linear model.
- **WHY:** Raw parameter tables report individual intercept/slope offsets on the link scale relative to reference levels rather than the difference between groups within each stratum, making it easy to misjudge or overlook group disparities without computing explicit posterior contrasts.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 10 (Counts & Confounds): notes that even when discrimination exists, inspecting `precis` log-odds outputs (around -2 vs. -0.8 or -1) makes differences hard to read, requiring explicit within-department contrasts between genders instead. ([source](https://www.youtube.com/watch?v=YrwL6t0kW2I))

### `MATH-208` — statistical_methodology_heuristics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER select statistical tests or models by mechanically following a textbook branching flowchart based solely on superficial dataset features.
- **WHEN:** When choosing an analytical procedure for an empirical research dataset by matching variable types (continuous vs. categorical) against a generic decision tree.
- **WHY:** Superficial features of a dataset (variable type, sample size) are vague inputs that omit the causal structure and scientific context; following a ritual flowchart without understanding the generative model produces scientifically unjustified inferences whose limitations the analyst cannot diagnose.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 20 (Horoscopes): compares scientific 'choose your statistical test' branching diagrams to horoscopes, tarot draws, and tea-leaf reading—intricate internal logics where users follow rituals without knowing the underlying principles, severely limiting valid inference. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-211` — causal_inference_model_selection (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat the Bayesian-versus-frequentist paradigm debate as the primary problem when trying to extract scientific meaning from data.
- **WHEN:** Designing or critiquing a statistical analysis intended to draw scientific conclusions from empirical data.
- **WHY:** Focusing on whether an estimator uses Bayesian or frequentist mechanics distracts from causal inference; without a valid causal model of how the data arose, either paradigm will still extract misleading or meaningless effects.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 3) states that the classical battle between Bayes and frequentism is largely irrelevant to extracting meaning from data and that causal inference is the more important problem to deal with. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-212` — statistical_objectivity_vs_truth (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER equate procedural objectivity—such as deterministic software execution or rigid rules in a traditional statistical test table—with scientific truth.
- **WHEN:** Selecting statistical tests from standardized decision tables or trusting an analysis because the computer runs the same algorithm for everyone.
- **WHY:** Procedural objectivity only guarantees inter-subjective agreement ("we all agree"), not accuracy; an entire community can uniformly apply an objective statistical rule and still arrive at a completely wrong conclusion, whereas subjective expert judgment can be right.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 3) warns against trusting rigid rules in a traditional statistical table just because computers run them identically for everyone, explaining that objective only means people agree, has nothing to do with truth, and objective opinions can be wrong. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-215` — estimand_specification_timing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER defer defining your exact target estimand until after you have run the data analysis and inspected the results.
- **WHEN:** Starting a quantitative research project before building estimators, fitting models, or summarizing outputs.
- **WHY:** Choosing what you are trying to estimate after seeing what the data analysis produces lets you fit the question to the output, enabling you to get almost any answer you want and destroying the inferential value of the study for everyone.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) uses his estimand/estimator/estimate ("porcupine cake") framework to warn that you must be clear at the beginning of a project what you are trying to estimate, because putting that step at the end after data analysis lets you get almost any answer you want. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-216` — estimator_assumption_bridging (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT construct or apply a statistical estimator directly from a general estimand without first explicitly stating the assumptions required to bridge them.
- **WHEN:** Translating a high-level quantitative research goal (estimand) into a concrete statistical procedure or model (estimator).
- **WHY:** An estimand alone does not specify how it can be identified from observed data; skipping the explicit statement of constraints and assumptions (analogous to available ingredients and equipment) produces an unjustified recipe whose resulting estimate cannot be reliably linked back to the estimand.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) explains via the porcupine-cake recipe analogy that once an estimand is stated in general terms, you must explicitly state which assumptions make it possible to construct an estimator, analogous to constraints on available ingredients and equipment. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-217` — estimand_estimator_estimate_gap (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT conflate the numerical estimate produced by your statistical procedure with the underlying target estimand itself.
- **WHEN:** Interpreting fitted model outputs and communicating quantitative findings to colleagues or decision-makers.
- **WHY:** An estimator is only a constrained recipe operating under imperfect assumptions and finite data, so the resulting estimate inevitably diverges from the true target estimand; mistaking the approximation for the exact target causes overconfidence in flawed or biased outputs.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) illustrates with the porcupine-cake cartoon that the estimand (target cake), estimator (recipe), and estimate (baked result) are distinct, noting that the final estimate is inevitably not exactly what you were after in the first place. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-219` — research_planning_dependencies (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat research planning steps—goals, theory, data justification, and shareable documentation—as additive tasks where rigor in one offsets neglect in another.
- **WHEN:** Allocating effort across study design, modeling, documentation, and reporting during a quantitative research project.
- **WHY:** Planning elements act multiplicatively rather than additively because each multiplies the possibilities of the others; failing on goals, theory, or transparent documentation/reporting collapses the scientific utility of even a mathematically sophisticated statistical model.
- **PROOF:** Richard McElreath in Statistical Rethinking 2022 Lecture 20 ("Horoscopes", part 4) states that all elements of planning a research project (explicit goals, theory justifying data and analysis, and ethical documentation/sharing) are equally important because each multiplies the possibilities of the others. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))

### `MATH-223` — statistical_forensics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT evaluate suspicious Table 1 baseline distributions paper-by-paper in isolation when a single first or corresponding author has multiple RCTs.
- **WHEN:** Triage-screening medical journal archives or author publication portfolios for systemic clinical trial fabrication.
- **WHY:** An isolated outlier trial may arise from clerical error or stratified allocation, whereas repeated p < 0.01 baseline uniformity anomalies across multiple independent trials by the same author strongly distinguish systemic fabrication from noise.
- **PROOF:** Carlisle (2017, PMID 28580651) showed that requiring a baseline probability below 1 in 100 across two or more trials by the same author flagged three major retracted fraudsters (Boldt, Fujii, and Reuben) plus 21 first or corresponding authors of 65 unretracted trials. ([source](https://pubmed.ncbi.nlm.nih.gov/28580651/))

### `MATH-225` — stochastic_processes_residuals (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat a proof of serial independence (X_i independent of X_{i+1}) as sufficient for mutual independence of sequential residuals or self-starting statistics.
- **WHEN:** When deriving run-length distributions, stopping-time false-alarm rates, or sequential hypothesis tests from recursively updated statistics.
- **WHY:** Serial independence only guarantees adjacent pairs are independent while permitting multi-step dependencies across X_i and X_{i+2} or full history; false-alarm and run-length calculations calibrated to i.i.d. product measures fail when non-adjacent terms correlate.
- **PROOF:** Pennings (TU Eindhoven, 2022, Abstract & Definition 3.4, pp. 9-10): demonstrates that prior proofs for self-starting control-chart statistics only established weaker serial independence (X_i ⊥ X_{i+1}) rather than mutual independence, requiring a separate proof via Theorem 3.5 for joint independence. ([source](https://pure.tue.nl/ws/files/308027710/Thesis_BTW_bep-gijs-pennings.pdf))

### `MATH-228` — variational_analysis_cones (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER equate the first-order linearized cone L_X(x*) with the true tangent cone T_X(x*) for nonlinear constraints unless Guignard CQ is verified.
- **WHEN:** When proving KKT necessity or applying Farkas' lemma to linearized active inequality constraints in general nonlinear programming.
- **WHY:** Only the inclusion T_X(x) ⊆ L_X(x) holds universally; the reverse inclusion L_X(x*) ⊆ co T_X(x*) (Guignard CQ) can fail for nonlinear constraints, admitting spurious linearized feasible directions that break the polar-cone inclusion N_X(x*) ⊆ L_X(x*)° needed by Farkas' lemma.
- **PROOF:** Kyoto University Operations Research Advanced Class 3 (Theorem 1 & Definitions 1-2, pp. 1-3): proves KKT necessity via Farkas' lemma strictly under Guignard CQ (L_X(x*) ⊆ co T_X(x*)), noting T_X(x) ⊆ L_X(x) always holds while L_X(x) ⊆ T_X(x) (Abadie CQ) holds automatically only for affine constraints (Proposition 1). ([source](https://www-optima.amp.i.kyoto-u.ac.jp/~ellen/or_advanced/class3.pdf))

### `MATH-229` — sensitivity_active_sets (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume an active inequality constraint (g_i(x*) = 0) forces a strictly positive Lagrange multiplier or controls first-order sensitivity.
- **WHEN:** When using active-set status to prune design constraints, estimate shadow prices, or apply strict-complementarity second-order sufficiency tests.
- **WHY:** When the unconstrained minimum coincides with the constraint boundary, the constraint is weakly active with λ_i = 0: relaxing it yields zero first-order objective improvement, and arbitrarily small data perturbations flip it between active (λ_i > 0) and inactive, invalidating second-order checks.
- **PROOF:** APMonitor Engineering Optimization Ch. 11 (Section 11.7 Case 1 & Listing 11.5, pp. 170-171): minimizing (x-3)^2 + 2(y-2)^2 with x + y - b <= 0 at b = 5 puts the unconstrained optimum (3, 2) on the boundary with g1 = 0, ∇f = (0, 0), and λ1 = 0; perturbing b below or above 5 flips the active set and breaks strict complementarity. ([source](https://apmonitor.com/apps/books/course/engineering-optimization/pdf/solutions/ch11-kkt.pdf))

### `MATH-230` — lagrange_duality_lp (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume strong duality holds unconditionally for every linear program without verifying that at least one of the primal or dual problem is feasible.
- **WHEN:** When relying on primal-dual LP gap bounds or weak-Slater certificates in automated solvers and infeasibility detectors.
- **WHY:** Refined Slater's condition for affine constraints reduces to mere feasibility, so strong duality holds whenever primal or dual is feasible; however, when both primal and dual LPs are simultaneously infeasible, p* = +infinity and d* = -infinity, creating an infinite duality gap.
- **PROOF:** Boyd & Vandenberghe, Convex Optimization (2004, Section 5.2.3 eq. 5.27 & Section 5.2.4 "Lagrange dual of LP", p. 227): proves refined Slater guarantees d* = p* if either primal or dual LP is feasible, explicitly identifying simultaneous primal-and-dual infeasibility (Exercise 5.23) as the pathological LP case where strong duality fails. ([source](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf))

### `MATH-233` — computational_geometry_cancellation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER compute triangle area or relativistic kinematic factors via textbook Heron's formula sqrt(p(p-a)(p-b)(p-c)) on obtuse or needle-like triangles.
- **WHEN:** When computing areas, normals, or determinant-like phase-space factors where side lengths span large ratios (e.g., needle-like triangles with c << a ≈ b).
- **WHY:** Computing the semiperimeter p = (a+b+c)/2 rounds away small-edge bits against large edges before subtraction, causing catastrophic cancellation in (p-a) or (p-c) even where the true area Δ(a,b,c) is mathematically well-conditioned.
- **PROOF:** Kahan & Darcy (JAVAhurt.pdf, pp. 64-65) and Lafage (2020, arXiv:2012.02492v1, Section 3.8, Eq. 9-10): Heron's formula fails across a thickened boundary layer of needle-like triangles (and relativistic boson-electron squared mass ratios of 10^10); sorting a > b > c into (1/4)sqrt([a+(b+c)][c-(a-b)][c+(a-b)][a+(b-c)]) eliminates the cancellation. ([source](https://people.eecs.berkeley.edu/~wkahan/JAVAhurt.pdf))

### `MATH-236` — hessian_ill_conditioning (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT tune first-order gradient descent step sizes without accounting for the top Hessian eigenvalue λ1, nor expect first-order methods to match O(ε^-1.5) saddle-escape scaling.
- **WHEN:** When optimizing ill-conditioned non-convex matrix factorization or deep objectives whose Hessian exhibits large top-eigenvalue spectral gaps.
- **WHY:** Vanilla gradient descent is forced to use step size ~ 1/λ1 to avoid oscillation along the sharpest eigendirection, inflating non-convex first-order complexity to O((λ1/ε^2)·F0) and leaving ε^-2 saddle-escape scaling inferior to cubic-regularized Newton's O(ε^-1.5).
- **PROOF:** Doikov, Stich & Jaggi (2024, arXiv:2402.04843, Section 1 table) and Tripuraneni et al. (2018, arXiv:1711.02838v2, Section 1.1.1): basic GD suffers O((λ1/ε^2)·F0) non-convex complexity (vs. O((λ_{τ+1}/ε^2 + L^(1/2)/ε^(3/2))·F0) with rank-τ spectral preconditioning), while Nesterov-Polyak cubic regularization achieves O(ε^-1.5) Hessian oracle complexity vs. O~(ε^-2) for perturbed GD. ([source](https://arxiv.org/html/2402.04843))

### `MATH-237` — root_finding_convergence (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume that continuity of both f'(x) and the Newton map N(x) = x - f(x)/f'(x) guarantees a convergent neighborhood around a root z.
- **WHEN:** When designing damped or undamped Newton root-finders and relying on continuity of the iteration map near degenerate or oscillatory roots.
- **WHY:** Even when N(z) := z restores continuity at a zero where f(z) = f'(z) = 0, oscillatory terms in f' can prevent N(x) from approaching a limit or make Newton fail to converge arbitrarily close to z, whereas Secant iteration can converge on intervals where Newton fails.
- **PROOF:** Kahan (2016, RealRoots.pdf, Overview p. 2 & §7 p. 27, Lemma 7.1): exhibits f(x) = ∫_0^x t·sin^2(1/t) dt where f'(0) = f(0) = 0 causes N(x) to oscillate wildly without a limit as x -> 0, and notes on p. 4 that the convergence theorem connecting Newton to Secant has no converse—Secant can converge everywhere on an interval where Newton does not. ([source](https://people.eecs.berkeley.edu/~wkahan/Math128/RealRoots.pdf))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `MATH-189` — ordered_categorical_anchor_heterogeneity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume heterogeneous individuals or cultural groups use identical cutpoints or psychological anchors on a fixed numeric rating scale.
- **WHEN:** Analyzing subjective ordinal ratings (e.g., 1-to-7 goodness or appropriateness scores) collected across diverse participants or cultures.
- **WHY:** Respondents disproportionately cluster on midpoint (4) and extreme (1, 7) anchors, avoid unlucky numbers, and partition identical latent distributions into harsher or more generous labels, burying true treatment signal unless individual/cultural cutpoint variation is modeled.
- **PROOF:** Richard McElreath (Statistical Rethinking 2022, Lecture 11 - Ordered Categories) illustrating heavy piling on midpoint anchor 4 ("meh") and cross-cultural cutpoint shifts (Americans vs Eastern Europeans) on the same latent normal distribution. ([source](https://www.youtube.com/watch?v=-397DMPooR8))

### `MATH-209` — statistical_education_and_dogma (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat urgent, context-free statistical dogma (like 'always check residuals or the test is completely invalid') as precise scientific truth rather than vague pedagogical heuristics.
- **WHEN:** When applying generic intro-statistics checklists or methodological warnings across diverse real-world research designs without consulting study-specific details.
- **WHY:** From vague, context-free inputs, any logically sound rule must remain vague; treating exaggerated textbook warnings as absolute pass/fail gates diverts effort toward ritual compliance (like generic residual checks) while ignoring the actual causal and measurement structure of the study.
- **PROOF:** Richard McElreath, Statistical Rethinking 2022 Lecture 20 (Horoscopes): explains that textbook rules derived from vague study inputs can only yield vague advice, and scientific traditions exaggerate their catastrophic urgency ('stressful danger... completely invalid') mainly so students pay attention. ([source](https://www.youtube.com/watch?v=qV3eos7maGs))
