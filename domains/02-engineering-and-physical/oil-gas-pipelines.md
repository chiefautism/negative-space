# Oil & Gas, Offshore & Pipelines (`88` distilled walls · `25` Diamond S3)

> Well blowouts, H2S olfactory fatigue, CUI corrosion, water hammer & hydrates  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (72)

### `OIL-001` — blowout_preventer_mechanics (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** Do NOT assume a closed-in drill pipe stays straight and centered inside a subsea Blowout Preventer (BOP) when high internal-to-external differential pressure develops, nor assume standard blind shear rams can sever pipe under those conditions.
- **WHEN:** Shutting in an offshore oil/gas well during a kick when annular preventers/pipe rams seal the annulus while reservoir flow pressurizes a top-closed drill pipe.
- **WHY:** Even heavy drill pipe contains minute, invisible bends whose outward side has slightly greater length and surface area; high internal-vs-external differential pressure exerts a larger force on the longer side ("effective compression"), buckling the pipe off-center beyond the cutting reach of blind shear ram blades.
- **PROOF:** US CSB investigation of the April 20, 2010 Deepwater Horizon (Macondo Prospect) blowout: sealing the annular space while reservoir pressure built inside the top-closed drill pipe created differential pressure that buckled the pipe off-center via effective compression, pushing it outside the blind shear ram blades' reach and causing an 87-day, 5-million-barrel spill. ([source](https://www.youtube.com/watch?v=FCVCOWejlag))

