# Macroeconomics & Public Policy (`127` walls · `32` code-provable [25.2%] · `95` informal-only · `33` Diamond S3)

> Price controls, hyperinflation, Dutch disease, Jevons/Peltzman & Lucas critique  
> Pillar: [Strategy, Game Theory & Institutions](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (69)

### `ECON-056` — social_choice_universal_domain (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER replace Universal Domain with a single free-triple domain condition when proving Arrow-style impossibility theorems.
- **WHEN:** When defining the admissible preference-profile domain D for a social welfare function S: D -> R over |A| >= 3 alternatives.
- **WHY:** Requiring only that one triple of alternatives exhibits all conceivable individual preference orderings leaves enough structure for non-dictatorial, complete, transitive social welfare functions to exist alongside Arrow's other four axioms.
- **PROOF:** Blau (1957), 'The Existence of Social Welfare Functions', Econometrica Vol. 25, No. 2, pp. 302-313, refuting the 1951 first edition of Arrow's Social Choice and Individual Values (corrected to Universal Domain in the 1963 second edition). ([source](https://economics.stackexchange.com/questions/5305/seminal-papers-that-later-were-proven-to-contain-errors))

### `ECON-123` — ccp_default_waterfall_design (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER shift a CCP's fixed pool of prefunded waterfall resources toward Initial Margin at the expense of its mutualized Guarantee Fund assuming equal tail-shock protection
- **WHEN:** Calibrating the allocation between Initial Margin (IM), Guarantee Fund (GF), and CCP capital in a clearinghouse waterfall
- **WHY:** Initial Margin is strictly defaulter-pays and legally ring-fenced per member, meaning surviving members' excess IM cannot absorb another member's overrun, whereas Guarantee Fund contributions are mutualized across any default. Overweighting IM within a fixed total resource budget starves the CCP of cross-subsidizing buffers and causes earlier waterfall failure under concentrated member defaults.
- **PROOF:** Paddrik & Zhang (US Treasury OFR Working Paper 20-04, June 2020), analyzing PFMI filings across 60 global CCPs and US DTCC CDS positions under the 2015 CCAR Severely Adverse Scenario, prove that CCPs with higher IM-to-mutualized-funds ratios (North America averaging 85.2% IM / 13.5% GF / 1.3% CCP capital vs Europe 74.0% / 25.3% / 0.7% and Asia 69.2% / 18.7% / 12.2%) breach their default frontier at smaller shocks. ([source](https://www.financialresearch.gov/working-papers/files/OFRwp-20-04_central-counterparty-default-waterfalls-and-systemic-loss.pdf))

### `ECON-132` — envelope_theorem_mechanism_design (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER deduce the integral envelope formula V(t) = V(0) + integral_0^t f_t(x(s), s) ds from monotonicity or a.e. differentiability without proving absolute continuity.
- **WHEN:** Applying the envelope theorem to recover indirect utility or payment equivalence in mechanism design with arbitrary choice sets.
- **WHY:** The Lebesgue Fundamental Theorem of Calculus fails for singular monotone functions that are not absolutely continuous, dropping non-zero jump or Cantor-singular terms from the expected-rent integral and invalidating Myerson-style characterization proofs.
- **PROOF:** Paul Milgrom & Ilya Segal (2002, Econometrica, Theorem 2): monotonicity implies differentiability almost everywhere, not absolute continuity—the Cantor Devil's Staircase function is continuous, monotone, and has f'(t) = 0 almost everywhere, yet f(1) - f(0) = 1 != integral_0^1 f'(s) ds = 0; uniform integrability of f_t and absolute continuity of f(x, .) are required. ([source](https://web.stanford.edu/~isegal/envelope.pdf))

### `ECON-134` — social_choice_and_voting (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER extend Arrow's finite-dictator conclusion directly to infinite voter populations without accounting for non-principal ultrafilters ('invisible dictators').
- **WHEN:** Analyzing social welfare aggregation or formalizing Arrow's theorem in infinite-agent or continuum economies.
- **WHY:** Unlike finite sets where ultrafilters collapse to singletons, infinite voter sets allow non-constructive non-principal ultrafilters that satisfy non-dictatorship, Unanimity, and IIA simultaneously while disenfranchising cofinite subsets of voters.
- **PROOF:** Alan Kirman & Dieter Sondermann (1972, JET; formalized in reverse mathematics on arXiv:2306.06471v2): Arrovian Unanimity and IIA force winning coalitions to form an ultrafilter; on finite sets every ultrafilter is principal (one dictator), whereas infinite sets admit non-principal ultrafilters via the Axiom of Choice with no individual dictator, concentrating power on measure-zero sets. ([source](https://arxiv.org/abs/2306.06471v2))

### `ECON-135` — epistemic_finance_and_trade (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER invoke the Milgrom-Stokey No-Trade Theorem under a common prior without verifying that agents' information structures are partitional (S5-consistent).
- **WHEN:** Modeling epistemic trading equilibria, bounded awareness, or asymmetric information under generalized possibility correspondences.
- **WHY:** The no-trade proof relies on the law of iterated expectations across equivalence-class partitions; non-partitional knowledge fails to transmit opponents' conditioning events cleanly across higher-order beliefs, allowing mutually incompatible expectations to sustain trade.
- **PROOF:** Paul Milgrom & Nancy Stokey (1982) vs Ariel Rubinstein & Asher Wolinsky (1990, 'On the Logic of Agreeing to Disagree', TAU Working Paper 35): when agents' possibility correspondences P_i(omega) are non-partitional (violating reflexivity or positive introspection), the martingale property of posterior expectations breaks down and common-knowledge speculative trade occurs despite a common prior. ([source](https://arielrubinstein.tau.ac.il/papers/35.pdf))

### `ECON-136` — incomplete_markets_general_equilibrium (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume that introducing a new financial asset or partially completing incomplete markets is Pareto-improving in general equilibrium.
- **WHEN:** Evaluating financial innovation, market completion, or welfare effects of new derivative contracts in multi-good economies with incomplete risk sharing.
- **WHY:** In a second-best incomplete-markets economy, First Welfare Theorem guarantees do not hold; expanding trading opportunities changes endogenous wealth distributions and future spot prices, which can worsen every agent's equilibrium terms of trade simultaneously.
- **PROOF:** Oliver Hart (1975, Journal of Economic Theory, 'On the Optimality of Equilibrium when the Market Structure is Incomplete', cited in HHS incomplete-markets dissertation): constructed an explicit general-equilibrium counterexample where adding a new security alters future spot-commodity prices via pecuniary externalities so severely that all agents are strictly worse off in the new equilibrium. ([source](https://ex.hhs.se/dissertations/222004-FULLTEXT01.pdf))

### `ECON-161` — virtual_ecology_faucet_drain (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER tie creature respawn budgets to a closed-loop world resource pool without an active item-decay drain on crafted derivatives.
- **WHEN:** When players repeatedly harvest a base creature resource solely to grind crafting skill points and hoard or drip-sell the resulting finished goods.
- **WHY:** In a strict conservation-of-mass resource pool, raw materials converted into finished goods stay locked in player inventories until consumed or destroyed; skill-grinding players hoard low-velocity goods, driving the world's central resource pool to zero and halting creature spawns.
- **PROOF:** Origin Systems Ultima Online alpha/beta (1996-1997, lead designer Raph Koster; launched Sept 26, 1997): players killed sheep en masse to tailor "zillions of shirts" for crafting skill advancement and hoarded them, draining the central bank of wool so no new sheep could spawn (documented in Zach Simpson's "In-Game Economics of Ultima Online"). ([source](https://www.raphkoster.com/games/snippets/did-players-destroy-the-uo-ecology/))

### `ECON-163` — p2e_dual_tokenomics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER tie an uncapped reward token's primary burn sink exclusively to minting immortal, non-depreciating NFTs required for player onboarding.
- **WHEN:** When circulating NFTs exceed the per-player onboarding threshold (>3.5 Axies per holder vs 3 required) and secondary floor prices drop below breeding cost.
- **WHY:** Without a permanent NFT destruction ("burn") sink, the NFT stock grows monotonically; once secondary-market resale satisfies new entrants cheaper than breeding, breeding volume collapses—simultaneously destroying the sole reward-token burn sink and ~90% of protocol fee inflows.
- **PROOF:** Sky Mavis Axie Infinity (Oct 31, 2021, Naavik report): total Axies reached ~8.4M (~3.5 per holder vs 3 needed to play), driving Axie USD floor prices down >75% over 3 months; secondary transfers rose while new breeding fell, starving both the SLP burn sink and the Community Treasury (~19M AXS / ~$2.5B, ~90% from breeding fees). ([source](https://www.deconstructoroffun.com/blog/axie-infinity-deconstruction))

### `ECON-164` — monetary_policy_sinks (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT raise the utility-token burn cost of an optional crafting or breeding sink to fight token inflation after asset floor prices have fallen below mint cost.
- **WHEN:** When daily minting exceeds burning (>2x) because secondary NFT floor prices fell >50% and players stop minting new NFTs.
- **WHY:** Increasing the utility-token burn price of an optional minting action when the resulting NFT trades below cost makes minting negative-EV; rational actors abstain entirely rather than pay higher burn fees, causing total daily burns to fall further instead of absorbing excess supply.
- **PROOF:** Sky Mavis Axie Infinity (Sept 23, 2021, Naavik / Deconstructor of Fun): to curb exponential SLP oversupply, Sky Mavis raised SLP breeding costs by an average of +66% (while lowering AXS per breed from 2 to 1); daily newly bred Axies failed to recover and the SLP mint/burn imbalance worsened. ([source](https://www.deconstructoroffun.com/blog/axie-infinity-deconstruction))

### `ECON-018` — monetary_policy (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT charge positive interest on central-bank base-money loans while keeping the monetary base fixed and withholding central-bank net interest profits from fiscal or public circulation.
- **WHEN:** Sovereign monetary regimes where the central bank is the sole issuer of base money and lends reserves to commercial banks at positive nominal interest.
- **WHY:** Borrowers cannot collectively repay more base money (principal plus interest) than the central bank created unless net interest earnings exit the central bank without a repayment obligation; retaining those profits creates an insoluble base-money squeeze and growing debt owed to the central bank.
- **PROOF:** Monetary-circuit proof in the post: if the central bank lends $10 (the entire monetary base) at 10% interest ($11 owed) while the government spends $5, remitting the $1 central-bank interest profit to the Treasury cuts required taxes from $5 to $4, leaving $1 net in public hands to repay the $1 interest (as with the Fed's $78B Treasury remittance in 2013). ([source](https://economics.stackexchange.com/a/5470))

### `ECON-088` — rent_control_takings_remedies (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on inverse condemnation damages suits against a municipality to recover losses from confiscatory past rent-control ceilings where future rent adjustments are available.
- **WHEN:** When challenging California municipal rent-control ceilings that were previously set so low as to be confiscatory.
- **WHY:** Under the Kavanau rule reaffirmed in Galland v. City of Clovis, an administrative upward adjustment of future rents (a Kavanau adjustment) is generally sufficient to compensate landlords for prior confiscatory rent ceilings, thereby precluding a judicial claim for inverse condemnation damages.
- **PROOF:** Galland v. City of Clovis, 24 Cal. 4th 1003, 16 P.3d 130 (Cal. 2001), applying Kavanau v. Santa Monica Rent Control Bd., 16 Cal. 4th 761 (1997) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-090` — bank_holding_cross_guarantee_liability (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume transferring commercial banking assets to a sister bank insulates a commonly owned depository institution from sister-bank failure assessments under 12 U.S.C. § 1815(e) while it remains FDIC-insured.
- **WHEN:** When a bank holding company owns multiple FDIC-insured institutions and shifts commercial banking assets and liabilities out of one subsidiary, leaving it operating only trust services while retaining FDIC insurance.
- **WHY:** Under the Federal Deposit Insurance Act's cross-guarantee provision (12 U.S.C. § 1815(e)), the FDIC can validly assess the surviving commonly owned institution for the full amount of losses caused by its sister bank's failure—even after commercial banking operations ceased—and that assessment is not an unconstitutional Fifth Amendment taking.
- **PROOF:** Meriden Trust and Safe Deposit Co. v. FDIC, 62 F.3d 449 (2d Cir. 1995) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-119` — central_bank_nbfi_backstops (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy central-bank repo loans directly to leveraged funds trapped in a deleveraging spiral instead of lending to unleveraged parent sponsors or buying assets outright
- **WHEN:** Designing central-bank financial stability liquidity facilities for leveraged non-bank financial intermediaries (NBFIs)
- **WHY:** When forced selling is driven by contractual leverage limits and collapsing net worth rather than simple illiquidity, extending collateralized repo loans to the leveraged fund leaves its leverage ratio unchanged and fails to halt asset liquidation. Only equity injections (financed via conditional lending to parent investors) or temporary outright asset purchases break the deleveraging feedback loop.
- **PROOF:** Bandera & Stevens (Bank of England Staff Working Paper 1,070 / Bank Underground, Dec 2024) replicate the 2022 UK LDI crisis in a DSGE model and prove central-bank repo loans to LDI funds fail because they merely swap one form of debt leverage for another, whereas lending 0.23% of GDP to pension schemes conditioned on injecting equity into LDI funds matches the stabilizing effect of 0.9% of GDP in outright gilt purchases. ([source](https://bankunderground.co.uk/2024/12/05/stable-gilts-and-stable-prices-assessing-the-bank-of-englands-response-to-the-ldi-crisis/))

### `ECON-125` — ccp_recovery_mechanisms (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume Variation Margin Gains Haircutting (VMGH) protects surviving clearing members better than direct cash assessments or Initial Margin Haircutting (IMH) simply because VMGH avoids upfront member cash calls
- **WHEN:** Designing CCP end-of-waterfall loss-allocation rules and modeling equilibrium spillovers across clearing members and bilateral markets
- **WHY:** Although VMGH extends CCP survival under extreme shortfalls beyond finite assessment caps, haircutting outgoing VM gains starves liquidity-constrained winning firms of cash needed to honor external bilateral and client obligations. Those secondary defaults cascade back across the payment network onto clearing members—inflicting greater equilibrium losses on members than if they had funded direct assessments or IMH.
- **PROOF:** Paddrik & Zhang (OFR WP 20-04, June 2020, Appendix D, Fig. D.2 & Table D.1) compute network equilibria at α = 1.35× CCAR shock (Assessments cap at α=1.36, IMH at α=1.87): VMGH generates $4.9B total systemic loss vs $4.2B under Assessments/IMH, and clearing members themselves suffer higher absolute losses ($3.2B under VMGH vs $3.1B under Assessments and $3.0B under IMH). ([source](https://www.financialresearch.gov/working-papers/files/OFRwp-20-04_central-counterparty-default-waterfalls-and-systemic-loss.pdf))

### `ECON-140` — housing_price_regulation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extend rent-control caps to existing small multifamily buildings without accounting for legal tenure-conversion exits into owner-occupied housing
- **WHEN:** When municipalities expand rent stabilization to pre-existing small rental properties while leaving owner-occupied units or new construction exempt
- **WHY:** Unlike institutional owners of large complexes, owners of 2-to-4-unit buildings can economically exit the regulated rental market by converting units into condominiums or Tenancies in Common (TICs), permanently shrinking aggregate rental supply.
- **PROOF:** Diamond, McQuade & Qian (2018, NBER WP 24181 / AER 2019) studied San Francisco's 1994 ballot expansion of rent control to pre-1980 2-4 unit buildings and found treated buildings were nearly 10% more likely to convert to condos/TICs, reducing affected rental housing supply by 15% and driving city-wide market rents up 5.1%. ([source](https://www.nber.org/system/files/working_papers/w24181/w24181.pdf))

### `ECON-141` — housing_general_equilibrium_welfare (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate tenant-protection mandates solely on incumbent retention gains without pricing the general-equilibrium rent inflation imposed on non-incumbent renters
- **WHEN:** When policymakers score rent-control expansions using partial-equilibrium savings to seated tenants
- **WHY:** Shrinking the uncontrolled rental pool bids up market-clearing rents across the rest of the city and shifts redevelopment toward high-end exempt stock, generating aggregate welfare losses for future and unprotected renters that match or erase incumbent gains.
- **PROOF:** Diamond, McQuade & Qian (2018, NBER WP 24181) structural estimates for 1995-2012 found San Francisco's 1994 rent-control expansion delivered $2.9 billion in benefits to covered incumbent tenants ($2,300-$6,600/person/year), but caused an identical $2.9 billion in general-equilibrium welfare losses from the 5.1% city-wide rent spike. ([source](https://www.nber.org/system/files/working_papers/w24181/w24181.pdf))

### `ECON-142` — housing_supply_gentrification (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER combine strict caps on existing older rentals with full exemptions for demolished-and-rebuilt units if your goal is to curb neighborhood gentrification
- **WHEN:** When municipal housing ordinances cap rent increases on pre-cutoff buildings while exempting newly constructed replacements
- **WHY:** The sharp regulatory wedge between capped older units and exempt new construction makes tearing down moderate-income buildings and replacing them with high-end condos or luxury rentals profitable, accelerating income-stratified gentrification.
- **PROOF:** Diamond, McQuade & Qian (2018, NBER WP 24181) documented a 15% decline in renters in treated SF buildings alongside a 25% decline in renters in rent-controlled units relative to 1994 (growing to 20% and 30% in long-run specifications), with the gap driven by landlords demolishing old controlled stock to build exempt high-end housing. ([source](https://www.nber.org/system/files/working_papers/w24181/w24181.pdf))

### `ECON-143` — tenancy_regulation_displacement (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume vacancy-decontrol rent caps protect vulnerable low-tenure residents uniformly across rapidly appreciating neighborhoods
- **WHEN:** When tenancy rent control allows resetting rents to market between tenants while capping increases during occupancy
- **WHY:** Because resetting rent to market requires tenant turnover, rapid appreciation creates a large financial bounty for landlords to remove tenants via owner move-ins, Ellis Act exits, or cash buyouts—leaving newer residents less likely to remain in hot neighborhoods.
- **PROOF:** Diamond, McQuade & Qian (2018, NBER WP 24181) found that while rent control raised average address-stay probability by nearly 20% overall (strongest for older, long-tenured households), tenants in rapidly appreciating areas with short tenure by 1994 were less likely to remain at their addresses due to buyouts and evictions. ([source](https://www.nber.org/system/files/working_papers/w24181/w24181.pdf))

### `ECON-144` — environmental_transport_mandates (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER impose license-plate-digit weekday driving bans on private vehicles without anticipating multi-car household fleet arbitrage toward cheap older emitters
- **WHEN:** When urban air-quality agencies ration road access by plate digit rather than pricing emissions or congestion directly
- **WHY:** Households bypass single-day bans by buying an inexpensive second used vehicle with a complementary plate digit—expanding the total stock of vehicles in circulation and shifting fleet composition toward older, higher-emitting cars driven on unrestricted days.
- **PROOF:** Lucas Davis (2008, Journal of Political Economy 116(1):38-81) analyzed high-frequency air-monitoring data from Mexico City's 1989 'Hoy No Circula' ban and found zero evidence of air-quality improvement across pollutants, alongside evidence of increased total vehicles in circulation and a shift toward high-emissions cars. ([source](https://faculty.haas.berkeley.edu/ldavis/research.html))

### `ECON-146` — industrial_environmental_regulation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER set bifurcated fleet-average standards with a lower threshold for an adjacent vehicle class without locking out passenger-chassis reclassification
- **WHEN:** When regulators grant looser compliance thresholds to commercial or utility vehicle classes alongside strict passenger-car averages
- **WHY:** Moving a vehicle that falls short of the passenger-car target but exceeds the truck target from the car fleet into the light-truck fleet mathematically raises the reported average fuel economy of both fleets at once, fueling an SUV and light-truck boom.
- **PROOF:** Anderson, Fischer, Parry & Sallee (2010, NBER WP 16370, p. 3 & fn. 4) showed US CAFE rules set cars at 27.5 mpg vs. light trucks at 16-22.5 mpg, enabling automakers to raise reported averages for both fleets simultaneously by redesigning mid-efficiency passenger cars onto truck frames. ([source](https://www.nber.org/system/files/working_papers/w16370/w16370.pdf))

### `ECON-149` — ldi_collateral_loops (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER isolate leveraged liability-hedging vehicles in siloed legal wrappers with multi-day trustee approval lags away from parent pension assets
- **WHEN:** When leveraged duration funds rely on manual trustee sign-off to transfer cash collateral from parent balance sheets while daily variation margin is due before market open
- **WHY:** Even when consolidated sector solvency is sound (debt at 15–20% of total assets), balance-sheet segmentation forces the stand-alone leveraged vehicle toward technical default on repo/swap margin calls before parent cash arrives, triggering self-reinforcing gilt fire sales.
- **PROOF:** Bank of England Bank Underground (2024) on the Sept 2022 UK LDI crisis: LDI debt was only 15–20% of the combined LDI-pension sector balance sheet (£300B LDI assets), yet siloed LDI collateral & trustee lags forced £25B in gilt sales within 5 weeks (30% in the first 5 days), causing a ~7% gilt fire-sale discount and half of the total gilt price drop. ([source](https://bankunderground.co.uk/2024/07/26/what-caused-the-ldi-crisis/))

### `ECON-150` — central_bank_backstops (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on bank-intermediated central bank repo facilities alone to resolve a non-bank financial institution (NBFI) collateral fire sale
- **WHEN:** When commercial banks face balance-sheet and leverage-ratio constraints while NBFIs need urgent cash against stressed collateral during a sovereign bond selloff
- **WHY:** Banks hoard balance-sheet capacity during stress and decline to intermediate central-bank repo liquidity to leveraged non-banks, leaving only direct central-bank market-maker-of-last-resort asset purchases able to break the fire-sale loop.
- **PROOF:** IMF/SUERF Policy Brief No. 790 (2024) on the Oct 10, 2022 BoE Temporary Expanded Collateral Repo Facility (TECRF): despite expanding eligible collateral through Nov 10 to help banks lend to LDI funds, bank take-up remained minimal because post-GFC capital/leverage rules constrained bank intermediation, whereas direct BoE gilt purchases totaled £19.3B. ([source](https://www.suerf.org/publications/suerf-policy-notes-and-briefs/putting-out-the-nbfire-lessons-from-the-uks-liability-driven-investment-crisis/))

### `ECON-152` — bank_duration_risk (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit Economic Value of Equity (EVE) duration metrics from a bank board Risk Appetite Statement in favor of 12-month Net Interest Income ramps
- **WHEN:** When a bank funds rapid deposit growth with long-dated fixed-rate MBS/Treasuries while board risk limits measure only short-horizon NII rate ramps
- **WHY:** Short-horizon NII metrics make a duration-mismatched bank appear "asset-sensitive" and profitable during early rate hikes while hiding multi-billion-dollar present-value equity erosion captured by EVE until unrealized losses overwhelm capital.
- **PROOF:** Federal Reserve SVB Review (April 28, 2023): SVBFG's board Risk Appetite Statement tracked only a 12-month down-100 bps NII ramp and excluded EVE, leaving the full board unaware of years of EVE limit breaches as the FOMC hiked from 0–0.25% (March 2022) to 4.75–5% (March 2023) while SVB grew from $71B to >$211B assets (2019–2021). ([source](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf))

### `ECON-155` — bank_liquidity_runs (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a >150% Liquidity Coverage Ratio (LCR) as run-proof without deducting High-Quality Liquid Assets encumbered by intraday payment systems and CCP margin calls
- **WHEN:** When a bank with elevated LCR experiences rating downgrades or social-media solvency rumors alongside rising intraday payment and CCP margin postings
- **WHY:** Traditional 30-day LCR outflow assumptions underestimate 24/7 digital wealth-management run speeds, while payment networks and CCPs simultaneously demand HQLA collateral pledges that lock up liquidity buffers mid-run.
- **PROOF:** FSB 2023 Bank Failures Report (Oct 10, 2023): Credit Suisse held a 180% LCR and CHF 230B HQLA as of Sept 2022, yet suffered CHF 12–15B/day social-media-driven outflows in Oct 2022 and a second run starting March 15, 2023 where HQLA was rapidly depleted by payment and CCP posting requirements, forcing CHF 50B in SNB ELA/liquidity activation. ([source](https://www.fsb.org/uploads/P101023.pdf))

### `ECON-158` — fx_reserve_accounting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER evaluate a central bank's currency-peg defense capacity using headline gross FX reserves without netting off-balance-sheet forward and swap commitments
- **WHEN:** When a central bank intervenes heavily via forward FX swaps to defend a peg without disclosing encumbered forward dollar delivery obligations alongside spot reserves
- **WHY:** Forward intervention hides reserve burn temporarily while creating a hard cliff of future dollar delivery obligations; once market participants discover net usable reserves are near zero, speculative runs exhaust remaining spot liquidity within days.
- **PROOF:** Bank of Thailand Tom Yam Kung report & RiskHub 1997 crisis review: while Thailand reported $30.9B in gross reserves in June 1997 (down from $37.2B–$38.7B in 1996), BoT had committed $23.4B–$24B in 12-month forward FX obligations, leaving only $2.85B–$2.9B in usable net reserves and forcing the July 2, 1997 baht float (collapsing from 24.5 to 56.1 THB/USD by Jan 1998). ([source](https://www.bot.or.th/en/our-roles/special-measures/Tom-Yum-Kung-lesson.html))

### `ECON-005` — econometrics_difference_in_differences (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT apply unweighted standard difference-in-differences estimation when pre-intervention outcome trends diverge between intervention and comparison groups; reweight on pre-intervention outcome trends instead.
- **WHEN:** Observational difference-in-differences studies where pre-intervention outcome trajectories indicate a potential violation of the parallel trends assumption.
- **WHY:** Non-parallel pre-intervention trends directly violate the canonical DiD identifying assumption, biasing unweighted estimates unless intervention and comparison groups are reweighted to balance pre-intervention outcome trends under entropy-balancing assumptions.
- **PROOF:** arXiv paper 'Reducing bias in difference-in-differences models using entropy balancing' (arXiv:2011.04826v1) verifies via simulation that entropy balancing on pre-intervention outcome trends removes bias when the parallel trends assumption is not directly satisfied. ([source](http://arxiv.org/abs/2011.04826v1))

### `ECON-006` — econometrics_difference_in_differences (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT use an entire unmatched, substantially dissimilar control population in a difference-in-differences analysis spanning major historical or regulatory shocks.
- **WHEN:** Difference-in-differences studies evaluated across historical shocks (such as the 1990 Clean Air Act Amendments) when the overall control group differs considerably from the treated group.
- **WHY:** Historical events interact differentially with dissimilar baseline groups ('history interacting with group bias'), systematically distorting DiD estimates unless the control group is restricted to a closely matched subset of controls.
- **PROOF:** arXiv paper 'Constructing a More Closely Matched Control Group in a Difference-in-Differences Analysis: Its Effect on History Interacting with Group Bias' (arXiv:2009.06935v1) shows in simulations and an analysis of mountaintop removal mining (MRM) mortality after the 1990 Clean Air Act Amendments that a closely matched control subset reduces history-by-group bias and yields a 95% CI spanning adverse, null, and small beneficial effects. ([source](http://arxiv.org/abs/2009.06935v1))

### `ECON-007` — econometrics_difference_in_differences (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT assume canonical difference-in-differences ATT estimates are robust to omitted variable bias without quantifying confounding strength in the treatment assignment mechanism.
- **WHEN:** Canonical difference-in-differences designs (such as minimum wage effects on teen employment) where unobserved confounders can induce departures from parallel trends.
- **WHY:** Unobserved confounding violates parallel trends primarily in proportion to how strongly it governs the treatment assignment mechanism (through changes in treated treatment odds, treated-vs-control confounding imbalance, or treatment-odds variance explained among the untreated), directly biasing the ATT estimate.
- **PROOF:** arXiv paper 'Omitted Variable Bias in Difference-in-Differences Designs' (arXiv:2609.19386v1) derives the DiD ATT OVB formula showing bias is governed by treatment-assignment confounding via treated treatment-odds shifts, treated-control confounding imbalance, and untreated treatment-odds variation explained. ([source](http://arxiv.org/abs/2609.19386v1))

### `ECON-020` — panel_data_causal_inference (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT use conventional imputation-based ATT estimators in panel data with interactive fixed effects without explicit confidence-interval allowance for counterfactual approximation bias.
- **WHEN:** Estimating average treatment effects on the treated (ATT) in panel data models with interactive fixed effects where counterfactual imputation accuracy cannot be verified from observed data alone.
- **WHY:** Because counterfactual imputation accuracy is not identifiable solely from observed data, neglecting remaining approximation bias in conventional imputation estimators understates uncertainty and causes invalid coverage and misleading causal inference.
- **PROOF:** arXiv paper 'Bias-robust causal inference for panel data' (arXiv:2608.09837v2) demonstrates in simulations and an Election Day Registration application that conventional imputation estimators ignore counterfactual approximation error, producing misleading inference. ([source](http://arxiv.org/abs/2608.09837v2))

### `ECON-021` — panel_data_causal_inference (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT report unadjusted bias-aware minimax panel confidence intervals without correcting imputed counterfactuals using weighted untreated residuals when untreated residuals are available.
- **WHEN:** Constructing bias-aware minimax confidence intervals for panel-data ATT with interactive fixed effects.
- **WHY:** Omitting the weighted untreated residual correction couples bias protection with suboptimal estimation efficiency, unnecessarily inflating confidence interval widths by ~13% without improving coverage.
- **PROOF:** arXiv paper 'Bias-robust causal inference for panel data' (arXiv:2608.09837v2) shows that correcting imputed counterfactuals with weighted untreated residuals reduces confidence interval length by approximately 13% relative to uncorrected bias-aware inference while preserving empirical coverage. ([source](http://arxiv.org/abs/2608.09837v2))

### `ECON-129` — procyclical_initial_margin (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER deploy short-window VaR Initial Margin models at CCPs without Anti-Procyclicality (APC) floors and transparent forward margin simulation tools
- **WHEN:** Designing CCP initial margin models and cross-market liquidity stress scenarios for abrupt volatility spikes
- **WHY:** Backward-looking VaR IM models drift down during calm markets and then spike violently on volatility jumps, whereas slower-moving bilateral IM regimes remain flat—creating an abrupt, unpredictable cash drain toward CCPs at the exact moment participants face peak Variation Margin outflows and forcing procyclical asset sales.
- **PROOF:** BCBS-CPMI-IOSCO (Review of Margining Practices, Oct 2021) documents that during March 2020's 'dash for cash', variation margin calls surged sharply above Feb 2020 levels and centrally cleared Initial Margin spiked substantially with wide dispersion across/within asset classes, whereas non-centrally cleared IM stayed relatively stable. ([source](https://www.bis.org/publications/202110-consultation-review-margining-practices))

### `ECON-130` — public_goods_and_budget_balance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER attempt to tune Groves pivot terms h_i(v_{-i}) to achieve exact budget balance alongside efficiency and DSIC over unrestricted quasilinear domains.
- **WHEN:** Designing dominant-strategy truthful public-good or social-choice mechanisms with monetary transfers and expecting zero net subsidy.
- **WHY:** Because h_i(v_{-i}) cannot depend on agent i's report without breaking dominant-strategy truthfulness, the identity (n-1) sum_i v_i(x*(v)) + sum_i h_i(v_{-i}) = 0 cannot hold across all local variations of type profiles.
- **PROOF:** Green-Laffont (1977) & Holmstrom (1979) uniqueness and impossibility theorems (Levin, Stanford Econ 285 notes): any efficient DSIC mechanism on a convex quasilinear domain must be a Groves mechanism, and the Clarke pivot rule yields p_i(v) <= 0 for all agents, producing a strict budget deficit whenever pivotal agents alter the social optimum. ([source](https://web.stanford.edu/~jdlevin/Econ%20285/Vickrey%20Uniqueness.pdf))

### `ECON-131` — bilateral_trade_and_bargaining (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER claim an asymmetric-information bilateral trading mechanism is ex-post efficient, Bayesian IC, IR, and budget-balanced—nor apply the impossibility when type supports do not overlap.
- **WHEN:** Analyzing bilateral bargaining, double auctions, or quoting Myerson-Satterthwaite impossibility on specific valuation and cost distributions.
- **WHY:** Overlapping supports create a positive-probability region where information rents exceed total gains from trade without external subsidy, whereas disjoint supports with guaranteed gains from trade bypass the impossibility completely via a fixed posted price.
- **PROOF:** Roger Myerson & Mark Satterthwaite (1983, JET; Ohio State Game Theory Lecture 11): for continuous independent private buyer value v and seller cost c with overlapping supports, the expected virtual surplus deficit forces a subsidy to achieve ex-post efficiency; conversely, if inf(v) > sup(c) (non-overlapping supports), any posted price p in [sup(c), inf(v)] trivially satisfies all four properties. ([source](https://www.asc.ohio-state.edu/peck.33/gametheory/gameL11.pdf))

### `ECON-133` — social_choice_and_voting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER invoke Gibbard-Satterthwaite manipulability when the effective outcome range has only two alternatives or preferences are restricted to single-peaked domains.
- **WHEN:** Applying Gibbard-Satterthwaite impossibility to binary referenda, non-surjective rules, or one-dimensional ideological/spatial policy spaces.
- **WHY:** Restricting the domain to single-peaked rankings eliminates Condorcet cycles, and restricting the range to two outcomes removes the third alternative needed for the inductive dictatorship step, allowing genuinely strategy-proof democratic rules.
- **PROOF:** Allan Gibbard (1973) & Mark Satterthwaite (1975) theorem proofs (University of Pittsburgh CS1699 notes): the impossibility requires a surjective range of at least three alternatives and unrestricted linear-order domain; with two alternatives simple majority rule is strategy-proof and non-dictatorial, and on single-peaked domains the Median Voter rule is strategy-proof. ([source](https://people.cs.pitt.edu/~kirk/CS1699Fall2014/gibbard-sat.pdf))

### `ECON-166` — p2e_dual_tokenomics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER distribute a fixed daily token emission pool via dynamic pro-rata sharing across live active earners without an absolute per-user emission ceiling.
- **WHEN:** When active user participation declines during a downturn while fixed per-minute pool quotas continue distributing tokens to remaining live earners.
- **WHY:** Dynamic pro-rata pooling creates an inverse supply feedback loop: as users churn out in a bear cycle, the fixed pool divides among fewer active farmers, increasing each remaining seller's per-minute payout and maintaining relentless spot sell pressure when buy demand is weakest.
- **PROOF:** STEPN (FSL) GMT earning module (enabled Sept 28, 2022; FinDaS May 2025 tokenomics review): GMT (6B cap) splits daily pools 40% Classic / 60% Rainbow with 1-minute dynamic pro-rata settlement and no individual earning cap; when participation drops in downcycles, per-user GMT emissions rise while 18M GMT/month (0.3%) unlocks continue. ([source](https://www.findas.org/tokenomics-review/the-tokenomics-of-gmt))

### `ECON-001` — capital_taxation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT tax nominal capital gains without indexing the cost basis for inflation.
- **WHEN:** Long-term capital investments held across multi-year periods of positive inflation (e.g., 3.5% annually over 20 years).
- **WHY:** Inflation raises nominal asset prices even when real purchasing power is unchanged, so taxing the nominal gain confiscates real principal and forces negative real after-tax returns on zero real economic gain.
- **PROOF:** StackExchange numerical proof: $100 income taxed at 20% yields $80 invested; at 3.5% annual inflation over 20 years it doubles nominally to $160 (equal to $80 in real purchasing power), so a 20% tax on the $80 nominal gain ($16) leaves $72 in real spending power—an $8 real loss requiring returns of 125% of inflation just to break even. ([source](https://economics.stackexchange.com/a/330))

### `ECON-003` — econometrics_ai_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT allow an AI workflow to execute a named causal identification strategy without first enforcing an explicit method-data contract and data audit.
- **WHEN:** Running AI-assisted causal analysis where identification strategies can be named and executed faster than human analysts can audit them.
- **WHY:** Collapsing the barrier between naming an identification method and executing it induces method-data mismatch, where AI bypasses execution-time expertise and applies identification machinery to data that violate its prerequisites.
- **PROOF:** arXiv paper 'Vibe Econometrics and the Analysis Contract' (arXiv:2605.08071v1) defines 'method-data mismatch' in AI-assisted causal analysis and requires a method-data contract and data audit prior to making causal claims. ([source](http://arxiv.org/abs/2605.08071v1))

### `ECON-004` — econometrics_ai_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT publish or accept AI-assisted causal inference claims without an ex-ante pre-commitment defining what would count as a disconfirming result.
- **WHEN:** Producing causal claims in AI-assisted ('vibe methodology') workflows that can iterate rapidly across specifications.
- **WHY:** Without prior disconfirmation criteria, rapid AI iteration enables invisible forking across model specifications and identification choices, packaging fragile findings as rigorous causal results.
- **PROOF:** arXiv paper 'Vibe Econometrics and the Analysis Contract' (arXiv:2605.08071v1) formalizes 'invisible forking' across execution and presentation and proposes the Analysis Contract requiring a pre-commitment disconfirmation statement before any causal claim is made. ([source](http://arxiv.org/abs/2605.08071v1))

### `ECON-008` — econometrics_difference_in_differences (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT publish difference-in-differences causal claims without sensitivity statistics for minimum overturning confounding strength and formal bounds anchored to observed covariates or pre-trends.
- **WHEN:** Reporting empirical difference-in-differences estimates where unobserved confounding in treatment assignment cannot be ruled out.
- **WHY:** Without sensitivity thresholds specifying the minimum confounding strength required to overturn conclusions and formal bounds calibrated to observed covariates or pre-trends, researchers cannot tell whether an estimated ATT reflects a causal effect or OVB-induced parallel-trends failure.
- **PROOF:** arXiv paper 'Omitted Variable Bias in Difference-in-Differences Designs' (arXiv:2609.19386v1) introduces sensitivity statistics and ML-enabled formal ATT bounds calibrated against observed covariates and pre-trends, demonstrated on minimum wage and teen employment data. ([source](http://arxiv.org/abs/2609.19386v1))

### `ECON-011` — fractional-reserve-banking (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT abolish fractional reserve banking by restricting commercial bank lending strictly to M0 base cash.
- **WHEN:** Modern credit economies where bank deposit liabilities form ~98% of circulating money (<=2% reserve ratios) and private contracts carry fixed nominal debt obligations.
- **WHY:** Because deposit money created by bank lending is the de facto medium of exchange while existing nominal debt payments do not scale down with the money supply, restricting lending to M0 instantly slashes circulating money by ~98% and credit by a third or more, making non-bank debts unpayable and igniting cascading corporate defaults.
- **PROOF:** Reserve requirements are now down to 2% or less in most countries. So taken literally, the question is what happens to an economy when its money supply is reduced by 98%, and at the same time total lending shrinks by whatever proportion bank lending is of total lending in the economy (typically 1/3 or more). In the short run, congratulations, you no longer have an economy. Nobody can pay their non-bank debts any more, because there isn´t enough money to pay them with. Bear in mind debt payments do not automatically adjust to changes in the money supply. That triggers a debt cascade causing wide-spread company failure. ([source](https://economics.stackexchange.com/a/450))

### `ECON-015` — limits_to_arbitrage_bubbles (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT assume rational arbitrageurs will automatically trade against and burst an inflating speculative asset bubble before it crashes.
- **WHEN:** Markets with heterogeneous agents, noise traders, limits to arbitrage, and uncoordinated rational traders during speculative bubbles.
- **WHY:** Because rational traders face limits to arbitrage and cannot synchronize corrective shorting, their optimal response is to ride noise-trader momentum ("surf" the bubble), reinforcing rather than extinguishing mispricing until a herding bifurcation triggers a crash.
- **PROOF:** Paper "Market bubbles and crashes" (arXiv:0812.2449v1): synthesizes heterogeneous-agent models showing that limits to arbitrage and synchronization difficulties prevent rational agents from bursting bubbles early and instead incentivize them to anticipate noise traders and surf the bubble. ([source](http://arxiv.org/abs/0812.2449v1))

### `ECON-017` — monetary-measurement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT infer price inflation solely from growth in aggregate token or money stock, nor from price differences across isolated currency zones.
- **WHEN:** Analyzing closed-loop virtual/reputation economies or positive-sum point systems with fixed administrative prices and separate isolated sub-economies.
- **WHY:** Inflation measures rising nominal prices over time within a single currency area, not cumulative growth in total wealth/token balances; when unit prices and privilege thresholds remain fixed over time, expanding total stock increases wealth without devaluing purchasing power, and higher prices in separate closed sites reflect distinct economies rather than inflation.
- **PROOF:** these prices (1-point cost of each downvote and privilege thresholds) have never changed. And so, there has never been inflation. What has merely happened is that 'wealth' (the total stock of reputation points) has kept increasing... Each individual SE site is its own individual 'economy' that is sealed off from all other SE sites... What matters is whether 'prices' have changed over time, within each SE site. ([source](https://economics.stackexchange.com/a/27798))

### `ECON-022` — price-indices (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT include residential property purchase prices directly inside a Consumer Price Index (CPI).
- **WHEN:** Constructing or interpreting a Consumer Price Index designed to compare the cost of current-period consumption bundles across time.
- **WHY:** Property purchase prices bundle current housing consumption with the capitalized asset value of future housing services; mixing multi-period asset prices into a point-in-time consumption basket corrupts intertemporal comparisons instead of tracking the flow price of shelter (rents and owner-occupied equivalent rents).
- **PROOF:** Real estate prices are not the price of something consumed because they contain the value of current housing consumption but also the capitalized value of future housing consumption. As such, including house prices would make the CPI a mixture of consumption at different times, and therefore unsuitable for comparing the price of consumption bundles at distinct times. Instead, they use a purer measure of the price of housing consumption: rents. ([source](https://economics.stackexchange.com/a/4779))

### `ECON-023` — taxation-and-vat (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT structure small-scale service transactions as barter expecting VAT savings when annual turnover falls below the statutory VAT registration threshold.
- **WHEN:** Service providers operating below their jurisdiction's mandatory VAT registration turnover threshold (e.g., £85,000 in the UK, though unusually low at €1,345 in the Netherlands).
- **WHY:** Businesses below the statutory threshold are already exempt from registering and charging VAT on monetary sales, so replacing cash payments with direct barter incurs double-coincidence-of-wants search friction and multi-period valuation complexity for zero VAT reduction.
- **PROOF:** most countries with VAT have a significant 'VAT threshold'... In the UK, for example, the threshold is currently £85,000. So an individual could provide services not exceeding that amount in any year and would not have to charge VAT. If two such individuals were to enter into a barter arrangement, there would be no VAT saving. ([source](https://economics.stackexchange.com/a/20484))

### `ECON-084` — municipal_zoning_licensing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a valid municipal home-business license or topographic impossibility of rear-yard operation exempts ground-anchored equipment from rear-yard structure bans.
- **WHEN:** When operating a licensed home-based business under zoning ordinances defining "structure" as anything constructed on or attached to the ground.
- **WHY:** Broadly drafted zoning definitions of "structure" encompass concrete-anchored commercial equipment like a 12-by-12-foot satellite antenna, enabling the municipality to enjoin front-yard placement even where it granted a business license and lot topography prevents line-of-sight reception in the rear yard.
- **PROOF:** Gouge v. City of Snellville, 249 Ga. 91, 287 S.E.2d 539 (Ga. 1982) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-085` — environmental_mitigation_takings (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat mandatory wetland-mitigation land set-asides required as a condition for Clean Water Act Section 404 fill permits as automatically compensable Fifth Amendment takings.
- **WHEN:** When developing large commercial or industrial parcels (e.g., 2,425 acres) where the Army Corps of Engineers requires setting aside mitigation wetlands under 33 U.S.C. § 1344 to offset filled wetlands.
- **WHY:** Under the federal "no net loss of wetlands" permit-conditioning framework, requiring a developer to create and set aside mitigation wetlands (here 220.85 acres) in exchange for Section 404 authorization to impact other wetlands does not constitute a compensable taking of property under the Fifth Amendment.
- **PROOF:** Norman v. United States (Ct. Fed. Cl. post-trial opinion on 220.85-acre Double Diamond Ranch § 404 mitigation wetlands) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-087` — incremental_downzoning_takings (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume incremental municipal downzoning that effectively eliminates residential buildability on a sub-threshold parcel will automatically compel Fifth Amendment just compensation.
- **WHEN:** When holding sub-threshold parcels (under 10 acres) across multi-decade comprehensive plan revisions that step down allowable density (e.g., from 1 home/acre to 1 unit/10 acres) alongside an administrative beneficial-use determination process.
- **WHY:** As Judge Shepherd's dissent in Ganson Jr. highlights, appellate courts can allow local governments to ratchet down allowable density incrementally over time—effectively eliminating development possibilities on a parcel under 10 acres—without awarding just compensation as a classic physical or regulatory taking.
- **PROOF:** Ganson Jr. v. City of Marathon (Fla. 3d DCA denial of rehearing en banc, Shepherd, J., dissenting on Monroe County 1986 downzoning of <9-acre Beyer island) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-089` — rent_stabilization_corporate_tenancy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT draft or price rent-stabilization statutes assuming primary-residence rules terminate corporate prime tenancies if statutory carve-outs look only to subtenant residency.
- **WHEN:** When a rent-stabilization amendment (such as New York Chapter 940 of the Laws of 1984) grants not-for-profit institutional prime tenants renewal rights conditioned on "affiliated" subtenants' primary residence.
- **WHY:** Shifting the primary-residence requirement from the prime tenant to rotating affiliated subtenants enables an interminable corporate entity—which could never itself be a primary resident—to maintain stabilization coverage and compel renewal leases effectively in perpetuity.
- **PROOF:** Manocherian v. Lenox Hill Hospital (N.Y. App. Div. 1st Dep't Jan. 8, 1993 affirmance & Sullivan, J.P., dissent on N.Y. Laws 1984, ch. 940 covering 6 + 48 NYC units) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-091` — rent_control_vacancy_control (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enforce or assume "vacancy control" rent caps on incoming mobilehome buyers based on general space-rent review language when the ordinance lacks an express vacancy-control clause.
- **WHEN:** When a municipal rent-control initiative (such as Escondido Proposition K) regulates mobilehome space rents without an explicit provision maintaining current-tenant rent caps upon coach sale or transfer.
- **WHY:** Courts will not read implied vacancy control into a rent-review ordinance that omits an express vacancy-control mandate; park owners remain free to negotiate mutually agreeable rents with prospective coach purchasers, and municipal attempts to enforce implied vacancy caps will be enjoined.
- **PROOF:** Thomsen v. City of Escondido, 49 Cal.App.4th 884 (Cal. Ct. App. 1996) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-092` — wetland_lot_area_zoning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a subdivision lot rendered unbuildable by minimum upland-area zoning exclusions (zero wetland or flood-plain overlap) constitutes a per se categorical taking under Lucas.
- **WHEN:** When a municipal zoning by-law (e.g., Bedford § 6.2.1 requiring at least 26,000 sq ft with zero flood-plain or wetland overlay) causes building-permit denial on a non-compliant subdivision lot.
- **WHY:** Even where an upland-only minimum lot-area rule prevents residential construction on a specific 1965 subdivision parcel, the Land Court ruled that the permit denial neither deprives the owner of all economically beneficial use under Lucas nor establishes a taking under the four-factor test of FIC Homes of Blackstone.
- **PROOF:** Zanghi v. Board of Appeals (Mass. App. Ct., upholding Land Court ruling on Bedford zoning by-law § 6.2.1 and Lot 36) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-093` — regulatory_takings_investment_expectations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER base a Fifth Amendment regulatory takings claim on asset value losses caused by a statutory or regulatory restraint that already existed when the asset was purchased.
- **WHEN:** When an investor or operating firm acquires commercial assets with prior knowledge of an existing federal or local regulatory restraint.
- **WHY:** Under Creppel, Concrete Pipe, and Loveladies Harbor, a purchaser with notice of a restraint assumes the risk of economic loss and lacks a reasonable investment-backed expectation because the market already discounted the asset's purchase price for the restraint; takings compensation would confer an unearned windfall.
- **PROOF:** Maritrans Inc. v. United States (Ct. Fed. Cl., Hodges, J., quoting Loveladies Harbor, 28 F.3d 1171, and Creppel, 41 F.3d 627) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-094` — personal_property_takings_standing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT dismiss or discount Fifth Amendment takings exposure merely because the affected assets are personal property rather than real estate or operate in a heavily regulated industry.
- **WHEN:** When evaluating or defending regulatory mandates imposed on movable commercial capital goods (such as maritime tankers) in heavily regulated federal sectors.
- **WHY:** As held in Maritrans Inc. v. United States, neither non-real-property status nor heavy pre-existing federal regulation strips commercial chattels of Fifth Amendment property rights; courts reject categorical exclusions and evaluate takings claims on an ad hoc, fact-specific basis.
- **PROOF:** Maritrans Inc. v. United States (Ct. Fed. Cl., Hodges, J., ruling plaintiffs possess Fifth Amendment property rights in federally regulated tankers) ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `ECON-120` — mmlr_backstop_pricing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER anchor Market-Maker of Last Resort (MMLR) auction reserve cutoffs solely to a relative spread over market mid-yields in dislocated or illiquid securities
- **WHEN:** Calibrating central-bank emergency asset-purchase auctions to backstop dysfunctional bond markets without distorting price discovery
- **WHY:** In deeply illiquid or concentrated market segments such as long-dated inflation-linked bonds, bid-ask spreads widen and traded quotes disperse so sharply that observed 'market mid-yields' lose informational reliability. Pricing crisis auctions strictly at a relative spread over noisy mid-quotes risks either failing to clear distressed forced sellers or overpaying and subsidizing non-distressed dealers.
- **PROOF:** Alexander et al. (Bank of England Quarterly Bulletin, 2023) document that while a private reserve spread relative to market mid-yields worked for conventional gilts (£12.1B bought), expanding operations to index-linked gilts on Oct 11, 2022 (£7.2B bought) required imposing an additional absolute minimum 'reference yield' floor because wide price dispersion rendered market mid-yields poorly defined. ([source](https://www.bankofengland.co.uk/quarterly-bulletin/2023/2023/financial-stability-buy-sell-tools-a-gilt-market-case-study))

### `ECON-121` — settlement_cycle_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER compress securities settlement cycles to T+1 without verifying that cross-border FX funding swaps clear inside multilateral PvP instruction cutoff times
- **WHEN:** Shortening equity or bond clearinghouse settlement cycles to T+1 in markets reliant on cross-border FX funding
- **WHY:** Major multilateral PvP engines such as CLSSettlement are built around T+1/T+2 cycles with strict overnight submission cutoffs and exclude same-day (T+0) FX trades. Shortening securities settlement compresses post-trade confirmation windows across time zones and forces cross-border investors into T+0 FX swaps—inadvertently pushing FX funding out of riskless PvP protection into gross bilateral Herstatt exposure.
- **PROOF:** Drehmann et al. (BIS Quarterly Review, June 2026, 2025 Triennial Survey) find 37% of the $1.4 trillion/day in gross bilateral FX settlement stemmed from trade-type ineligibility—principally same-day (T+0) trades excluded by PvP submission cutoffs (such as 12:00 am CET)—and warn that T+1 securities settlement cycles increase T+0 FX funding swaps, shifting flows back into unprotected Herstatt risk and raising settlement fails ($1.4B/month with non-reporting financial institutions). ([source](https://www.bis.org/publications/qr-202606/uncovering-fx-settlement-risk-new-measures-2025-bis-triennial-survey))

### `ECON-122` — payment_gridlock_dynamics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on unilateral pay-after-receipt settlement timing controls across correspondent accounts as a systemic substitute for atomic PvP
- **WHEN:** Designing bank FX settlement risk controls for non-PvP currencies or non-member NBFI and corporate counterparties
- **WHY:** Holding outgoing currency legs until incoming counterparty payments reach finality transfers asymmetric principal risk onto the counterparty and creates an uncoordinated waiting game. Under market stress, participants symmetrically delay outgoing transfers to conserve intraday liquidity, converting local credit controls into system-wide payment gridlock.
- **PROOF:** Drehmann et al. (BIS Quarterly Review, June 2026) report that 3% of global daily FX settlement (and 10% of settlement with non-financial customers) relies on dealer bank accounts with timing controls, creating asymmetric exposure for clients and amplifying delayed settlements, liquidity hoarding, and reduced FX trading during stress. ([source](https://www.bis.org/publications/qr-202606/uncovering-fx-settlement-risk-new-measures-2025-bis-triennial-survey))

### `ECON-124` — ccp_default_waterfall_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER thin a CCP's mutualized Guarantee Fund to attract higher central clearing volume under the assumption that greater clearing participation monotonically lowers systemic loss
- **WHEN:** Evaluating clearing mandates or competitive CCP collateral concessions between clearing rate and guarantee fund sizing
- **WHY:** While higher central clearing shrinks bilateral counterparty networks during moderate shocks, it concentrates payment obligations onto a single clearing hub. If competition for clearing flow erodes the mutualized guarantee fund, extreme tail shocks exhaust the thinned waterfall and propagate amplified systemic losses through the centralized clearing network.
- **PROOF:** Paddrik & Zhang (OFR WP 20-04, June 2020, Fig. 6 & Fig. 9) show US CDS clearing rose from 31% (Oct 2014) to ~60% while mutualized guarantee fund shares declined; network equilibrium tests show +20% clearing lowers loss only for shocks α < 1.25× CCAR Severely Adverse, whereas for α ≥ 1.25×, 20% lower clearing with a strong guarantee fund yields strictly lower systemic loss than +20% clearing with a weak guarantee fund. ([source](https://www.financialresearch.gov/working-papers/files/OFRwp-20-04_central-counterparty-default-waterfalls-and-systemic-loss.pdf))

### `ECON-127` — ccp_governance_incentives (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a CCP's nominal Skin-in-the-Game (SITG) or bank-user ownership prevents margin under-sizing and tail-risk moral hazard
- **WHEN:** Evaluating CCP capital incentives, exchange-owned vs. bank-owned governance, and new-product risk approvals
- **WHY:** CCP equity slices are tiny relative to mutualized default funds and are typically sized as flat regulatory-capital percentages rather than risk-sensitive buffers, leaving clearing members exposed to 97%+ of tail losses. Meanwhile, user/bank-owned CCPs face collective governance pressure from member-owners to suppress daily margin costs, weakening pre-crisis solvency insulation.
- **PROOF:** Domanski, Gambacorta & Picillo (BIS Quarterly Review, Dec 2015, Box 1, Table A & fn 11) report that capital across the 5 largest swap CCPs equals just 2.6% of total margin plus default funds and is uncorrelated with product risk, while a probit model of EU15/US banks in 2007–09 finds higher crisis solvency deterioration in systems where CCPs were bank-owned. ([source](https://www.bis.org/publications/central-clearing-trends-and-current-issues))

### `ECON-128` — ccp_interconnectedness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER calibrate CCP concentration IM add-ons solely on single-CCP positions or neglect the reverse-repo market footprint of CCP cash collateral reinvestment
- **WHEN:** Assessing macroprudential CCP systemic risk across overlapping dealer memberships and wholesale money markets
- **WHY:** Large dealers fragment correlated exposures across multiple CCPs, leaving each CCP blind to the aggregate liquidation size of a defaulting common member and under-sizing concentration margins while exposing multiple CCPs to simultaneous default. Concurrently, CCPs reinvesting tens of billions in cash collateral via reverse repos can transmit sudden collateral shifts directly into repo funding rates and market liquidity.
- **PROOF:** Domanski, Gambacorta & Picillo (BIS Quarterly Review, Dec 2015) highlight cross-CCP IM underestimation when global dealers split positions across competing CCPs—causing simultaneous multi-CCP strain on common-member default—and document huge CCP cash-collateral reverse-repo footprints (end-2014 ICE held $40B cash of $68B collateral; LCH.Clearnet Ltd held $30B cash of $76B). ([source](https://www.bis.org/publications/central-clearing-trends-and-current-issues))

### `ECON-137` — agricultural_trade_forex_policy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ban concentrated imported agricultural inputs to conserve foreign exchange without verifying domestic biomass nitrogen balance and bulk-import freight parity
- **WHEN:** When a foreign-exchange-constrained country restricts synthetic agrochemical imports in favor of domestic organic substitutes
- **WHY:** Concentrated synthetic fertilizers pack far more plant-available nitrogen per dollar of purchase and ocean freight than bulky organic substitutes; banning synthetics forces emergency imports of either bulky organic inputs or finished staple food at a higher net foreign-exchange drain.
- **PROOF:** Drechsel et al. (2025, Food Security 17(3):585-602, IWMI/CGIAR) postmortem of Sri Lanka's April-November 2021 agrochemical ban showed across all scenarios—even a stepwise transition—domestic biomass could not supply sufficient nitrogen for rice and plantation crops, making organic fertilizer imports and emergency rice purchases far costlier in foreign currency than chemical fertilizer. ([source](https://www.cgiar.org/research/publication/on-the-feasibility-of-an-agricultural-revolution-sri-lankas-ban-of-chemical-fertilizers-in-2021/))

### `ECON-138` — energy_transition_grid_policy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER lock statutory shutdown dates for firm dispatchable baseload generation ahead of binding verified milestones for transmission buildout and backup capacity
- **WHEN:** When legislating multi-decade decarbonization pathways that pair intermittent renewables expansion with nuclear or coal phase-out deadlines
- **WHY:** Grid corridors and dispatchable backup plants suffer multi-year permitting and auction shortfalls; when firm capacity exits on an inflexible legal schedule regardless, the system accumulates massive redispatch, subsidy, and price-volatility liabilities while supply security deteriorates.
- **PROOF:** Bundesrechnungshof March 7, 2024 Special Report ('Energy transition not on track') found Germany's urgently needed electricity grid expansion was 6,000 km and 7 years behind schedule, 2023 onshore wind auctions awarded only half the statutory volume, backup power plant schedules were slipping, and grid expansion alone will require over €460 billion by 2045. ([source](https://bundesrechnungshof.de/en/reports/energy-transition-not-on-track-readjustments-urgently-needed))

### `ECON-139` — monetary_fiscal_coordination (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy statutory wage and price controls to suppress measured inflation while running expansionary monetary policy on the premise that inflation is cost-push
- **WHEN:** When central banks or executives blame wage-price spirals for inflation and substitute administrative incomes policies for aggregate-demand restraint
- **WHY:** Delegating inflation control to price boards removes the political constraint on central bank easing; excessive nominal demand builds latent inflationary pressure beneath frozen posted prices, which detonates once controls collapse or expire.
- **PROOF:** Edward Nelson (Federal Reserve Bank of St. Louis Working Paper 2004-001) documented how US and UK policymakers in the 1970s practiced 'monetary policy neglect'—delegating inflation control to wage-price boards while stimulating demand, leaving Cost of Living Council director John Dunlop admitting by March 1974 'we just don't know how to control inflation'. ([source](https://fraser.stlouisfed.org/files/docs/meltzer/nelgre04.pdf))

### `ECON-145` — urban_mobility_substitution_elasticity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT project emission cuts from weekend driving bans using pre-policy car-trip counts under the assumption drivers will shift to mass transit
- **WHEN:** When expanding plate-based driving restrictions to weekends or off-peak schedules where mass transit convenience lags
- **WHY:** Denied-car drivers substitute toward high-mileage cruising taxis or multi-car household vehicles rather than subways and buses, wiping out predicted emissions reductions despite near-universal police compliance and 48-hour impound penalties.
- **PROOF:** Lucas Davis (2017, Scientific Reports / PMC5289101) evaluated Mexico City's July 5, 2008 Saturday expansion of 'Hoy No Circula' (initially covering 2.3M weekday vehicles)—which ex-ante models predicted would cut Saturday emissions by 15%+—and found virtually zero discernible reduction across eight major pollutants and no increase in subway, bus, or light-rail ridership. ([source](https://pmc.ncbi.nlm.nih.gov/articles/PMC5289101/))

### `ECON-151` — central_bank_backstops (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT impose rigid short expiry cliff-edges on emergency market-functioning backstops before underlying fiscal shocks or NBFI recapitalization resolve
- **WHEN:** When sovereign yields resume climbing days after an emergency purchase backstop launches and dealers pre-position for the announced end date
- **WHY:** Market participants front-run the expiry cliff-edge by accelerating sales before the backstop closes, neutralizing initial stabilization unless either fiscal credibility is restored or backstop scope and daily capacity are expanded.
- **PROOF:** BoE Quarterly Bulletin (Nov 2023) & SUERF Policy Brief No. 790 (2024): after the BoE's Sept 28, 2022 intervention initially cut 30-year gilt yields >100 bps, yields resumed climbing Sept 30–Oct 12 as markets feared the pre-set Oct 14 expiration cliff-edge, forcing the BoE to double daily limits (£5B to £10B on Oct 10) and add index-linked gilts (Oct 11, buying £7.2B linkers + £12.1B conventionals) until the Oct 14–17 fiscal reversals. ([source](https://www.bankofengland.co.uk/quarterly-bulletin/2023/2023/financial-stability-buy-sell-tools-a-gilt-market-case-study))

### `ECON-153` — bank_liquidity_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT resolve internal EVE or liquidity stress-test limit breaches by loosening deposit-duration or outflow model assumptions instead of de-risking the balance sheet
- **WHEN:** When ALM or treasury committees respond to persistent EVE or ILST limit breaches by recalibrating deposit-beta or deposit-stickiness assumptions upward during a tightening cycle
- **WHY:** Rising policy rates actually shorten deposit duration as depositors migrate to higher-yielding money funds; cosmetic model tweaks erase red flags on dashboards while leaving real duration and liquidity shortfalls unaddressed.
- **PROOF:** Federal Reserve SVB Review (April 28, 2023): after EVE breached limits, SVBFG lengthened assumed deposit duration in April 2022 without removing balance-sheet risk; after repeatedly failing Reg YY Internal Liquidity Stress Tests (ILST) from July 2022, management weakened ILST assumptions in Oct 2022 to cut modeled liquidity needs, months before failing in March 2023. ([source](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf))

### `ECON-154` — bank_contingency_funding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat untested central bank Discount Window lines as live contingency funding without pre-positioned collateral and regular operational draw tests
- **WHEN:** When a bank lists central bank Discount Window borrowing in its Contingency Funding Plan without annual live operational tests or pre-pledged securities/loan pools
- **WHY:** Collateral valuation haircuts, pledge-transfer bottlenecks, and operational settlement cutoffs cannot be resolved within a 24-hour electronic run window, stranding solvent-looking assets while wire queues drain cash to zero.
- **PROOF:** Federal Reserve SVB Review (April 28, 2023): SVBFG did not test its capacity to borrow at the Federal Reserve Discount Window in 2022 and lacked appropriate prepositioned collateral and operational arrangements when $42B fled on March 9, 2023 and $100B queued for March 10. ([source](https://www.federalreserve.gov/publications/files/svb-review-20230428.pdf))

### `ECON-159` — currency_peg_defense (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER combine offshore foreign-currency banking windows (like BIBF) and sterilized FX intervention with a quasi-fixed peg over domestic real-estate credit booms
- **WHEN:** When short-term external debt exceeds usable FX reserves while sterilized intervention keeps domestic rates above foreign funding costs under a rigid peg
- **WHY:** Sterilization widens the carry spread and accelerates unhedged short-term FX borrowing into illiquid local assets (currency + maturity double mismatch), so any subsequent devaluation instantly turns currency shock into systemic borrower insolvency and banking collapse.
- **PROOF:** Bank of Thailand Tom Yam Kung report: 1992–1993 BIBF liberalization under a ~25 THB/USD peg swelled external debt to $109.3B (65% short-term, reserves/short-term debt 70.4%), while BoT bond sterilization raised domestic rates and pulled in more hot money until current-account deficits hit $14B (~8% of GDP); the July 1997 float forced closure of 56 of 58 suspended finance companies as real-estate NPLs hit 52.3%. ([source](https://www.bot.or.th/en/our-roles/special-measures/Tom-Yum-Kung-lesson.html))

### `ECON-160` — sovereign_bank_nexus (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER permit a central bank to recycle commercial banks' customer USD deposits into high-yield central bank swaps and sovereign Eurobonds to defend an unsustainable peg
- **WHEN:** When commercial banks offer above-market USD deposit rates funded solely by central bank swap premiums while sovereign debt and current-account deficits widen
- **WHY:** The central bank-bank-sovereign nexus turns ordinary retail dollar deposits into subordinated claims on an insolvent sovereign; once new dollar inflows stall, sovereign default wipes out bank equity multiples times over and forces de facto deposit freezes.
- **PROOF:** World Bank B5 PID (April 2024) & Lebanon Public Finance Report (Aug 2022): Banque du Liban's financial-engineering operations funneled commercial bank USD deposits into BdL/sovereign exposures to mask persistent deficits until inflows reversed in 2019; Lebanon's March 2020 default on ~$30B Eurobonds triggered >$75B in banking-sector losses (~4x GDP), freezing dollar deposits, shrinking nominal GDP from $52B to $18B (2023), and crashing LBP 98% to 140,000/USD. ([source](https://documents1.worldbank.org/curated/en/099041124092526719/pdf/P181623178903407187061e79ae6699195.pdf))

### `ECON-162` — p2e_dual_tokenomics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume play-to-earn utility token emissions will cycle into internal progression sinks when player acquisition is driven by wage-arbitrage scholarships.
- **WHEN:** When over 50% of active wallets belong to rent-sharing "scholars" in lower-wage regions whose daily goal is cashing out utility tokens to fiat.
- **WHY:** Scholars treat gameplay as shift labor rather than consumption: instead of burning earned utility tokens on breeding or upgrades, they dump daily net earnings onto external DEX pools to pay living expenses and sponsor splits, locking the mint-to-burn ratio persistently above 2:1.
- **PROOF:** Sky Mavis Axie Infinity (2021, Naavik / Deconstructor of Fun analysis): 60-65% of ~2.35M Axie holders were scholars (55% Philippines, 65-70% SEA) paying ~30% sponsor fees; SLP minting reached 100-200M/day vs 50-100M/day burned (mint/burn ratio ~2.5 and rising), crashing SLP from $0.30-$0.35 peaks to $0.05-$0.10. ([source](https://www.deconstructoroffun.com/blog/axie-infinity-deconstruction))

### `ECON-167` — virtual_wealth_inequality (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model virtual-economy money velocity or wealth distribution assuming inactive player stockpiles circulate, decay, or face carrying taxes like fiat capital.
- **WHEN:** When virtual items and currency in dormant accounts experience zero spoilage, storage fees, or taxation while top-decile accounts hold >85% of total wealth.
- **WHY:** Unlike real-world economies where mortality transfers estates and holding costs force capital deployment, MMO wealth sits untouchable in dormant wallets—locking >80% of value in illiquid items, driving extreme Gini concentration (0.90-0.97), and creating latent-supply overhang if veterans return.
- **PROOF:** CCP Games EVE Online Tranquility snapshot (July 26, 2020; Brenton Hooper, DiGRA 2020): All Players held 15.847 Quadrillion ISK (82.65% in items, 17.35% in ISK) with a Gini of 0.97 (top decile 98.26%; Activated Players >=20h Gini 0.90, top decile 85.34% vs global Gini 88.5), while inactive player wealth suffers zero decay or taxation. ([source](https://dl.digra.org/index.php/dl/article/download/1187/1187/1184))

## Tier A — Empirical Failure Modes & Postmortems (55)

### `ECON-058` — minimum_wage_low_skill_tax_coexistence (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER pair a binding pre-tax minimum wage with a positive tax rate on low-skilled labor when participation drives labor supply.
- **WHEN:** When labor supply adjusts primarily along the extensive (participation) margin, regardless of whether minimum-wage job rationing is efficient.
- **WHY:** Co-existence of a binding minimum wage and positive low-skill labor taxation is strictly second-best Pareto inefficient; lowering the pre-tax minimum wage while holding the post-tax wage constant via transfers funded by higher earners achieves a strict Pareto improvement.
- **PROOF:** Lee and Saez (2012), 'Optimal Labor Income Taxation', Handbook of Public Economics, Chapter 7. ([source](https://economics.stackexchange.com/questions/429/what-is-the-economic-purpose-of-increasing-the-minimum-wage))

### `ECON-059` — minimum_wage_rationing_welfare_assumption (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT claim a binding minimum wage increases aggregate welfare without verifying that induced unemployment hits lowest-surplus workers first.
- **WHEN:** When modeling occupational labor markets with endogenous wages to justify a minimum-wage price floor on efficiency grounds.
- **WHY:** Theoretical welfare gains from a minimum wage depend strictly on the strong rationing assumption that displaced workers are those with the lowest job surplus; if higher-surplus workers are rationed out of employment instead, the welfare improvement breaks down.
- **PROOF:** Lee and Saez (2012) occupational labor model welfare conditions, Handbook of Public Economics, Chapter 7. ([source](https://economics.stackexchange.com/questions/429/what-is-the-economic-purpose-of-increasing-the-minimum-wage))

### `ECON-068` — nonlinear_nk_determinacy (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER rely on local Blanchard-Kahn uniqueness to certify global equilibrium determinacy under passive monetary and positive-feedback fiscal policy.
- **WHEN:** When analyzing a nonlinear New Keynesian model with costly price adjustment under passive monetary policy and an active fiscal rule whose response to government liabilities is positive yet below the steady-state real interest rate.
- **WHY:** Even when local Blanchard-Kahn conditions hold, multiple off-saddle inflation trajectories still satisfy the private sector's transversality condition and converge asymptotically to the central bank's target rate, creating global indeterminacy.
- **PROOF:** "Fiscal Dominance and Global Determinacy" (2026-10-23) proves local Blanchard-Kahn uniqueness fails to rule out multiple off-saddle target-converging inflation paths when the fiscal response to liabilities is positive but below the steady-state real interest rate. ([source](http://arxiv.org/abs/2610.32963v1))

### `ECON-069` — fiscal_dominance_regime_design (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT expect global equilibrium determinacy in nonlinear New Keynesian models outside a pure fiscal dominance regime with zero debt feedback.
- **WHEN:** When ruling out self-fulfilling hyperinflations, liquidity traps, and off-saddle inflation paths in nonlinear New Keynesian monetary-fiscal models.
- **WHY:** Active monetary/passive fiscal regimes permit global indeterminacy with liquidity traps and self-fulfilling hyperinflations, and even weak positive fiscal feedback allows off-saddle paths; only primary surpluses set independently of real liabilities force off-saddle paths to violate transversality, no-Ponzi, or feasibility.
- **PROOF:** "Fiscal Dominance and Global Determinacy" (2026-10-23) shows that only pure fiscal dominance with liability-independent primary surpluses pins down a unique initial inflation jump onto the saddle path via the government debt valuation equation. ([source](http://arxiv.org/abs/2610.32963v1))

### `ECON-033` — inflation-targeting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT target 0% inflation in labor markets exhibiting downward nominal wage rigidity.
- **WHEN:** Economic downturns or negative labor-demand shocks where firms and workers resist nominal wage cuts.
- **WHY:** When equilibrium real wages must fall to preserve employment but nominal wages are downward-rigid, 0% inflation blocks real wage adjustment; firms instead clear labor markets via increased layoffs and job separations.
- **PROOF:** nominal wages seem to be downward rigid... in crises, once presented with the choice of more firings or reduction of wages, most firms/workers decide to not cut wages but rather respond to the slump with increased separations... the central bank can enforce a reduction in real wages through increased inflation rates, and thus preventing separations to some extent. ([source](https://economics.stackexchange.com/a/5862))

### `ECON-114` — trade_deficit_currency_devaluation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT suppress interest rates to weaken the domestic currency for "export competitiveness" in an economy running a large net trade deficit.
- **WHEN:** When policymakers attempt to boost domestic manufacturing by keeping rates low to depreciate the exchange rate in an import-dependent economy.
- **WHY:** Unlike major net exporters, a trade-deficit economy buys more foreign goods than it sells; weakening the currency raises the local cost of imported inputs and consumer goods, directly accelerating domestic inflation and stifling local industries.
- **PROOF:** Economics Explained ("How Has Turkey Been Going?"), explaining why Turkey's attempt to emulate China's currency-driven export model backfired because Turkey is a net importer with a large trade deficit. ([source](https://www.youtube.com/watch?v=aEirB081k1A))

### `ECON-147` — regulatory_credit_arbitrage (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER award statutory compliance credits for multi-fuel vehicle capability unless alternative refueling infrastructure exists to make real-world alternative fuel use credible
- **WHEN:** When environmental regulations grant bonus efficiency credits to dual-fuel or flex-fuel hardware rather than metered alternative fuel consumption
- **WHY:** Automakers cheaply equip inefficient sedans and SUVs with flex-fuel hardware to earn artificial mpg credits (treating vehicles as running 50% on ethanol) while drivers fill up on regular gasoline at normal stations, increasing net petroleum consumption.
- **PROOF:** A 2002 joint DOT/DOE/EPA report to Congress (cited in Alliance to Save Energy Fact Sheet & NBER WP 16370) found 1.2 million dual-fuel vehicles on US roads vs. only 5,236 alternative refueling sites out of 176,000 gas stations, concluding that extending the 1988 Alternative Motor Fuels Act credit through 2008 would increase US petroleum use by 1.2 billion gallons per year. ([source](https://fbaum.unc.edu/lobby/_107th/126_CAFE_Standards_2/Organizational_Statements/ATSE/ATSE_Increasing_Automobile_Fuel_Efficiency.htm))

### `ECON-156` — currency_peg_defense (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER defend an overvalued currency peg with steep emergency policy-rate hikes while the domestic economy is locked in a balance-sheet recession
- **WHEN:** When domestic real interest rates are already contractionary and domestic equities rally during an emergency rate-hike announcement intended to defend a currency floor
- **WHY:** Markets recognize the rate defense is time-inconsistent because punitive rates will bankrupt domestic mortgage and corporate borrowers, signaling imminent capitulation and accelerating speculative selling rather than deterring it.
- **PROOF:** RiskHub analysis of Bank of England Nov 1992 Quarterly Bulletin on Black Wednesday (Sept 16, 1992): with the UK in recession, raising MLR from 10% to 12% at 11:00 am and announcing 15% at 2:15 pm left sterling pinned at its DM 2.7780 floor while the FTSE 100 rallied +8.3 points, forcing ERM suspension at 7:30 pm, reversal back to 10%, and a ~£3.3B UK Treasury loss. ([source](https://riskhub.org/blogs/the-1992-black-wednesday-currency-crisis))

### `ECON-048` — systemic_risk_and_forecasting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT apply Central Limit Theorem or thin-tailed statistical models to forecast outcomes in internet-connected, interdependent systems.
- **WHEN:** Modeling demand, market moves, or societal outcomes in networked environments where agents observe and imitate each other across regions.
- **WHY:** Interdependence ('complexification') violates the statistical independence assumption required for the Central Limit Theorem, converting distributions from thin-tailed to fat-tailed and prone to extreme events that standard models cannot predict.
- **PROOF:** Nassim Nicholas Taleb, 'Black Swans, Fragility, and Mistakes' (03-May-2010), citing how cross-border correlated behavior (e.g., movie buyers in New York reacting to buyers in Spain) breaks independence and produces unforecastable fat tails ('Black Swans' / 'Grey Swans'). ([source](https://www.youtube.com/watch?v=J2g0atBzmW0))

### `ECON-066` — hank_debt_liquidity_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT rely solely on micro-level household heterogeneity moments to calibrate fiscal inflation and determinacy in 2-asset HANK models.
- **WHEN:** When using analytically tractable or quantitative two-asset Heterogeneous Agent New Keynesian (HANK) models to evaluate monetary-fiscal interactions.
- **WHY:** Household heterogeneity shapes the liquidity value of public debt without pinning it down, so asset-market assumptions unrelated to standard micro moments generate wildly disparate predictions for inflation, model determinacy, and fiscal self-financing unless disciplined by macro evidence on public debt and treasury returns.
- **PROOF:** "How much inflation can fiscal policy create? Separating household heterogeneity and liquidity" (2024-03-01) demonstrates disparate 2-asset HANK fiscal-inflation and determinacy outcomes across micro-moment-equivalent asset market assumptions. ([source](http://arxiv.org/abs/2403.00471v3))

### `ECON-067` — fiscal_last_mile_inflation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume that disciplining public-debt liquidity with treasury-return data eliminates persistent last-mile inflation after large fiscal shocks.
- **WHEN:** When forecasting post-shock disinflation paths following large fiscal expansions in macro-disciplined two-asset HANK frameworks.
- **WHY:** Calibrating the liquidity channel to macro evidence on public debt and treasury returns moderates the inflationary impact of public debt dynamics but leaves it non-negligible, still generating persistently elevated last-mile inflation.
- **PROOF:** "How much inflation can fiscal policy create? Separating household heterogeneity and liquidity" (2024-03-01) shows that even macro-disciplined public-debt liquidity dynamics produce persistently elevated "last mile" inflation after large fiscal shocks. ([source](http://arxiv.org/abs/2403.00471v3))

### `ECON-071` — hyperinflation_lucas_critique (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER fit a single time-invariant nonlinear-feedback parameter set across an entire hyperinflation episode spanning monetary or fiscal policy shifts.
- **WHEN:** When calibrating power-law nonlinear-feedback (NLF) hyperinflation models across multi-year episodes interrupted by stabilization or policy reforms.
- **WHY:** Policy regime changes alter private agents' inflation feedback behavior mid-episode—consistent with the Lucas critique—invalidating constant-parameter trajectories and critical-time crash forecasts.
- **PROOF:** "Hyperinflation in Brazil, Israel, and Nicaragua revisited" (2016-01-01) shows Brazil's hyperinflation time series cannot be fit with a unique parameter set due to policy-induced structural breaks. ([source](http://arxiv.org/abs/1601.00092v3))

### `ECON-073` — hyperinflation_regime_crossover (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT interpret empirical price paths as uncontaminated finite-time singularities when a cross-over to a stationary inflation regime is underway.
- **WHEN:** When diagnosing super-exponential hyperinflationary divergence using generalized Cagan positive-feedback ODEs or discrete double-exponential approximations.
- **WHY:** An emerging cross-over toward a stationary regime significantly contaminates super-exponential growth, causing deviations from pure power-law singularity dynamics observed in terminal crashes.
- **PROOF:** "Finite-Time Singularity Signature of Hyperinflation" (2003-01-06) contrasts clean singularity fits in Germany, Hungary, Peru, and Bolivia against stationary-regime contamination in Brazil, Israel, and Nicaragua. ([source](http://arxiv.org/abs/physics/0301007v1))

### `ECON-077` — zlb_fiscal_austerity_traps (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT enforce rigid debt-targeting fiscal rules during deflationary slumps when nominal interest rates hit a binding lower bound.
- **WHEN:** When nominal monetary policy is constrained at the effective lower bound in economies populated by finite-horizon overlapping-generations agents.
- **WHY:** Under debt-targeting rules, forward-looking agents anticipate post-slump fiscal austerity following deflationary downturns, depressing demand and exacerbating self-fulfilling liquidity traps.
- **PROOF:** "Fiscal Stimulus of Last Resort" (2021-04-06) proves that debt-targeting rules heighten self-fulfilling liquidity-trap risk at the nominal lower bound due to anticipated post-deflation austerity. ([source](http://arxiv.org/abs/2104.02753v1))

### `ECON-078` — zlb_fiscal_overstimulus_instability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT calibrate counter-deflationary fiscal stimulus of last resort above the sustainable threshold at a binding nominal interest rate lower bound.
- **WHEN:** When deploying activist intertemporally balanced tax cuts or transfers to pull an economy out of a ZLB liquidity trap toward the inflation target.
- **WHY:** Overly aggressive fiscal responses to disinflationary trajectories generate spiral dynamics around the liquidity-trap steady state rather than monotonic convergence, reintroducing global indeterminacy.
- **PROOF:** "Fiscal Stimulus of Last Resort" (2021-04-06) demonstrates that overly aggressive fiscal stimulus of last resort triggers spiral dynamics around the liquidity-trap steady state and causes global indeterminacy. ([source](http://arxiv.org/abs/2104.02753v1))

### `ECON-070` — hyperinflation_singularity_estimation (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT collapse primitive model parameters into composite groups when estimating hyperinflation finite-time singularities from noisy price indices.
- **WHEN:** When fitting power-law adaptive-expectations hyperinflation models (such as Sornette-Takayasu-Zhou) to measured consumer price index time series.
- **WHY:** Combining theoretical parameters obscures how price-index measurement errors propagate into the estimated critical crash time, preventing unambiguous uncertainty quantification via Monte Carlo simulation.
- **PROOF:** "Finite-time singularity in the evolution of hyperinflation episodes" (2008-02-25) re-parameterizes the Sornette-Takayasu-Zhou model explicitly in uncombined parameters for Weimar Germany, Peru, Greece, Yugoslavia, and Zimbabwe. ([source](http://arxiv.org/abs/0802.3553v1))

### `ECON-072` — hyperinflation_singularity_degeneracy (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT force a finite-time singularity crash date from a power-law nonlinear-feedback model when estimation drives the exponent beta toward zero.
- **WHEN:** When applying finite-time singularity hyperinflation models to milder or slower-accelerating hyperinflationary episodes (such as Israel).
- **WHY:** As the nonlinear feedback exponent approaches zero, the power-law singularity degenerates into a linear feedback formulation that mathematically admits no finite-time critical crash date.
- **PROOF:** "Hyperinflation in Brazil, Israel, and Nicaragua revisited" (2016-01-01) demonstrates that fitting Israel's weaker hyperinflation yields beta -> 0, collapsing to linear feedback with no predictable crash time t_c. ([source](http://arxiv.org/abs/1601.00092v3))

### `ECON-024` — capital_taxation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cut long-term capital gains tax rates expecting to raise net national savings in a fully leveraged economy.
- **WHEN:** Economies where households and firms are fully leveraged and aggregate borrowing matches or offsets gross saving.
- **WHY:** Lower tax rates tied to holding duration incentivize holding existing assets longer rather than increasing aggregate net saving, because concurrent borrowing neutralizes gross saving gains.
- **PROOF:** US historical evidence cited in the post: preferential long-term capital gains rates (1921–1986), the 1991 28% cap, and 1997 rate reductions failed to increase net national savings because the US remains fully leveraged, borrowing as much as is saved. ([source](https://economics.stackexchange.com/a/330))

### `ECON-025` — cash-abolition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT abolish physical cash to force negative interest rates (e.g., -20%) on electronic bank deposits.
- **WHEN:** Monetary authorities eliminating paper cash to prevent hoarding and trap depositors under punitive negative interest rates or total transaction traceability.
- **WHY:** Physical cash fulfills persistent demands for anonymity, low-friction settlement, and access for unbanked or informal actors; banning cash while taxing deposits drives citizens to invent durable, portable commodity substitute monies (analogous to canned fish, stamps, and cigarettes in US prisons and WWII POW camps).
- **PROOF:** possession of money is forbidden to US convicts. Nevertheless, they have developed internal monetary economies based around canned fish, shelf-stable pastries, as well as cigarettes and stamps. Cigarettes also emerged as money in WWII P.O.W. camps, showing that even the Nazis couldn't keep a monetary economy from forming. ([source](https://economics.stackexchange.com/a/10478))

### `ECON-026` — cash-abolition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt unilateral cash abolition in a country sharing open borders with neighbors that issue physical currency.
- **WHEN:** Open economies (such as Sweden) seeking to eliminate domestic physical banknotes while bordering neighboring states (such as Norway and Finland) that continue circulating physical cash.
- **WHY:** Domestic legal prohibitions cannot extinguish cash demand when physical banknotes from neighboring jurisdictions remain geographically accessible across open borders, causing citizens to substitute foreign physical cash for trapped domestic deposits.
- **PROOF:** Sweden in particular has a significant additional obstacle to keeping currency out of their economy. They share boarders with Norway and Finland, each with their own currency. ([source](https://economics.stackexchange.com/a/10478))

### `ECON-028` — fiscal-monetary-circulation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT collect taxes and hoard the revenue inside the treasury while holding the central bank money supply constant.
- **WHEN:** Any monetary economy where the central bank fixes nominal money supply and the fiscal authority levies transaction or income taxes without spending or transferring the proceeds back into private hands.
- **WHY:** If tax receipts are removed from circulation rather than recycled via public procurement or transfers, each spending round loses a fixed fraction t of circulating liquidity ((1-t)^n decay), progressively draining the economy of exchange media, eliminating public goods, and forcing agents back into barter.
- **PROOF:** Sure if the government would keep all the money they tax, and if money supply would be kept constant by central bank, then at some point all the money would be eventually siphoned out of the economy and government would get 'all the money', while the economy would be in ruin because people would have to revert to barter and there would be no provision of basic public goods such as police etc. ([source](https://economics.stackexchange.com/a/54520))

### `ECON-030` — fixed-supply-currency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT adopt a fixed-supply currency as the primary money in an economy with positive real GDP growth.
- **WHEN:** Growing economies using a strictly capped nominal money supply (such as a fixed-coin cryptocurrency) as the unit of account and medium of exchange.
- **WHY:** Real output growing faster than a fixed nominal money stock produces structural deflation; because money gains purchasing power over time, agents hoard currency rather than spend it, collapsing aggregate demand into recession while preventing downward real-wage adjustment and inflating real debt burdens.
- **PROOF:** unless you expect GDP growth to stop, fixed nominal supply currencies will lead to deflation... In a deflationary environment there is an incentive to put money under your mattress and spend it in a year when it has greater purchasing power. If everbody does this then the lack of demand will lead to a decrease in overall economic activity (i.e. a recession). ([source](https://economics.stackexchange.com/a/168))

### `ECON-034` — inflation-targeting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT target 0% inflation assuming central banks can hold price growth steady without dipping into deflation.
- **WHEN:** Monetary policy regimes setting point inflation targets under imperfect control and stochastic macroeconomic shocks.
- **WHY:** Because monetary authorities cannot pin inflation exactly to a point target, targeting 0% leaves no positive buffer against negative demand or velocity shocks, virtually guaranteeing periodic overshoots into deflation and triggering cash-hoarding recessions.
- **PROOF:** it is very hard to hold inflation constant at some target level so attempting to hit zero inflation will almost certainly result in occasional lapses into deflation, with the attendant negative economic consequences. ([source](https://economics.stackexchange.com/a/168))

### `ECON-037` — monetary-contraction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow a severe contraction in the commercial bank deposit (liability) money supply without expecting relative price distortions to break physical supply chains.
- **WHEN:** Credit-driven production and distribution economies undergoing rapid shrinkage of deposit liabilities (e.g., 20%+ contraction as in the US 1930–1933).
- **WHY:** Rapid deposit-money contraction hits goods and input prices unevenly across sectors, mispricing output relative to logistics inputs; farm-gate food prices can fall below the cost of fuel needed to transport crops to market, halting physical distribution.
- **PROOF:** The accompanying impact on all prices causes massive disruption in the supply chain, because everything in the economy is now completely mis-priced relative to everything else. A 20% reduction in the liability money supply in the US in 1930-33 for example caused the price of food bought from farmers in some parts of the USA to be less than the cost of the fuel required to get [it to market]. ([source](https://economics.stackexchange.com/a/450))

### `ECON-038` — monetary-policy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hold baseline inflation near 0% if recession policy relies on cutting interest rates to discourage cash hoarding.
- **WHEN:** Central bank rate-setting entering a recession where real interest rates must turn negative or fall sharply to stimulate spending.
- **WHY:** Because nominal interest rates face a lower bound near zero, starting from 0% inflation eliminates the central bank's headroom to push real interest rates negative via nominal rate cuts, leaving households and firms unpenalized for hoarding cash during slumps.
- **PROOF:** In recessions, you want to be able to decrease nominal interest rates in order to punish households and firms for 'holding cash' and incentivize them to spend it instead. ([source](https://economics.stackexchange.com/a/5862))

### `ECON-039` — pigovian-taxation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enact visible Pigovian taxes (such as carbon or fuel levies) assuming theoretical zero deadweight loss or promised revenue-neutral rebates will prevent political rejection.
- **WHEN:** Democratic jurisdictions introducing direct carbon or oil taxes intended to internalize externalities alongside promises of revenue-neutral household rebates or offsetting tax cuts.
- **WHY:** Taxpayers experience immediate, salient cost increases on energy and inputs while distrusting government commitments to return the proceeds revenue-neutrally, mobilizing concentrated affected groups and voters into street protests (e.g., French Yellow Jackets, Dutch farmers) or ballot-box rejections.
- **PROOF:** In France you get yellow jacket protests in Netherlands farmers protests, in Washington voters refused carbon taxes in referendum last year... People of any political affiliations generally don’t like taxes when they are taxes on them as well. I suppose many people also are skeptical the government will make it revenue neutral later by lets say sending check to all people so their income stays th[e same]. ([source](https://economics.stackexchange.com/a/33268))

### `ECON-057` — zero_inflation_rate_cut_headroom (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER anchor steady-state inflation near zero if monetary policy relies on nominal rate cuts to fight recessions.
- **WHEN:** In normal economic expansions where central bank nominal policy rates sit around 2-3% or lower prior to a downturn.
- **WHY:** Low baseline inflation compresses equilibrium nominal interest rates toward zero, leaving the central bank with insufficient room to cut nominal rates during a slump to penalize cash holding and incentivize household and firm spending.
- **PROOF:** Paul Krugman's post-2008 monetary policy critique regarding insufficient nominal interest-rate cut headroom under low-inflation targets. ([source](https://economics.stackexchange.com/questions/5861/is-zero-inflation-desirable))

### `ECON-060` — currency_union_internal_devaluation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER absorb sustained capital-inflow-driven wage inflation inside a monetary union without an adjustment mechanism for external competitiveness.
- **WHEN:** When a currency-union member experiences large cross-border capital inflows that push domestic wages and prices above peer countries before a downturn.
- **WHY:** Without a sovereign currency to depreciate automatically as exports fall, inflated labor costs price the economy out of export markets; downward nominal wage rigidity then blocks rapid pay cuts, forcing internal devaluation through prolonged mass unemployment.
- **PROOF:** Spain's Eurozone capital-inflow boom and subsequent ~25% unemployment crisis analyzed in Paul Krugman's 'End This Depression Now!'. ([source](https://economics.stackexchange.com/questions/1808/what-has-caused-the-recent-25-unemployment-rate-in-spain))

### `ECON-061` — fixed_money_supply_deflationary_hoarding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER adopt a strictly fixed nominal supply currency as a national medium of exchange in a growing real economy.
- **WHEN:** When real GDP expands over time against a hard-capped monetary base (such as Bitcoin-style fixed coin schedules).
- **WHY:** Output growth against a fixed money supply forces persistent deflation, incentivizing households to hoard cash under the mattress for higher future purchasing power; synchronized spending deferral collapses aggregate demand into recession while preventing debt erosion and real-wage adjustment.
- **PROOF:** Macroeconomic ramification analysis of fixed-supply cryptocurrencies (Bitcoin) under positive real GDP growth. ([source](https://economics.stackexchange.com/questions/166/from-an-economics-perspective-what-are-the-ramifications-of-a-currency-with-fix))

### `ECON-062` — zero_inflation_stochastic_deflation_lapse (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER target exactly zero percent inflation assuming monetary policy can hold the price level constant without variance.
- **WHEN:** Under real-world central banking where supply, demand, and transmission shocks prevent exact zero-variance inflation control.
- **WHY:** Because inflation cannot be held strictly constant at target, aiming for zero percent almost certainly produces periodic overshoots into deflation, triggering consumer cash hoarding, collapsing aggregate demand, and magnifying downward nominal wage rigidity.
- **PROOF:** Monetary target-variance failure analysis showing zero-inflation regimes lapse into deflationary recessions. ([source](https://economics.stackexchange.com/questions/166/from-an-economics-perspective-what-are-the-ramifications-of-a-currency-with-fix))

### `ECON-064` — minimum_wage_short_run_did_extrapolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate small or null short-run difference-in-differences employment estimates to long-run minimum-wage impacts.
- **WHEN:** When interpreting quasi-experimental minimum-wage studies (e.g., border fast-food DiDs) measured shortly after a statutory wage hike.
- **WHY:** Short-run labor demand elasticities understate long-run responsiveness because firms take years to substitute capital for labor and adjust entry/exit; large minimum-wage increases can therefore cause severe long-term employment losses invisible in short-horizon DiDs.
- **PROOF:** Critique of Card and Krueger (AER 1994, 'Minimum Wages and Employment: A Case Study of the Fast-Food Industry in New Jersey and Pennsylvania') by Isaac Sorkin and Jonathan Meer & Jeremy West ('Effects of the Minimum Wage on Employment Dynamics'). ([source](https://economics.stackexchange.com/questions/47/unemployment-and-the-minimum-wage-what-are-the-main-counter-arguments-to-card))

### `ECON-065` — fiscal_spillover_channels (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat informal cross-border cryptocurrency remittance channels as a major leakage neutralizing direct domestic fiscal stimulus.
- **WHEN:** When modeling international spillovers from sudden direct fiscal transfers (such as US stimulus checks) across high-income economies.
- **WHY:** Transaction-level difference-in-differences identification of cross-border crypto vehicle flows shows only a sharp, temporary outflow spike bounded above at 2.52% of fiscal expenditure, making informal remittance leakage modest.
- **PROOF:** "Fiscal Spillovers through Informal Financial Channels" (2025-08-08) places a 2.52% upper bound on US stimulus check spillovers through bilateral cross-border crypto vehicle outflows. ([source](http://arxiv.org/abs/2508.06662v1))

### `ECON-074` — subnational_fiscal_asymmetry (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume local governments respond symmetrically to positive and negative windfalls from volatile tax bases by smoothing both equally.
- **WHEN:** When modeling subnational fiscal policy reactions to large, rare, volatile revenue shocks (such as immovable property gains taxes).
- **WHY:** Asymmetric fiscal conservatism leads local policymakers to smooth positive revenue windfalls while absorbing negative revenue shocks through expenditure cuts rather than symmetric borrowing or reserve drawdowns.
- **PROOF:** "The fiscal response to revenue shocks" (2021-01-19) uses post-double-selection LASSO on Zurich property gains tax shocks to show positive shocks are smoothed while negative shocks trigger spending cuts. ([source](http://arxiv.org/abs/2101.07661v1))

### `ECON-075` — small_open_economy_multipliers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate North American small-open-economy spending multipliers directly to euro area small open economies without local SVAR-IV identification.
- **WHEN:** When calibrating two-year cumulative government spending multipliers for euro area small open economies or accounting for systematic endogenous fiscal policy.
- **WHY:** Using trading-partner output forecast errors as an external instrument to isolate systematic fiscal policy reveals a two-year cumulative multiplier near 0.5 in euro area small open economies versus roughly 1.0 in Canada, creating twofold stimulus overestimation if ported unadjusted.
- **PROOF:** "Identification of fiscal SVAR-IVs in small open economies" (2024-06-20) estimates baseline two-year cumulative spending multipliers of ~1 for Canada versus ~0.5 for euro area small open economies. ([source](http://arxiv.org/abs/2406.14382v2))

### `ECON-079` — debt_servicing_fiscal_multipliers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on government spending shocks to stimulate output when debt-servicing costs already impose a binding fiscal burden.
- **WHEN:** When evaluating expansionary government spending shocks in a high-debt-service regime where sovereign debt sustainability constrains borrowing.
- **WHY:** To preserve debt sustainability under heavy debt-service burdens, the fiscal authority curtails new debt issuance—muting the short-run spending expansion, inducing long-run spending reversals, and nullifying fiscal stimulus.
- **PROOF:** "The Fiscal Cost of Public Debt and Government Spending Shocks" (2023-09-14) uses U.S. historical data to show heavy debt-service burdens cause restricted debt issuance, muted short-run spending, and long-run spending reversals. ([source](http://arxiv.org/abs/2309.07371v1))

### `ECON-081` — fiscal_transition_dynamics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER schedule or anchor a structural public expenditure reform on immediate net reductions in total government spending during the early transition.
- **WHEN:** When launching administrative restructuring, pension reform, and gradual reallocation toward human capital and productivity-enhancing investment.
- **WHY:** Overlapping institutional systems, labor adjustment frictions, and pension transition liabilities create front-loaded transitional costs that generate a J-shaped expenditure trajectory in which total spending initially rises before converging to a more efficient long-run allocation.
- **PROOF:** Simulations in "Nonlinear Fiscal Transitions and the Dynamics of Public Expenditure Reform" (arXiv:2603.05563v1) for Uruguay's 2026-2030 fiscal period produce a J-shaped expenditure trajectory in which total spending initially increases prior to long-run convergence. ([source](http://arxiv.org/abs/2603.05563v1))

### `ECON-082` — pension_and_administrative_reform (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT book fiscal savings from pension reform or administrative restructuring without explicitly provisioning transitional outlays for overlapping systems and legacy liabilities.
- **WHEN:** When phasing out legacy pension or administrative structures while standing up replacement public expenditure programs over a multi-year budget cycle.
- **WHY:** Running overlapping old and new institutional systems alongside labor adjustment frictions and legacy pension transition liabilities creates concurrent mandatory outlays, driving acute short-to-medium-run fiscal costs before long-run efficiency gains materialize.
- **PROOF:** "Nonlinear Fiscal Transitions and the Dynamics of Public Expenditure Reform" (arXiv:2603.05563v1) identifies overlapping institutional systems, labor adjustment frictions, and pension transition liabilities as the concrete drivers of front-loaded transitional fiscal costs. ([source](http://arxiv.org/abs/2603.05563v1))

### `ECON-083` — public_budget_reallocation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model or mandate uniform adjustment speeds and linear reallocation costs across transfers, the public wage bill, operating expenditures, and public investment.
- **WHEN:** When reallocating public expenditure away from entrenched current spending toward human capital and productivity-enhancing public investment.
- **WHY:** Public spending categories exhibit heterogeneous institutional rigidity and convex adjustment costs, so rapid or uniform cuts to rigid lines like wages and transfers generate disproportionate friction costs rather than one-for-one fiscal space.
- **PROOF:** "Nonlinear Fiscal Transitions and the Dynamics of Public Expenditure Reform" (arXiv:2603.05563v1) explicitly models heterogeneous institutional rigidity and convex adjustment costs across Uruguay's transfers, wage bill, operating outlays, and public investment. ([source](http://arxiv.org/abs/2603.05563v1))

### `ECON-096` — quantitative_easing_transmission (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume central-bank Quantitative Easing buying long-term Treasuries and MBS will immediately spark consumer price inflation.
- **WHEN:** When commercial banks face stricter post-crisis lending regulations or weak borrower demand and park inflows as excess reserves above the ~10% reserve requirement.
- **WHY:** Newly created central-bank reserves remain trapped on commercial bank balance sheets rather than being lent out into the real economy, preventing broad money velocity and consumer prices from rising despite monetary-base expansion.
- **PROOF:** CrashCourse Economics #10 (Jacob Clifford & Adriene Hill) explaining why post-2008 QE buying MBS and Treasuries failed to produce immediate inflation because banks hoarded excess reserves instead of lending the 90% share. ([source](https://www.youtube.com/watch?v=1dq7mMort9o))

### `ECON-098` — fed_rate_transmission_mechanics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model the Federal Reserve as directly setting commercial retail interest rates on mortgages, auto loans, or business credit.
- **WHEN:** When forecasting how FOMC policy decisions transmit into consumer loan pricing and corporate borrowing costs.
- **WHY:** The Fed can only influence bank lending capacity indirectly via reserve requirements, the discount rate, and Open Market Operations; when banks refuse to lend or hoard reserves, retail loan rates decouple from policy intentions.
- **PROOF:** CrashCourse Economics #10 (Jacob Clifford) noting the Fed has no legal power to dictate what interest rate commercial banks charge borrowers and can only shift rates indirectly by altering bank liquidity and the money supply. ([source](https://www.youtube.com/watch?v=1dq7mMort9o))

### `ECON-100` — fed_put_equity_drawdown_threshold (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect the Federal Reserve to keep hiking until inflation hits 2% if the S&P 500 or Nasdaq falls another 20% from current levels.
- **WHEN:** When projecting the terminal point of an inflation-fighting tightening cycle after earlier sector volatility has failed to halt rate hikes.
- **WHY:** Because the Fed treats broad financial stability as an implicit mandate alongside inflation, a 20% equity drawdown threatens to pull financial institutions down with it, prompting an abrupt pivot from rate hikes to liquidity injections and rate cuts.
- **PROOF:** Komal Sri-Kumar on David Lin warning that already-absorbed volatility does not count toward a Fed pivot and that a fresh 20% drop in the Nasdaq or broader S&P 500 triggers liquidity operations and rate cuts before 2% inflation is reached. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-101` — banking_crisis_qt_pivot (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume Quantitative Tightening will continue uninterrupted merely because broad stock indices have not dropped 20% if a mid-sized bank fails.
- **WHEN:** When tight monetary policy exposes balance-sheet concentration or unrealized credit losses at regional or medium-sized banks.
- **WHY:** Even a single prominent mid-sized bank failure triggers systemic fear of contagion to peer institutions, compelling the Fed to abandon QT, restart QE liquidity operations, and cut rates even if equity benchmarks have not suffered a 20% crash.
- **PROOF:** Komal Sri-Kumar and David Lin citing the 2023 Silicon Valley Bank collapse forcing an abrupt Fed switch from QT to QE, alongside seven recent bank failures including asset-concentrated United Fidelity. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-102` — corporate_private_credit_stress (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat positive headline GDP growth as proof of corporate credit safety when low-rated spreads jump >2.5 percentage points and private credit funds gate redemptions.
- **WHEN:** When headline GDP is still expanding while hiring stalls and central banks globally continue raising interest rates.
- **WHY:** Higher-for-longer rates break leveraged corporate borrowers, private credit vehicles, and credit-exposed insurers before headline growth turns negative, locking investors behind redemption gates and creating acute credit contagion.
- **PROOF:** David Lin and Komal Sri-Kumar highlighting lowest-rated corporate bond spreads widening by >2.5 percentage points since September, Blackstone's flagship private credit fund gating 9% redemption requests to 5% payouts, and life insurer stock collapses. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-103` — tariff_inflation_passthrough_lag (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER conclude that new tariffs are non-inflationary just because consumer price indices show minimal impact within 3 to 6 months.
- **WHEN:** When governments impose or accelerate tariffs on foreign imports while central banks debate whether inflation pressures have peaked.
- **WHY:** Importers, distributors, and manufacturers absorb or stagger cost increases across inventory cycles, causing final consumer price hikes to materialize 12 to 24 months later and prolonging inflation long after initial policy announcements.
- **PROOF:** Komal Sri-Kumar on David Lin explaining that when tariffs are imposed or accelerated, consumer price pass-through does not occur in 3 or 6 months but instead spreads out over 12 to 24 months. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-104` — core_vs_headline_spillover (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dismiss elevated headline inflation (such as 3.7% vs 2.9% core) on the assumption that Core PCE is permanently insulated from energy and food shocks.
- **WHEN:** When energy and food prices remain elevated and policymakers justify patience by citing lower Core PCE figures that strip out food and energy.
- **WHY:** Energy costs bleed into transportation, production, and service pricing across non-oil and non-food categories over time, pulling Core inflation higher with a lag and making the core-versus-headline distinction artificial in sustained inflation regimes.
- **PROOF:** Komal Sri-Kumar on David Lin noting that with headline inflation at 3.7% and core at 2.9%, core tracks headline upward with a lag as elevated energy costs spill into non-oil and non-food sectors. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-108` — monetary_policy_transmission_lag (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER judge a tightening cycle as ineffective or keep hiking based solely on immediate CPI prints without accounting for the up-to-two-year policy transmission lag.
- **WHEN:** When a central bank is raising policy rates to bring elevated inflation back down toward a 2% target.
- **WHY:** Rate hikes take up to two years to fully propagate through borrowing costs, investment, employment, and retail prices; continuing to hike aggressively until current inflation prints drop causes policymakers to overshoot and crash the economy into recession.
- **PROOF:** The Economist ("How does raising interest rates control inflation?"), explaining that interest rate changes act like a delayed brake pedal taking up to two years to show full results and that even accurate forecasts can still cause an economic crash. ([source](https://www.youtube.com/watch?v=R8VBRCs2jTU))

### `ECON-109` — disinflation_recession_threshold (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a central bank can bring inflation down from above 5% back to a 2% target through rate hikes without causing a recession.
- **WHEN:** When headline inflation has exceeded 5% and monetary authorities attempt disinflation using interest rate hikes.
- **WHY:** Breaking entrenched inflation above 5% requires pushing borrowing costs high enough to sharply depress investment, job creation, and household demand—historically forcing severe downturns such as the 1981 slump when US rates hit 19%.
- **PROOF:** The Economist ("How does raising interest rates control inflation?"), citing the Fed's 1981 rate peak of 19% and noting that in over 70 years the United States has never reduced inflation from above 5% without triggering a recession. ([source](https://www.youtube.com/watch?v=R8VBRCs2jTU))

### `ECON-111` — variable_rate_mortgage_shock (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT calibrate rate-hike pacing using fixed-rate housing assumptions in economies dominated by variable-rate mortgages linked to the policy rate.
- **WHEN:** When tightening monetary policy in countries like Finland or Australia where most household mortgages float with the central bank rate.
- **WHY:** Unlike fixed-rate borrowers who remain insulated, variable-rate mortgage holders lose disposable income almost immediately after each hike, which abruptly compresses non-housing spending, depresses home prices, and creates a negative wealth effect.
- **PROOF:** The Economist ("How does raising interest rates control inflation?"), contrasting Finland and Australia where widespread variable-rate mortgages pass central bank hikes into household cash flow almost immediately. ([source](https://www.youtube.com/watch?v=R8VBRCs2jTU))

### `ECON-112` — excess_reserve_rate_floor (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect commercial banks to keep lending at prior rates once the central bank raises the interest rate paid on excess reserves.
- **WHEN:** When a central bank raises its policy rate on excess commercial bank reserves to tighten financial conditions.
- **WHY:** Because commercial banks earn a higher risk-free return simply leaving excess reserves parked at the central bank, lending to households and businesses becomes unattractive unless banks raise commercial loan rates to compensate, spreading tighter credit economy-wide.
- **PROOF:** The Economist ("How does raising interest rates control inflation?"), explaining how commercial banks deposit excess reserves at the central bank and reprice commercial loans upward whenever risk-free reserve returns rise. ([source](https://www.youtube.com/watch?v=R8VBRCs2jTU))

### `ECON-116` — fx_denominated_private_debt_boom (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow domestic private-sector borrowers to fund speculative local booms—especially in unproductive real estate—using near-zero foreign-currency debt.
- **WHEN:** When domestic growth is rapid and local borrowing rates sit far above near-zero interest rates in major reserve currencies like USD or EUR.
- **WHY:** Repaying foreign-denominated loans forces continuous selling of domestic currency for hard currency while foreign investors transact in their own currency to dodge FX risk, leaving persistent one-way sell pressure on the local currency without productive export revenue to service the debt.
- **PROOF:** Economics Explained ("How Has Turkey Been Going?"), showing how Turkish investors borrowed near-0% EUR and USD debt post-GFC to speculate in domestic real estate, saddling the private sector with FX-denominated liabilities. ([source](https://www.youtube.com/watch?v=aEirB081k1A))

### `ECON-117` — fx_debt_interest_rate_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on modest domestic rate hikes alone to stabilize a currency once private debt is largely foreign-denominated and FX depreciation exceeds the rate spread.
- **WHEN:** When domestic interest rates are nominally higher than Western rates but local currency depreciation produces negative FX-adjusted real returns.
- **WHY:** Holders still lose purchasing power relative to hard currencies and keep selling the local currency, while pushing domestic loan rates even higher widens the cost gap against foreign loans and incentivizes businesses to take on even more FX-denominated debt.
- **PROOF:** Economics Explained ("How Has Turkey Been Going?"), explaining why Turkey's central bank could not hike fast enough when lira devaluation wiped out nominal yield spreads and higher local rates drove borrowers into more foreign debt. ([source](https://www.youtube.com/watch?v=aEirB081k1A))

### `ECON-126` — ccp_recovery_netting_sets (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER embed discretionary forced allocation, compulsory invoicing back, or non-voluntary partial tear-up into a CCP's routine member-default recovery waterfall
- **WHEN:** Structuring CCP end-of-waterfall recovery rulebooks for prudentially regulated bank clearing members
- **WHY:** Regulatory capital netting requires both a legal close-out netting opinion upon CCP insolvency AND factual certainty that today's outstanding trade set will be the exact population entering close-out netting. Unilateral CCP powers to extinguish or reassign subsets of trades during member defaults invalidate that factual premise—forcing regulated banks to gross up CCP exposures and breach single-counterparty credit limits.
- **PROOF:** ISDA (CCP Loss Allocation at the End of the Waterfall, Aug 2013, Sec. III.B, pp. 12–14) establishes that forced allocation, invoicing back, and non-voluntary partial tear-up prevent bank clearing members from certifying that current cleared trades match the insolvency close-out set, breaking Basel netting-set eligibility and requiring gross-exposure RWA treatment unless restricted to full product-line tear-up at 100% VMGH exhaustion. ([source](https://www.isda.org/a/jTDDE/ccp-loss-allocation-waterfall-0807.pdf))

### `ECON-148` — distributional_regulatory_incidence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attach blanket driving-ban exemptions to newer vehicle model years without modeling how capital access lets high-income drivers drive more while low-income drivers absorb immobile losses
- **WHEN:** When environmental rationing grants compliance exemptions solely to newer or higher-priced equipment tiers
- **WHY:** Affluent households purchase exempt newer cars or multi-car pairs and drive more frequently, while lower-income commuters—who drive older cars fewer miles—cannot afford replacement capital and absorb disproportionate mobility, fine, and bribe burdens.
- **PROOF:** Case-study evaluation of Mexico City's 'Hoy No Circula' new-car exemptions (UTA Open Educational Resource Green Transport Ch. 5; Davis 2017 PMC5289101) documented that exempting newer fuel-efficient models enabled wealthier residents to replace vehicles and drive more often while disproportionately burdening low-income owners of older vehicles. ([source](https://uta.pressbooks.pub/oertgreentransport/chapter/chapter-5-case-study-iii-car-bans-in-mexico-city/))

### `ECON-157` — currency_peg_defense (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a multilateral currency grid as stable when the anchor central bank tightens for domestic inflation shocks and political referendums threaten monetary union
- **WHEN:** When an anchor currency appreciates sharply against the USD due to asymmetric domestic policy while neighboring pegs begin devaluing ahead of treaty or election risk
- **WHY:** Satellite pegs import the anchor's tight monetary stance and external overvaluation simultaneously, triggering sequential speculative contagion across every member lacking domestic political tolerance for higher unemployment.
- **PROOF:** RiskHub analysis of 1992 ERM crisis: Bundesbank post-reunification tightening drove USD to an all-time low of DM 1.3860 (Sept 2, 1992), dragging sterling to $2.0090 despite UK recession; after Denmark rejected Maastricht (June 2), Finland broke its ECU peg (Sept 8), Sweden hit 75% marginal rates (Sept 9), and Italy devalued 7% (Sept 12–13) ahead of France's Sept 20 vote, sterling broke on Sept 16 after >$160B in European official DM sales. ([source](https://riskhub.org/blogs/the-1992-black-wednesday-currency-crisis))

### `ECON-165` — p2e_dual_tokenomics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER zero out base reward emissions for low-MMR or entry-tier participants via sudden patch cutoffs in a capital-gated play-to-earn economy.
- **WHEN:** When high onboarding costs (~40% of a target region's monthly salary) force low-capital entrants to rely on entry-tier rewards to cover daily wages or sponsor splits.
- **WHY:** Because all players start at 1200 MMR and entry-tier rosters lose to veteran teams, stripping all rewards below 800 MMR traps bottom-bracket players in zero-yield labor and pushes active scholars below local minimum wages, triggering sudden sentiment collapse and churn.
- **PROOF:** Sky Mavis Axie Infinity (Aug 10 & Oct 29, 2021, Naavik report): Season 18 halved Daily Quest (50->25 SLP) and PvE Adventure (100->50 SLP) caps, and Patch 1.1.1 (Oct 29, 2021) stripped all SLP from accounts below 800 MMR (from 1200 start), pushing low-MMR 20-Energy scholars below the $7.03/day Philippine minimum wage. ([source](https://www.deconstructoroffun.com/blog/axie-infinity-deconstruction))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `ECON-107` — fomc_political_timing_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT price Federal Reserve rate decisions scheduled days before national elections or under intense presidential pressure as purely apolitical.
- **WHEN:** When an FOMC meeting occurs immediately before midterm or national elections (e.g., five days prior) or amid active executive branch attacks on rate hikes.
- **WHY:** Central bankers frequently delay warranted tightening into high inflation to avoid triggering election-week or presidential backlash, creating avoidable policy lags and forcing politically fraught catch-up hikes at subsequent meetings.
- **PROOF:** Komal Sri-Kumar on David Lin citing the Fed skipping an October hike five days before the midterm elections under Chair Kevin Warsh despite raging inflation, delaying until December and facing political uncertainty over consecutive January hikes. ([source](https://www.youtube.com/watch?v=EIdMkbemupQ))

### `ECON-110` — inflation_expectations_wage_spiral (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER conduct stop-start "seesaw" rate cuts before inflation expectations are anchored to the central bank's 2% target.
- **WHEN:** When sustained price increases are eroding real wages and households and businesses doubt the central bank's resolve.
- **WHY:** If workers and firms expect inflation to stay elevated, employees demand higher wages to offset lost purchasing power, raising business costs and forcing further price hikes in a self-reinforcing wage-price spiral that requires harsher future hikes.
- **PROOF:** The Economist ("How does raising interest rates control inflation?"), detailing how unanchored inflation drives workers to demand higher wages and why central bankers prioritize credible commitment to 2% to avoid seesaw rate cycles. ([source](https://www.youtube.com/watch?v=R8VBRCs2jTU))

### `ECON-118` — post_hyperinflation_currency_credibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume late rate hikes or cosmetic currency redenomination will restore domestic currency usage after a population has endured two failed currencies.
- **WHEN:** When monetary authorities belatedly raise rates or drop zeros off a currency after decades of severe purchasing-power destruction (e.g., 96% loss vs. USD).
- **WHY:** Redenomination changes nothing in real economic terms if monetary discipline breaks again; once a population has lived through two hyperinflationary or collapsed currencies, citizens and businesses anchor in foreign currencies and ignore belated domestic rate hikes.
- **PROOF:** Economics Explained ("How Has Turkey Been Going?"), noting Turkey's 2005 1,000,000:1 currency replacement, subsequent 96% drop against USD, and continued public reliance on foreign currencies despite recent rate hikes. ([source](https://www.youtube.com/watch?v=aEirB081k1A))
