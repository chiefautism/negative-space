# Real Estate & Construction (`235` walls · `41` code-provable [17.4%] · `194` informal-only · `41` Diamond S3)

> Structural collapses, defective materials, liens, zoning & leveraged busts  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (158)

### `REAL-233` — cantilever_retaining_wall_design (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT extend the main footing of a cantilever retaining wall outward away from the slope like a crane outrigger instead of extending it inward beneath the retained backfill.
- **WHEN:** Designing or pouring the horizontal base footing of a cantilever retaining wall resisting sideways lateral earth pressure.
- **WHY:** Extending the footing inward lets the weight of the retained soil sit directly on top of the footing as a stabilizing counterweight lever; omitting that inward heel sacrifices the backfill's dead weight against overturning.
- **PROOF:** Grady Hillhouse (Practical Engineering) garage dowel-model demonstration in "Why Retaining Walls Collapse" on gravity and cantilever retaining wall mechanics. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-278` — suspension_bridge_deck_stiffening (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER substitute narrow solid plate girders for open stiffening trusses on a long-span suspension bridge just to reduce construction cost or create a slender ribbon profile.
- **WHEN:** Value-engineering the deck stiffening system of a flexible, long-span suspension bridge across a wind-exposed crossing.
- **WHY:** Removing the open truss cuts torsional stiffness while solid vertical side plates block airflow, generating asymmetric low-pressure vortices whenever the deck twists that amplify oscillations until the suspension cables fail.
- **PROOF:** Practical Engineering ('Why the Tacoma Narrows Bridge Collapsed', parts 1 & 2) documents how financing constraints led designers to swap open trusses for two narrow plate girders on the 1940 Tacoma Narrows Bridge, triggering fatal torsional flutter four months after opening. ([source](https://www.youtube.com/watch?v=mXTSnZgrfxM))

### `REAL-279` — aeroelastic_flutter_vs_resonance (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT verify long-span bridge wind safety solely against periodic vortex-shedding resonance while overlooking self-induced aeroelastic torsional flutter.
- **WHEN:** Analyzing aerodynamic stability of lightweight, slender suspension bridges exposed to steady crosswinds.
- **WHY:** Unlike external vortex-shedding resonance, aeroelastic flutter is self-induced by an aerodynamically unstable deck cross-section: every slight twist shifts low-pressure vortices to drive an even larger opposite twist until structural failure occurs.
- **PROOF:** Practical Engineering ('Why the Tacoma Narrows Bridge Collapsed', part 2) shows that although Tacoma Narrows first exhibited vertical vortex-shedding undulations, its collapse 45 minutes later was driven by self-induced torsional aeroelastic flutter that overstressed the cables. ([source](https://www.youtube.com/watch?v=mXTSnZgrfxM))

### `REAL-361` — cre_clo_first_loss_and_oc_tests (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT rely on uninterrupted interest distributions from a CRE CLO issuer holding the bottom 15%-20% first-loss slice once pool defaults trigger overcollateralization tests.
- **WHEN:** When investing in non-bank mortgage REITs or debt funds that retain the subordinate 15%–20% first-loss tranche in their own CLO securitization trusts.
- **WHY:** The issuer absorbs initial credit shocks before senior bondholders, and rising defaults trigger internal overcollateralization tests inside the CLO trust that mechanically redirect interest cash flows away from the issuer, starving the parent lender's cash earnings.
- **PROOF:** The REIT Files ('Why Apartment Syndications Trigger Surprise LP Capital Calls') explanation of CLO trust mechanics showing issuers holding the 15%–20% first-loss slice lose interest cash flow when overcollateralization tests trip. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-365` — ibuying_adverse_selection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume symmetric Automated Valuation Model (AVM) pricing errors average to zero across an iBuyer purchase portfolio
- **WHEN:** Operating an algorithmic instant-cash-offer residential purchasing platform (iBuyer) competing against open-market MLS listings
- **WHY:** Homeowners hold an asymmetric free option plus private defect knowledge: they reject undervalued AVM bids to list on the MLS, while disproportionately accepting overvalued bids and offloading homes with uncaptured flaws, skewing acquired inventory toward overpriced lemons.
- **PROOF:** Zillow Offers suffered systematic AVM over-acquisition and adverse selection before absorbing $1B+ in cumulative losses and shutting down in late 2021. ([source](https://www.mikedp.com/articles/2021/11/3/zillow-exits-ibuying-five-key-takeaways))

### `REAL-420` — geotechnical_foundations (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER terminate friction piles in a dense sand stratum overlying thick compressible marine clay without modeling long-term effective-stress consolidation of the deeper clay layer
- **WHEN:** When designing a high-rise or heavy mat foundation (>200,000 kips) over stratified bay deposits where competent bearing rock lies below deep compressible clays
- **WHY:** Friction piles transfer the building dead load into the intermediate sand layer, which distributes elevated effective vertical stress across and beyond the footprint into the underlying overconsolidated clay, driving years-long slow pore-water drainage and uneven consolidation tilt.
- **PROOF:** Millennium Tower (San Francisco, completed 2009): 58-story, 605-ft concrete tower supported by ~950 precast friction piles (~80 ft long) driven into Marine Sands (40-90 ft) above Old Bay Clay (90-220 ft) instead of bedrock (>200 ft) settled ~17 inches vertically by July 2017 vs. 6 inches total expected (1 inch by completion plus 5 inches long-term), per the July 28, 2017 City & County of San Francisco Structural Safety Review Report. ([source](https://media.api.sf.gov/documents/MillenniumTowerSafetyReviewReport_EyBYQaD.pdf))

### `REAL-009` — electrical_diagnostics (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT declare a residential 120/240V split-phase electrical service healthy based on near-120V leg-to-neutral readings without first switching off all 240V and multi-wire branch circuit (MWBC) breakers and measuring leg-to-leg voltage.
- **WHEN:** Troubleshooting intermittent half-house power loss or flickering lights in a North American 120/240V split-phase residential electrical panel.
- **WHY:** When one incoming hot pole breaks upstream, any active 240V resistive load (such as an electric water heater) bridges the live leg to the dead leg in series; with modest 120V loads, the dead leg still measures near 120V to neutral, masking the open pole while the voltage across the two hot legs collapses far below 240V.
- **PROOF:** Answer explains that when a 240V water heater cycles on during an open incoming hot pole, technicians read 122V and 115V leg-to-neutral and declare everything normal because they failed to shut off 240V/MWBC breakers and measure across the two hot legs (which would read ~7V instead of 240V). ([source](https://diy.stackexchange.com/a/184022))

### `REAL-028` — structural_framing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT substitute standard screws for nails when attaching structural joists or other shear-loaded framing connections, even if the screws are at least as thick and long as the specified nails.
- **WHEN:** Framing structural connections such as attaching joists to deck framing (as opposed to fastening surface decking boards against uplift).
- **WHY:** Hardened screws possess high tensile pull-out strength but are brittle under lateral/vertical shear stress and will snap, whereas ductile nails absorb shear forces without brittle fracture.
- **PROOF:** Answer specifies that while screws have superior tensile strength for holding down decking, attaching joists requires nails because "screws are brittle and will fail when subjected to the forces of a shear loaded application." ([source](https://diy.stackexchange.com/a/929))

### `REAL-169` — vertical_lifeline_fall_clearance (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a vertical lifeline arrest system on low-elevation roofs without verifying total deployment, slack, and elongation distance is less than eave height.
- **WHEN:** When moving lumber or heavy materials near the peak or eaves of low-height commercial roofs (e.g., 14-ft eave height) using vertical lifelines.
- **WHY:** On a 14-ft roof, excess lifeline slack, rope stretch, deceleration-pack deployment, and harness D-ring shift can exceed the total vertical drop distance, causing the worker to hit the ground before the lifeline locks and arrests the fall.
- **PROOF:** OSHA ConstructCIE #106532.015: reroofing worker moving forklift-delivered lumber lost grip, slipped down a one-story commercial roof, and fell 14 feet to the ground despite wearing a harness connected to a vertical lifeline that failed to arrest the fall. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-311` — tower_crane_wind_weathervaning (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave a tower crane locked or unable to weathervane freely into the wind when storms approach.
- **WHEN:** When securing an idle tower crane before severe thunderstorms or high-wind events.
- **WHY:** Tower cranes are engineered to withstand high design wind speeds only when free to weathervane with the wind; locking or failing to release slew brakes exposes the boom broadside to storm gusts—as in the 2019 Dallas collapse where a non-weathervaning crane fell while an adjacent weathervaning crane survived.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) analyzing the 2019 Dallas thunderstorm collapse where two cranes pointed differently and only the non-weathervaning crane failed, killing one. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-340` — cre_rate_cap_escrow_management (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite a 2-to-3-year floating-rate bridge loan without modeling quarterly rate-cap escrow recalculations and full cap-replacement cash drains at expiration.
- **WHEN:** Managing or modeling floating-rate CRE bridge loans with mandatory third-party interest rate caps and lender-controlled reserve escrows.
- **WHY:** Pre-funded interest reserves mask early occupancy lag while servicers automatically sweep operating cash for rising replacement cap escrows every quarter, creating an acute liquidity crunch right before the initial balloon term matures.
- **PROOF:** The REIT Files documents how 2022 bridge borrowers who bought 2-to-3-year rate caps upfront saw loan servicers recalculate future cap pricing quarterly and automatically debit fresh escrow charges, draining deal cash just as pre-funded interest reserves ran dry in 2024–2025. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-357` — texas_nonjudicial_foreclosure_recovery (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a distressed syndication in a fast non-judicial foreclosure jurisdiction like Texas has long workout runway or that subordinated LP equity will recover residual value at auction.
- **WHEN:** When a borrower defaults on senior bridge debt secured by multifamily collateral in states with rapid statutory foreclosure timelines (e.g., Texas first-Tuesday-of-the-month courthouse auctions).
- **WHY:** Lenders can issue foreclosure notices in mid-March and auction the properties on the courthouse steps by the first Tuesday of April—roughly three weeks later—and because equity stands strictly behind senior debt, even a 10% to 14% lender haircut ($196M–$204M recovered on $229M owed) guarantees LP equity receives zero.
- **PROOF:** Cashflow Anatomy ('How One Man Lost 3,200 Apartments in a Single Morning') timeline of Arbor Realty Trust's March 13, 2023 foreclosure notices and April 4, 2023 Houston courthouse auction recovering ~$200M of $229M. ([source](https://www.youtube.com/watch?v=yRr9z1RVWr0))

### `REAL-372` — trust_fund_commingling_felony (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER commingle progress-payment draws from one construction project to fund payroll or vendor payables on another project in trust-fund statute states
- **WHEN:** Managing multi-project construction cash flow through a centralized treasury account in statutory trust-fund jurisdictions
- **WHY:** Routine corporate cash-pooling ('robbing Peter to pay Paul' across jobs) violates statutory fiduciary trusts attached to each project's draw, piercing the corporate veil to impose personal, bankruptcy-non-dischargeable liability and felony charges on officers who signed the checks.
- **PROOF:** Under Texas Property Code Chapter 162, misapplying $500+ of project trust funds with intent to defraud is a third-degree felony with personal officer liability; under NY Lien Law Article 3-A, diverting project draws is prosecutable as larceny with civil liability requiring zero fraudulent intent. ([source](https://www.redlineconstructionsolutions.com/insights/construction-trust-fund-statutes-personal-liability))

### `REAL-377` — cmbs_bad_boy_carveouts (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign a non-recourse CMBS loan agreement that embeds a "maintain solvency" or "pay debts as they come due" covenant inside the Single Purpose Entity (SPE) separateness representations without expressly excluding market-driven cash-flow insolvency.
- **WHEN:** Structuring CMBS or portfolio mortgage debt through a bankruptcy-remote SPE backed by a sponsor non-recourse carve-out guaranty.
- **WHY:** When property NOI collapses in a downturn and the SPE cannot pay debts as they come due, lenders in states without anti-Cherryland statutes can characterize ordinary operating insolvency as an SPE separateness breach, flipping non-recourse debt into full personal recourse against the sponsor.
- **PROOF:** In Wells Fargo Bank, N.A. v. Cherryland Mall Limited Partnership (remanded 300 Mich. App. 361, 2013), an $8.7 million CMBS mall loan defaulted leaving a ~$2.1 million deficiency; the court initially held guarantor David Schostak personally liable because insolvency breached the SPE covenant, prompting Michigan's retroactive Nonrecourse Mortgage Loan Act (2012 PA 67) to nullify the judgment. ([source](https://law.justia.com/cases/michigan/court-of-appeals/2013/300-mich-app-361.html))

### `REAL-378` — foreclosure_guaranty_enforcement (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on New York's RPAPL § 1301 "one action rule" during a stayed mortgage foreclosure to shield a bad-boy carve-out guarantor from an immediate concurrent personal money judgment.
- **WHEN:** Defaulting on a New York commercial mortgage and using a last-minute borrower bankruptcy petition to stay a scheduled foreclosure auction.
- **WHY:** While RPAPL § 1301 bars a lender from simultaneously foreclosing and suing the borrower on the note without leave of court, New York courts treat a bad-boy guarantor as a separate obligor, enabling instant personal collection while the asset foreclosure is stayed.
- **PROOF:** In 172 Madison (NY) LLC v. NMP-Group LLC (N.Y. Sup. Ct. 2013), the borrower on a $29 million non-recourse Manhattan loan filed Chapter 11 one hour before the foreclosure sale, and the court allowed the lender to pursue an immediate money judgment against the guarantor notwithstanding RPAPL § 1301. ([source](https://www.alston.com/-/media/files/insights/publications/2013/10/ifinance-advisoryi-bad-boy-guaranties-and-bankrupt/files/click-to-view-finance-advisory-pdf/fileattachment/13778madison172.pdf))

### `REAL-383` — cmbs_ara_aser_mechanics (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an Appraisal Reduction Amount (ARA) in a CMBS trust as mere paper accounting without modeling the immediate Appraisal Subordination Entitlement Reduction (ASER) P&I advance cutoff.
- **WHEN:** Underwriting subordinate CMBS tranches or negotiating special-servicing workouts once a loan passes 60+ days delinquency or triggers a Control Appraisal Event.
- **WHY:** Once an ARA exceeds 90% appraisal thresholds, the ASER mechanism immediately halts servicer P&I advances and shifts controlling-class voting power away from junior B-piece holders, cutting off cash flow and stripping negotiation leverage simultaneously.
- **PROOF:** Academy Securities' CMBS PSA analysis details that an ARA equals loan balance plus advances and expenses minus 90% of updated appraised value, triggering an ASER that prohibits the Master Servicer from advancing P&I to the extent of the reduction, causing immediate interest shortfalls to subordinate bondholders. ([source](https://academysecurities.com/wp-content/uploads/CMBS_Credit_Focus_Negative_ASER.pdf))

### `REAL-387` — retail_lease_drafting (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume courts will strike down a retail tenant's 50%+ co-tenancy rent cut as an illegal "liquidated damages penalty" when the lease frames the reduction as conditional "alternative performance" rent.
- **WHEN:** Drafting or litigating shopping-center co-tenancy rent-reduction clauses conditioned on anchor operations or occupancy thresholds.
- **WHY:** Avoiding words like "breach" or "default" and framing reduced rent as an "if X, then Y" pricing tier shields the tenant's rent cut from penalty invalidation, locking the landlord into permanently depressed cash flow until co-tenancy is cured.
- **PROOF:** In JJD-HOV Elk Grove, LLC v. Jo-Ann Stores, LLC, 80 Cal. App. 5th 409 (2022), the California Court of Appeal broke from Grand Prospect Partners v. Ross Dress for Less, 232 Cal. App. 4th 1332 (2015), enforcing conditional lower co-tenancy rent ("if 3 anchors or 60% occupied, Fixed Minimum Rent; if not, Alternative Rent") as valid alternative performance rather than a penalty. ([source](https://www.crowell.com/en/insights/client-alerts/california-contract-law-update-conditional-payment-clauses))

### `REAL-395` — childcare_building_codes (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT sign a commercial lease for infant or young-toddler care in an unsprinklered or upper-floor retail shell assuming Group E educational code applies
- **WHEN:** Selecting commercial real estate or budgeting tenant improvements for a childcare facility serving infants and toddlers
- **WHY:** Serving more than five children under 2.5 years old reclassifies a daycare from Group E to Institutional Group I-4 under IBC Section 903.2.6, triggering mandatory full automatic fire sprinkler retrofits unless every care room sits strictly on the level of exit discharge and features its own direct exterior exit door.
- **PROOF:** International Building Code (IBC) Section 903.2.6 mandates automatic fire sprinkler systems throughout Group I-4 day care facilities (required when serving more than 5 children <= 2.5 years old) unless every care room is at the level of exit discharge with a direct exterior exit door. ([source](https://codes.iccsafe.org/s/IFC2021P2/chapter-9-fire-protection-and-life-safety-systems/IFC2021P2-Pt03-Ch09-Sec903.2.6))

### `REAL-397` — homestead_mechanic_lien_forfeiture (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT start labor or materials on a homestead repair before securing a written contract signed by both spouses and complying with waiting-period rules
- **WHEN:** Closing residential roof replacements or major HVAC retrofits on owner-occupied homesteads where mechanic's lien security backs non-payment collection
- **WHY:** Under Texas Property Code § 53.254 and Texas Constitution Art. XVI § 50, getting only one spouse's signature on a tablet in the kitchen—or executing the contract after emergency tarping or work begins—renders any subsequent mechanic's lien legally unenforceable. Homeowners can invoke Property Code § 53.160 for expedited summary removal, stripping the contractor of collateral and leaving only unsecured breach-of-contract claims.
- **PROOF:** Texas Property Code § 53.254 and § 41.007 void homestead mechanic's liens absent a prior written contract signed by both spouses, a 5-day credit waiting period, a 3-day rescission right, and execution at a lender, attorney, or title office; § 53.160 allows summary expungement. ([source](https://txlien.com/2025/11/19/texas-homestead-lien-requirements-for-contractors/))

### `REAL-400` — pace_super_priority_lien_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pitch PACE energy-efficiency financing as non-intrusive to home sales or refinancing when it records a super-priority property tax lien
- **WHEN:** Offering Property Assessed Clean Energy (PACE) financing for residential HVAC, roofing, or solar retrofits through door-to-door sales teams
- **WHY:** Because PACE assessments attach as super-priority property tax liens taking precedence over existing mortgages, telling homeowners the financing will not impede a future sale or refinance invites joint FTC and State AG enforcement, mandatory restitution funds, and lender-network deplatforming.
- **PROOF:** The FTC and California AG reached a $3M consumer relief settlement with Ygrene Energy Fund over door-to-door contractors misrepresenting PACE financing that recorded first-priority tax liens ahead of mortgages and blocked sales or refinances. ([source](https://www.ftc.gov/news-events/news/press-releases/2025/07/ftc-sends-more-29-million-consumers-harmed-home-improvement-financing-firm))

### `REAL-402` — public_finance_risk_guarantees (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER issue an unconditional 100% sovereign debt guarantee on a public infrastructure project without embedding bank-grade technical draw-stop covenants.
- **WHEN:** When municipal, state, or national sponsors guarantee commercial or development-bank loans to lower borrowing costs on complex capital works.
- **WHY:** Full sovereign guarantees render loans risk-free and exempt from bank equity capital rules, removing lenders' economic incentive to deploy independent technical advisors, freeze designs, or halt drawdowns—while replacement accounting audits merely relay management's own figures.
- **PROOF:** Berlin Brandenburg Airport (BER) audit findings (Hertie School WP, 2014, citing Bundesrechnungshof Sept 2011 & Landesrechnungshof Brandenburg 2011): on 24 June 2009 shareholders guaranteed 100% of €2.4B debt (including €1.0B EIB), waiving rights to contest; both audit courts ruled PwC's replacement guarantor controlling failed to replicate commercial bank risk scrutiny. ([source](https://www.hertie-school.org/fileadmin/2_Research/2_Research_directory/Research_projects/Large_infrastructure_projects_in_Germany_Between_ambition_and_realities/3_WP_BER_Flughafen_Berlin_Brandenburg.pdf))

### `REAL-404` — crisis_leadership_transition (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER terminate the incumbent general planner or lead systems integrator mid-crisis before a qualified successor has shadowed and absorbed active interface baselines.
- **WHEN:** When political or board pressure demands firing the lead design/supervision firm immediately after a major pre-opening inspection failure.
- **WHY:** Decapitating the technical integrator before extracting undocumented cross-vendor interfaces turns complex incomplete installations into unmapped forensic puzzles, halting site work for months and adding years of room-by-room reverse engineering.
- **PROOF:** Berlin Brandenburg Airport (BER) internal status report (Hertie School WP, 2014, citing COO Horst Amann 4 Jan 2013 report): firing general planner pg bbi and Technical MD Körtgen on 17 May 2012 without an operational replacement "destroyed the core of the project" and caused a several-month construction stop, requiring years under Siemens veteran Jörg Marks to restore 3,600 km of cable channels room-by-room. ([source](https://www.hertie-school.org/fileadmin/2_Research/2_Research_directory/Research_projects/Large_infrastructure_projects_in_Germany_Between_ambition_and_realities/3_WP_BER_Flughafen_Berlin_Brandenburg.pdf))

### `REAL-405` — structural_anchor_materials (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER approve fast-setting polymer or epoxy adhesive anchors for sustained overhead dead-load tension based solely on short-term proof-load tests without long-term creep qualification.
- **WHEN:** When specifying or substituting chemical adhesive anchors to suspend heavy overhead concrete panels, ductwork, or tunnel ceilings.
- **WHY:** Fast-cure epoxy formulations pass immediate pull-testing during installation inspection yet undergo progressive viscoelastic creep under continuous dead-load tension, causing sudden catastrophic detachment years after commissioning.
- **PROOF:** Boston Big Dig I-90 connector tunnel ceiling collapse (DOT OIG, 21 Nov 2008; Phillips & Cohen, 24 Jan 2008): on 10 July 2006 ceiling panels collapsed, killing one woman, after fast-setting Powers epoxy failed under sustained tensile load; Bechtel/Parsons Brinckerhoff and designers paid $458M (Jan 2008) while Modern Continental and epoxy supplier Newman Associates paid $26M (Nov 2008). ([source](https://www.oig.dot.gov/library-item/31071))

### `REAL-408` — historic_masonry_retrofits (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT add interior thermal insulation to load-bearing multi-wythe solid brick walls in cold climates without frost dilatometry and capillary saturation evaluation.
- **WHEN:** Energy retrofits of historic multi-wythe solid brick buildings in cold or wet climates exposed to wind-driven rain and winter freeze-thaw cycles.
- **WHY:** Uninsulated mass masonry relies on continuous outward winter heat flux from the heated interior to stay warm and dry; adding interior insulation thermally decouples the outer brick wythes, keeping them colder and wetter longer so pore water exceeds critical saturation and fractures clay units via ice expansion and salt subfluorescence.
- **PROOF:** Building Science Corporation BSD-114, BSI-047 (Thick as a Brick), and field study PA-0901 (Wilkinson, DeRose, Sullivan, & Straube, June 2009) instrumented a late-1950s three-story solid masonry school in Toronto, Ontario, documenting winter cooling/wetting shifts and critical saturation freeze-thaw spalling risks. ([source](https://buildingscience.com/documents/published-articles/pa-measuring-impact-interior-insulation-solid-masonry-walls-cold-climate/view))

### `REAL-409` — historic_timber_preservation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER insulate the interior face of solid masonry walls containing embedded timber floor or roof joists without hygric isolation, air sealing, or borate preservation.
- **WHEN:** Heavy-timber masonry buildings in cold climates where wood beam ends bear inside pockets cut directly into exterior brick wythes.
- **WHY:** Interior insulation drops masonry pocket temperatures drastically while warm moisture-laden indoor air leaks past the insulation and condenses on the chilled brick pocket; stripped of indoor drying heat, the wood saturates and rots unseen inside the bearing pocket, risking structural floor collapse.
- **PROOF:** U.S. DOE and Building Science field monitoring of historic brick buildings in Climate Zone 5 showed embedded wood joist ends remaining at or near 100% relative humidity through winter on north- and east-facing walls, pushing wood moisture content above the 28% decay fungi activation threshold (safe limit under 20%). ([source](https://www.energy.gov/sites/prod/files/2015/10/f27/ba-case-study-retrofit-embedded-wood-masonry-walls.pdf))

### `REAL-410` — foundation_hygrothermal_design (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER build code-traditional open wall-vented crawlspaces in hot-humid or mixed-humid climates under the assumption that outside airflow dries subfloors.
- **WHEN:** Summer months in humid or mixed climates when shaded crawlspace air, earth, and air-conditioned subfloor framing sit below outdoor dew point temperatures.
- **WHY:** Warm, moisture-laden outside air enters foundation vents, cools upon touching shaded ground and air-conditioned joists, spikes in relative humidity above 70-90%, and condenses liquid moisture directly into fiberglass floor batts and subfloor wood, accelerating mold and structural rot.
- **PROOF:** Advanced Energy's DOE-funded Princeville, North Carolina field study (2001-2004 monitoring across 12 identical occupied homes, June 2005 report) demonstrated that wall-vented crawlspaces spiked above 70%-90% RH during humid summers while closed, encapsulated crawlspaces stayed reliably below 60% RH. ([source](https://www.osti.gov/biblio/850459))

### `REAL-412` — concrete_slab_moisture_control (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install a sand or granular "blotter" layer over a sub-slab polyethylene vapor retarder directly beneath a concrete slab-on-grade floor.
- **WHEN:** Slabs-on-grade receiving resilient sheet vinyl, LVT, carpet tiles, or low-VOC water-based adhesives where builders add sand over poly to aid concrete finishing.
- **WHY:** Wet-curing water, rain, or perimeter irrigation infiltrates the sand bed and cannot drain downward through the polyethylene sheet, forming a perpetual saturated reservoir that wets the slab bottom while the top dries—warping slab edges upward and driving pH 12-14 moisture that turns latex adhesives back into wet liquid.
- **PROOF:** Building Science Corporation forensic slab investigations by Joseph Lstiburek ("Sand Layer = Never Needed It") document trapped blotter water driving upward concrete slab edge curling and pH 12-14 alkaline moisture re-emulsifying water-based latex flooring adhesives into a slippery goo. ([source](https://buildingscience.com/documents/insights/bsi-003-concrete-floor-problems))

### `REAL-427` — differing_site_conditions (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on boilerplate soil-boring disclaimers ("for preliminary information only") or design-build inspection clauses to shift differing-site-conditions risk onto the contractor when a DSC clause applies
- **WHEN:** When drafting or pricing a design-build or public-works bid package containing owner-supplied geotechnical logs alongside exculpatory disclaimers
- **WHY:** Courts treat FAR 52.236-2 and Spearin implied warranties as overriding general exculpatory disclaimers and post-award site-investigation duties, leaving the owner liable for massive redesign claims when actual expansive or unstable soils contradict bid-package logs.
- **PROOF:** Metcalf Constr. Co. v. United States, 742 F.3d 984 (Fed. Cir. 2014) & Foster Construction v. United States, 435 F.2d 873 (Ct. Cl. 1970): the Federal Circuit reversed the CFC and upheld Metcalf's $25M differing-site-conditions claim despite a "preliminary information only" soil-report disclaimer and mandatory independent investigation clause in a design-build contract, holding under FAR 52.236-2 and Spearin that bidders may rely on affirmative owner soil data without adding massive contingencies. ([source](https://www.excellconsulting.net/metcalf-part-ii-who-bears-the-risk-of-differing-site-conditions-in-a-design-build-context/))

### `REAL-432` — cercla_superfund_diligence (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a compliant pre-closing Phase I ESA as a permanent CERCLA liability shield without executing all six post-closing continuing obligations
- **WHEN:** When redeveloping or demolishing structures on a brownfield parcel with pre-existing subsurface sumps, debris piles, or engineered caps after closing
- **WHY:** Even when pre-acquisition All Appropriate Inquiries under 40 CFR Part 312 are adjudicated compliant, failing post-closing to exercise appropriate care and take reasonable steps retroactively forfeits BFPP immunity and exposes the owner to strict joint-and-several CERCLA liability.
- **PROOF:** In PCS Nitrogen Inc. v. Ashley II of Charleston LLC (4th Cir. 2013), the Fourth Circuit ruled the buyer's pre-purchase environmental inquiry was adequate, yet stripped its Bona Fide Prospective Purchaser defense solely for post-closing demolition over uncleaned subsurface sumps and unmonitored debris and limestone crusher-run cover, allocating 5% of Superfund response costs in contribution. ([source](https://isienvironmental.com/blog/what-is-a-phase-i-environmental-site-assessment-report/))

### `REAL-433` — cercla_superfund_diligence (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT delegate 40 CFR 312.22 buyer-side All Appropriate Inquiries entirely to an environmental consultant or omit written specialized knowledge from the Phase I record
- **WHEN:** When negotiating a discounted purchase price or possessing internal knowledge of adjacent industrial or dry-cleaner operations before commissioning a Phase I ESA
- **WHY:** 40 CFR 312.22 legally assigns five AAI elements—environmental cleanup lien searches (312.25), specialized knowledge (312.28), purchase price vs. uncontaminated FMV (312.29), commonly known facts (312.30), and obviousness (312.31)—to the prospective landowner; leaving them unassigned voids AAI even when the consultant's report looks complete.
- **PROOF:** Per 40 CFR Part 312 (referenced in iSi Environmental's 40 CFR 312 regulatory breakdown and EPA's ASTM E1527-21 rule at 87 FR 76578, effective Feb. 13, 2023), a Phase I consultant's report omits the five 40 CFR 312.22 buyer inquiries unless assigned and documented, while an unrecorded discounted purchase price under 312.29 or undisclosed data gap under 312.20(g) voids BFPP and innocent landowner defenses. ([source](https://isienvironmental.com/blog/what-is-a-phase-i-environmental-site-assessment-report/))

### `REAL-394` — self_storage_statutory_caps (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run automated >10% self-storage ECRI or dynamic web-rate repricing algorithms without a geo-fenced kill switch tied to state and county emergency declarations.
- **WHEN:** Operating automated ECRI and dynamic street-rate pricing engines across self-storage portfolios in emergency-regulated states like California.
- **WHY:** Because statutory price-gouging laws like California Penal Code § 396 cover storage services for 30+ days post-wildfire or disaster proclamation, automated double-digit ECRI cycles or post-discount rate resets trigger misdemeanor liability, DA enforcement, mandatory refunds, and permanent injunctions.
- **PROOF:** Under California Penal Code § 396—which explicitly caps "storage services" price hikes at 10% during declared emergencies—Napa, Sonoma, and Solano County District Attorneys obtained a stipulated judgment against Public Storage (PS Orangeco, Inc.) requiring $140,000 in civil penalties/costs, full refunds, courtesy credits, and a permanent injunction. ([source](https://www.napacounty.gov/Archive.aspx?ADID=867))

### `REAL-236` — tieback_anchor_grouting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER grout the entire length of a post-tensioned tieback anchor; keep the near-wall unbonded section inside a grease-filled sleeve before curing and hydraulic jacking.
- **WHEN:** Installing active tensioned tieback anchors through drilled retaining wall holes before stressing with a hydraulic jack and locking off at walers or bearing plates.
- **WHY:** Grouting the full borehole bonds the tendon near the wall face so the unbonded length cannot stretch like a rubber band during hydraulic jacking, preventing elastic tension storage against the lock-off nut and wedge washer.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse" explaining bonded vs. unbonded tieback anchor construction and lock-off tensioning. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-240` — retaining_wall_global_stability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER omit global stability analysis when designing tall retaining walls, multi-tiered walls, or walls on poor soils and high-groundwater slopes.
- **WHEN:** Engineering tall, multi-tiered, or groundwater-exposed retaining walls in weak soils where internal wall overturning and sliding checks alone are insufficient.
- **WHY:** Even if the wall itself is structurally sound, the surrounding soil mass can shear along a deep failure plane behind and beneath the wall, carrying the entire wall downslope intact.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse" detailing deep shear planes that bypass retaining walls entirely. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-241` — dam_spillway_hydraulic_modeling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER commit to routing peak spillway discharges through an armored natural scour hole or erosion channel without first verifying flow behavior in a physical hydraulic scale model.
- **WHEN:** Evaluating rapid post-failure spillway reconstruction alternatives under tight flood-season deadlines where reusing a 100-foot scoured chasm looks faster and cheaper than rebuilding a concrete chute.
- **WHY:** When tested at Utah State University, armoring and routing peak flows through Oroville's modified scour hole produced enormous standing waves that rendered the alignment hydraulically infeasible and unsafe.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Rebuilding the Oroville Dam Spillways" describing Utah State University scale-model testing of the discarded "Use the Hole" option. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-244` — spillway_emergency_remediation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT leave vulnerable hillside soils immediately downstream of an emergency spillway weir unarmored without an erosion-resistant apron and an upstream cutoff wall.
- **WHEN:** Designing or retrofitting an emergency overflow weir situated above erodible natural hillside soils and weathered rock
- **WHY:** Spillway overflow scours unprotected hillside soil rapidly, allowing headcut erosion to march upstream toward the concrete weir, undermining its foundation and threatening catastrophic breach.
- **PROOF:** Practical Engineering on Rebuilding the Oroville Dam Spillways (part 4): engineers remediated the Oroville emergency spillway by adding a weir buttress, an RCC apron over vulnerable hillside soils, and a cutoff wall to halt upstream erosion. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-248` — driven_concrete_pile_design (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT size or reinforce driven concrete piles solely for the static service loads of the finished bridge without designing for higher dynamic hammer-driving forces.
- **WHEN:** Specifying cross-sectional dimensions and structural capacity for precast concrete piles driven by impact hammers
- **WHY:** Repeated impact blows from the pile driver subject the concrete shaft to transient stresses far exceeding the finished bridge's dead and live loads, causing undersized piles to crack or shatter during installation before reaching target depth.
- **PROOF:** Practical Engineering (Grady Hillhouse) on Why Bridges Don't Sink (parts 1 & 3): concrete piles must reach up to 30 inches (75 cm) wide because installation hammer forces are much higher than the final superstructure loads they support. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-250` — bridge_scour_foundation_design (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT count on post-construction streambed soil elevation for permanent bridge pile skin friction or lateral restraint without designing for long-term hydraulic scour.
- **WHEN:** Designing river or coastal bridge piers, pile caps, and deep foundations exposed to flood currents
- **WHY:** Natural channel migration and turbulence around bridge piers strip away upper streambed soils during floods, eliminating assumed upper-shaft friction and lateral soil support and causing unbraced pile buckling or collapse.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 3): floodwaters and bridge-induced flow changes scour away streambed soil over time, so bridge foundations must be engineered for the post-scour soil profile rather than initial grade. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-251` — lateral_pile_group_design (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT specify an exclusively vertical pile group under a bridge pier or structure that will experience major lateral loads from water flow, ice, vessels, or wind.
- **WHEN:** Designing pile caps and substructures subjected to high horizontal river, ice, boat-impact, or wind loads
- **WHY:** Purely vertical piles cannot mobilize axial shaft resistance against horizontal forces and are forced to resist lateral shear through bending alone, leading to excessive lateral deflection or pile-head failure under impact or flood loads.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 3): when engineers expect serious lateral loads on bridge piers, they incline a subset of piles (battered piles) so axial shaft resistance helps carry horizontal forces. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-271` — bridge_structural_span_selection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT specify solid steel or concrete beam/plate-girder bridges for long spans where girder self-weight consumes structural capacity instead of switching to a truss.
- **WHEN:** Selecting the primary structural form for a bridge crossing a wide gap that must support both dead load and roadway or railway traffic.
- **WHY:** As span length increases, solid girders must grow disproportionately deep and massive to resist bending, until their own dead weight uses up nearly all structural capacity and leaves inadequate margin for deck and traffic loads.
- **PROOF:** Practical Engineering ('Every Kind of Bridge Explained in 15 Minutes', part 1) explains that solid beam girders grow so heavy over long spans they can barely hold their own weight, whereas trusses carry load axially in tension and compression. ([source](https://www.youtube.com/watch?v=DX_zkaK5PaI))

### `REAL-273` — cascade_dam_flood_routing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT size or certify a downstream dam's gated and emergency spillways for normal storm inflow alone without accounting for a potential upstream dam breach wave.
- **WHEN:** Evaluating spillway and flood-handling adequacy for dams built in series along the same river basin, such as the Tittabawassee River system.
- **WHY:** An upstream embankment failure releases a concentrated wall of impounded water far larger than natural watershed runoff, overwhelming downstream spillways and causing a cascading multi-dam collapse.
- **PROOF:** Practical Engineering ('What Really Happened At Edenville and Sanford Dams?', part 1) reports that when upstream Edenville Dam failed in May 2020, the resulting flood wave traveled down the Tittabawassee River and quickly overpowered downstream Sanford Dam's gated and emergency spillways. ([source](https://www.youtube.com/watch?v=sKeQe7oc2gk))

### `REAL-277` — arch_bridge_compression_load_path (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT load primary arch-bridge members through perpendicular bending forces instead of channeling dead and live weight axially in compression along the arch curve.
- **WHEN:** Designing curved arch bridge elements, especially with materials whose tensile strength is substantially lower than their compressive strength.
- **WHY:** Perpendicular bending loads introduce tensile stresses into members that perform far better under pure axial compression, creating vulnerability to cracking and structural failure.
- **PROOF:** Practical Engineering ('What Really Happened at the Hernando de Soto Bridge?', part 1) explains that materials are stronger along their axis than against right-angle bending forces that introduce tension, which is why arch bridges transfer weight almost entirely through axial compression. ([source](https://www.youtube.com/watch?v=e8PodEM4Y8g))

### `REAL-280` — bridge_deck_pressure_equalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER construct a wide, bluff-sided suspension bridge deck without either an aerodynamic profile or longitudinal center gaps to equalize wind pressure across both sides.
- **WHEN:** Detailing the cross-sectional geometry of modern wind-exposed suspension decks to prevent torsional aeroelastic instability.
- **WHY:** A continuous, non-aerodynamic deck traps pressure differentials between windward and leeward edges during small deflections, feeding cyclic lift and torque that sustain violent torsional flutter.
- **PROOF:** Practical Engineering ('Why the Tacoma Narrows Bridge Collapsed', part 2) demonstrates on a physical scale model that cutting a longitudinal slot down the middle of the deck equalized air pressure on both sides and almost completely stopped flutter vibrations. ([source](https://www.youtube.com/watch?v=mXTSnZgrfxM))

### `REAL-282` — slender_structure_wind_damping (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER omit vortex-disrupting geometry or dynamic damping hardware on slender wind-exposed structures such as tall chimneys, high-voltage cables, signs, or skyscrapers.
- **WHEN:** Designing slender vertical or cable-supported civil structures where reduced mass and stiffness make wind loads govern dynamic response.
- **WHY:** Without helical strakes, Stockbridge dampers, or tuned mass dampers to break up vortices or absorb energy, periodic wind forces matching the structure's natural frequency build into damaging large-amplitude oscillations.
- **PROOF:** Practical Engineering ('Why the Tacoma Narrows Bridge Collapsed', part 2) cites helical vanes on chimneys to break up vortex shedding, Stockbridge dampers near insulators on power lines and signs, and tuned mass dampers for wind-induced motion in skyscrapers. ([source](https://www.youtube.com/watch?v=mXTSnZgrfxM))

### `REAL-338` — cre_bridge_refinance_sizing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER assume interest rate cuts alone will let an 80% LTV bridge loan refinance cleanly into permanent debt without clearing debt yield and DSCR limits.
- **WHEN:** Underwriting or holding a value-add multifamily syndication financed with high-leverage short-term bridge debt ahead of a permanent agency or CMBS refinance.
- **WHY:** Permanent lenders size maximum loan proceeds using the lowest of three tests—LTV, DSCR (e.g., 1.25x), and debt yield (NOI / loan balance)—so passing an interest-rate or DSCR hurdle never overrides a binding debt yield ceiling when NOI falls short of projections.
- **PROOF:** The REIT Files ("Why Apartment Syndications Trigger Surprise LP Capital Calls") demonstrates on a $25M Sunbelt building with $1.25M NOI and a $20M bridge loan that even if rates drop to 4%, a 9% debt yield hurdle still rejects $20M and caps proceeds around $13.9M–$14.25M (57% LTV), creating a $5.75M refinance hole that exceeds the original $5M equity. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-366` — ibuying_borrowing_base_haircut (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER treat non-recourse asset-backed warehouse credit lines as passive hold-to-recovery financing during a housing slowdown
- **WHEN:** Financing residential flip inventory via non-recourse senior revolving facilities with dynamic borrowing bases
- **WHY:** Facility advance rates step down automatically as unsold homes cross aging cutoffs or suffer NRV write-downs, triggering mandatory corporate cash paydowns precisely when resale cash inflows stall.
- **PROOF:** Opendoor's Form 10-K credit-facility disclosures show aggregated borrowing bases automatically contract when homes exceed aging thresholds or receive NRV write-downs ($65M in FY 2023), forcing debt paydowns or cash injections. ([source](https://investor.opendoor.com/static-files/8795db91-07b3-4e65-929b-e9c241c2c4a0))

### `REAL-369` — bridge_debt_rate_cap_cliff (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER underwrite 2-to-3-year floating-rate CRE bridge debt assuming initial SOFR interest rate caps will remain cheap to renew
- **WHEN:** Acquiring value-add multifamily properties using short-term floating-rate CRE CLO bridge loans during zero-rate periods
- **WHY:** Mandatory rate caps expire in 1–3 years; when benchmark rates surge, replacement cap premiums explode into multi-million-dollar upfront cash calls just as debt service doubles and DSCR drops below 1.0x, draining reserves before refinancing is viable.
- **PROOF:** Trepp CRE CLO distress analyses show Sun Belt multifamily syndicators saw DSCR breach below 1.0x when initial 1–3 year interest rate caps expired and replacement caps cost millions of dollars out of pocket. ([source](https://www.trepp.com/trepptalk/multifamily-syndicators-come-under-scrutiny-cre-clo-floating-rate))

### `REAL-371` — retainage_margin_inversion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER bid fixed-price contracts with 10% retainage on 2%-5% net margins without pricing the working-capital cost of carrying 100% of profit until closeout
- **WHEN:** Contracting under standard commercial or public progress-payment terms that withhold 5%-10% retention until substantial or final completion
- **WHY:** When retainage percentage exceeds net profit margin, every progress draw operates cash-flow negative relative to total job cost plus overhead, forcing contractors onto high-interest credit lines and turning rapid top-line growth into a working-capital liquidity crunch.
- **PROOF:** Industry financial analyses show contractor net margins average 2%-5% while 5%-10% retainage locks up all job profit until final completion, creating $300K-$500K cash deficits on $5M annual revenue firms. ([source](https://cmicglobal.com/resources/article/How-Retainage-Affects-Cash-Flow-in-Construction-Projects))

### `REAL-423` — geotechnical_foundations (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT treat non-load-bearing perimeter basement wall cracks and surrounding liquefiable sand layers as benign solely because the deep pile-supported core passes MCE seismic checks
- **WHEN:** When evaluating structural safety of a deep-pile building experiencing differential settlement in liquefiable urban fill or marine sands
- **WHY:** Non-lateral-force-resisting perimeter basement walls crack under differential ground distortion, admitting groundwater that corrodes rebar, while earthquake-induced liquefaction of upper saturated sands drops surrounding streets and sidewalks relative to the pile-supported tower and shears buried utility connections.
- **PROOF:** Millennium Tower Safety Review (July 28, 2017): while SGH's CSI-Perform-3D nonlinear analysis showed the 58-story core met 2016 SF Building Code criteria at 0.6g MCE peak ground acceleration, ARUP installed 119 crack gauges on perimeter basement walls (25 opened 0.5-1.0 mm in 2011-2012, risking groundwater infiltration and rebar corrosion), and Treadwell & Rollo (2005) warned saturated sand liquefaction (~1 in. settlement) can sever buried perimeter utility lines despite intact piles. ([source](https://media.api.sf.gov/documents/MillenniumTowerSafetyReviewReport_EyBYQaD.pdf))

### `REAL-430` — floating_rate_bridge_loans (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER underwrite short-term floating-rate CRE CLO bridge loans assuming automatic maturity extensions without modeling replacement rate-cap costs and DSCR paydown hurdles
- **WHEN:** When a transitional multifamily portfolio carries >90% floating-rate bridge debt maturing within 30 months with weighted-average DSCR (NCF) hovering near or below 1.0x
- **WHY:** Bridge-loan extensions require meeting minimum DSCR thresholds (often >1.25x) and purchasing fresh interest-rate caps; after rapid SOFR hikes, replacement cap premiums exceed operating cash flow and force principal buy-ups to cure DSCR, exhausting modest reserves and triggering capital calls or foreclosure.
- **PROOF:** Trepp's July 20, 2023 study of $3.6 billion in CRE CLO bridge loans across five multifamily syndicators (Tides Equities, GVA Investments, Nitya Capital, ZMR Capital, Rise48 Equity) documented 96% floating-rate debt, a 0.98x weighted-average DSCR (NCF) on CRE CLO loans versus 1.70x on CMBS, and 80% maturing by end-2024 unable to clear 1.25x extension hurdles or buy new rate caps. ([source](https://www.trepp.com/trepptalk/multifamily-syndicators-come-under-scrutiny-cre-clo-floating-rate))

### `REAL-012` — electrical_systems (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT operate 240V motor loads (such as a well pump) or stack 120V loads on a split-phase home when one utility hot pole is open and backfeeding through a 240V resistive appliance.
- **WHEN:** A split-phase residential electrical service has lost one incoming hot leg and turning on a 240V appliance (e.g., water heater) restores partial power to dead circuits.
- **WHY:** The 240V appliance sits in series with all 120V loads on the dead pole across a single 120V source; as 120V current draw increases, voltage divides across the series chain, starving motors like well pumps of rated voltage and destroying them.
- **PROOF:** Answer warns "This will fry your well pump!" and calculates that a water heater in series with 13A of 120V load on the dead pole divides the single 120V supply down to ~60V across the water heater and ~60V across the 120V loads. ([source](https://diy.stackexchange.com/a/184022))

### `REAL-031` — structural_framing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT cut deep top notches (such as a 5" notch in a 9" 2x10) near mid-span of floor joists, especially in framing that already exceeds current span code limits.
- **WHEN:** Notching mid-span timber floor joists (e.g., 18' 2x10 spans) for electrical or plumbing rough-ins.
- **WHY:** A deep mid-span notch strips over half the joist's structural depth (leaving only 4" of effective height) in a member already beyond code span limits, critically compromising load-bearing capacity until restored by engineered continuous gussets extending well beyond the notch.
- **PROOF:** Structural engineer inspection cited on DIY StackExchange found an 18' 2x10 (9" old-growth Douglas fir) already exceeded current span code limits before a 5" mid-span top notch by an electrician, requiring continuous 3/4" plywood gussets nailed to both sides extending 18" past each side of the notch. ([source](https://diy.stackexchange.com/a/218240))

### `REAL-255` — underwater_shaft_dewatering (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT assume pumping out a cased underwater drilled shaft extending above the waterline will yield a dry hole safe for free-fall concrete placement.
- **WHEN:** Preparing a cased drilled shaft installed underwater or below a high groundwater table for concreting
- **WHY:** Imperfect bottom seals between the casing toe and surrounding soil allow hydrostatic pressure to force groundwater back into the shaft, creating upward seepage that washes out cement paste if poured as a dry shaft.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 4): Grady shows that even when a casing extends above water and is pumped out, water still leaks in from the bottom around the casing-to-soil seal. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-013` — electrical_systems (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume that dimming lights to 50% on a modern TRIAC dimmer produces a proportional 50% reduction in electricity consumption.
- **WHEN:** Estimating energy savings or operating costs for AC lighting circuits controlled by thyristor (TRIAC) dimmer switches.
- **WHY:** While a TRIAC blocks current at AC zero-crossings (switching the load off and on 120 times per second), the dimmer's own internal circuitry and non-linear dimming curve prevent a 1:1 ratio between dimmed light output and actual power saved.
- **PROOF:** Answer explicitly states: "because of the circuitry in the dimmer, there is not a direct 1:1 energy savings. Dimming the light to 50%, will not equate to a 50% savings in electricity." ([source](https://diy.stackexchange.com/a/11761))

### `REAL-101` — excess_lifeline_slack_low_clearance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER work near unguarded stairwell openings with excess slack in a personal fall arrest lifeline that exceeds the vertical clearance to the next landing.
- **WHEN:** When framing walls at height adjacent to unguarded interior stairwells where the drop to the intermediate landing is 15 feet or less.
- **WHY:** Total fall distance equals free-fall slack plus deceleration extension and harness stretch; excess lifeline slack lets the worker strike a hard intermediate landing before the arrest system engages, whereas a taut or properly anchored line stops them mid-air.
- **PROOF:** OSHA Investigation #132638.015: Two framers wearing fall protection fell into an unguarded 3-story stairwell; excess lifeline slack caused Employee #1 to slam onto a landing 15 ft below (fracturing ribs, thumb, foot, and face), while his coworker on another anchor was caught uninjured. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-107` — wood_truss_temporary_bracing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER erect or load roof trusses onto commercial wall plates without full temporary lateral, diagonal, and ground bracing installed per span plan.
- **WHEN:** Setting and connecting roof trusses on new commercial structures before permanent roof sheathing and diaphragm bracing are fastened.
- **WHY:** Unbraced trusses have negligible out-of-plane buckling stiffness; minor eccentric loads or erection forces trigger domino-style lateral-torsional buckling and progressive truss collapse, throwing untied workers to the slab.
- **PROOF:** OSHA Investigation 134574.015: inadequately braced roof trusses on a one-story commercial building collapsed during installation, hospitalizing an untied worker while a tied-off coworker survived suspended by his lanyard. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-108` — excess_lifeline_slack_clearance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER work near an elevated leading edge with excess slack in a personal fall-arrest lifeline that exceeds available lower-level clearance.
- **WHEN:** Performing exterior framing or sheathing at elevated structure edges with 20 ft or less of vertical clearance to a lower concrete deck or landing.
- **WHY:** Total arrest distance equals free-fall slack plus shock-absorber deployment, harness stretch, and D-ring shift; excess lifeline slack causes the worker to impact the lower concrete deck before the arrest system engages and decelerates the fall.
- **PROOF:** OSHA Investigation 136634.015: exterior carpenter on a four-story building rolled over the edge while wearing fall protection, but excess lifeline slack caused the system to fail to arrest him before he hit an elevated concrete deck 20 ft below. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-113` — retaining_wall_toe_excavation_undermined (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT excavate or chip at the footing base of an existing retaining wall without an engineered underpinning and lateral support plan.
- **WHEN:** Clearing or digging footing space at the toe of an existing retaining wall previously undermined by rainfall or snowmelt runoff without shoring or underpinning.
- **WHY:** Runoff erosion voids subgrade bearing while retained earth exerts continuous overturning thrust; removing toe soil or concrete eliminates passive toe resistance and triggers sudden overturning wall collapse.
- **PROOF:** OSHA Investigation 132001.015: untrained laborers using a Bosch hammer drill and grinder to dig a new footing space at the base of a retaining wall undermined by months of runoff were crushed when the unsupported wall collapsed (1 killed, 1 critical). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-115` — flush_roof_skylight_step_failure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT walk or inspect commercial roofs containing flush-mounted skylights without load-rated covers, guardrails, or continuous fall arrest.
- **WHEN:** Conducting pre-sale roof evaluations or light repairs on commercial roofs where skylights sit flush with the surrounding roof deck.
- **WHY:** Flush skylights lack raised curbs that provide peripheral visual warning and blend into roof membranes, causing workers to step onto brittle glazing designed for weather sealing rather than human body loads.
- **PROOF:** OSHA Investigation 131938.015: roofer inspecting a commercial roof prior to sale stepped onto a skylight mounted flush with the roof deck; the skylight collapsed under his weight, causing a fatal 21-ft fall to concrete. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-147` — structural_steel_staging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT land or stage bundled steel materials on upper-floor metal decking that has not been permanently fastened and engineered for the point load.
- **WHEN:** On multi-story steel erection sites where crews are working at grade below elevated floor bays with newly laid or temporary decking.
- **WHY:** Unsecured decking sheets lack shear attachment to the structural framing and slide or buckle under concentrated pallet loads, collapsing straight through the bay and dropping tons of steel onto workers staging materials below.
- **PROOF:** OSHA ConstructCIE Accident ID 117233.015: a 2,340-lb pallet of 144 vertical 2-inch angle iron posts placed on unsecured second-floor decking fell through onto two steel erectors working at grade, killing one and injuring the other. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-159` — roof_anchor_installation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER step onto an unprotected residential roof to install the primary fall-protection anchor plate without interim tie-off or access protection.
- **WHEN:** During the initial setup phase of residential roof installation before permanent roof anchors are fastened.
- **WHY:** Installing the anchor plate requires bending, driving fasteners, and shifting weight on an unguarded pitched deck with zero arrest system connected, turning the setup step itself into an unmitigated fatal fall.
- **PROOF:** OSHA ConstructCIE #108517.015: residential roofing worker fell to his death while installing the roof anchor plate before connecting his fall protection system. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-173` — wood_truss_temporary_bracing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT set consecutive 40-foot roof trusses or straddle installed trusses while relying on single-nail 2x4 top-chord lateral braces and partial-bay web bracing.
- **WHEN:** During crane-assisted wood roof truss erection (4 ft o.c.) before full BCSI-specified diagonal, top-chord, and web bracing is installed across all bays.
- **WHY:** A single 16d nail per end in a lateral 2x4 acts as a hinge rather than a rigid diaphragm, and web bracing limited to the first two end trusses cannot resist lateral wind loads across trusses 3 through 12, causing a progressive domino tip-over when wind strikes.
- **PROOF:** OSHA Investigation #106395.015: setting the 13th 40-foot truss at 4 ft o.c. with only one 16d-nailed 2x4 south top-chord brace and web bracing on only the first two east trusses caused a wind gust to tip trusses 3-12 westward, fatally dropping a straddling worker 14 feet onto concrete. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-176` — utility_power_line_deenergization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume overhead or distribution power lines are de-energized after a grid outage without independent utility switching confirmation and point-of-work verification.
- **WHEN:** During electrical restoration or line repair immediately following a power outage where utility isolation has not been positively verified at the exact work zone.
- **WHY:** Outage conditions frequently leave back-fed circuits, unisolated feeder segments, or automatically or manually reclosed lines energized, so touching conductors without verified isolation and grounding creates an immediate high-voltage fault path through the worker.
- **PROOF:** OSHA Investigation #106457.015: electrical services worker repairing power lines following an outage sustained hospitalized electric shock and electrical burns because the utility company failed to ensure power was switched off at the work location. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-202` — trench_shoring_shield_clearance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER position a trench shield or box more than 2 feet above the trench floor, especially in rain-saturated or wet soil.
- **WHEN:** When connecting utility pipes or working inside an excavated trench where rainwater has saturated the surrounding soil walls.
- **WHY:** Exceeding the 2-foot maximum bottom clearance leaves the lower toe of the trench wall unsupported; water saturation reduces soil cohesion and increases hydrostatic lateral pressure, causing the lower unshored wall to shear inward beneath the shield and crush workers' lower extremities.
- **PROOF:** OSHA ConstructCIE #103240.015: A trench box set 4.83 feet above the trench bottom in rain-saturated soil failed to contain a lower-wall cave-in, burying a pipefitter's foot and fracturing his ankle. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-209` — wall_opening_housewrap_concealment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cover unguarded window or wall openings with Tyvek or housewrap without installing rigid guardrails or solid coverings before adjacent roof or scaffold work begins.
- **WHEN:** When working on lower roofs (even low-slope 1:12 pitches while tied off) or platforms adjacent to framed upper-story walls wrapped in weather-resistive barriers.
- **WHY:** Opaque or translucent housewrap stretched taut across framed window openings creates the visual illusion of a solid sheathed wall while providing zero structural resistance, so a worker leaning against the wall falls straight through the concealed void before lanyard slack arrests the drop.
- **PROOF:** OSHA ConstructCIE #103055.015: A tied-off worker on a 1:12 pitch first-story roof leaned against a Tyvek-wrapped second-story wall, did not see an unguarded open window concealed behind the Tyvek, and fell through, fracturing two neck vertebrae and an eye socket. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-210` — fall_protection_lifeline_transition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use a single-lanyard fall arrest setup that requires unhooking from one lifeline before connecting to the next on icy or slick roof surfaces.
- **WHEN:** When traversing a sloped or elevated commercial roof where black ice is present and workers must transfer between independent lifelines.
- **WHY:** Single-leg tie-off forces 100% disconnection during the exact moment a worker shifts stance and reaches to swap snap hooks, leaving zero fall arrest during a transition where black ice makes sudden foot slip highly probable.
- **PROOF:** OSHA ConstructCIE #102914.015: A roofer on a two-story commercial building slipped on black ice at the exact moment he was attempting to transfer his harness connection from one lifeline to another, falling and sustaining multiple rib fractures and a punctured lung. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-213` — scaffold_platform_load_capacity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stack full lifts of drywall sheets (e.g., 30 sheets totaling ~2,550 lb) onto a scaffold platform alongside multiple installation and supervisory personnel.
- **WHEN:** When staging heavy finish materials such as 4x8 drywall sheets on multi-worker elevated scaffold platforms.
- **WHY:** Concentrating ~2,550 lb of dead material load plus seven workers' live weight at mid-span exceeds the bending capacity of scaffold planks and center trusses, causing sudden mid-platform structural collapse and simultaneous multi-worker falls.
- **PROOF:** OSHA ConstructCIE #105499.015: A scaffold loaded with approximately 30 sheets of 4x8 drywall (~85 lb each) and seven personnel collapsed at its center over the center truss, dropping three workers 13 feet and hospitalizing two with fractured ankles. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-217` — excavation_spoil_pile_setback (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT stack excavated spoil piles directly along the rim of an active concrete-forming excavation, even when the cut itself is under 5 feet deep.
- **WHEN:** When carpenters or concrete crews work inside shallow excavations (e.g., 4 feet deep) installing concrete forms near unretained excavated soil along the perimeter.
- **WHY:** Unstabilized spoil placed at the excavation edge adds vertical surcharge weight to the upper wall face and increases the effective collapse height beyond the cut depth; a sudden slump sends loose soil directly onto workers kneeling or bending to set forms, pinning them from waist to head.
- **PROOF:** OSHA ConstructCIE ID 102501.015 (OSHA Construction Causal #429): a carpenter installing Simon concrete forms inside an 11 ft by 22 ft by 4 ft deep excavation was pinned from waist to head and suffered a fractured left hand when an unstable spoil pile along the west edge collapsed into the cut. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-224` — structural_steel_uneven_staging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER land or stage long, narrow structural I-beams on uneven ground without engineered cribbing, dunnage, and lateral tip-over restraint.
- **WHEN:** When steel erection crews set down hoisted wide-flange or I-beams (e.g., 32 ft long, 1,500 lb) onto ungraded or sloped construction surfaces.
- **WHY:** Long I-beams have a high height-to-flange-width aspect ratio and high rotational inertia; resting them on uneven soil concentrates contact at two unstable points, inducing eccentric torque that causes the beam to topple onto its web edge and roll rapidly across the grade.
- **PROOF:** OSHA ConstructCIE ID 105633.015 (OSHA Construction Causal #438): a 1,500-pound, 32-foot-long I-beam that had been set upon uneven ground during five-story commercial steel erection fell and rolled onto a worker's left leg, causing a hospitalized fracture. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-242` — dam_spillway_mass_concrete (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place massive deep scour-hole fills on an aggressive emergency schedule using conventional high-water flowable concrete instead of low-water roller-compacted concrete (RCC).
- **WHEN:** Filling large, deep hydraulic scour voids under a spillway chute on a compressed multi-month construction schedule
- **WHY:** High-water conventional concrete generates excessive heat of hydration and cures too slowly in massive pours, causing severe internal thermal gradients that crack the backfill apart under rapid placement.
- **PROOF:** Practical Engineering (Grady Hillhouse) on Rebuilding the Oroville Dam Spillways (part 3): engineers filled the scoured spillway holes with low-water RCC placed by paving equipment and vibratory rollers so massive volumes could cure rapidly without thermal cracking. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-249` — deep_foundation_geology_bearing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a simplified assumption of uniform shallow 'bedrock' across a foundation footprint without accounting for complex geology and shaft skin friction.
- **WHEN:** Designing deep bridge or building foundations in variable alluvial, marine, or riverine subsurface profiles
- **WHY:** Firm bearing strata frequently lie at uneven or uneconomical depths; failing to account for skin friction and variable geology leads to unexpected pile lengths, premature refusal on false layers, or differential settlement.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 2): Grady notes that textbook 'bedrock' is an oversimplification of real subsurface geology and demonstrates via backyard pipe-pile blow-count tests how soil densification and skin friction build capacity to refusal. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-253` — driven_pile_obstruction_geology (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect blind impact-driven piles to advance straight along design alignment through cobble beds, boulders, or hard subsurface rock lenses.
- **WHEN:** Installing driven foundation piles in glacial till, river alluvium, or strata containing cobbles, boulders, or cemented layers
- **WHY:** Because the pile tip advances blind underground, striking oblique cobbles or boulders deflects the shaft off plumb or stalls driving prematurely, placing the pile outside the pile cap's design eccentricity and reducing axial capacity.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 3): driven piles cannot easily penetrate hard geological layers, cobbles, or boulders and can wander off path underground because operators cannot see where the tip is going. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-289` — concrete_waterproofing_curing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat cured Portland cement concrete as waterproof on its own without dedicated coatings or moisture barriers.
- **WHEN:** Building below-grade footers, water-retaining structures like swimming pools, or exterior decks and bridges exposed to rain.
- **WHY:** Mixing water escapes concrete through microscopic pores during curing, leaving an open capillary network and shrinkage micro-cracks through which groundwater and rainwater continuously seep and leach minerals.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck shows stalactites from efflorescence weeping through a 100-year-old bridge, notes swimming pools still require interior waterproof coats over Portland shells, and reports every buried footer he rips out is wet. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-292` — masonry_rebar_corrosion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT embed unprotected steel rebar in cut stone or moisture-exposed porous concrete where water can reach the steel.
- **WHEN:** Reinforcing porous masonry, pinning exterior cut stone, or placing steel rebar in wet or coastal concrete structures.
- **WHY:** Water penetrates concrete pores and micro-cracks to rust the embedded steel; corrosion products expand dramatically in volume, exerting internal tensile bursting forces that spall concrete and split stone apart.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck displays corroded, swollen rebar extracted from a 1972 footer, deteriorated bridge undersides, and notes steel rebar used to pin stones at the Acropolis swelled and fractured the stonework. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-296` — concrete_freeze_thaw_durability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat elevated open-air concrete slabs like ground-supported pavement when exposed to de-icing salts and freeze-thaw cycles.
- **WHEN:** Designing, sealing, or maintaining elevated concrete decks, bridges, or suspended slabs in freezing climates with road salt.
- **WHY:** Open-air undersides lose ground thermal mass and freeze faster than grade-supported pavement; absorbed moisture and de-icing salts repeatedly freeze at night and thaw by day, popping off the concrete surface layer by layer.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck shows heavily spalled Pennsylvania highway bridges, explaining that exposed underside air circulation makes bridges freeze faster than road surfaces while road salt accelerates daily thaw-freeze popping. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-306` — crane_counterweight_configuration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER install a heavier counterweight (e.g., 12 tons instead of 8 tons) by following the wrong assembly manual.
- **WHEN:** When configuring counterweights on a crane whose manual covers multiple models or structural configurations.
- **WHY:** Using the wrong manual puts the crane severely out of balance and overstresses critical connections, causing the slew-ring bolts to fail and the entire boom to break free—as in the 2006 Battersea, England collapse that killed two people.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) citing the 2006 Battersea, England collapse where the wrong manual led to a 12-ton counterweight instead of 8 tons, causing slew-ring bolt failure and killing the operator and a bystander. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-307` — crane_load_chart_planning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT evaluate lift capacity at the pick point or on a mismatched chart; NEVER lift without checking the furthest hook radius for your exact configuration.
- **WHEN:** When planning or executing lifts involving slewing, luffing, telescoping, traversing, or booming out with specific counterweight, jib, and boom setups.
- **WHY:** Tipping torque is force times distance from the tipping line, so allowable capacity drops proportionally as hook radius increases; checking the wrong configuration or underestimating the furthest radius pushes weight outside the tipping line and overturns the crane.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) spring-scale model demonstration plotting linear force-vs-distance tipping drop and explaining configuration-specific load charts. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-310` — crane_subgrade_drainage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on compacting clay subgrades or leave crane bearing pads undrained during heavy rainfall.
- **WHEN:** When preparing soil foundations under crane mats in clay-rich earth or operating after multi-day rainstorms.
- **WHY:** Clay resists compaction, and water infiltrating between soil particles pushes them apart and destroys inter-particle friction, triggering sudden bearing capacity failure unless replaced with free-draining crushed rock—as in the 2013 Brazil World Cup Stadium collapse.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) citing the 2013 Brazil World Cup Stadium roof-lift collapse from rain-weakened soil bearing failure. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-312` — heavy_lift_wind_loading (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit wind loading on slender steel assemblies or hoist near 97% rated capacity when winds are blowing.
- **WHEN:** When lifting large structural steel trusses or roof sections that look slender and operate close to chart limits in wind.
- **WHY:** Even open steel trusses catch substantial wind, adding roughly 15% extra vertical hook load plus severe horizontal side-loads that cranes cannot resist—exceeding the slim margin at 97% capacity, as in the 1999 Miller Park collapse that killed three workers.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) leaf-blower steel-truss test showing ~15% added load and citation of the 1999 Miller Park 510-ton lift collapse at 97% capacity. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-339` — cre_multifamily_leverage_sizing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT finance value-add multifamily acquisitions with 80% floating-rate non-bank bridge debt (2.75%–3.5% initial rates) when permanent agencies cap leverage near 65%.
- **WHEN:** Structuring the initial capital stack for an apartment syndication where Fannie Mae and Freddie Mac limit stabilized proceeds to ~65% LTV.
- **WHY:** At 80% leverage, a 20% property value drop wipes out 100% of partner equity, and stepping from ~3.5% floating bridge debt to ~6.6% fixed permanent debt nearly doubles debt service, trapping the deal in a multi-million-dollar equity gap at maturity.
- **PROOF:** The REIT Files cites 2021–2022 Sunbelt syndications such as Tides Equities carrying $1.5B at 3.45% floating bridge debt; when rates stepped toward 6.6% fixed, annual debt service nearly doubled, triggering LP capital call warnings across up to 20% of deals and Arbor Realty suspending its dividend after an $85.4M loss. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-341` — cre_clo_extension_covenants (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat 1-year bridge loan extension options (e.g., 3+1+1 structures) as automatic borrower rights when debt yield hurdles and fresh rate caps apply.
- **WHEN:** Planning hold periods and exit timelines around 2-to-3-year CRE CLO bridge loans that advertise two 1-year extension options.
- **WHY:** Each extension option is strictly gated behind passing a lender debt yield covenant and purchasing a new interest rate cap; if NOI lags, the extension locks shut and converts immediately into a principal curtailment demand or maturity default.
- **PROOF:** The REIT Files traces 2022 three-year CRE CLO bridge notes with two one-year extensions expiring in late 2026, showing that failing the extension debt yield test forces borrowers to either wire a principal paydown via an LP capital call or lose the asset. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-342` — cre_agency_effective_rent_underwriting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size permanent refinance proceeds on asking rents or 5-year pro-forma projections when competing complexes offer concessions like 2 months free rent.
- **WHEN:** Forecasting stabilized NOI and agency refinance proceeds in high-supply apartment submarkets where new deliveries use move-in concessions.
- **WHY:** Concessions reduce effective collected rent far below headline asking rent, and because agency underwriters size debt directly off trailing 90-day deposited cash, inflated pro-forma NOI overstates maximum loan proceeds and causes last-minute refinance shortfalls.
- **PROOF:** The REIT Files notes that two months free rent offered by competing new Sunbelt supply cuts actual collected cash by 16%, and agency underwriters (Fannie Mae and Freddie Mac) discard rosy 5-year decks to size loans strictly off trailing 90-day bank deposits. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-343` — cre_multifamily_io_refinance_math (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT count on full-term interest-only (IO) permanent financing to bridge an 80% bridge refinance gap or assume IO is granted to stretched buildings.
- **WHEN:** Modeling permanent debt takeouts for over-levered bridge loans by toggling full-term interest-only amortization in the refinance tab.
- **WHY:** Even if an IO waiver were granted, the ~10-point leverage bump cannot close an 80%-to-57% proceeds gap, and institutional lenders withhold full-term IO from borderline coverage assets, forcing principal amortization (7.6%+ annual constant at 6.6%) that shrinks proceeds further.
- **PROOF:** The REIT Files calculates that at 6.6% permanent debt, full-term IO removes principal amortization and restores roughly 10 leverage points (lifting ~57% proceeds to ~67%), which still leaves a 13-point cash shortfall on an 80% bridge loan—and lenders reserve IO for lower-leverage buildings. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-353` — multifamily_bridge_debt_structuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER finance Class B or C value-add apartment acquisitions with short-term (2-to-3-year) monthly-floating bridge debt without interest rate caps or fixed-rate protection.
- **WHEN:** When acquiring working-class multifamily properties during low-rate environments where rent growth is naturally capped at a few percent per year.
- **WHY:** Debt service reprices upward every month with market rates while Class B/C tenant rents can only adjust slowly on annual leases, compressing cash flow spread to zero and turning properties cash-flow negative—as happened to Applesway's 3,200 Houston units when interest costs roughly doubled by an extra $10M/year on $229M of Arbor Realty Trust bridge loans.
- **PROOF:** Cashflow Anatomy ('How One Man Lost 3,200 Apartments in a Single Morning') autopsy of Applesway Investment Group's four 2021-2022 Houston complexes (Timber Ridge, The Reserve at Westwood, Redford Apartments, Heights at Post Oak). ([source](https://www.youtube.com/watch?v=yRr9z1RVWr0))

### `REAL-362` — cre_special_servicing_workouts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow a troubled multifamily loan to sit unresolved in special servicing expecting a silent recovery, and DO NOT wait for a foreclosure filing before recognizing LP equity impairment.
- **WHEN:** When a commercial mortgage enters special servicing and the borrower is negotiating extensions, paydowns, or handbacks.
- **WHY:** Every month in special servicing stacks workout fees, legal bills, and default interest directly onto the loan payoff while trustees sweep property rents straight into lockboxes and order updated market appraisals—so by the time passive LPs receive an email halting quarterly distributions, equity is already severely eroded.
- **PROOF:** The REIT Files ('Why Apartment Syndications Trigger Surprise LP Capital Calls') analysis of special servicing (at 11.49% and Trepp apartment index at 8.04%), lockbox rent sweeps, stacked workout/legal/default-interest charges, and halted LP distribution emails. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-368` — str_platform_api_enforcement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER scale urban whole-apartment STR arbitrage on the assumption that cities lack enforcement headcount to police illegal units
- **WHEN:** Operating sub-30-day unhosted apartment rentals in major municipalities introducing host-registry ordinances
- **WHY:** Modern STR laws shift enforcement upstream to booking platforms via mandatory API verification against city registries, instantly blocking payment processing for every non-resident or unpermitted arbitrage listing without needing door-to-door inspectors.
- **PROOF:** NYC Local Law 18 (enforced Sept 2023) required OSE host residency/presence registration and forced Airbnb, Vrbo, and Booking.com to validate registration IDs via city API before processing bookings, collapsing active NYC listings from 20,000+ and outlawing unhosted arbitrage. ([source](https://www.legal500.com/intelligence/united-states/real-estate-and-construction/goodbye-to-airbnb-in-nyc))

### `REAL-370` — jv_joint_several_insolvency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enter an unincorporated EPC joint venture with joint-and-several owner liability unless partner default step-in rights and ring-fenced credit backstops are contractually locked
- **WHEN:** Forming a multi-contractor consortium or unincorporated joint venture to deliver a full-wrap fixed-price megaproject
- **WHY:** Joint-and-several liability allows the owner to compel any single solvent partner to perform 100% of an insolvent partner's unfinished scope and absorb its liquidated damages, while the bankruptcy automatic stay blocks termination and reduces the solvent partner's indemnity claims against the debtor to cents-on-the-dollar unsecured claims.
- **PROOF:** In the CCZJV consortium for Golden Pass LNG, Zachry Industrial's May 2024 Chapter 11 automatic stay halted payments and left solvent partners Chiyoda and CB&I exposed to 100% completion obligations until a July 2024 court-approved settlement restructured scope. ([source](https://www.bankruptcydata.com/feeds/blog/zachry-bankruptcy))

### `REAL-373` — mechanics_lien_double_payment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER disburse progress payments to a general contractor without obtaining statutory unconditional lien waivers from lower-tier subcontractors and material suppliers or issuing joint checks
- **WHEN:** Funding private construction draws where a prime contractor subcontracts labor and material procurement down multiple tiers
- **WHY:** If an upstream GC diverts a paid draw or files bankruptcy before paying lower-tier trades, the statutory lien attaches to the owner's land rather than the GC's estate, leaving the owner paying a second time to clear title and satisfy construction lenders.
- **PROOF:** U.S. mechanic's lien statutes allow unpaid subcontractors and suppliers to foreclose directly on the improved real property even after the owner has paid the general contractor in full, legally forcing the owner to pay twice for the same work. ([source](https://stimmel-law.com/articles/mechanics-liens-and-danger-paying-same-thing-twice/))

### `REAL-374` — franchise_footprint_inflation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow multi-unit fitness franchisees to sign commercial leases 20%-30% larger than the franchisor's standardized prototype square footage.
- **WHEN:** Expanding boutique group-training franchises whose unit-level EBITDA model assumes standardized build-out CapEx and capped occupancy rent.
- **WHY:** Boutique class throughput is capped by daily schedule slots and coach bandwidth rather than extra floor area; expanding box size by 20%-30% inflates permanent rent and build-out debt without increasing per-class AUV, destroying debt-service coverage.
- **PROOF:** Chapter 11 court filings for 30+ unit F45 franchisee Mad Fitness Group revealed that building studios 20%-30% larger than standard F45 formats inflated build-out and rent costs until units could not service leases, triggering mass closures. ([source](https://athletechnews.com/f45-franchisee-mad-fitness-group-files-for-chapter-11-bankruptcy/))

### `REAL-375` — liquid_cooling_retrofit_fitout_economics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER buy legacy 5-to-15 kW air-cooled data centers expecting cheap liquid-cooling retrofits or high-margin fit-out fees
- **WHEN:** When converting legacy colocation or mining shells to closed-loop direct-to-chip liquid cooling for high-density GPUs
- **WHY:** Tenant fit-out installations run near-zero gross margins (~5%) while gutting older power/cooling plants generates asset-abandonment write-downs, and any liquid-cooling supply-chain slip pushes back Ready-for-Service dates, delaying lease revenue and triggering securities/SLA claims.
- **PROOF:** Pari Passu notes 5-15 kW air-cooled halls lack the power, cooling, and floor architecture for 50-100+ kW AI racks without major rebuilds; Applied Digital's Q1 FY26 Form 8-K shows $25.0M cost of revenue on $26.3M HPC fit-out revenue (~4.9% gross margin) plus $1.8M asset-abandonment losses, and AI Realist notes CoreWeave suffered a Feb 2026 securities suit and 34% stock drop over third-party build delays. ([source](https://www.sec.gov/Archives/edgar/data/1144879/000114487925000068/apldq126earningsrelease.htm))

### `REAL-376` — rating_agency_split_data_center_abs (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER price data center ABS/CMBS refinancing assuming Moody's Aaa senior spreads will survive rating-agency convergence
- **WHEN:** When issuing or refinancing data center ABS/CMBS tranches reliant on AAA-restricted pension and insurance buyers
- **WHY:** A multi-notch methodology gap between Moody's (Aaa) and S&P (A+ cap) artificially widens the buyer base; if Moody's or Fitch converges downward to embed tenant capex-cycle and GPU obsolescence risks, AAA-mandated buyers must dump or refuse refinancings.
- **PROOF:** AI Realist (Feb 2026) documents Moody's first Aaa data center ABS ($830M Compass Datacenters at SOFR+120 bps) diverging sharply from S&P's sector-wide A+ cap on data center ABS ($34.4B cumulative across 69 deals; QTS junior notes 23x oversubscribed) while Fitch launched a consultation to incorporate GPU obsolescence into ratings. ([source](https://www.airealist.ai/p/two-markets-one-asset-the-gpu-debt))

### `REAL-379` — cmbs_bad_boy_carveouts (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave "unpermitted indebtedness" or "unauthorized transfer or encumbrance" full-recourse carve-outs open-ended without explicit exclusions for contested mechanic's liens, bonded statutory liens, and ordinary trade payables.
- **WHEN:** Negotiating non-recourse carve-out guaranties on value-add, construction-heavy, or high-TI office, mall, and hotel properties.
- **WHY:** Distressed note buyers routinely argue that unpaid contractor mechanic's liens or routine vendor debts constitute prohibited "transfers" or "indebtedness" triggering full loan recourse rather than actual-loss indemnification, forcing protracted litigation to defend personal net worth.
- **PROOF:** In CP III Rincon Towers, Inc. v. Cohen (S.D.N.Y. 2014), the successor lender on a $110 million non-recourse loan sued sponsor Richard D. Cohen for full personal recourse over contractor mechanic's liens and HOA debts before Judge Batts granted summary judgment narrowing the carve-out text. ([source](https://www.friedfrank.com/uploads/siteFiles/Publications/Light%20On%20The%20Horizon%20For%20'Bad%20Boy'%20Guarantors.pdf))

### `REAL-380` — mezzanine_ucc_foreclosure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume mezzanine debt carries a multi-year judicial foreclosure runway or that a court will invalidate restrictive Intercreditor "Qualified Transferee" auction rules under UCC § 9-610(b).
- **WHEN:** Layering mezzanine financing atop a CMBS senior mortgage where the property-owning LLC membership interests are pledged under UCC Article 9.
- **WHY:** Pledged LLC equity is personal property subject to non-judicial UCC Article 9 foreclosure in weeks, and New York courts strictly enforce Intercreditor "Qualified Transferee" bidder gates that lock out undercapitalized buyers and wipe out sponsor equity rapidly.
- **PROOF:** On January 27, 2026, in WWP Mezz LLC v. WWP Mezz Investment Company LLC (Worldwide Plaza), Justice Andrea Masley (N.Y. Sup. Ct. Commercial Division) vacated a TRO and denied SL Green's injunction, ruling that restricting UCC auction bidders to Intercreditor "Qualified Transferees" was commercially reasonable under UCC § 9-610(b). ([source](https://www.whiteandwilliams.com/resources-alerts-Court-Denies-Injunction-in-Battle-of-Titans-of-New-York-Real-Estate-and-Allows-UCC-Sale-of-Pledged-Equity-Interests-to-Proceed))

### `REAL-381` — intercreditor_agreements (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER buy or underwrite a junior mezzanine loan assuming you can execute a UCC equity foreclosure without first curing all senior CMBS defaults or paying off an accelerated senior mortgage.
- **WHEN:** Pricing or enforcing remedies on a distressed mezzanine tranche subordinated to a senior CMBS trust under a standard Intercreditor Agreement.
- **WHY:** Unambiguous Intercreditor Agreement cure-all conditions (such as Section 6(d) gates) give senior special servicers injunction power to block any UCC equity sale until the mezzanine lender pays off accelerated senior debt in full.
- **PROOF:** In Bank of America, N.A. v. PSW NYC LLC (N.Y. Sup. Ct. 2010, Stuyvesant Town-Peter Cooper Village), the court enjoined mezzanine lenders from proceeding with a UCC foreclosure sale until they cured senior defaults and paid off the accelerated senior mortgage as required by the Intercreditor Agreement. ([source](https://www.akingump.com/a/web/6792/aogQV/100929_real_estate_alert_ny_court_ruling_binds.pdf))

### `REAL-382` — cmbs_special_servicing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model recovery on a distressed office CMBS or SASB loan by deducting only brokerage costs from gross liquidation proceeds while ignoring compounding servicer advances, workout fees, and Appraisal Reduction Amounts.
- **WHEN:** Evaluating note payoffs, bond recoveries, or distressed equity buyouts on CMBS loans entering prolonged special servicing.
- **WHY:** Under CMBS PSAs, master/special servicer P&I and property advances, advance interest, and 1%–2% liquidation or workout fees sit senior to AAA Class A principal in the waterfall, eroding tens of millions from sale proceeds and destroying even senior-tranche principal.
- **PROOF:** In the May 2024 liquidation of 1740 Broadway (621,000 SF NYC office; $308M SASB loan originally appraised at $605M), $179.5M ($289/SF) gross sale proceeds lost $62.3M to special servicing workout fees, servicer advances, and expenses, leaving $117.2M for $157.5M Class A bonds—a $40.3M (25.6%) loss severity on AAA-originated paper. ([source](https://cred-iq.com/blog/2024/05/31/ratings-remorse-an-inside-look-into-the-191-million-loss-of-the-aaa-nyc-office-tower/))

### `REAL-384` — office_cash_traps (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on headline in-place DSCR in a CMBS office loan without modeling "major tenant" cash-trap triggers that sweep 100% of excess cash flow 12–18 months before lease expiration.
- **WHEN:** Acquiring or refinancing multi-tenant office buildings with concentrated rollover (>20% GLA or single full-floor anchor tenants).
- **WHY:** Cash management sweeps lock up 100% of excess cash in lender TI/LC escrows the moment a major tenant gives non-renewal notice or goes dark, starving equity cash flow precisely when the landlord must fund massive TIs, leasing commissions, and free rent to re-tenant.
- **PROOF:** Fitch CMBS Large Loan Rating Criteria require structural cash traps capturing 100% of excess cash flow upon DSCR degradation or major-tenant go-dark/non-renewal events until stabilized DSCR recovers (e.g., two consecutive quarters) and replacement tenants take occupancy, while normalizing office TI/LC outlays in sustainable NCF. ([source](https://assets.fitchratings.com/downloadFile?slug=structured-finance/cmbs-large-loan-rating-criteria-07-07-2021&reportType=report&sfReport=false))

### `REAL-385` — cre_clo_rate_caps (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite floating-rate CRE CLO or transitional bridge debt assuming an initial interest rate cap renews at origination pricing or runs coterminous with loan maturity.
- **WHEN:** Financing or extending floating-rate SOFR bridge/CRE CLO loans on transitional office, hotel, or value-add assets.
- **WHY:** When short-dated rate caps expire mid-term in a high-volatility rate cycle, servicers demand cash escrows for vastly more expensive replacement caps; sponsors unable to fund the escrow breach extension covenants or absorb +200 bps debt-service spikes that drive DSCR below 1.0x.
- **PROOF:** CRED iQ's study of ~700 CRE CLO loans ($30B+ notional) found 40% of rate caps expired prior to loan maturity while uncapped note rates jumped ~200 bps above capped effective rates as SOFR rose from ~0.5% to ~4.5%; KBRA's 2026 CRE CLO study (6,919 loans, 227 deals) documented a 22.9% cumulative distress rate (44.2% for 2022 vintages; 34.4% lodging, 26.2% office). ([source](https://cred-iq.com/blog/2023/03/23/cre-clo-interest-rate-cap-agreements-risks-and-opportunities/))

### `REAL-386` — mall_cotenancy_clauses (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite enclosed mall or lifestyle-center inline NOI as independent of anchor dark clauses without modeling the cascading percentage-rent switches and kick-out rights triggered by co-tenancy failures.
- **WHEN:** Acquiring, lending on, or redeveloping multi-anchor shopping centers where department stores occupy key anchor boxes.
- **WHY:** When a single anchor files Chapter 11, rejects its lease, and goes dark past the cure window, dozens of inline tenants simultaneously convert fixed rent to low percentage-of-sales rent or exercise termination kick-outs, turning one anchor loss into a portfolio-wide NOI collapse.
- **PROOF:** In its FY2020 Form 10-K prior to its June 2021 Chapter 11 filing, Washington Prime Group disclosed that anchor store closures triggered widespread inline co-tenancy claims reducing fixed minimum rents and expense reimbursements and enabling early tenant store closures across its malls. ([source](https://www.sec.gov/Archives/edgar/data/1594686/000159468621000006/wpg-20201231.htm))

### `REAL-388` — ground_lease_resets (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER acquire or finance a commercial leasehold facing a 20-to-25-year Fair Market Value (FMV) ground-rent reset whose valuation clause leaves "as if vacant and unimproved" vs. "encumbered by existing building/subleases" undefined.
- **WHEN:** Underwriting leasehold office towers, urban hotels, or retail centers approaching a scheduled FMV land-rent reset.
- **WHY:** Ambiguous FMV reset clauses—where New York and California courts apply opposite presumptions on ignoring vs. including lease encumbrances—can double or triple ground rent overnight, wiping out leasehold equity and trapping the asset in multi-year appraisal litigation.
- **PROOF:** In Vornado Realty Trust's 25-year ground-rent reset dispute at Manhattan's PENN 1 (Korpenn LLC v. One Penn Plaza LLC), ambiguous appraisal treatment of a disputed retail sublease and zoning produced divergent valuations ($15M vs. $20M+ annually) before the NY Supreme Court vacated the appraisal award for appearance of impropriety. ([source](https://www.morrisoncohen.com/siteFiles/files/Value%20Based%20Rent%20Resets.pdf))

### `REAL-390` — hotel_pip_franchise_defaults (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER size hotel CapEx solely around a 4% CMBS FF&E reserve while ignoring brand-mandated Property Improvement Plans (PIPs) and binding-arbitration liquidated-damages acceleration on flag termination.
- **WHEN:** Acquiring, refinancing, or renewing flagged hotels under Marriott, Hilton, Wyndham, or Choice franchise agreements.
- **WHY:** Mid-term, renewal, or transfer PIPs routinely exceed 4% FF&E escrows by millions ($8k–$25k+/key); deferring the PIP triggers brand termination—destroying loyalty/GDS RevPAR—while mandatory FAA arbitration locks in accelerated 3–5 year royalty liquidated damages.
- **PROOF:** Third Circuit enforcement precedent documented by Lathrop GPM confirms federal courts routinely uphold binding arbitration awards granting franchisors (e.g., Wyndham, Choice) accelerated liquidated damages and unpaid fees when franchisees default on brand standards/PIPs, blocking statutory limitation defenses waived outside arbitration. ([source](https://www.lathropgpm.com/insights/third-circuit-confirms-arbitration-award-ruling-franchisee-had-waived-statutory-and-contractual-limitations-arguments/))

### `REAL-392` — hotel_fiduciary_agency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER execute a branded Hotel Management Agreement allowing the operator to retain undisclosed centralized purchasing rebates or vendor markups under the guise of an arm's-length vendor program.
- **WHEN:** Structuring or auditing group-purchasing, centralized shared-service charges, and vendor rebate clauses in branded HMAs.
- **WHY:** Under the Woolley v. Embassy Suites and 2660 Woodley Road agency doctrine, a hotel manager is a fiduciary agent—exposing the operator to fiduciary-breach damages for undisclosed kickbacks while preserving the owner's raw legal power to revoke agency and lock out the manager overnight.
- **PROOF:** In 2660 Woodley Road Joint Venture v. ITT Sheraton Corp., 369 F.3d 732 (3d Cir. 2004), the Third Circuit affirmed breach-of-fiduciary-duty liability against Sheraton for secretly retaining vendor rebates and surcharges under its Sheraton Purchasing Resource program, reinforcing common-law agency duties in HMAs. ([source](https://caselaw.findlaw.com/court/us-3rd-circuit/1111178.html))

### `REAL-393` — self_storage_ecri_rate_wars (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite new self-storage lease-ups or acquisitions using public REIT "average rent per occupied square foot" when oversupply rate wars have pushed introductory street/web rates 25%–35% below in-place rents.
- **WHEN:** Underwriting greenfield self-storage lease-ups or value-add acquisitions in high-supply MSAs against stabilized REIT comps.
- **WHY:** REITs hold 92%+ occupancy by slashing web move-in rates as a loss-leader funnel while harvesting annual ECRIs from sticky legacy tenants; a new lease-up has zero legacy tenant base to reprice and burns cash for years filling units at 34%-discounted street rates while high-paying tenants roll down on churn.
- **PROOF:** Extra Space Storage's FY2025 Form 10-K (1,804 same-store properties) reported $19.91/SF average annual rent per occupied sq ft vs. $13.16/SF on new leases (~34% move-in discount); TractIQ Q3 2024 REIT tracking likewise recorded Extra Space advertised rates down -59.9% vs. -4.2% occupied rent, and $121 move-in vs. $175 move-out rates (~30% roll-down). ([source](https://selfstoragecost.com/extra-space-storage-cost))

### `REAL-396` — florida_aob_statutory_ban (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite storm-restoration collections on post-loss Assignment of Benefits (AOB) or insurer fee-shifting in Florida
- **WHEN:** Designing intake agreements, claim-collection workflows, or working-capital models for Florida roofing and water-mitigation contractors
- **WHY:** SB 2-A completely prohibits AOBs on property policies issued or renewed on or after January 1, 2023 and eliminates one-way attorney's fees, removing third-party litigation leverage against slow carriers; even on legacy pre-2023 policies under Fla. Stat. § 627.7152, omitting a written itemized estimate, 14-day cancellation notice, or statutory warnings invalidates the assignment and triggers summary judgment for lack of standing.
- **PROOF:** Florida SB 2-A (Dec 2022) banned property insurance AOBs for policies issued or renewed on or after Jan 1, 2023 and repealed one-way attorney's fees; Fla. Stat. § 627.7152 strictly voids non-compliant pre-2023 assignments. ([source](https://www.myfloridacfo.com/docs-sf/consumer-services-libraries/consumerservices-documents/understanding-coverage/consumer-guides/english---assignment-of-benefits.pdf))

### `REAL-401` — split_lot_procurement (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER annul a general-contractor tender to split a megaproject into dozens of trade lots without pushing the completion date and rebuilding owner interface-integration capacity.
- **WHEN:** When general-contractor bids exceed budget estimates on a complex multi-system facility and the owner considers self-managing trade packages (Eigenregie).
- **WHY:** Splitting into dozens of smaller unit-rate lots lowers initial bid contingencies only by shifting all interface, coordination, and detailed-design risks back onto an unprepared owner, triggering stop-and-go claims and concurrent design-build rework across every trade boundary.
- **PROOF:** Berlin Brandenburg Airport (BER) postmortem (Hertie School WP, 2014): on 9 Oct 2007 FBB annulled the terminal GC tender (~€1.0B bids vs €630M estimate) hoping to save €350M, then split into 7 and later ~35 lots without shifting the 31 Oct 2011 opening date despite Drees & Sommer warning in Nov 2008 of 12-18 month delays. ([source](https://www.hertie-school.org/fileadmin/2_Research/2_Research_directory/Research_projects/Large_infrastructure_projects_in_Germany_Between_ambition_and_realities/3_WP_BER_Flughafen_Berlin_Brandenburg.pdf))

### `REAL-403` — board_assurance_reporting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER route independent project-control and schedule-risk reports to the supervisory board through executive project management instead of direct unedited channels.
- **WHEN:** When structuring governance reporting lines between external cost/schedule controllers, delivery executives, and a political or non-executive board.
- **WHY:** Delivery executives facing political opening dates fire or silence pessimistic controllers and selectively release only compliant memos, leaving the governing board blind to systemic schedule collapse until days before commissioning.
- **PROOF:** Berlin Brandenburg Airport (BER) parliamentary testimony (Hertie School WP, 2014): Drees & Sommer was terminated after warning in Nov 2008 that the 2011 opening/cost was illusory; successor WSP/CBP testified on 23 Jan 2013 it never reported directly to the FBB supervisory board, only via FBB management, which withheld pg bbi's Feb 2010 impossibility letter until cancelling opening on 8 May 2012. ([source](https://www.hertie-school.org/fileadmin/2_Research/2_Research_directory/Research_projects/Large_infrastructure_projects_in_Germany_Between_ambition_and_realities/3_WP_BER_Flughafen_Berlin_Brandenburg.pdf))

### `REAL-411` — unvented_roof_assemblies (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER insulate cold-climate unvented roof decks purely with vapor-permeable open-cell spray foam without exterior rigid insulation or Class II vapor control.
- **WHEN:** Cathedralized or unvented "hot roof" attics in IECC Climate Zones 5 and higher subjected to winter indoor heating and buoyant moisture accumulation.
- **WHY:** Open-cell spray foam is vapor-permeable, allowing warm moist indoor air to rise by thermal buoyancy to the ridge and diffuse straight through the foam onto freezing roof sheathing, where winter condensation and ping-pong water cycling rot OSB/plywood along the roof peak.
- **PROOF:** Building Science Corporation and IRC R806.5 cold-climate unvented roof guidelines warn against pure open-cell spray foam against cold OSB/plywood decks in Climate Zones 5+, requiring at least 50% or more of total roof R-value from air-impermeable insulation (such as closed-cell foam or exterior rigid board). ([source](https://buildingscience.com/sites/default/files/migrate/pdf/BA-1312_Application%20of%20Spray%20Foam%20Insulation%20Under%20Roof%20Sheathing.pdf))

### `REAL-413` — exterior_cladding_drainage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER specify face-sealed, non-drained Exterior Insulation and Finish Systems (EIFS) over moisture-sensitive wood framing or OSB/gypsum sheathing.
- **WHEN:** Wood-framed residential or light-commercial walls in rainy climates relying exclusively on exterior caulked joints as a "perfect barrier" against water intrusion.
- **WHY:** Field-applied caulking around windows and penetrations inevitably develops hairline breaches; face-sealed EIFS admits bulk rainwater through micro-cracks while blocking downward drainage and outward drying, trapping water inside the wall cavity to rot OSB sheathing and framing while the outer stucco appears pristine.
- **PROOF:** A 1995 AIA task force investigation in Wilmington, North Carolina uncovered widespread hidden sheathing rot behind hundreds of EIFS homes, sparking nationwide class-action lawsuits against Dryvit, Sto, and Senergy and billions of dollars in remediation and property devaluation (BSC BSD-146). ([source](https://www.constructionrisk.com/2011/02/mold-related-construction-defect-claims-who-is-liable-for-alleged-damage-caused-by-exterior-insulation-finishing-systems-%E2%80%9Ceifs%E2%80%9D/))

### `REAL-417` — concrete_rehabilitation_and_durability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT install sand setting beds, new pavers, or unengineered planter boxes over an aging flat-plate deck without re-verifying original punching-shear capacity and rebar section loss.
- **WHEN:** During waterproofing rehabilitations or landscaping upgrades on coastal concrete slabs exhibiting historic cracking, efflorescence, and persistent garage ceiling leaks.
- **WHY:** Retaining old quarry tile under new membranes, sand beds, and pavers adds unbudgeted dead load while trapped chloride-laden water corrodes top-mat reinforcement over high-moment column capitals, eroding already thin safety margins to failure.
- **PROOF:** Champlain Towers South collapse (2021): NIST NCST documented a 1996 pool-deck rehabilitation that left legacy quarry tile beneath a new waterproofing membrane, sand setting bed, and pavers alongside unpermitted palm-tree planters, compounding variable chloride corrosion of top-mat rebar until pool-deck punching-shear margins reached zero in June 2021. ([source](https://www.nist.gov/disaster-and-failure-studies/video-transcript-nists-technical-findings-ncst-investigation-june-24))

### `REAL-424` — deep_excavation_temporary_works (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design temporary deep-excavation retaining walls and strutting to lower factors of safety than permanent works or split part-designs without an independent Temporary Works Coordinator
- **WHEN:** When planning braced deep excavations (>15m) in soft marine clay adjacent to live highways, utilities, or occupied structures
- **WHY:** Treating temporary earth-retention as second-class design allows independently designed diaphragm walls, steel strut-waler joints, and grout slabs to harbor mismatched tolerances and low safety margins, causing progressive brittle buckling when lateral marine-clay pressures peak.
- **PROOF:** Nicoll Highway Collapse (Singapore MRT Circle Line C824, April 20, 2004): a 33m-deep braced excavation in marine clay collapsed across a 110m length (100m x 130m crater), killing 4 workers and severing three 66kV cables and a gas main; the MOM Committee of Inquiry (Interim Report, Sept. 2004) found unclear temporary-works safety factors across separately designed diaphragm wall, steel strutting, and JGP slabs and mandated temporary-works safety factors not less than permanent works plus a dedicated Temporary Works Coordinator. ([source](https://www.nas.gov.sg/archivesonline/data/pdfdoc/2004091398-MOM.pdf))

### `REAL-425` — deep_excavation_temporary_works (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extrapolate jet grout pile (JGP) slabs or floating cofferdam retaining concepts to unprecedented excavation depths without full BS EN 12716 testing and increased safety factors
- **WHEN:** When adopting novel ground-improvement or retaining systems (JGP slabs, floating cofferdams) beyond prior depth/soil envelopes
- **WHY:** Jet-grouted soilcrete quality degrades nonlinearly at extreme overburden depths where column overlap, grout continuity, and stiffness cannot match shallow empirical assumptions, leaving the toe of a floating cofferdam unbraced against basal heave and wall kick-out.
- **PROOF:** Nicoll Highway Collapse (2004 MOM COI Interim Report, Section 2 & 3.1): contractor NLCJV deployed a novel floating cofferdam concept and two layers of Jet Grout Pile (JGP) slabs in the deepest excavation in marine clay in Singapore (33m deep, 15-20m wide); post-collapse testing of recovered JGP cores and weldments led the COI to mandate rigorous independent review and BS EN 12716:2001 jet-grouting supervision whenever known geotechnical methods are extended beyond normal depth ranges. ([source](https://www.nas.gov.sg/archivesonline/data/pdfdoc/2004091398-MOM.pdf))

### `REAL-426` — deep_excavation_temporary_works (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER substitute numerical back-analysis or copy-pasted rectifications from adjacent shafts for a full engineering design review when retaining-wall monitoring exceeds trigger levels
- **WHEN:** When inclinometer deflections or strut-load instrumentation exceed design assumptions during staged deep excavation
- **WHY:** Fitting soil parameters post-hoc via back-analysis or copying fixes from dissimilar wall/soil zones masks systematic capacity loss, and unverified strut-load readings from unqualified monitoring staff blind senior management to imminent strut-waler failure until catastrophic cave-in.
- **PROOF:** Nicoll Highway Collapse (2004 MOM COI Interim Report, Para. 10(g)-(h) & 34): NLCJV and LTA mechanistically adopted corrective measures from other worksites (Launch Shaft 2, Boulevard Siding) without accounting for differing diaphragm-wall and soil conditions, and misapplied "back analysis" in place of a proper engineering review when instruments breached review levels—while "specialist" personnel lacking basic knowledge produced erroneous critical strut-load readings relied upon until total collapse. ([source](https://www.nas.gov.sg/archivesonline/data/pdfdoc/2004091398-MOM.pdf))

### `REAL-436` — ground_lease_resets (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER acquire an office leasehold encumbered by steep stepped ground-rent resets without stress-testing fee-simple NOI compression and partner insolvency
- **WHEN:** When fixed ground-lease escalations consume rising shares of gross office rent while co-investing sponsors face parent-level liquidity distress or occupancy erosion
- **WHY:** Ground rent sits senior to all leasehold debt and equity with zero NOI elasticity; once building cash flow or sponsor liquidity fails to cover fixed monthly ground rent, lease termination strips 100% of the lessee's equity and improvements back to the fee owner in weeks.
- **PROOF:** Cooper Union's Sept. 27, 2024 presidential update confirmed R&S Chrysler LLC (RFR), ground lessee of the Chrysler Building since 2019 on Cooper's 1902 land asset, stopped making monthly ground lease payments in 2024, triggering Cooper Union's Sept. 13, 2024 termination notice effective Sept. 27, 2024 and direct takeover of tenant rent collection via Cushman & Wakefield. ([source](https://cooper.edu/about/presidents-messages/update-chrysler-building))

### `REAL-008` — electrical_code (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT calculate conduit fill for multiconductor NM cable using standard NEC Chapter 9 single-conductor wire tables.
- **WHEN:** Sizing electrical conduit for two-or-more-conductor cables (NM-B, optical fiber, or flexible cord) under NEC Chapter 9.
- **WHY:** Multiconductor cables are omitted from standard Chapter 9 conductor tables; summing individual internal conductors rather than treating the full cable jacket's actual dimensions as a single conductor underestimates cross-sectional fill and creates an overfilled, non-compliant raceway.
- **PROOF:** Quotes NEC Chapter 9 Tables Notes (5) and (9): actual dimensions must be used for unlisted multiconductor cables, and a multiconductor cable of two or more conductors must be treated as a single conductor for percentage conduit fill area. ([source](https://diy.stackexchange.com/a/31150))

### `REAL-010` — electrical_diagnostics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume that all dead circuits caused by a single lost hot pole will appear on only one physical side (left vs. right column) of a residential breaker panel.
- **WHEN:** Mapping dead breakers in a standard split-phase residential panel (outside of legacy Pushmatic panels) to diagnose a lost utility leg.
- **WHY:** Standard residential panels alternate the two hot busbars row-by-row across both columns rather than dedicating left to one pole and right to the other, so a single open service pole disables alternating rows on both sides and misleads diagnosticians into ruling out a lost pole.
- **PROOF:** Answer explains that presuming left and right are the two poles "is only true on a Pushmatic panel," whereas most residential panels interleave poles down both columns so dead breakers span both sides. ([source](https://diy.stackexchange.com/a/184022))

### `REAL-011` — electrical_installation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT orient wall electrical receptacles with the ground pin facing down when local code permits ground-pin-up installation and cords may sit partially unplugged or exposed to falling conductive objects.
- **WHEN:** Installing or inspecting grounded electrical outlets where plugs may be partially seated or objects may drop onto them (subject to local code orientation mandates).
- **WHY:** With the ground pin at the bottom, an object falling or dropped onto a partially inserted plug contacts the live/neutral prongs above it before reaching the ground pin, creating a direct electric shock hazard.
- **PROOF:** DIY StackExchange electrical answer notes that installing the ground pin facing up ensures that if someone falls or drops something onto a plug that is not securely plugged in, it strikes the ground pin first, eliminating the shock risk present when hot/neutral prongs sit on top. ([source](https://diy.stackexchange.com/a/8231))

### `REAL-016` — plumbing_hydraulics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT install the spiral rubber insert inside a toilet supply inlet upside down (with its nub facing upward).
- **WHEN:** Reassembling a toilet tank supply line and fill inlet after disconnecting the supply hose.
- **WHY:** The insert serves as a check-style backflow preventer whose sealing relies on gravity and reverse pressure seating the downward-facing nub onto the inlet pipe; inverting it prevents seating and allows tank water to siphon back into potable supply lines during pressure loss or shutoff.
- **PROOF:** Answer specifies: "Note the nub on the 'top', that should actually go down. Gravity and back pressure seats it on the inlet pipe to try to prevent tank water from backing up into the supply lines if there's a pressure loss or shutoff." ([source](https://diy.stackexchange.com/a/175432))

### `REAL-017` — plumbing_hydraulics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit the rubber spiral insert from a toilet supply inlet simply because the toilet refills faster and operates without leaks after reassembly.
- **WHEN:** Servicing an automatic toilet fill valve connected to pressurized residential water supply lines.
- **WHY:** Automatic toilet fill valves close abruptly against flowing water's inertia; discarding the insert removes both flow limiting (increasing fluid inertia) and rubber compressibility inside an incompressible water column, converting shutoff momentum into destructive water hammer forces.
- **PROOF:** Answer explains that removing the insert makes the toilet flow faster but far more susceptible to water hammer because automatic valves snap shut faster than humans against fluid inertia, and the rubber component provides compressibility in an incompressible medium to damp shock. ([source](https://diy.stackexchange.com/a/175432))

### `REAL-018` — plumbing_pipe_threads (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assemble National Pipe Straight (NPS / MNPS / FNPS) threaded joints dry without a thread seal agent, or choose sealant identically to tapered NPT joints.
- **WHEN:** Mating National Pipe Straight (MNPS/FNPS) male and female threaded fittings in plumbing assemblies.
- **WHY:** Unlike tapered NPT (1/16 taper) or interference-deforming NPTF/NPSF fuel threads, NPS threads are parallel with no taper and do not deform to form a mechanical seal, leaving open leak paths unless sealed with an agent suited for non-tapered threads.
- **PROOF:** DIY StackExchange plumbing thread guide specifies that NPS lacks NPT's 1/16 (3/4" per foot) taper, so a thread seal agent is mandatory and must be selected differently due to the absence of taper. ([source](https://diy.stackexchange.com/a/21137))

### `REAL-019` — plumbing_pipe_threads (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume standard National Pipe Thread (NPT / MNPT / FNPT) connections will always seal dry without a thread seal agent.
- **WHEN:** Assembling standard tapered NPT (1/16 or 3/4" per foot) plumbing joints that are not machined to NPTF/NPSF dryseal deformation tolerances.
- **WHY:** Even though NPT taper often tightens into a seal, mated NPT threads can retain slight helical gaps between the major and minor thread diameters that leak fluid or gas unless filled by a thread seal agent.
- **PROOF:** DIY StackExchange plumbing answer distinguishes NPT from deformation-sealing NPTF/NPSF threads, noting that mated NPT threads may still contain slight gaps between their major and minor diameters requiring a thread seal agent. ([source](https://diy.stackexchange.com/a/21137))

### `REAL-020` — plumbing_sealing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wrap PTFE (Teflon) thread seal tape anti-clockwise (against the tightening rotation of the mating nut/fitting) or apply fewer than two layers.
- **WHEN:** Applying PTFE thread seal tape to male pipe threads prior to threading on a female fitting or nut.
- **WHY:** Wrapping opposite to the tightening direction puts the free tape edge against the rotational friction of the mating fitting, causing the fitting to peel and bunch the tape off the threads instead of pulling it tighter into the thread valleys.
- **PROOF:** DIY StackExchange plumbing guide reports that wrapping clockwise—with the tightening action of the nut—tightens the tape around the thread for at least 2–4 layers, whereas wrapping anti-clockwise makes the tape bunch up and come away. ([source](https://diy.stackexchange.com/a/2822))

### `REAL-029` — structural_framing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT nail a structural twist strap or beam connector through an intermediate piece of blocking instead of directly into the primary structural beam.
- **WHEN:** Installing metal framing connectors (such as twist straps) to secure structural beams in wood-frame house construction.
- **WHY:** Driving connector fasteners through intervening blocking wastes fastener length before reaching the structural beam, reducing nail embedment depth below what is needed for the connector to transfer structural loads.
- **PROOF:** Answer states: "a twist strap is not an acceptable connector when it’s improperly nailed into a piece of blocking. (The length of the nails need to be long enough to penetrate into the beam...going through the piece of blocking reduces it too much.)" ([source](https://diy.stackexchange.com/a/186096))

### `REAL-030` — structural_framing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fasten a double top plate with nails shorter than 16d or spaced wider than 8 inches on center (failing to visibly penetrate through the lower plate) in seismic jurisdictions.
- **WHEN:** Framing wood-stud wall double top plates in seismically active areas (such as Alaska).
- **WHY:** Insufficient nail length or spacing (>8" on center) fails to mechanically laminate the upper and lower top plates into a continuous structural chord, violating seismic building code and risking wall-top separation under seismic lateral forces.
- **PROOF:** Answer states: "It requires 16d nails at 8” on center (at a minimum) and I see no nails poking through the lower plate. 16d nails are long enough that they’ll show through the lower plate. If it isn’t nailed properly it does not meet code in your area (Alaska) and could fail under any seismic load." ([source](https://diy.stackexchange.com/a/186096))

### `REAL-034` — structural_renovation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT classify an interior wall as non-load-bearing solely because it has a single top plate when the wall is framed with studs deeper than 2x4 (such as 2x6).
- **WHEN:** Inspecting exposed wall framing during remodeling without original blueprints to determine if an interior wall can be demolished.
- **WHY:** Although a single top plate on 2x4 stud framing usually marks a non-structural partition, deeper 2x6 (or larger) stud walls can still carry structural loads despite having only one top plate, causing accidental removal of a load-bearing wall if that rule of thumb is applied blindly.
- **PROOF:** Answer states: "If there's a single top plate, the wall most likely isn't load bearing, unless the wall uses deeper studs than 2x4 (such as 2x6)." ([source](https://diy.stackexchange.com/a/37301))

### `REAL-035` — structural_renovation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT force a reciprocating saw through a stud or continue cutting adjacent studs if the blade begins to bind in the middle of the stud.
- **WHEN:** Physically cutting interior wall studs during demolition when load-bearing status has not been established by blueprints.
- **WHY:** Mid-stud blade pinching indicates active vertical compression load transferring downward from the ceiling through the stud; continuing to sever studs strips the load path and risks structural sagging or home collapse unless you stop immediately and sister a replacement stud.
- **PROOF:** Answer instructs: if a Sawzall blade binds mid-stud, "there's load coming down from the ceiling through that wall and there's a good chance it was load bearing. Stop what you were doing and sister a stud to the one you were cutting." ([source](https://diy.stackexchange.com/a/37301))

### `REAL-036` — structural_renovation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT demolish an interior wall without blueprints unless you verify joist continuity, joist span capacity between flanking bearing walls, overhead/underneath bearing members, and doorway header construction.
- **WHEN:** Planning interior wall removal in a residence where architectural blueprints are unavailable.
- **WHY:** An interior wall is structurally load-bearing if joists terminate over it, if gravity loads stack from a beam/wall above or below, if doorways carry vertical 2x6+ structural headers, or if the ceiling/floor joists cannot safely clear-span between flanking bearing walls; removing it leaves overhead loads unsupported and risks collapse.
- **PROOF:** Answer details required checks before removal: whether joists are cut short and meet atop the wall, whether a bearing wall/beam sits above or below, whether openings have solid vertical 2x6+ headers (versus cripples on a flat 2x4), and whether existing joists can span between flanking bearing walls without the wall. ([source](https://diy.stackexchange.com/a/37301))

### `REAL-060` — unfinished_framing_storm_shelter (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT shelter workers inside an unfinished framed residential structure after receiving severe thunderstorm or tornado warnings.
- **WHEN:** During wood-frame construction prior to full structural sheathing, permanent bracing, and roof diaphragm completion when NWS severe wind warnings issue.
- **WHY:** Incomplete framing lacks completed lateral load paths, shear walls, and roof diaphragms to resist high wind uplift and lateral gusts; an 80 mph thunderstorm microburst instantly racks and collapses the unbraced frame onto sheltered workers.
- **PROOF:** OSHA Construction Causal Investigation #19 (ID 159494.015): Nine workers framing a second floor in Texas ignored NWS severe storm/tornado cellular alerts and sheltered on the first floor; an 80 mph microburst collapsed the unfinished home, killing two and injuring seven. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-061` — tandem_excavator_slope_rollover (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER continue pulling a shared load with a second excavator once the holding excavator reaches its boom swing-angle limit on a sloped grade.
- **WHEN:** When two excavators tandem-handle pipe on hillside grades around 16 degrees with the holding machine's tracks oriented perpendicular to the pipe.
- **WHY:** Once the holding excavator's boom hits its mechanical swing stop, any further lateral pull from the lead machine transmits torque directly into the undercarriage; combined with a 16-degree cross-slope and perpendicular track orientation, the overturning moment exceeds track stability and tips the machine onto its operator.
- **PROOF:** OSHA Construction Causal Investigation #20 (ID 156653.015): On a ~16-degree hillside with tracks perpendicular to the pipe, a John Deere 60G kept pulling pipe after a John Deere 35G holding the pipe reached its boom swing limit, tipping the 35G onto and fatally crushing its operator. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-067` — hydraulic_push_pier_bracket_offset (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pressurize a hydraulic push pier whose bottom bracket is offset away from the foundation footing corner instead of seated flush per manufacturer specs.
- **WHEN:** When installing hydraulic push piers in foundation underpinning trenches (e.g., 7.5-foot-deep excavations) to lift settled residential footings.
- **WHY:** Leaving a 6-inch gap between the bottom pier bracket and the foundation wall introduces an eccentric moment arm under hydraulic ram load; the top of the bracket pivots violently toward the wall, snapping the shear bolt and ejecting pressurized steel components into the trench.
- **PROOF:** OSHA Construction Causal Investigation #30 (ID 154414.015): In a 7.5-foot trench, a push-pier bottom bracket placed 6 inches away from the foundation wall pivoted under hydraulic ram pressure, shearing its bolt and launching hardware into the operator's skull. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-071` — snow_loaded_legacy_ledger_demolition (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pry or remove exterior siding from behind a structural roof-attachment ledger beam while the connected roof carries a heavy snow load.
- **WHEN:** During selective demolition or asbestos siding remediation inside or adjacent to pre-1960s attached structures supporting accumulated snow loads.
- **WHY:** Disturbing or removing material behind the load-bearing 2x12 ledger connecting a legacy garage roof to the main building compromises its fastener shear and bearing path while roof gravity loads are elevated by snow, triggering immediate catastrophic roof collapse.
- **PROOF:** OSHA Construction Causal Investigation #34 (ID 154245.015): An environmental remediation supervisor standing on a ladder inside a 1940s–1950s snow-loaded garage removed asbestos siding behind the 2x12 roof-to-house attachment beam, collapsing the roof and killing him. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-078` — dual_cab_excavator_camera_asymmetry (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reverse a dual-cab excavator from its lower travel cab near roadside flaggers or ground crew under the assumption that upper-cab camera coverage is active.
- **WHEN:** During roadside ditch-clearing or utility work using dual-cab excavators (such as a Gradall XL4100) driven from the lower chassis cab while workers flag traffic nearby.
- **WHY:** In dual-cab excavators, rear backup cameras may only feed the upper digging cab while the lower road-driving cab relies solely on side mirrors; blind zones directly behind the chassis hide stationary flaggers until the operator feels a bump after running them over.
- **PROOF:** OSHA ConstructCIE Investigation ID 149852.015 (coworker reversing a Gradall XL4100 excavator from the lower cab, which lacked the upper cab's backup camera, relied on mirrors and fatally crushed a roadside flagger behind the machine). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-094` — prestaged_extension_ladder_latch_check (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER mount or descend a pre-staged extension ladder through a roof hatch without physically verifying that both fly-section rung locks are fully seated.
- **WHEN:** When using an extension ladder already set up by others to access or exit a commercial roof via a roof hatch.
- **WHY:** Partial or false engagement of spring-loaded rung latches can hold under upward climb or light static weight, then disengage under dynamic downward heel loads during descent, causing the fly section to telescope rapidly and slam the climber to the floor.
- **PROOF:** OSHA Investigation #135171.015: HVAC technician descending a pre-set 24-ft Werner D6224-2 extension ladder through a school roof hatch fell to the ground when the ladder unlatched mid-descent, fracturing his right heel bone. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-098` — spade_drill_missing_handle_and_gloves (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER operate a high-torque spade-handle mixer drill without its auxiliary side handle installed, and NEVER wear gloves near its exposed rotating chuck.
- **WHEN:** When mixing dense viscous materials like concrete or waterproofing compound in 5-gallon buckets using a 1/2-inch spade-handle drill.
- **WHY:** High-viscosity concrete creates sudden kickback torque that cannot be controlled without the side handle, while fabric or rubber gloves snag on the rotating drill chuck and wrap the hand around the spindle before the trigger can be released.
- **PROOF:** OSHA Investigation #136974.015: Newly hired waterproofing laborer mixing concrete in 5-gallon buckets with a Dewalt DW130V 1/2-inch drill missing its side handle had her left glove catch in the rotating chuck, partially amputating her pinky finger. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-105` — low_height_scaffold_saddle_attachment (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER let untrained crews install or apply lateral washing forces from scaffold saddle side-bracket attachments even at 5-foot working heights.
- **WHEN:** Performing exterior masonry maintenance or pressure washing from side-mounted scaffold saddle attachments above concrete surfaces at heights as low as 5 ft.
- **WHY:** Low elevation breeds false safety complacency while pressure-washer jet thrust exerts backward horizontal forces on narrow side-bracket saddles; improper installation or balance loss over concrete causes fatal head trauma even from 5 ft.
- **PROOF:** OSHA Investigation 132222.015: untrained masonry worker power-washing a commercial exterior from a scaffold saddle side attachment fell only 5 ft onto concrete and died from head and limb injuries. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-127` — ladder_wall_abatement_debris_strike (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER perform exterior stucco or asbestos wall abatement from an unbraced portable ladder instead of a scaffold or dedicated work-positioning platform.
- **WHEN:** When stripping, scraping, or abating brittle exterior wall finishes such as delaminating stucco at elevation.
- **WHY:** Abatement loosens heavy, unpredictable chunks of stucco directly above and beside the work zone; a detached slab striking a narrow-base ladder immediately knocks the ladder and worker down, causing severe head, rib, and spinal trauma.
- **PROOF:** OSHA Construction Causal Investigation #168 (ID 135760.015): asbestos abatement worker suffered severe head injury, fractured ribs, and back injury (>24h hospitalization) when breaking stucco struck the ladder instead of a scaffold. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-131` — medium_voltage_vault_work (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER manipulate loose, unterminated transformer cables inside a 7.6 kV electrical vault while the adjacent main cabinet switch remains energized, even in 17 kV Class 2 gloves.
- **WHEN:** When pulling or positioning new high-voltage cables from transformers toward a main switchgear cabinet energized at ~7.6 kV inside a confined residential electrical vault.
- **WHY:** Heavy cable stiffness and recoil cause handlers to lose grip; if the free end contacts an energized 7.6 kV cabinet top or RA switch, it initiates a high-energy arc flash and delivers direct shock current that defeats glove-only hand protection.
- **PROOF:** OSHA ConstructCIE Case #118873.015: Electrician in a condo vault wearing 17,000V Class 2 Salisbury gloves, FR shirt, and hard hat lost control of a transformer cable, which touched an energized 7.6 kV cabinet top, causing arc-flash burns and hospitalization. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-132` — residential_appliance_grounding (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER contact ungrounded sheet-metal appliance exhaust ductwork in a damp crawlspace while troubleshooting a live electric stove without first testing the metal duct for stray voltage.
- **WHEN:** When repairing an electric stove or tracing its metal exhaust vent/duct inside a residential under-floor crawlspace where equipment grounding integrity is unverified.
- **WHY:** A missing equipment ground wire allows an internal stove electrical fault to energize the entire conductive metal exhaust duct casing; touching the energized duct while lying on conductive crawlspace earth completes a low-impedance path to ground.
- **PROOF:** OSHA ConstructCIE Case #118623.015: Electrical services worker repairing a residential electric stove crawled under the house and was fatally electrocuted upon touching the metal exhaust duct whose casing lacked a ground wire and was energized. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-134` — site_clearing_utv_operation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER drive an off-road utility vehicle (UTV) without a reinforced steel firewall up inclined trails containing uncleared protruding tree limbs.
- **WHEN:** When operating light off-road UTVs (e.g., Yamaha Rhino 660) uphill on wooded construction or land-clearing trails littered with fallen trees.
- **WHY:** Climbing an incline tilts the front fascia directly into horizontal protruding limbs, and stock UTV plastic/lightweight firewalls lack puncture resistance—allowing rigid branches to spear straight through the firewall into the operator's abdomen.
- **PROOF:** OSHA ConstructCIE Case #118621.015: Worker driving a Yamaha Rhino 660 uphill while clearing fallen trees on a wooded park trail was fatally impaled in the stomach when a protruding tree limb pierced the front firewall. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-142` — transmission_line_grounding (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER remove a protective grounding lead from an electrical transmission line using gloved hands instead of the required live-line hot stick.
- **WHEN:** When working from an elevated aerial lift to detach grounding leads from high-voltage transmission conductors.
- **WHY:** Removing a grounding jumper exposes the worker to induced voltage, step/touch potentials, or line re-energization transients that exceed rubber glove ratings or bridge cuffs, bypassing the air-gap isolation a hot stick provides.
- **PROOF:** OSHA ConstructCIE Case #116744.015: Electrical worker in an aerial lift attempting to remove a grounding lead from a transmission line with gloved hands rather than the provided hot stick suffered a fatal electrical shock through his gloves. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-145` — plumbing_demolition_sawing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cut mechanically stressed or unsupported copper piping in place with a cordless reciprocating saw without relieving pipe tension first.
- **WHEN:** During residential or commercial plumbing rehabilitation when cutting out existing gate valves or tied-in copper supply lines under residual stress.
- **WHY:** As the kerf deepens, stored bending or axial stress pinches the reciprocating blade or snaps the pipe against the stroke, converting stored pipe tension into violent sawblade kickback toward the operator's leading wrist.
- **PROOF:** OSHA ConstructCIE Accident ID 120287.015: plumber cutting copper pipes with a Ridgid R8642 Gen5X cordless reciprocating saw to swap gate valves for ball valves suffered violent blade kickback from a stressed copper pipe, causing a hospitalized deep left wrist laceration. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-149` — abrasive_wheel_grinding_ppe (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT power on a stone-wheel tile grinder without wearing a full face shield in addition to eye protection, even before contacting the workpiece.
- **WHEN:** During interior tile finishing or masonry grinding whenever starting up a handheld grinder fitted with a stone abrasive wheel.
- **WHY:** Hidden micro-fractures or centrifugal flaws in a stone grinding wheel cause catastrophic disintegration immediately at no-load spin-up before cutting begins, launching high-velocity shrapnel straight into the operator's unprotected face.
- **PROOF:** OSHA ConstructCIE Accident ID 114588.015: an interior tile worker turned on a tile grinder and the stone wheel exploded before any work began; lacking a face shield, he suffered a severe facial laceration requiring hospital admission and stitches. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-152` — electrical_panel_enclosure_safety (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT remove or reinstall conductive panel covers over live busbars in an energized electrical panel.
- **WHEN:** During commercial renovation or electrical estimating when opening panel sections to measure wire lengths or closing them back up without de-energizing upstream power.
- **WHY:** If a metal dead-front or upper panel cover fails to seat cleanly on its lip or tabs, gravity drops the conductive sheet directly onto exposed energized busbars inside the enclosure, creating a dead short and violent arc flash directly in front of the worker's face.
- **PROOF:** OSHA ConstructCIE Accident ID 114510.015: an electrician measuring wire at an office renovation tried to replace an energized panel's upper cover; it failed to seat, fell into energized equipment, and caused an arc flash resulting in hospitalized 1st and 2nd degree facial burns. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-157` — concrete_pump_hose_whip (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER stand inside the whip radius or hold an unrestrained concrete pump end-hose when resuming pumping after downtime or a suspected line blockage.
- **WHEN:** During concrete boom-truck placement when restarting slurry flow through a 4-to-5-inch rubber delivery hose after a pump pause or line clog.
- **WHY:** Trapped compressed air and hydraulic pump pressure build upstream of a concrete plug; the instant the blockage clears, stored energy vents into the flexible rubber end-hose, causing violent multi-directional whip strikes capable of severe head and clavicle trauma.
- **PROOF:** OSHA ConstructCIE Accident ID 115727.015: while pouring a concrete parking structure, resuming pumping after downtime cleared a clog in a 4–5 inch rubber boom hose, which whipped violently into the hoseman's head and whipped back to fracture his right clavicle/shoulder. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-167` — multiemployer_circuit_verification (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on circuit breaker panel labels alone to assume a lighting or branch circuit is de-energized on a multiemployer renovation.
- **WHEN:** During electrical installation or ballast replacement on commercial renovations where multiple trades share panel access.
- **WHY:** Commercial renovations frequently have mislabeled, crossed, or undocumented breaker schedules; trusting panel text without zero-energy testing and lockout leaves the conductor energized and turns ballast wiring into a shock and burn path.
- **PROOF:** OSHA ConstructCIE #106785.015: electrical worker installing a light ballast on a multiemployer commercial renovation assumed the circuit was de-energized based on mislabeled breakers and suffered electric shock and burns. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-179` — high_voltage_bucket_truck_contact (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER make simultaneous hand contact with an energized phase conductor and a neutral or grounded line, even when working from an insulated bucket truck.
- **WHEN:** During energized overhead distribution line work (e.g., 7,620V phase conductors) from an aerial bucket lift near neutral conductors.
- **WHY:** An insulated boom only isolates the worker from ground potential; bridging a live phase line with one hand and a neutral line with the other establishes a full phase-to-neutral circuit directly across both arms and the chest, driving amputating current through the torso.
- **PROOF:** OSHA Investigation #106290.015: power-line worker elevated in a bucket truck grabbed a 7,620-volt road phase line with his right hand while his left hand contacted a neutral line, suffering severe burns to hands, arms, and chest and mid-forearm amputation of the left arm. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-185` — energized_panel_metal_fish_tape (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER feed or pull a conductive metal fish tape through conduit terminating near an energized 480V busbar, and NEVER remove an insulated or work glove to reach into the conduit mouth.
- **WHEN:** During electrical wire-pulling prep inside metal conduit runs entering energized 480V switchgear or busbar enclosures.
- **WHY:** Rigid spring-steel fish tape emerging from a conduit can curl or spring directly onto an exposed 480V busbar, instantly triggering a high-energy arc flash and energizing the tape; removing a glove to bare-hand the tape eliminates barrier protection against thermal and shock injury.
- **PROOF:** OSHA Investigation #105917.015: electrician removed his left glove to reach into a 3.5-ft metal conduit and grab a metal fish line being fed by a coworker; the emerging fish line hit an energized 480-volt busbar, causing an arc flash and second-degree burns to his hand. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-191` — sheetrock_cart_securement (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER transport 12-foot sheetrock sheets unsecured on a rolling A-frame or flatbed cart over uneven or unfinished floor slabs.
- **WHEN:** When wheeling stacked full-length gypsum boards through multi-story hallways with slab joints, debris, or elevation variations.
- **WHY:** Uneven floor transitions jar the cart casters and tilt the high center of gravity of 12-foot boards past the base footprint; without straps or positive retention, the sheets peel sideways off the cart onto the pusher's lower legs.
- **PROOF:** OSHA Accident Report 106211.015: a worker pushing unsecured 12-foot sheetrock on a cart down an uneven five-story multifamily hallway was struck in the shoulder and leg by falling sheets, fracturing his tibia. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-203` — high_voltage_ppe_inspection (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER perform maintenance on energized high-voltage lines without air-testing and inspecting insulating rubber and leather gloves for pinholes immediately prior to use.
- **WHEN:** When working from an aerial lift on or near energized high-voltage electrical distribution lines.
- **WHY:** Even a microscopic puncture or hole in the thumb of an insulating rubber glove breaks the dielectric barrier at the primary contact point, allowing high-voltage current to arc into the hand and exit through the lower extremities via capacitive or conductive paths to the lift.
- **PROOF:** OSHA ConstructCIE #103140.015: An electrical technician wearing rubber and leather gloves with an undetected hole in the left thumb suffered second-degree electric burns to his left thumb, left thigh, and left lower leg while working from an aerial lift on an energized high-voltage line. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-205` — steel_decking_surface_traction (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER walk or stand on newly hoisted metal roof decking to tack it in place while residual mill oil or surface ice remains on the panels.
- **WHEN:** When installing crane-hoisted metal decking over open roof joists during cold or wet weather conditions.
- **WHY:** Factory protective oil combined with surface ice creates a near-zero-friction film on smooth steel decking, guaranteeing loss of footing during welding or tacking maneuvers and dropping the worker directly between unbridged joists to the slab below.
- **PROOF:** OSHA ConstructCIE #103279.015: A steel worker tacking metal roof decking coated with both oil and weather-induced surface ice slipped and fell 16 feet between joists onto concrete, suffering wrist and elbow fractures and a head laceration. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-215` — ladder_footing_human_spotter (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely solely on a coworker holding the base of an unsecured extension ladder set on loose gravel instead of mechanically tying off or staking the ladder.
- **WHEN:** When ascending or descending an extension ladder footed on loose, uncompacted aggregate or gravel surfaces at multi-story sites.
- **WHY:** Loose gravel stones roll like ball bearings under angled ladder feet when descending weight transfers outward; if the human spotter gets distracted or releases grip for even a second, the ladder base shoots backward and drops the climber onto hard ground.
- **PROOF:** OSHA ConstructCIE #102855.015: A roofer climbing down an unsecured extension ladder set on gravel fell and fractured his spine when the coworker holding the ladder failed to maintain his hold and the ladder slipped. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-220` — skid_steer_cab_gear_snag (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT store backpacks or strapped personal gear inside a skid steer cab or retrieve loose bags while the machine is live during an operator handoff.
- **WHEN:** When exiting or entering a skid steer loader during shift or operator handoffs on active multiemployer road or earthwork sites.
- **WHY:** Skid steer travel and lift joysticks sit close to the operator ingress path with minimal physical guarding; loose straps or bags dragged across the cab snag drive levers, imparting immediate hydraulic travel command that lurches the machine forward over the exiting worker's lower extremities.
- **PROOF:** OSHA ConstructCIE ID 102113.015 (OSHA Construction Causal #433): while turning skid steer operation over to a coworker on a road project, a worker retrieved a backpack whose straps caught the controls, causing the loader to lurch forward and run over his foot and leg, fracturing his leg. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-225` — steel_erection_tagline_standoff (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT walk up to a hoisted or newly landed structural steel beam while functioning as a tag liner before rigging tension is released and the beam is stabilized.
- **WHEN:** When tag-line operators guide or approach long structural steel members during crane hoisting and landing operations on multi-story commercial builds.
- **WHY:** Walking inside the beam's length eliminates tag-line angular leverage and places the worker inside the immediate roll and swing envelope; any shift in crane load line tension or ground contact releases stored gravitational potential directly onto the worker's lower legs.
- **PROOF:** OSHA ConstructCIE ID 105633.015 (OSHA Construction Causal #438): a steel-erection tag liner on a five-story commercial project walked directly up to a 1,500-lb, 32-ft I-beam being hoisted and set on uneven ground, and the beam fell and rolled onto his left leg, fracturing it. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-256` — underwater_tremie_concrete_placement (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER drop fresh concrete freely through standing water or pull the tremie pipe discharge end above the rising concrete surface during an underwater shaft pour.
- **WHEN:** Placing structural concrete inside a water-filled drilled shaft or submerged bridge foundation form
- **WHY:** Any exposure of falling or jetting concrete to standing water mixes extra water into the paste, destroying the critical water-to-cement ratio, segregating aggregate, and leaving weak, honeycombed rubble instead of a load-bearing shaft.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 4): pumping bentonite concrete simulant via syringe, Grady shows free-falling mix dilutes and ruins the water-cement ratio, whereas keeping the tremie tip buried displaces lighter water upward cleanly. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-299` — concrete_slump_control (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER add excess water to push concrete beyond a 4-to-5-inch slump just to make wheelbarrowing and screeding easier.
- **WHEN:** Adjusting ready-mix water at the truck chute on-site before wheelbarrowing and screeding flatwork.
- **WHY:** Adding water past the target 4–5 inch slump dilutes the cement paste and raises the water-to-cement ratio, directly reducing cured compressive strength and leaving extra bleed water that weakens the finished surface.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): While noting the crew added only two gallons to 2.5 yards, The Handyman stresses keeping a 4–5 inch slump because wetter concrete gets weaker as it gets easier to work. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-318` — flat_roof_vinyl_siding_tie_in (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume vinyl siding terminates flush against the roof surface or block off a finger-width gap underneath it without removing the siding to flash behind it.
- **WHEN:** Tying a flat roof membrane into an exterior wall clad with vinyl siding, especially above an entrance or lower living space.
- **WHY:** Vinyl siding that appears to sit on the roof often hides a finger-width gap underneath; failing to pull the siding and run membrane and new metal flashing up behind it lets water drip behind the wall-to-roof joint and leak down into front entrances.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' diagnosed a leak dripping down a two-story front entrance where vinyl siding had a finger-width gap above the roof, requiring siding removal, behind-siding membrane tie-in, and new metal flashing. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))

### `REAL-322` — ice_dam_flashing_underlayment (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER butt flat-roof membranes against existing metal wall or transition flashing without pulling the metal and running ice-and-water shield and base sheet continuously underneath it.
- **WHEN:** Re-roofing flat-to-wall or metal-flashing intersections in cold climates subject to winter snow and ice accumulation.
- **WHY:** Snow and ice pack up against wall and roof transitions and back up meltwater under hydrostatic pressure when thawing; without continuous ice-and-water shield and base sheet tucked under the metal flashing, meltwater floods behind the joint.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' pulled the existing metal flashing specifically to run ice-and-water shield and base sheet underneath it before reinstalling the flashing, preventing winter snow/ice meltwater disasters. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))

### `REAL-326` — vinyl_siding_wall_seam_adhesion (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave un-adhered membrane gaps along a vinyl-siding wall line; pull at least two courses of siding and adhere ice-and-water shield directly to the wall substrate behind it.
- **WHEN:** Remediating a leaking low-slope roof where the existing membrane has gaps or failed adhesion along a vinyl-siding wall.
- **WHY:** Un-adhered membrane gaps along a siding wall allow wind-driven rain and runoff to bypass the perimeter seam behind the siding; only stripping at least two siding courses lets ice-and-water shield bond to solid wall sheathing beneath the cap sheet.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Goderich Damaged Flat Roof Quote' traced the lower-roof leak to un-adhered membrane gaps along the vinyl siding wall and planned to strip two siding courses, adhere ice-and-water shield to the substrate behind, and lap a cap layer over it. ([source](https://www.youtube.com/watch?v=wMBS3nThXSo))

### `REAL-414` — trench_excavation_shoring (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy a trench shield whose wall height is shorter than the full excavation depth beneath previously cut pavement, spoils, or vibration loads.
- **WHEN:** When trench depth exceeds trench-box wall height (even by 2 to 4 ft) near utility cut-lines, stacked spoil piles, or active rail/roadway vibration.
- **WHY:** Unsupported upper trench walls and surcharge spoils peel off above the top lip of a shorter box and pour directly inside the shield, burying workers inside their own protective box under 3,000 lb/yd3 soil and broken concrete.
- **PROOF:** KY FACE Incident #15KY031 (June 11, 2015, report May 31, 2016): a 19-year-old laborer died after 6.5 hours of extraction (coworker trapped 4.5 hours) inside an 8-ft trench box in a 12-ft-2-in trench 34 ft from an active railroad when a 7.5-ft spoil pile and cut concrete sheared over the 4-ft-2-in gap. ([source](https://kiprc.uky.edu/sites/default/files/2021-03/15KY031.pdf))

### `REAL-415` — heavy_equipment_isolation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rig or stand inside the swing or drop envelope of an excavator bucket or crane boom without engaging cab hydraulic lockout levers and clearing loose gear from controls.
- **WHEN:** When personnel stand near buckets, forks, or booms to attach chains, slings, or rigging while an operator remains seated inside a live hydraulic cab.
- **WHY:** Unlatched pilot joysticks require minimal force to actuate; a leaning operator's raincoat pocket, belt, or sleeve snagging a control handle instantly swings and drops the heavy boom onto the rigger before anyone can react.
- **PROOF:** OR-FACE Report OR 2008-01-1 (Jan 2008, pub. Sept 4, 2012): a 47-year-old mechanic standing 15 ft up on a portable rock crusher conveyor rigging a chain to an excavator bucket was crushed when the operator leaned forward and sitting back snagged his raincoat pocket on the left boom joystick. ([source](https://www.ohsu.edu/sites/default/files/2018-12/ORFACE-Pub-IR-Mach-ExcavatorBoom.pdf))

### `REAL-416` — reinforced_concrete_flat_plate (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow top-mat flexural reinforcement over flat-plate columns to be placed at excessive concrete cover or wider bar spacing than detailed on structural drawings.
- **WHEN:** During rebar chairing, inspection, and concrete pouring of exterior reinforced-concrete flat-plate slabs supporting coastal plazas, planters, or heavy paving overlays.
- **WHY:** Excessive top cover shrinks the slab's effective structural depth d, sharply reducing bending and punching-shear resistance, while omitting column-strip bars over the column head concentrates shear stress along diagonal cracks until the column punches through the slab.
- **PROOF:** Champlain Towers South collapse, Surfside FL (June 24, 2021; 98 dead): NIST NCST technical findings (June 2026) measured pool-deck top-mat cover at roughly 2 inches instead of the specified 3/4 inch, bar spacing 20% to 40% wider than drawn, and as few as 2 bars over columns instead of the required 4 of 16 column-strip bars (<25%), leaving connections below half of code-required strength. ([source](https://www.nist.gov/disaster-and-failure-studies/video-transcript-nists-technical-findings-ncst-investigation-june-24))

## Tier A — Empirical Failure Modes & Postmortems (70)

### `REAL-261` — value_add_revenue_vs_capex_risk (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER treat a projected monthly rent shortfall as equivalent in risk to a one-time renovation cost overrun in value-add sensitivity underwriting.
- **WHEN:** Prioritizing downside risk mitigation and stress-testing cost versus revenue assumptions on a long-term multifamily hold.
- **WHY:** While a one-time construction cost overrun is absorbed once at completion, even a $100/month rent miss persists across every unit for every month of the entire hold period, permanently eroding NOI and exit valuation.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') contrasts a survivable one-time 10% renovation overrun ($2,200) against a $100/month rent miss, which compounds year after year over the hold and is frequently fatal to the deal. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-328` — cre_yield_maintenance_refinance_trap (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT underwrite an agency fixed-rate commercial loan assuming you can refinance cheaply if market interest rates fall.
- **WHEN:** When locking in a Fannie Mae or Freddie Mac fixed-rate apartment loan carrying yield maintenance during an elevated-rate environment.
- **WHY:** Unlike residential mortgages, yield maintenance computes your exit penalty from the gap between your note rate, current market rates, and remaining loan years—so when rates drop and you try to refinance, the prepayment penalty actually gets larger to make bondholders whole.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) explaining the daily yield-maintenance formula on Fannie/Freddie loans, where falling interest rates trigger larger prepayment penalties upon early exit. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-367` — ibuying_service_fee_ceiling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** NEVER attempt to cure iBuyer adverse selection solely by raising seller service fees well above traditional brokerage commissions
- **WHEN:** Pricing instant-offer convenience spreads to cover inventory carry risk and AVM variance against MLS alternatives
- **WHY:** Higher service fees drive sellers with clean, fairly priced homes back to traditional agents, intensifying adverse selection among remaining sellers who accept only when the AVM overbids or hidden defects justify the fee.
- **PROOF:** Mike DelPrete's empirical iBuyer tracking shows service fees hitting 6%–12% (averaging ~8%–9%) failed to prevent losses and forced survivors toward asset-light marketplace pivots after RedfinNow exited. ([source](https://www.mikedp.com/opendoor-ibuyer-business-model-old))

### `REAL-421` — retrofit_foundation_engineering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT install deep perimeter retrofit piles near existing friction-pile mats using open-casing drilling or heavy percussion without real-time casing-head ballast and soil-volume-loss controls
- **WHEN:** When underpinning or jacking a settling mat foundation supported by friction piles in saturated sands above soft or overconsolidated clay
- **WHY:** Over-excavation of soil inside casings, clay heave into unballasted open shafts, and drilling vibration densify the loose-to-medium sand bearing stratum directly beneath adjacent friction piles, accelerating the exact settlement the retrofit was built to arrest.
- **PROOF:** Millennium Tower $100M perimeter retrofit (2021): installing 33 of 52 36-in.-diameter steel casings and six 24-in. rock-socketed piles by Shimmick/Legacy Foundations caused ~1 inch of accelerated settlement (~0.5 in. at Mission/Fremont plus another 0.5 in.) from over-excavation volume loss, Old Bay Clay heave into open casings, and vibration-induced sand densification, forcing engineer-of-record SGH to halt work on Aug. 20, 2021 (ENR, Sept. 29, 2021). ([source](https://www.enr.com/articles/52532-pile-test-likely-for-settling-millennium-tower))

### `REAL-422` — retrofit_foundation_engineering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER jack retrofit piles rigidly onto an existing settling mat foundation without friction-reducing double casings and structural load-limiting fuses
- **WHEN:** When designing partial-footprint underpinning to arrest tilt on a settled tower where un-retrofitted zones continue consolidating
- **WHY:** As un-retrofitted soils continue settling while rock-socketed perimeter piles stay rigid, progressive differential displacement concentrates extreme shear and bending forces into the foundation mat and collar connection unless load-limiting fuses and slip-coated double casings decouple upper soil drag.
- **PROOF:** Millennium Tower retrofit (SGH): to transfer ~18% of the building's 200,000-kip weight onto 52 new 24-in. piles drilled >200 ft to bedrock while resisting future differential settlement across the un-retrofitted footprint, SGH engineered double-cased piles with friction-reducing coatings above rock (preventing load drag into upper soils) and structural fuses in the load-transfer path to prevent overloading the existing 10-ft mat after 14 in. settlement and 14 in. NW tilt by 2016. ([source](https://www.sgh.com/project-story/millennium-tower/))

### `REAL-266` — construction_loan_ltc_overruns (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a construction lender will finance mid-project cost overruns at the original loan-to-cost ratio; 100% of any budget overrun must be funded out of pocket by borrower equity.
- **WHEN:** Budgeting capital requirements and contingency liquidity on a 60% to 70% LTC commercial construction loan.
- **WHY:** Construction loans are capped upfront against a fixed-budget LTC constraint, so lenders refuse to upsize debt for mid-build inflation or change orders, squeezing the capital stack and triggering an immediate out-of-pocket cash call on the sponsor.
- **PROOF:** Bill Rapp, CCIM (Medallion Funds) illustrates a $2.0M project at 65% LTC ($1.3M loan / $700k equity) where a 10% ($200k) cost overrun pushes total cost to $2.2M and forces the borrower's required equity up dollar-for-dollar to $900k. ([source](https://www.youtube.com/watch?v=7WqLYvJJ70A))

### `REAL-347` — cre_debt_market_risk_benchmarking (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use insured-bank multifamily delinquency rates (~1.41%) to gauge distress risk in securitized CMBS or private CRE CLO syndication bridge pools.
- **WHEN:** Evaluating market-wide multifamily credit health or pitching syndication safety to LPs using headline bank-book default statistics.
- **WHY:** Traditional banks underwrote lower initial leverage and grant quiet bilateral workout extensions, hiding the severe structural maturity defaults occurring inside non-bank CRE CLO bridge pools and securitized CMBS trusts governed by rigid bond-holder hurdles.
- **PROOF:** The REIT Files contrasts three distinct debt buckets: $667.6B in insured-bank apartment loans had 1.41% delinquency (down from 1.47% in Q1), whereas Trepp securitized multifamily CMBS hit 8.04% delinquency (11.49% special servicing; 81% matured balloons) and 2021–2022 CRE CLO bridge pools hit 28% distress in Credit IQ data—nearly 20x the bank rate. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-360` — cre_clo_pool_distress_analysis (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat low early-stage CRE CLO pool distress rates as proof of collateral health while the 2-year reinvestment window is open or while issuers are buying troubled loans out of trusts.
- **WHEN:** When analyzing non-bank bridge loan securitization (CRE CLO) pools for signs of deteriorating multifamily credit quality.
- **WHY:** Once the 2-year reinvestment window closes, healthy loans pay off and leave troubled mortgages concentrated inside the pool, and the moment issuers prioritize conserving liquidity over buying stalled loans out of the trust, headline distress spikes sharply (jumping from 19% to 28%).
- **PROOF:** The REIT Files ('Why Apartment Syndications Trigger Surprise LP Capital Calls') breakdown of non-bank CRE CLO pool dynamics showing distress jumping from 19% to 28% once reinvestment closes and issuer buyouts stop. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-429` — differing_site_conditions (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER waive differing-site-conditions recovery on cut-and-fill projects solely because the contractor skipped pre-bid borings when final subgrade elevations did not exist at bid time
- **WHEN:** When a contractor encounters rock or unstable strata at post-grading cut-and-fill elevations after bidding against trench-footing plans and disclaimed owner borings
- **WHY:** Where plan details (such as "trench footing" sections) affirmatively imply cohesive soil and cut-and-fill grading means the working elevation literally does not exist at bid time, pre-bid inspection cannot discover the rock/shale obstruction and Spearin liability attaches to the owner despite soil disclaimers.
- **PROOF:** Sherman R. Smoot Co. v. State of Ohio, 2000 Ohio App. LEXIS 180: the appellate court reversed judgment against Smoot after rock, coal, and shale forced costly form footings instead of plan-labeled "trench footings," holding that even with a soil-report disclaimer ("totally at the risk of the Contractor"), the owner impliedly warranted affirmative plan indications under Spearin and pre-bid site inspection could not reveal conditions at cut-and-fill elevations that did not exist until post-award excavation. ([source](https://www.constructionrisk.com/2011/02/differing-site-conditions-and-lost-productivity-entitle-contractor-to-additional-compensation/))

### `REAL-435` — cercla_superfund_diligence (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume Bona Fide Prospective Purchaser status shields a redeveloped brownfield's appreciated value from an unrecorded EPA Superfund windfall lien
- **WHEN:** When acquiring or financing a brownfield parcel where EPA has incurred or is incurring unrecovered Superfund response costs that increase property fair market value
- **WHY:** Even a fully compliant BFPP exempt from personal CERCLA Section 107(a) liability faces a statutory Section 107(r) windfall lien up to the value increase attributable to EPA's cleanup, persisting without statute-of-limitations expiration until satisfied or all response costs are recovered.
- **PROOF:** EPA's Bona Fide Prospective Purchasers and New Amendments to CERCLA memorandum (CERCLA Sections 101(40), 107(r), 107(r)(2), Brownfields Amendments enacted Jan. 11, 2002) confirms a Section 107(r) windfall lien attaches automatically when U.S. response costs are incurred—notwithstanding Section 113 limitations—up to the FMV increase at sale or disposition, requiring a pre-closing Section 107(r)(2) settlement to secure financing. ([source](https://www.epa.gov/sites/default/files/documents/bonf-pp-cercla-mem.pdf))

### `REAL-227` — dam_cascade_hydrology (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT size or operate a downstream earthen dam's spillways assuming only natural watershed inflows when an upstream dam impounds a larger reservoir on the same river.
- **WHEN:** When managing cascading earthfill embankment dams with gated and emergency spillways along the same river (such as Edenville and Sanford Dams on the Tittabawassee River).
- **WHY:** Record rainfall pushing the upstream reservoir to unprecedented levels can trigger a sudden upstream embankment breach, sending a concentrated flood wave downstream that rapidly overpowers the downstream dam's spillways and embankment, impacting thousands of structures.
- **PROOF:** May 18-19, 2020 Edenville and Sanford Dam failures (Tittabawassee River, Michigan): record Wixom Lake level preceded sudden Edenville breach, whose flood wave overpowered Sanford Dam downstream, impacting >2,500 structures and causing >$200M in damage. ([source](https://www.youtube.com/watch?v=sKeQe7oc2gk))

### `REAL-230` — geotechnical_ground_improvement (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT build heavy industrial pavements or crane yards directly over unstabilized, water-logged dredged ocean silt without either excavating the muck or confining it inside a 3D geocell network.
- **WHEN:** Reclaiming low-lying marine terminals or industrial yards using weak, saturated dredged spoils under 100-ton cranes, forklifts, and stacked containers.
- **WHY:** Saturated dredged silt behaves like a wet cake under concentrated machine and stack loads, causing severe bearing failure and rutting unless either replaced at massive cost or laterally confined with 3D geocells.
- **PROOF:** Grady Hillhouse (Practical Engineering) on the Port of Long Beach Pier T Marine Terminal expansion over an old dry dock filled with soft dredged ocean silt. ([source](https://www.youtube.com/watch?v=stQfGfUSLQg))

### `REAL-232` — earthwork_slope_stability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER trust an unretained earth cut or fill slope steeper than 25 degrees for long-term stability just because the soil stands vertically during excavation.
- **WHEN:** Grading cuts or fills adjacent to buildings, roadways, or rail corridors where temporary vertical faces hold their shape during active earthwork.
- **WHY:** Granular and cohesive soils only hold steep or vertical faces temporarily; over time internal stresses relax and cause the oversteepened slope to slump and settle toward a flatter equilibrium angle.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse", explaining temporary vertical excavation behavior versus long-term slope angles. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-234` — mse_and_soil_nail_facings (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** NEVER treat the shotcrete or interlocking concrete panel facing of a soil-nailed or mechanically stabilized earth wall as the primary load-bearing structure, nor seal its joints against movement and drainage.
- **WHEN:** Specifying or inspecting concrete facings (shotcrete or precast interlocking panels) over mechanically stabilized earth or soil-nailed slopes.
- **WHY:** In MSE and soil-nail walls the buried inclusions carry the earth loads while the facing only prevents wind and water erosion; rigid load assumptions or sealed panel joints trap water and crack under normal wall movement.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse" detailing MSE and soil-nail wall facing functions on highway projects. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-235` — soil_nail_ground_movement (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT specify passive soil nails where zero ground movement can be tolerated, because soil nails require initial soil settlement before their tensile resistance engages.
- **WHEN:** Selecting top-down excavation support adjacent to settlement-sensitive utilities, foundations, or roadways where active restraint is needed immediately.
- **WHY:** Unlike pre-tensioned tieback anchors, soil nails are passive reinforcements that cannot mobilize their holding strength until the retained earth mass settles and strains slightly outward.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse", contrasting passive soil nails against active post-tensioned tieback anchors. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-252` — urban_displacement_pile_installation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:physics_fea_sim`)
- **DON'T:** DO NOT drive full-displacement piles in dense urban corridors adjacent to existing utilities or sensitive structures without mitigating ground heave and driving vibrations.
- **WHEN:** Installing deep foundations in built-up city sites near buried pipelines, adjacent building foundations, or noise-sensitive neighborhoods
- **WHY:** Forcing solid or closed-end piles into the ground without excavation displaces soil upward and outward, heaving pavements and cracking neighboring utilities while impact vibrations damage nearby structures and trigger work stoppages.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 3): Grady explains that driven piles remove no soil as they advance—causing ground heave—and generate intense noise and vibrations that disrupt surrounding urban infrastructure. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-262` — value_add_roi_net_drag (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:monte_carlo_quant`)
- **DON'T:** DO NOT calculate return on renovation capital using only gross monthly rent lift divided by hard capex without deducting unit vacancy downtime, turnover expenses, and below-top-range leasing variance.
- **WHEN:** Underwriting the unit-turn cadence and net yield on capital for an occupied apartment repositioning program.
- **WHY:** Every turn incurs offline vacant days and make-ready turnover expenses while mixed unit desirability prevents 100% of units from hitting peak rent, causing gross rent-lift math to systematically overstate realized cash returns.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') warns that even a stressed 9.9% return calculation overstates reality because it excludes empty-unit downtime, turnover costs, and units that fail to lease at the top of the projected range. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-431` — multifamily_refinance_risk (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume current payment performance on a low-coupon 2021-2022 vintage loan guarantees refinanceability at maturity under 1.25x DSCR sizing
- **WHEN:** When a performing loan originated at a 2.3%-3.4% coupon faces maturity refinancing at 5.7%-6.7% coupons within 24 months while property NOI has stagnated or dipped
- **WHY:** Even with zero prior delinquency, exit-rate repricing compresses debt proceeds sized to 1.25x DSCR on 30-year amortization and 65% LTV, creating a multi-million-dollar equity shortfall at maturity that forces either fresh sponsor cash-in or transfer to special servicing.
- **PROOF:** CRED iQ's December 2026 loan-level analytics showed 62% of maturing 2021-2022 multifamily loans ($18.4B at a 3.38% median coupon) need $2.2B in new equity to refinance (e.g., Austin's 1,072-unit Monterey Ranch at a 2.60% Fannie Mae coupon earning $7.4M NOI supports ~$84M against $134M due Oct. 2028), while 82% of the $13.9B in 2027 CMBS loans failing the refinance test were still current. ([source](https://cred-iq.com/blog/))

### `REAL-038` — capital_allocation_hold_vs_sell (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not sell a modestly negative-cash-flow property in an appreciating market solely to fund a business or alternative deal unless that venture can out-earn both the monthly cash deficit and the property's combined equity appreciation, principal paydown, and rent growth.
- **WHEN:** Deciding whether to liquidate a good-condition property losing a small amount monthly (e.g., -$100/month) in a growing market (such as South Carolina) with $20k–$30k+ in equity.
- **WHY:** Projecting Year-1 negative cash flow into perpetuity ignores rising rents that push the asset past breakeven, ongoing mortgage principal paydown, and leveraged equity appreciation; selling into a merely breakeven or slower-growing business destroys long-term net worth.
- **PROOF:** David Greene, "How to Handle Negative Cash Flow in Real Estate (Part 2)" -$100/month holding cost vs. $20-30k-to-$100k equity compounding analysis. ([source](https://www.youtube.com/watch?v=yrX4HlM470s))

### `REAL-041` — market_regime_strategy_fit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not demand immediate monthly cash flow from appreciation-market real estate or abandon appreciation assets without evaluating equity rotation, and do not buy appreciation-heavy negatively cash-flowing properties without active earned income to cover holding costs.
- **WHEN:** Investing during high-interest-rate, landlord-crowded regimes or in high-appreciation coastal markets (such as California) where initial cash flow is zero or negative.
- **WHY:** Forcing cash-flow underwriting onto appreciation markets causes investors either to miss millionaire-making equity gains or to run out of liquidity if they lack outside income, whereas matching strategy to regime—sustaining holding costs via active income in appreciation markets and rotating harvested equity into multi-unit cash-flow markets (e.g., Phoenix/Jacksonville)—captures both compounding equity and scalable cash flow.
- **PROOF:** David Greene, "How to Handle Negative Cash Flow in Real Estate (Part 1 & Part 3)" California equity vs. Phoenix (6-7x units) and 2021 BiggerPockets 35%-appreciation survey. ([source](https://www.youtube.com/watch?v=yrX4HlM470s))

### `REAL-044` — rental_financing_heloc (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not count on expanding or increasing a Home Equity Line of Credit (HELOC) on a property after you move out and convert it to a tenant-occupied rental.
- **WHEN:** Trying to tap additional equity via a HELOC on a property owned outright or with high equity where a tenant resides and you no longer live there.
- **WHY:** Lenders curtail or refuse HELOC limit increases once a property loses owner-occupied primary-residence status, stranding usable equity unless you sell or pursue investment-property refinancing.
- **PROOF:** David Greene, "How to Handle Negative Cash Flow in Real Estate (Part 1)" Elijah South Carolina rental property HELOC case. ([source](https://www.youtube.com/watch?v=yrX4HlM470s))

### `REAL-045` — rental_underwriting_property_tax (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not underwrite a converted primary-residence rental using your owner-occupied property tax rate.
- **WHEN:** Evaluating whether to rent out or sell a former primary residence (e.g., in South Carolina) after moving out.
- **WHY:** Removing primary-residence status triggers a sharp property tax hike upon conversion to rental classification, which can wipe out thin projected margins and push an otherwise healthy property into negative monthly cash flow.
- **PROOF:** David Greene, "How to Handle Negative Cash Flow in Real Estate (Part 1)" South Carolina 2017 townhouse primary-to-rental tax jump analysis. ([source](https://www.youtube.com/watch?v=yrX4HlM470s))

### `REAL-243` — reservoir_flood_construction_phasing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT schedule a full spillway reconstruction assuming you can completely drain a multi-purpose reservoir or defer operational readiness past the start of winter flood season.
- **WHEN:** Rebuilding a catastrophically damaged dam spillway while operating a multi-purpose reservoir ahead of seasonal flood inflows
- **WHY:** Downstream water rights, environmental flow mandates, hydropower, and flood-control duties prohibit emptying the lake, so winter storms can still fill the reservoir and force releases over an unfinished spillway if Phase 1 operational readiness is missed.
- **PROOF:** Practical Engineering on Rebuilding the Oroville Dam Spillways (part 4): California DWR could not empty Lake Oroville due to downstream water rights, hydropower, and environmental flows, so they phased construction to restore functional spillway capacity before November 2017. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-247` — emergency_dam_regulatory_review (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on standard sequential, off-site regulatory submittal-and-review cycles when executing emergency dam or spillway repairs against an imminent flood-season deadline.
- **WHEN:** Fast-tracking critical public-safety dam repairs with roughly six months between contractor award and flood season
- **WHY:** Conventional off-site regulatory review cycles consume months per design package, exhausting the dry-season construction window and leaving the spillway incomplete when winter flood inflows arrive.
- **PROOF:** Practical Engineering on Rebuilding the Oroville Dam Spillways (part 4): DSOD and FERC embedded full-time staff in the engineers' on-site trailers alongside an independent board of consultants to avoid multi-month normal approval delays. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-257` — multifamily_value_add_capex (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER underwrite value-add unit renovation budgets using historical per-unit cost comps from exited deals (such as 3-year-old $18,000 benchmarks) without live contractor bids.
- **WHEN:** Acquiring or underwriting a value-add multifamily apartment complex with planned unit-by-unit interior renovations.
- **WHY:** Material and labor inflation renders multi-year-old cost receipts obsolete, and any per-unit underwriting error scales linearly across every apartment in the complex, creating an immediate capex deficit on day one.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') notes that a standard kitchen and bath renovation costing $18,000 per unit in 2021 easily runs $26,000 for the identical scope today, baking a day-one capital shortfall into the deal. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-259` — multifamily_submarket_lease_comps (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER benchmark post-renovation rent projections against asking rents on newer properties or highway-adjacent new builds instead of currently signed leases in the exact target submarket.
- **WHEN:** Verifying achievable post-renovation rent comps during value-add multifamily acquisition due diligence.
- **WHY:** Asking rents on newer competing product reflect unvalidated landlord aspirations and superior vintage/location premiums, leading sponsors to overstate effective rents that existing-vintage units cannot clear upon lease-up.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') specifies that disciplined sponsors underwrite rent projections strictly from currently signed leases in the exact submarket rather than asking rents on brand-new builds down the highway. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-260` — value_add_sensitivity_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT commit equity to a value-add multifamily deal on an un-stressed base case without modeling a combined 10% capex overrun and $100 monthly rent shortfall.
- **WHEN:** Evaluating a sponsor's value-add renovation pitch deck and projected return on renovation capital prior to wiring investor funds.
- **WHY:** Renovation ROI margins are razor-thin; a modest 10% cost creep paired with a $100/month lease-up miss cuts annual lift from $3,600 to $2,400 and slashes return on renovation capital by nearly 40% before downtime is even counted.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') walks through an $1,100-to-$1,400 rent plan with a $22,000 renovation (16.4% base ROI) that collapses to a 9.9% return on capital when capex rises 10% to $24,200 and rent misses by $100 to $1,300. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-265` — construction_loan_stabilization_reserves (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT size a construction loan interest reserve solely for the physical construction duration without adding a post-completion buffer for asset stabilization.
- **WHEN:** Structuring interest reserves on a ground-up commercial or spec construction facility before closing.
- **WHY:** Substantial completion does not immediately produce stabilized operating cash flow; without carry coverage bridging the post-construction lease-up period, the borrower must fund debt service out of pocket before revenue starts.
- **PROOF:** Advice from the Deal Room ('Construction Loans: Draws & Why Your Budget Never Matches the Lender's') highlights that there is zero income coming in on day one while costs accrue continuously, requiring interest reserves sized for both the 6–18 month build and post-completion stabilization time. ([source](https://www.youtube.com/watch?v=Jx2iju5hKrI))

### `REAL-267` — construction_budget_contingency (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT submit a construction budget with less than a 5% to 10% contingency reserve, nor treat that minimum lender buffer as sufficient for combined change orders and project delays.
- **WHEN:** Structuring hard-cost contingency reserves for ground-up development or renovation in volatile labor and material markets.
- **WHY:** Change orders, unforeseen site conditions, and schedule slippage consume a 5–10% contingency faster than anticipated while simultaneously extending interest carry, leaving the project unfunded mid-construction and exposed to lender default risk.
- **PROOF:** Bill Rapp, CCIM (Medallion Funds) notes that lenders require a minimum 5% to 10% contingency reserve, yet that entire buffer vanishes rapidly when mid-project change orders, site issues, and schedule delays compound with rising interest expense. ([source](https://www.youtube.com/watch?v=7WqLYvJJ70A))

### `REAL-269` — construction_takeout_refinance_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT close a construction loan without underwriting the permanent takeout refinance at today's market rates against an inflated cost basis and flat rents.
- **WHEN:** Structuring exit financing and permanent takeout assumptions prior to closing a commercial construction loan.
- **WHY:** Higher development basis coupled with unyielding market rents compresses Debt Service Coverage Ratio (DSCR) below permanent lender thresholds at prevailing rates, trapping the borrower in an un-refinanceable high-rate bridge or construction loan at maturity.
- **PROOF:** Bill Rapp, CCIM (Medallion Funds) identifies exit risk as the #1 mistake borrowers make: rising construction costs raise loan basis while flat rents compress debt coverage (DSCR), eliminating viable refinance options before the project can stabilize. ([source](https://www.youtube.com/watch?v=7WqLYvJJ70A))

### `REAL-276` — bridge_inspection_hands_on_access (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip detailed hands-on climbing inspections of sub-deck steel members simply because a bridge recently completed multi-year seismic retrofits.
- **WHEN:** Scheduling superstructure inspections on 1970s-era steel arch bridges designated as post-earthquake lifeline routes.
- **WHY:** Seismic retrofits address earthquake demands without preventing localized cracking or fatigue in existing sub-deck box beams, and remote observation cannot reliably detect severe member cracks without close-range physical access.
- **PROOF:** Practical Engineering ('What Really Happened at the Hernando de Soto Bridge?', part 1) notes that despite extensive New Madrid Seismic Zone retrofits performed from 2000 to 2015, the near-through box-beam crack on the 1973 Hernando de Soto Bridge was only uncovered during a 2021 climbing inspection. ([source](https://www.youtube.com/watch?v=e8PodEM4Y8g))

### `REAL-284` — saltwater_structure_replacement_reserves (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume code-compliant construction and routine maintenance eliminate full replacement costs for saltwater-exposed structures; start saving 10+ years ahead.
- **WHEN:** When an HOA or property association owns coastal or saltwater-exposed infrastructure such as docks that are built to code and regularly maintained.
- **WHY:** Even properly built and maintained saltwater structures degrade over a predictable service life until most of the structure must be replaced; failing to raise fees incrementally (e.g., ~10%) a decade in advance forces sudden, punitive special assessments.
- **PROOF:** HN Veteran matwood in "Miami building collapse: Letter in April warned of worsening damage" describing a neighborhood HOA with three saltwater docks that raised fees by ~10% and began saving over a decade in advance for inevitable replacement. ([source](https://news.ycombinator.com/item?id=27686670))

### `REAL-287` — concrete_aggregate_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT order or mix concrete with smooth river rock instead of crushed quarry gravel for slabs or structural work.
- **WHEN:** Batching concrete on-site or ordering ready-mix aggregate from a local concrete plant.
- **WHY:** Smooth, rounded river rock fails to mechanically bond with Portland cement paste, causing aggregate to float inside the mix and leading to surface delamination where the top layer peels off.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck's father rejected a ready-mix supplier in the 1960s for using smooth river stone, forcing the owner to haul crushed stone before he would buy their concrete. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-288` — concrete_mix_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT substitute fine mason sand for coarse concrete sand (sharp sand) when mixing structural or flatwork concrete.
- **WHEN:** Selecting sand aggregates for Portland cement concrete versus mortar, block laying, or plaster.
- **WHY:** Fine, uniformly grainy mason sand lacks the coarser angular particles and small stone gradation of concrete sand, reducing interlocking filler strength and compromising concrete matrix density.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck contrasts fine creek-wash mason sand used for brick, block, and plaster against coarse concrete/sharp sand containing small stones required for concrete mixes. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-293` — ready_mix_delivery_qc (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept a "hot load" of ready-mix concrete that has sat in the drum around 1.5 hours or been topped up over leftover mix.
- **WHEN:** Receiving ready-mix concrete trucks on commercial or residential pours, especially late-day or multi-truck deliveries.
- **WHY:** Concrete sitting in the drum begins hydrating and stiffening, forcing drivers to re-temper it with extra water to restore slump, which permanently destroys compressive strength and causes uneven premature setting across the slab.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck explains from 3 years of union warehouse pours in New Jersey that trucks returning with a yard left after 1.5 hours get five fresh yards loaded on top and are watered down to fake slump. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-297` — flatwork_reinforcement_doweling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pour an exterior sidewalk against a house without drilling and doweling rebar into the foundation wall and adding perimeter rebar.
- **WHEN:** Forming and pouring concrete sidewalks or patios directly abutting an existing residential foundation wall.
- **WHY:** Without mechanical dowels pinned into the foundation and continuous perimeter rebar tying the slab together, differential soil settlement causes the independent sidewalk to sink, heave, or tilt back toward the house wall.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): The Handyman contrasts his doweled, perimeter-reinforced sidewalk against every unreinforced neighbor's walk in the neighborhood that settled toward or away from their houses. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-298` — concrete_mix_specification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT specify 3,000 PSI concrete for residential sidewalks or driveways where long-term crack and breakage resistance is needed.
- **WHEN:** Ordering ready-mix concrete strength for residential flatwork, walkways, and vehicle driveways.
- **WHY:** Lower cement-to-sand ratios in 3,000 PSI mixes yield substantially weaker compressive and flexural resistance, causing slabs to fracture easily under point loads, soil movement, or eventual demolition compared to 4,000–4,500 PSI concrete.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): After tearing out brittle 3,000 PSI concrete that broke apart easily, The Handyman upgraded the sidewalk to 4,000 PSI and recommends ~4,500 PSI for driveways. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-323` — modified_bitumen_recover_vs_tearoff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT tear off an existing adhered modified bitumen membrane blindly when removal threatens to damage the underlying roof substrate and a cover-board overlay is feasible.
- **WHEN:** Inspecting a curling or granule-delaminated modified bitumen roof whose underlying substrate remains structurally sound.
- **WHY:** Ripping fully or partially adhered modified bitumen off an existing deck can splinter, gouge, or delaminate the substrate beneath, multiplying structural repair costs when encapsulating with cover board and a new two-ply system preserves the deck.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Goderich Damaged Flat Roof Quote' declined to tear off a failing 5-year-old modified bitumen roof to avoid damaging the existing substrate, specifying a cover-board layer and new two-ply modified system over top instead. ([source](https://www.youtube.com/watch?v=wMBS3nThXSo))

### `REAL-325` — eave_ice_dam_redundancy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a single protective layer at the front eave of a low-slope roof with active ice-damming history; add a second layer of ice-and-water shield.
- **WHEN:** Quoting or installing a flat/low-slope roof recover on a building front experiencing recurring winter ice dams.
- **WHY:** Ice dams trap standing meltwater directly at the perimeter eave and drive water backward uphill underneath standard single-layer membrane edges, causing recurring interior leaks along the front wall.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Goderich Damaged Flat Roof Quote' specified adding a second layer of ice-and-water shield along the front of the building specifically to block recurring ice-dam meltwater from backing underneath the membrane. ([source](https://www.youtube.com/watch?v=wMBS3nThXSo))

### `REAL-327` — cre_multifamily_agency_debt_prepayment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place a fixed-rate agency loan with yield maintenance on a short-term 3-to-5-year value-add multifamily deal.
- **WHEN:** When financing a commercial apartment syndication whose business plan requires rapid renovation and sale or refinance within 3 to 5 years.
- **WHY:** Yield maintenance enforces a daily-calculated prepayment penalty designed to make loan investors whole over a 7-to-10-year horizon, which can consume around 20% of potential investor returns when you exit a value-add deal early.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) on fixed-rate vs. floating-rate apartment loans, citing their own early-exit deals where fixed-rate prepayment penalties wiped out ~20% of investor returns. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-330` — cre_debt_spread_underwriting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume fixed-rate agency loan coupons move 1-to-1 with SOFR or Federal Reserve rate hikes when underwriting debt quotes.
- **WHEN:** When modeling fixed-rate commercial apartment debt during a Fed tightening cycle when borrowers stampede into fixed loans.
- **WHY:** Lenders widen their credit spreads both to protect their own borrowing margins and to capitalize on fixed-debt demand, causing non-linear rate spikes—such as agency fixed rates jumping 150 bps while SOFR rose only 30 to 40 bps—which breaks linear debt-cost assumptions.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) citing recent agency debt performance where fixed-rate agency loans rose 150 basis points while SOFR increased only 30 to 40 basis points. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-331` — cre_bridge_debt_rate_cap_hedging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait until the Federal Reserve is actively announcing aggressive rate hikes to purchase an interest rate cap on floating-rate bridge debt.
- **WHEN:** When structuring or holding a floating-rate commercial apartment bridge loan before aggressive monetary tightening is priced in.
- **WHY:** Once the Fed begins aggressively announcing rate hikes, rate cap insurance becomes astronomically expensive to buy; failing to purchase a low-strike cap preemptively (such as a 25 bps / 0.25% cap bought before hikes) forfeits cheap protection that pays cash flow back as rates climb.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) contrasting astronomical cap pricing during Fed hike announcements with her team's prior-year 25 bps (0.25%) rate cap purchase that generated cash flows. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-344` — cre_exit_cap_rate_sensitivity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model flat or compressing exit cap rates in multifamily syndication pro-formas without stress-testing at least a 100 bps cap expansion and distressed comps.
- **WHEN:** Underwriting 3-to-5-year exit valuations and refinance appraisals on stabilized or value-add commercial multifamily properties.
- **WHY:** Cap-rate expansion destroys asset value even when property operations hold steady, and nearby forced foreclosure trades create lower comparable sales that drag down appraised values across healthy neighboring properties during refinance sizing.
- **PROOF:** The REIT Files shows that on a $25M apartment building with flat NOI, a 1 percentage point (100 bps) rise in exit cap rate drops appraised value by over $4M, while every discounted foreclosure sale in the submarket resets appraisal comps downward for spotless, fully leased neighbors. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-346` — cre_syndication_opex_underwriting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate historical operating expense ratios or 8% annual rent growth into Sunbelt markets exposed to new supply, property insurance surges, and tax reassessments.
- **WHEN:** Building multi-year NOI projections for 1980s–1990s Sunbelt apartment acquisitions competing against newly delivered Class-A supply.
- **WHY:** Renters refuse to pay premiums for painted 1980s units when new properties across the street offer concessions, flattening top-line growth to ~1.4% while non-controllable insurance and tax hikes permanently compress NOI and break DSCR covenants.
- **PROOF:** The REIT Files highlights that across Texas and Florida, property insurance surges, tax reassessments, and elevated payroll, utilities, and turnover costs permanently raised OpEx ratios while Sunbelt vacancies ran 200–400 bps above 5-year averages and rent growth slowed to 1.4%. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-348` — cre_agency_exit_liquidity (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume Fannie Mae and Freddie Mac annual lending caps ($88B each) guarantee an open refinance exit for market-rate luxury Sunbelt value-add renovations.
- **WHEN:** Relying on headline agency liquidity figures as an assumed takeout backstop for market-rate value-add apartment deals.
- **WHY:** Half of the agency mandate is ring-fenced for affordable housing and the remaining capacity enforces strict 1.25x DSCR tests (requiring a >7.6% debt constant cushion at 6.6% over 30 years), leaving non-stabilized luxury renovations locked out of agency exits.
- **PROOF:** The REIT Files explains that although federal regulators set 2026 caps at $88B each ($176B total) for Fannie Mae and Freddie Mac, half of those caps prioritize affordable housing and every loan is strictly gated behind a 1.25x DSCR test, shutting the door on under-covered luxury renovations. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-349` — cre_multifamily_debt_structuring (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on 95%+ physical occupancy and smooth day-to-day property operations to protect a multifamily deal financed with variable-rate floating debt.
- **WHEN:** Evaluating interest-rate risk on stabilized or near-stabilized commercial multifamily assets carrying floating or uncapped variable debt.
- **WHY:** Once occupancy approaches 95–96%, upside cash flow is capped while floating debt service scales without limit during rapid rate hikes, creating an unpayable negative-cash-flow gap that forces foreclosure even on well-operated buildings.
- **PROOF:** Stephen Lee-Thomas ("When Real Estate Gets Real" / Investor Pipeline Engine) recounts his own multifamily foreclosure battle scar where operations ran great at 95–96% occupancy yet the property still could not pay its variable-rate mortgage and went through foreclosure; The REIT Files likewise notes 90%-full apartments default the morning an 80% bridge balloon matures. ([source](https://www.youtube.com/watch?v=ImjL84AyefQ))

### `REAL-350` — cre_workout_and_capital_markets (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT diagnose or underwrite a post-COVID high-rate over-leverage downturn as a 2008–2009 banking credit-liquidity freeze.
- **WHEN:** Structuring workouts, distressed acquisitions, or debt restructurings during a rate-shock cycle when capital remains available in the broader market.
- **WHY:** Waiting for credit markets to "unfreeze" fails when debt liquidity already exists; the underlying failure is an individual property capitalization math problem that requires writing down/right-sizing leverage or forcing a sale rather than expecting cheap liquidity to bail out excess debt.
- **PROOF:** Jacob Clopton (founder of Clopton Capital, ~20 years in CRE finance and interest-rate futures) distinguishes 2008–2009, when interbank and credit liquidity dried up overnight, from the current cycle where liquidity is abundant and 90%+ occupied properties fail purely due to over-levered capital stacks and higher cost of capital. ([source](https://www.youtube.com/watch?v=ImjL84AyefQ))

### `REAL-351` — cre_syndication_equity_sourcing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT take on a mandate to go out and cold-source LP equity for a specific CRE deal unless you already have aligned LP investors in your stable.
- **WHEN:** Deciding whether to commit to raising LP equity on a transaction-by-transaction basis as a capital advisor or co-GP.
- **WHY:** Unlike debt markets where standardized underwriting lets brokers locate new lenders on demand, LP equity relies on deep pre-existing trust and mandate fit; cold-prospecting LP checks mid-deal consistently stalls out and blows closing timelines.
- **PROOF:** Jacob Clopton (Clopton Capital) states that while his firm can build capital markets around senior or sub debt even without an existing lender in-house, for higher cap-stack LP equity "if I don't have an LP investor for this particular deal, I don't go out and try and find it, right? I mean that doesn't work." ([source](https://www.youtube.com/watch?v=ImjL84AyefQ))

### `REAL-363` — mortgage_reit_10q_credit_audit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT buy high-yielding multifamily bridge mortgage REITs for steady income without auditing Form 10-Q non-performing loans, serial loan modifications, and consolidated VIE debt.
- **WHEN:** When underwriting public non-bank bridge lenders whose trailing dividend history appears stable to income investors.
- **WHY:** Bridge borrower defaults and serial loan modifications compress cash earnings and trigger net losses rapidly—erasing a decade of dividend growth as quarterly payouts step down to zero while consolidated variable interest entity (VIE) debt magnifies balance-sheet strain.
- **PROOF:** The REIT Files ('Why Apartment Syndications Trigger Surprise LP Capital Calls') walkthrough of Arbor Realty Trust's October 30 Form 10-Q showing an $85.4M Q3 net loss, 32 NPLs ($647.6M), 13 Q2–Q3 loan modifications, $3.64B VIE debt against $4.57B VIE assets, and dividend suspension from 43¢ to 30¢ to 17¢ to $0. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-364` — nonbank_bridge_adverse_selection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT equate aggressive non-bank debt-fund deal volume with sound collateral quality when regulated banks are passing on the same multifamily bridge loans.
- **WHEN:** When comparing conservative fixed-rate long-term housing operators against high-leverage non-bank bridge lenders competing for deal flow at market peaks.
- **WHY:** Regulated banks avoid aggressive bridge deals with stretched underwriting; non-bank debt funds win that exact adversely selected deal flow and package the floating-rate mortgages into CLOs, leaving them disproportionately exposed when market stress hits.
- **PROOF:** The REIT Files ('Why Apartment Syndications Trigger Surprise LP Capital Calls') contrast between banks that avoided aggressive boom-era bridge loans and non-bank debt funds/mortgage REITs that won them and packaged them into CLOs. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-389` — office_expense_stops (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sign or underwrite an office Base-Year operating-expense stop in a partially vacant building without requiring symmetric 95%–100% occupancy gross-up on the Base Year using the exact same formula as comparison years.
- **WHEN:** Negotiating or auditing modified-gross / full-service gross office leases during building lease-up or high-vacancy periods.
- **WHY:** Because variable costs (janitorial, utilities, management fees) are artificially depressed at 50% occupancy, an un-grossed Base Year triggers phantom expense pass-through spikes as the building leases up—or exposes landlords to audit clawbacks if subsequent years are grossed up asymmetrically.
- **PROOF:** Office lease underwriting documentation (Adventures in CRE) details how unadjusted variable expenses in a partially occupied Base Year distort subsequent-year escalation pass-throughs once occupancy rises, fueling tenant lease-audit disputes and double-dipping claims. ([source](https://www.adventuresincre.com/understanding-leases-office-buildings-part-i/))

### `REAL-391` — hotel_key_money_clawbacks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat hotel brand "key money" as free equity without carving out repayment forgiveness upon operator default or performance failure and explicitly addressing buyer-assumption risk upon asset sale.
- **WHEN:** Negotiating upfront key-money inducements in long-term branded Hotel Management Agreements or acquiring key-money-encumbered hotels.
- **WHY:** Without an explicit forgiveness trigger tied to performance-test termination, firing an underperforming brand manager forces the owner to refund unamortized key money—and Host Hotels' 2024 Form 10-K ($680M Ritz-Carlton O'ahu purchase net of $45M Marriott key money) shows how massive these embedded obligations can be.
- **PROOF:** Akerman LLP's hospitality practice analysis documents that hotel key money amortizes straight-line over 15–20 year HMA terms with immediate repayment clawbacks on early termination unless waived for operator default/performance failure, and buyers on sale frequently inherit contingent repayment exposure for cash the seller pocketed. ([source](https://www.akerman.com/en/perspectives/alternatives-to-key-money-in-hotel-management-agreements.html))

### `REAL-398` — commission_callback_margin_phantom (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pay HVAC technicians immediate commissions on gross invoiced revenue while accounting for warranty callbacks in separate service P&L buckets
- **WHEN:** Designing field-technician compensation plans and job-costing accounting workflows in residential HVAC and plumbing operations
- **WHY:** Paying spiffs on top-line revenue at invoice completion incentivizes rushed installations by under-trained crews amidst 20%–25% annual attrition. Because manufacturer parts warranties exclude diagnostic labor, freight, and replacement refrigerant—and ERP/FSM tools book callbacks as standalone zero-revenue service tickets—the install division shows illusory 35%–40% margins while senior techs burn out fixing peers' rework.
- **PROOF:** Industry postmortem data shows 20%–25% tech attrition (costing $5,000 to 100%+ of salary) plus immediate sales commissions leave original installs showing 35%–40% paper gross margin while unbilled callbacks, freight, and secondary refrigerant bleed cash flow. ([source](https://tradies-success-academy.com/articles/why-do-warranty-callbacks-keep-eating-my-profit-every-month-hvac/))

### `REAL-406` — subsurface_utility_integration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch deep urban tunneling under a fragmented design-bid-build structure without pre-mapped subsurface utilities and unified owner-contractor integration before design reaches maturity.
- **WHEN:** When excavating multi-contract underground transit corridors beneath historic dense cities with undocumented legacy utilities and active structures.
- **WHY:** Separating designers from contractors across scores of contracts turns inaccurate as-built maps, undocumented sewers, and multi-path groundwater leaks into unattributable blame wars and thousands of hours of disputed claims.
- **PROOF:** Boston Big Dig (NASA APPEL case study by former deputy general counsel Virginia Greiman, 2025): Big Dig integrated project management only on 1 July 1998 when design was 99% and construction 45.9% complete, required 1,500 unanticipated mitigation agreements and relocating 29 miles of utilities across 31 firms, and spent >2,000 expert hours failing to isolate sole fault for Fort Point Channel leaks as costs grew from $2.56B to $14.8B. ([source](https://www.nasa.gov/wp-content/uploads/2025/09/appel-the-big-dig.pdf))

### `REAL-407` — facility_system_geometric_lockin (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER freeze structural building geometry or subterranean tunnel clearances before locking the kinematic envelope and maintenance-track requirements of embedded automated transit systems.
- **WHEN:** When architects finalize concrete terminal shells and underground tunnels ahead of procuring specialized automated baggage or people-mover hardware.
- **WHY:** Shoe-horning high-speed mechanical tracks into pre-cast structural envelopes forces sub-minimum curve radii that generate excessive lateral acceleration and bag ejection, while excluded tenant stakeholders force late spatial redesigns that cascade through both hardware and control software.
- **PROOF:** Denver International Airport case study (Calleam Consulting, 2008, citing Logplan 1994 & de Neufville 1994): terminal and tunnel shells were designed before BAE's April 1992 airport-wide contract (agreed in 3 sessions excluding airlines); altering concrete later would have cost $100M, forcing sharp turns that ejected bags off carts and halving speed from 60 to 30 cars/min while late airline ski-rack and maintenance-track change orders broke the schedule. ([source](https://calleam.com/WTPF/wp-content/uploads/articles/DIABaggage.pdf))

### `REAL-418` — post_tensioned_bridge_nodes (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT route hollow utility conduits, drain pipes, or unroughened concrete cold joints through a primary truss-to-deck nodal transfer zone.
- **WHEN:** When detailing congested cast-in-place or precast concrete truss nodes where diagonal compression struts meet tension ties and post-tensioning anchorages.
- **WHY:** Hollow sleeves create abrupt stiffness discontinuities that redirect load paths and concentrate stress along void borders, while smooth unroughened cold joints lose cohesive interlock after the first falsework-removal crack, leaving slip unstoppable even at extreme friction coefficients.
- **PROOF:** FIU Pedestrian Bridge collapse (2018): NTSB HAR-19/02 Section 2.4.2 documented four hollow vertical pipe sleeves and a horizontal drain pipe inside the 24-inch-wide node 11/12 diaphragm—all five bordering failure planes—alongside an unroughened cold joint; LS-DYNA modeling in STRUCTURE Magazine showed even a 1.4 friction coefficient could not prevent cold-joint slip without shear keys. ([source](https://www.structuremag.org/article/deadly-miami-pedestrian-bridge-collapse/))

### `REAL-290` — concrete_surface_finishing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT paint freshly poured concrete before allowing roughly 30 days for internal mixing water to escape.
- **WHEN:** Applying paint or surface coatings over newly placed Portland cement slabs, walls, or masonry.
- **WHY:** Trapped mixing water continues migrating outward through concrete pores after placement, building vapor and hydrostatic pressure behind premature paint films and causing blistering or peeling.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck explicitly warns that concrete holds mixing water internally and normally needs 30 days for that moisture to exit through its pores before painting. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-291` — concrete_waterproofing_curing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let newly poured concrete dry out rapidly instead of keeping it wet during hydration curing (up to 30 days on bridges).
- **WHEN:** Curing newly placed structural slabs, bridge decks, or exterior flatwork after finishing.
- **WHY:** Allowing moisture to evaporate too quickly starves the Portland cement hydration reaction before full crystal reformation occurs, leaving the surface weaker and prone to mud-pie shrinkage curling.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck notes that bridge crews keep concrete wet for 30 days because keeping water in longer makes the cured concrete significantly harder. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-295` — ready_mix_delivery_qc (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume consecutive ready-mix trucks on a multi-load slab pour have uniform strength or drying speed without checking each load.
- **WHEN:** Placing large continuous warehouse or commercial floors supplied by multiple sequential concrete trucks.
- **WHY:** Load-to-load variations in drum dwell time, added re-tempering water, or cement proportioning create localized weak bays and mismatched set times that wreck finishing schedules and produce isolated structural failure zones.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Drawing on New Jersey union warehouse pours, Haduck notes one truck dries much faster or cures weaker than the next depending on batch age and cement content. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-300` — concrete_form_stripping_finishing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait until the day after pouring to strip step forms or repair rough spots and honeycombing on exposed faces, especially in 98°F heat.
- **WHEN:** Pouring formed concrete steps or vertical edges during hot weather (~98°F) where initial set accelerates rapidly.
- **WHY:** Once concrete hardens overnight, surface voids, form lines, and honeycombing cannot be floated or troweled smooth monolithically, forcing brittle thin-patch repairs that fail to bond like fresh same-day finishing.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): In ~98°F weather, the crew stripped the step form 20–25 minutes into the pour while still workable to trowel out honeycombing immediately rather than waiting until tomorrow. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-301` — concrete_pour_crew_logistics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT attempt a ready-mix truck delivery solo without at least two workers or verifying you can beat the driver's 10-minute-per-yard unload clock.
- **WHEN:** Scheduling a ready-mix concrete truck pour into wheelbarrows and forms on residential flatwork.
- **WHY:** A single worker wheeling, dumping, shoveling, and screeding cannot keep pace with the 10-minute-per-yard truck schedule, risking standby penalties, premature set in the forms before screeding, and cold joints between loads.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): Explains that drivers give a lone worker 10 minutes per yard (only 25 minutes for 2.5 yards) to move, shovel, and screed concrete, requiring one person on the wheelbarrow and one placing/screeding. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-302` — concrete_edge_tooling (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave poured sidewalk edges square or finish with only square-cornered trowels when a bullnose edge and rounded trowel prevent defects.
- **WHEN:** Performing final edge tooling and fine troweling on fresh concrete sidewalks and slabs.
- **WHY:** Untooled 90-degree slab corners concentrate impact stress and chip away easily after curing, while sharp-cornered trowels dig into fresh paste and leave permanent ridges and drag lines across the finished surface.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): Shows using an edging trowel to form a chip-resistant bullnose corner and switching to a trowel circular on both ends to eliminate finishing lines. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-315` — flat_to_pitched_shingle_tie_in (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER butt a flat roof cover board, base sheet, or cap sheet against the bottom edge of adjacent shingles without tucking them up underneath at least the third course of shingles.
- **WHEN:** Tying a flat roof modified bitumen replacement into an adjacent sloped shingled roof section.
- **WHY:** If the flat roof layers stop at or below the bottom shingle edge instead of running up under the third course, wind-driven rain and runoff shedding down the pitched slope will travel backward beneath the membrane edge and leak into the building.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Fix Flat Roof Bayfield Ontario' tucked the Sopra-board, base sheet, and cap sheet up underneath the third course of shingles so water shedding down the pitched roof cannot back-flow under the membrane. ([source](https://www.youtube.com/watch?v=1q2Qwbf05JU))

### `REAL-317` — flat_roof_window_sill_flashing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip tucking roofing membrane beneath a tight window frame sill clearance (even a single finger-width gap) or omit re-flashing and re-caulking the sill bottom.
- **WHEN:** Replacing a flat roof that terminates tightly underneath an exterior window frame with minimal vertical clearance.
- **WHY:** When clearance under a window frame is roughly one finger wide, stopping the membrane short of the frame leaves an unsealed capillary path where wind-driven rain and snowmelt running down the window casing seep straight behind the roof edge.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' worked the modified bitumen up into a finger-width clearance beneath the window frame, re-flashed the bottom of the window, and re-caulked the joint to stop infiltration. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))

### `REAL-319` — modified_bitumen_wall_lapping (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT terminate the cap sheet lower than or flush with the top edge of the base sheet at a siding or wall tie-in; always run the cap sheet higher than the base sheet.
- **WHEN:** Torch-welding and layering base and cap sheets up behind removed siding or wall flashing at a roof-to-wall intersection.
- **WHY:** If the base sheet extends above the cap sheet or terminates at the same elevation, water running down the wall sheathing or behind siding can catch the exposed base-sheet lip and migrate underneath the two-ply assembly.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' explicitly ran the base sheet high up the wall behind the removed vinyl siding and ran the cap sheet seal even higher above it so water had no path to get back underneath. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))

### `REAL-320` — siding_removal_reinstallation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT strip existing vinyl siding off a roof-to-wall tie-in without numbering every removed panel in sequence before stacking them.
- **WHEN:** Temporarily removing vinyl siding courses around complex roof, window, and flashing intersections to install behind-wall waterproofing.
- **WHY:** Custom-cut end pieces, J-channel notches, and weathered panels around tight roof-to-window transitions will not align cleanly if mixed up, turning reassembly into trial-and-error guesswork that risks damaged locks or visible gaps.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' numbered every single removed piece of vinyl siding in a box so each panel went back into its exact original slot after the behind-siding flashing was completed. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))

### `REAL-399` — seer2_a2l_installation_rework (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT price SEER2 and R-454B (A2L) equipment replacements using legacy R-410A flat-rate labor hours without digital commissioning buffers
- **WHEN:** Updating HVAC flat-rate price books and field installation checklists for post-SEER2 and A2L refrigerant equipment rollouts
- **WHY:** SEER2 variable-speed blowers, communicating control boards, and mildly flammable A2L refrigerants demand longer evacuation, nitrogen brazing, and strict static-pressure/airflow verification. Leaving legacy labor estimates unadjusted causes technicians to skip commissioning steps under time pressure, triggering peak-summer low-pressure faults and unbilled warranty truck rolls.
- **PROOF:** Transitioning to SEER2 efficiency rules and mildly flammable A2L refrigerants (R-454B) requires heavier variable-speed coils/blowers, A2L-rated leak detectors, nitrogen brazing, and mandatory static-pressure/superheat QA logs, otherwise tripping communicating faults and callbacks. ([source](https://tradies-success-academy.com/articles/how-hvac-technicians-can-stop-warranty-callbacks-eating-profit/))

### `REAL-419` — flat_slab_punching_shear (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT drag or roll heavy rooftop mechanical equipment across a flat-plate concrete roof slab instead of craning and re-supporting it over engineered column transfer beams.
- **WHEN:** When relocating multi-ton chillers, cooling towers, or generators across an existing flat-slab roof due to noise complaints or mechanical layout changes.
- **WHY:** Point-loading rollers impose concentrated moving shear and impact shock across an un-beamed slab span, fracturing concrete around column heads so continuous operational vibration propagates radial punching-shear cracks until the column punches upward through the roof.
- **PROOF:** Sampoong Department Store collapse, Seoul (June 29, 1995; 502 dead, 937 injured): Forensic reports documented that three rooftop cooling towers totaling 87 tons (over 4x roof design load) were dragged on rollers across the fifth-floor roof slab in 1989 instead of lifted by crane, severely cracking the slab around column 5E before continuous chiller vibration triggered punching-shear collapse. ([source](https://times.seoultech.ac.kr/en/reports/?idx=225&category=17))

### `REAL-428` — differing_site_conditions (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip reviewing available as-built drawings or attending pre-bid site walks assuming a Type I Differing Site Conditions clause protects uninspected visible or documented conditions
- **WHEN:** When performing pre-bid diligence on renovation, earthwork, or public infrastructure contracts containing site-inspection representations
- **WHY:** A contractor is charged with all knowledge obtainable by an ordinary prudent inspection—including pre-bid conference disclosures, available original building plans, and surface clues like grilles—extinguishing Type I DSC claims for conditions that looked hidden only in the new bid set.
- **PROOF:** Cook v. Oklahoma Board of Public Affairs & Hoffman Constr. Co. (Legal 500 analysis): a contractor was barred from Type I DSC recovery after a hasty drive-through and skipping pre-bid conferences (Cook), and a subcontractor was denied recovery to remove 12,000 ft of hidden ductwork because available original building plans and visible ceiling grilles/registers would have alerted an ordinary prudent bidder (Hoffman). ([source](https://www.legal500.com/intelligence/united-states/real-estate-and-construction/will-a-duty-to-inspect-the-site-adversely-affect-a-differing-site-conditions-claim))

### `REAL-434` — cercla_superfund_diligence (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER close a commercial acquisition relying on a 6-to-12-month-old Phase I ESA or expired ASTM E1527-13 standard without refreshing the five 180-day components
- **WHEN:** When closing delays push a transaction past day 180 from the earliest of interviews, lien search, government records review, site walk, or EP declaration
- **WHY:** Under 40 CFR 312.20(a)-(b), the overall report expires at one year, but five core elements expire at 180 days, silently rendering a 7-to-11-month-old report legally non-compliant; likewise, reusing a seller's report without updating buyer-specific 312.20(c) knowledge destroys AAI.
- **PROOF:** Under 40 CFR 312.11 and 312.20(a)-(c) (87 FR 76578 and 89 FR 52389), ASTM E1527-13 expired Feb. 13, 2024 and E2247-16 expired June 24, 2025, while any Phase I whose interviews, lien search, government records review, visual inspection, or EP declaration is >180 days old at closing fails AAI despite sitting inside the 1-year window. ([source](https://isienvironmental.com/blog/what-is-a-phase-i-environmental-site-assessment-report/))

## Tier B — Behavioral, Cognitive & Social Mechanics (7)

### `REAL-263` — sponsor_underwriting_audit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a sponsor who guessed renovation costs without contractor bids used conservative leasing assumptions elsewhere in the pro forma.
- **WHEN:** Auditing a syndicator or sponsor's value-add underwriting model when one side of the budget relies on unverified estimates.
- **WHY:** Unverified capex guesses and aggressive rent assumptions stem from the same behavioral root cause—wishful spreadsheet underwriting—meaning unvetted cost lines signal correlated overstatement across revenue and return projections.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') observes that the exact deals running wildly over budget are frequently the same deals leasing below range because spreadsheet optimism in budgeting almost always guarantees optimism in leasing projections. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-270` — commercial_construction_underwriting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT underwrite or pitch commercial construction financing like a residential A-lender borrower-income box; commercial lenders qualify the asset's structure rather than binary borrower checklists.
- **WHEN:** Transitioning from residential mortgage brokering or borrowing into commercial construction and CMHC MLI Select takeout financing.
- **WHY:** Treating commercial construction as a rigid personal-income approval leads brokers and sponsors to misprice asset-level cash flow, capital structure, and non-traditional structuring levers needed to get complex construction-to-permanent deals approved.
- **PROOF:** Hardik Sohi (Peak Hill Capital, formerly Merix and CMI) on Clover Mortgage's 'Mortgages Uncensored' explains that residential A-lending is a black-and-white borrower-qualification box, whereas commercial and construction lending shifts focus to qualifying the asset and creatively structuring variable-heavy deals. ([source](https://www.youtube.com/watch?v=2D59omqS2sI))

### `REAL-285` — joint_ownership_repair_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enter joint-ownership real estate without protections against a co-owner majority voting down or stalling critical structural repair assessments.
- **WHEN:** When evaluating or holding an individual unit in a jointly owned condominium or HOA building where major capital repairs require a majority vote.
- **WHY:** A cost-averse majority can hold safety-conscious minority owners hostage by delaying urgent remediation; if structural decay escalates toward collapse, the minority owner is trapped between staying in an unsafe building or selling a lethal defect to an unwitting buyer.
- **PROOF:** HN Veteran themaninthedark in "Miami building collapse: Letter in April warned of worsening damage" analyzing how joint-ownership voting traps minority condo owners when majorities block repairs. ([source](https://news.ycombinator.com/item?id=27686670))

### `REAL-352` — cre_syndication_lp_cashflow_metrics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat an accruing 8% preferred return in a syndication model as proof of cash health or insulation against a dilutive LP capital call.
- **WHEN:** Reviewing quarterly LP updates or syndication pitch decks advertising high preferred returns alongside suspended distributions and bridge debt.
- **WHY:** Paper pref accruals mask ongoing operational and escrow cash burn; when a bridge maturity or cap renewal hits, LPs face a prisoner's dilemma between wiring fresh capital into a distressed loan or suffering severe dilution from rescue equity.
- **PROOF:** The REIT Files warns that 8% preferred return hurdles accrue purely on paper without a single dollar leaving the bank, leaving passive doctors, engineers, and retirees blindsided by formal capital call letters where declining to wire fresh cash allows rescue capital to dilute their equity stake. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-355` — syndication_gp_fee_alignment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT invest in a multifamily syndication where the sponsor collects upfront acquisition fees at closing and ongoing gross-rent management fees without downside performance alignment.
- **WHEN:** When reviewing the sponsor compensation waterfall and fee schedule in a real estate syndication offering before wiring funds.
- **WHY:** Fees taken off the top at closing and on every dollar of collected rent allow the general partner to extract millions in cash even while the underlying deal bleeds out and incinerates 100% of passive LP equity, creating structural misalignment from day one.
- **PROOF:** Cashflow Anatomy ('How One Man Lost 3,200 Apartments in a Single Morning') analysis of Applesway Investment Group's fee structure, where Jay Gajaveli collected acquisition and management fees while LPs lost their retirement and college funds. ([source](https://www.youtube.com/watch?v=yRr9z1RVWr0))

### `REAL-437` — ground_lease_resets (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT renegotiate institutional ground leases years before scheduled resets without an independent fair-market appraisal and conflict-screened governance
- **WHEN:** When a fee-owner board restructures a landmark ground lease over a decade early to support $175M+ bond borrowing while trustees hold client ties to the lessee
- **WHY:** Locking in below-market stepped rents without an independent FMV valuation permanently impairs the fee owner's endowment cash flows while creating rigid multi-decade escalations that destabilize future lessees when office market rents diverge.
- **PROOF:** As documented by the Committee to Save Cooper Union, in 2006—12 years before the Jan. 1, 2018 expiration—Cooper Union trustees (including William Sandholm, COO of Tishman Speyer client Rose Associates) renegotiated the Chrysler Building lease to $32.5M in 2018 (one-third of the $97.5M value implied to the WSJ), $41M in 2028, and $55M in 2038; Abu Dhabi Investment Council paid $800M for 90% of the leasehold in 2008 versus a 2009 $420M lease-stream appraisal. ([source](http://savecooperunion.org/updates/what_if_coopers_annual_rent_from_the_chrysler_building_was_tripled.php))

### `REAL-321` — shingle_tie_in_aesthetics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT discard intact aged shingles and substitute new shingles during a flat-roof tie-in when the existing shingles can be carefully salvaged and reinstalled.
- **WHEN:** Removing lower courses of an existing sloped shingle roof to tuck new flat-roof membrane and flashing underneath.
- **WHY:** New shingles have not weathered at the same rate as the surrounding roof, creating an obvious color mismatch and visible patch-job appearance that triggers homeowner dissatisfaction even when the roof is watertight.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' carefully saved and reinstalled the original aged shingles after tying in the flat roof underneath so the finished repair blended seamlessly rather than looking like a patch job. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))