### `OIL-041` — maritime_economic_loss_rule (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expect to recover pure economic losses in maritime limitation proceedings when a sunken rig damages a third party's subsea pipeline rather than your own physical property.
- **WHEN:** Third-party offshore producers suffering revenue or throughput interruptions after a hurricane-displaced jack-up rig sinks onto midstream subsea pipelines owned by other companies.
- **WHY:** Under the maritime economic-loss rule, claimants lacking physical damage to their own property are precluded from recovering purely economic losses caused by wreckage settling atop pipelines owned by third parties (such as midstream pipeline operators), warranting summary judgment dismissal.
- **PROOF:** In Re the Complaint of Pride Offshore, Inc. (S.D. Tex. 2011) — Court granted Pride Offshore's summary judgment motion under the economic-loss rule against Century Exploration after Hurricane Ike sank the PRIDE WYOMING onto pipelines owned by Williams Companies and Tennessee Gas Pipeline Company. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-051` — refinery_piping_statute_of_repose (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume personal-injury claims against an EPC contractor for defective refinery piping and heat-exchanger installations remain viable until an explosion occurs.
- **WHEN:** Workers are injured in a petroleum refinery fire or explosion allegedly caused by negligent design, manufacture, and installation of process units (e.g., pre-heater/heat exchanger 6E-10 and associated valves and piping) beyond a 10-year repose window.
- **WHY:** Ten-year real-property improvement statutes of repose such as Mississippi Code Annotated § 15-1-41 (1972) bar suits against the design-build contractor via summary judgment, even when plaintiffs contest legislative shortening of the period or raise Fourteenth Amendment challenges.
- **PROOF:** Smith v. Fluor Corp., 514 So.2d 1227 (Miss. 1987): consolidated injury suits over December 26, 1983 Amerada Hess Black Creek Petroleum Refinery explosion barred at summary judgment under MCA § 15-1-41. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-062` — eor_residue_gas_h2s_contamination (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER permit residential or lessor domestic tap-offs on oilfield residue gas return lines in fields slated for secondary-recovery operations.
- **WHEN:** When secondary recovery methods (such as CO2/miscible flooding in a unitized oil field) alter produced-gas composition routed into field residue lines.
- **WHY:** Secondary recovery can sharply elevate carbon dioxide and hydrogen sulfide concentrations in field residue gas to lethal inhalation and explosion levels, and scrubbing distributed field residue lines to domestic-grade safety is technically and economically infeasible—forcing even the operator to abandon residue gas inside its own buildings.
- **PROOF:** Chevron U.S.A. Inc. v. Stoker, 666 S.W.2d 379 (Tex. App.—Eastland 1984) (secondary recovery in the SACROC Unit drove CO2 and H2S in field residue lines to undisputed unsafe levels risking explosion or death by inhalation; Chevron found no feasible method to make the residue system safe for domestic taps and converted its own buildings to electricity). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-064` — offshore_pipeline_anti_indemnity_law (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume contractor indemnity clauses on unmanned Gulf of Mexico gas transmission platforms are exempt from the Louisiana Oilfield Anti-Indemnity Act.
- **WHEN:** When an interstate gas transmission pipeline contracts for offshore platform maintenance (such as painting and sandblasting) on platforms unrelated to drilling wells.
- **WHY:** Even when the pipeline owns or operates zero wells and acts solely as a common-carrier transporter picking up gas at remote tailgates or offshore producers, appellate courts will reverse summary judgment exempting the contract unless detailed platform-level facts prove the work does not "pertain to a well" under Louisiana law.
- **PROOF:** Transcontinental Gas Pipe Line Corp. v. Transportation Insurance (5th Cir. Feb. 20, 1992) (Fifth Circuit reversed summary judgment for Transco and remanded, holding the record was insufficient to rule as a matter of law that Louisiana's anti-indemnity statute did not bar indemnity in APS's painting/sandblasting contract for Transco's unmanned Gulf platforms). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-066` — deepwater_negative_pressure_testing (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER accept a negative pressure test as a pass when drill pipe pressure builds (e.g., 1,000-1,400 psi) even if the kill line reads 0 psi with zero flow.
- **WHEN:** Conducting a negative pressure test to verify well barriers before displacing heavy drilling mud with seawater during deepwater temporary abandonment.
- **WHY:** Both lines communicate with the same wellbore; a viscous spacer or closed valve can plug the narrower kill line and mask live reservoir inflow, while a 1,400 psi drill pipe buildup proves hydrocarbons are leaking past the bottom cement barrier.
- **PROOF:** Failure Point Docs & Fractograph Deepwater Horizon Macondo postmortem: drill pipe climbed to 1,400 psi while the kill line sat at 0 psi for 30 minutes; the Chemical Safety Board later proved the crew's invoked 'bladder effect' does not exist. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-067` — wellbore_barrier_verification (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat a passing positive pressure test (e.g., holding 2,500 psi outward) as proof that production casing cement or the shoe track isolates the pay zone.
- **WHEN:** Testing casing and wellhead integrity prior to underbalancing the wellbore for temporary abandonment.
- **WHY:** A positive pressure test pushes pressure outward against the steel casing and upper seals, checking casing integrity only and providing zero verification that cement below the float collar blocks inward reservoir pressure.
- **PROOF:** Failure Point Docs Deepwater Horizon Macondo postmortem: Macondo's positive pressure test held at roughly 2,500 psi on April 20, yet failed to expose the porous, unsealed cement below the float collar. ([source](https://www.youtube.com/watch?v=IEmQOz4967U))

### `OIL-074` — surface_blowout_diversion (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER route a high-rate blowout or surging riser gas kick into the rig's mud-gas separator instead of venting overboard downwind through the 14-inch diverter line.
- **WHEN:** Responding to mud erupting onto the drill floor and high-volume methane surging out of a subsea marine riser.
- **WHY:** A mud-gas separator is sized only for minor gas pockets; blowout volumes instantly overwhelm it and dump a dense explosive methane cloud onto the main deck and into diesel generator air intakes, causing engine overspeed and explosions.
- **PROOF:** Fractograph & Failure Point Docs Macondo postmortem: flow was routed into the mud-gas separator rather than the 14-inch overboard diverter; the separator overwhelmed within seconds and vented raw methane straight into Engine Room Three's open air intakes, detonating at 9:49 p.m. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-080` — insolvency_aro_super_priority (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER underwrite senior secured E&P or quarry debt on the assumption that a bankruptcy receiver can disclaim dead wells and distribute profitable asset proceeds to secured lenders.
- **WHEN:** When pricing first-lien reserve-based loans, acquisition debt, or distressed credit over mature oil, gas, or aggregate assets with end-of-life AROs.
- **WHY:** When end-of-life abandonment obligations are classified as public regulatory duties rather than provable financial claims, receivers cannot abandon uneconomic wells under insolvency statutes, granting environmental liabilities de facto super-priority that wipes out secured creditor recoveries.
- **PROOF:** In Orphan Well Association v. Grant Thornton Ltd., 2019 SCC 5 (Redwater), the Supreme Court of Canada ruled AER abandonment and reclamation orders are non-provable public duties rather than bankruptcy claims, forcing liquidation proceeds from producing wells to pay AROs ahead of secured lenders—a rule later extended beyond oil and gas in Re Mantle Materials Group. ([source](https://www.scc-csc.ca/judgments-jugements/cb/2019/37627/))

### `OIL-081` — offshore_predecessor_decommissioning_liability (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat a divestiture of late-life offshore Outer Continental Shelf leases with buyer ARO-assumption indemnities as a permanent release from plugging and abandonment liability.
- **WHEN:** When divesting or underwriting balance-sheet liabilities for mature offshore oil and gas platforms, wells, and pipelines in federal OCS waters.
- **WHY:** Federal OCS decommissioning liability attaches joint-and-severally to every prior lessee in the chain of title when the obligation accrued; if a thinly capitalized buyer files Chapter 11 and returns idle blocks, BOEM/BSEE compels predecessors to fund 100% of P&A costs regardless of contractual indemnities.
- **PROOF:** After Apache sold Gulf of Mexico Shelf assets to Fieldwood Energy for ~$3.75B in 2013, Fieldwood's August 2020 Chapter 11 (facing $9B–$12B in BOEM/BSEE decommissioning estimates) pushed ~187 leases back onto predecessors under 30 CFR § 556.604 / § 250.1701, forcing Apache to book a $1.2B contingent liability ($446M net loss) and hitting BP (~$422M) and Chevron. ([source](https://media.clarkhill.com/wp-content/uploads/2021/03/15103947/THE-FIELDWOOD-ENERGY-SAGA.pdf))

### `OIL-083` — sec_full_cost_ceiling_test (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER ignore the 12-month trailing first-day-of-month pricing lag under SEC Regulation S-X Rule 4-10 when modeling full-cost E&P book equity and debt covenants.
- **WHEN:** When auditing full-cost upstream E&P balance sheets, net-worth loan covenants, or post-acquisition purchase price allocations during volatile commodity cycles.
- **WHY:** Because the Rule 4-10 ceiling test averages 12 historical first-day-of-month prices rather than forward strips, sharp or prolonged commodity drops force cumulative non-cash write-downs that cannot be written back up when spot prices recover, permanently eroding book equity.
- **PROOF:** Under SEC Regulation S-X Rule 4-10 full-cost accounting, E&P issuers must run a quarterly ceiling test using the unweighted arithmetic average of the first-day-of-the-month commodity price for the preceding 12 months, triggering mandatory non-cash impairment write-downs whenever capitalized costs exceed the ceiling. ([source](https://www.sec.gov/Archives/edgar/data/1506932/000110465913082888/R12.htm))

### `OIL-084` — midstream_dedication_365_rejection (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER build dedicated midstream gathering pipelines or underwrite ship-or-pay Minimum Volume Commitments assuming acreage dedications automatically survive Chapter 11 rejection as real property covenants.
- **WHEN:** When drafting upstream-midstream gathering, processing, and MVC dedication contracts tied to dedicated oil and gas acreage.
- **WHY:** If a gathering dedication applies only to severed hydrocarbons at the wellhead or lacks strict state-law privity and real-property conveyance language, a distressed E&P debtor can reject the contract under 11 U.S.C. § 365, leaving the midstream operator with stranded pipe and a general unsecured claim.
- **PROOF:** In In re Sabine Oil & Gas Corp., the bankruptcy court authorized the debtor under 11 U.S.C. § 365 to reject midstream gathering agreements as executory contracts because under applicable Texas law they lacked horizontal/vertical privity and failed to touch and concern the mineral estate as covenants running with the land. ([source](https://www.hfblaw.com/blog/take-it-or-leave-it-gathering-agreements-in-a-post-sabine-world))

### `OIL-085` — vpp_stream_bankruptcy_recharacterization (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER embed lender-like default acceleration, minimum volume guarantees, or downside price floors inside a Volumetric Production Payment or metal stream intended to sit outside a bankruptcy estate.
- **WHEN:** When structuring non-dilutive commodity financings via Volumetric Production Payments (VPPs), ORRIs, or mineral streaming agreements.
- **WHY:** When a funder retains debt-like protections instead of bearing genuine mineral-in-place production and price risk, bankruptcy courts recharacterize the transaction as a disguised financing, pulling the revenue stream back into the debtor's estate and priming or cramming down the funder.
- **PROOF:** As analyzed in Chapter 11 litigation such as In re ATP Oil & Gas, courts evaluate risk-shifting, remedies upon default, and pricing mechanics to decide whether a purported VPP or stream conveyance is a disguised secured loan subject to the automatic stay, cramdown, DIP priming, or unsecured status if backup liens were unperfected. ([source](https://www.willkie.com/publications/2015/04/business-reorganization-and-restructuring-digest))

### `OIL-086` — carved_out_production_payment_tax (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat a carved-out Volumetric Production Payment as an immediate asset sale for U.S. federal income tax simply because it is conveyed as a real-property interest for bankruptcy insulation.
- **WHEN:** When modeling after-tax cash flows, gain/loss recognition, and depletion eligibility for U.S. oil, gas, and mining production-payment financings.
- **WHY:** U.S. tax law intentionally diverges from state property law: IRC § 636(a) treats a carved-out VPP as debt rather than a sale, leaving the producer taxed on future production revenues dedicated to repaying the VPP and denying the buyer cost/percentage depletion on an economic interest.
- **PROOF:** Under IRC § 636(a), a carved-out production payment is statutorily treated as a mortgage loan on the mineral property rather than an economic interest transferred out, meaning upfront cash is non-taxable loan proceeds and extracted production used to satisfy the VPP remains gross income to the operator. ([source](https://www.law.cornell.edu/cfr/text/26/1.636-1))

### `OIL-088` — hedge_variation_margin_squeeze (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER enter large short swap or collar derivative hedges without sizing cash/LOC revolver headroom for overnight variation-margin calls during violent upward price spikes.
- **WHEN:** When executing forward commodity swaps or collars to lock in E&P debt-service cash flows under margined ISDA or exchange-cleared credit support annexes.
- **WHY:** Physical reserves in the ground are illiquid while derivative variation margin settles daily in cash; a sharp price rally triggers immediate multi-hundred-million-dollar collateral calls before wellhead revenues are collected, creating a paradoxical liquidity crisis at peak commodity prices.
- **PROOF:** During the 2022 natural gas price surge toward ~$10/mmBtu, out-of-the-money short derivative hedges forced U.S. gas producers including EQT Corporation and Chesapeake Energy to post massive overnight cash collateral and letters of credit for variation-margin calls despite holding appreciating physical gas reserves. ([source](https://www.sec.gov/Archives/edgar/data/33213/000003321323000008/eqt-20221231.htm))

### `OIL-090` — percentage_depletion_65_percent_cap (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume statutory oil-and-gas percentage depletion provides an unconditional tax shield during low-income or debt-restructuring years without enforcing the 65% taxable-income cap.
- **WHEN:** When modeling U.S. after-tax royalty distributions, IRC § 263(c) IDC-heavy drilling budgets, or distressed E&P tax shields.
- **WHY:** Because IRC § 613A(d)(1) caps percentage depletion at 65% of taxable income, aggressive upfront Intangible Drilling Cost expensing or commodity downturn losses shrink taxable income toward zero and strand expected percentage-depletion benefits.
- **PROOF:** Under IRC § 613A(d)(1), an independent producer or royalty owner's aggregate oil and gas percentage depletion deduction is strictly capped at 65% of taxable income (computed before depletion and certain loss carrybacks), causing deductions to be disallowed or deferred into carryover when taxable income collapses. ([source](https://www.law.cornell.edu/uscode/text/26/613A))

### `OIL-091` — deepwater_bop_mechanics (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume a subsea Blind Shear Ram (BSR) will center and cleanly sever drill pipe solely because axial mechanical load is in tension or below Euler buckling limits.
- **WHEN:** When sizing, qualifying, or modeling subsea BOP shear rams under trapped high internal drill-pipe pressure differentials during a well kick or shut-in.
- **WHY:** High internal-to-external pressure differential creates bending moments ("effective compression") that helically buckle even axially tensioned drill pipe hard against the BOP bore wall. Angled V-shaped shearing blades cannot center a restrained off-center pipe and instead crush or puncture the pipe wall, leaving an open blowout path.
- **PROOF:** CSB Deepwater Horizon BOP Failure Analysis Report (CSB-FINAL REPORT-BOP, June 2, 2014, pp. 6, 24, 32): axial fluid/drag forces alone would not buckle the pipe, but >6,800 psi differential pressure at the BOP (>5,850 psig surface drill-pipe pressure) yielded 104,500 lbs effective compression (Case 3D), buckling the pipe off-center so the Cameron SBR V-blade punctured rather than sealed it. ([source](https://www.csb.gov/assets/1/20/appendix_2_a__deepwater_horizon_blowout_preventer_failure_analysis1.pdf?15262))

### `OIL-092` — bop_control_electronics (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER validate a dual-coil redundant AMF/deadman hydraulic solenoid using single-coil bench tests or pod-level pass/fail triggers without verifying coil polarity.
- **WHEN:** When designing, wiring, or function-testing dual-coil redundant BOP pilot solenoids energized simultaneously by independent Subsea Electronic Modules (SEM A and SEM B).
- **WHY:** Reversing pin polarity on one coil causes opposing magnetic fields to cancel to zero net plunger force whenever both redundant SEMs fire together as intended. Paradoxically, a dead battery on one SEM masks the latent defect by leaving a single coil unopposed so the valve actuates during single-fault conditions.
- **PROOF:** CSB Macondo Investigation Report Vol. 2 (June 5, 2014, pp. 37-38): Yellow Pod high-pressure BSR solenoid Y103 had pins 1/4 wired white and 2/3 black instead of 1/3 white and 2/4 black, canceling magnetic flux when both coils fired; it only actuated on April 20, 2010 because SEM B's 9V battery died mid-sequence, and Phase I tests missed it due to mischaracterized switch logic. ([source](https://www.csb.gov/assets/1/7/vol_2_final_version.pdf))

### `OIL-103` — refinery_piping_corrosion (`DIAMOND-S3` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER extrapolate uniform carbon-steel sulfidation corrosion rates across high-temperature hydrocarbon piping without 100% Positive Material Identification (PMI) for silicon content.
- **WHEN:** When managing mechanical integrity and thickness inspection intervals on carbon-steel crude-unit or hydrotreater piping in high-temperature sulfur service.
- **WHY:** Low-silicon carbon steels corrode an order of magnitude faster in high-temperature sulfidation service than adjacent silicon-killed piping (e.g., ASTM A106 Gr B) in the same circuit. Spot thickness measurements on neighboring high-silicon elbows completely miss rapid wall thinning in a single low-silicon spool until rupture.
- **PROOF:** CSB/Cal-OSHA Technical Report on Chevron Richmond (Aug 6, 2012, 8-in 4-sidecut line): Anamet metallurgical testing confirmed the 1976 carbon-steel pipe spool had very low corrosion-inhibiting silicon, suffering severe localized sulfidation thinning that ruptured and engulfed 19 workers. ([source](https://www.csb.gov/in-cooperation-with-cal-osha-csb-releases-technical-report-on-chevron-2012-pipe-rupture-and-fire-extensive-sulfidation-corrosion-noted/))

### `OIL-094` — well_control_testing (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER declare a negative-pressure well-integrity test passed on zero kill-line pressure and zero flow while trapped drill-pipe pressure remains non-zero.
- **WHEN:** When displacing heavy drilling mud and viscous lost-circulation-material (LCM) spacers across a closed subsea annular preventer during negative-pressure testing.
- **WHY:** Under-displacing viscous spacer fluid pushes gelling material up into the narrow kill line, plugging it so formation pressure cannot reach the surface kill gauge. Operators mistake 0 psi and zero flow on the plugged kill line for a sealed barrier while 1,500 psig on the open drill pipe signals active reservoir communication.
- **PROOF:** CSB Deepwater Horizon BOP Failure Analysis (June 2, 2014, pp. 4-5, 14): 65 bbls of dense spacer under-displaced ~1,500 ft below the BOP and ~600 ft into the kill line gelled and blocked ~800 psi surface kill-line indication while drill-pipe pressure read 1,500 psig instead of 0 psig; ignoring BOP transducers masked the live kick. ([source](https://www.csb.gov/assets/1/20/appendix_2_a__deepwater_horizon_blowout_preventer_failure_analysis1.pdf?15262))

### `OIL-013` — sour_service_metallurgy (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume ambient or sub-ambient operating temperatures protect wet H2S steel equipment from sulfide stress cracking.
- **WHEN:** Susceptible steels in wet H2S environments operating at or slightly below ambient temperature.
- **WHY:** Because sulfide stress cracking is a form of hydrogen embrittlement rather than an elevated-temperature mechanism, alloys are most susceptible to cracking at or slightly below ambient temperature.
- **PROOF:** Maximum susceptibility of Sulfide stress cracking (SSC) at or slightly below ambient temperature. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-016` — stress_corrosion_cracking (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT dismiss trace concentrations of active chemical species as benign to stressed alloys, and DO NOT extrapolate pure-metal corrosion immunity to alloyed equipment.
- **WHEN:** Alloyed chemical process equipment operating under tensile stress at elevated temperature in the presence of small concentrations of environment-specific active chemicals.
- **WHY:** SCC is highly chemically specific and disproportionately attacks alloys rather than pure metals; even very small concentrations of specific active chemicals initiate rapid, unexpected catastrophic cracking under tensile load.
- **PROOF:** Chemical-specificity and trace-concentration Stress Corrosion Cracking (SCC) vulnerability of alloys relative to pure metals. ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `OIL-032` — opa_moratorium_economic_loss (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on Oil Pollution Act (OPA) strict liability to recover offshore economic losses caused by a post-spill federal drilling moratorium.
- **WHEN:** Claimants seeking economic-loss damages under 33 U.S.C. § 2702(a), (b)(2)(E) against a blowout responsible party after post-spill federal offshore drilling or permitting moratoria.
- **WHY:** Under Judge Barbier's OPA Test Case ruling, a responsible party is not liable under 33 U.S.C. § 2702(a), (b)(2)(E) for economic losses resulting from the federal government's post-spill offshore drilling moratorium, resulting in dismissal of moratoria/permitoria claims.
- **PROOF:** In re Oil Spill by the Oil Rig "Deepwater Horizon" in the Gulf of Mexico (E.D. La. 2016) — Order granting BP's motion to dismiss OPA Test Case Moratoria/Permitoria economic-loss claims under 33 U.S.C. § 2702(a), (b)(2)(E). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-033` — hurricane_jackup_wreckage_drift (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume standard hurricane make-fast and evacuation procedures prevent a jack-up rig from shearing off its legs and drifting across subsea pipeline corridors.
- **WHEN:** Self-elevating jack-up drilling units stationed in Gulf of Mexico blocks during major hurricanes where subsea pipelines traverse nearby lease blocks.
- **WHY:** Extreme hurricane forces can shear the barge free just below the hull, leaving leg stubs on site while the 16.1-million-pound hull drifts ~100 miles across pipeline corridors and sinks undetected for six months despite NOAA, USCG, and survey searches, creating hidden allision hazards for pipelines and vessels.
- **PROOF:** In re the Complaint of ENSCO Offshore Co. (S.D. Tex. 2014) — ENSCO 74 broke free of its legs in South Marsh 149 during Hurricane Ike, drifted ~100 miles across East Cameron pipeline blocks, remained lost for six months despite NOAA and USCG searches, and caused the M/V SATILLA allision. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-034` — pipeline_allision_proof_burden (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT file maritime allision claims against a storm-displaced rig owner based solely on the wreck's general drift trajectory across pipeline blocks.
- **WHEN:** Offshore pipeline operators asserting damage claims in a rig owner's 46 U.S.C. § 30501 limitation-of-liability proceeding after a hurricane breaks the rig loose.
- **WHY:** If the pipeline operator cannot produce evidence proving the drifting rig actually made physical contact with and damaged its specific pipeline segments, the rig owner can move for summary judgment to defeat allision liability.
- **PROOF:** In re the Complaint of ENSCO Offshore Co. (S.D. Tex. 2014) — ENSCO moved for summary judgment against Sea Robin Pipeline Co. on the ground that Sea Robin could not prove ENSCO 74 allided with its pipelines in East Cameron Blocks 300, 315, 317, and 334. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-035` — offshore_pipeline_anti_indemnity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume unmanned offshore gas transmission pipeline platforms are automatically exempt from state oilfield anti-indemnity statutes.
- **WHEN:** Interstate natural gas transmission pipeline operators contracting maintenance (e.g., painting or sandblasting) on Gulf of Mexico platforms receiving producer gas.
- **WHY:** Even when a transmission company owns no wells and conducts no drilling or completion, unmanned platforms tied directly to transporting gas from offshore wells or plant tailgates may still fall under Louisiana's oilfield anti-indemnity statute, causing summary judgment upholding indemnity clauses to be reversed.
- **PROOF:** Transcontinental Gas Pipe Line Corp. v. Transportation Insurance (5th Cir. 1992) — Fifth Circuit reversed summary judgment for Transco and remanded to determine whether Louisiana's anti-indemnity statute barred indemnity in a painting/sandblasting contract for unmanned Gulf platforms. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-036` — offshore_snubbing_vicarious_liability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on ultrahazardous-activity strict liability to hold an offshore platform owner vicariously liable for a contractor's snubbing accident, nor exercise step-by-step supervision if preserving contractor immunity.
- **WHEN:** High-pressure well-snubbing operations performed by an independent contractor on a fixed offshore gas platform under Fifth Circuit and Louisiana law.
- **WHY:** Courts treat snubbing as a form of drilling rather than an ultrahazardous activity as a matter of law; therefore, the platform owner avoids vicarious liability for contractor injuries unless the principal exercises direct, step-by-step supervision over how the contractor accomplishes the work.
- **PROOF:** Romero v. Mobil Exploration (W.D. La. 1989) — Summary judgment granted to Mobil on claims arising from Otis Engineering's snubbing operation because snubbing is a form of drilling, is not ultrahazardous as a matter of law, and Mobil lacked step-by-step operational control. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-038` — daywork_owner_bop_mud_liability (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume a day-work drilling contractor's on-site toolpusher and driller shield the well owner from blowout liability when the owner controls BOP and drilling-mud specifications.
- **WHEN:** Gas well completion operations under a day-work drilling contract where the well owner retains responsibility for specifying blowout preventers and drilling mud.
- **WHY:** When completion gas goes out of control and ignites, the well owner can be held directly negligent—despite the drilling contractor staffing every eight-hour tower with a driller and toolpusher—for failing to specify an adequate blowout preventer or furnish drilling mud of proper weight and consistency.
- **PROOF:** Pan American Petroleum Corp. v. Like (Wyo. 1963) — $186,748.95 verdict against well owner Pan American after a completion gas blowout and fire injured contractor driller Like on theories that Pan American failed to specify an adequate BOP and proper drilling mud. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-040` — cwa_act_of_god_cleanup_bar (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT expect Clean Water Act "act of God" cleanup-cost reimbursement when an unburied, flood-exposed pipeline crossing ruptures during severe flooding.
- **WHEN:** Pipeline operators suing under 33 U.S.C. § 1321(i)(1) to recover spill cleanup costs after an unusually heavy flood ruptures an above-water pipeline crossing.
- **WHY:** Because the line's exposed above-water placement contributes to its vulnerability to flood rupture, the discharge is not caused "solely by an act of God" as a matter of law, resulting in summary judgment denying federal cleanup-cost recovery.
- **PROOF:** Total Petroleum, Inc. v. United States (Ct. Cl. 1987) — Court of Claims granted summary judgment to the United States under 33 U.S.C. § 1321(i)(1), rejecting Total Petroleum's act-of-God claim for cleanup costs from its ruptured Caddo Creek gathering line. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-043` — limitation_nonpreclusion_chart_fault (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume an earlier limitation-proceeding finding that a pipeline owner was solely at fault binds a later jury against assigning contributory fault to a vessel captain who ignored navigation charts.
- **WHEN:** General maritime law personal-injury and emotional-distress suits following a coastal pipeline strike after an earlier limitation-of-liability ruling.
- **WHY:** An earlier sole-fault finding against the pipeline owner in a limitation proceeding is not automatically binding in the captain's subsequent damages suit; a jury may still assess 35% contributory fault where the captain fished the waters repeatedly without consulting navigation charts, and emotional-distress damages remain conditioned on physical impact and remittitur.
- **PROOF:** Gough v. Natural Gas Pipeline Co. of America (5th Cir. 1993) — Fifth Circuit affirmed 35% contributory fault against Captain Gough despite an earlier limitation-proceeding finding that NGP was solely at fault, and ordered remittitur of his $2 million award. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-044` — intermediate_casing_cementing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT continue deep drilling past intermediate casing when cement circulation fails to reach the planned top without resolving the uncemented upper annulus.
- **WHEN:** Drilling deeper (~8,350 ft) after attempting to circulate cement from bottom of ~3,600 ft intermediate casing to ground surface where circulation stalls at 1,140 ft below surface.
- **WHY:** Failure of cement circulation to rise above 1,140 ft below ground surface leaves the upper interval behind the intermediate casing uncemented; encountering large natural gas volumes at ~8,350 ft caused a blowout requiring $109,136.93 in extra well-control labor.
- **PROOF:** Anderson-Prichard Oil Corp. v. Parker (10th Cir. 1957-05-16): intermediate casing (~3,600 ft) cement circulation stopped 1,140 ft below ground surface prior to a natural gas blowout at ~8,350 ft. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-045` — drilling_contract_risk_allocation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume operator-obligated casing cementing automatically shifts blowout-control costs onto the operator when the written drilling contract allocates condition risks to the contractor.
- **WHEN:** Operating under a written drilling contract where casing installation and cementing belong to the operator, yet natural gas causes a blowout during drilling.
- **WHY:** Even after bringing the well under control and completing it as a producer, disputes over whether blowout conditions fell within contractor-assumed risk create contested liability between $109,136.93 in contractor blowout services and a $157,789.79 operator counterclaim, inviting directed-verdict appeals.
- **PROOF:** Anderson-Prichard Oil Corp. v. Parker (10th Cir. 1957-05-16): defendant sought a directed verdict claiming plaintiff assumed the risk of blowout conditions despite defendant's cementing obligation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-046` — iadc_footage_contract_revisions (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER rely on standard July 1998 IADC footage drilling contract risk-allocation defaults without auditing how party-negotiated revisions alter total-well-loss exposure.
- **WHEN:** Contracting as a drilling contractor under the standard-form IADC footage drilling contract (July 1998 revision) as modified by custom party revisions.
- **WHY:** Custom revisions to standard IADC footage clauses can shift blowout and total-loss responsibility onto the contractor; after the Kenaf Industries Unit No. 1 Well blew out, a bench trial rejected the contractor's claims and held it liable for nearly $2 million.
- **PROOF:** Cleere Drilling Co. v. Dominion Exploration & Production, Inc., 351 F.3d 642 (5th Cir. 2003): contractor held liable for almost $2 million under party-revised July 1998 IADC footage contract. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-047` — blowout_loss_categorization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT treat blowout and total-well-loss damages as a single undifferentiated liability bucket when drafting or litigating revised IADC drilling contracts.
- **WHEN:** Adjudicating or reserving post-blowout damages across multiple loss types between contractor and operator under a revised IADC footage drilling contract.
- **WHY:** Contractual responsibility splits independently across several distinct categories of resulting losses and damages, causing appellate courts to fracture monolithic trial awards—affirming in part, reversing in part, vacating in part, and remanding.
- **PROOF:** Cleere Drilling Co. v. Dominion Exploration & Production, Inc., 351 F.3d 642 (5th Cir. 2003): Northern District of Texas judgment on multiple categories of blowout losses affirmed in part, reversed in part, vacated in part, and remanded. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-048` — blowout_counterclaim_exposure (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT initiate contractor collection litigation over blowout-damaged wells without modeling operator total-loss counterclaim liability exceeding the drilling fee.
- **WHEN:** A drilling contractor sues the operator for unpaid footage fees or blowout-control services following a well blowout under a written drilling contract.
- **WHY:** Filing affirmative claims invites devastating operator counterclaims that can eclipse the contractor's recovery: Dominion counterclaimed to win nearly $2 million while Cleere's claims were rejected, and Parker faced a $157,789.79 counterclaim against a $191,990.58 drilling fee.
- **PROOF:** Cleere Drilling Co. v. Dominion Exploration & Production, Inc., 351 F.3d 642 (5th Cir. 2003) (plaintiff-counterdefendant lost claims and suffered ~$2M counterclaim judgment); Anderson-Prichard Oil Corp. v. Parker (10th Cir. 1957) ($157,789.79 counterclaim). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-049` — ocs_workers_compensation_jurisdiction (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER file a state workers' compensation suit or rely on the Davis twilight-zone doctrine for offshore drilling injuries on the Outer Continental Shelf.
- **WHEN:** A worker is injured during offshore drilling operations on the Outer Continental Shelf (e.g., 30 miles offshore in the Gulf of Mexico).
- **WHY:** Federal law (43 U.S.C.A. § 1331 et seq.) extends the Longshoremen's and Harbor Workers' Compensation Act (33 U.S.C.A. § 901 et seq.) as the exclusive remedy on the OCS, allowing employers and insurers to defeat state-court jurisdiction ratione materiae and secure dismissal.
- **PROOF:** Crooks v. American Mutual Liability Insurance Co., 175 So.2d 875 (La. Ct. App. 3d Cir. 1965): Louisiana compensation suit for injury 30 miles offshore dismissed for lack of subject-matter jurisdiction. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-050` — ocs_pipeline_federal_jurisdiction (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume Outer Continental Shelf natural-resource pipeline transport disputes escape federal district court original jurisdiction under OCSLA.
- **WHEN:** A case or controversy arises out of or in connection with OCS operations for exploring, developing, removing, or transporting natural resources by pipeline.
- **WHY:** 43 U.S.C.A. § 1333(b) expressly confers original jurisdiction on U.S. district courts over OCS pipeline-transport controversies, with statutory venue fixed in the judicial district where any defendant resides or may be found or in the nearest adjacent state's judicial district.
- **PROOF:** 43 U.S.C.A. § 1333(b) as quoted in Crooks v. American Mutual Liability Insurance Co., 175 So.2d 875 (La. Ct. App. 3d Cir. 1965). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-052` — process_equipment_improvement_classification (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on 'defectively manufactured' product-liability phrasing to exempt installed refinery heat exchangers, valves, and piping from real-property improvement repose statutes.
- **WHEN:** Pleading claims or evaluating contractor exposure for refinery explosions involving permanently installed process equipment (such as pre-heater/heat exchanger 6E-10 and associated valves and piping).
- **WHY:** Even where injured refinery workers explicitly allege negligent and defective 'manufacture' alongside design and installation of unit 6E-10 and its valves and piping, the trial court still treated the installation as an improvement to real property barred by MCA § 15-1-41.
- **PROOF:** Smith v. Fluor Corp., 514 So.2d 1227 (Miss. 1987): allegations that Fluor 'negligently and defectly designed, manufactured and installed' unit 6E-10 and associated valves/piping were dismissed on summary judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-054` — h2s_liability_insurance_coverage (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume Workers' Compensation death benefits or Employers Liability insurance will shield an oilfield operator from intentional-tort defense costs after an H2S fatality.
- **WHEN:** When an oilfield worker is killed by hydrogen sulfide byproduct fumes on a job lacking proper training, safety equipment, procedures, or preventive measures.
- **WHY:** Even after the deceased worker's estate collects Workers' Compensation death benefits, it can sue the employer for Parret intentional tort and ultrahazardous activity, prompting the carrier to disclaim defense and indemnity via declaratory judgment because standard Workers' Comp and Employers Liability policies exclude intentional torts.
- **PROOF:** CompSource Oklahoma v. L & L Construction, Inc., 207 P.3d 415 (Okla. Civ. App. 2008) (Terry L. DeBuhr killed by H2S byproducts; co-defendant A-Mac Oilfield Pipe Inspection, Inc.; estate sued under Parret v. Unicco Service Co. after receiving workers' comp death benefits, and CompSource sought declaratory judgment denying duty to defend or indemnify). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-055` — sour_gas_severance_taxation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT classify reservoir hydrogen sulfide converted into elemental sulfur as an untaxed non-mineral or purely manufactured byproduct outside oil-and-gas severance tax.
- **WHEN:** When sour gas containing dissolved/gaseous H2S is produced from soil or water and catalytically converted into disparate elemental sulfur for sale or commercial use.
- **WHY:** Because H2S exists in situ as a gas rather than a solid mineral, its extraction falls within statutory excise taxes on producing or severing oil or gas (e.g., Fla. Stat. § 211.02(1)), and downstream catalytic conversion into sulfur—analogous to refining gasoline from crude—does not exempt the severed H2S from gas severance taxation.
- **PROOF:** Ago, Florida Attorney General Report (May 3, 1984) (advising Fla. Dept. of Revenue that H2S gas severed from soil or water and catalytically converted to sulfur is taxable under Part I, Ch. 211, § 211.02(1), Fla. Stat.). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-056` — blowout_litigation_discovery (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER assume internal kickback investigations or dual-capacity witnesses can be shielded from pretrial discovery during multi-party gas-well blowout litigation.
- **WHEN:** When well operators, working-interest owners, and third-party equipment suppliers litigate catastrophic gas-well blowout causation across consolidated suits.
- **WHY:** Appellate courts can issue writs of mandamus vacating trial-court protective orders that block discovery into internal kickback probes and dual-capacity experts, exposing vendor-operator procurement irregularities and technical evaluations to over a hundred adverse parties.
- **PROOF:** Axelson, Inc. v. McIlhany, 798 S.W.2d 550 (Tex. 1990) (Key Well 1-11 blowout in Wheeler County, uncontrolled for >1 year; >100 parties including Apache, El Paso Exploration, Sooner Pipe & Supply, Hydril, Babcock & Wilcox, and Axelson; Texas Supreme Court conditionally granted mandamus vacating orders denying discovery of a kickback investigation and dual-capacity witnesses). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-057` — offshore_hurricane_rig_drift (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER treat standard jack-up rig hurricane lockdown and evacuation procedures as sufficient to protect nearby offshore pipeline corridors from adrift-rig impacts.
- **WHEN:** When a self-elevating jack-up drilling unit is stationed on the Gulf of Mexico shelf during a major hurricane near subsea transmission pipeline blocks.
- **WHY:** Extreme storm surge and wave loading can shear a jack-up barge free of its legs just below the hull, sending a 16.1-million-pound vessel drifting roughly 100 miles across multiple OCS pipeline blocks before sinking—crossing subsea lines, causing multi-block pipeline damage claims, and leaving an unlocated submerged wreck hazard.
- **PROOF:** In re the Complaint of ENSCO Offshore Co. (S.D. Tex. Mar. 26, 2014) (ENSCO 74 at South Marsh 149 broke free of its legs below the barge during Hurricane Ike despite hurricane procedures, drifted ~100 miles across East Cameron Blocks 300, 315, 317, and 334 over Sea Robin's pipeline, sank in High Island 241A, and was struck 6 months later by M/V SATILLA). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-059` — pipeline_row_railroad_crossings (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER mobilize construction of a parallel hazardous-liquids pipeline across railroad rights-of-way relying solely on revocable license agreements from an earlier line.
- **WHEN:** When routing a new parallel pipeline (such as an anhydrous ammonia line) alongside an existing petroleum products pipeline across active railroad easements.
- **WHY:** Revocable license agreements executed for the original pipeline do not confer vested crossing rights for a second parallel line, exposing a multi-million-dollar build to stoppage by the railroad and forcing emergency eminent-domain injunction litigation to preserve crossing access.
- **PROOF:** Mid-America Pipe Line Co. v. Missouri Pacific Railroad (D. Kan. Feb. 8, 1969) (Mid-America crossed railroad easements under 1960 revocable license agreements for its petroleum products line, then had to litigate a K.S.A. 17-618 eminent-domain injunction across seven Kansas crossings to complete its $13,300,000 parallel anhydrous ammonia pipeline). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-061` — spill_cleanup_act_of_god_defense (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on the Clean Water Act's "act of God" cleanup-cost reimbursement defense when floodwaters rupture a vulnerable, low-clearance aerial pipeline crossing.
- **WHEN:** When an operator sues under 33 U.S.C. § 1321(i)(1) to recover oil-spill remediation costs following an unusually heavy flood on an aging above-water crossing.
- **WHY:** Statutory reimbursement requires the discharge to be caused "solely" by an act of God; mounting an unburied gathering line one foot over a creek channel contributes foreseeable structural vulnerability, defeating the defense on summary judgment as a matter of law.
- **PROOF:** Total Petroleum, Inc. v. United States (Ct. Cl. Apr. 17, 1987) (Court of Claims granted summary judgment to the United States as a matter of law, rejecting Total Petroleum's 33 U.S.C. § 1321(i)(1) act-of-God claim to recover cleanup costs for the 1,000-barrel Caddo Creek spill). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-063` — lease_free_gas_cutoff_injunction (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on advisory conversion notices to lessors as a substitute for explicit lease cutoff rights when discontinuing H2S-contaminated free domestic gas.
- **WHEN:** When oil-and-gas lessors have historically drawn free surplus gas from field residue lines and contaminant levels rise into the lethal or explosive range.
- **WHY:** Even with undisputed evidence that continued delivery creates a serious risk of explosion or death by inhalation and years of prior warning notices, an operator lacking clean contractual disconnection protection can be hit with a temporary injunction restraining it from shutting off the hazardous supply.
- **PROOF:** Chevron U.S.A. Inc. v. Stoker, 666 S.W.2d 379 (Tex. App.—Eastland 1984) (despite SACROC's March 1980 warnings and undisputed danger of explosion or death by inhalation from rising CO2/H2S in residue gas, lessors obtained a trial-court temporary injunction restraining Chevron from discontinuing free gas delivery). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OIL-068` — drilling_fluid_displacement_spacers (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER pump thick, untested leftover lost-circulation material (e.g., 420+ barrels of 16 ppg paste) downhole as a displacement spacer ahead of seawater.
- **WHEN:** Separating synthetic oil-based drilling mud from incoming seawater during wellbore displacement and negative pressure testing.
- **WHY:** Unqualified sticky LCM paste distorts fluid column density, leaks past annular preventers forcing re-sealing, and physically plugs narrow kill-line flow paths so gauges read zero pressure while the main well is pressurized.
- **PROOF:** Fractograph & Failure Point Docs Macondo postmortem: BP pumped over 420 barrels of leftover 16-ppg LCM to avoid onshore hazardous-waste disposal; 50 barrels leaked past the annular preventer and investigators concluded the gummy paste likely plugged the narrow kill line. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-069` — foamed_cement_zonal_isolation (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT cancel a wireline cement bond log (CBL) and release the logging crew based on surface pump indications after pumping nitrified foam cement into a fragile formation.
- **WHEN:** Completing production casing cementing across high-pressure hydrocarbon zones with narrow pore-pressure/fracture-gradient margins before temporary abandonment.
- **WHY:** Foamed cement seals only if nitrogen bubbles stay evenly suspended under downhole heat and pressure; if nitrogen breaks out, the plug cures porous like a sponge, and skipping acoustic CBL verification leaves empty gas channels undetected until mud is displaced.
- **PROOF:** Fractograph & Failure Point Docs Macondo postmortem: Halliburton lab stability tests on the 14.5 ppg nitrified foam slurry failed and final instability data was never delivered before pumping, yet BP cancelled the $128,000 Schlumberger CBL at 7:30 a.m. on April 20. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-070` — production_casing_centralization (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER run a long-string production casing with fewer centralizers than hydraulic modeling specifies (e.g., 6 instead of 21) to avoid waiting for deck inventory.
- **WHEN:** Running final production casing from the pay zone back toward the subsea wellhead across hydrocarbon sands prone to channeling.
- **WHY:** Insufficient centralizers let the steel casing lean off-center against the borehole wall, creating narrow eccentric gaps where pumped cement fails to displace mud evenly and leaves direct vertical hydrocarbon leak paths along the annulus.
- **PROOF:** Fractograph & Failure Point Docs Macondo postmortem: Halliburton modeling called for 21 centralizers on the 9-7/8 by 7-inch casing, but BP ran only the 6 on deck to avoid a one-day, ~$1M delay. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-071` — wellbore_conditioning_cementing (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT skip a full bottoms-up mud circulation before pumping production casing cement across gas-bearing zones.
- **WHEN:** Conditioning a deepwater wellbore at total depth immediately before pumping primary production casing cement.
- **WHY:** Skipping full bottoms-up circulation leaves trapped gas pockets and contaminated mud in the shoe track and annulus, which contaminate or channel through the curing cement slurry and destroy zonal isolation.
- **PROOF:** Fractograph Deepwater Horizon Macondo postmortem: on the evening of April 19, crews skipped a full bottoms-up mud circulation that would have swept gas pockets out of the hole before pumping the nitrified foam slurry. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-072` — kick_detection_pit_monitoring (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER perform simultaneous mud-pit transfers (e.g., offloading mud to a supply vessel or cleaning pits) or bypass flow meters for sheen tests while displacing heavy mud with seawater.
- **WHEN:** Executing active mud-to-seawater displacement where kick detection relies on comparing flow-in versus flow-out and monitoring pit volumes.
- **WHY:** Simultaneous tank transfers and bypassed flow meters scramble pit-volume baselines and eliminate real-time return rate visibility, allowing expanding hydrocarbons to displace heavy mud and climb miles up the riser undetected.
- **PROOF:** Failure Point Docs & Fractograph Macondo postmortem: crews offloaded used mud to the Damon Bankston, cleaned pits for a rig move, and bypassed the Sperry-Sun flow meter for a sheen test, obscuring the kick until mud erupted onto the rig floor. ([source](https://www.youtube.com/watch?v=IEmQOz4967U))

### `OIL-073` — well_control_pressure_diagnostics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER dismiss upward drill-pipe pressure creep (e.g., +246 psi) when mud pumps are shut down for a static check during displacement.
- **WHEN:** Stopping mud pumps briefly during mud-to-seawater displacement for surface fluid checks or sheen tests.
- **WHY:** With pumps dead still, drill-pipe pressure should remain flat; steady upward pressure creep proves lighter formation fluids are entering the wellbore and reducing hydrostatic head, signaling an active kick before gas crosses the BOP.
- **PROOF:** Fractograph Deepwater Horizon Macondo postmortem: when pumps were shut off at 9:08 p.m. for a sheen test, drill-pipe pressure crept upward by 246 psi and went unrecognized 22 minutes before methane surged into the riser. ([source](https://www.youtube.com/watch?v=Wki1OngdIB0))

### `OIL-076` — subsea_bop_blind_shear_ram_limits (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on a seafloor BOP blind shear ram (or deadman/autoshear) as a guaranteed cut-and-seal failsafe once uncontrolled blowout flow begins.
- **WHEN:** Designing subsea well-control barrier stacks or delaying primary well-control intervention until high-rate blowout forces act on the drill string.
- **WHY:** Extreme blowout flow and axial loads induce elastic buckling that pushes the drill pipe off-center against the wellbore wall outside the blind shear ram's cutting blades, defeating the guillotine even when nitrogen accumulators fire.
- **PROOF:** Failure Point Docs & Fractograph (citing Det Norske Veritas forensic examination): the 400-ton Cameron BOP blind shear ram fired, but elastic buckling pushed the drill pipe ~3 inches off-center outside the blade path so it could not shear and seal. ([source](https://www.youtube.com/watch?v=IEmQOz4967U))

### `OIL-082` — asset_transfer_bonding_cliff (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER underwrite late-life onshore oilfield acquisitions or divestitures assuming legacy blanket-bond caps remain transferable to the buyer.
- **WHEN:** When modeling M&A exits or rollup acquisitions of mature, stripper, or idle onshore wells in states enacting orphan-well transfer statutes.
- **WHY:** Transfer-triggered full-cost bonding rules force buyers to lock up cash or surety capacity equal to 100% of undiscounted P&A and restoration costs upon title transfer, often exceeding the remaining PV-10 of producing cash flows and rendering mature assets unsaleable.
- **PROOF:** California Assembly Bill 1167 (the Orphan Well Prevention Act) requires any acquirer of marginal, low-producing, or idle oil and gas wells to post upfront financial assurance bonds covering 100% of estimated plugging, abandonment, and site restoration costs, stalling traditional late-life asset transfers. ([source](https://www.gov.ca.gov/wp-content/uploads/2023/10/AB-1167-Signing.pdf))

### `OIL-087` — rbl_borrowing_base_redetermination (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER size E&P liquidity buffers assuming Reserve-Based Lending revolver capacity remains fixed between borrowing cycles like a standard corporate credit line.
- **WHEN:** When managing working capital, CapEx budgets, and revolver utilization for upstream E&P companies financed with Reserve-Based Lending facilities.
- **WHY:** RBL banks cut internal price decks during commodity downturns, slashing the borrowing base below already-drawn balances and triggering mandatory deficiency paydowns or cash-collateral traps precisely when operating cash flows shrink and equity markets close.
- **PROOF:** Upstream RBL facilities undergo semi-annual spring/fall (plus ad hoc) borrowing base redeterminations off Proved Developed Producing (PDP) reserve reports discounted by lender price decks; falling oil/gas prices create immediate borrowing base deficiencies with short cure periods (e.g., 6 months) or debt acceleration into Chapter 11. ([source](https://www.energypolicy.columbia.edu/publications/reserve-base-lending-and-the-outlook-for-shale-oil-and-gas-finance/))

### `OIL-093` — bop_control_electronics (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT wire Automatic Mode Function (AMF/deadman) rig-power-loss sensing circuits such that an open or disconnected sensor lead continuously mimics umbilical severance.
- **WHEN:** When designing subsea BOP arming logic and autonomous emergency battery monitoring circuits across redundant subsea control pods.
- **WHY:** Once the AMF/deadman system is armed from the surface, an open wire satisfies two of the three deadman preconditions continuously. The subsea pod silently stays awake on its internal backup battery polling for hydraulic pressure loss until the battery is completely exhausted before a real emergency occurs.
- **PROOF:** CSB Macondo Investigation Report Vol. 2 (June 5, 2014, pp. 35, 37): missing or disconnected wires in the Deepwater Horizon Blue Pod erroneously indicated loss of rig power and comms once AMF was armed, keeping the pod active on its internal 27-volt battery until the battery drained dead prior to the blowout. ([source](https://www.csb.gov/assets/1/7/vol_2_final_version.pdf))

### `OIL-102` — pipeline_hydraulics_scada (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER configure a pipeline's automated inlet block-valve trip pressure equal to or lower than the upstream surge relief valve's set pressure.
- **WHEN:** When setting overpressure protection trip thresholds for surge-relief valves and emergency shutoff block valves at liquid pipeline terminals or booster stations.
- **WHY:** Setting the block-valve trip at the same pressure as the relief valve masks a failed or miscalibrated relief valve across repeated shutdowns. Slamming the block valve shut against an incoming liquid column then converts kinetic energy into a water-hammer pressure wave far exceeding MAOP.
- **PROOF:** NTSB PAR-02/02 (Olympic Pipe Line, Bellingham, WA, June 10, 1999, pp. 1, 67-68): relief valve RV-1919 had a compressed spring / misconfigured pilot and shared a 700 psig setpoint with the Bayview inlet block valve, masking RV-1919's failure across ~35 closures until valve slam spiked pressure from 215 to 1,494 psig and ruptured the 16-in line. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/PAR0202.pdf))

### `OIL-105` — pipeline_vessel_integrity (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT assume austenitic or duplex stainless-steel piping under thermal insulation is immune to CUI failure merely because it resists general wall thinning.
- **WHEN:** When selecting stainless-steel alloys or inspection techniques for insulated offshore/coastal process piping exposed to wet-dry chloride cycling.
- **WHY:** Replacing carbon steel with austenitic (300-series) or duplex stainless steel under wet insulation swaps general rusting for External Chloride Stress Corrosion Cracking (ECSCC). Leached chlorides concentrate at the metal surface and propagate sudden through-wall brittle cracks with zero measurable wall-thickness loss.
- **PROOF:** API Recommended Practice 583 ("Corrosion Under Insulation and Fireproofing", 1st Ed., May 2014, p. 1): explicitly warns that austenitic and duplex stainless steels under wet insulation or fireproofing suffer External Chloride Stress Corrosion Cracking (ECSCC), a brittle cracking mechanism distinct from carbon-steel wall loss. ([source](https://www.api.org/~/media/files/publications/whats%20new/583%20e1%20pa.pdf))

### `OIL-107` — pipeline_hydraulics_scada (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER exempt pre-regulation gas transmission pipelines from hydrostatic spike testing or rely on assumed SMYS records when short field-welded "pup" joints may be present.
- **WHEN:** When establishing Maximum Allowable Operating Pressure (MAOP) and integrity verification plans for legacy natural-gas transmission pipelines in populated areas.
- **WHY:** Grandfathered pipelines without destructive hydrotesting can harbor visible incomplete-penetration longitudinal seam defects in short fabricated "pup" sections masked by erroneous seamless-pipe records. Even a modest transient pressure excursion still below nominal MAOP drives such subcritical seam flaws to unstable rupture.
- **PROOF:** NTSB PAR-11/01 (PG&E Line 132, San Bruno, CA, Sept 9, 2010, pp. x, 91): Line 132 ruptured at 386-386.4 psig (below its 400 psig MAOP) after Milpitas Terminal regulator loss raised pressure +11 psi above MOP, fracturing a 1956 partially welded longitudinal seam in one of six short "pup" pieces misrecorded as higher-grade seamless pipe. ([source](https://www.ntsb.gov/investigations/accidentreports/reports/par1101.pdf))

### `OIL-005` — live_leak_intervention_hazards (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** Do NOT strip insulation from, poke with pike poles or hooks, erect scaffolding underneath, or attempt a temporary clamp on a leaking, corroded high-temperature hydrocarbon pipe while the process unit remains online without an isolation valve.
- **WHEN:** Responding to a hydrocarbon leak on an insulated, high-temperature (e.g., 640°F) refinery line that has no upstream shut-off valve and suspected wall thinning.
- **WHY:** A corroded pipe wall near failure has minimal mechanical margin; poking or pulling insulation moves the pipe and can puncture the weakened wall directly above workers and scaffolding, causing an immediate uncontrolled release and ignition of hot combustible vapor.
- **PROOF:** US CSB investigation of the August 6, 2012 Chevron Richmond Refinery crude unit fire: operators found a leak on an 8-inch insulated 640°F light gas oil line (Number 4 sidecut) with no shut-off valve to the distillation tower; while keeping the unit running to install a clamp, firefighters used a pike pole and hooks to pull insulation while workers erected scaffolding below, puncturing the thinned pipe and triggering a massive vapor cloud fire. ([source](https://www.youtube.com/watch?v=QiILbGbk8Qk))

### `OIL-099` — sour_gas_toxicology (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER assume FPSO or FSU cargo and slop tanks are H2S-free from sweet upstream process readings, nor vent tank ullage gas at low pressure in calm wind.
- **WHEN:** When breaking containment, sampling ullage, or venting inert gas from high-water-cut crude oil cargo and slop tanks on offshore FPSOs or storage vessels.
- **WHY:** Sulfate-reducing bacteria (SRB) colonize stagnant tank water bottoms and generate >1,000 ppm H2S locally while upstream process trains read zero. Low-pressure tank vents (<800 mm WG) do not disperse in low-wind conditions, pooling lethal gas on deck that causes single-breath collapse and instant olfactory paralysis.
- **PROOF:** UK HSE Offshore Safety Bulletin ("Hydrogen sulphide"): specialist tests revealed >1,000 ppm SRB-generated H2S in FPSO/FSU cargo and slop tank ullage even when process trains showed none; >1,000 ppm causes single-breath collapse, and <800 mm WG venting fails to disperse in low wind. ([source](https://www.hse.gov.uk/safetybulletins/hydrogen-sulphide.htm))

### `OIL-100` — deepwater_bop_mechanics (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER unlock a subsea BOP primary wellhead connector for BOP-hopping until riser tensioner weight applied to the stack is independently verified within structural bending limits.
- **WHEN:** When adjusting marine drilling riser tension prior to ROV-actuated hydraulic unlatching of a subsea BOP stack for well-to-well hopping.
- **WHY:** Excessive reduction in riser tension transfers massive compressive riser weight onto the BOP stack; once the ROV unlocks the primary connector from the wellhead mandrel, the unrestrained weight pitches the BOP violently (45 deg), snapping the riser adapter in bending and dropping the stack to the seabed.
- **PROOF:** BSEE Safety Alert No. 364 (Aug 13, 2019; Jan 14, 2019 incident): drilling contractor released more riser tension than agreed prior to ROV unlatching of the primary connector; the BOP tilted 45 degrees, overloading the riser adapter in bending until it parted and dropped the BOP to the seafloor. ([source](https://www.bsee.gov/sites/bsee.gov/files/safety-alerts//bsee-safety-alert-364.pdf))

### `OIL-101` — pipeline_hydraulics_scada (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER suspend time-bounded leak-shutdown limits or pump into a depressurized liquid pipeline under an unverified assumption of "column separation."
- **WHEN:** When SCADA displays low-pressure or material-balance (MBS) alarms immediately following a pump shutdown or restart on a hazardous liquid transmission pipeline.
- **WHY:** A full-bore pipeline rupture drains liquid into low terrain and induces vapor cavities whose pressure-drop and MBS mismatch signatures look identical to benign column separation. Allowing operators to pump into the line to collapse suspected voids forces hundreds of thousands of gallons out of the split.
- **PROOF:** NTSB PAR-12/01 (Enbridge Line 6B, Marshall, MI, July 2010, pp. xii, 51-53): operators mistook rupture-induced column-separation signatures for trapped vapor, used a draft procedure suspending the 10-minute shutdown limit to "restore the column," and pumped >840,000 gallons across two restarts over 17 hours. ([source](https://www.ntsb.gov/investigations/AccidentReports/Reports/PAR1201.pdf))

### `OIL-104` — pipeline_vessel_integrity (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT rely on intact external cladding appearance or intermittent bare-spot UT checks to clear insulated carbon-steel piping operating between -12°C and 175°C.
- **WHEN:** When scheduling non-destructive examination (NDE) and insulation stripping for above-ground insulated hydrocarbon piping and pressure vessels.
- **WHY:** Water from rain, deluge testing, or condensation penetrates minor cladding seams and remains trapped against warm steel in the -12°C to 175°C window, driving severe hidden pitting corrosion and pinhole leaks while the outer weather jacketing looks undamaged.
- **PROOF:** UK HSE Prosecution of ExxonMobil Chemical Ltd (Mossmorran Fife Ethylene Plant, Aug 2026) & EMPIT/API RP 583 CUI Guide: carbon steel CUI peaks between -12°C and 175°C; inadequate inspection of insulated pipework at Fife caused five extremely flammable hydrocarbon leaks, including one leaking undetected for four months. ([source](https://press.hse.gov.uk/2026/08/26/six-figure-fine-for-exxonmobil-after-five-leaks-of-extremely-flammable-hydrocarbons-at-fife-chemical-plant/))

### `OIL-106` — offshore_process_safety (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER split a Pressure Safety Valve (PSV) removal and its associated pump isolation across unlinked Permit-to-Work (PTW) records, nor leave offshore diesel firewater pumps in manual mode.
- **WHEN:** When managing concurrent maintenance permits on redundant offshore hydrocarbon pumps and configuring firewater deluge pump automation during diving operations.
- **WHY:** Decoupled permits hide an open-ended blind-flanged PSV port from control-room operators restarting a backup pump, causing instant hydrocarbon blowdown; simultaneously, placing firewater pumps in manual mode for divers disables automatic deluge when blast damage blocks physical access to the pump room.
- **PROOF:** IChemE Loss Prevention Bulletin 261 (June 2018, Piper Alpha, pp. 25-26): Pump A overhaul and PSV removal used separate unlinked permits; operators restarted Pump A into a hand-tight blind flange when Pump B tripped, and diesel firewater pumps switched to manual for divers could not be reached after the explosion, leaving deluge inoperable amid corroded/blocked nozzles. ([source](https://www.icheme.org/media/1988/lpb261_pg25.pdf))

### `OIL-007` — pipeline_hydraulic_transients (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT close pipeline discharge-end valves rapidly under significant fluid flow without surge-damping protection (accumulators, expansion tanks, surge tanks, or blowoff valves).
- **WHEN:** Flowing liquid (or gas) pipelines operating at significant velocity where an end-of-line valve shuts suddenly or forces an abrupt change in fluid direction.
- **WHY:** Rapidly arresting fluid momentum converts kinetic energy into a high-amplitude pressure wave (estimated via the Zhukovsky/Joukowsky equation) that propagates along the pipe, exceeding structural wall ratings and causing severe vibration, rupture, or collapse.
- **PROOF:** Hydraulic shock (water hammer / fluid hammer) causing severe vibration, pipe rupture, and pipe collapse. ([source](https://en.wikipedia.org/wiki/Hydraulic_shock))

### `OIL-009` — pipelines_and_process_equipment (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER allow moisture ingress or water-absorbing insulation to remain unsealed on carbon or low-alloy steel process equipment operating between 10 and 350 °F (-12 and 177 °C).
- **WHEN:** Insulated carbon or low-alloy steel refinery/process equipment at 10-350 °F (-12 to 177 °C) where water can be absorbed or collected alongside oxygen.
- **WHY:** Water absorbed by or trapped in the insulation contacts the steel surface together with oxygen, driving severe localized external corrosion beneath the insulation.
- **PROOF:** Corrosion under insulation (CUI) in carbon and low-alloy steels. ([source](https://en.wikipedia.org/wiki/Corrosion_under_insulation))

### `OIL-010` — pipelines_and_process_equipment (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume austenitic stainless steels or duplex stainless steels are immune to corrosion under insulation when operated between 140 and 400 °F (60 and 204 °C).
- **WHEN:** Insulated austenitic stainless steel or duplex stainless steel equipment operating at 140-400 °F (60-204 °C) with moisture and oxygen access.
- **WHY:** Water collected in the insulation exposes the underlying alloy surface to aqueous oxygen-driven corrosion, producing severe localized external attack (CUI).
- **PROOF:** Corrosion under insulation (CUI) in austenitic and duplex stainless steels. ([source](https://en.wikipedia.org/wiki/Corrosion_under_insulation))

### `OIL-011` — sour_gas_and_h2s_cracking (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT expose stressed piping or equipment carrying H2S sour gas to water without sulfide-stress-cracking (SSC) mitigation.
- **WHEN:** Piping, wellheads, and gas-handling equipment transporting H2S-containing natural gas (from ppm levels up to tens of percent or 90% H2S) in the presence of liquid water or moisture.
- **WHY:** Hydrogen sulfide reacts in the presence of water to induce sulfide stress cracking (SSC) in stressed metallic piping and equipment alongside extreme H2S toxicity, causing structural failure.
- **PROOF:** Sulfide stress cracking (SSC) of sour-gas piping and process equipment in the presence of water. ([source](https://en.wikipedia.org/wiki/Sour_gas))

### `OIL-014` — sour_service_metallurgy (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** NEVER operate susceptible carbon steel alloys at high temperature and high hydrogen partial pressure, or evaluate that regime using wet-H2S atomic-hydrogen corrosion criteria.
- **WHEN:** Carbon steel alloys exposed to high temperature and high hydrogen partial pressure.
- **WHY:** Unlike SSC, High Temperature Hydrogen Attack (HTHA) does not require corrosion-derived atomic hydrogen; hydrogen diffuses into carbon steel and reacts with alloy carbon to form methane, creating internal pressure buildup in metal lattice voids that causes embrittlement and cracking.
- **PROOF:** High Temperature Hydrogen Attack (HTHA) decarburization and methane void-pressure embrittlement in carbon steel. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

### `OIL-015` — stress_corrosion_cracking (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT place cold-worked, assembly-stressed, or crevice-loaded ductile metal alloys into elevated-temperature SCC-susceptible chemical service without annealing or surface stress-relief treatment.
- **WHEN:** Ductile metal alloys retaining residual tensile stresses from fabrication (e.g., cold working), assembly constraints, or crevice loads when operated at elevated temperature in specific corrosive environments.
- **WHY:** Unrelieved tensile stresses concentrate at crevices or fabrication defects and drive rapid crack propagation once exposed to an SCC-active medium, triggering sudden brittle-like rupture of normally ductile equipment unless relieved by annealing or surface treatments.
- **PROOF:** Residual-stress and crevice-load Stress Corrosion Cracking (SCC) causing premature failure of chemical process equipment. ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `OIL-017` — tank_pool_fire_hazards (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT allow firefighters or bystanders to remain within range of an open-top storage tank fire burning multi-boiling-point hydrocarbons (crude oil, kerosene, diesel) above a water bottom.
- **WHEN:** Open-top tank pool fires involving liquid fuel mixtures of diverse-boiling-point chemical species (crude oil, kerosene, some diesel oils) resting over an underlying layer of water.
- **WHY:** Heat conducted downward through the multi-component fuel eventually superheats and flashes the underlying water layer to steam, triggering an unpredictable, sudden boilover that violently expels burning fuel outward and escalates fire intensity.
- **PROOF:** Industrial boilover phenomenon causing sudden violent expulsion of burning fuel and firefighter/bystander fatalities. ([source](https://en.wikipedia.org/wiki/Boilover))

### `OIL-019` — tank_pool_fire_hazards (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT allow a water layer to remain beneath non-burning viscous fuel whose temperature exceeds the boiling point of water.
- **WHEN:** Unignited storage tanks or vessels holding viscous fuel above 100 °C (the boiling point of water) sitting on top of a water bottom.
- **WHY:** Thermal energy from the superheated viscous fuel boils the trapped underlying water layer beneath the high-viscosity liquid cap, producing violent steam-driven frothing and overflow (frothover) even without fire.
- **PROOF:** Frothover phenomenon in heated viscous-fuel vessels and tanks. ([source](https://en.wikipedia.org/wiki/Boilover))

## Tier A — Empirical Failure Modes & Postmortems (11)

### `OIL-096` — flow_assurance_hydrates (`DIAMOND-S3` · `CRAFT` · `PRIMARY`)
- **DON'T:** DO NOT apply external heat to the midsection of an unvented hydrate plug whose upstream and downstream faces remain bonded and impermeable.
- **WHEN:** When attempting thermal remediation (hot-oiling, trace heating, or direct electrical heating) of a trapped hydrate plug in piping or subsea jumpers.
- **WHY:** Dissociating hydrate liberates massive volumes of gas per unit solid; if heating occurs internally or mid-plug while impermeable hydrate end caps remain frozen to the pipe wall, the trapped pocket of liberated gas builds extreme localized pressure and bursts the pipe wall from within.
- **PROOF:** GATE Energy Flow Assurance Technical Analysis ("Hydrates: Prediction, Mitigation & Remediation Techniques"): external heating liberates large volumes of gas inside the center of a non-porous hydrate plug while both ends remain sealed, overpressurizing and bursting the pipeline locally. ([source](https://www.gate.energy/viking/insights/hydrates-prediction-mitigation-amp-remediation-techniques))

### `OIL-024` — tank_pool_fire_hazards (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume a water-immiscible liquid fuel is immune to boilover solely because it lacks a wide multi-species boiling-point mixture.
- **WHEN:** Pool fires of single-component or narrow-boiling-range water-immiscible liquid fuels sitting over water.
- **WHY:** While full deep-tank boilover requires diverse boiling points, any water-immiscible liquid fuel over water can still undergo a thin-layer boilover when heat reaches the fuel-water interface.
- **PROOF:** Thin-layer boilover phenomenon arising from any water-immiscible liquid fuel over a water layer. ([source](https://en.wikipedia.org/wiki/Boilover))

### `OIL-079` — deepwater_casing_design (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT select a continuous long-string production casing over a two-stage liner-and-tieback solely to save rig time and completion cost in a fragile, narrow-margin formation.
- **WHEN:** Completing an exploratory deepwater well where pore-pressure and fracture-gradient margins have collapsed after heavy mud losses.
- **WHY:** A continuous long-string casing relies on a single primary cement barrier pathway from pay zone to wellhead under tighter equivalent circulating density constraints, forfeiting the redundant mechanical barrier of a liner top packer and tieback seal.
- **PROOF:** Failure Point Docs & Fractograph Macondo postmortem: after stopping drilling at 18,360 ft due to collapsed drilling margin, BP chose a 9-7/8 by 7-inch long-string casing over the liner-and-tieback preferred by internal reviews to save time and millions of dollars. ([source](https://www.youtube.com/watch?v=IEmQOz4967U))

### `OIL-089` — parent_child_frac_hit_interference (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER extrapolate virgin "parent" well type curves directly onto tight infill "child" wells without discounting for fracture-driven interference and parent depletion.
- **WHEN:** When booking proved undeveloped (PUD) drilling locations and spacing infill wells adjacent to producing unconventional shale parent wells.
- **WHY:** Depleted parent drainage zones act as pressure sinks that draw child-well hydraulic fractures asymmetrically, watering out or sanding off the parent well while leaving the child well with permanently lower EUR and forcing SEC reserve write-downs.
- **PROOF:** In unconventional shale plays such as the Permian Basin, fracturing infill child wells near depleted parent wells induces "frac hits" (fracture-driven interactions) that disrupt reservoir pressure and permanently degrade Estimated Ultimate Recovery (EUR) across parent and/or child wells, triggering SEC proved-reserve downward revisions and asset impairments. ([source](https://petro.ai/blog/calculating-eur-change-for-a-frac-hit-parent-well-positive-negative-neutral/))

### `OIL-097` — flow_assurance_hydrates (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT rely on anti-agglomerate Low Dosage Hydrate Inhibitors (LDHIs) as a standalone flow-assurance barrier once produced water cut exceeds 50-75%.
- **WHEN:** When selecting chemical hydrate mitigation strategies for maturing deepwater subsea oil tiebacks experiencing rising water breakthrough.
- **WHY:** Unlike thermodynamic inhibitors (MeOH/MEG), anti-agglomerate LDHIs do not shift the hydrate phase boundary—they allow hydrate crystals to form as a slurry dispersed in oil. Above 50-75% water cut, the solid crystal volume fraction makes the slurry too viscous to flow, plugging the line anyway.
- **PROOF:** GATE Energy Flow Assurance Technical Analysis ("Hydrates: Prediction, Mitigation & Remediation Techniques"): anti-agglomerate LDHIs prevent hydrate crystal bonding rather than crystal formation, creating a dispersed slurry whose rising viscosity limits application to 50-75% maximum water cut. ([source](https://www.gate.energy/viking/insights/hydrates-prediction-mitigation-amp-remediation-techniques))

### `OIL-098` — sour_service_metallurgy (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** NEVER qualify carbon or low-alloy steel sour-service welds solely by bulk base-metal Rockwell C (<=22 HRC) checks or permit >1% Ni or free-machining sulfur steels.
- **WHEN:** When specifying, welding, or heat-treating pressure-retaining piping and valves exposed to wet gas with H2S partial pressure >=0.3 kPa (0.05 psia).
- **WHY:** Sulfur poisons atomic hydrogen recombination on steel surfaces, driving nascent hydrogen into the metal lattice where localized hard zones (>250 HV) in un-stress-relieved weld heat-affected zones (or martensite from >1% Ni / sulfur-doped 416 SST) suffer sudden brittle Sulfide Stress Cracking below yield stress with zero wall thinning.
- **PROOF:** Emerson Technical Bulletin D351798X012_09 & XTD NACE MR0175/ISO 15156 Guide: aqueous H2S >=0.3 kPa (0.05 psia) drives hydrogen-lattice SSC without wall loss; NACE MR0175/ISO 15156 caps weld traverses at <=250 HV / 70.6 HR15N (22 HRC bulk misses HAZ hard zones), limits Ni <=1%, mandates >=621°C (1150°F) PWHT for low-alloy steels, and bans 416 SST. ([source](https://www.emerson.com/is/content/emerson/en/final-control/flow-controls/documents/d351798x012_09.pdf))

### `OIL-095` — flow_assurance_hydrates (`SCAR-S2` · `CRAFT` · `PRIMARY`)
- **DON'T:** NEVER depressurize a gas-hydrate-plugged pipeline or subsea flowline from only one side of the plug while high pressure remains trapped behind it.
- **WHEN:** When remediating a suspected natural-gas hydrate blockage in high-pressure subsea flowlines, export risers, or gathering pipelines.
- **WHY:** Depressurizing one side causes the plug to dissociate radially from the warm pipe wall first while remaining solid across the bore. The instant wall shear friction fails, upstream trapped pressure accelerates the solid ice mass like a piston past 1,000 ft/s (300 m/s), rupturing downstream bends, tees, or valves on impact.
- **PROOF:** GATE Energy Flow Assurance Technical Analysis ("Hydrates: Prediction, Mitigation & Remediation Techniques"): radial melting at the pipe wall unseats the solid hydrate plug under differential pressure, hurling it down the line at >1,000 ft/sec and shattering elbows or manifolds; two-sided depressurization via coiled tubing or ROV stab-in is required. ([source](https://www.gate.energy/viking/insights/hydrates-prediction-mitigation-amp-remediation-techniques))

### `OIL-020` — pipeline_cathodic_protection (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely solely on passive galvanic sacrificial-anode cathodic protection for long steel pipelines; power the protection system with an external DC electrical source.
- **WHEN:** Long steel fuel or water pipelines where passive sacrificial-anode galvanic voltage is insufficient to polarize the full pipe length.
- **WHY:** Passive galvanic anodes lack sufficient driving potential and current capacity over long pipeline runs, leaving distant steel segments unprotected against electrochemical corrosion and susceptible forms of stress corrosion cracking.
- **PROOF:** Impressed-current external DC cathodic protection requirement for long steel pipelines where passive galvanic anodes fail to deliver adequate current. ([source](https://en.wikipedia.org/wiki/Cathodic_protection))

### `OIL-021` — pipeline_hydraulic_transients (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume hydraulic shock is confined to liquids or rely solely on rough Zhukovsky (Joukowsky) estimates instead of the method of characteristics when designing surge protection for critical pipelines.
- **WHEN:** Gas or liquid pipeline networks subject to sudden valve closures or abrupt flow-direction reversals where accurate transient peak-pressure sizing is required.
- **WHY:** Gases can also suffer momentum-change pressure waves, and simplified Zhukovsky approximations miss reflected wave interactions captured by the method of characteristics, risking undersized accumulators, surge tanks, or blowoff valves.
- **PROOF:** Hydraulic shock (water hammer / fluid hammer) affecting compressible gases as well as liquids, where rough Zhukovsky calculations under-resolve transient dynamics compared to the method of characteristics. ([source](https://en.wikipedia.org/wiki/Hydraulic_shock))

### `OIL-022` — pipelines_and_process_equipment (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT rely on high steady-state operating temperatures to keep insulated refinery or process equipment dry across shutdowns or thermal cycles.
- **WHEN:** High-temperature insulated refinery and process plant equipment undergoing thermal cycling.
- **WHY:** During cool-down phases of thermal cycling, moisture condenses back onto the core metal beneath the insulation and corrodes the steel until it is flashed off when the plant returns to operation.
- **PROOF:** Thermal-cycling moisture condensation mechanism in Corrosion under insulation (CUI). ([source](https://en.wikipedia.org/wiki/Corrosion_under_insulation))

### `OIL-023` — sour_service_metallurgy (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT deploy H2S-contacting equipment without qualifying materials to the sector-specific sour-service standard (NACE MR0175/ISO 15156 for production; NACE MR0103/ISO17945 for refining).
- **WHEN:** Equipment exposed to H2S-containing streams in oil and gas production versus oil and gas refining environments.
- **WHY:** Unqualified alloys in H2S service suffer sulfide corrosion and atomic hydrogen diffusion leading to sulfide stress cracking unless rated under the governing production or refining sour-service standard.
- **PROOF:** NACE MR0175/ISO 15156 and NACE MR0103/ISO17945 sour-service rating requirements for Sulfide stress cracking. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))

## Tier B — Behavioral, Cognitive & Social Mechanics (5)

### `OIL-030` — stress_corrosion_cracking (`DIAMOND-S3` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT clear tensile-stressed metal alloys in chemical process service based on a bright, shiny, uncorroded external surface appearance.
- **WHEN:** Normally ductile metal alloys subjected to tensile stress in chemically specific, only mildly corrosive environments (especially at elevated temperature).
- **WHY:** SCC-active environments produce minimal general surface corrosion, leaving parts bright and shiny while microscopic cracks grow rapidly through the stressed alloy until sudden catastrophic failure occurs without visible rust warning.
- **PROOF:** Stress corrosion cracking (SCC) undetected-failure trap in bright, shiny alloy equipment. ([source](https://en.wikipedia.org/wiki/Stress_corrosion_cracking))

### `OIL-078` — contractor_well_control_governance (`SCAR-S2` · `SPEC` · `PRIMARY`)
- **DON'T:** DO NOT execute a critical barrier test or temporary abandonment sequence without written pass/fail criteria posted in the driller's doghouse and a forced stop-work trigger on conflicting gauges.
- **WHEN:** Running late-stage temporary abandonment procedures across multiple contractors on a behind-schedule rig burning ~$1M/day.
- **WHY:** Without explicit written failure thresholds in the doghouse and an enforced pause when lines disagree, confirmation bias and intense day-rate schedule pressure push crews to invent physical rationalizations rather than halt operations.
- **PROOF:** Failure Point Docs & Fractograph Macondo postmortem: 38-43 days behind schedule (~$1M/day burn rate), late BP abandonment edits left no written anomaly criteria in the doghouse, letting Donald Vidrine and the night crew rationalize 1,400 psi and start pumping seawater. ([source](https://www.youtube.com/watch?v=IEmQOz4967U))

### `OIL-027` — sour_gas_and_h2s_cracking (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT treat "acid gas" and "sour gas" as interchangeable terms or apply CO2-only acid-gas tolerances to H2S-bearing gas streams.
- **WHEN:** Natural gas streams containing acidic components where CO2-rich gas must be distinguished from H2S-bearing gas (from >4 ppm up to 90% H2S).
- **WHY:** Although both CO2 and H2S produce acid gas, only H2S defines sour gas; treating an H2S stream under CO2-only acid-gas assumptions overlooks lethal H2S toxicity and sulfide stress cracking in wet steel piping.
- **PROOF:** Sour gas vs. acid gas classification failure: CO2 alone forms an acid gas, whereas sour gas specifically contains hydrogen sulfide (H2S) causing acute toxicity and sulfide stress cracking. ([source](https://en.wikipedia.org/wiki/Sour_gas))

### `OIL-028` — sour_gas_and_h2s_cracking (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT assume natural gas below 100 ppm H2S is "sweet" or exempt from sour-gas controls across all upstream operations and regulatory regimes.
- **WHEN:** Transitioning between pipeline specs (>100 ppm H2S), upstream Texas Commission on Environmental Quality operations (>24 ppm H2S), and general STP sour-gas criteria (~4 ppm / 5.7 mg/m3 H2S).
- **WHY:** Regulatory and engineering definitions of sour gas span a 25x range (4 ppm vs 24 ppm vs 100 ppm), so gas meeting a 100 ppm pipeline threshold can still breach 24 ppm upstream emission/permitting rules and >4 ppm sour-gas limits.
- **PROOF:** Divergent sour-gas H2S thresholds: ~4 ppm (5.7 mg/m3) at STP, >24 ppm for TCEQ upstream permitting/controls, and >100 ppm for Texas Railroad Commission sour-gas pipelines (with some Canadian wells reaching 90% H2S). ([source](https://en.wikipedia.org/wiki/Sour_gas))

### `OIL-029` — sour_service_metallurgy (`SCAR-S2` · `SPEC` · `ENCYC`)
- **DON'T:** DO NOT conflate sulfide stress cracking (SSC) with stress corrosion cracking (SCC) during failure analysis or corrosion-control design.
- **WHEN:** Material selection, root-cause failure analysis, or mitigation engineering for alloys exposed to H2S environments.
- **WHY:** SSC is a cathodic cracking mechanism driven by atomic hydrogen embrittlement inside the metal matrix, whereas stress corrosion cracking is an anodic cracking mechanism; confusing the two misidentifies the cracking driver.
- **PROOF:** Cathodic hydrogen embrittlement mechanism of Sulfide stress cracking (SSC) vs. anodic Stress corrosion cracking. ([source](https://en.wikipedia.org/wiki/Sulfide_stress_cracking))
