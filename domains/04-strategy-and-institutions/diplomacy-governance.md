# Governance, Diplomacy & Institutions (`52` constraints)

> Emergency-power capture, kleptocracy, sovereign defaults & voting traps  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (31)

### `GOV-042` — arrow_intransitive_all_cycle (`PRIMARY`)
- **DON'T:** NEVER assume that dropping transitivity while preserving Arrow's remaining fairness axioms—even with voter indifference allowed—leaves partial global ranking structure intact
- **WHEN:** Designing ranked-choice aggregation rules allowing weak preferences (ties) that enforce Unanimity, Independence of Irrelevant Alternatives, and non-dictatorship without enforcing transitivity
- **WHY:** Joint satisfaction of Arrow's axioms other than transitivity under weak preferences forces an aggregation containing an intransitive preference cycle that spans every single available alternative, completely precluding any global ranking information.
- **PROOF:** "Arrow's Impossibility Theorem as a Generalisation of Condorcet's Paradox" — generalization of D'Antoni's construction to weak preferences proving non-transitive Arrovian aggregations contain an all-alternative preference cycle ([source](http://arxiv.org/abs/2510.09076v3))

### `GOV-043` — hyperplane_arrangement_dictatorship (`PRIMARY`)
- **DON'T:** NEVER attempt to construct a non-dictatorial, half-space-sign-compatible aggregation rule over chambers of an indecomposable real central hyperplane arrangement
- **WHEN:** Aggregating m >= 2 agents' chamber positions over any indecomposable real central arrangement A with |A| >= 3 hyperplanes (including standard braid arrangements)
- **WHY:** Geometric indecomposability of the hyperplane arrangement constrains every map compatible with the half-space sign maps epsilon_H^+/- to collapse identically into a projection onto one component, mathematically forcing dictatorship.
- **PROOF:** "Chambers of Arrangements of Hyperplanes and Arrow's Impossibility Theorem" — Theorem proving that for |A| >= 3 and m >= 2, a real central hyperplane arrangement A is indecomposable if and only if every admissible map Ch^m -> Ch is a projection to a single component ([source](http://arxiv.org/abs/math/0608591v2))

### `GOV-044` — infinite_electorate_uncomputability (`PRIMARY`)
- **DON'T:** NEVER rely on infinite-electorate Possibility Theorem constructions to implement algorithmic or automated non-dictatorial social welfare functions
- **WHEN:** Building software or formal algorithmic voting mechanisms that invoke infinite-voter sets to bypass Arrow's finite-voter dictatorship result
- **WHY:** Even though non-dictatorial Arrovian social welfare functions exist set-theoretically for infinite electorates, Mihara proved that every voting system satisfying computability—even extended pairwise computability—is necessarily dictatorial, rendering non-dictatorial constructions uncomputable.
- **PROOF:** "Arrow's Impossibility Theorem: Computability in Social Choice Theory" — Mihara's computability results demonstrating that all computable and pairwise-computable social welfare functions satisfying Arrow's axioms remain dictatorial even over infinite voter sets ([source](http://arxiv.org/abs/2311.09789v1))

### `GOV-045` — restricted_domain_arrovian_trap (`PRIMARY`)
- **DON'T:** DO NOT assume that restricting voter preference domains away from the unrestricted domain automatically avoids Arrow's dictatorship impossibility
- **WHEN:** Imposing domain restrictions on finite-voter, finite-alternative preference profiles while hoping to recover non-dictatorial Arrovian aggregation
- **WHY:** Whenever the restricted preference domain preserves polarization and diversity over triples—a structural property captured in the 2-skeleton of the preference simplicial complex—Arrow's dictatorship impossibility continues to hold in full generality.
- **PROOF:** "A Generalization of Arrow's Impossibility Theorem Through Combinatorial Topology" — 2-skeleton simplicial complex proof generalizing Arrow's theorem to the restricted domain class of polarization and diversity over triples ([source](http://arxiv.org/abs/2402.06024v2))

### `GOV-046` — quantum_voting_tactical_exploit (`PRIMARY`)
- **DON'T:** DO NOT deploy quantum majority-rule voting systems assuming that violating the Quantum Arrow Conjecture eliminates strategic voting manipulation
- **WHEN:** Designing quantum-mechanical voting constitutions that leverage quantum states to escape classical Arrovian impossibility bounds
- **WHY:** While quantum majority rule violates the quantum analog of Arrow's Impossibility Theorem, the same quantum mechanics open new tactical-voting attack surfaces where coalitions exploit entanglement, interference, and superpositions for strategic advantage.
- **PROOF:** "Quantum voting and violation of Arrow's Impossibility Theorem" — quantum voting construction demonstrating violation of the Quantum Arrow Conjecture alongside tactical-voting strategies via entanglement, interference, and superpositions ([source](http://arxiv.org/abs/1501.00458v3))

### `GOV-047` — stv_involvement_paradox (`PRIMARY`)
- **DON'T:** NEVER assume Single Transferable Vote (STV) guarantees participation monotonicity where higher supporter turnout helps a winner or non-supporter turnout hurts a loser
- **WHEN:** Running multi-round ranked-choice elections under Single Transferable Vote (STV) in multi-member or single-winner political contests
- **WHY:** Under STV elimination and vote-transfer mechanics, additional ballots from a winner's own supporters can shift elimination order and turn that winner into a loser (positive involvement paradox), while extra ballots from a loser's non-supporters can make that loser win (negative involvement paradox), as observed in Scottish elections.
- **PROOF:** "Single Transferable Vote and Paradoxes of Negative and Positive Involvement" — worst-case STV involvement paradox analysis with documented real-world instances from political elections in Scotland ([source](http://arxiv.org/abs/2406.20045v2))

### `GOV-049` — distributed_arrovian_k_set_agreement (`PRIMARY`)
- **DON'T:** NEVER expect dropping IIA and relaxing consensus to k-set agreement to make distributed preference aggregation solvable under crash faults.
- **WHEN:** Aggregating public preference rankings across distributed nodes subject to crash faults in synchronous or asynchronous systems when IIA is dropped and consensus is relaxed to k-set agreement.
- **WHY:** Even after discarding Independence of Irrelevant Alternatives (IIA) and weakening single-preference consensus to k-set agreement, crash faults still prevent distributed processes from coordinating compatible preference rankings, reproducing Arrovian impossibility in both synchronous and asynchronous models.
- **PROOF:** Distributed Agreement in the Arrovian Framework (2024): impossibility theorems for distributed k-set preference agreement without IIA under crash faults in synchronous and asynchronous systems. ([source](http://arxiv.org/abs/2409.04685v2))

### `GOV-050` — distributed_arrovian_approx_agreement (`PRIMARY`)
- **DON'T:** NEVER assume epsilon-approximate preference agreement under Kendall tau or Spearman footrule metrics circumvents Arrovian impossibility in crash-prone distributed voting.
- **WHEN:** Distributed preference aggregation with crash faults (synchronous or asynchronous) where IIA is omitted and consensus is relaxed to epsilon-approximate agreement under Kendall tau, Spearman footrule, or any preference metric.
- **WHY:** Replacing exact preference consensus with metric proximity (even under extremely weak assumptions on Kendall tau or Spearman footrule distances) leaves nodes unable to guarantee bounded pairwise disagreement across crash-fault executions, triggering formal impossibility.
- **PROOF:** Distributed Agreement in the Arrovian Framework (2024): impossibility results for epsilon-approximate preference agreement under Kendall tau and Spearman footrule metrics under extremely weak assumptions. ([source](http://arxiv.org/abs/2409.04685v2))

### `GOV-051` — positional_committee_voting_paradox (`PRIMARY`)
- **DON'T:** NEVER treat the choice of positional weighting vector in multi-department committee elections as a neutral calibration that preserves a stable aggregate outcome.
- **WHEN:** Selecting an n-member committee (one of m candidates from each of n distinct departments) via positional voting procedures such as Borda count.
- **WHY:** Positional voting rules act as QS_m \wr S_n-module homomorphisms whose Schur's Lemma decomposition into simple submodules structurally discards voter preference subspaces; applying sufficiently different weighting vectors to the exact same ballots yields arbitrarily different committee outcomes.
- **PROOF:** Algebraic Voting Theory & Representations of S_m \wr S_n (2018): Schur's Lemma decomposition of positional voting as QS_m \wr S_n-module homomorphisms and the arbitrary-divergence voting paradox. ([source](http://arxiv.org/abs/1807.03743v1))

### `GOV-052` — quantitative_arrow_near_transitivity (`PRIMARY`)
- **DON'T:** NEVER deploy an IIA-preserving Generalized Social Welfare Function on 3 or more alternatives hoping rare non-transitivity avoids near-dictatorship or unanimity failure.
- **WHEN:** Designing a Generalized Social Welfare Function (GSWF) over k >= 3 alternatives that enforces IIA while allowing a small probability delta of non-transitive (cyclic) outcomes.
- **WHY:** By the tight quantitative Arrow theorem (combining Bonami-Beckner hypercontractivity and Borell's reverse hypercontractive inequality on the discrete cube), keeping non-transitivity probability at or below delta(epsilon) = C * epsilon^3 forces the GSWF to lie within epsilon distance of either a dictatorship or a Unanimity violation, collapsing egalitarian aggregation at cubic scaling.
- **PROOF:** A tight quantitative version of Arrow's impossibility theorem (2010): tight delta(epsilon) = C * epsilon^3 bound up to log factors via Bonami-Beckner and Borell reverse hypercontractivity on the discrete cube. ([source](http://arxiv.org/abs/1003.3956v1))

### `GOV-001` — constitutional_checks (`ENCYC`)
- **DON'T:** NEVER enact broad executive decree authority ("enabling acts") allowing the cabinet or head of government to make and enforce laws while bypassing both the legislature and head-of-state veto.
- **WHEN:** When granting emergency legislative powers ("remedy distress") inside a constitutional republic
- **WHY:** Stripping legislative and presidential oversight concentrates unchecked lawmaking and enforcement in the executive, enabling legal dismantling of constitutional checks and rapid transition to totalitarian rule.
- **PROOF:** The German Enabling Act of 1933 (Ermächtigungsgesetz), which empowered Chancellor Adolf Hitler's cabinet to legislate without the Reichstag or President Paul von Hindenburg, transforming the Weimar Republic into Nazi dictatorship. ([source](https://en.wikipedia.org/wiki/Enabling_Act_of_1933))

### `GOV-002` — constitutional_engineering (`ENCYC`)
- **DON'T:** DO NOT enact legislation directly contravening fundamental constitutional limits or retain rigid constitutional mandates that are politically infeasible to execute.
- **WHEN:** When a ruling faction attempts to pass unconstitutional statutes or when an unambiguous constitutional rule becomes politically impossible to enforce under polarization.
- **WHY:** Government institutions either falter by failing to perform what the law prescribes or lose authority entirely, pushing the polity from legal deadlock into regime collapse or civil war.
- **PROOF:** South African Coloured vote constitutional crisis (1950s) and the secession of southern U.S. states (1860–1861), as well as UK uncodified constitutional crises. ([source](https://en.wikipedia.org/wiki/Constitutional_crisis))

### `GOV-003` — constitutional_governance (`ENCYC`)
- **DON'T:** DO NOT exploit hyper-narrow legalistic interpretations of constitutional text to justify evading an acute governance crisis.
- **WHEN:** When governing officials face a severe national or institutional deadlock and invoke narrow textual readings of fundamental law to avoid resolving the underlying problem.
- **WHY:** Weaponizing narrow legalism prevents the constitution from performing its core conflict-resolution function, escalating into administrative paralysis, loss of political legitimacy, democratic backsliding, or government collapse.
- **PROOF:** Constitutional crisis mechanisms in political science, including breakdowns such as the 1975 dismissal of the Australian federal government and the 2007 Ukrainian crisis. ([source](https://en.wikipedia.org/wiki/Constitutional_crisis))

### `GOV-004` — constitutional_voting_design (`ENCYC`)
- **DON'T:** NEVER rely on unchecked simple-majority rule without counter-majoritarian protections for minority rights.
- **WHEN:** Under pure majority-rule governance where a consolidated numerical majority governs alongside vulnerable minority groups.
- **WHY:** Unconstrained majority preferences dominate the political landscape and legally authorize sidelining or repressing minority populations, turning formal majority voting into an instrument for non-democratic actions.
- **PROOF:** Institutional analysis of unchecked majority rule in John Stuart Mill's On Liberty and Alexis de Tocqueville's Democracy in America. ([source](https://en.wikipedia.org/wiki/Tyranny_of_the_majority))

### `GOV-005` — currency_union_macroeconomics (`ENCYC`)
- **DON'T:** DO NOT run persistent structural deficits inside a currency union without independent monetary policy, nor rely on procyclical austerity and nominal creditor haircuts without funding bank recapitalization.
- **WHEN:** When a currency-union member with structural economic weaknesses enters a recession unable to devalue its currency or conduct independent monetary policy.
- **WHY:** Without exchange-rate or monetary flexibility, adjustment falls entirely on repeated tax increases and spending cuts that contract GDP, spark social unrest and skilled emigration, and erode private-bank capital so heavily that nominal debt haircuts are partially eaten back by bank recapitalization costs.
- **PROOF:** Greek government-debt crisis (2009–2016): lack of eurozone monetary flexibility, 12 rounds of tax hikes/cuts triggering riots and brain drain, longest recession of any advanced mixed economy, and a 2011 50% private-bank haircut (€100bn nominal relief partially offset by bank recapitalization needs). ([source](https://en.wikipedia.org/wiki/Greek_government-debt_crisis))

### `GOV-006` — electoral_redistricting (`ENCYC`)
- **DON'T:** NEVER grant partisan majorities or incumbent legislators unchecked control over single-member electoral district boundary drawing.
- **WHEN:** When apportioning single-member representative constituencies under partisan or incumbent-controlled boundary authority
- **WHY:** Mapmakers deploy "cracking" (diluting opposition voters below win thresholds across districts) and "packing" (concentrating opposition supermajorities into minimal districts), letting politicians pick voters rather than voters picking representatives.
- **PROOF:** Governor Elbridge Gerry's 1812 Massachusetts redistricting bill (producing the salamander-shaped Essex County district) and subsequent partisan redistricting cycles. ([source](https://en.wikipedia.org/wiki/Gerrymandering))

### `GOV-007` — electoral_systems (`ENCYC`)
- **DON'T:** DO NOT adopt single-member district plurality (first-past-the-post) voting when the constitutional objective is sustained multiparty competition across non-localized electorates.
- **WHEN:** When designing legislative elections with single-member districts and plurality seat-allocation rules without geographically concentrated minor-party strongholds
- **WHY:** The mechanical effect denies seats to smaller parties falling short of district pluralities, triggering a psychological effect in which voters and parties defect to perceived viable contenders and compress competition into two parties.
- **PROOF:** Duverger's law comparing single-member plurality democracies against proportional representation and two-round majority systems. ([source](https://en.wikipedia.org/wiki/Duverger%27s_law))

### `GOV-008` — fiscal_monetary_separation (`ENCYC`)
- **DON'T:** NEVER finance ongoing government spending by directing the central bank to purchase sovereign debt with newly created money instead of taxing or selling bonds to private investors.
- **WHEN:** When a sovereign bypasses private bond markets and tax collection by borrowing directly from its central bank to fund public expenditures.
- **WHY:** Central bank bond purchases inject newly created base money directly into fiscal circulation without absorbing private savings, creating a severe risk of runaway inflation.
- **PROOF:** Statutory prohibitions on central bank debt monetization (monetary financing / net money creation) across modern jurisdictions to prevent runaway inflation. ([source](https://en.wikipedia.org/wiki/Debt_monetization))

### `GOV-009` — international_institutions (`ENCYC`)
- **DON'T:** DO NOT build a collective-security institution lacking its own armed force and relying on member states to enforce economically self-harming sanctions.
- **WHEN:** When designing an intergovernmental body to deter military aggression via collective security and economic sanctions
- **WHY:** Because sanctions impose economic losses on enforcing members and military intervention requires voluntary great-power commitments, Council powers shirk compliance and enforcement collapses.
- **PROOF:** The League of Nations (1920–1946), whose dependence on Britain, France, Italy, and Japan for troops and costly sanctions left it unable to enforce resolutions and led to its replacement by the UN. ([source](https://en.wikipedia.org/wiki/League_of_Nations))

### `GOV-010` — international_monetary_architecture (`ENCYC`)
- **DON'T:** DO NOT operate a multilateral fixed-exchange-rate gold-dollar convertibility system once low capital mobility, tight financial regulation, or reserve-issuer dominance erodes.
- **WHEN:** In a negotiated multi-state pegged currency order where foreign central banks convert national currencies into an anchor currency redeemable for gold bullion.
- **WHY:** Removing any of the three structural supports—capital immobility, tight regulation, or reserve-issuer dominance—undermines fixed-rate credibility, amplifies balance-of-payments deficits, and makes gold-dollar convertibility unsustainable.
- **PROOF:** Bretton Woods system (1944–1976): 44-nation IMF/IBRD regime requiring currency-to-USD and official USD-to-gold convertibility, which Barry Eichengreen showed depended on low international capital mobility, tight financial regulation, and dominant U.S. economic/gold reserves (two-thirds of global gold in 1944). ([source](https://en.wikipedia.org/wiki/Bretton_Woods_system))

### `GOV-011` — monetary_regime_stability (`ENCYC`)
- **DON'T:** NEVER unilaterally cancel the anchor currency's core gold convertibility while expecting the surrounding fixed-exchange-rate treaty regime to pause and later resume via reform.
- **WHEN:** When the reserve-currency issuer faces rising domestic inflation and currency-crisis threats under a fixed gold-exchange standard.
- **WHY:** Suspending the single load-bearing convertibility pledge immediately renders the entire Bretton Woods architecture non-functional; announced intent to resume convertibility after reforms fails because anchor credibility cannot be retroactively restored, permanently converting the system to floating fiat exchange rates.
- **PROOF:** Nixon shock (15 August 1971): unilateral cancellation of direct USD-to-gold convertibility alongside wage/price freezes and import surcharges, rendering the Bretton Woods system inoperative and forcing a de facto transition to floating fiat currencies by 1973 after all reform efforts failed. ([source](https://en.wikipedia.org/wiki/Nixon_shock))

### `GOV-012` — monetary_stabilization (`ENCYC`)
- **DON'T:** DO NOT attempt hyperinflation stabilization or currency redenomination without legally blocking the national bank from printing further unbacked paper currency.
- **WHEN:** When replacing a collapsed fiat currency after hyperinflation
- **WHY:** Without an enforceable halt to paper note issuance paired with credible asset backing (such as mortgage bonds), monetary expansion resumes and immediately devalues the replacement currency.
- **PROOF:** Late-1923 to 1924 Weimar stabilization via the mortgage-bond-backed Rentenmark (later Reichsmark), statutory blocking of Papiermark printing, and the 1924 Dawes Plan. ([source](https://en.wikipedia.org/wiki/Hyperinflation_in_the_Weimar_Republic))

### `GOV-013` — security_and_arms_control (`ENCYC`)
- **DON'T:** DO NOT deploy military capabilities whose offensive and defensive roles are indistinguishable during mutual distrust under offense-dominant conditions.
- **WHEN:** In an interstate security environment where rivals cannot verify peaceful intent, offensive and defensive weapons look identical, and military technology or geography gives offense the advantage over defense.
- **WHY:** Because adversaries cannot distinguish defensive strengthening from offensive preparation, one state's security buildup triggers fear, reciprocal arming, and an escalatory conflict spiral that leaves all parties worse off than mutual restraint.
- **PROOF:** Security dilemma (spiral model) formalized by John H. Herz (1950) and Herbert Butterfield (History and Human Relations), showing how offense-defense indistinguishability and offense advantage trap security-seeking states in a prisoner's dilemma. ([source](https://en.wikipedia.org/wiki/Security_dilemma))

### `GOV-014` — sovereign_debt_monetary_policy (`ENCYC`)
- **DON'T:** NEVER instruct a central bank to buy foreign hard currency with unbacked domestic paper currency "at any price" to service external obligations on top of unfinanced sovereign debt.
- **WHEN:** When a state holds massive wartime domestic debt (e.g., 156 billion marks in 1918) plus large external hard-currency or in-kind liabilities (e.g., 50 billion marks in 1921 reparations)
- **WHY:** Price-insensitive dumping of domestic fiat for hard cash destroys exchange-rate anchoring and ignites exponential currency collapse, wiping out nominal debt claims and triggering severe internal political instability.
- **PROOF:** Weimar Papiermark hyperinflation (August 1921–November 1923), where Reichsbank open-ended paper-for-cash purchases drove the mark from 320/USD (mid-1922) to 7,400/USD (Dec 1922) and 4,210,500,000,000/USD (Nov 1923). ([source](https://en.wikipedia.org/wiki/Hyperinflation_in_the_Weimar_Republic))

### `GOV-015` — sovereign_debt_structuring (`ENCYC`)
- **DON'T:** NEVER finance long-term public obligations predominantly through short-term sovereign bonds.
- **WHEN:** When a government relies on frequent short-term debt rollovers against a long-duration tax base and bondholders begin suspecting default risk.
- **WHY:** Maturity mismatch forces continuous refinancing; once lenders doubt repayment capacity, they immediately demand punitive interest rates on maturing tranches, turning liquidity anxiety into a self-reinforcing sovereign debt crisis.
- **PROOF:** Sovereign default vulnerability analysis: maturity mismatch between short-term bond financing and long-term tax-base asset value triggering abrupt sovereign debt crises. ([source](https://en.wikipedia.org/wiki/Sovereign_default))

### `GOV-016` — sovereign_debt_structuring (`ENCYC`)
- **DON'T:** NEVER accumulate heavy foreign-currency-denominated sovereign debt without corresponding foreign-currency repayment capacity.
- **WHEN:** When international investors refuse domestic-currency debt ('original sin') and a sovereign issues foreign-currency-denominated bonds exposed to exchange-rate depreciation.
- **WHY:** Any decline in the domestic currency's value instantaneously multiplies the local-currency fiscal burden of foreign-currency principal and interest, making repayment prohibitively expensive and forcing default.
- **PROOF:** Sovereign 'original sin' currency-mismatch trap in sovereign debt crises, where domestic currency depreciation renders foreign-currency-denominated bonds prohibitively expensive to service. ([source](https://en.wikipedia.org/wiki/Sovereign_default))

### `GOV-017` — sovereign_fiscal_reporting (`ENCYC`)
- **DON'T:** NEVER underreport sovereign budget deficits or public debt figures prior to mandatory external statistical audits.
- **WHEN:** When a sovereign borrower inside a monetary union faces a global downturn (e.g., Great Recession) while official deficit forecasts conceal more than half the actual shortfall.
- **WHY:** Statistical restatements under standardized auditing (e.g., Eurostat) shatter sovereign credibility overnight, spiking bond yield spreads and CDS risk-insurance premiums relative to benchmark peers (Germany) and locking the state out of private capital markets.
- **PROOF:** Greek government-debt crisis (late 2009): official 2009 deficit forecast proved less than half the final value and Eurostat revisions raised 2009 debt ~11% from $269.3bn to $299.7bn, triggering soaring spreads/CDS costs, three bailouts (2010, 2012, 2015), and a 2013 stock-market downgrade to emerging-market status. ([source](https://en.wikipedia.org/wiki/Greek_government-debt_crisis))

### `GOV-018` — strategic_geography_diplomacy (`ENCYC`)
- **DON'T:** DO NOT concede a buffer state's fortified mountainous borderland to an aggressive neighbor in a diplomatic settlement.
- **WHEN:** When an expansionist neighbor demands border regions that coincide with the defender's natural mountain barrier and fixed border fortifications
- **WHY:** Surrendering the fortified terrain barrier strips away the physical defensive obstacle shielding the state's interior, leaving the remaining territory militarily indefensible.
- **PROOF:** The 30 September 1938 cession of Czechoslovakia's fortified mountainous Sudetenland frontier to Nazi Germany under the Munich Agreement. ([source](https://en.wikipedia.org/wiki/Munich_Agreement))

### `GOV-019` — voting_systems (`ENCYC`)
- **DON'T:** NEVER run single-round first-past-the-post plurality elections with three or more candidates and no primary or winnowing mechanism.
- **WHEN:** When using single-winner plurality voting without pre-election candidate winnowing
- **WHY:** Plurality fails independence of irrelevant alternatives (IIA), enabling a non-viable losing candidate to siphon votes from a similar contender and flip the election winner merely by participating.
- **PROOF:** Social-choice evaluations of first-past-the-post elections lacking winnowing or primary stages. ([source](https://en.wikipedia.org/wiki/Spoiler_effect))

### `GOV-020` — voting_systems (`ENCYC`)
- **DON'T:** DO NOT adopt instant-runoff voting (IRV/RCV) or a two-round system (TRS) assuming complete immunity to spoiler effects.
- **WHEN:** When choosing a ranked or runoff single-winner voting rule for multi-candidate elections to eliminate spoilers
- **WHY:** Both IRV/RCV and TRS remain susceptible to spoiler effects during sequential elimination rounds, unlike Condorcet methods (vulnerable only to rare cyclic ties) or consistent-rating cardinal voting systems outside Arrow's theorem.
- **PROOF:** Arrow's impossibility theorem and social-choice comparisons of IRV/RCV and TRS against Condorcet and consistent-rating cardinal voting systems. ([source](https://en.wikipedia.org/wiki/Spoiler_effect))

### `GOV-021` — voting_systems (`ENCYC`)
- **DON'T:** NEVER use the largest remainders method or single transferable vote (STV/RCV-PR) in proportional representation if seat allocations must be invariant to zero-seat minor-party entrants.
- **WHEN:** When designing multi-member proportional representation seat-allocation formulas open to new minor-party ballot entrants
- **WHY:** Under largest remainders (new states paradox) or STV, a new party winning zero seats still perturbs remainders or transfer thresholds enough to shift seats between unrelated parties—a failure avoided by divisor methods and proportional approval.
- **PROOF:** The new states paradox in largest-remainders party-list PR and spoiler seat shifts in STV (RCV-PR), compared against divisor methods and proportional approval. ([source](https://en.wikipedia.org/wiki/Spoiler_effect))

## Tier A — Empirical Failure Modes & Postmortems (20)

### `GOV-037` — sovereign_uncertainty_premia (`PRIMARY`)
- **DON'T:** DO NOT model or price sovereign default risk and bond spreads assuming investors trust a single known state-probability distribution
- **WHEN:** Evaluating or forecasting sovereign debt spreads in emerging markets with low observed default frequencies but high macro-state ambiguity
- **WHY:** International investors fear that their probability model of the borrowing economy's underlying state is misspecified, so they demand steep uncertainty premia on bond holdings that inflate sovereign spreads far beyond what historical default frequency alone implies.
- **PROOF:** "Sovereign Default Risk and Uncertainty Premia" — general equilibrium sovereign debt model matching Argentina's bond spread dynamics and business cycles while keeping default frequency at historical low levels ([source](http://arxiv.org/abs/1512.06960v1))

### `GOV-038` — sovereign_bank_credit_nexus (`PRIMARY`)
- **DON'T:** NEVER treat deteriorating sovereign creditworthiness as fiscally isolated from private-sector corporate credit supply in bank-intermediated currency unions
- **WHEN:** Monitoring sovereign debt stress in economies where domestic commercial banks hold significant sovereign bond portfolios on their balance sheets
- **WHY:** A decline in sovereign creditworthiness reduces the market value of domestic banks' sovereign asset holdings and crowds out private lending, directly contracting firms' credit access and depressing real macroeconomic activity.
- **PROOF:** "Sovereign Default Risk and Credit Supply: Evidence from the Euro Area" — structural panel VAR with sign restrictions across Italy, Spain, Portugal, and Ireland during the European sovereign debt crisis ([source](http://arxiv.org/abs/2006.03592v1))

### `GOV-039` — sovereign_default_correlation_illusion (`PRIMARY`)
- **DON'T:** NEVER infer heightened cross-sector shock contagion during a sovereign default from unadjusted equity correlations or rely on macro indicators for 30-day risk forecasts
- **WHEN:** Analyzing market volatility regimes and systemic contagion across industry sectors during a sovereign default crisis over short 30-day horizons
- **WHY:** Cross-sector correlations appear to spike during default only because overall variance inflates—after variance adjustment, apparent propagation largely disappears—while negative-shock asymmetry hits 9 of 14 series and macroeconomic variables explain under 4% of 30-day ASPI forecast-error variance.
- **PROOF:** "Data-Driven Detection of Volatility Regimes and Sector-Level Asymmetry During Sovereign Default" — 1,559 trading days of Sri Lanka's ASPI and 13 sector indices showing variance-adjusted correlation collapse, <4% macro FEVD at 30 days, and negative-shock asymmetry in 9 of 14 series (0.647 persistence vs. 0.936 in COVID-19) ([source](http://arxiv.org/abs/2611.26967v1))

### `GOV-040` — reserve_depletion_default_trap (`PRIMARY`)
- **DON'T:** DO NOT rely on passive international reserve stockpiling meant solely for drawdown during downturns as a sovereign default buffer under dual trade shocks
- **WHEN:** Managing developing-economy external debt and FX reserves amid concurrent export-income declines and sharp import-price surges
- **WHY:** Accumulating reserves purely to deplete in bad times exhausts static buffers rapidly when export earnings fall and import bills spike, precipitating sovereign default unless backed by sustained non-debt inflows like remittances or reserves leveraged as borrowing collateral (which itself induces Dutch Disease effects).
- **PROOF:** "Comparative Analysis of Remittance Inflows- International Reserves-External Debt Dyad: Exploring Bangladesh's Economic Resilience in Avoiding Sovereign Default Compared to Sri Lank" — econometric comparison showing Sri Lanka's reserve-depletion model failed into default while Bangladesh combined remittance inflows (with Dutch Disease effects) and collateralized reserves ([source](http://arxiv.org/abs/2410.09594v2))

### `GOV-041` — sovereign_default_wrong_way_risk (`PRIMARY`)
- **DON'T:** NEVER price credit valuation adjustments (CVA) or funding valuation adjustments (FVA) on interest-rate or FX derivatives using linear correlation models under sovereign risk
- **WHEN:** Valuing counterparty credit and funding exposures on interest-rate and foreign exchange derivatives exposed to systemic crises or sovereign default tail events
- **WHY:** Linear correlation fails to capture wrong-way risk during sovereign defaults, where counterparty credit quality deteriorates at the exact moment derivative exposure spikes, severely underpricing CVA and FVA unless probability-weighted tail events are added explicitly.
- **PROOF:** "Wrong-way risk in credit and funding valuation adjustments" — tail-event probability-weighted CVA/FVA model applied to sovereign default scenarios for interest-rate and foreign exchange derivatives ([source](http://arxiv.org/abs/1208.5382v1))

### `GOV-022` — alliance_diplomacy (`ENCYC`)
- **DON'T:** DO NOT settle a treaty ally's territorial dispute in a great-power summit that excludes both the target state and its mutual-defense allies.
- **WHEN:** When negotiating territorial concessions demanded from an allied sovereign state during an undeclared border conflict
- **WHY:** Excluding the victim and counter-balancing allies guarantees settlement on the aggressor's terms, destroys alliance credibility, and invites immediate opportunistic territorial claims from neighboring states.
- **PROOF:** The 29–30 September 1938 Munich Agreement ("Munich Betrayal"), where Germany, the UK, France, and Italy excluded Czechoslovakia and the USSR, breaching France's 1924 alliance and 1925 military pact and triggering Polish and Hungarian demands on 21–22 September. ([source](https://en.wikipedia.org/wiki/Munich_Agreement))

### `GOV-023` — alliance_logistics (`ENCYC`)
- **DON'T:** DO NOT rely on military assistance guarantees from a non-contiguous ally without pre-negotiated overland transit rights through intervening states.
- **WHEN:** When a mutual-defense commitment requires an allied army to cross third-party sovereign territory to reach the conflict theater
- **WHY:** Intervening states fearing the transit force can deny passage during mobilization, nullifying the military guarantee in practice.
- **PROOF:** The September 1938 Czechoslovak crisis, when Poland and Romania refused Red Army transit across their territories, blocking Soviet military assistance to Czechoslovakia. ([source](https://en.wikipedia.org/wiki/Munich_Agreement))

### `GOV-024` — appeasement_diplomacy (`ENCYC`)
- **DON'T:** DO NOT make unilateral territorial or strategic concessions to an expansionist power to buy short-term peace.
- **WHEN:** When negotiating with an aggressive revisionist power actively pursuing territorial expansion despite prior treaty settlements
- **WHY:** Concessions fail to satiate expansionist goals, materially strengthen the aggressor's strategic position, and erode deterrence so the inevitable confrontation occurs on worse terms.
- **PROOF:** 1935–1939 Anglo-French appeasement toward Nazi Germany and Fascist Italy, culminating in the 30 September 1938 Munich Agreement ("peace for our time"), which allowed Hitler's Germany to grow stronger before World War II. ([source](https://en.wikipedia.org/wiki/Appeasement))

### `GOV-025` — civil_military_relations (`ENCYC`)
- **DON'T:** DO NOT coup-proof a regime by fragmenting security agencies and filling military command posts via family, ethnic, or religious loyalty instead of experience.
- **WHEN:** When structuring armed forces and security organs to prevent small-group seizures of power
- **WHY:** Prioritizing loyalty over competence and splitting security hierarchies degrades command coordination and battlefield capability, sharply reducing overall military effectiveness.
- **PROOF:** Empirical civil-military analyses of coup-proofing regimes documented across post-1950 state security architectures. ([source](https://en.wikipedia.org/wiki/Coup_d%27%C3%A9tat))

### `GOV-026` — coordinated_fx_intervention (`ENCYC`)
- **DON'T:** DO NOT execute coordinated foreign-exchange interventions to sharply appreciate surplus-partner currencies without accounting for domestic asset-price bubble spillovers.
- **WHEN:** When major economies conduct concerted FX market intervention to drive rapid depreciation of the reserve currency against major trade partners' currencies.
- **WHY:** Rapidly forcing down the reserve currency over two years (before requiring reversal under the Louvre Accord) distorts capital and liquidity conditions inside appreciating partner economies, fueling severe domestic asset-price bubbles such as late-1980s Japan.
- **PROOF:** Plaza Accord (22 September 1985): joint intervention by France, West Germany, Japan, the UK, and the U.S. to depreciate the USD against franc, Deutsche Mark, yen, and pound, requiring replacement by the Louvre Accord in 1987 and linked by commentators to Japan's late-1980s asset price bubble. ([source](https://en.wikipedia.org/wiki/Plaza_Accord))

### `GOV-027` — crisis_diagnostics (`ENCYC`)
- **DON'T:** DO NOT misdiagnose an internal constitutional crisis as an external rebellion or military coup when designing institutional remedies.
- **WHEN:** When state paralysis stems from governing organs failing to resolve disputes within fundamental law rather than outside factions challenging sovereignty by force.
- **WHY:** Rebellions challenge sovereignty from outside the government, whereas constitutional crises originate inside governing institutions via legal ambiguity, infeasibility, or non-performance; misclassifying the source leaves the underlying constitutional dysfunction unresolved while legitimacy erodes.
- **PROOF:** Political science taxonomy distinguishing internal constitutional crises (e.g., 1860–1861 U.S. secession, 1975 Australian dismissal, 2007 Ukraine) from external rebellions, coups d'état, and revolutions. ([source](https://en.wikipedia.org/wiki/Constitutional_crisis))

### `GOV-028` — monetary_governance (`ENCYC`)
- **DON'T:** DO NOT subordinate central bank monetary policy and inflation-targeting decisions to short-term electoral or political considerations.
- **WHEN:** When managing inflation targeting, price stability, and systemic financial stability through a national central bank.
- **WHY:** Allowing short-term political incentives to steer monetary decisions destroys the credibility of inflation-targeting commitments, weakening policy effectiveness and destabilizing both price levels and the broader financial system.
- **PROOF:** Modern central banking framework of Central Bank Independence, showing independent central banks maintain more credible and effective price-stability commitments than politically directed ones. ([source](https://en.wikipedia.org/wiki/Central_bank_independence))

### `GOV-029` — multilateral_institution_design (`ENCYC`)
- **DON'T:** DO NOT expect rival geopolitical blocs to ratify a global monetary architecture structurally anchored on a single hegemon's national currency and gold reserves.
- **WHEN:** When designing global monetary institutions (such as the IMF and IBRD) where one coalition power insists on dual-anchoring reserves to its domestic currency.
- **WHY:** Rival powers view the asymmetric reserve-currency anchor as an instrument of the issuer's financial dominance rather than neutral governance, withholding ratification even after participating in conference drafting.
- **PROOF:** 1944 Bretton Woods Conference (1–22 July 1944): U.S. control of two-thirds of world gold and insistence on anchoring the system to both gold and the U.S. dollar led Soviet delegates to attend deliberations but decline ratification, labeling the IMF and IBRD 'branches of Wall Street'. ([source](https://en.wikipedia.org/wiki/Bretton_Woods_system))

### `GOV-030` — organizational_governance (`ENCYC`)
- **DON'T:** DO NOT rely on formal direct-democratic charters or prophylactic bylaws alone to prevent administrative elite capture in a large organization.
- **WHEN:** When scaling a democratic party, union, or complex organization beyond direct small-group decision-making
- **WHY:** Technical and tactical coordination necessities force delegation to paid administrators, executives, spokespersons, and strategists who monopolize organizational machinery ("dominion of the elected over the electors") and steer member votes.
- **PROOF:** Robert Michels's 1911 study Political Parties analyzing European mass political parties and trade unions failing to sustain non-oligarchic internal democracy. ([source](https://en.wikipedia.org/wiki/Iron_law_of_oligarchy))

### `GOV-031` — post_collapse_constitutional_state (`ENCYC`)
- **DON'T:** DO NOT assume five years of monetary stabilization and diplomatic reintegration extinguish anti-treaty resentment and paramilitary extremism in a fragile republic.
- **WHEN:** When a newly established semi-presidential constitutional republic inherits an unpopular peace treaty, armed paramilitary factions, and prior hyperinflation ahead of an external macroeconomic shock.
- **WHY:** Temporary prosperity and diplomatic normalization leave underlying far-right hostility toward the treaty and its domestic signatories intact, creating latent regime fragility that turns lethal when renewed economic crisis hits.
- **PROOF:** Weimar Republic (1918–1933): early hyperinflation, political murders, and two paramilitary coup attempts followed by the 1924–1929 'Golden Twenties' stabilization, Locarno Treaties (1925), League of Nations entry (1926), persistent far-right anti-Versailles resentment, and collapse by March 1933. ([source](https://en.wikipedia.org/wiki/Weimar_Republic))

### `GOV-032` — post_war_treaty_design (`ENCYC`)
- **DON'T:** NEVER impose punitive reparations and a unilateral war-guilt clause (Article 231) while excluding the defeated state from negotiations and failing to permanently eliminate its capacity to recover.
- **WHEN:** When concluding a coalition peace settlement where victors hold conflicting security and economic goals and bar the vanquished power from pre-signing negotiations.
- **WHY:** Compromises among conflicting victor objectives yield terms too harsh to conciliate the defeated population yet too lenient to permanently neutralize it, leaving no party satisfied, prompting key guarantors to withhold ratification, and breeding durable revisionist hostility.
- **PROOF:** Treaty of Versailles (28 June 1919), Paris Peace Conference: exclusion of Germany from six-month Allied talks, Article 231 War Guilt clause, Keynes's 'Carthaginian peace' vs. Foch's leniency critiques, and U.S. non-ratification. ([source](https://en.wikipedia.org/wiki/Treaty_of_Versailles))

### `GOV-033` — regime_instability (`ENCYC`)
- **DON'T:** DO NOT launch an overt coup attempt against an authoritarian ruler without securing elite and military conviction that the takeover will succeed.
- **WHEN:** When initiating an illegal military or elite effort to unseat an authoritarian incumbent
- **WHY:** Coup success hinges on convincing actors of inevitable victory; if coordination stalls and the coup fails, the surviving autocrat purges opposition to consolidate greater power while locking the polity into a recurring coup trap.
- **PROOF:** 457 coup attempts recorded between 1950 and 2010 (~50% failure rate), where failed attempts in authoritarian systems strengthened incumbent rulers and increased future coup risk ("coup trap"). ([source](https://en.wikipedia.org/wiki/Coup_d%27%C3%A9tat))

### `GOV-034` — regulatory_governance (`ENCYC`)
- **DON'T:** DO NOT structure regulatory programs or subsidies with concentrated benefits for a small industry or group and diffuse costs spread across all taxpayers.
- **WHEN:** When designing statutory agencies, licensing rules, or fiscal programs affecting concentrated special interests versus the general public
- **WHY:** Under client politics, the small beneficiary constituency has intense incentives to co-opt policymakers while dispersed taxpayers lack coordination incentives to resist, resulting in agency capture and net societal loss.
- **PROOF:** Empirical studies of regulatory capture and client politics / rent-seeking where agencies are co-opted by regulated professions, industries, or localities. ([source](https://en.wikipedia.org/wiki/Regulatory_capture))

### `GOV-035` — sovereign_debt_covenants (`ENCYC`)
- **DON'T:** DO NOT assume altering fixed metal/FX convertibility or inflating away nominal obligations avoids credit-rating default penalties.
- **WHEN:** When a sovereign seeks to escape real debt burdens by printing money or ending/altering fixed convertibility into precious metals or foreign currency.
- **WHY:** Although nominal principal is formally paid in devalued currency, unilaterally altering convertibility terms breaches debt instrument covenants and is graded by credit rating agencies as an extraneous or procedural default, raising future risk premia.
- **PROOF:** Credit rating agency default taxonomy covering extraneous and procedural defaults when sovereigns unilaterally breach bond convertibility terms. ([source](https://en.wikipedia.org/wiki/Sovereign_default))

### `GOV-036` — treaty_diplomacy (`ENCYC`)
- **DON'T:** DO NOT architect and sign a binding multilateral security covenant as part of a peace treaty without securing domestic ratification support in the chief sponsoring power.
- **WHEN:** When an executive leader designs a global collective-security organization embedded in a peace treaty subject to domestic legislative ratification
- **WHY:** Failure to secure home ratification launches the security institution without its decisive superpower anchor, crippling deterrence and collective enforcement from inception.
- **PROOF:** U.S. President Woodrow Wilson winning the 1919 Nobel Peace Prize for architecting the League of Nations Covenant (Part I of the Treaty of Versailles) while failing to bring the United States into the League. ([source](https://en.wikipedia.org/wiki/League_of_Nations))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `GOV-048` — multiagent_llm_triage_alignment (`PRIMARY`)
- **DON'T:** DO NOT certify or deploy AI resource-allocation systems by optimizing or evaluating a single ethically aligned LLM agent in isolation
- **WHEN:** Deploying LLM agents in high-stakes allocation or governance workflows (such as hospital triage) where ethical alignment is tested per-agent or expected to override biased counterparts
- **WHY:** Even RAG-aligned single agents retain intrinsic framework biases (consistent with left-leaning LLM tendencies) and produce ethically inadequate isolated allocations; in multi-agent debate they cannot fully convert adversarially biased peers and instead act only as corrective patches, making system-level procedural evaluation mandatory.
- **PROOF:** "Beyond Arrow's Impossibility: Fairness as an Emergent Property of Multi-Agent Collaboration" — controlled 3-round hospital triage negotiation showing single RAG-aligned agents fail ethical adequacy in isolation, retain intrinsic framework biases, and only partially patch adversarially biased peers ([source](http://arxiv.org/abs/2604.13705v1))
