# Metallurgy, Welding & CNC Machining (`158` constraints)

> Stainless galling, work hardening, sensitization, hydrogen cold cracking & chatter  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (76)

### `METAL-001` — automotive_seat_recliner_welding (`PRIMARY`)
- **DON'T:** Do not release front seat assemblies with unverified or marginal welds attaching the seat recliner mechanism to the front seat back frame.
- **WHEN:** During structural welding of the seat recliner mechanism to front seat back frames on passenger vehicles (such as the 2024 Tesla Model Y).
- **WHY:** A defective recliner-to-seat-back weld can fail under load so the seat back frame cannot properly restrain the occupant during a crash, increasing injury risk.
- **PROOF:** NHTSA Recall 24V886000 (Tesla recall SB-24-13-004) recalled 2024 Tesla Model Y vehicles because the weld attaching the seat recliner mechanism to the front seat backs could fail, requiring full seat assembly replacement. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V886000))

### `METAL-002` — driveline_heat_treatment_qc (`PRIMARY`)
- **DON'T:** Do not install or release electric-vehicle drive shafts without verifying proper heat-treatment compliance across each shaft lot.
- **WHEN:** During metallurgical heat treatment and driveline component qualification for 2023-2024 Kia Niro EV and 2023 Kia EV6 vehicles.
- **WHY:** An improperly heat-treated drive shaft fails to achieve the required material strength and fractures under drivetrain load, causing immediate loss of drive power.
- **PROOF:** NHTSA Recall 24V057000 (Kia Recall SC295) on 2023-2024 Kia Niro EV and 2023 Kia EV6 vehicles requiring drive shaft replacement due to improper heat treatment. ([source](https://www.nhtsa.gov/recalls?nhtsaId=24V057000))

### `METAL-013` — sulfidation_corrosion_metallurgy (`PRIMARY`)
- **DON'T:** Do NOT rely on spot-checking only selected segments of high-temperature sulfur-bearing carbon steel piping, and do not leave low-silicon carbon steel in such service or defer replacement based on partial wall-thickness readings.
- **WHEN:** Inspecting and managing carbon steel refinery piping exposed to sulfur-containing hydrocarbons at high temperatures (e.g., 640°F).
- **WHY:** Sulfidation corrosion accelerates dramatically in pipe segments with low silicon content; because silicon varies across pipe spools, thickness measurements on sampled segments do not predict remaining wall thickness on adjacent uninspected segments.
- **PROOF:** US CSB Chevron Richmond Refinery (2012) investigation: the ruptured 1976 carbon steel pipe was low in silicon and failed from sulfidation corrosion; despite a 2002 Chevron Salt Lake City failure and a 2009 recommendation to inspect every high-risk carbon steel segment, Chevron checked only some locations during a 2011 turnaround and deferred full replacement up to 5 years before an uninspected segment failed. ([source](https://www.youtube.com/watch?v=QiILbGbk8Qk))

### `METAL-018` — weld_inspection_ndt (`PRIMARY`)
- **DON'T:** Do not mistake solidification cracking for delayed cold hydrogen cracking or assume a weld that looks intact hours later could not have suffered hot shortness at the moment of freezing.
- **WHEN:** Diagnosing and timing inspection for centerline cracks in submerged arc and high-dilution welds.
- **WHY:** Unlike hydrogen-induced cracking—which initiates only after the weldment cools down—solidification cracking (hot shortness) occurs immediately during solidification as contraction stresses pull apart the liquid sulfide film at the last-to-freeze centerline.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" defect-timing contrast between submerged arc centerline cracking and cold hydrogen cracking. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-019` — weld_metallurgy_cracking (`PRIMARY`)
- **DON'T:** Do not run high-dilution, deep and narrow single-pass welds (such as high-penetration submerged arc passes) on base metals containing sulfur contamination.
- **WHEN:** Welding steel or base metals with residual sulfur contamination using high-dilution processes like submerged arc welding (SAW).
- **WHY:** High dilution mixes excessive base-metal sulfides into one molten pool; as the weld freezes inward, sulfides are rejected to the hottest centerline (last to solidify), forming a continuous sulfide film that blocks columnar grain interlocking so cooling contraction immediately tears the weld down the center (solidification/centerline cracking).
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" welding metallurgy failure breakdown. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-020` — weld_metallurgy_cracking (`PRIMARY`)
- **DON'T:** Do not weld sulfur-contaminated base material without ensuring sufficient manganese is present in the weld metal if sulfur cannot be removed beforehand.
- **WHEN:** Welding base material with unavoidable sulfur content where hot shortness / centerline cracking is a risk.
- **WHY:** Without manganese to react with free sulfur and form discrete manganese sulfide inclusions along individual grain boundaries, sulfur concentrates as a continuous liquid film along the weld centerline, preventing inter-grain bonding across the centerline and cracking upon solidification shrinkage.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" manganese-sulfide grain-boundary remediation mechanism. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-021` — weld_metallurgy_cracking (`PRIMARY`)
- **DON'T:** Do not deposit oversized single weld passes when solidification cracking is a risk; restrict bead size and use smaller, shallower weld runs.
- **WHEN:** Executing weld passes on crack-susceptible or sulfur-bearing base materials.
- **WHY:** Large, deep weld beads dilute more base-metal impurities into a single last-freezing centerline pool while generating higher thermal contraction stress across the unbonded sulfide film, driving immediate centerline rupture.
- **PROOF:** "Solidification Cracking - What you need to know (Part 1)" dilution-control guidance on weld bead geometry. ([source](https://www.youtube.com/watch?v=no5h1h9Eqoo))

### `METAL-085` — tig_weld_repair_cleanliness (`PRIMARY`)
- **DON'T:** DO NOT TIG weld a repair on a machined carbon steel part without first stripping all residual cutting and machining oil from the bore and surrounding surfaces.
- **WHEN:** Performing a TIG weld repair on a freshly machined or tapped mild/carbon steel component.
- **WHY:** Residual machining oil vaporizes under the arc, producing dense smoke, contaminating the molten puddle, preventing proper metallurgical bonding to the base steel, and causing unpredictable burn-through.
- **PROOF:** Jonathan Lewis (Superior Welding / Welding Tips and Tricks Podcast) and NYC CNC on WW155: before TIG plug-welding a cold-rolled steel part, they explicitly wiped off residual machining oil so it would bond cleanly instead of smoking heavily and risking burn-through. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-086` — tig_welding_polarity_setup (`PRIMARY`)
- **DON'T:** NEVER strike a TIG arc on mild or carbon steel right after welding aluminum without confirming the power source has been switched from AC back to DC.
- **WHEN:** Transitioning a shared TIG welding station from aluminum work to a carbon or stainless steel repair.
- **WHY:** Welding steel on AC instead of DC produces an unstable, buzzing alternating arc designed for oxide cleaning rather than steel penetration, ruining puddle control and risking a compromised weld.
- **PROOF:** Jonathan Lewis (Superior Welding) and NYC CNC on WW155: having just welded aluminum on the machine, they immediately noticed the unmistakable harsh buzzing sound upon striking up on mild steel because the welder was still set to AC instead of DC. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-087` — tig_plug_weld_chamfer_prep (`PRIMARY`)
- **DON'T:** DO NOT attempt to TIG plug-weld a through-hole in thick steel without chamfering deeply from both sides so the bevels nearly meet at the center.
- **WHEN:** Preparing a mis-machined through-hole in cold-rolled or mild steel for TIG plug-weld filling and re-tapping.
- **WHY:** Straight bore walls block torch angle, arc reach, and filler access to the center of the part, shielding the root from fusion and trapping internal voids that surface when the hole is re-drilled and tapped.
- **PROOF:** Jonathan Lewis (Superior Welding) and NYC CNC on WW155: to fill a scrapped threaded hole without grinding off the entire edge, they chamfered deeply from both faces so the bevels almost met in the middle, then welded from the bottom outward on both sides. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-089` — tig_plug_weld_root_sequence (`PRIMARY`)
- **DON'T:** NEVER deposit TIG filler onto the upper sidewalls of a chamfered bore before melting and building the puddle solidly up from the very bottom root.
- **WHEN:** Filling a chamfered bore or pocket via TIG welding that will later be re-machined and tapped with threads.
- **WHY:** Bridging across the sidewalls seals off the bottom of the bore with an internal void; while a drill might punch through centerline porosity, a tap cutting into a sidewall void catches, tears threads, or snaps inside the part.
- **PROOF:** Jonathan Lewis (Superior Welding) and NYC CNC on WW155: Jonathan explicitly dropped the puddle at the root and tied into the base material first, warning that starting on the sidewalls leaves a void that ruins re-tapping. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-092` — tig_weld_thermal_management (`PRIMARY`)
- **DON'T:** DO NOT TIG plug-weld a small machined steel part without clamping a heat sink to the opposite section if heat scale, discoloration, or distortion is unacceptable.
- **WHEN:** Performing heavy TIG fill repairs on small, low-thermal-mass machined parts where dimensional stability or surface finish matters.
- **WHY:** Small steel parts lack thermal mass to dissipate a prolonged plug-weld arc, causing the entire part to soak to scaling temperatures that warp critical geometries and degrade surface finish/material performance.
- **PROOF:** NYC CNC and Jonathan Lewis on WW155: plug-welding the small cold-rolled steel piece dumped massive heat into the whole part and caused mill scale to flake off; Jonathan confirmed a clamped heat sink on the opposite end is required to limit overall heat input. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-094` — cnc_multi_op_datum_referencing (`PRIMARY`)
- **DON'T:** NEVER set your Op 2 or rework CNC work offset by probing an unverified opposite stock edge when a centered feature is dimensionally critical.
- **WHEN:** Flipping a part for second/third operations or setting up a weld-repaired blank where hole concentricity to the part profile matters.
- **WHY:** Any variation in overall stock width (e.g., 0.028" undersize on a 1.500" blank) transfers 1:1 as a centerline positional error when referenced from the opposite wall, scrapping critical centered bores and features.
- **PROOF:** NYC CNC on WW155 (Part 3): when remachining the TIG-repaired part, referencing off the opposite edge—which measured ~1.472" instead of nominal 1.500"—shifted the center hole off-center and forced the machinist to remake the part from scratch. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-095` — mig_open_corner_surface_prep (`PRIMARY`)
- **DON'T:** NEVER run an open-corner short-arc MIG weld without first stripping mill scale from every exterior face and inside joint edge using DA pads and Scotch-Brite.
- **WHEN:** Preparing hot-rolled or plate steel coupons/chassis parts for high-visibility open-corner short-arc MIG welding.
- **WHY:** Mill scale left on the faces or inside corners introduces oxides into the molten pool, destabilizing the short-circuit arc, generating soot and inclusions, and destroying both bead appearance and fusion quality.
- **PROOF:** Rodrigo ("Rod") and Brad (HourGlassIngenuity) at Overkill Racing and Chassis: for 1/4-inch open-corner MIG joints, Rod sanded all sides with DA pads and scrubbed every inside edge with a 3-inch Scotch-Brite roll specifically to eliminate mill scale for a clean weld. ([source](https://www.youtube.com/watch?v=VCaG5N39mU0))

### `METAL-097` — mig_pulse_spray_tuning (`PRIMARY`)
- **DON'T:** NEVER try to dial in a pulse-spray MIG machine using standard short-arc voltage and wire-speed settings instead of wire feed speed and arc length.
- **WHEN:** Switching from conventional short-circuit MIG to a synergic pulse-spray MIG process on precision chassis or fabrication joints.
- **WHY:** Pulse-spray transfer detaches droplets via pulsed peak/background current waveforms rather than short-circuiting, so attempting to set raw constant voltage like short-arc fails to regulate arc length and destabilizes droplet transfer.
- **PROOF:** Alex Brown at Overkill Racing and Chassis (HourGlassIngenuity): asked how he would adjust Rod's 18.5 V / 200 IPM short-arc open-corner settings for pulse-spray, Alex explained pulse-spray is structured around wire speed and arc length because the metal transfer method is completely different. ([source](https://www.youtube.com/watch?v=VCaG5N39mU0))

### `METAL-099` — cnc_tool_length_offsets (`PRIMARY`)
- **DON'T:** DO NOT run a CNC machining program without verifying every tool height offset is entered and accurate in the machine control.
- **WHEN:** Setting up tools, changing end mills, or starting a cycle on a CNC mill or machining center.
- **WHY:** A missing or incorrect tool length offset drives the spinning cutter straight into the workpiece, vise, or machine table at rapid or feed rates, causing the most devastating type of CNC crash.
- **PROOF:** NYC CNC (CNC Crashes, Breaking Tools, & Outtakes part 1) cites missing or wrong tool height offsets in the machine control as the #1 cause of the most devastating CNC crashes. ([source](https://www.youtube.com/watch?v=j0ME__3RwWQ))

### `METAL-100` — cnc_work_coordinate_setup (`PRIMARY`)
- **DON'T:** NEVER execute a CNC toolpath without verifying that the CAM work coordinate system (WCS) matches the physical origin probed on the part.
- **WHEN:** Probing work offsets and posting G-code for a CNC mill setup, especially across multi-fixture or multi-operation jobs.
- **WHY:** A coordinate system mismatch between CAM and the machine controller shifts every move to the wrong physical location, plunging cutters directly into fixture jaws, clamps, or uncut stock.
- **PROOF:** NYC CNC (CNC Crashes, Breaking Tools, & Outtakes part 1) warns that having the wrong coordinate system in CAM versus what is found/set on the part is a top crash cause. ([source](https://www.youtube.com/watch?v=j0ME__3RwWQ))

### `METAL-101` — cnc_tool_holding_rigidity (`PRIMARY`)
- **DON'T:** DO NOT leave extra tool shank protruding from the holder unless deep-feature clearance strictly requires it; choke the tool up to the flute.
- **WHEN:** Mounting an end mill into a set-screw or ER collet tool holder for CNC milling in aluminum or steel.
- **WHY:** Extending the tool stickout beyond the flute length sharply reduces bending rigidity, multiplying tool deflection, harmonic chatter, poor surface finishes, and premature carbide breakage.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) instructs choking end mills all the way up in the holder so only the flute extends, warning that extra extension sacrifices major rigidity. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-103` — cnc_end_mill_geometry (`PRIMARY`)
- **DON'T:** DO NOT choose a dead-sharp square-corner end mill for roughing when a ~0.003 in corner radius is permissible on the part.
- **WHEN:** Selecting 3-flute carbide end mills for roughing or adaptive milling in aluminum or steel.
- **WHY:** An unradiused 90-degree flute tip is the structurally weakest point on the cutter and chips first, dumping extra chip load onto the trailing flutes in a downward spiral of harmonics, chipping, and tool shatter.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) highlights that a 0.003 in corner radius on a Lakeshore 3-flute end mill protects the weakest tip corner from chipping first and overloading trailing flutes. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-104` — cnc_chip_load_floors (`PRIMARY`)
- **DON'T:** NEVER run standard end mills below 0.001 in per tooth (and never below the 0.0005 in absolute floor) outside micro-machining.
- **WHEN:** Calculating RPM and feed rate (IPM) for quarter-inch and standard-diameter end mills in aluminum or steel.
- **WHY:** Dropping below the minimum chip-load threshold prevents the cutting edge from shearing and forces it to rub and burnish the material, generating intense heat that rapidly dulls and snaps the tool.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) sets 0.001 in IPT as the starting floor for standard 1/4-in cutters and warns 0.0005 in (5 tenths) is the absolute minimum before rubbing destroys the tool. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-105` — cnc_rubbing_vs_cutting (`PRIMARY`)
- **DON'T:** DO NOT take timid, ultra-light skim cuts thinking it spares the cutter; ensure the flute digs in and shears a real chip.
- **WHEN:** Dialing in roughing or semi-finishing passes or turning down feed overrides on a CNC mill.
- **WHY:** Like an excavator bucket that fails to scoop, an under-engaged flute glides over the surface and burnishes instead of cutting, work-hardening the metal and burning out the cutting edge.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) uses the excavator bucket analogy to show how machinists burn out tools by taking light skim cuts that burnish instead of digging in. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-107` — cnc_chatter_prevention (`PRIMARY`)
- **DON'T:** DO NOT push through audible machining chatter; stop and establish a chatter-free baseline recipe before increasing speeds or feeds.
- **WHEN:** Proving out a new CNC speeds-and-feeds recipe or stepping up material removal rate in steel or aluminum.
- **WHY:** Chatter is unstable harmonic vibration between the cutter and workpiece that ruins surface finish, hammers brittle carbide edges into micro-fractures, and leads to sudden catastrophic tool failure.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) emphasizes starting with a conservative chatter-free recipe (e.g., 75 SFM on a 1/2-in 4-flute) and states chatter is never acceptable. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-108` — cnc_sfm_rpm_ipm_coupling (`PRIMARY`)
- **DON'T:** DO NOT change spindle RPM without proportionally scaling feed rate (IPM), and DO NOT run steel at aluminum surface speeds (250–300 SFM).
- **WHEN:** Adjusting speeds and feeds between steel (~75–100 SFM) and aluminum (~250–300 SFM) or using spindle overrides mid-program.
- **WHY:** Breaking the RPM-to-IPM ratio alters actual chip load per tooth into rubbing or overload regimes, while excessive surface footage in steel overheats the cutter tip and destroys tool life.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) stresses preserving the RPM-to-IPM ratio to hold IPT while dropping SFM from 250–300 in aluminum down to ~100 SFM in steel. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-112` — cnc_climb_milling_chip_entry (`PRIMARY`)
- **DON'T:** NEVER cut from a thin chip entry into a thick exit; engage thick-to-thin so the cutting edge bites immediately and exits without tearing.
- **WHEN:** Selecting climb versus conventional milling orientation and radial tool engagement on CNC milling operations.
- **WHY:** Thin-to-thick cutting forces the flute to rub and skid at initial contact before digging in, creating friction heat and edge wear, while a thick exit tears or micro-cracks the workpiece edge.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial, citing Sandvik's chip-thinning guide) explains that starting thin causes rubbing before cutting, while exiting thin avoids tearing or micro-cracking the part. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-113` — cnc_radial_chip_thinning_finishing (`PRIMARY`)
- **DON'T:** DO NOT leave tiny radial stock (such as 0.001 in) or run uncompensated repeat 2D contour spring passes without compensating for radial chip thinning.
- **WHEN:** Programming finishing passes, multiple contour passes, or spring passes in CAM with minimal radial stepover.
- **WHY:** At a 0.001 in radial stepover on a 1/4-in cutter with 0.001 in programmed IPT, radial chip thinning shrinks true chip thickness to ~0.00013 in—smaller than the cutter's edge bluntness—causing pure rubbing instead of shearing.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) calculates that a 0.001 in radial stepover at 0.001 in programmed IPT yields only ~0.00013 in (1.3 tenths) actual chip thickness—less than the cutter edge's blunt radius. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-114` — tig_welding_surface_prep (`PRIMARY`)
- **DON'T:** DO NOT strike a TIG arc directly over hot-rolled mill scale without grinding down to bright metal first.
- **WHEN:** Preparing to TIG weld hot-rolled carbon steel plate coated with either thin or thick mill scale.
- **WHY:** Mill scale sparks, spits, and spews under the TIG arc, preventing the puddle from wetting and flowing at normal amperage and distorting how the weld pool behaves.
- **PROOF:** weldingtipsandtricks ('TIG Tips for Beginners and Common Mistakes (part 1)') demonstrates live TIG beads over thick mill scale sparkling and stalling until ground clean to bright steel. ([source](https://www.youtube.com/watch?v=c9brySyz-x8))

### `METAL-115` — tig_welding_arc_length (`PRIMARY`)
- **DON'T:** DO NOT hold a TIG arc length greater than the diameter of your tungsten electrode.
- **WHEN:** Running a TIG bead near minimum working amperage, such as 79 amps on 1/8-inch thick plate.
- **WHY:** Extending the arc past 1x electrode diameter widens the arc plume, drops heat concentration so the puddle stops advancing, and melts the hot filler rod tip into blobs in the puddle.
- **PROOF:** weldingtipsandtricks ('TIG Tips for Beginners and Common Mistakes (part 1)') shows a 79-amp bead on 1/8-inch plate stalling and blobbing filler rod when the arc is lengthened, then recovering immediately when tightened. ([source](https://www.youtube.com/watch?v=c9brySyz-x8))

### `METAL-116` — tig_welding_electrode_hygiene (`PRIMARY`)
- **DON'T:** NEVER continue TIG welding with a tungsten tip that has had puddle or filler metal flicked onto it.
- **WHEN:** During any TIG pass immediately after accidental contact between the molten puddle or filler rod and the hot tungsten tip.
- **WHY:** Metal contamination on the tungsten tip throws a wide arc haze and produces an erratic, inconsistent arc instead of holding a focused cone.
- **PROOF:** weldingtipsandtricks ('TIG Tips for Beginners and Common Mistakes (part 1)') flicks metal onto a sharpened tungsten and demonstrates the resulting wide haze and erratic arc. ([source](https://www.youtube.com/watch?v=c9brySyz-x8))

### `METAL-117` — tig_welding_tungsten_prep (`PRIMARY`)
- **DON'T:** DO NOT snap a tungsten electrode by hand without first scoring it almost all the way through.
- **WHEN:** Cutting or shortening a tungsten electrode to length before grinding a point, especially for AC TIG welding.
- **WHY:** Snapping unscored tungsten fractures and splits the electrode lengthwise, causing severe arc instability that acts up significantly worse on AC than on DC.
- **PROOF:** weldingtipsandtricks ('TIG Tips for Beginners and Common Mistakes (part 1)') snaps an unscored tungsten to expose a lengthwise split and warns it destabilizes AC welding severely. ([source](https://www.youtube.com/watch?v=c9brySyz-x8))

### `METAL-118` — tig_welding_tungsten_grinding (`PRIMARY`)
- **DON'T:** DO NOT leave sideways or radial grinding scratches across a sharpened tungsten tip; grind all marks lengthwise.
- **WHEN:** Sharpening a TIG tungsten electrode on a grinding wheel, particularly for low-amperage arc starts.
- **WHY:** Rough or sideways scratches disrupt controlled electron emission at the point, causing poor low-amperage arc starts and stray arc jumps that can melt unintended hardware like a cooling fan.
- **PROOF:** weldingtipsandtricks ('TIG Tips for Beginners and Common Mistakes (part 1)') warns radial grinding marks ruin low-amperage starts and can cause stray arcs that melt nearby parts like a cooling fan. ([source](https://www.youtube.com/watch?v=c9brySyz-x8))

### `METAL-119` — tig_welding_polarity_setup (`PRIMARY`)
- **DON'T:** NEVER strike a DC TIG arc on stainless steel without verifying straight polarity on the machine's identical-looking lead ports.
- **WHEN:** Setting up or swapping TIG torch and ground cables on a welding machine with identical-looking plus and minus ports.
- **WHY:** Reversing the torch and ground leads sends excessive heat into the pointed tungsten on arc initiation, instantly balling the tip and burning the electrode back into the torch.
- **PROOF:** Weld.com ('Top 5 Mistakes in TIG Welding and How to Fix Them: Part 1') hooks leads up in reverse polarity on stainless steel and shows the pointed tungsten immediately balling and disappearing into the torch until swapped to straight polarity. ([source](https://www.youtube.com/watch?v=LBXSVCmuBeY))

### `METAL-120` — tig_welding_torch_angle (`PRIMARY`)
- **DON'T:** DO NOT let your TIG torch angle droop past 45 degrees toward 60 degrees or ride the ceramic cup flat on the part.
- **WHEN:** Welding TIG passes when tilting the torch to peek at the puddle or late in the day as wrist fatigue causes gradual droop.
- **WHY:** Drooping toward the ~60-degree tipping point deflects shielding argon sideways off the weld zone, destabilizing the arc and ruining the round puddle shape.
- **PROOF:** Weld.com ('Top 5 Mistakes in TIG Welding and How to Fix Them: Part 1') sweeps torch angle from upright through 15°, 30°, and 45° to the ~60° tipping point where argon deflects and arc stability collapses. ([source](https://www.youtube.com/watch?v=LBXSVCmuBeY))

### `METAL-122` — mig_welding_surface_prep (`PRIMARY`)
- **DON'T:** DO NOT MIG weld over rust or heavy mill scale without knocking the joint clean with a flapper disc first.
- **WHEN:** Running short-circuit MIG beads on rusted or mill-scaled hot-rolled carbon steel.
- **WHY:** Rust and mill scale trapped under the weld starve the pool of fluidity, prevent bead edges from blending into parent metal, interrupt the arc, and increase spatter.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 1) runs adjacent beads on flapper-cleaned versus rusted/scaled steel, demonstrating starved fluidity, cold arc sound, spatter, and poor toe tie-in. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-123` — mig_welding_voltage_overdrive (`PRIMARY`)
- **DON'T:** DO NOT raise MIG voltage sharply above your wire-feed baseline (e.g., 25.5V vs. 19.5V at 200 IPM) without matching wire speed.
- **WHEN:** Dialing in short-circuit MIG parameters on mild steel when trying to flatten or widen a weld bead.
- **WHY:** Excess voltage without added wire feed pushes transfer out of crisp short-circuit into hot globular transfer, melting the wire tip off in oversized globs and producing an overly wide bead.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 1) raises voltage from a 19.5V / 200 IPM baseline to 25.5V at 200 IPM, demonstrating globular balling off the wire tip and an overly wide bead. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-124` — mig_welding_voltage_underdrive (`PRIMARY`)
- **DON'T:** DO NOT drop MIG voltage far below your wire-feed baseline (e.g., 15V vs. 19.5V at 200 IPM) without lowering wire speed.
- **WHEN:** Turning down MIG voltage on mild steel to cut heat input while leaving wire feed speed unchanged.
- **WHY:** Under-volted wire lacks the arc energy to clear a trench or form a true weld pool, causing filler metal to pile coldly on top of the surface without fusing into the parent metal.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 1) drops voltage from 19.5V to 15V at 200 IPM and shows cold bead metal stacking on top of the plate with no trenching or fusion. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-125` — mig_welding_electrical_stickout (`PRIMARY`)
- **DON'T:** DO NOT pull MIG electrical stick-out far beyond the 3/8-inch to 1/2-inch contact-tip-to-work window during short-circuit welding.
- **WHEN:** Reaching into awkward joints or pulling the MIG nozzle back from the plate to get a clearer view of the arc.
- **WHY:** Even when the arc still sounds stable, pulling the nozzle too far back loses shielding gas coverage over the puddle, producing a crowned bead hiding subsurface porosity, voids, and bug holes.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 2) pulls stick-out well past 1/2 inch and exposes crowned bead bumps hiding subsurface porosity and bug holes even though the machine still runs fairly stably. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-126` — mig_welding_contact_tip_clearance (`PRIMARY`)
- **DON'T:** DO NOT cram the MIG nozzle down below 3/8-inch electrical stick-out close to the molten weld pool.
- **WHEN:** Welding tight lap, T-fillet, or groove joints where operators push the gun close to stay on the seam.
- **WHY:** Shoving the contact tip too close risks welding the filler wire directly into the copper contact tip, while the nozzle blocks your line of sight so you cannot track the joint straight.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 2) demonstrates overly short stick-out blocking joint sightlines, causing crooked travel and risking welding the wire into the copper contact tip. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-127` — mig_welding_shielding_gas_high (`PRIMARY`)
- **DON'T:** DO NOT crank MIG shielding gas flow far above ~20 CFH expecting cleaner welds or stronger atmospheric coverage.
- **WHEN:** Setting shielding gas regulator flow rate prior to indoor short-circuit MIG welding.
- **WHY:** Gas ripping out of the nozzle too fast creates a Venturi effect that draws surrounding air behind the gas stream directly into the molten weld pool, causing porosity while wasting gas.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 3) contrasts a 20 CFH baseline against cranked-up flow, explaining the Venturi effect pulling ambient air into the pool alongside wasted gas. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-128` — mig_welding_shielding_gas_low (`PRIMARY`)
- **DON'T:** DO NOT run MIG shielding gas flow down around 5 CFH to conserve cylinder gas during short-circuit welding.
- **WHEN:** Welding with an under-adjusted flowmeter or near an empty shielding gas bottle.
- **WHY:** Insufficient gas volume fails to displace atmosphere around the arc, shifting the arc sound and trapping subsurface porosity and surface bug holes inside the cooling weld bead.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 3) drops gas flow from 20 CFH to 5 CFH and shows altered arc sound, subsurface porosity, and emerging bug holes in the bead. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-129` — mig_welding_travel_speed_fast (`PRIMARY`)
- **DON'T:** DO NOT outrun the MIG weld pool with excessive forward travel speed just because the wire is feeding smoothly.
- **WHEN:** Moving the MIG gun along a joint where uniform bead width and parent-metal fusion are required.
- **WHY:** Jetting forward too quickly causes the bead to narrow and peak inconsistently while denying the molten pool time to direct heat and fuse into the parent metal.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 3) speeds up travel mid-bead and shows the weld abruptly narrowing, peaking, and losing consistent fusion into the parent metal. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-130` — mig_welding_travel_speed_slow (`PRIMARY`)
- **DON'T:** DO NOT crawl slowly with a MIG gun to pile up a wider, taller bead thinking extra weld metal adds joint strength.
- **WHEN:** Welding near plate edges or deliberately slowing travel pace to beef up a MIG bead in one pass.
- **WHY:** Dwelling too slowly cooks the base material red-hot, keeps the weld pool molten for too long, and stacks excessive weld metal that adds heat input without adding joint strength.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 3) slows travel down near a plate edge, overheating the steel to a red-hot glow with excessive weld buildup that adds no strength. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-131` — mig_welding_gun_angle (`PRIMARY`)
- **DON'T:** DO NOT lean a MIG gun into an extreme forward push or sideways tilt angle away from perpendicular.
- **WHEN:** Running wire-feed MIG passes with an argon/CO2 shielding gas mixture on mild steel.
- **WHY:** Leaning the nozzle over too far strips away the protective argon/CO2 gas blanket around the molten weld pool, ejecting heavy spatter and BBs while making wire feed feel erratic and out of control.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 4) demonstrates leaning the MIG gun way forward in a big push angle and tilted sideways, throwing spatter/BBs onto the welder and losing shielding gas coverage. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-132` — mig_welding_wire_stickout (`PRIMARY`)
- **DON'T:** DO NOT twist or lay a MIG gun handle over mid-pass without dropping your hand closer to maintain stick-out.
- **WHEN:** Adjusting torch posture or rolling your wrist around a MIG joint while keeping the arc lit.
- **WHY:** Twisting and laying the gun handle sideways automatically lengthens electrical wire stick-out away from the plate, pushing the arc outside its stable operating range and causing erratic wire feed unless compensated.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 4) demonstrates twisting the gun handle over and notes that doing so automatically increases electrical wire stick-out unless actively kept close within range. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-134` — open_root_groove_bevel_prep (`PRIMARY`)
- **DON'T:** DO NOT bevel open-root V-groove test plates to a steep 22.5-degree angle instead of a standard 37.5-degree bevel.
- **WHEN:** Preparing structural groove plates for an open-root vertical weld pass.
- **WHY:** A narrow 22.5-degree bevel restricts electrode access down into the root opening, causing molten filler metal to bridge and bunch up in the center of the groove instead of punching through to the backside, resulting in incomplete joint penetration.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', parts 1 & 2) intentionally preps plates with a 22.5-degree bevel instead of 37.5 degrees and runs a vertical open-root pass that bunches up in the middle and fails to penetrate to the backside. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-135` — open_root_root_face_land (`PRIMARY`)
- **DON'T:** DO NOT leave an oversized 3/32-inch or thicker root face (land) when prepping an open-root groove joint meant for a 1/16-inch land.
- **WHEN:** Grinding the root edge on open-root groove plates paired with a 3/32-inch to 1/8-inch root opening.
- **WHY:** Excessive land thickness squeezes the root opening shut thermally and mechanically, blocking the arc from breaking through the back edges of the plates and leaving incomplete joint penetration along the root.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', parts 1 & 2) demonstrates that a ~3/32-inch land (versus their standard ~1/16-inch land) starves arc punch during a vertical whip-and-pause root pass and leaves incomplete joint penetration. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-139` — vertical_weave_weld_technique (`PRIMARY`)
- **DON'T:** DO NOT travel slowly across the center of an out-of-position vertical weave pass instead of pausing ~2 seconds at the toes.
- **WHEN:** Weaving a cap pass vertically uphill on groove plates where gravity pulls the molten puddle downward.
- **WHY:** Because gravity naturally feeds molten weld metal into the center of an out-of-position bead, lingering in the middle piles up a high crown and drives weld reinforcement past the 1/8-inch limit; only the side toes need a ~2-second hold while crossing the middle fast.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 2) intentionally goes slow through the center of a vertical cap pass to produce a high-crown excessive reinforcement defect measuring 5/32 to 3/16 inch, contrasting it with holding the sides for ~2 seconds and moving faster across the middle. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-142` — smaw_arc_length_control (`PRIMARY`)
- **DON'T:** DO NOT hold a stick welding arc length longer than the core diameter of the electrode (e.g., >1/8 inch for 1/8-inch rod or >5/32 inch for 5/32-inch rod).
- **WHEN:** Manual SMAW (stick) welding where arc gap is controlled by hand feed as the rod consumes.
- **WHY:** Long-arcing beyond the electrode diameter destabilizes arc transfer and blows molten droplets outward, showering the base plate and worktable with fused spatter ('buckshot') that requires heavy grinding cleanup.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 3) warns against excessive arc length causing spatter and specifies maintaining an arc gap matching the electrode diameter—1/8 inch for a 1/8-inch electrode and 5/32 inch for a 5/32-inch electrode. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-145` — bladesmithing_pre_quench_geometry (`PRIMARY`)
- **DON'T:** DO NOT grind a carbon steel blade edge thinner than 1 mm (0.040–0.044 in) prior to austenitizing and quenching.
- **WHEN:** Rough-grinding knife bevels on high-carbon or san-mai blades prior to heat treatment.
- **WHY:** An edge under 0.5 mm cools far faster than the spine and lacks the cross-sectional mass to resist martensitic expansion, causing the transforming edge to wrinkle, push sideways into severe warps, or crack under quench stress.
- **PROOF:** Sam Towns, Bladesmith ('Heat treating deep dive: what NOT to do, and how to fix it') demonstrates scrap blades ground under 0.5 mm developing edge wrinkling, severe bends, and cracking compared to the ~1 mm pre-quench rule of thumb. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-146` — bladesmithing_surface_prep (`PRIMARY`)
- **DON'T:** DO NOT send a blade into the quench with coarse 50-grit grinding scratches or sharp tool gouges left on the bevels.
- **WHEN:** Finishing pre-quench bevel surfaces on forged or stock-removed carbon steel blades before hardening.
- **WHY:** Deep 50-grit belt lines and sharp gouges act as localized stress risers along the bevel toward the thin edge, concentrating thermal contraction and phase-transformation stress into crack initiation sites during the quench.
- **PROOF:** Sam Towns, Bladesmith scores a test blade with a high-speed steel tap and leaves 50-grit scratches on scrap blades, contrasting that against sanding to 120 grit before heat treat to avoid stress risers. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-147` — bladesmithing_pre_quench_geometry (`PRIMARY`)
- **DON'T:** DO NOT quench a blade with uneven, faceted, or asymmetrical bevel thickness (such as an unbalanced chisel grind) without expecting lateral warpage.
- **WHEN:** Preparing faceted saber grinds, uneven kitchen knife bevels, or asymmetrical chisel grinds for hardening.
- **WHY:** Thicker steel sections retain heat and cool slower than thinner opposing areas, creating mismatched thermal contraction and martensite formation timing across the blade thickness that pulls the blade into a lateral bend.
- **PROOF:** Sam Towns, Bladesmith shows a hunting knife with faceted, off-center saber grinds and warns that uneven or chisel grinds warp severely because one face holds more mass than the other. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-148` — bladesmithing_normalization (`PRIMARY`)
- **DON'T:** NEVER quench an as-forged, cold-hammered, or previously heat-treated blade without running normalization cycles first.
- **WHEN:** Heat treating blades directly off the forge/anvil, after cold straightening, or when re-hardening older scrap blades.
- **WHY:** Forging and cold-working leave coarse grain structures and locked-in internal stresses; skipping normalization compounds those residual stresses with quench shock, triggering severe warpage, cracks, and laminate separation.
- **PROOF:** Sam Towns, Bladesmith ('normalization is the cornerstone of good heat treatment') intentionally skips normalizing his test blades, resulting in severe warps, audible crack pings, and spine delamination. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-149` — bladesmithing_pre_quench_prep (`PRIMARY`)
- **DON'T:** DO NOT cold-hammer a forged blade or let rough-grinding friction heat creep into a thin edge before heat treatment.
- **WHEN:** Straightening forged blades cold on the anvil or profiling/grinding thin edges prior to austenitizing.
- **WHY:** Cold hammering introduces uneven work-hardened internal stresses while localized grinding heat alters the steel's grain structure along the thin edge, priming the blade to warp or crack as soon as it enters the quenchant.
- **PROOF:** Sam Towns, Bladesmith cold-forges a kitchen knife with a hammer and lets grinding heat run into its thin edge prior to hardening to induce pre-quench stress and grain alteration. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-150` — bladesmithing_austenitizing (`PRIMARY`)
- **DON'T:** DO NOT overheat carbon blade steel up toward 1000°C above its ~800–820°C target austenitizing temperature before quenching.
- **WHEN:** Soaking high-carbon file steel or laminated san-mai blades in the forge prior to quenching.
- **WHY:** Overshooting austenitizing temperature coarsens the internal grain structure and magnifies thermal gradients during cooling, making the steel brittle and far more prone to severe warping and catastrophic quench cracking.
- **PROOF:** Sam Towns, Bladesmith intentionally overshoots toward ~1000°C before cooling to ~800–820°C in his failure tests, inducing coarse grain, extreme warpage, and cracking in his scrap blades. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-151` — bladesmithing_austenitizing (`PRIMARY`)
- **DON'T:** NEVER heat only one face of a knife blade unevenly in the forge when bringing it up to hardening temperature.
- **WHEN:** Austenitizing flat or thin knife blades inside a forge up to orange hardening heat before quenching.
- **WHY:** One side reaches full austenitizing temperature and transforms on quench while the cooler side does not, creating uneven contraction and expansion across the cross-section that bends the blade into a banana curve or warps it in the fire.
- **PROOF:** Sam Towns, Bladesmith explains that heating one side hotter than the other causes differential tracking and 'banana' warping, and Furnace Brook Iron Works flips blades repeatedly in the forge so they do not warp in the heat. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-152` — bladesmithing_quenching (`PRIMARY`)
- **DON'T:** DO NOT plunge an austenitized knife blade sideways or at a lateral angle into the quench tank instead of straight edge-down or spine-down.
- **WHEN:** Submerging hot carbon steel or laminated san-mai blades from the forge into oil, water, or brine.
- **WHY:** Entering sideways cools one flat face of the blade before the other, creating an instantaneous thermal and martensitic expansion mismatch across the blade width that twists it in the tongs and locks in severe lateral warpage.
- **PROOF:** Sam Towns, Bladesmith plunges his san-mai blades sideways at an angle into brine, immediately feeling the blade twist in the tongs and producing massive lateral warps, crack pings, and delamination. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-153` — bladesmithing_quenching (`PRIMARY`)
- **DON'T:** DO NOT quench thin-edged high-carbon file steel or questionable san-mai laminates in ice-cold water or fast brine.
- **WHEN:** Hardening file steel blades or mild-steel-clad san-mai blades with <0.5 mm edges or imperfect forge welds.
- **WHY:** Ice-cold water and brine extract heat far faster than oil, eliminating the window to straighten bends and generating violent thermal shock that snaps thin edges, cracks the core, and explosively delaminates weld seams.
- **PROOF:** Sam Towns, Bladesmith plunges a thin-edged mild-steel-clad san-mai blade with questionable forge welds into brine, producing two distinct crack pings, severe warpage, and explosive spine delamination straight through the core. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-154` — bladesmithing_post_quench_handling (`PRIMARY`)
- **DON'T:** NEVER drop an as-quenched, untempered blade or lever on its tip (such as in an anvil hardy hole) before tempering.
- **WHEN:** Handling, inspecting, or attempting mechanical straightening on a freshly quenched blade before it enters the tempering oven.
- **WHY:** Freshly quenched martensite—especially at a thin tip that cools almost instantaneously even in oil—is at peak glass-like brittleness with zero ductility, so minor impacts or prying loads cleanly snap or shatter the blade.
- **PROOF:** Sam Towns, Bladesmith snaps the tip off an oil-quenched hunting knife while levering it in the hardy hole and warns against dropping freshly hardened blades on the shop floor because they will shatter. ([source](https://www.youtube.com/watch?v=bGqMnF9IAVc))

### `METAL-155` — bladesmithing_oil_quenching (`PRIMARY`)
- **DON'T:** NEVER quench a hot knife blade into cold quench oil below 150°F without preheating the oil bath first.
- **WHEN:** Preparing an oil quench pan in cold ambient shop conditions before hardening forged carbon-steel blades.
- **WHY:** Cold quench oil has excessive viscosity and forms an insulating vapor/vacuum pocket around hot steel instead of wetting the surface cleanly, stalling heat extraction and preventing the blade from hardening properly.
- **PROOF:** Furnace Brook Iron Works ('How I Heat Treat And Temper My Knife Blades') monitors quench oil with a thermometer and swirls hot rebar until the oil exceeds 150°F, noting cold oil is too thick and fails to quench properly. ([source](https://www.youtube.com/watch?v=g-urlWjkDIM))

### `METAL-156` — bladesmithing_austenitizing (`PRIMARY`)
- **DON'T:** NEVER leave a knife blade stationary on one side in the forge when bringing it up to high-orange hardening heat without watching the thin tip.
- **WHEN:** Heating forged carbon-steel frontier-pattern blades in the forge to high-orange austenitizing color before oil quenching.
- **WHY:** Unflipped blades absorb radiant and flame heat unevenly across their faces while thin tips overheat rapidly, causing the blade to warp while still in the fire and coarsening grain at the tip before the quench begins.
- **PROOF:** Furnace Brook Iron Works flips the knife blade repeatedly during heating to high orange and specifically warns to watch the tip and avoid heating just one side so the blade does not warp inside the forge. ([source](https://www.youtube.com/watch?v=g-urlWjkDIM))

### `METAL-157` — bladesmithing_tempering (`PRIMARY`)
- **DON'T:** NEVER test, use, or put handles on an as-quenched blade that skates a file without tempering it back (e.g., 1 hour at 400–410°F to bronze/straw).
- **WHEN:** Finishing a freshly oil-quenched high-carbon blade after file-testing confirms full glass-hard martensite.
- **WHY:** As-quenched untempered steel is glass-hard and completely unusable under real-world shock; without tempering back to the target straw/bronze temperature, any drop on the floor or impact in testing will shatter the blade.
- **PROOF:** Furnace Brook Iron Works tempers blades for 1 hour at 400–410°F to a bronze/straw oxide color and notes that TV shows like Forged in Fire omit off-camera tempering, whereas skipping it makes blades shatter if dropped or struck. ([source](https://www.youtube.com/watch?v=g-urlWjkDIM))

### `METAL-003` — electrochemical_corrosion (`ENCYC`)
- **DON'T:** NEVER place two dissimilar metals in electrical contact while both are exposed to a shared electrolyte.
- **WHEN:** Two different metals sharing an electrical conduction path and immersed in or bridged by an electrolyte.
- **WHY:** Electrical contact plus an electrolyte creates an electrochemical galvanic cell that selectively oxidizes and corrodes one of the coupled metals.
- **PROOF:** Galvanic (bimetallic) corrosion of the anodic metal. ([source](https://en.wikipedia.org/wiki/Galvanic_corrosion))

### `METAL-004` — fatigue_fracture_mechanics (`ENCYC`)
- **DON'T:** NEVER rely on ductile plastic yielding to tolerate notches, holes, grooves, nicks, or scratches in components exposed to repeated low-level loading.
- **WHEN:** Ductile structural metals subjected to repeated low-level cyclic (fatigue) loading.
- **WHY:** Although ductile metals survive large static loads via local plastic yielding and stress redistribution, fatigue cracks always start at stress raisers and slowly grow under cyclic loading until the component fails.
- **PROOF:** Fatigue crack initiation and growth at stress raisers in ductile metals ([source](https://en.wikipedia.org/wiki/Stress_concentration))

### `METAL-005` — gearing_and_couplings (`ENCYC`)
- **DON'T:** NEVER specify or machine zero-backlash reversing gear trains or mechanical couplings without clearance allowance for thermal expansion, load deflection, manufacturing tolerances, and lubrication.
- **WHEN:** Reversing gear trains and mated mechanical couplings operating under thermal expansion, mechanical load deflection, lubricant films, and manufacturing tolerances.
- **WHY:** Thermal expansion, deflection under load, manufacturing errors, and lubricant film thickness consume the mating clearance; without intentional backlash, mated teeth bind and jam the mechanism.
- **PROOF:** Mechanical jamming in reversing gear trains and couplings caused by zero-clearance interference. ([source](https://en.wikipedia.org/wiki/Backlash_%28engineering%29))

### `METAL-006` — localized_corrosion (`ENCYC`)
- **DON'T:** NEVER permit localized depassivation of a small surface area on a passive metal component surrounded by a large intact surface in an electrolyte.
- **WHEN:** Passive metals exposed to an electrolyte where a small defect area depassivates adjacent to a vast passive area.
- **WHY:** The tiny depassivated spot becomes anodic (oxidation) while the potentially vast intact surface acts as the cathode (reduction), concentrating galvanic attack into deep holes with limited ion diffusion.
- **PROOF:** Pitting corrosion driven by small-anode / large-cathode localized galvanic coupling. ([source](https://en.wikipedia.org/wiki/Pitting_corrosion))

### `METAL-007` — mechanical_joints_and_fatigue (`ENCYC`)
- **DON'T:** NEVER allow loaded contact joints—such as shrink fits, bearing seats, bolted parts, splines, or dovetail connections—to experience tangential oscillatory micro-motion, even at amplitudes as small as 3 nm.
- **WHEN:** Loaded contacting surfaces in shrink fits, bearing seats, bolted assemblies, splines, and dovetails undergoing tangential oscillation (3 nm to millimeter amplitudes).
- **WHY:** Small tangential movements shear off adhered contact asperities, generating wear debris, increased surface roughness, and micropits that act as stress concentrators and reduce component fatigue strength.
- **PROOF:** Fretting wear, surface micropitting, and reduced fatigue strength in loaded mechanical joints. ([source](https://en.wikipedia.org/wiki/Fretting))

### `METAL-008` — mechanical_valvetrains (`ENCYC`)
- **DON'T:** NEVER eliminate mechanical lash completely in a valve train equipped with mechanical tappets.
- **WHEN:** Valve trains operating with mechanical tappets across operating thermal and load cycles.
- **WHY:** A defined range of lash is physically required for mechanical-tappet valves to close and operate properly; eliminating lash removes thermal/mechanical slack and prevents proper valve operation.
- **PROOF:** Valve train malfunction from zero tappet lash. ([source](https://en.wikipedia.org/wiki/Backlash_%28engineering%29))

### `METAL-009` — metallurgy_heat_treatment (`ENCYC`)
- **DON'T:** DO NOT specify thermal heat treatment to strengthen pure copper, pure aluminum, or non-heat-treatable alloys such as low-carbon steel.
- **WHEN:** Strengthening processes for pure copper, pure aluminum, or low-carbon steel alloys not amenable to heat treatment.
- **WHY:** Pure copper and pure aluminum can be strengthened only via work hardening (dislocation generation and movement during plastic deformation), and alloys like low-carbon steel cannot be strengthened by thermal heat treatment.
- **PROOF:** Non-amenability of pure copper, pure aluminum, and low-carbon steel to strengthening heat treatment ([source](https://en.wikipedia.org/wiki/Work_hardening))

### `METAL-010` — pressure_vessels_and_pipelines (`ENCYC`)
- **DON'T:** NEVER assume removing external applied loads protects hydrogen-charged high-strength steels in pressure vessels or pipelines when residual tensile stress remains, nor equate high-strength steel resistance with mid-strength steel.
- **WHEN:** High-strength steels in gaseous dihydrogen pressure vessels/pipelines or aqueous corrosion near room temperature carrying manufacturing residual stress.
- **WHY:** Hydrogen embrittlement requires only diffusible hydrogen plus mechanical stress—applied or residual—and higher-strength steels are intrinsically more susceptible to crack initiation and propagation than mid-strength steels.
- **PROOF:** Hydrogen-assisted cracking (HIC) under residual stress in high-strength steels. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `METAL-011` — steel_heat_treatment (`ENCYC`)
- **DON'T:** DO NOT heat steel to 700 °C or above in atmospheres containing oxygen or hydrogen when surface hardness must be retained.
- **WHEN:** Heating steel to 700 °C or above in contact with gases containing oxygen or hydrogen.
- **WHY:** Carbon reacts at the steel surface with O2- or H2-bearing gases, driving outward interstitial carbon diffusion and dissolving internal carbides; removing hard carbide phases softens the gas-exposed surface.
- **PROOF:** High-temperature surface decarburization softening of steel (>= 700 °C) ([source](https://en.wikipedia.org/wiki/Decarburization))

### `METAL-012` — structural_mechanics_stress_concentration (`ENCYC`)
- **DON'T:** DO NOT leave holes, grooves, notches, sharp fillets, nicks, or scratches unmitigated in brittle structural components subjected to tensile loading.
- **WHEN:** Brittle materials under tensile load where geometric irregularities or surface damage interrupt stress flow (e.g., circular hole in an infinite plate under uniaxial stress has Kt = 3).
- **WHY:** Discontinuities concentrate local stress well above nominal far-field stress; because brittle materials cannot plastically yield to redistribute peak stress, they fracture directly at the stress concentration.
- **PROOF:** Brittle fracture at tensile stress raisers (e.g., uniaxial circular hole Kt = 3) ([source](https://en.wikipedia.org/wiki/Stress_concentration))

### `METAL-014` — surface_finishing_and_pickling (`ENCYC`)
- **DON'T:** NEVER perform poorly controlled electroplating, acid pickling/etching/cleaning, or excessive cathodic protection on stressed high-strength steels without preventing atomic hydrogen uptake.
- **WHEN:** Electroplating, acid pickling/etching/cleaning, or aqueous cathodic protection of high-strength steels near room temperature.
- **WHY:** Electrochemical reactions generate atomic hydrogen directly at the metal surface, which dissolves rapidly into the lattice at room temperature and combines with residual or applied stress to trigger brittle cracking.
- **PROOF:** Hydrogen embrittlement failure caused by electrochemical atomic hydrogen charging. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `METAL-015` — thermal_dimensional_engineering (`ENCYC`)
- **DON'T:** DO NOT treat the coefficient of linear thermal expansion as constant across large temperature changes.
- **WHEN:** Dimensional, strain, or clearance calculations spanning large temperature changes (outside phase transitions).
- **WHY:** While nearly constant over small temperature changes, higher thermal energy over larger temperature rises weakens intermolecular forces and allows greater atomic displacement, causing the thermal expansion coefficient to increase with temperature.
- **PROOF:** Non-linear temperature-dependent increase in linear thermal expansion coefficient ([source](https://en.wikipedia.org/wiki/Thermal_expansion))

### `METAL-016` — thermal_phase_metallurgy (`ENCYC`)
- **DON'T:** DO NOT assume monotonic length, area, and volume expansion with rising temperature across material phase transitions.
- **WHEN:** Heating or cooling metals or materials through phase transitions.
- **WHY:** Monotonic thermal expansion driven by increased average molecular kinetic energy and weaker intermolecular forces applies outside phase transitions, where phase changes disrupt monotonic size and density scaling.
- **PROOF:** Non-monotonic dimensional and density behavior across phase transitions ([source](https://en.wikipedia.org/wiki/Thermal_expansion))

### `METAL-017` — tribology_and_machining (`ENCYC`)
- **DON'T:** NEVER run metal-on-metal sliding surfaces under high compressive contact force with inadequate lubrication.
- **WHEN:** Sliding metal contacts subjected to high compressive normal force without adequate lubrication.
- **WHY:** Friction and solid-state adhesion cause subsurface crystal structure to slip and tear, gouging or chipping the substrate while transferring balled-up or friction-welded lumps onto the mating surface.
- **PROOF:** Adhesive galling, subsurface crystal tearing, and friction welding of sliding metal surfaces. ([source](https://en.wikipedia.org/wiki/Galling))

### `METAL-022` — welding_and_thermal_cycles (`ENCYC`)
- **DON'T:** NEVER ignore differential cooling contraction across localized weld heat zones or rigid part fixturing during welding.
- **WHEN:** Weldments subjected to localized welding heat where expansion is absorbed by molten metal or part placement constraints, followed by uneven cooling.
- **WHY:** Because areas of the weldment cool and contract by different amounts after expansion was accommodated while molten or constrained, permanent unintended residual stresses remain after cooling and can cause premature structural failure.
- **PROOF:** Premature structural failure from locked-in weldment residual stresses. ([source](https://en.wikipedia.org/wiki/Residual_stress))

### `METAL-023` — welding_metallurgy (`ENCYC`)
- **DON'T:** NEVER weld steels or hydrogen-susceptible alloys (Fe, Ni, Ti, Co, Pd) using damp welding rods or allow moisture to contact the molten weld pool.
- **WHEN:** Arc or fusion welding of steels, iron, nickel, titanium, cobalt, or palladium alloys with damp electrodes or moisture exposure while molten.
- **WHY:** Moisture during welding introduces atomic (diffusible) hydrogen into the molten and solidifying metal; once absorbed, hydrogen lowers the stress required for cracks to initiate and propagate under cooling residual stress.
- **PROOF:** Hydrogen-induced cracking (HIC) / hydrogen embrittlement from damp welding consumables. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

## Tier A — Empirical Failure Modes & Postmortems (77)

### `METAL-044` — co2_laser_back_reflection_resonator (`PRIMARY`)
- **DON'T:** NEVER fire a CO2 laser perpendicular to copper or aluminium workpieces without tilting the processing head off-normal.
- **WHEN:** When cutting or engraving copper, copper-coated substrates (such as 2mm copper-coated alumina), or aluminium with a CO2 laser where absorption is only ~1-2%.
- **WHY:** At the CO2 laser wavelength, copper and aluminium absorb only 1-2% of incident energy and reflect the remainder; an untilted processing head funnels specularly reflected radiation straight back into the laser resonator, risking resonator damage and hazardous stray reflections while leaving insufficient absorbed energy to melt through.
- **PROOF:** Engineering.SE thread '150W laser cutting various materials' analyzing Universal PLS6.150D CO2 laser cutting of 2mm copper-coated alumina (question 60024). ([source](https://engineering.stackexchange.com/questions/60024/150w-laser-cutting-various-materials))

### `METAL-045` — laser_cutting_aluminum_oxygen_assist (`PRIMARY`)
- **DON'T:** DO NOT use oxygen assist gas or steel power benchmarks when laser cutting aluminium.
- **WHEN:** When laser cutting aluminium where molten metal in the kerf contacts the assist gas jet, and when sizing required laser wattage against steel cut parameters.
- **WHY:** Molten aluminium reacts with oxygen to form a ceramic oxide that clogs the cut kerf instead of blowing clear. Switching to an inert process gas like nitrogen avoids ceramic clogging, but forfeits oxygen's exothermic melting assist while reflective and thermal power losses remain higher than in steel, causing underpowered CO2 lasers to fail to penetrate.
- **PROOF:** Engineering.SE thread '150W laser cutting various materials' detailing aluminium process-gas and power failure modes on CO2 laser systems (question 60024). ([source](https://engineering.stackexchange.com/questions/60024/150w-laser-cutting-various-materials))

### `METAL-046` — cnc_workholding_projectile_hazard (`PRIMARY`)
- **DON'T:** NEVER machine a compact steel workpiece under marginal clamping force or leave bystanders unshielded within 20 feet of an open setup.
- **WHEN:** When milling or machining small, dense metal stock (such as a 1x1x3 inch steel block) in an unenclosed machine tool setup.
- **WHY:** Insufficient clamping force lets cutting loads break the part free and accelerate the rigid steel mass across the shop at baseball-pitch velocity, creating a lethal head-height projectile hazard 20+ feet away unlike a local circular-saw blade.
- **PROOF:** HN practitioner eyewitness report (jjk166): an operator failed to clamp a ~1x1x3 steel block with sufficient force, launching it across the machine shop at baseball-pitch speed and missing jjk166's head by ~6 inches. ([source](https://news.ycombinator.com/item?id=27645605))

### `METAL-047` — hydrogen_embrittlement_hydride_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT rely on ex-situ post-charging diffraction or assume stainless steel is immune to hydride formation when diagnosing hydrogen embrittlement.
- **WHEN:** When characterizing hydrogen-induced degradation in stainless steel subjected to electrochemical hydrogen charging.
- **WHY:** Elevated hydrogen chemical potential during electrochemical charging combined with low defect formation energy of hydrogen interstitials induces phase instability and forms metastable hydrides that decompose outside the charging environment; ex-situ analysis misses these transient phases and misidentifies the embrittlement causation.
- **PROOF:** In-situ real-time diffraction in "Exploring Hydride Formation in Stainless Steel Revisits Theory of Hydrogen Embrittlement" revealed metastable hydrides forming in stainless steel despite its conventional classification as non-hydride-forming. ([source](http://arxiv.org/abs/2209.09516v1))

### `METAL-048` — welding_residual_stress_fatigue (`PRIMARY`)
- **DON'T:** NEVER calculate mode I fatigue crack propagation life of flawed welded joints carrying tensile residual stresses using low cyclic stress ratio (R = 0.1) base-metal curves.
- **WHEN:** When assessing remaining fatigue life of welded structures containing tensile residual stresses under low external R-ratio cyclic loading.
- **WHY:** Tensile welding residual stress introduces a positive residual stress intensity factor Kres that continuously elevates the local crack-tip stress ratio Rlocal and eliminates crack closure, accelerating mode I crack growth under external R = 0.1 loading to match residual-stress-free material solicited at high stress ratio (R = 0.7), making R > 0.5 curves necessary per BS7910.
- **PROOF:** CT-RES specimen contour-method and weight-function testing in "A new experimental method to study the influence of welding residual stresses on fatigue crack propagation" showed R = 0.1 welded specimens matched R = 0.7 as-machined crack growth rates. ([source](http://arxiv.org/abs/1709.06942v1))

### `METAL-049` — stainless_steel_galling_wear (`PRIMARY`)
- **DON'T:** DO NOT mate unoxidised 316L stainless steel in unlubricated sliding contact even at low normal stresses around 4.2 MPa assuming mild wear.
- **WHEN:** When operating unlubricated 316L stainless steel sliding interfaces or valve seats under ambient conditions at normal stresses >= 4.2 MPa.
- **WHY:** Bare unoxidised 316L forms strong adhesive junctions that grow via wedge growth and flow into sheared multilayered prows while inducing strain-induced martensite in a nanocrystalline tribologically affected zone (TAZ); without an oxide film to lower adhesion, ASTM G196 tests at 4.2 MPa suffer 14% galled area and 780 um Rt depth versus 1.2% and 26 um on PWR-water pre-oxidised 316L.
- **PROOF:** ASTM G196 galling comparison in "The Interaction of Galling and Oxidation in 316L Stainless Steel" measured 14% galled area and Rt = 780 um on unoxidised 316L vs. 1.2% and Rt = 26 um after 850 h PWR-water oxidation at 4.2 MPa. ([source](http://arxiv.org/abs/1912.05488v1))

### `METAL-050` — austenitic_steel_hydrogen_embrittlement (`PRIMARY`)
- **DON'T:** NEVER place cast-and-annealed 304L stainless steel into hydrogen service without thermomechanical homogenization treatment to eliminate delta-ferrite chemical gradients.
- **WHEN:** When fabricating or selecting 304L (18 wt.% Cr, 8-10 wt.% Ni) austenitic stainless steel components for hydrogen-bearing environments.
- **WHY:** Cast-and-annealed 304L retains delta ferrite surrounded by chemically inhomogeneous gamma matrix (~2 wt.% higher Cr and ~2 wt.% lower Ni near delta), which destabilizes austenite under plastic strain into alpha' martensite and concentrates hydrogen at gamma-alpha' interfaces, causing severe ductility loss compared to homogenized CA-TMT or fully austenitic LPBF 304L.
- **PROOF:** Electrochemical hydrogen pre-charging tensile tests in "Comparative study of hydrogen embrittlement resistance between additively and conventionally manufactured austenitic stainless steels" showed severe ductility loss in CA 304L driven by delta-ferrite-linked alpha' martensite. ([source](http://arxiv.org/abs/2004.00085v1))

### `METAL-051` — additive_manufacturing_316l_anisotropy (`PRIMARY`)
- **DON'T:** DO NOT assume annealing, hot isostatic pressing (HIP), or cold working restores conventional 316L ambient ductility or isotropy in LPBF-printed 316L stainless steel.
- **WHEN:** When qualifying laser powder-bed fusion (LPBF) 316L parts for ambient-temperature structural loading across X and Z build orientations.
- **WHY:** All four LPBF post-processing conditions (as-built, annealed, HIP, and HIP plus 30% cold work) exhibit notably lower uncharged ambient ductility than conventionally manufactured 316L and preserve build-direction anisotropy—higher yield strength along X versus higher ductility along Z—invalidating isotropic conventional handbook values.
- **PROOF:** Uniaxial tensile characterization in "Hydrogen embrittlement susceptibility of additively manufactured 316L stainless steel: influence of post-processing, printing direction, temperature and pre-straining" across AB, ANN, HIP, and HIP+30% CW conditions. ([source](http://arxiv.org/abs/2404.01573v1))

### `METAL-052` — cryogenic_hydrogen_embrittlement_316l (`PRIMARY`)
- **DON'T:** DO NOT use room-temperature hydrogen-charged tensile parity to predict cryogenic (-50 C) embrittlement resistance between conventional and HIP LPBF 316L.
- **WHEN:** When selecting 316L stainless steel processing routes for sub-zero (-50 C) hydrogen-exposed pressure or structural components.
- **WHY:** While hydrogen-charged AM and conventionally manufactured (CM) 316L show similar ductility at ambient temperature, cooling to -50 C triggers far higher strain-induced martensite formation in CM 316L; HIP AM 316L resists martensitic transformation and retains nearly double the ductility of CM 316L, and even 30% cold-worked AM 316L matches CM ductility at 2x yield strength.
- **PROOF:** Low-temperature (-50 C) hydrogen-charged tensile and Feritscope measurements in "Hydrogen embrittlement susceptibility of additively manufactured 316L stainless steel: influence of post-processing, printing direction, temperature and pre-straining". ([source](http://arxiv.org/abs/2404.01573v1))

### `METAL-053` — cnc_chatter_transfer_learning (`PRIMARY`)
- **DON'T:** DO NOT transfer supervised chatter classifiers built on FFT, PSD, ACF, WPT, or EEMD features across turning and milling configurations without expert re-tagging.
- **WHEN:** When deploying automated ML chatter detection across different workpiece-machine-tool combinations or switching between turning and milling.
- **WHY:** Time-frequency chatter features depend strongly on machine-specific cutting configurations and lack universality across machining processes; unlike Topological Data Analysis (TDA) or Discrete Time Warping (DTW), transferring time-frequency pipelines fails without manual pre-processing and expert-labeled retraining data for each new setup.
- **PROOF:** Cross-process turning and milling transfer benchmarks in "Transfer Learning for Autonomous Chatter Detection in Machining" comparing FFT/PSD/ACF/WPT/EEMD against TDA and DTW. ([source](http://arxiv.org/abs/2204.05400v1))

### `METAL-054` — sem_embrittlement_ml_validation (`PRIMARY`)
- **DON'T:** NEVER validate SEM micrograph classifiers for hydrogen embrittlement using random image-level splits when multiple micrographs come from the same specimen region.
- **WHEN:** When training and evaluating machine learning models (CNNs or texture classifiers) to detect hydrogen-charged vs. as-received steels from SEM micrographs.
- **WHY:** Splitting images from the same spatial region across train and test sets leaks shared local morphology and imaging artifacts, inflating accuracy; under leakage-safe Leave-One-Region-Out (LORO) evaluation on small cohorts (14 regions, 31 images), simple LBP+SVM (0.79 balanced accuracy, p = 0.008) outperforms deep CNNs and self-supervised embeddings.
- **PROOF:** Leave-One-Region-Out cross-validation and 500-sample group permutation testing in "Leakage-Safe Machine Learning for Hydrogen Embrittlement Detection in 316L Stainless Steel: A Region-Held-Out Evaluation of Texture and Deep Features in SEM Micrographs". ([source](http://arxiv.org/abs/2609.28567v1))

### `METAL-055` — turning_chatter_stochastic_dynamics (`PRIMARY`)
- **DON'T:** DO NOT rely on fixed signal-threshold rules or standard ML chatter classifiers calibrated on deterministic turning models when cutting coefficients fluctuate stochastically.
- **WHEN:** When monitoring turning operations governed by nonlinear delay differential dynamics with uncertain or stochastic cutting coefficients.
- **WHY:** Machining chatter obeys nonlinear delay differential equations where stochastic variations in the cutting coefficient shift waveform amplitudes and disrupt threshold metrics; typical ML features fail to transfer from deterministic stability diagrams to stochastic cutting unless invariant attractor geometry is extracted via Takens embedding and Topological Data Analysis persistence diagrams.
- **PROOF:** Deterministic-to-stochastic turning chatter classification tests (97% deterministic baseline) in "Chatter Classification in Turning Using Machine Learning and Topological Data Analysis". ([source](http://arxiv.org/abs/1804.02261v1))

### `METAL-056` — aluminum_fatigue_crack_fluctuations (`PRIMARY`)
- **DON'T:** DO NOT model short-timescale fatigue crack growth fluctuations in ductile polycrystalline alloys like 7075-T6 aluminum as memoryless uncorrelated noise.
- **WHEN:** When predicting short-timescale crack-advance increment statistics in 7075-T6 aluminum or polycrystalline alloys for structural damage prognosis.
- **WHY:** Karhunen-Loeve decomposition of 7075-T6 fatigue data shows that microstructural heterogeneity induces strong temporal correlations in crack growth fluctuations over short timescales before decorrelating at larger scales; assuming white-noise independence across all scales misrepresents intermittent crack bursts.
- **PROOF:** Karhunen-Loeve decomposition of 7075-T6 aluminum fatigue test data in "Correlation regimes in fluctuations of fatigue crack growth". ([source](http://arxiv.org/abs/cond-mat/0504530v1))

### `METAL-057` — fractography_striation_crack_rate (`PRIMARY`)
- **DON'T:** NEVER back-calculate macroscopic fatigue crack growth rates in aluminum alloys solely from average post-mortem SEM striation spacing.
- **WHEN:** When performing post-mortem SEM fractography to reconstruct crack propagation velocity in crystalline alloys such as Al 5005.
- **WHY:** Fatigue crack propagation in Al 5005 proceeds via intermittent, avalanche-like jumps whose step sizes follow fat-tailed distributions; while striation spacing distributions can match jump-size statistics, average striation spacing fails to correlate with macroscopic crack growth rate, causing erroneous failure-rate reconstructions.
- **PROOF:** Macroscale crack-tip tracking paired with post-mortem SEM striation measurements in Al 5005 in "Striation lines in intermittent fatigue crack growth in an Al alloy". ([source](http://arxiv.org/abs/2305.07460v1))

### `METAL-058` — cnc_finish_machining_sle (`PRIMARY`)
- **DON'T:** DO NOT select CNC finish-machining spindle speeds and depths of cut using Stability Lobe Diagrams (SLD) alone without evaluating Surface Location Error (SLE).
- **WHEN:** When programming finish-milling or cutting parameters inside chatter-free SLD pockets where tight dimensional tolerance and surface finish are required.
- **WHY:** Eliminating regenerative chatter via SLD stability boundaries does not eliminate forced vibration in the angle-varying delay differential machining system; forced vibrations inside stable SLD zones still generate significant Surface Location Error (SLE) and surface roughness, causing dimensional out-of-tolerance parts.
- **PROOF:** Angle-varying DDE semi-discretization and lifting analysis in "Unified and Efficient Analysis of Machining Chatter and Surface Location Error". ([source](http://arxiv.org/abs/2601.03819v1))

### `METAL-059` — hydrogen_fatigue_trapping_kinetics (`PRIMARY`)
- **DON'T:** DO NOT extrapolate hydrogen-assisted fatigue crack growth rates across cyclic loading frequencies or treat non-fracture carbide traps as embrittlement accelerators.
- **WHEN:** When designing hydrogen-resistant alloys or interpreting fatigue crack growth tests under stress-assisted multi-trap hydrogen diffusion.
- **WHY:** Fatigue crack growth under hydrogen is governed by the dimensionless ratio of loading frequency to effective hydrogen diffusivity rather than total hydrogen content alone; additionally, increasing the density of benign carbide traps not participating in the fracture process sequesters hydrogen away from the cohesive zone and reduces crack growth rates.
- **PROOF:** Multi-trap stress-assisted diffusion and cohesive zone modeling in "Cohesive zone modelling of hydrogen assisted fatigue crack growth: the role of trapping". ([source](http://arxiv.org/abs/2204.07079v1))

### `METAL-060` — gamma_tial_thermal_fatigue_threshold (`PRIMARY`)
- **DON'T:** DO NOT assume higher fatigue crack growth rates at 750 C in gamma-TiAl 4522XD imply a lower Delta K_th threshold or linear interpolation under thermal cycling.
- **WHEN:** When modeling flight-cycle fatigue crack growth of cast and HIP'ed gamma-TiAl 4522XD turbine blades cycling between 400 C and 750 C.
- **WHY:** Although gamma-TiAl 4522XD propagates cracks faster at 750 C than at 400 C once growing, its threshold Delta K_th is paradoxically higher at 750 C; furthermore, thermal excursions between 400 C and 750 C induce crack growth retardation during both heating and cooling, invalidating monotonic isothermal damage summation.
- **PROOF:** Variable-temperature fatigue crack experiments on cast and HIP'ed gamma-TiAl 4522XD in "Fatigue cracking in gamma titanium aluminide". ([source](http://arxiv.org/abs/2007.04764v2))

### `METAL-061` — gamma_tial_microstructural_notch_transition (`PRIMARY`)
- **DON'T:** DO NOT apply macroscopic continuum notch-fatigue initiation laws to gamma-TiAl 4522XD defects <= 0.6 mm or assume constant trans-lamellar cracking across colony boundaries.
- **WHEN:** When evaluating small surface notches (<= 0.6 mm) or rising crack-tip plastic zones in cast and HIP'ed gamma-TiAl 4522XD components.
- **WHY:** At notch lengths <= 0.6 mm, failure shifts from notch-root dominance to intrinsic microstructural initiation sites at stresses near the bulk failure stress, and once the crack-tip plastic zone exceeds the lamellar colony size, fracture transitions from trans-lamellar to mixed trans-, inter-, and intra-lamellar cracking.
- **PROOF:** Notch-size and fractographic plastic-zone transitions observed in cast and HIP'ed gamma-TiAl 4522XD in "Fatigue cracking in gamma titanium aluminide". ([source](http://arxiv.org/abs/2007.04764v2))

### `METAL-062` — hydrogen_embrittlement_grain_boundaries (`PRIMARY`)
- **DON'T:** NEVER evaluate load-bearing polycrystalline alpha-iron components for hydrogen-embrittlement resistance using static grain-boundary cohesion alone without accounting for dislocation-grain-boundary reactions.
- **WHEN:** Polycrystalline alpha-iron components operating under load-bearing conditions in hydrogen-containing environments where lattice dislocations interact with hydrogen-segregated grain boundaries.
- **WHY:** Dislocation impingement and emission on a grain boundary locally transform it into an activated, more disordered atomistic structure and introduce a local stress concentration; when hydrogen atoms are segregated to that boundary, this activation greatly facilitates grain-boundary decohesion and leads to premature fracture.
- **PROOF:** Hydrogen embrittlement controlled by reaction of dislocation with grain boundary in alpha-iron (arXiv 2018-03-01, atomistic modeling of alpha-iron grain boundaries across varying hydrogen concentrations). ([source](http://arxiv.org/abs/1803.00287v2))

### `METAL-063` — stainless_galling_surface_state (`PRIMARY`)
- **DON'T:** DO NOT run freshly machined, unoxidised 316L stainless steel in unlubricated sliding contact even at 4.2 MPa normal stress expecting low adhesive wear.
- **WHEN:** 316L stainless steel mating surfaces under ambient sliding contact (ASTM G196 regime) without a pre-formed passive or PWR oxide layer.
- **WHY:** Without an oxide barrier to reduce surface adhesion, 316L undergoes severe wedge growth and flow, folding multilayered prows ahead of the adhesive junction and tearing deep troughs via successive shear failure—yielding 14% galled area and 780 um Rt roughness at 4.2 MPa instead of 1.2% and 26 um when oxidised.
- **PROOF:** "The Interaction of Galling and Oxidation in 316L Stainless Steel" (ASTM G196 testing of unoxidised vs. 850 h PWR-oxidised 316L at 4.2 MPa: 14% galled area and Rt = 780 um unoxidised vs. 1.2% and Rt = 26 um oxidised). ([source](http://arxiv.org/abs/1912.05488v1))

### `METAL-064` — stainless_galling_subsurface_damage (`PRIMARY`)
- **DON'T:** DO NOT assume sliding-induced galling damage on 316L stainless steel stays shallow or preserves a ductile austenitic subsurface microstructure.
- **WHEN:** 316L stainless steel components undergoing wedge-flow galling under normal stresses from 4.2 MPa upward in either unoxidised or oxidised states.
- **WHY:** Wedge-flow galling imposes intense subsurface shear directly beneath the contact interface, generating a heavily sheared nanocrystalline tribologically affected zone (TAZ) in which austenite transforms into brittle strain-induced martensite alongside successive trough shear failure.
- **PROOF:** "The Interaction of Galling and Oxidation in 316L Stainless Steel" (characterization of ASTM G196 316L galling scars showing a nanocrystalline tribologically affected zone with strain-induced martensite beneath sheared multilayered prows). ([source](http://arxiv.org/abs/1912.05488v1))

### `METAL-065` — dissimilar_metal_weld_pwht (`PRIMARY`)
- **DON'T:** DO NOT apply post-weld heat treatment (PWHT) to a 2.25Cr-1Mo / Alloy 82 dissimilar metal weld assuming fusion-boundary chemistry and hardness remain unchanged.
- **WHEN:** Narrow-gap gas tungsten arc welds (NG-GTAW) joining 2.25Cr-1Mo low-alloy steel pipes to stainless steel using nickel-based Alloy 82 filler during thermal PWHT.
- **WHY:** Differences in matrix phase and alloy chemistry between 2.25Cr-1Mo steel and Alloy 82 create a large chemical potential gradient for carbon; because carbon is mobile at PWHT temperatures, it migrates across the fusion boundary and drives steep gradients in composition, hardness, and microstructure at the fusion line.
- **PROOF:** "Microstructural evolution of a low-alloy steel / nickel superalloy dissimilar metal weld during post-weld heat treatment" (NG-GTAW 2.25Cr-1Mo to Alloy 82 fusion-line composition, hardness, and microstructure gradient measurements as-welded vs. post-PWHT). ([source](http://arxiv.org/abs/1911.12223v1))

### `METAL-066` — austenitic_weld_tgciscc (`PRIMARY`)
- **DON'T:** DO NOT rely on grain boundary character engineering (controlling GB type) to prevent or arrest transgranular chloride-induced stress corrosion cracking in arc-welded 304L.
- **WHEN:** Arc-welded 304L austenitic stainless steel exposed to chloride-induced stress corrosion cracking environments under sustained mechanical stress.
- **WHY:** Measurements across >300 grains show grain boundary type plays no significant role in TGCISCC behavior or susceptibility; cracks propagate both hard-to-soft (mechanically) and soft-to-hard, arresting at soft-to-hard boundaries only when mechanical stress, crystallographic orientation, and crack-tip corrosion are all insufficient.
- **PROOF:** "Crystallographic effects on transgranular chloride-induced stress corrosion crack propagation of arc welded austenitic stainless steel" (EBSD and FEA across >300 grains along TGCISCC crack paths in arc-welded 304L). ([source](http://arxiv.org/abs/2204.14238v1))

### `METAL-067` — cold_worked_stainless_sensitization (`PRIMARY`)
- **DON'T:** DO NOT extrapolate unstrained sensitization curves or assume degree of sensitization (DOS) varies monotonically with strain or temperature in AISI 304.
- **WHEN:** AISI 304 austenitic stainless steel subjected to uniaxial tensile pre-strain (forming, stretching, or cold work) before thermal sensitization exposure.
- **WHY:** Uniaxial tensile strain produces Deformation-Induced Martensite (DIM), which competes with conventional sensitization mechanisms and transforms into tempered martensite (alpha + Fe3C) at elevated temperatures—causing non-monotonous reversals between rapid sensitization and desensitization.
- **PROOF:** "Understanding the Effect of Uniaxial Tensile Strain on the Early Stages of Sensitization in AISI 304 Austenitic Stainless Steel" (DL-EPR, XRD, and SEM study revealing non-monotonous DOS variation via DIM transformation to alpha + Fe3C). ([source](http://arxiv.org/abs/1403.1754v1))

### `METAL-068` — dissimilar_alloy_ded_cracking (`PRIMARY`)
- **DON'T:** DO NOT directly fusion-weld or DED-grade SS316L stainless steel into Cu-bearing Monel400 without inserting a Ni-enriched intermediate transition layer.
- **WHEN:** Directed energy deposition (DED) or fusion joining of Fe-alloy SS316L directly to Cu-containing Monel400 alloys.
- **WHY:** Severe Cu microsegregation during solidification leaves an interdendritic Cu-rich liquid film at the end of solidification that cannot support thermal contraction stresses and causes hot cracking; grading Ni concentration (such as 55/45 wt% SS316L/Ni) eliminates this terminal cracking path.
- **PROOF:** "Circumventing cracking in grading 316L stainless steel to Monel400 through compositional modifications" (DED multi-layer SS316L-Ni-Monel400 trials and crack-free SS316L to 55/45 wt% SS316L/Ni to Monel400 FGM fabrication). ([source](http://arxiv.org/abs/2407.16050v1))

### `METAL-069` — fgm_solidification_cracking_modeling (`PRIMARY`)
- **DON'T:** DO NOT screen Fe-to-Cu functionally graded weld paths for hot cracking using equilibrium phase diagrams alone without Scheil-type microsegregation modeling.
- **WHEN:** Designing multi-alloy functionally graded material (FGM) transition paths between Fe-based steels and Cu-containing alloys for DED or fusion processing.
- **WHY:** Pure equilibrium models ignore non-equilibrium solute partitioning during rapid solidification, missing the interdendritic Cu-rich terminal liquid film responsible for hot cracking; a hybrid Scheil-equilibrium criterion is required to predict crack-free compositional paths.
- **PROOF:** "Circumventing cracking in grading 316L stainless steel to Monel400 through compositional modifications" (formulation and DED validation of a hybrid Scheil-equilibrium hot cracking criterion for the SS316L-Ni-Monel400 system). ([source](http://arxiv.org/abs/2407.16050v1))

### `METAL-070` — irradiated_stainless_iascc (`PRIMARY`)
- **DON'T:** DO NOT assess intergranular stress corrosion cracking risk in irradiated 304L solely from macroscopic stress without evaluating GB normal orientation and slip transmission.
- **WHEN:** Proton- or neutron-irradiated 304L austenitic stainless steel operating under tensile stress in Pressurized Water Reactor (PWR) environments.
- **WHY:** 3D microstructural reconstruction and crystal-plasticity simulations show IASCC initiates preferentially on grain boundaries whose normals align with the loading axis and that exhibit low Luster-Morris slip transmission parameters—where blocked slip across the boundary concentrates local intergranular stress to trigger cracking.
- **PROOF:** "A micromechanical analysis of intergranular stress corrosion cracking of an irradiated austenitic stainless steel" (3D serial-sectioning EBSD + FFT crystal plasticity on proton-irradiated 304L tested in PWR water). ([source](http://arxiv.org/abs/2012.10198v1))

### `METAL-071` — stainless_adhesive_wear_threshold (`PRIMARY`)
- **DON'T:** DO NOT design unlubricated 304L/316L stainless steel valve or sliding interfaces at 50 MPa compressive stress assuming adhesive galling requires near-yield contact loads.
- **WHEN:** Cobalt-free 304L and 316L stainless steel sliding components (such as PWR valve internals) operating under compressive loads around 50 MPa or higher.
- **WHY:** Exploiting the 2 wt% Mn difference between 304L and 316L reveals that intense interfacial shear stresses and adhesive metal transfer already activate during galling at compressive stresses as low as 50 MPa, initiating adhesive wear far below bulk yield thresholds.
- **PROOF:** "Adhesive Transfer operates during Galling" (2 wt% Mn compositional tracing across 304L vs. 316L galling couples demonstrating large shear stresses and adhesive transfer at 50 MPa compressive stress). ([source](http://arxiv.org/abs/2205.14231v2))

### `METAL-072` — explosion_welding_residual_stress (`PRIMARY`)
- **DON'T:** NEVER deploy explosion-welded Ti/stainless-steel or Nb/stainless-steel transition joints in 2 K cryogenic service as-welded without post-weld thermal tempering.
- **WHEN:** Bimetallic Ti+SS and Nb+SS transition elements fabricated by explosion welding for 2 K cryogenic and ultra-high-vacuum (4.6e-9 atm-cc/sec) operation.
- **WHY:** Even when explosion-welded joints pass helium leak checks at 4.6e-9 atm-cc/sec, neutron diffraction shows they retain ~1000 MPa of locked-in residual stress across the Ti, Nb, and stainless steel; thermal tempering is mandatory to relax these internal stresses so the joint becomes serviceable.
- **PROOF:** "Recent advances in Ti and Nb explosion welding with stainless steel for 2K operating (ILC Program)- To the proceedings of LCWS11" (neutron diffraction measurement of ~1000 MPa residual stress in leak-tight Ti+SS and Nb+SS explosion-welded joints). ([source](http://arxiv.org/abs/1201.3472v1))

### `METAL-073` — hydrogen_assisted_fracture_modeling (`PRIMARY`)
- **DON'T:** DO NOT model plastic deformation or void-driven fracture in hydrogen-exposed austenitic stainless steel using hydrogen-free critical resolved shear stress parameters.
- **WHEN:** Austenitic stainless steel crystals or grains undergoing plastic deformation in hydrogen-charging or hydrogen-induced stress corrosion cracking regimes.
- **WHY:** Hydrogen atoms interact directly with ensembles of moving dislocations via the Hydrogen Enhanced Localised Plasticity (HELP) mechanism, altering critical resolved shear stress and changing the mechanical properties of the material bounding embedded voids, thereby accelerating void growth prior to fracture.
- **PROOF:** "Modelling hydrogen induced stress corrosion cracking in austenitic stainless steel" (ABAQUS crystal-plasticity UMAT incorporating HELP hydrogen-dislocation interactions validated against void-growth experimental data). ([source](http://arxiv.org/abs/1910.07915v1))

### `METAL-074` — low_background_vessel_welding (`PRIMARY`)
- **DON'T:** DO NOT weld low-radiation-background stainless steel pressure vessels using standard commercial welding rods instead of screened low-60Co consumables.
- **WHEN:** Fabricating pressure vessels for deep-underground rare-event (dark matter or neutrinoless double-beta-decay) detectors requiring <= 1 mBq/kg 60Co activity.
- **WHY:** Standard stainless steel stock and commercial welding consumables contain anthropogenic 60Co radioactivity that overwhelms rare-event detector sensitivity; both the vessel plate (custom or nuclear-grade stainless steel) and matching welding rods must be custom-produced and verified at <= 1 mBq/kg 60Co.
- **PROOF:** "Low Background Stainless Steel for the Pressure Vessel in the PandaX-II Dark Matter Experiment" (PandaX-II pressure vessel fabrication using custom CISRI/TISCO low-background stainless steel and welding rods at <= 1 mBq/kg 60Co). ([source](http://arxiv.org/abs/1609.07515v1))

### `METAL-075` — laser_machining_nonthermal_melting (`PRIMARY`)
- **DON'T:** DO NOT model ultrafast laser machining of austenitic stainless steel using only lattice-heating melting criteria or ground-state interatomic potentials.
- **WHEN:** When irradiating austenitic stainless steel (Fe0.5875Cr0.25Mn0.09Ni0.07C0.0025) on sub-picosecond timescales near ~1.4 eV/atom (Te ~ 10,000 K).
- **WHY:** Extreme electronic excitation directly alters the interatomic potential, triggering nonthermal lattice collapse on sub-picosecond timescales before electron-phonon coupling transfers heat to the atomic lattice.
- **PROOF:** "Stainless steel in an electronically excited state" (arXiv:2504.19798v3): hybrid DFTB/transport-MC/Boltzmann modeling identifies nonthermal lattice collapse at Te ~ 10,000 K (~1.4 eV/atom) on sub-picosecond timescales without atomic heating. ([source](http://arxiv.org/abs/2504.19798v3))

### `METAL-076` — ultrafast_thermal_ablation_threshold (`PRIMARY`)
- **DON'T:** NEVER assume austenitic stainless steel remains solid below the ~1.4 eV/atom nonthermal collapse dose during picosecond-scale laser pulses.
- **WHEN:** When laser pulse durations reach picosecond timescales in austenitic stainless steel (Fe0.5875Cr0.25Mn0.09Ni0.07C0.0025) at absorbed doses around ~0.45 eV/atom.
- **WHY:** Electron-phonon coupling transfers energy from excited electrons to the lattice over picosecond timescales, inducing conventional thermal melting at ~0.45 eV/atom—less than one-third the dose required for sub-picosecond nonthermal melting.
- **PROOF:** "Stainless steel in an electronically excited state" (arXiv:2504.19798v3): thermal melting occurs at ~0.45 eV/atom via electron-phonon coupling on picosecond timescales, versus ~1.4 eV/atom for sub-picosecond nonthermal melting. ([source](http://arxiv.org/abs/2504.19798v3))

### `METAL-077` — excited_electron_thermophysical_properties (`PRIMARY`)
- **DON'T:** DO NOT use equilibrium or room-temperature constants for electronic heat capacity, thermal conductivity, and electron-phonon coupling in laser-machining simulations of stainless steel.
- **WHEN:** When simulating intense electronic excitation in austenitic stainless steel where electronic temperature Te rises up to ~25,000 K.
- **WHY:** Electronic heat capacity, thermal conductivity, and electron-phonon coupling vary strongly with electronic temperature up to Te ~ 25,000 K; holding them constant corrupts energy partitioning between electrons and lattice and mispredicts melting onset.
- **PROOF:** "Stainless steel in an electronically excited state" (arXiv:2504.19798v3): quantitative mapping up to Te ~ 25,000 K demonstrates strong electron-temperature dependence in electronic heat capacity, thermal conductivity, and electron-phonon coupling. ([source](http://arxiv.org/abs/2504.19798v3))

### `METAL-078` — sliding_contact_martensite_pathway (`PRIMARY`)
- **DON'T:** NEVER assume hydrostatic compression ahead of a sliding asperity directly promotes alpha'-martensite formation in 316H austenitic stainless steel.
- **WHEN:** Under localized sliding frictional contact on 316H stainless steel where compressive hydrostatic stress develops ahead of the moving asperity.
- **WHY:** Hydrostatic compression ahead of the contact suppresses alpha'-martensite nucleation and favors the gamma -> epsilon transformation; alpha' only forms after lateral sliding relieves hydrostatic constraint and introduces shear strain to drive epsilon -> alpha'.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): in-situ synchrotron X-ray nanodiffraction and FEM show hydrostatic compression retains epsilon-martensite while lateral sliding drives sequential gamma -> epsilon -> alpha'. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-079` — unconstrained_pileup_direct_alpha_prime (`PRIMARY`)
- **DON'T:** DO NOT extrapolate subsurface epsilon-martensite phase retention to raised pile-up material along a sliding wear track in 316H stainless steel.
- **WHEN:** During sliding wear or scratching of 316H austenitic stainless steel where displaced material piles up unconstrained above the free surface.
- **WHY:** Unlike constrained subsurface zones that retain epsilon-martensite under persistent hydrostatic pressure, unconstrained pile-up above the surface lacks compressive confinement and transforms directly from gamma-austenite to alpha'-martensite.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): spatially resolved nanodiffraction maps confirm epsilon-martensite is retained under hydrostatic constraint whereas unconstrained pile-up transforms directly to alpha'. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-080` — tribolayer_matrix_dislocation_hardening (`PRIMARY`)
- **DON'T:** DO NOT treat alpha'-martensite formation inside a 316H stainless steel tribolayer as mechanically decoupled from the surrounding austenite matrix.
- **WHEN:** When sliding contact or machining-induced shear drives alpha'-martensite formation in 316H austenitic stainless steel tribolayers.
- **WHY:** Forming alpha'-martensite requires plastic accommodation in the adjacent gamma-austenite, generating elevated dislocation density around alpha' zones and altering local work-hardening and surface mechanical properties relative to the bulk.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): synchrotron nanodiffractometry reveals elevated dislocation density in gamma-austenite immediately adjacent to alpha'-martensite. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-081` — galling_hardfacing_alloy_selection (`PRIMARY`)
- **DON'T:** NEVER substitute iron-based austenitic alloys for epsilon-martensite-forming cobalt-based hardfacing alloys in severe galling-critical sliding contacts.
- **WHEN:** When selecting hardfacing or wear-resistant surface alloys for high-load sliding contacts susceptible to adhesive galling.
- **WHY:** Iron-based austenitic tribolayers undergo sequential gamma -> epsilon -> alpha' or direct alpha' transformation accompanied by plastic dislocation accommodation in adjacent austenite, forfeiting the superior galling resistance provided by stable epsilon-martensite-forming cobalt alloys.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): competing gamma -> epsilon -> alpha' pathway and matrix plasticity in Fe-based alloys contrast with superior galling resistance of epsilon-forming Co-based hardfacing alloys. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-082` — tribolayer_static_macroscale_characterization (`PRIMARY`)
- **DON'T:** DO NOT rely solely on static post-mortem measurements of macroscale multi-asperity contacts to identify martensitic transformation pathways in austenitic steel tribolayers.
- **WHEN:** When diagnosing frictional tribolayer phase evolution and galling mechanisms in austenitic stainless steels such as 316H.
- **WHY:** Macroscale multi-asperity static inspections average over heterogeneous hydrostatic-compression, lateral-shear, and unconstrained pile-up zones, obscuring transient single-asperity states and the sequential gamma -> epsilon -> alpha' transition.
- **PROOF:** "Spatially resolved in-situ characterisation of competing martensitic transformation pathways during nanoscratch in 316H Stainless Steel" (arXiv:2607.19239v1): transient phase states are shown to be inaccessible to static macroscale multi-asperity measurements, requiring in-situ synchrotron X-ray nanodiffraction. ([source](http://arxiv.org/abs/2607.19239v1))

### `METAL-083` — low_cr_steel_magnetic_thermodynamics (`PRIMARY`)
- **DON'T:** NEVER omit spin-magnetic contributions when computing mixing energies and chemical potentials for low-Cr Fe-Cr stainless steel alloys.
- **WHEN:** When modeling chemical balance, microstructure tuning, or corrosion protection in low-Cr Fe-Cr steels alloyed with Al, Ti, V, Mn, Co, Ni, or Mo.
- **WHY:** In low-Cr Fe-Cr alloys, the solute atom's magnetic moment combined with induced magnetic-moment changes in surrounding host atoms forms the primary physical framework governing mixing energy and chemical potentials; non-magnetic approximations mispredict alloying stability.
- **PROOF:** "Magnetic origin of chemical balance in alloyed Fe-Cr stainless steels: first-principles and Ising model study" (arXiv:1201.4336v1): ab initio EMTO and Ising spin modeling show solute and induced host magnetic moments dominate mixing energy and chemical potentials in low-Cr Fe-Cr alloys with Al, Ti, V, Mn, Co, Ni, and Mo. ([source](http://arxiv.org/abs/1201.4336v1))

### `METAL-084` — low_cr_steel_isolated_solute_spin (`PRIMARY`)
- **DON'T:** DO NOT evaluate alloying driving forces in low-Cr Fe-Cr stainless steels from isolated solute magnetic moments while ignoring induced host-atom moment perturbations.
- **WHEN:** When tuning solute additions (Al, Ti, V, Mn, Co, Ni, Mo) in low-Cr Fe-Cr matrices for phase stability or corrosion-resistance modeling.
- **WHY:** Chemical potentials and mixing energies depend on the coupled spin framework formed by both the solute moment and the magnetic-moment perturbations it induces in neighboring Fe-Cr host atoms; holding host moments fixed omits a dominant energetic term.
- **PROOF:** "Magnetic origin of chemical balance in alloyed Fe-Cr stainless steels: first-principles and Ising model study" (arXiv:1201.4336v1): EMTO + Ising calculations establish that solute moments combined with induced host-atom moment changes determine the chemical balance. ([source](http://arxiv.org/abs/1201.4336v1))

### `METAL-088` — tig_weld_tungsten_stickout (`PRIMARY`)
- **DON'T:** DO NOT use standard short tungsten stickout when TIG plug-welding inside a recessed or chamfered bore where the cup blocks deep root access.
- **WHEN:** TIG welding the root of a deep chamfered hole or tight internal repair pocket using a small torch cup.
- **WHY:** If the tungsten does not protrude far enough to reach the bottom root before the ceramic cup hits the top rim, the arc jumps prematurely to the upper sidewalls and fails to fuse the base of the repair.
- **PROOF:** Jonathan Lewis (Superior Welding) on WW155: even with a small aluminum cup left on the torch, he had to extend the tungsten stickout long enough to reach down into the bottom of the chamfered hole to establish the root weld. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-090` — tig_weld_repair_machining_allowance (`PRIMARY`)
- **DON'T:** NEVER leave a TIG weld repair flush with or slightly below the finished datum plane when handing the part back to a CNC machinist for decking.
- **WHEN:** Completing a weld build-up on a machined feature that will subsequently be faced, decked, or contoured on a mill.
- **WHY:** Any low spot or under-fill discovered after CNC setup and facing wastes hours of machine time and forces the part back to the welder for another heat cycle, risking further distortion and schedule loss.
- **PROOF:** Jonathan Lewis (Superior Welding) on WW155: upon spotting a questionable low corner before decking, he added extra filler above flush, noting the worst mistake is making a machinist spend 1–2 hours setting up and decking only to discover a low spot requiring re-welding. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-091` — tig_weld_repair_excess_buildup (`PRIMARY`)
- **DON'T:** DO NOT pile excessive, bulbous weld buildup far above the repair zone when restoring a machined edge or hole.
- **WHEN:** TIG building up a scrapped hole or chipped edge on a part scheduled for post-weld CNC milling.
- **WHY:** Excessive weld crown forces extra roughing passes and tool wear on the CNC mill, eating up machining margin and increasing heat input into the parent part unnecessarily.
- **PROOF:** Jonathan Lewis (Superior Welding) on WW155: while ensuring the repair stayed proudly above flush, he emphasized building up just enough material without gross excess so the machinist does not waste time removing unnecessary weld crown. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-093` — cnc_weld_repair_hole_remachining (`PRIMARY`)
- **DON'T:** DO NOT plunge a high-speed steel (HSS) twist drill directly into a TIG weld-repaired bore when you can helical-interpolate it with a carbide endmill.
- **WHEN:** Re-machining a hole through ER70S-6 / 70 ksi TIG weld repair metal and its heat-affected zone prior to tapping.
- **WHY:** Localized hard spots, heat-affected zones, or slight inclusions in weld metal subject an HSS drill lip to sudden asymmetric loads and high thrust, easily chipping edges or snapping the drill in the bore.
- **PROOF:** NYC CNC and Jonathan Lewis on WW155: NYC CNC chose to helically interpolate the repaired hole back out with an endmill rather than risk an HSS drill hitting hard spots in the 70,000 PSI weld metal, which Jonathan confirmed is the safest practice. ([source](https://www.youtube.com/watch?v=hBdfR4fmtpc))

### `METAL-096` — mig_open_corner_wire_selection (`PRIMARY`)
- **DON'T:** DO NOT use overly thick MIG wire on 1/4-inch open-corner short-arc joints when aiming for clean, TIG-like stacked-dime ripples; run 0.030" ER70S-6 wire around 18–18.5 V and 200 IPM.
- **WHEN:** Setting up short-arc MIG on a 1/4-inch open-corner joint where controlled bead profile and minimal excess heat are required.
- **WHY:** Thick wire requires higher heat input to wet out and deposits excessive metal per short-circuit cycle, overheating the open corner edges and producing bulky, over-crowned beads instead of tight ripples.
- **PROOF:** Overkill Racing and Chassis / HourGlassIngenuity: Brad noted that using overly thick wire is one of the biggest misconceptions in open-corner MIG; their crew drops to 0.030" Lincoln L-56 ER70S-6 wire at ~18–18.5 V and 200 IPM to get crisp dimes. ([source](https://www.youtube.com/watch?v=VCaG5N39mU0))

### `METAL-098` — mig_open_corner_torch_manipulation (`PRIMARY`)
- **DON'T:** NEVER weld continuously straight onto the top of the molten puddle in an open-corner MIG pass without using a centered tick-tock step motion.
- **WHEN:** Manipulating the MIG gun along an open-corner joint in short-arc mode to achieve uniform stacked-dime tie-ins.
- **WHY:** Driving continuously over the top of the solidifying pool piles filler vertically into heavy, bulbous lumps instead of tying each successive ripple cleanly into the centered corner root.
- **PROOF:** Rodrigo ("Rod") at Overkill Racing and Chassis (HourGlassIngenuity): demonstrated connecting open-corner welds in a tick-tock pattern—stepping forward, downward, and slightly back up while keeping the wire centered—specifically so large unsightly lumps do not form on top of the weld. ([source](https://www.youtube.com/watch?v=VCaG5N39mU0))

### `METAL-102` — cnc_tts_set_screw_holders (`PRIMARY`)
- **DON'T:** DO NOT rely on the factory stock set screws in Tormach TTS set-screw holders; replace them with 1/4-28 or 3/8-24 upgraded set screws.
- **WHEN:** Setting up Tormach TTS set-screw tool holders for 1/4-inch or larger end mills in regular shop production.
- **WHY:** The stock set screws on Tormach TTS holders are prone to stripping their threads under normal clamping torque, compromising tool retention and risking cutter slippage or pullout mid-cut.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) specifically recommends replacing stock Tormach TTS set screws with McMaster 1/4-28 or 3/8-24 screws because the stock threads strip out. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-106` — cnc_micro_machining (`PRIMARY`)
- **DON'T:** DO NOT apply standard 1/8-inch-plus minimum inch-per-tooth rules to micro end mills under 1/8 in (especially under 0.050 in).
- **WHEN:** Programming micro-machining toolpaths with cutters smaller than 0.125 in or 0.050 in diameter.
- **WHY:** Micro tools have tiny core cross-sections and tight flute geometries where chip evacuation dominates and standard chip-load formulas overload and snap the cutter, requiring micro-specific tooling specs.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) notes that cutters below 1/8 in (especially <0.050 in) enter micro-machining where standard IPT rules are intentionally violated and Harvey Tool specs govern chip evacuation. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-109` — cnc_spindle_power_budgeting (`PRIMARY`)
- **DON'T:** DO NOT equate a CNC mill's motor nameplate horsepower rating with the horsepower actually available at the cutting tool.
- **WHEN:** Calculating maximum material removal rate (MRR / K-factor) for heavy cuts on belt-, pulley-, or gear-driven CNC mills.
- **WHY:** Mechanical transmission losses across gears, belts, and pulleys rob power before it reaches the spindle nose, so pushing cuts near nameplate horsepower stalls the spindle or slips the drive.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) distinguishes cutter horsepower (MRR / K-factor) from machine motor rating because of drivetrain losses in gears, belts, and pulleys. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-110` — cnc_material_hardness_k_factor (`PRIMARY`)
- **DON'T:** DO NOT look up material K-factors and machinability strictly by alloy name or trade brand without matching actual Brinell or Rockwell hardness.
- **WHEN:** Estimating cutting horsepower and speeds/feeds for steels or aluminum alloys such as 6061 or 8620 from reference tables.
- **WHY:** Machinability and required cutting horsepower swing dramatically with temper and hardness even within the same alloy designation, causing severe underestimates of spindle load and broken tools.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) demonstrates checking McMaster-Carr specs for 6061 aluminum Brinell hardness (or Rockwell B/C) rather than trusting alloy labels alone for K-factor math. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-111` — cnc_adaptive_hem_roughing (`PRIMARY`)
- **DON'T:** DO NOT default to legacy 50% radial stepover roughing on CNC mills when modern ~20% WOC / up to 200% DOC adaptive toolpaths are available.
- **WHEN:** Programming roughing toolpaths in aluminum or steel with multi-flute carbide end mills.
- **WHY:** Heavy 50% radial engagement packs thick chips that struggle to clear the gullet, spikes radial cutting forces and heat, and forfeits the tool-life and core-strength gains of deeper axial, thinner radial cuts.
- **PROOF:** NYC CNC (WW164 Speeds & Feeds Tutorial) calls 50% stepover 'old news' and prescribes ~20% WOC (0.05 in on a 1/4-in tool) with 100–200% DOC so thin chips evacuate cleanly through the gullet. ([source](https://www.youtube.com/watch?v=uw8uL2jjEBs))

### `METAL-121` — tig_welding_defect_inspection (`PRIMARY`)
- **DON'T:** DO NOT dismiss minor TIG undercut as harmless just because TIG beads lack the gross porosity of bad stick welds.
- **WHEN:** Inspecting finished TIG welds on structural joints or alloys other than mild steel where defects appear minute.
- **WHY:** Because TIG deposits smaller welds, undercut looks minor and gets ignored, yet it still thins the base material and leaves a sharp stress-riser notch where cracks propagate.
- **PROOF:** Making mistakes with Greg ('Beginners guide to tig welding defects (part 1)') contrasts atrocious scrap stick welds with subtle TIG undercut that welders overlook despite base-metal thinning and crack-initiation risk. ([source](https://www.youtube.com/watch?v=yXLmPTtwFzE))

### `METAL-133` — mig_welding_material_prep (`PRIMARY`)
- **DON'T:** DO NOT strike a MIG arc over uncleaned mill scale and surface grime before dialing in your baseline settings.
- **WHEN:** Setting up mild steel plates to establish baseline voltage, wire speed, and gas flow on a MIG welder.
- **WHY:** Welding over mill scale and surface debris destabilizes the arc and contaminates the puddle, making it impossible to tell whether popping or erratic feeding stems from dirty base metal or wrong voltage and wire speed.
- **PROOF:** Weld.com ('How NOT TO Weld: Most Common MIG Welding Mistakes', part 4) advises knocking scale and surface crud off before establishing a machine baseline, while noting you do not need to waste time buffing to a mirror polish. ([source](https://www.youtube.com/watch?v=Xod-ByrxHg4))

### `METAL-136` — open_root_tack_fitup (`PRIMARY`)
- **DON'T:** DO NOT tack the second end of an open-root plate assembly without re-measuring and tapping the gap back to spec with spacer wire.
- **WHEN:** Fitting up open-root groove plates using a bent 3/32-inch TIG filler rod as a spacing gauge.
- **WHY:** Tacking one end of the joint first causes thermal distortion that shifts the gap on the opposite end out of tolerance; tacking the second end without tapping it back and re-verifying with the TIG wire locks in an off-spec root opening.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 1) uses a bent 3/32-inch TIG rod spacer, tacks the right side first, then explicitly taps the plates back together and re-verifies the gap with the TIG wire before tacking the other side. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-137` — open_root_restart_tie_in (`PRIMARY`)
- **DON'T:** DO NOT restart an open-root weld pass directly over an unfeathered tack weld or uncleaned termination.
- **WHEN:** Tying an open-root pass into an existing tack weld or restarting mid-joint in a groove weld.
- **WHY:** Without feathering the tack down to a thin edge and cleaning out the joint, the incoming arc cannot burn smoothly through the thick tack mass to reach the backside of the plate, creating incomplete penetration at the tie-in.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 1) states that on an open-root restart you should feather the tack back out and clean the joint to burn back into the backside, intentionally skipping it to demonstrate a defect. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-138` — groove_weld_fill_pass_height (`PRIMARY`)
- **DON'T:** DO NOT bring a groove weld fill pass flush with or proud of the base plate surface before running the final cap.
- **WHEN:** Running the final fill pass on 3/8-inch structural plate governed by a 1/8-inch maximum cap reinforcement limit.
- **WHY:** Capping on top of a flush or slightly proud fill pass leaves zero height margin for the cover bead, almost guaranteeing the finished weld reinforcement will exceed 1/8 inch (reaching 5/32 to 3/16 inch) unless the fill sits 1/16 inch below the plate surface.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 2) caps over a fill pass flush/slightly proud of the plate and hits 5/32–3/16 inch reinforcement, explaining they keep fill passes 1/16 inch below the plate surface to stay safely under the 1/8-inch cap limit. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-140` — structural_groove_runoff_tabs (`PRIMARY`)
- **DON'T:** DO NOT weld a structural groove cap all the way to an unsupported plate edge without runoff tabs when full termination profile is required.
- **WHEN:** Completing vertical cap passes approaching the top edge of a beveled test plate.
- **WHY:** Without runoff tabs extending past the joint termination to physically support the molten puddle, gravity pulls the weld metal backward at the top edge, producing underfill and rollback right before the plate ends.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 2) points out the missing runoff tab at the top of their vertical test plate and warns that without support there, weld metal rolls back and leaves underfill near the top edge. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-141` — aws_d11_weld_reinforcement (`PRIMARY`)
- **DON'T:** DO NOT allow weld reinforcement to exceed 1/8 inch on either the root side or the cap side of 3/8-inch structural plate.
- **WHEN:** Inspecting or capping 3/8-inch structural groove welds under AWS D1.1 acceptance criteria.
- **WHY:** While thicker plates (1 inch and above) allow different tolerances, 3/8-inch D1.1 structural work caps both root and surface reinforcement at 1/8 inch; reaching 5/32 to 3/16 inch creates excessive reinforcement that fails code inspection.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 2) measures 5/32 to 3/16 inch reinforcement on their 3/8-inch plate cap and states that for AWS D1.1 structural 3/8-inch plate, both root and cap reinforcement must stay under 1/8 inch. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-143` — smaw_travel_speed_spatter (`PRIMARY`)
- **DON'T:** DO NOT drag a stick electrode at an excessively slow travel speed once the puddle is established.
- **WHEN:** Running SMAW stringer or weave beads within normal amperage and arc-length parameters.
- **WHY:** Moving too slowly lets excess molten metal and slag pile directly under the arc column, triggering heavy 'buckshot' spatter across the weld piece that fails visual inspection and forces post-weld grinding.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 3) explains that traveling too slowly causes excessive 'buckshot' spatter and instructs welders to treat sudden spatter buildup as an immediate cue to speed up travel. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-144` — smaw_spatter_troubleshooting (`PRIMARY`)
- **DON'T:** DO NOT keep welding through persistent heavy spatter without stopping to verify polarity, amperage range, and travel speed.
- **WHEN:** Observing sudden 'buckshot' spatter showering the weldment and welding table mid-job.
- **WHY:** Powering through active spatter instead of diagnosing wrong polarity, out-of-range amperage, or sluggish travel speed embeds hard metal BBs across the workpiece and fixture, multiplying post-weld grinding labor and risking rejection.
- **PROOF:** Weld.com ('WELDING DEFECTS!! Part 2', part 3) advises stopping when spatter develops to check machine adjustments, polarity settings, amperage range, and travel speed rather than piling up buckshot that must be ground off. ([source](https://www.youtube.com/watch?v=aUgYTNe6S-c))

### `METAL-158` — bladesmithing_machining_prep (`PRIMARY`)
- **DON'T:** NEVER drill handle pin holes, cut file work, or file jimping into an as-forged blade before running 3–4 normalization cycles to cherry red.
- **WHEN:** Preparing newly forged blades fresh off the anvil or power hammer for handle drilling and decorative file work.
- **WHY:** Forging under a hammer or power hammer induces work-hardening, coarse sand-crystal-like grain, and heavy internal stress, making the steel unexpectedly hard to drill or file and leaving poor edge density until normalized.
- **PROOF:** Furnace Brook Iron Works normalizes blades 3–4 times to cherry red with air cooling before drilling pin holes, filing jimping, or doing file work, explaining that as-forged steel off the anvil or power hammer is stressed, coarse-grained, and unexpectedly hard. ([source](https://www.youtube.com/watch?v=g-urlWjkDIM))

### `METAL-024` — cnc_cutting_parameters (`ENCYC`)
- **DON'T:** DO NOT run orthogonal or chip-forming cuts with an excessively low spindle speed or excessively high feed rate.
- **WHEN:** Orthogonal or chip-forming machining where chip-rake contact temperature peaks.
- **WHY:** Too-low spindle speed or too-high feed rate drives rake-face erosion where tool temperature is highest, forming crater wear at a height equal to the cutting depth (t0 = cutting depth) until it causes cutting-edge failure.
- **PROOF:** Rake-face crater wear cutting-edge failure (t0 = cutting depth) ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-025` — cnc_drilling_operations (`ENCYC`)
- **DON'T:** DO NOT run drill bits at excessive cutting speeds.
- **WHEN:** Drilling operations stressing the outer periphery of the drill bit cutting face.
- **WHY:** Excessive cutting speed wears the outer edge of the drill bit around the cutting face and extends down the drill flutes, requiring a large volume of drill material to be removed before the bit can be corrected.
- **PROOF:** Drill outer-edge wear propagating down drill flutes ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-026` — cnc_grinding_abrasives (`ENCYC`)
- **DON'T:** DO NOT continue grinding with an abrasive wheel that shows a visible shine while in motion.
- **WHEN:** Abrasive grinding operations once exposed abrasive grains on the wheel have become dulled.
- **WHY:** Dulled exposed abrasive produces glazing—noticeable as a shine while the wheel spins—indicating the wheel has lost sharp cutting abrasive action.
- **PROOF:** Grinding wheel glazing from dulled abrasive grains ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-027` — cnc_grinding_operations (`ENCYC`)
- **DON'T:** DO NOT grind parts with a grinding wheel that is out of true (off-center).
- **WHEN:** Surface or cylindrical grinding operations using an eccentric or out-of-true wheel.
- **WHY:** Wheel runout induces relative vibrations (chatter) between the workpiece and abrasive wheel, leaving irregular wave flaws (chatter marks) across the ground surface.
- **PROOF:** Grinding chatter marks from out-of-true grinding wheels ([source](https://en.wikipedia.org/wiki/Machining_vibrations))

### `METAL-028` — cnc_insert_machining (`ENCYC`)
- **DON'T:** DO NOT allow chips to pressure-weld onto cutting inserts along the depth-of-cut line.
- **WHEN:** Machining with indexable cutting inserts along the depth-of-cut boundary on rake and flank faces.
- **WHY:** Chips literally pressure-weld to the insert along the depth-of-cut line, producing severe localized notch wear on both the rake face and flank face.
- **PROOF:** Depth-of-cut notch wear via chip pressure welding ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-029` — cnc_nonferrous_machining (`ENCYC`)
- **DON'T:** DO NOT machine or drill softer, low-melting-point metals—specifically aluminum and copper—at low cutting speeds or without lubricant.
- **WHEN:** Cutting or drilling softer, lower-melting-point metals, notably aluminum and copper.
- **WHY:** Low cutting speed and lack of lubricant allow the soft workpiece metal to anneal itself onto the cutting edge as a built-up edge (noticeable in drilling as alternating dark and shiny rings).
- **PROOF:** Built-up edge (BUE) annealing in aluminum and copper machining (alternating dark and shiny drilling rings) ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-030` — cnc_turning_milling_drilling (`ENCYC`)
- **DON'T:** DO NOT turn long workpieces or run turning, milling, or drilling cuts in unstable zones outside the Tobias-Fishwick stability lobes.
- **WHEN:** Turning long workpieces on a lathe, milling, or drilling when machine-tool structure stiffness, damping ratio, and process damping factor fall outside the regenerative stability limit.
- **WHY:** Closed-loop feedback between the metal-cutting process and the machine-tool structure causes regenerative chatter whose vibration amplitude enlarges with time, leaving regular wave marks on the machined surface.
- **PROOF:** Tobias-Fishwick (1958) regenerative chatter and stability lobes instability ([source](https://en.wikipedia.org/wiki/Machining_vibrations))

### `METAL-031` — composite_cnc_machining (`ENCYC`)
- **DON'T:** DO NOT neglect combined flank-face and rake-face edge-rounding wear when machining Carbon Fiber Reinforced Plastics (CFRP) or hybrid composites.
- **WHEN:** Machining Carbon Fiber Reinforced Plastics (CFRP) and hybrid composite materials.
- **WHY:** Material removal simultaneously wears both the flank face and rake face, steadily increasing the cutting-edge radius (edge rounding).
- **PROOF:** Combined flank-and-rake edge rounding in CFRP machining ([source](https://en.wikipedia.org/wiki/Tool_wear))

### `METAL-032` — corrosion_design (`ENCYC`)
- **DON'T:** NEVER leave unsealed gaps, contact seams, under-gasket spaces, cracks, or sludge and deposit piles on wetted metallic assemblies.
- **WHEN:** Metallic joints, gaskets, seals, seams, cracks, or deposit-covered surfaces exposed to liquid solutions.
- **WHY:** Occluded interstices trap stagnant solution that is not renewed by bulk flow, establishing localized crevice corrosion inside the confined space.
- **PROOF:** Crevice corrosion inside occluded metallic interstices. ([source](https://en.wikipedia.org/wiki/Crevice_corrosion))

### `METAL-033` — electrochemical_corrosion (`ENCYC`)
- **DON'T:** NEVER allow stray or external electric currents to pass across metallic components exposed to an electrolyte.
- **WHEN:** Electrolyte-wetted metallic structures subjected to an external electric current.
- **WHY:** External electric current drives forced electrochemical oxidation at the anodic metal interface (electrolytic corrosion), accelerating material loss independently of bimetallic contact.
- **PROOF:** Electrolytic corrosion driven by external electrical current. ([source](https://en.wikipedia.org/wiki/Galvanic_corrosion))

### `METAL-034` — metallurgy_material_selection (`ENCYC`)
- **DON'T:** NEVER use aluminum or annealed (softened) steel for high-load unlubricated or boundary-lubricated sliding bearings and bushings where fully hardened steel, brass, or bronze is required.
- **WHEN:** Bearings, bushings, and high-force sliding metal interfaces comparing aluminum or annealed steel against fully hardened steel, brass, or bronze.
- **WHY:** Atomic crystal structure makes aluminum gall very easily and leaves annealed steel less resistant than fully hardened steel or brass/bronze alloys, leading to rapid subsurface tearing and surface seizure.
- **PROOF:** Severe adhesive galling of aluminum and softened steel sliding contacts. ([source](https://en.wikipedia.org/wiki/Galling))

### `METAL-035` — microfabrication_thin_films (`ENCYC`)
- **DON'T:** NEVER sequentially deposit thin-film stacks with mismatched thermal and crystalline properties under varying process conditions without managing layer-by-layer residual stress.
- **WHEN:** Semiconductor and microsystem fabrication depositing multi-layer thin films with differing thermal/crystalline properties under different process conditions.
- **WHY:** Thermal and crystalline property mismatches across deposition conditions create complex stress profiles that alternate between compressive and tensile stresses from layer to layer, risking premature delamination or fracture.
- **PROOF:** Alternating compressive and tensile residual stress failure in thin-film microsystem stacks. ([source](https://en.wikipedia.org/wiki/Residual_stress))

### `METAL-036` — steel_hot_rolling (`ENCYC`)
- **DON'T:** DO NOT ship or load steel hot-rolled at >= 700 °C in reactive gases for surface-hardness applications without preventing decarburization or reversing it via carburization.
- **WHEN:** Steel rolling or high-temperature processing at >= 700 °C exposed to oxygen- or hydrogen-containing gases.
- **WHY:** Unintended surface decarburization during rolling dissolves hard carbides via surface gas reaction and outward carbon diffusion, leaving a soft decarburized surface layer unless prevented or reversed by a subsequent carburization step.
- **PROOF:** Unintended rolling-induced surface decarburization and carbide dissolution ([source](https://en.wikipedia.org/wiki/Decarburization))

### `METAL-037` — structural_metallurgy (`ENCYC`)
- **DON'T:** NEVER leave unmitigated unintended residual stresses from inelastic plastic deformation, steep thermal cycles, or phase transformations in load-bearing structures.
- **WHEN:** Manufactured metal components having undergone plastic deformation, steep thermal gradients, or structural phase transformations.
- **WHY:** Inelastic strain, thermal gradients, and phase-transformation volume changes lock internal stresses into the solid after the original cause is removed, causing the component to fail prematurely under service conditions.
- **PROOF:** Premature structural failure caused by persistent locked-in residual stress. ([source](https://en.wikipedia.org/wiki/Residual_stress))

### `METAL-038` — tribocorrosion (`ENCYC`)
- **DON'T:** NEVER leave loaded sliding-micro-motion metal interfaces exposed to reactive environments (such as oxygen) without controlling fretting wear debris.
- **WHEN:** Loaded contacting metal surfaces undergoing micrometer-to-nanometer oscillatory tangential motion in oxidizing or chemically reactive atmospheres.
- **WHY:** Asperity adhesion and shearing produce fresh wear debris and exposed metal that react chemically (e.g., oxidize), compounding mechanical micropitting with corrosive surface degradation.
- **PROOF:** Fretting corrosion accelerating surface degradation and fatigue loss. ([source](https://en.wikipedia.org/wiki/Fretting))

## Tier B — Behavioral, Cognitive & Social Mechanics (5)

### `METAL-039` — corrosion_inspection (`ENCYC`)
- **DON'T:** DO NOT rely on average uniform corrosion thickness or bulk weight-loss measurements to evaluate perforation risk in pitting-prone metals.
- **WHEN:** Components experiencing localized depassivation where the pitting factor (deepest pit depth / average uniform corrosion thickness) is high.
- **WHY:** Deep localized pits penetrate through the metal mass with very little total weight loss, so average thickness reduction calculated from weight loss severely underestimates perforation risk.
- **PROOF:** High pitting-factor through-wall perforation missed by uniform weight-loss metrics. ([source](https://en.wikipedia.org/wiki/Pitting_corrosion))

### `METAL-040` — fracture_mechanics_analysis (`ENCYC`)
- **DON'T:** NEVER substitute the non-dimensional stress concentration factor (Kt) for the stress intensity factor when evaluating a cracked component.
- **WHEN:** Structural stress analysis comparing smooth/sharp geometric discontinuities (holes, grooves, notches, fillets) against components containing an existing crack.
- **WHY:** Kt only expresses the peak-to-nominal stress ratio at geometric discontinuities, whereas the stress field in the region around a crack tip is governed by the stress intensity factor.
- **PROOF:** Conflation of stress concentration factor Kt with crack-tip stress intensity factor ([source](https://en.wikipedia.org/wiki/Stress_concentration))

### `METAL-041` — metallurgical_testing (`ENCYC`)
- **DON'T:** DO NOT qualify hydrogen-susceptible steels for room-temperature structural service using only high-strain-rate tests or data collected above 150 °C.
- **WHEN:** Mechanical qualification of steels and Fe/Ni/Ti/Co/Pd alloys exposed to gaseous dihydrogen or electrochemical hydrogen sources.
- **WHY:** Most metals are relatively immune above 150 °C while hydrogen embrittlement peaks near room temperature in steels and worsens at lower strain rates, causing fast or hot tests to miss delayed brittle cracking.
- **PROOF:** Hydrogen embrittlement screening false-negative under elevated temperature or fast strain rates. ([source](https://en.wikipedia.org/wiki/Hydrogen_embrittlement))

### `METAL-042` — nondestructive_testing_and_casting (`ENCYC`)
- **DON'T:** DO NOT use surface-accessible void tests to measure total void fraction in castings, foams, or parts containing closed internal pores.
- **WHEN:** Materials with closed-cell or sealed internal voids (e.g., closed-cell foams or cast/manufactured parts) requiring total void fraction measurement.
- **WHY:** Tests measuring only voids accessible from the surface fail to detect isolated internal pores, requiring volumetric techniques such as industrial CT scanning to quantify true internal porosity.
- **PROOF:** Undercounted internal void fraction from accessible-void-only porosity measurement. ([source](https://en.wikipedia.org/wiki/Porosity))

### `METAL-043` — tribology_design_traps (`ENCYC`)
- **DON'T:** DO NOT assume pairing two dissimilar metals eliminates the risk of adhesive galling in high-force sliding contact.
- **WHEN:** Metal-on-metal sliding applications pairing different alloys without sufficient lubrication or galling-resistant bearing alloys.
- **WHY:** Galling depends on friction, adhesion, compressive force, and crystal tearing and occurs regardless of whether the sliding metals are identical or dissimilar.
- **PROOF:** Dissimilar-metal galling failure in unlubricated sliding pairs. ([source](https://en.wikipedia.org/wiki/Galling))
