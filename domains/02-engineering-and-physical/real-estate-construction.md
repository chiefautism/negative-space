# Real Estate & Construction (`128` constraints)

> Structural collapses, defective materials, liens, zoning & leveraged busts  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (119)

### `REAL-007` — electrical_code (`PRIMARY`)
- **DON'T:** DO NOT run exposed Romex (NM/NMC/NMS) cable through floors or locations subject to physical damage without enclosing it in approved conduit or raceway.
- **WHEN:** Installing nonmetallic-sheathed cable in exposed work, passing through a floor, or routing in shallow chases in masonry, concrete, or adobe under NEC Article 334.
- **WHY:** Bare NM cable sheath lacks mechanical impact protection; omitting rigid metal conduit, IMC, EMT, Schedule 80 PVC, or Type RTRC-XW (at least 150 mm / 6 inches above floors) violates NEC 334.15(B) and exposes conductors to crushing or abrasion damage.
- **PROOF:** Quotes NEC 2011 Article 334.15(B) mandating protection via rigid metal conduit, IMC, EMT, Schedule 80 PVC, or Type RTRC-XW extending at least 150 mm (6 in.) above floors, plus 300.4(F) protection for Type NMC in shallow masonry/concrete/adobe chases. ([source](https://diy.stackexchange.com/a/31150))

### `REAL-008` — electrical_code (`PRIMARY`)
- **DON'T:** DO NOT calculate conduit fill for multiconductor NM cable using standard NEC Chapter 9 single-conductor wire tables.
- **WHEN:** Sizing electrical conduit for two-or-more-conductor cables (NM-B, optical fiber, or flexible cord) under NEC Chapter 9.
- **WHY:** Multiconductor cables are omitted from standard Chapter 9 conductor tables; summing individual internal conductors rather than treating the full cable jacket's actual dimensions as a single conductor underestimates cross-sectional fill and creates an overfilled, non-compliant raceway.
- **PROOF:** Quotes NEC Chapter 9 Tables Notes (5) and (9): actual dimensions must be used for unlisted multiconductor cables, and a multiconductor cable of two or more conductors must be treated as a single conductor for percentage conduit fill area. ([source](https://diy.stackexchange.com/a/31150))

### `REAL-009` — electrical_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT declare a residential 120/240V split-phase electrical service healthy based on near-120V leg-to-neutral readings without first switching off all 240V and multi-wire branch circuit (MWBC) breakers and measuring leg-to-leg voltage.
- **WHEN:** Troubleshooting intermittent half-house power loss or flickering lights in a North American 120/240V split-phase residential electrical panel.
- **WHY:** When one incoming hot pole breaks upstream, any active 240V resistive load (such as an electric water heater) bridges the live leg to the dead leg in series; with modest 120V loads, the dead leg still measures near 120V to neutral, masking the open pole while the voltage across the two hot legs collapses far below 240V.
- **PROOF:** Answer explains that when a 240V water heater cycles on during an open incoming hot pole, technicians read 122V and 115V leg-to-neutral and declare everything normal because they failed to shut off 240V/MWBC breakers and measure across the two hot legs (which would read ~7V instead of 240V). ([source](https://diy.stackexchange.com/a/184022))

### `REAL-010` — electrical_diagnostics (`PRIMARY`)
- **DON'T:** DO NOT assume that all dead circuits caused by a single lost hot pole will appear on only one physical side (left vs. right column) of a residential breaker panel.
- **WHEN:** Mapping dead breakers in a standard split-phase residential panel (outside of legacy Pushmatic panels) to diagnose a lost utility leg.
- **WHY:** Standard residential panels alternate the two hot busbars row-by-row across both columns rather than dedicating left to one pole and right to the other, so a single open service pole disables alternating rows on both sides and misleads diagnosticians into ruling out a lost pole.
- **PROOF:** Answer explains that presuming left and right are the two poles "is only true on a Pushmatic panel," whereas most residential panels interleave poles down both columns so dead breakers span both sides. ([source](https://diy.stackexchange.com/a/184022))

### `REAL-011` — electrical_installation (`PRIMARY`)
- **DON'T:** DO NOT orient wall electrical receptacles with the ground pin facing down when local code permits ground-pin-up installation and cords may sit partially unplugged or exposed to falling conductive objects.
- **WHEN:** Installing or inspecting grounded electrical outlets where plugs may be partially seated or objects may drop onto them (subject to local code orientation mandates).
- **WHY:** With the ground pin at the bottom, an object falling or dropped onto a partially inserted plug contacts the live/neutral prongs above it before reaching the ground pin, creating a direct electric shock hazard.
- **PROOF:** DIY StackExchange electrical answer notes that installing the ground pin facing up ensures that if someone falls or drops something onto a plug that is not securely plugged in, it strikes the ground pin first, eliminating the shock risk present when hot/neutral prongs sit on top. ([source](https://diy.stackexchange.com/a/8231))

### `REAL-012` — electrical_systems (`PRIMARY`)
- **DON'T:** DO NOT operate 240V motor loads (such as a well pump) or stack 120V loads on a split-phase home when one utility hot pole is open and backfeeding through a 240V resistive appliance.
- **WHEN:** A split-phase residential electrical service has lost one incoming hot leg and turning on a 240V appliance (e.g., water heater) restores partial power to dead circuits.
- **WHY:** The 240V appliance sits in series with all 120V loads on the dead pole across a single 120V source; as 120V current draw increases, voltage divides across the series chain, starving motors like well pumps of rated voltage and destroying them.
- **PROOF:** Answer warns "This will fry your well pump!" and calculates that a water heater in series with 13A of 120V load on the dead pole divides the single 120V supply down to ~60V across the water heater and ~60V across the 120V loads. ([source](https://diy.stackexchange.com/a/184022))

### `REAL-013` — electrical_systems (`PRIMARY`)
- **DON'T:** DO NOT assume that dimming lights to 50% on a modern TRIAC dimmer produces a proportional 50% reduction in electricity consumption.
- **WHEN:** Estimating energy savings or operating costs for AC lighting circuits controlled by thyristor (TRIAC) dimmer switches.
- **WHY:** While a TRIAC blocks current at AC zero-crossings (switching the load off and on 120 times per second), the dimmer's own internal circuitry and non-linear dimming curve prevent a 1:1 ratio between dimmed light output and actual power saved.
- **PROOF:** Answer explicitly states: "because of the circuitry in the dimmer, there is not a direct 1:1 energy savings. Dimming the light to 50%, will not equate to a 50% savings in electricity." ([source](https://diy.stackexchange.com/a/11761))

### `REAL-016` — plumbing_hydraulics (`PRIMARY`)
- **DON'T:** DO NOT install the spiral rubber insert inside a toilet supply inlet upside down (with its nub facing upward).
- **WHEN:** Reassembling a toilet tank supply line and fill inlet after disconnecting the supply hose.
- **WHY:** The insert serves as a check-style backflow preventer whose sealing relies on gravity and reverse pressure seating the downward-facing nub onto the inlet pipe; inverting it prevents seating and allows tank water to siphon back into potable supply lines during pressure loss or shutoff.
- **PROOF:** Answer specifies: "Note the nub on the 'top', that should actually go down. Gravity and back pressure seats it on the inlet pipe to try to prevent tank water from backing up into the supply lines if there's a pressure loss or shutoff." ([source](https://diy.stackexchange.com/a/175432))

### `REAL-017` — plumbing_hydraulics (`PRIMARY`)
- **DON'T:** DO NOT omit the rubber spiral insert from a toilet supply inlet simply because the toilet refills faster and operates without leaks after reassembly.
- **WHEN:** Servicing an automatic toilet fill valve connected to pressurized residential water supply lines.
- **WHY:** Automatic toilet fill valves close abruptly against flowing water's inertia; discarding the insert removes both flow limiting (increasing fluid inertia) and rubber compressibility inside an incompressible water column, converting shutoff momentum into destructive water hammer forces.
- **PROOF:** Answer explains that removing the insert makes the toilet flow faster but far more susceptible to water hammer because automatic valves snap shut faster than humans against fluid inertia, and the rubber component provides compressibility in an incompressible medium to damp shock. ([source](https://diy.stackexchange.com/a/175432))

### `REAL-018` — plumbing_pipe_threads (`PRIMARY`)
- **DON'T:** DO NOT assemble National Pipe Straight (NPS / MNPS / FNPS) threaded joints dry without a thread seal agent, or choose sealant identically to tapered NPT joints.
- **WHEN:** Mating National Pipe Straight (MNPS/FNPS) male and female threaded fittings in plumbing assemblies.
- **WHY:** Unlike tapered NPT (1/16 taper) or interference-deforming NPTF/NPSF fuel threads, NPS threads are parallel with no taper and do not deform to form a mechanical seal, leaving open leak paths unless sealed with an agent suited for non-tapered threads.
- **PROOF:** DIY StackExchange plumbing thread guide specifies that NPS lacks NPT's 1/16 (3/4" per foot) taper, so a thread seal agent is mandatory and must be selected differently due to the absence of taper. ([source](https://diy.stackexchange.com/a/21137))

### `REAL-019` — plumbing_pipe_threads (`PRIMARY`)
- **DON'T:** DO NOT assume standard National Pipe Thread (NPT / MNPT / FNPT) connections will always seal dry without a thread seal agent.
- **WHEN:** Assembling standard tapered NPT (1/16 or 3/4" per foot) plumbing joints that are not machined to NPTF/NPSF dryseal deformation tolerances.
- **WHY:** Even though NPT taper often tightens into a seal, mated NPT threads can retain slight helical gaps between the major and minor thread diameters that leak fluid or gas unless filled by a thread seal agent.
- **PROOF:** DIY StackExchange plumbing answer distinguishes NPT from deformation-sealing NPTF/NPSF threads, noting that mated NPT threads may still contain slight gaps between their major and minor diameters requiring a thread seal agent. ([source](https://diy.stackexchange.com/a/21137))

### `REAL-020` — plumbing_sealing (`PRIMARY`)
- **DON'T:** DO NOT wrap PTFE (Teflon) thread seal tape anti-clockwise (against the tightening rotation of the mating nut/fitting) or apply fewer than two layers.
- **WHEN:** Applying PTFE thread seal tape to male pipe threads prior to threading on a female fitting or nut.
- **WHY:** Wrapping opposite to the tightening direction puts the free tape edge against the rotational friction of the mating fitting, causing the fitting to peel and bunch the tape off the threads instead of pulling it tighter into the thread valleys.
- **PROOF:** DIY StackExchange plumbing guide reports that wrapping clockwise—with the tightening action of the nut—tightens the tape around the thread for at least 2–4 layers, whereas wrapping anti-clockwise makes the tape bunch up and come away. ([source](https://diy.stackexchange.com/a/2822))

### `REAL-028` — structural_framing (`PRIMARY`)
- **DON'T:** DO NOT substitute standard screws for nails when attaching structural joists or other shear-loaded framing connections, even if the screws are at least as thick and long as the specified nails.
- **WHEN:** Framing structural connections such as attaching joists to deck framing (as opposed to fastening surface decking boards against uplift).
- **WHY:** Hardened screws possess high tensile pull-out strength but are brittle under lateral/vertical shear stress and will snap, whereas ductile nails absorb shear forces without brittle fracture.
- **PROOF:** Answer specifies that while screws have superior tensile strength for holding down decking, attaching joists requires nails because "screws are brittle and will fail when subjected to the forces of a shear loaded application." ([source](https://diy.stackexchange.com/a/929))

### `REAL-029` — structural_framing (`PRIMARY`)
- **DON'T:** DO NOT nail a structural twist strap or beam connector through an intermediate piece of blocking instead of directly into the primary structural beam.
- **WHEN:** Installing metal framing connectors (such as twist straps) to secure structural beams in wood-frame house construction.
- **WHY:** Driving connector fasteners through intervening blocking wastes fastener length before reaching the structural beam, reducing nail embedment depth below what is needed for the connector to transfer structural loads.
- **PROOF:** Answer states: "a twist strap is not an acceptable connector when it’s improperly nailed into a piece of blocking. (The length of the nails need to be long enough to penetrate into the beam...going through the piece of blocking reduces it too much.)" ([source](https://diy.stackexchange.com/a/186096))

### `REAL-030` — structural_framing (`PRIMARY`)
- **DON'T:** DO NOT fasten a double top plate with nails shorter than 16d or spaced wider than 8 inches on center (failing to visibly penetrate through the lower plate) in seismic jurisdictions.
- **WHEN:** Framing wood-stud wall double top plates in seismically active areas (such as Alaska).
- **WHY:** Insufficient nail length or spacing (>8" on center) fails to mechanically laminate the upper and lower top plates into a continuous structural chord, violating seismic building code and risking wall-top separation under seismic lateral forces.
- **PROOF:** Answer states: "It requires 16d nails at 8” on center (at a minimum) and I see no nails poking through the lower plate. 16d nails are long enough that they’ll show through the lower plate. If it isn’t nailed properly it does not meet code in your area (Alaska) and could fail under any seismic load." ([source](https://diy.stackexchange.com/a/186096))

### `REAL-031` — structural_framing (`PRIMARY`)
- **DON'T:** DO NOT cut deep top notches (such as a 5" notch in a 9" 2x10) near mid-span of floor joists, especially in framing that already exceeds current span code limits.
- **WHEN:** Notching mid-span timber floor joists (e.g., 18' 2x10 spans) for electrical or plumbing rough-ins.
- **WHY:** A deep mid-span notch strips over half the joist's structural depth (leaving only 4" of effective height) in a member already beyond code span limits, critically compromising load-bearing capacity until restored by engineered continuous gussets extending well beyond the notch.
- **PROOF:** Structural engineer inspection cited on DIY StackExchange found an 18' 2x10 (9" old-growth Douglas fir) already exceeded current span code limits before a 5" mid-span top notch by an electrician, requiring continuous 3/4" plywood gussets nailed to both sides extending 18" past each side of the notch. ([source](https://diy.stackexchange.com/a/218240))

### `REAL-032` — structural_framing (`PRIMARY`)
- **DON'T:** DO NOT completely sever a floor joist for a toilet rough-in or drain penetration and leave the cut end supported only by blocking it to an adjacent joist with a single 2x4 and a single nail.
- **WHEN:** Framing or modifying bathroom floor joists around large toilet sewer rough-ins where full-depth wood sistering is blocked by piping.
- **WHY:** Completely severing the joist eliminates its continuous span load path, while an improvised single-2x4/single-nail block to the neighboring joist cannot safely transfer vertical floor loads without an engineered prescriptive repair.
- **PROOF:** DIY StackExchange structural framing assessment notes that a toilet rough-in completely cut through a bathroom floor joist leaving no connection, tied to the side joist with only a single 2x4 and a single nail, requiring a structural engineer's prescriptive fix (e.g., shallow steel sistering above and below penetrations). ([source](https://diy.stackexchange.com/a/218240))

### `REAL-034` — structural_renovation (`PRIMARY`)
- **DON'T:** DO NOT classify an interior wall as non-load-bearing solely because it has a single top plate when the wall is framed with studs deeper than 2x4 (such as 2x6).
- **WHEN:** Inspecting exposed wall framing during remodeling without original blueprints to determine if an interior wall can be demolished.
- **WHY:** Although a single top plate on 2x4 stud framing usually marks a non-structural partition, deeper 2x6 (or larger) stud walls can still carry structural loads despite having only one top plate, causing accidental removal of a load-bearing wall if that rule of thumb is applied blindly.
- **PROOF:** Answer states: "If there's a single top plate, the wall most likely isn't load bearing, unless the wall uses deeper studs than 2x4 (such as 2x6)." ([source](https://diy.stackexchange.com/a/37301))

### `REAL-035` — structural_renovation (`PRIMARY`)
- **DON'T:** DO NOT force a reciprocating saw through a stud or continue cutting adjacent studs if the blade begins to bind in the middle of the stud.
- **WHEN:** Physically cutting interior wall studs during demolition when load-bearing status has not been established by blueprints.
- **WHY:** Mid-stud blade pinching indicates active vertical compression load transferring downward from the ceiling through the stud; continuing to sever studs strips the load path and risks structural sagging or home collapse unless you stop immediately and sister a replacement stud.
- **PROOF:** Answer instructs: if a Sawzall blade binds mid-stud, "there's load coming down from the ceiling through that wall and there's a good chance it was load bearing. Stop what you were doing and sister a stud to the one you were cutting." ([source](https://diy.stackexchange.com/a/37301))

### `REAL-036` — structural_renovation (`PRIMARY`)
- **DON'T:** DO NOT demolish an interior wall without blueprints unless you verify joist continuity, joist span capacity between flanking bearing walls, overhead/underneath bearing members, and doorway header construction.
- **WHEN:** Planning interior wall removal in a residence where architectural blueprints are unavailable.
- **WHY:** An interior wall is structurally load-bearing if joists terminate over it, if gravity loads stack from a beam/wall above or below, if doorways carry vertical 2x6+ structural headers, or if the ceiling/floor joists cannot safely clear-span between flanking bearing walls; removing it leaves overhead loads unsupported and risks collapse.
- **PROOF:** Answer details required checks before removal: whether joists are cut short and meet atop the wall, whether a bearing wall/beam sits above or below, whether openings have solid vertical 2x6+ headers (versus cripples on a flat 2x4), and whether existing joists can span between flanking bearing walls without the wall. ([source](https://diy.stackexchange.com/a/37301))

### `REAL-046` — gravel_haul_defective_truck_brakes (`PRIMARY`)
- **DON'T:** NEVER dispatch or drive a gravel-loaded semi-truck and trailer from a quarry or onto site haul routes when any wheel or axle brakes are inoperative.
- **WHEN:** During site-preparation earthwork haulage with a heavily loaded aggregate semi-truck and trailer leaving a stone quarry or descending site grades.
- **WHY:** The kinetic energy of a gravel-filled semi-trailer overwhelms reduced braking capacity when even two truck brakes are non-functional, causing loss of deceleration control and high-energy embankment impact.
- **PROOF:** OSHA Investigation ID 162549.015 (state highway patrol confirmed two truck brakes were not working when a gravel-loaded semi-truck struck an embankment fatally injuring the site-prep driver). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-047` — elevator_pit_interlock_bypass (`PRIMARY`)
- **DON'T:** NEVER enter an elevator pit by disengaging the landing door safety interlock and propping the outer hoistway door open with a tool bag or improvised object.
- **WHEN:** When troubleshooting or performing maintenance in an elevator pit while the elevator car remains energized or parked on an upper floor (e.g., two-story residential ADA elevator).
- **WHY:** Bypassing the outer door interlock defeats the electrical safety stop that inhibits car motion when the door is open; if the improvised prop slips and the door shuts, the technician is trapped in the pit and any call or activation drives the car downward onto them.
- **PROOF:** OSHA Investigation ID 162301.015 (technician disengaged first-floor ADA elevator door interlock, propped door with a tool bag while car was on second floor, got trapped when door closed, and was fatally crushed when elevator descended). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-048` — low_slope_flush_skylight_inspection (`PRIMARY`)
- **DON'T:** NEVER walk a low-slope roof with flush-mounted skylights for leak inspection or resealing without skylight covers, guardrails, or active personal fall protection.
- **WHEN:** During roof leak diagnosis, video documentation, or resealing on low-slope commercial or warehouse roofs fitted with flush-mounted skylights over concrete slabs.
- **WHY:** Flush-mounted skylights sit coplanar with the roof surface without raised curbs, making them easy to misstep onto while scanning for leaks or recording video; unrated glazing fractures immediately under body weight, causing an unobstructed fall to the concrete floor.
- **PROOF:** OSHA Investigation ID 161286.015 (roofer inspecting leaks and filming video on a low-slope warehouse roof with 8 unguarded, uncovered flush-mounted skylights fell through the northeast skylight onto concrete and died). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-049` — osb_crane_rigging_drop_zone (`PRIMARY`)
- **DON'T:** DO NOT allow exterior finishing crews to work at ground level beneath crane hoist paths or upper-floor landing zones while bundled lumber and OSB sheathing are rigged with nylon straps.
- **WHEN:** During crane unloading of bundled lumber and OSB sheathing from semi-trucks onto elevated residential framing levels above active ground-level workers.
- **WHY:** If nylon rigging straps slip or displace, the bundle impacts the upper deck and snaps its retaining banding, releasing dozens of smooth-faced OSB sheets that slide off the elevated edge and strike workers below.
- **PROOF:** OSHA Investigation ID 160487.015 (nylon straps displaced while hoisting lumber/OSB to a residential second level, breaking bundle banding and dropping ~40 OSB sheets over 15 feet onto ground-level workers, killing one and hospitalizing another). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-050` — concrete_demolition_excess_free_fall (`PRIMARY`)
- **DON'T:** NEVER rig a personal fall arrest lifeline and rope grab with enough slack to permit more than 6 feet of free fall while cutting rebar and chipping an elevated concrete floor.
- **WHEN:** During elevated concrete slab demolition where tensile rebar is severed with a concrete saw before breaking concrete with chipping hammers above a lower floor.
- **WHY:** Saw-cutting the reinforcing rebar eliminates continuous structural support, causing the chipped concrete slab to collapse abruptly underfoot; excess lifeline slack exceeding a 6-foot free fall lets the worker strike the lower level before fall arrest engages.
- **PROOF:** OSHA Investigation ID 160045.015 (laborer cut rebar with a 14-inch saw then chipped a concrete floor that collapsed 17 feet; his rope-grab lifeline was not rigged to limit free fall to 6 feet, resulting in fatal head trauma). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-051` — road_crack_cleaning_live_tow_vehicle (`PRIMARY`)
- **DON'T:** NEVER clean road cracks with a compressed-air wand directly in front of a running, driver-occupied truck towing the air compressor.
- **WHEN:** During stationary or slow-crawl road paving and crack-sealing operations involving a tow vehicle (e.g., Ford F250) pulling a compressor while workers stand ahead of the bumper.
- **WHY:** Extended idling and slow pacing induce driver drowsiness or microsleep at the wheel; an involuntary foot press on the accelerator surges the truck and towed compressor forward immediately, crushing workers positioned directly in its path.
- **PROOF:** OSHA Investigation ID 159955.015 (paving worker operating a compressed-air wand in front of a Ford F250 towing a compressor was fatally run over when the truck driver appeared to fall asleep and stepped on the gas pedal). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-052` — live_riser_blanket_removal (`PRIMARY`)
- **DON'T:** NEVER remove insulating electric blankets from an energized high-voltage underground riser to gain tactile feel while crimping adjacent connections.
- **WHEN:** During live-line replacement of cutout underground riser switches on energized distribution poles (e.g., 7,620 V) while working with climbing spurs and ladders.
- **WHY:** Pulling back the dielectric blanket exposes bare energized riser hardware directly beside the worker's upper body; with spurs and pole contact completing a ground path, a slight shoulder brush while focusing hands on the crimp causes lethal high-voltage electrocution.
- **PROOF:** OSHA Investigation ID 160027.015 (power line worker removed an electric blanket from a 7,620 V underground riser switch to feel the cable while crimping, contacted the upper riser with his right shoulder, and died from current exiting his left thigh). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-053` — scissor_lift_egress_onto_trusses (`PRIMARY`)
- **DON'T:** NEVER climb out of an elevated scissor lift platform onto newly set long-span wood trusses without an independent fall-arrest system.
- **WHEN:** When installing or aligning elevated metal-connected wood trusses (e.g., 80-foot spans at 20 feet above concrete) accessed via scissor lifts such as Genie 3232 or JCB S26.
- **WHY:** Scissor lift guardrails protect workers only inside the basket footprint; stepping out onto narrow, newly set truss chords eliminates passive edge protection and exposes the framer to a 20-foot fall onto concrete from truss movement or footing loss.
- **PROOF:** OSHA Investigation ID 159883.015 (carpenter setting 80-foot metal-connected wood trusses 20 feet above a warehouse concrete slab exited a scissor lift onto a truss without fall protection and died from head trauma after falling). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-054` — truss_ibeam_tiein_unanchored_step (`PRIMARY`)
- **DON'T:** NEVER step onto an unattached or partially fastened ceiling truss during structural I-beam tie-in, nor wear a fall-arrest harness left unclipped from an anchor point.
- **WHEN:** During multi-family residential roof or ceiling framing at elevation (~20 feet) while positioning and fastening trusses to structural steel I-beams.
- **WHY:** A truss awaiting full I-beam attachment lacks lateral and vertical load transfer and will buckle or kick out under body weight; wearing a harness without tying off to a rated anchor provides zero arrest when the truss gives way.
- **PROOF:** OSHA Investigation ID 159608.015 (framing laborer attaching a ceiling truss to an I-beam stepped onto a truss that gave way, falling 20 feet to his death while wearing a Werner harness not tied to any anchor point). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-055` — corroded_metal_roof_deck_traversal (`PRIMARY`)
- **DON'T:** NEVER walk across or stage tools and materials on aged metal sheet roofing panels spanning between trusses prior to demolition without structural verification, walk-boards, and fall arrest.
- **WHEN:** During pre-demolition preparation, material staging, and tool transport across existing industrial or commercial metal roofs slated for replacement.
- **WHY:** Rusted and eroded metal sheet bays between structural trusses retain visual continuity while losing tensile and shear strength, causing sudden punch-through collapse under foot traffic even when the underlying trusses remain intact.
- **PROOF:** OSHA Investigation ID 159425.015 (construction laborer staging materials for roof demolition stepped onto rusted, eroded metal sheet roofing between trusses and fell 17 feet to fatal brain trauma). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-056` — solar_install_silent_lifeline_disconnect (`PRIMARY`)
- **DON'T:** DO NOT disconnect a harness from installed roof fall-protection lifelines while drilling or fastening solar panels onto roof brackets without redundant tie-off.
- **WHEN:** During rooftop solar array installation where installers maneuver across sloped roof bays and smooth panel surfaces using drills or drivers while coworkers work nearby.
- **WHY:** Fastening panels onto brackets creates an illusion of stable footing; silently unhooking to extend reach leaves zero arrest if a boot slips on smooth panels or roof sheathing, and nearby coworkers focused on installation cannot catch an unannounced disconnection.
- **PROOF:** OSHA Investigation ID 159624.015 (solar electrical installer wearing a safety harness unhooked from existing roof fall-protection lines without his coworker's knowledge while attaching panels with a drill/driver and fell to his death). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-057` — aerial_lift_egress_onto_awning (`PRIMARY`)
- **DON'T:** NEVER unhook your lanyard from an aerial lift and step onto a building window awning to install shingles or flashing.
- **WHEN:** During elevated exterior roofing or flashing work on multi-story buildings (e.g., 3rd story) where architectural window awnings are accessed from an aerial lift.
- **WHY:** Window awnings are light architectural projections never engineered to support dynamic human live loads; disconnecting the aerial lift lanyard eliminates the sole load-bearing fall arrest just before the awning detaches and collapses.
- **PROOF:** OSHA Investigation ID 163016.015 (roofer installing shingles and flashing on a 3rd-story window awning unhooked his lanyard from the aerial lift, stepped onto the awning, and fell 30 feet to his death when the awning collapsed). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-058` — hdd_drill_startup_attached_wrenches (`PRIMARY`)
- **DON'T:** NEVER engage rotation on a horizontal directional drill until every pipe wrench is removed from the drill rod and all rod-handling crew are confirmed clear of the working end.
- **WHEN:** During rod-extension makeup on horizontal directional drills (e.g., Vermeer D24 40 Series II) where an operator controls rotation away from laborers wrenching the working end.
- **WHY:** Applying hydraulic rotary torque to a drill string with pipe wrenches still clamped onto the rod instantaneously whips the heavy steel wrenches around the rod axis at head height, turning routine startup into a lethal struck-by impact.
- **PROOF:** OSHA Investigation ID 158394.015 (foreman started a Vermeer D24 40 Series II horizontal directional drill while a laborer was installing a second rod section before pipe wrenches were removed, causing a rotating wrench to strike the laborer fatally in the head). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-059` — extension_ladder_fly_section_slip (`PRIMARY`)
- **DON'T:** NEVER use the separated top fly section of an extension ladder or rest a ladder base on a tarp to access a roof.
- **WHEN:** When accessing residential roofs or elevated decks with an extension ladder where tarps or drop cloths cover the ground.
- **WHY:** The top fly section of an extension ladder lacks articulated rubber base shoes, and placing its bare rail ends on a low-friction tarp eliminates ground shear resistance, causing the base to kick out under climbing load.
- **PROOF:** OSHA Construction Causal Investigation #18 (ID 158712.015): An employee using the separated top portion of an extension ladder placed on a tarp to access a residential roof in Andover, Minnesota, fell and suffered a fatal head injury. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-060` — unfinished_framing_storm_shelter (`PRIMARY`)
- **DON'T:** DO NOT shelter workers inside an unfinished framed residential structure after receiving severe thunderstorm or tornado warnings.
- **WHEN:** During wood-frame construction prior to full structural sheathing, permanent bracing, and roof diaphragm completion when NWS severe wind warnings issue.
- **WHY:** Incomplete framing lacks completed lateral load paths, shear walls, and roof diaphragms to resist high wind uplift and lateral gusts; an 80 mph thunderstorm microburst instantly racks and collapses the unbraced frame onto sheltered workers.
- **PROOF:** OSHA Construction Causal Investigation #19 (ID 159494.015): Nine workers framing a second floor in Texas ignored NWS severe storm/tornado cellular alerts and sheltered on the first floor; an 80 mph microburst collapsed the unfinished home, killing two and injuring seven. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-061` — tandem_excavator_slope_rollover (`PRIMARY`)
- **DON'T:** NEVER continue pulling a shared load with a second excavator once the holding excavator reaches its boom swing-angle limit on a sloped grade.
- **WHEN:** When two excavators tandem-handle pipe on hillside grades around 16 degrees with the holding machine's tracks oriented perpendicular to the pipe.
- **WHY:** Once the holding excavator's boom hits its mechanical swing stop, any further lateral pull from the lead machine transmits torque directly into the undercarriage; combined with a 16-degree cross-slope and perpendicular track orientation, the overturning moment exceeds track stability and tips the machine onto its operator.
- **PROOF:** OSHA Construction Causal Investigation #20 (ID 156653.015): On a ~16-degree hillside with tracks perpendicular to the pipe, a John Deere 60G kept pulling pipe after a John Deere 35G holding the pipe reached its boom swing limit, tipping the 35G onto and fatally crushing its operator. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-062` — roof_purlin_walking_overload (`PRIMARY`)
- **DON'T:** NEVER walk on unsupported roof purlins between trusses while unrolling underlayment or sheeting a pole-barn roof.
- **WHEN:** During pole-barn or post-frame roofing installation prior to metal panel fastening, especially without fall arrest over concrete slabs.
- **WHY:** Secondary roof purlins spanning between primary trusses are sized for distributed diaphragm and fastener loads, not concentrated mid-span human foot loads; stepping between a purlin and truss creates excessive bending stress that snaps the purlin in half without warning.
- **PROOF:** OSHA Construction Causal Investigation #23 (ID 156278.015): A carpenter unrolling Tyvek paper on a block garage pole-barn roof stepped between a purlin and truss; the purlin snapped in half, causing a fatal 17-foot fall onto concrete. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-063` — elevator_shaft_single_rail_guard (`PRIMARY`)
- **DON'T:** DO NOT guard an open elevator shaft entrance with only a single horizontal rail instead of a compliant top-rail, mid-rail, and toe-board system.
- **WHEN:** Around open elevator shaft entrances or floor openings adjacent to active worker walkways on multi-story residential or commercial builds.
- **WHY:** A solitary horizontal rail leaves an unguarded vertical gap above and below the bar, allowing a passing worker who stumbles or loses balance to slip straight underneath or pitch over the single rail into the open shaft.
- **PROOF:** OSHA Construction Causal Investigation #25 (ID 156009.015): A carpenter walking past an elevator shaft entrance guarded by only a single rail fell either over or under it to the concrete shaft bottom, suffering a fatal skull fracture. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-064` — scaffold_wall_gap_overreach (`PRIMARY`)
- **DON'T:** NEVER lean out through a building wall opening to nail or secure a scaffold platform across an unbridged gap exceeding safe plank limits.
- **WHEN:** When erecting or decking a supported wooden scaffold at elevated stories where an unbridged horizontal gap (such as 38 inches) separates the building wall from the scaffold frame.
- **WHY:** Leaning forward across a 38-inch void while swinging a hammer shifts the worker's center of gravity outside their base of support with no guardrail or decked platform beneath them, guaranteeing a head-first prone drop through the gap onto the slab below.
- **PROOF:** OSHA Construction Causal Investigation #26 (ID 156209.015): A carpenter leaning out from a second-story opening across a 38-inch gap to nail a scaffold platform fell 14 feet prone onto concrete, breaking all ribs and dying. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-065` — cantilevered_equipment_unbolting (`PRIMARY`)
- **DON'T:** NEVER remove connecting flange bolts from a heavy transformer radiator or suspended component before independently rigging or cribbing its weight.
- **WHEN:** During electrical equipment dismantling or mechanical teardown when unbolting side-mounted or flange-supported components above ground level.
- **WHY:** The flange bolts carry the entire gravitational shear and bending moment of the radiator; removing the final fasteners releases all restraint instantaneously, dropping the heavy assembly directly onto workers positioned beneath or beside the flange.
- **PROOF:** OSHA Construction Causal Investigation #27 (ID 155202.015): An electrician dismantling a transformer radiator at ground level removed the connecting flange bolts without securing the unit; the radiator dropped onto his legs, causing fatal blunt force trauma. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-066` — manual_wall_tilt_wind_sail (`PRIMARY`)
- **DON'T:** DO NOT manually tilt up framed wood walls with workers positioned inside the falling arc or without mechanical bracing when wind gusts are present.
- **WHEN:** When manually raising residential wood-frame wall sections outdoors under gusty or variable wind conditions.
- **WHY:** An upright or partially raised stud wall acts as a large sail; a sudden wind gust multiplies lateral overturning force beyond what manual lifters can hold, slamming the heavy frame backward onto anyone standing on the opposite side in the fall path.
- **PROOF:** OSHA Construction Causal Investigation #28 (ID 155140.015): While manually raising a residential wood frame, a wind gust caused lifters on one side to lose control, driving the falling frame onto a coworker on the opposite side and causing fatal head and face injuries. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-067` — hydraulic_push_pier_bracket_offset (`PRIMARY`)
- **DON'T:** NEVER pressurize a hydraulic push pier whose bottom bracket is offset away from the foundation footing corner instead of seated flush per manufacturer specs.
- **WHEN:** When installing hydraulic push piers in foundation underpinning trenches (e.g., 7.5-foot-deep excavations) to lift settled residential footings.
- **WHY:** Leaving a 6-inch gap between the bottom pier bracket and the foundation wall introduces an eccentric moment arm under hydraulic ram load; the top of the bracket pivots violently toward the wall, snapping the shear bolt and ejecting pressurized steel components into the trench.
- **PROOF:** OSHA Construction Causal Investigation #30 (ID 154414.015): In a 7.5-foot trench, a push-pier bottom bracket placed 6 inches away from the foundation wall pivoted under hydraulic ram pressure, shearing its bolt and launching hardware into the operator's skull. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-068` — mobile_scaffold_unlocked_casters (`PRIMARY`)
- **DON'T:** NEVER stand or reach overhead from a mobile rolling scaffold without locking all wheel casters and installing top-platform guardrails.
- **WHEN:** During overhead installation work (such as insulation or drywall) on rolling scaffolds over concrete floors, even at heights under 7 feet.
- **WHY:** Reaching overhead applies a horizontal reaction force at foot level; unlocked casters immediately roll backward under that lateral thrust, kicking the scaffold out from beneath the worker's center of mass and causing an unarrested back-of-head impact onto concrete.
- **PROOF:** OSHA Construction Causal Investigation #31 (ID 154440.015): An insulation installer reaching overhead on an unguarded mobile scaffold with unlocked wheel casters fell 6 feet 8 inches onto concrete after the wheels rolled out, dying from head trauma. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-069` — unsecured_roof_panel_footing (`PRIMARY`)
- **DON'T:** DO NOT walk across installed roof panels that have not been positively fastened to the underlying framing without 100% fall protection.
- **WHEN:** During commercial roofing installation when roof panels are staged or laid in place across structural purlins before final screw or clip attachment.
- **WHY:** Unfastened panels appear continuous and load-bearing from above but have zero shear resistance against horizontal foot thrust; normal walking forces kick the panel off its bearing support, opening an instant floor hole beneath the worker.
- **PROOF:** OSHA Construction Causal Investigation #32 (ID 154458.015): A roofer helper walking on a commercial roof without fall protection kicked out an unsecured roof panel and fell 36 feet to concrete, suffering fatal head trauma. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-070` — extension_ladder_friction_angle_failure (`PRIMARY`)
- **DON'T:** NEVER set an extension ladder missing rubber base feet on painted concrete or pitch its base farther out than the 4:1 height-to-setback ratio.
- **WHEN:** When leaning an extension ladder against elevated eaves (e.g., 16-foot fascia) on smooth or painted concrete slabs, or using uninspected site-found ladders.
- **WHY:** Setting the base 6 feet out for a 16-foot rise (a shallow ~2.7:1 ratio instead of 4:1) sharply increases outward horizontal thrust at the base, while missing ladder feet and painted concrete drop the static friction coefficient below what is needed to resist slip-out.
- **PROOF:** OSHA Construction Causal Investigation #33 (ID 154295.015): A painter climbed a homeowner-owned extension ladder missing its feet, pitched 6 feet out for a 16-foot eave on painted concrete; the base kicked out from 11 feet up, causing fatal head injuries. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-071` — snow_loaded_legacy_ledger_demolition (`PRIMARY`)
- **DON'T:** NEVER pry or remove exterior siding from behind a structural roof-attachment ledger beam while the connected roof carries a heavy snow load.
- **WHEN:** During selective demolition or asbestos siding remediation inside or adjacent to pre-1960s attached structures supporting accumulated snow loads.
- **WHY:** Disturbing or removing material behind the load-bearing 2x12 ledger connecting a legacy garage roof to the main building compromises its fastener shear and bearing path while roof gravity loads are elevated by snow, triggering immediate catastrophic roof collapse.
- **PROOF:** OSHA Construction Causal Investigation #34 (ID 154245.015): An environmental remediation supervisor standing on a ladder inside a 1940s–1950s snow-loaded garage removed asbestos siding behind the 2x12 roof-to-house attachment beam, collapsing the roof and killing him. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-072` — stepladder_unlocked_spreader_collapse (`PRIMARY`)
- **DON'T:** NEVER climb an A-frame stepladder unless both metal spreader/locking arms are fully extended and locked horizontally.
- **WHEN:** When taking overhead layout measurements or performing brief reach tasks from a freestanding fiberglass or aluminum stepladder over hard slabs.
- **WHY:** Partially folded spreader bars fail to lock the front and rear rail pairs into a rigid triangle; vertical climbing load and slight lateral weight shifts immediately fold the A-frame legs together, pitching the worker backward onto the slab.
- **PROOF:** OSHA Construction Causal Investigation #35 (ID 153239.015): An employee taking center support-beam measurements on an 8-foot fiberglass stepladder fell onto a concrete garage slab and died of a skull fracture after the metal spreader/locking arms were found slightly folded and unlocked. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-073` — earthwork_backhoe_blind_spot_cleanup (`PRIMARY`)
- **DON'T:** NEVER reverse or shuttle a backhoe between a spoil pile and a dump truck while ground crew perform end-of-day cleanup inside the active haul path unless the operator has continuous visual confirmation in the travel direction.
- **WHEN:** During earthwork and trenching cleanup when heavy equipment cycles between a spoil pile and haul truck in a shared parking lot or staging zone.
- **WHY:** Operators naturally fixate their gaze on the dump truck bed and signaling crew members during load cycles; when backing away, a ground worker bent over or cleaning up inside the rear swing/travel envelope goes unseen, resulting in sequential forward run-over and reverse back-over crushing.
- **PROOF:** OSHA ConstructCIE Investigation ID 152042.015 (foreman operating a Caterpillar CAT 440 Backhoe while moving dirt to a dump truck struck, ran over, and backed over a cleanup worker because he was looking toward the dump truck and crew instead of his travel path). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-074` — rail_bridge_track_outage_verification (`PRIMARY`)
- **DON'T:** DO NOT allow construction crews to step from a staging area into a bridge track work zone before receiving verified confirmation that all tracks and train movements are locked out and secured.
- **WHEN:** At shift startup or night-work mobilization on active rail bridges where equipment staging areas adjoin controlled track zones.
- **WHY:** Entering the right-of-way immediately after leaving staging assumes administrative track clearance is already active; high-speed rail trains close bridge clearances faster than workers can exit the deck, causing fatal blunt-force struck-by impacts.
- **PROOF:** OSHA ConstructCIE Investigation ID 150500.015 (two employees left their staging area for night work on a bridge controlled zone before tracks and trains were secured and were fatally struck by a PATCO High Speedline Train). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-075` — roofing_fiberglass_skylight_collapse (`PRIMARY`)
- **DON'T:** NEVER step onto or stage weight near uncovered fiberglass skylight panels while installing metal covers or preparing a roof deck for TPO membrane retrofits.
- **WHEN:** During commercial roof retrofits (such as installing TPO over existing metal roofs) when crews are actively placing protective metal covers over fiberglass skylights.
- **WHY:** Fiberglass skylight panels blend visually into surrounding metal decking while offering near-zero structural bearing capacity; stepping onto an uncovered panel while covering neighboring units causes instant brittle punch-through and an unarrested drop to the concrete slab below.
- **PROOF:** OSHA ConstructCIE Investigation ID 150357.015 (roofer covering 12 fiberglass skylight panels with metal before installing a TPO system stepped onto an uncovered skylight panel, fell 18 feet to a concrete floor, and died of head trauma). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-076` — scaffold_lumber_bearer_overload (`PRIMARY`)
- **DON'T:** DO NOT support an elevated metal scaffold platform on dimensional 2-by-6 lumber bearers without engineered load verification and independent personal fall arrest systems.
- **WHEN:** When rigging elevated soffit or exterior trim platforms at heights around 20 feet using dimensional lumber supports under metal staging.
- **WHY:** Unengineered 2-by-6 lumber spanning under concentrated metal scaffold and worker loads fails abruptly in bending or shear without warning deflection; once the bearer snaps, the platform collapses and pitches workers backward off the building exterior.
- **PROOF:** OSHA ConstructCIE Investigation ID 150311.015 (2-by-6 support lumber under a 20-foot metal scaffold platform broke during soffit installation, causing the platform to drop and a worker without fall protection to fall 20 feet to his death). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-077` — metal_roofing_insulation_edge_footing (`PRIMARY`)
- **DON'T:** DO NOT stretch or lay blanket insulation along an unprotected metal-roof perimeter without fall arrest tied off before restarting work after a meal break, and NEVER step onto unbacked insulation.
- **WHEN:** During metal-roof and insulation installation at roof perimeters (e.g., 25-foot eaves), especially immediately after returning from lunch or shift breaks.
- **WHY:** Unfastened roof insulation draped over purlins conceals the true structural roof edge and collapses immediately under foot weight; bending forward to pull insulation while unharnessed after a break shifts the worker's center of gravity past the hidden eave into a head-first fall.
- **PROOF:** OSHA ConstructCIE Investigation ID 150216.015 (foreman returned from lunch to a 25-foot travel-trailer factory roof without re-donning his harness, bent over to stretch insulation at the north edge, stepped onto the insulation, and fell 25 feet face-first onto concrete). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-078` — dual_cab_excavator_camera_asymmetry (`PRIMARY`)
- **DON'T:** NEVER reverse a dual-cab excavator from its lower travel cab near roadside flaggers or ground crew under the assumption that upper-cab camera coverage is active.
- **WHEN:** During roadside ditch-clearing or utility work using dual-cab excavators (such as a Gradall XL4100) driven from the lower chassis cab while workers flag traffic nearby.
- **WHY:** In dual-cab excavators, rear backup cameras may only feed the upper digging cab while the lower road-driving cab relies solely on side mirrors; blind zones directly behind the chassis hide stationary flaggers until the operator feels a bump after running them over.
- **PROOF:** OSHA ConstructCIE Investigation ID 149852.015 (coworker reversing a Gradall XL4100 excavator from the lower cab, which lacked the upper cab's backup camera, relied on mirrors and fatally crushed a roadside flagger behind the machine). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-079` — sloped_driveway_vehicle_park_lockout (`PRIMARY`)
- **DON'T:** NEVER exit a pickup or site vehicle on a driveway or grade to operate a security gate or converse with crew without first shifting the transmission fully into PARK.
- **WHEN:** At sloped site entrances or gated driveways when a worker stands down-grade inside a closed electric gate waiting for access.
- **WHY:** Leaving a vehicle out of PARK on an incline while stepping out to deliver a gate code allows gravity to accelerate the unattended vehicle down the driveway directly toward the worker confined inside the closed gate perimeter.
- **PROOF:** OSHA ConstructCIE Investigation ID 149558.015 (company owner exited a Chevrolet Colorado pickup truck without placing it in PARK to walk down and give an electric gate code, causing the truck to roll down the driveway and fatally crush the worker standing inside the gate). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-080` — crane_personnel_basket_pin_verification (`PRIMARY`)
- **DON'T:** NEVER hoist or occupy a crane-boom-mounted personnel basket without a documented pre-lift visual inspection confirming the large jib-adaptor retaining pin is fully inserted and locked.
- **WHEN:** During power-line tower or monopole construction whenever a personnel basket is attached to a jib adaptor on a crane boom.
- **WHY:** Without the primary retaining pin locking the basket and jib attachment to the jib adaptor, friction or partial seating can hold momentarily during hoisting until lateral bracket-adjustment forces slide the basket free, causing catastrophic detachment at full elevation.
- **PROOF:** OSHA ConstructCIE Investigation ID 134177.015 (personnel basket hoisting two workers installing monopole arms at 150 feet detached from the crane boom because the large retaining pin had not been inserted and no visual inspection was performed, killing one worker and critically injuring the other). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-081` — roof_deck_removal_exposed_insulation (`PRIMARY`)
- **DON'T:** NEVER allow workers to walk across exposed roof purlins and bare insulation after steel decking has been removed for patching unless covers, guardrails, warning lines, or a controlled decking zone are installed.
- **WHEN:** During commercial standing-seam roof repairs where metal deck panels are removed to patch seams or insulation along transit paths to roof hatches.
- **WHY:** Removing the structural steel deck leaves only non-load-bearing insulation spanning between purlins; even routine housekeeping transit toward a roof hatch places foot load onto unsupported insulation that tears away into the suspended ceiling and concrete floor below.
- **PROOF:** OSHA ConstructCIE Investigation ID 133255.015 (worker walking 125 feet to a roof hatch during commercial roof patching stepped onto exposed insulation where steel decking was removed without covers, guardrails, warning lines, or a controlled decking zone, falling 15 feet through a suspended ceiling and fracturing a lumbar vertebra). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-082` — excavation_rebar_climbing_and_impalement (`PRIMARY`)
- **DON'T:** NEVER climb a vertical rebar wall as an improvised ladder to exit an excavation, and NEVER leave vertical rebar ends uncapped in any concrete-forming work zone.
- **WHEN:** During residential or commercial poured-foundation forming where crews carry steel forms in and out of excavations containing protruding vertical rebar.
- **WHY:** Horizontal rebar ties provide narrow, slick footing especially when workers tote heavy steel foundation panels; slipping off an improvised rebar-mat climb drops the worker's body weight onto exposed 12-inch vertical rebar ends, converting a low slip into deep limb and torso impalement.
- **PROOF:** OSHA ConstructCIE Investigation ID 133719.015 (concrete worker toting steel foundation forms exited an excavation by climbing a vertical rebar wall as a ladder, slipped on horizontal rebar, and fell onto an uncapped 12-inch vertical rebar, impaling his right leg and buttocks). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-083` — demolition_untested_conduit_arc_flash (`PRIMARY`)
- **DON'T:** NEVER cut demolition wiring with powered cable cutters based on upstream panel de-energization alone without physically testing the exact conductor at the point of cut.
- **WHEN:** During commercial electrical demolition after high- and low-voltage panels have been shut off and conduit disconnected from the disconnect switch.
- **WHY:** De-energizing main panels creates false confidence that downstream conductors are dead, while separate feeds or backfed circuits inside pulled conduit may remain live; shearing an energized cable with a powered cutter triggers an immediate arc flash directly at hands and face.
- **PROOF:** OSHA ConstructCIE Investigation ID 133484.015 (electrician who removed conduit between a disconnect and de-energized high/low-voltage panels left his voltage tester in his vehicle and cut an untested wire with a Milwaukee M12 600 Cable Cutter, suffering hospitalized flash burns to both hands and his face). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-084` — residential_floor_sheathing_backward_step (`PRIMARY`)
- **DON'T:** NEVER lay down floor plywood sheathing near an unguarded floor opening without first installing covers or guardrails over the opening.
- **WHEN:** During residential framing or remodeling while carpenters stand up and step backward after placing floor plywood sheets.
- **WHY:** Carpenters laying subfloor sheets focus downward on edge and fastener alignment, then naturally stand and step backward to clear the sheet; an unguarded opening directly behind the work posture causes an immediate backward drop to the lower level.
- **PROOF:** OSHA ConstructCIE Investigation ID 135483.015 (carpenter laying plywood on a residential floor stood up and stepped backward into an unprotected floor opening, falling 9 feet and sustaining a concussion and fractured finger). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-085` — ladder_spray_painting_particulate_mask_trap (`PRIMARY`)
- **DON'T:** NEVER spray-paint overhead conduit from a stepladder while relying on a surgical or COVID-19 particulate face covering instead of an organic-vapor respirator.
- **WHEN:** When spraying solvent-based paints overhead in enclosed or commercial interiors while standing on an A-frame stepladder.
- **WHY:** Particulate or COVID face covers provide zero filtration against volatile organic solvent vapors and overspray fumes; working overhead concentrates fumes in the breathing zone, inducing acute lightheadedness and dizziness that causes loss of balance on the ladder.
- **PROOF:** OSHA ConstructCIE Investigation ID 132912.015 (electrician spray-painting overhead conduit from a 10-foot A-frame stepladder while wearing only a COVID-19 face cover became lightheaded and dizzy from paint fumes, fell 5 feet to concrete, and fractured his right ankle). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-086` — utility_pole_restraint_transfer_sequence (`PRIMARY`)
- **DON'T:** NEVER unclip or remove your primary fall restraint when transitioning past an insulator on a utility pole until the secondary fall restraint has been visually verified and load-checked.
- **WHEN:** During utility-pole climbing transitions (such as belting around a top insulator while descending to remove equipotential zone grounds).
- **WHY:** Transferring restraints around pole hardware creates a brief zero-redundancy window; leaning body weight into an unverified or improperly secured secondary restraint immediately after releasing the primary strap results in total loss of arrest and an uninterrupted vertical drop.
- **PROOF:** OSHA ConstructCIE Investigation ID 134951.015 (apprentice lineman descending a wooden utility pole to remove EPZ grounds belted around the top insulator, installed a secondary fall restraint, then removed his primary restraint and leaned into the secondary, falling 55 feet with rib and spleen lacerations and fractures). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-087` — hvac_bending_roller_nip_point (`PRIMARY`)
- **DON'T:** NEVER manually feed flat metal stock into an unguarded bending roller machine during repetitive hanger fabrication runs.
- **WHEN:** When fabricating sheet-metal or flat-stock HVAC hangers on powered bending rollers (e.g., Wysong bending rollers) over multi-piece production batches.
- **WHY:** Without a physical barrier guard at the in-running nip point, repetitive manual feeding (90+ consecutive pieces) induces motor-rhythm habituation and end-of-batch vigilance drop, allowing fingers gripping the trailing flat stock to be pulled directly into the rotating pinch rollers.
- **PROOF:** OSHA Investigation #134371.015: HVAC worker fabricating 90+ metal hangers on an unguarded Wysong Bending Roller had his left hand pulled into the rollers on the final piece, crushing and fracturing four fingers. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-088` — auger_jam_clearing_lockout (`PRIMARY`)
- **DON'T:** NEVER reach a hand into a jammed screw auger to clear an obstruction while the drive system remains energized or under stored mechanical tension.
- **WHEN:** When a screw auger on a material spreader or rotary feed machine stalls mid-operation due to a material jam.
- **WHY:** A jammed auger often remains under active drive torque or spring-back tension; the instant the bridging material is dislodged by hand, the screw resumes rotating faster than human withdrawal reaction time, shearing fingers against the auger flighting and housing.
- **PROOF:** OSHA Investigation #137283.015: Operator cleared a jam in a salt-spreading machine's screw auger, which immediately resumed rotating and amputated his thumb with its blade before he could withdraw his hand. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-089` — stairwell_stepladder_inversion_and_railing_gap (`PRIMARY`)
- **DON'T:** NEVER remove temporary stairwell guardrails before permanent railings are installed, and NEVER invert a stepladder onto a stair tread for vertical reach.
- **WHEN:** When performing finish touchup or wall work adjacent to multi-story interior stairwells during the handoff between temporary protection and permanent ironwork.
- **WHY:** Placing a stepladder upside down on a narrow stair tread eliminates spreader-bar stability and non-slip foot contact, causing immediate tip-over; missing temporary guardrails convert a minor 6-ft hallway landing fall into an unchecked multi-level stairwell plunge.
- **PROOF:** OSHA Investigation #134541.015: Painter working on a 3rd-floor stairway wall from an inverted stepladder after temporary railings were removed fell 6 ft to the hallway and rolled another 5 ft into the unguarded stairwell, fracturing his skull, arm, and ribs. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-090` — aerial_lift_bucket_door_fall_arrest (`PRIMARY`)
- **DON'T:** NEVER rely on an aerial lift bucket access door as a load-bearing guardrail or work from a truck-mounted bucket without a personal fall arrest system.
- **WHEN:** When installing ceiling fixtures or working elevated from a truck-mounted aerial lift bucket (e.g., Versa Lift) where the operator shifts body weight toward the entry side.
- **WHY:** Bucket access doors and latches are entry closures, not rated lateral fall barriers; leaning against the door during overhead work can pop the latch or swing the door outward, ejecting an untethered worker straight onto concrete below.
- **PROOF:** OSHA Investigation #135830.015: Electrician installing ceiling LED fixtures from a truck-mounted Versa Lift bucket without fall protection leaned against the bucket door, which opened and dropped him 12-15 ft onto concrete, causing an open femur fracture and head laceration. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-091` — demolition_chute_discharge_control (`PRIMARY`)
- **DON'T:** NEVER drop heavy demolition masonry down a multi-story trash chute without a substantial discharge gate and a dedicated ground spotter directing loading.
- **WHEN:** When operating a skid-steer or track loader at ground level to clear debris from the discharge mouth of an elevated demolition chute.
- **WHY:** An ungated chute delivers high-velocity projectiles (such as a 5-ft concrete block) out of the discharge opening with zero warning to ground operators, striking equipment operators positioned in the bounce/deflection zone whenever upper-floor dumping is unsynchronized.
- **PROOF:** OSHA Investigation #136005.015: During 3-story university demolition, an upper-floor worker dropped a 5-ft concrete block down an un-gated chute lacking ground operations control, striking the Bobcat T650 operator below and fracturing his leg. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-092` — framed_wall_wind_bracing_collapse_zone (`PRIMARY`)
- **DON'T:** NEVER leave a tall, top-heavy wood-framed wall supported only by light cross braces in windy conditions, or stage ground cleanup inside its fall shadow.
- **WHEN:** When erecting oversized exterior framed wall panels (e.g., 21 ft wide by 22 ft high) prior to tying them into perpendicular walls, diaphragm sheathing, or roof framing.
- **WHY:** Tall framed walls act as high-leverage wind sails with a raised center of gravity; a sudden wind gust exceeds the buckling/tension capacity of temporary cross braces, snapping them and crushing workers trapped between the falling wall and rigid ground obstacles like trash boxes.
- **PROOF:** OSHA Investigation #133129.015: A wind gust snapped the cross braces supporting a 21-ft by 22-ft top-heavy framed wall on a two-story house build, collapsing the wall and crushing a ground worker against a trash box, fracturing both shoulders, collarbones, and all ribs. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-093` — greasy_enclosure_ladder_footing (`PRIMARY`)
- **DON'T:** NEVER climb a stepladder inside a commercial dumpster enclosure without first checking shoe soles and clearing grease or green-waste residue from the work pad.
- **WHEN:** When positioning ladders against enclosure walls near food-service or commercial dumpsters to inspect leaks, drill walls, or perform exterior maintenance.
- **WHY:** Dumpster pads accumulate slick grease and wet organic waste that adhere invisibly to boot treads; once on ladder rungs at 10+ ft height, contaminated soles lose friction abruptly, pitching the worker directly onto rigid steel dumpster edges.
- **PROOF:** OSHA Investigation #132690.015: Plumbing subcontractor drilling 14 ft up on a commercial dumpster enclosure wall stepped in greasy material or green waste on the pad, slipped off his 12-ft stepladder, and fell 10 ft onto the dumpster edge, fracturing ribs and injuring a lung. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-094` — prestaged_extension_ladder_latch_check (`PRIMARY`)
- **DON'T:** NEVER mount or descend a pre-staged extension ladder through a roof hatch without physically verifying that both fly-section rung locks are fully seated.
- **WHEN:** When using an extension ladder already set up by others to access or exit a commercial roof via a roof hatch.
- **WHY:** Partial or false engagement of spring-loaded rung latches can hold under upward climb or light static weight, then disengage under dynamic downward heel loads during descent, causing the fly section to telescope rapidly and slam the climber to the floor.
- **PROOF:** OSHA Investigation #135171.015: HVAC technician descending a pre-set 24-ft Werner D6224-2 extension ladder through a school roof hatch fell to the ground when the ladder unlatched mid-descent, fracturing his right heel bone. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-095` — roof_reentrant_tarp_false_surface (`PRIMARY`)
- **DON'T:** NEVER walk backward on a roof near re-entrant corners or hang tensioned shade tarps across roof angles without full hazard assessment and fall protection.
- **WHEN:** When laying out solar arrays or roof framing near 90-degree roof intersections where temporary tarps span open space over ground equipment.
- **WHY:** From roof level, a taut canvas tarp stretched across an inside roof corner creates a visual false-floor illusion; stepping backward while marking studs sends the worker straight through unrated fabric onto hard mechanical units (such as AC condensers) below.
- **PROOF:** OSHA Investigation #133233.015: Solar crew leader marking studs without fall protection or an initial hazard assessment stepped backward onto a canvas tarp shading a ground AC unit in a 90-degree roof corner, falling through onto the unit and fracturing his collarbone and ribs. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-096` — unverified_shaft_partition_load_bearing (`PRIMARY`)
- **DON'T:** NEVER assume vertical panels inside an abandoned elevator shaft are fixed structural walls or climb onto them to gain pry-bar leverage during debris extraction.
- **WHEN:** When clearing jammed equipment or heavy shelving out of abandoned shafts or derelict building interiors where stored materials resemble permanent partitions.
- **WHY:** Unanchored vertical platforms containing packing materials or future car floors can stand upright by friction/gravity alone; applying eccentric human weight and pry-bar force tips them over immediately, burying workers inside the confined pit.
- **PROOF:** OSHA Investigation #132508.015: During cleanup in an abandoned elevator pit, three coworkers climbed onto a vertical platform they assumed was a wall to pry a snagged metal shelf, toppling two unsecured platforms onto workers in the pit—killing one and injuring another. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-097` — incomplete_scaffold_deck_gap (`PRIMARY`)
- **DON'T:** NEVER work from a scaffold deck where a plank has been removed or stood upright on the platform, even for quick solitary finish tasks.
- **WHEN:** When performing lateral hand tasks such as window masking, taping, or painting from supported scaffolding.
- **WHY:** Lateral finish work keeps the worker's gaze fixed on the building facade rather than foot placement; a single missing deck plank creates an unguarded floor opening directly beneath the work zone that guarantees a full drop through the platform.
- **PROOF:** OSHA Investigation #133746.015: Painter working alone masking a window on a multifamily residential scaffold fell 11.5 ft through an opening left by a plank that had been removed and leaned upright on the deck, fracturing multiple ribs. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-098` — spade_drill_missing_handle_and_gloves (`PRIMARY`)
- **DON'T:** NEVER operate a high-torque spade-handle mixer drill without its auxiliary side handle installed, and NEVER wear gloves near its exposed rotating chuck.
- **WHEN:** When mixing dense viscous materials like concrete or waterproofing compound in 5-gallon buckets using a 1/2-inch spade-handle drill.
- **WHY:** High-viscosity concrete creates sudden kickback torque that cannot be controlled without the side handle, while fabric or rubber gloves snag on the rotating drill chuck and wrap the hand around the spindle before the trigger can be released.
- **PROOF:** OSHA Investigation #136974.015: Newly hired waterproofing laborer mixing concrete in 5-gallon buckets with a Dewalt DW130V 1/2-inch drill missing its side handle had her left glove catch in the rotating chuck, partially amputating her pinky finger. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-099` — roll_groover_foot_pedal_pinch (`PRIMARY`)
- **DON'T:** NEVER keep a foot resting on a powered pipe roll-groover's activation pedal while reaching hands into the rollers to inspect or gauge the groove.
- **WHEN:** When operating a foot-pedal-actuated roll grooving machine (e.g., VE460) to form grooves on steel pipe.
- **WHY:** Leaning forward or shifting balance to inspect the pipe groove inside the point of operation reflexively transfers body weight onto the foot under the pedal, actuating the hydraulic/motorized rollers directly onto the operator's fingers.
- **PROOF:** OSHA Investigation #133560.015: Plumber operating a VE460 Roll Grooving Tool on 10-inch steel pipe reached in to check the groove with his foot still on the activation pedal, inadvertently depressing it and amputating his left fourth finger. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-100` — dual_machine_pinch_point_spotting (`PRIMARY`)
- **DON'T:** NEVER stand between a clutch-driven tractor and a second heavy machine while directing an operator to back up for implement hitching.
- **WHEN:** When backing a manual-clutch tractor (e.g., John Deere) toward an excavator or implement attachment during training or site-prep hitching.
- **WHY:** Abrupt clutch release—especially by a trainee—causes immediate, unmodulated rearward lurching across the short clearance gap, eliminating escape time and crushing anyone positioned in the inter-machine pinch zone.
- **PROOF:** OSHA Investigation #132487.015: During a training session attaching a disc blade to a John Deere tractor, a worker standing in the pinch point between the tractor and an excavator directed a backup; the operator popped the clutch, pinning him and causing a collapsed lung and skull fracture. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-101` — excess_lifeline_slack_low_clearance (`PRIMARY`)
- **DON'T:** NEVER work near unguarded stairwell openings with excess slack in a personal fall arrest lifeline that exceeds the vertical clearance to the next landing.
- **WHEN:** When framing walls at height adjacent to unguarded interior stairwells where the drop to the intermediate landing is 15 feet or less.
- **WHY:** Total fall distance equals free-fall slack plus deceleration extension and harness stretch; excess lifeline slack lets the worker strike a hard intermediate landing before the arrest system engages, whereas a taut or properly anchored line stops them mid-air.
- **PROOF:** OSHA Investigation #132638.015: Two framers wearing fall protection fell into an unguarded 3-story stairwell; excess lifeline slack caused Employee #1 to slam onto a landing 15 ft below (fracturing ribs, thumb, foot, and face), while his coworker on another anchor was caught uninjured. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-102` — unverified_retaining_wall_backfill_load (`PRIMARY`)
- **DON'T:** NEVER place heavy earthen backfill against a newly constructed concrete retaining wall without engineering verification that the wall has capacity for the lateral load.
- **WHEN:** When backfilling behind newly built concrete retaining walls (e.g., 100 ft by 10 ft) while crews are working along the exposed front face.
- **WHY:** Uncured or unverified retaining walls lack the overturning and shear resistance required for massive lateral earth pressures (such as 210 tons of backfill), causing sudden global wall collapse onto crews stationed in front of the stem.
- **PROOF:** OSHA Investigation #132464.015: Employer placed ~210 tons of backfill behind a new 100-ft by 10-ft concrete retaining wall without verifying load capacity; the wall collapsed onto five workers in front of it, killing one and hospitalizing three. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-103` — skylight_narrow_clearance_blower (`PRIMARY`)
- **DON'T:** NEVER operate heavy handheld blowers or bulky tools in narrow paths around unguarded roof skylights without skylight screens or fall-arrest tie-offs.
- **WHEN:** Performing roof debris clearing with a 30-lb gasoline blower adjacent to unguarded skylights (e.g., 53 in x 101 in convex units) in restricted walking clearance without roof anchors.
- **WHY:** The weight, torque, and bulk of a 30-lb blower in a narrow path shift the operator's center of gravity while constraining foot placement, causing lateral missteps through non-load-bearing skylight glazing.
- **PROOF:** OSHA Investigation 137791.015: roofing worker using a 30-lb gas blower in narrow clearance around an unguarded 53x101-inch convex community-center skylight fell 13 ft through it with no roof tie-off anchors. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-104` — hoistway_screen_ladder_anchorage (`PRIMARY`)
- **DON'T:** DO NOT lean straight or extension ladders against elevator hoistway metal screening or work above counterweight paths without independent fall arrest.
- **WHEN:** Installing or servicing elevator cables inside an elevator pit or hoistway using a portable ladder near active counterweight assemblies without fall protection.
- **WHY:** Hoistway metal screening flexes under lateral ladder reaction forces, destabilizing top rail support and pitching an untied technician directly onto steel counterweight assemblies and the concrete pit floor.
- **PROOF:** OSHA Investigation 134788.015: elevator technician installing cables in an elevator pit from a Werner D6224-3 ladder leaning against hoistway metal screening without fall protection fell onto the counterweight assembly and concrete floor. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-105` — low_height_scaffold_saddle_attachment (`PRIMARY`)
- **DON'T:** NEVER let untrained crews install or apply lateral washing forces from scaffold saddle side-bracket attachments even at 5-foot working heights.
- **WHEN:** Performing exterior masonry maintenance or pressure washing from side-mounted scaffold saddle attachments above concrete surfaces at heights as low as 5 ft.
- **WHY:** Low elevation breeds false safety complacency while pressure-washer jet thrust exerts backward horizontal forces on narrow side-bracket saddles; improper installation or balance loss over concrete causes fatal head trauma even from 5 ft.
- **PROOF:** OSHA Investigation 132222.015: untrained masonry worker power-washing a commercial exterior from a scaffold saddle side attachment fell only 5 ft onto concrete and died from head and limb injuries. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-106` — roll_forming_jam_live_guard_bypass (`PRIMARY`)
- **DON'T:** DO NOT slide open machine guards or wear gloves to clear sheet-metal coil jams while a roll-forming machine's drive sprocket remains energized.
- **WHEN:** Troubleshooting misfeeds or jammed 24-gauge metal coil stock inside a powered roll-forming gutter machine with chain-and-sprocket drives.
- **WHY:** Bypassing a sliding guard while drive power remains live exposes rotating chain-and-sprocket nip points that snag gloves and pull fingers directly into the mechanical pinch point before the operator can react.
- **PROOF:** OSHA Investigation 132584.015: operator feeding 24-gauge 7-inch metal gutter coil slid open the guard without deenergizing the roll-forming machine to clear a jam; his gloved right pinky hit the rotating sprocket/chain and was partially amputated. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-107` — wood_truss_temporary_bracing (`PRIMARY`)
- **DON'T:** NEVER erect or load roof trusses onto commercial wall plates without full temporary lateral, diagonal, and ground bracing installed per span plan.
- **WHEN:** Setting and connecting roof trusses on new commercial structures before permanent roof sheathing and diaphragm bracing are fastened.
- **WHY:** Unbraced trusses have negligible out-of-plane buckling stiffness; minor eccentric loads or erection forces trigger domino-style lateral-torsional buckling and progressive truss collapse, throwing untied workers to the slab.
- **PROOF:** OSHA Investigation 134574.015: inadequately braced roof trusses on a one-story commercial building collapsed during installation, hospitalizing an untied worker while a tied-off coworker survived suspended by his lanyard. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-108` — excess_lifeline_slack_clearance (`PRIMARY`)
- **DON'T:** NEVER work near an elevated leading edge with excess slack in a personal fall-arrest lifeline that exceeds available lower-level clearance.
- **WHEN:** Performing exterior framing or sheathing at elevated structure edges with 20 ft or less of vertical clearance to a lower concrete deck or landing.
- **WHY:** Total arrest distance equals free-fall slack plus shock-absorber deployment, harness stretch, and D-ring shift; excess lifeline slack causes the worker to impact the lower concrete deck before the arrest system engages and decelerates the fall.
- **PROOF:** OSHA Investigation 136634.015: exterior carpenter on a four-story building rolled over the edge while wearing fall protection, but excess lifeline slack caused the system to fail to arrest him before he hit an elevated concrete deck 20 ft below. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-109` — running_truck_ground_brake_shift (`PRIMARY`)
- **DON'T:** DO NOT exit a running heavy truck cab with the door open to release parking brakes or shift transmission linkages from the ground near fixed obstacles.
- **WHEN:** Operating unfamiliar specialty one-ton service trucks parked adjacent to shipping containers (Conex boxes) or tight yard structures when parking brakes hold against Drive.
- **WHY:** Releasing a parking brake from outside an idling truck in gear triggers immediate forward creep, and blindly reaching back inside to shift to Park can stick the lever in Reverse, whipping the open cab door backward to crush the operator against adjacent containers.
- **PROOF:** OSHA Investigation 137529.015: untrained technician exited a running one-ton truck in Drive to release the parking brake from the ground; when it crept forward, he reached in to shift to Park, the lever stuck in Reverse, and the open door crushed him against a Conex container. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-110` — demolition_cutting_rafters_from_trusses (`PRIMARY`)
- **DON'T:** NEVER stand on roof trusses to chainsaw connecting rafters during structural demolition, and never assign trenching crews to roof demo without height and structural training.
- **WHEN:** Demolishing framed commercial roofs where workers stand on existing trusses to sever rafters connecting those trusses.
- **WHY:** Rafters and roof framing provide lateral tie-in and load sharing across trusses; severing rafters while standing on the trusses destroys structural stability and collapses the roof deck beneath the demolition crew.
- **PROOF:** OSHA Investigation 132211.015: former pipe layers lacking fall protection and height training stood on commercial trusses using chainsaws to cut out connected rafters, collapsing the 15-ft roof (1 fatality, 3 hospitalized). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-111` — leading_edge_plywood_wind_sail (`PRIMARY`)
- **DON'T:** NEVER handle full 4x8-foot plywood sheets while standing unrestrained at an unprotected elevated floor deck leading edge in gusty wind conditions.
- **WHEN:** Carrying or positioning 4 ft x 8 ft sheet goods (32 sq ft area) at unprotected multi-story leading edges exposed to ambient wind gusts.
- **WHY:** A 4x8 plywood sheet acts as a rigid aerodynamic sail; a sudden wind gust multiplies lateral overturning torque beyond stance friction, pulling the worker directly off the unprotected leading edge.
- **PROOF:** OSHA Investigation 132085.015: carpenter standing at an unprotected leading edge holding an 8-ft by 4-ft plywood sheet lost footing when a wind gust caught the sheet, falling 20 ft onto a ground concrete column and dying. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-112` — saturated_water_main_trench_collapse (`PRIMARY`)
- **DON'T:** NEVER enter a near-vertical, unshored excavation cut through saturated clay and sand next to an actively leaking water main relying on a single sump pump.
- **WHEN:** Repairing pressurized water mains within 1 to 2 ft of an unshored 8-ft deep excavation wall composed of clay and sand saturated by hours of active leakage.
- **WHY:** Continuous water seepage eliminates cohesive soil shear strength, causing sudden vertical wall sloughing that pins the worker while simultaneously clogging the sole dewatering pump intake, rapidly filling the pit and causing drowning.
- **PROOF:** OSHA Investigation 132127.015: foreman repairing a 12-inch leaking water main 1–2 ft from an unshored near-vertical 8-ft clay/sand wall was pinned face down by a wall cave-in; the collapse clogged the dewatering pump, flooding the pit and drowning him over 10 minutes. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-113` — retaining_wall_toe_excavation_undermined (`PRIMARY`)
- **DON'T:** DO NOT excavate or chip at the footing base of an existing retaining wall without an engineered underpinning and lateral support plan.
- **WHEN:** Clearing or digging footing space at the toe of an existing retaining wall previously undermined by rainfall or snowmelt runoff without shoring or underpinning.
- **WHY:** Runoff erosion voids subgrade bearing while retained earth exerts continuous overturning thrust; removing toe soil or concrete eliminates passive toe resistance and triggers sudden overturning wall collapse.
- **PROOF:** OSHA Investigation 132001.015: untrained laborers using a Bosch hammer drill and grinder to dig a new footing space at the base of a retaining wall undermined by months of runoff were crushed when the unsupported wall collapsed (1 killed, 1 critical). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-114` — icy_roof_single_lanyard_transfer (`PRIMARY`)
- **DON'T:** NEVER disengage a single-leg fall-protection rope to transfer between roof anchors on icy or frost-covered slopes; require dual-lanyard 100% tie-off.
- **WHEN:** Moving laterally across icy multi-story roofs (e.g., 4 stories / 44 ft high) between discrete fall-arrest anchor points.
- **WHY:** Surface ice reduces boot-to-deck friction near zero and eliminates recovery margin during the unclipped transfer window; a single slip before reattaching converts into an unarrested 44-ft fatal fall.
- **PROOF:** OSHA Investigation 131952.015: roofer on an icy four-story residential roof unhooked his fall-protection rope from one anchor to reattach to another, slipped on ice before tying off, and died in a 44-ft fall. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-115` — flush_roof_skylight_step_failure (`PRIMARY`)
- **DON'T:** DO NOT walk or inspect commercial roofs containing flush-mounted skylights without load-rated covers, guardrails, or continuous fall arrest.
- **WHEN:** Conducting pre-sale roof evaluations or light repairs on commercial roofs where skylights sit flush with the surrounding roof deck.
- **WHY:** Flush skylights lack raised curbs that provide peripheral visual warning and blend into roof membranes, causing workers to step onto brittle glazing designed for weather sealing rather than human body loads.
- **PROOF:** OSHA Investigation 131938.015: roofer inspecting a commercial roof prior to sale stepped onto a skylight mounted flush with the roof deck; the skylight collapsed under his weight, causing a fatal 21-ft fall to concrete. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-116` — skid_steer_raised_arms_lockout (`PRIMARY`)
- **DON'T:** NEVER service battery terminals or components beneath or in front of raised skid-steer loader arms without engaging mechanical lift-arm locks and isolating controls.
- **WHEN:** Performing maintenance near the front housing or battery compartment of a skid-steer loader while its hydraulic lift arms are elevated.
- **WHY:** Live hydraulic foot pedals remain active while arms are raised; inadvertently brushing the foot control vents hydraulic pressure under gravity, slamming the heavy arm assembly down against the front housing and crushing anyone in the pinch zone.
- **PROOF:** OSHA Investigation 131852.015: worker raised the arms of an OmniQuip skid steer to replace a battery terminal cover, mistakenly pressed the foot control, and was crushed to death between the descending arm assembly and front housing. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-117` — unshored_excavator_trench_spotter_entry (`PRIMARY`)
- **DON'T:** NEVER allow spotters or crew to step inside an unprotected trench—even briefly to exit via a ladder—while an excavator is digging nearby.
- **WHEN:** Digging trenches deeper than 5 ft (e.g., 8-ft burial depth) with an excavator while a ground spotter operates beside the unshored cut.
- **WHY:** Excavator bucket forces and ground vibration propagate shear fractures through unsupported trench walls; even brief entry exposes the worker to sudden cave-in under 8 ft of soil, causing fatal compressive asphyxia during the ~20 minutes needed to dig out a buried body.
- **PROOF:** OSHA Investigation 131877.015: spotter for an excavator removing sewer pipe entered an unshored trench and was buried under 8 ft of dirt while walking toward the exit ladder; 20-minute extrication failed and he died of asphyxia. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-118` — crane_suspended_brace_pinch_zone (`PRIMARY`)
- **DON'T:** NEVER lean against a steel frame column or stand in the pinch path while aligning a crane-suspended structural rod with live crane controls.
- **WHEN:** Connecting one end of a diagonal brace rod to a multi-story steel frame corner while the rod remains suspended from a crane hoist line with active controls.
- **WHY:** Inadvertent contact with live crane hoist levers violently jerks the taut cable and suspended steel rod upward, turning the rigid frame column behind the connector into an anvil that fatally crushes the worker.
- **PROOF:** OSHA Investigation 137355.015: ironworker apprentice leaning against a two-story metal frame column to connect a crane-suspended diagonal brace rod was crushed to death when the crane operator inadvertently bumped the controls and jerked the rod upward. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-119` — trench_cohesionless_fill_egress (`PRIMARY`)
- **DON'T:** NEVER allow workers inside or walking out through an unshored trench excavated in sand and road-base material without a trench box or shoring.
- **WHEN:** When excavating or performing earthwork in sand, road base, or loose granular soils on residential or multi-employer construction sites.
- **WHY:** Granular sand and road-base material lack internal cohesion and can shear and cave in instantaneously without warning even as a worker is exiting, pinning and fatally crushing the abdomen and lower body.
- **PROOF:** OSHA Construction Causal Investigation #160 (ID 130071.015): earthwork fatality on a multi-employer residential townhouse development where an unshored sand and road-base trench collapsed as the worker walked out. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-120` — ladder_lateral_overreach_caulking (`PRIMARY`)
- **DON'T:** NEVER caulk or finish exterior elevated joints from a ladder where reaching the work zone requires laterally overextending your body away from the rails.
- **WHEN:** When applying exterior caulking, sealing, or paint on elevated residential walls (18 ft or higher) above hard surfaces like brick patios.
- **WHY:** Leaning laterally beyond a ladder's narrow side-rail footprint shifts the combined center of gravity outside the base of support, causing immediate balance loss and an unarrested fall onto rigid patio hardscape.
- **PROOF:** OSHA Construction Causal Investigation #162 (ID 129969.015): painting contractor fatality after overextending off a ladder while caulking a one-story residential structure, falling 18 feet onto a brick patio. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-121` — crane_boom_retraction_cable_guide_pinch (`PRIMARY`)
- **DON'T:** NEVER manually guide or pry a crane winch load line on the deck while another worker simultaneously retracts the telescoping crane boom.
- **WHEN:** When rewinding extended winch cables or performing load-line maintenance on a truck-mounted telescoping crane with open boom portals.
- **WHY:** Using a hammer and prybar on a moving cable divides footing and hand stability on an elevated crane deck (75 in. high) while telescoping boom sections sweep past open portals, creating a blind shear trap that amputates fingers.
- **PROOF:** OSHA Construction Causal Investigation #163 (ID 129978.015): left-hand amputation of middle, ring, and small fingers on an Elliott Equipment Co. model 40142 truck-mounted crane when uncertified crew retracted the boom during cable rewinding. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-122` — roof_tearoff_post_break_leading_edge (`PRIMARY`)
- **DON'T:** NEVER step back onto a commercial roof after a lunch or shift break without first donning and tying off a personal fall protection system before approaching the leading edge.
- **WHEN:** When resuming full-system roof replacement after surface roofing, skylights, and underlying plywood sheathing have already been stripped.
- **WHY:** Mid-project tear-off leaves unguarded roof openings and shifting plywood leading edges directly over interior concrete slabs; returning from a break unharnessed turns a single misstep into an unarrested fatal drop.
- **PROOF:** OSHA Construction Causal Investigation #164 (ID 129704.015): commercial roofer killed after returning from lunch without personal fall protection and falling 28 feet through a stripped roof/skylight opening onto concrete. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-123` — aerial_lift_dumpster_under_hv_lines (`PRIMARY`)
- **DON'T:** NEVER stage debris dumpsters or material-handling drop zones underneath energized 200 kV to 350 kV overhead power lines for aerial-lift unloading.
- **WHEN:** When lowering roof tear-off debris via a boom lift from an elevated commercial roof adjacent to ungrounded high-voltage transmission lines.
- **WHY:** Placing the dumpster under energized conductors forces the lift operator to repeatedly swing and lower a 61-foot boom into the 20-foot (6.1 m) minimum approach zone, inducing direct contact or high-voltage arc-over.
- **PROOF:** OSHA Construction Causal Investigation #165 (ID 129212.015): roofer hospitalized with electrical shock and burns after swinging a Skyjack SJ61T lift from a 30-ft roof to a dumpster beneath energized 200-350 kV lines. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-124` — uninsulated_boom_rain_no_spotter_hv (`PRIMARY`)
- **DON'T:** NEVER operate an uninsulated aerial lift in rain near energized overhead power lines without a dedicated ground spotter enforcing the voltage-rated minimum approach distance.
- **WHEN:** When maneuvering an uninsulated telescoping boom lift (such as a 61-ft Skyjack SJ61T) in wet weather within reach of live 200-350 kV lines.
- **WHY:** Operators in the elevated basket cannot accurately judge clearance to overhead conductors while maneuvering, and rain wets conductive lift surfaces; without a ground spotter enforcing the 20-ft chart distance, phase current arcs into the boom and operator.
- **PROOF:** OSHA Construction Causal Investigation #165 (ID 129212.015): Skyjack SJ61T operator suffered wrist, hand, and face electrical burns during rain with no ground spotter maintaining the manual's 20-ft (6.1 m) clearance for 200-350 kV lines. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-125` — elevated_platform_ladder_hatch_distraction (`PRIMARY`)
- **DON'T:** NEVER cross or walk past an unguarded fixed-ladder platform opening at elevation while looking at a mobile phone or handheld device.
- **WHEN:** When traversing elevated silo or tower catwalks (over 35 ft high) where equipment access requires walking across a fixed-ladder opening.
- **WHY:** Visual focus on a phone eliminates peripheral hazard detection of the open ladder-access gap directly in the walking path, causing the worker to step straight into the 35-foot vertical shaft onto lower catwalk steel.
- **PROOF:** OSHA Construction Causal Investigation #166 (ID 130435.015): field technician above a 35-ft silo crossed a fixed-ladder opening to reach a radio relay while looking at a cellphone, falling onto the lower catwalk with deep upper-arm, wrist, and chin lacerations. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-126` — stepladder_live_lighting_retrofit_shock_fall (`PRIMARY`)
- **DON'T:** NEVER remove fluorescent lighting fixtures for LED retrofits from a stepladder before de-energizing the circuit and verifying hazardous-electrical-work training.
- **WHEN:** When swapping overhead fluorescent fixtures on interior commercial or medical-facility ceilings while standing on a portable stepladder.
- **WHY:** Contacting live fixture wiring produces a finger/hand electric shock whose involuntary startle recoil throws the worker off the narrow stepladder steps, converting a survivable shock into a fatal head-impact fall onto hard interior flooring.
- **PROOF:** OSHA Construction Causal Investigation #167 (ID 130315.015): untrained electrical worker removing live fluorescent fixtures from a stepladder at a medical center suffered finger shock burns, fell, and died from striking his head on the floor. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-127` — ladder_wall_abatement_debris_strike (`PRIMARY`)
- **DON'T:** NEVER perform exterior stucco or asbestos wall abatement from an unbraced portable ladder instead of a scaffold or dedicated work-positioning platform.
- **WHEN:** When stripping, scraping, or abating brittle exterior wall finishes such as delaminating stucco at elevation.
- **WHY:** Abatement loosens heavy, unpredictable chunks of stucco directly above and beside the work zone; a detached slab striking a narrow-base ladder immediately knocks the ladder and worker down, causing severe head, rib, and spinal trauma.
- **PROOF:** OSHA Construction Causal Investigation #168 (ID 135760.015): asbestos abatement worker suffered severe head injury, fractured ribs, and back injury (>24h hospitalization) when breaking stucco struck the ladder instead of a scaffold. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-128` — sloped_equipment_partial_parking_brake_chocks (`PRIMARY`)
- **DON'T:** NEVER shut off and leave heavy wheeled road equipment parked on a 5% incline with a partially clicked parking brake and without wheel chocks.
- **WHEN:** When parking a road sweeper or heavy construction vehicle on highway pullouts or sloped work zones (such as a 5% grade), even briefly while talking near the vehicle.
- **WHY:** Partial mechanical brake engagement (e.g., 7 of 10 clicks) cannot overcome downslope gravitational shear on a 5% grade once the machine is turned off, allowing silent unpowered rollback that crushes bystanders and crosses live highway lanes.
- **PROOF:** OSHA Construction Causal Investigation #169 (ID 129008.015): 2009 Superior Broom DT80CT road sweeper parked backward on a 5% grade at 7/10 brake clicks without chocks rolled backward, killing the operator, bending four steel delineator posts, and crossing the highway. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-001` — building_diagnostics (`ENCYC`)
- **DON'T:** DO NOT dismiss a sulfuric ("rotten egg") odor or blackened, powdery copper on AC coils, plumbing pipes, or electrical wiring as harmless tarnish or routine component wear.
- **WHEN:** Inspecting or servicing HVAC, electrical, or plumbing failures in homes built or renovated with suspect drywall.
- **WHY:** Black, powdery corrosion on copper is caused by active hydrogen sulfide off-gassing rather than normal aging; misdiagnosing it as isolated equipment wear leaves the toxic drywall in place to corrode replacement components and harm occupant respiratory health.
- **PROOF:** Laboratory and field findings in the Chinese drywall scandal establish that blackened, powdery copper surfaces (affecting pipes, electrical wiring, AC coils, and silver) alongside a rotten-egg odor are a specific chemical reaction with hydrogen sulfide and an early diagnostic indicator of contaminated drywall. ([source](https://en.wikipedia.org/wiki/Chinese_drywall_scandal))

### `REAL-002` — building_management (`ENCYC`)
- **DON'T:** DO NOT defer physical structural repair work after engineering inspections document concrete/rebar deterioration and warn that conditions have grown "much worse"—even if remediation funds are approved on paper.
- **WHEN:** Managing aging multi-story condominiums with documented structural corrosion and accelerating deterioration between inspection cycles.
- **WHY:** Approving a $15M remediation budget without starting physical structural repairs leaves corroded concrete supports carrying full building loads while degradation worsens, resulting in catastrophic sudden collapse before construction begins.
- **PROOF:** Champlain Towers South's basement concrete/rebar problems were reported in 2018 and noted as "much worse" in April 2021; although a $15 million remedial works program was approved before June 24, 2021, main structural work had not started before the building partially collapsed, killing 98 people. ([source](https://en.wikipedia.org/wiki/Surfside_condominium_collapse))

### `REAL-003` — building_materials (`ENCYC`)
- **DON'T:** DO NOT install imported or unvetted gypsum drywall without screening for volatile sulfurous gas off-gassing (carbon disulfide, carbonyl sulfide, hydrogen sulfide), especially in warm or humid residential buildings.
- **WHEN:** Sourcing gypsum plasterboard for residential construction, particularly in warm and humid climates.
- **WHY:** Elevated temperature and humidity accelerate sulfurous off-gassing from contaminated gypsum, triggering chemical corrosion across copper MEP systems (wiring, plumbing, HVAC coils) and exposing occupants to toxic respiratory irritants.
- **PROOF:** Chinese drywall imported to the US (2001–2009, ~100,000 homes across >20 states) off-gassed carbon disulfide, carbonyl sulfide, and hydrogen sulfide—intensifying with higher temperature and humidity—corroding copper pipes, electrical wiring, and AC coils while causing asthma attacks, chronic coughing, headaches, and sinus issues. ([source](https://en.wikipedia.org/wiki/Chinese_drywall_scandal))

### `REAL-004` — concrete_curing_and_thermal_control (`ENCYC`)
- **DON'T:** DO NOT allow the temperature of fresh concrete to exceed 65 °C during setting and hardening.
- **WHEN:** Fresh concrete placement, setting, and hardening phases.
- **WHY:** Exceeding 65 °C during setting and hardening triggers Delayed Ettringite Formation (DEF), an internal sulfate attack (ISA) that degrades hardened concrete from within.
- **PROOF:** Delayed ettringite formation (DEF), also known as internal sulfate attack (ISA) when the temperature of fresh concrete exceeds 65 °C during its setting and hardening; ([source](https://en.wikipedia.org/wiki/Concrete_cancer))

### `REAL-005` — concrete_durability (`ENCYC`)
- **DON'T:** DO NOT allow chloride attack on steel-reinforced concrete without preventing pitting corrosion of the embedded rebar.
- **WHEN:** Steel-reinforced concrete structures exposed to chlorides.
- **WHY:** Chloride attack accelerates pitting corrosion of steel reinforcements, and the resulting rust expansion exerts internal bursting pressure that cracks and spalls off the concrete cover above the rebar.
- **PROOF:** Rebar corrosion and spalling of the concrete cover above rebar caused by the rust expansion and accelerated by chloride attack and pitting corrosion of the steel reinforcements. ([source](https://en.wikipedia.org/wiki/Concrete_cancer))

### `REAL-006` — concrete_materials_chemistry (`ENCYC`)
- **DON'T:** DO NOT use reactive amorphous silica aggregates in concrete exposed to alkaline (high-pH) conditions.
- **WHEN:** Concrete mix design and aggregate selection where pore chemistry has alkaline (high-pH) conditions.
- **WHY:** Reactive amorphous silica aggregates react under high-pH alkaline conditions via alkali–silica reaction (ASR/AAR) and swell internally inside the cured concrete matrix, fracturing the concrete with a pervasive network of cracks.
- **PROOF:** Alkali–silica reaction (ASR), also known as alkali-aggregate reaction (AAR), when reactive amorphous silica aggregates exposed to alkaline conditions (high pH) swell inside the concrete matrix leading to the development of a network of cracks. ([source](https://en.wikipedia.org/wiki/Concrete_cancer))

### `REAL-014` — geotechnical_engineering (`ENCYC`)
- **DON'T:** DO NOT skip laboratory shrink–swell testing (such as Atterberg limits) on clay building sites, or assume a 2:1 clay mineral structure alone distinguishes expansive from non-expansive clay.
- **WHEN:** Site characterization and geotechnical soil classification on clay-bearing parcels prior to foundation design.
- **WHY:** Because both expansive clays and some non-expansive clays share a 2:1 tetrahedral-octahedral-tetrahedral sheet ratio, skipping dedicated lab shrink–swell tests (e.g., Atterberg limits) risks misclassifying high-shrink–swell smectite soils (montmorillonite/bentonite) as stable ground.
- **PROOF:** Expansive clays have an expanding crystal lattice in a 2:1 ratio; however, there are 2:1 non-expansive clays... To confirm the presence of expansive clay soils, geotechnical engineers may perform laboratory testing techniques to assess shrink-swell potential. Atterberg limits... ([source](https://en.wikipedia.org/wiki/Expansive_clay))

### `REAL-015` — geotechnical_foundation_design (`ENCYC`)
- **DON'T:** DO NOT subject foundations on smectite-rich (montmorillonite/bentonite) expansive clay soils (vertisols) to unmitigated water-content fluctuations.
- **WHEN:** Sites underlain by smectite/montmorillonite/bentonite-rich clay soils experiencing wet–dry moisture cycles or dry seasons.
- **WHY:** The 2:1 expanding crystal lattice of smectite clays retains moisture and undergoes large volume expansion when wetted and dramatic shrinkage—forming deep ground cracks—during dry seasons or years, directly driven by changes in water content.
- **PROOF:** Expansive clay, also called expansive soil, is a clay soil prone to large volume changes (swelling and shrinking) directly related to changes in water content. Soils with a high content of expansive minerals can form deep cracks in drier seasons or years; such soils are called vertisols. Soils with smectite clay minerals, including montmorillonite, kaolinite, and illite group minerals, such as montmorillonite-containing bentonite, have the most dramatic shrink–swell capacity. ([source](https://en.wikipedia.org/wiki/Expansive_clay))

### `REAL-021` — property_law (`ENCYC`)
- **DON'T:** DO NOT allow unauthorized occupants to continuously possess real property without granting explicit license/permission or initiating legal recovery such as an ejectment action.
- **WHEN:** Holding real property in common-law or civil-law jurisdictions where squatters, neighbors, or third parties occupy land without permission.
- **WHY:** Continuous occupation without the record owner's permission satisfies the core legal mechanism of adverse possession (common law) and usucaption (civil law), extinguishing the owner's recovery claim and transferring legal title to the occupant.
- **PROOF:** Wikipedia summary of common-law adverse possession and civil-law usucaption (acquisitive prescription) establishes that a non-owner acquires legal ownership through continuous possession or occupation without the legal owner's permission unless the owner exercises recovery rights like ejectment. ([source](https://en.wikipedia.org/wiki/Adverse_possession))

### `REAL-022` — property_law (`ENCYC`)
- **DON'T:** DO NOT assume a knowing trespasser ("bad-faith" occupant) is legally barred from acquiring title via adverse possession.
- **WHEN:** Evaluating title risk from unauthorized property occupation in common-law jurisdictions lacking an explicit statutory good-faith requirement.
- **WHY:** Because common-law adverse possession requires no subjective belief of ownership entitlement, an occupant who openly knows the land belongs to someone else can still perfect legal title unless local statutory law specifically mandates good faith.
- **PROOF:** Wikipedia property law reference notes that at common law there was no requirement that adverse possession claims be made in good faith—claimants did not have to subjectively believe they were entitled to the property—unless a jurisdiction later imposed good faith by statute. ([source](https://en.wikipedia.org/wiki/Adverse_possession))

### `REAL-023` — real_estate_finance (`ENCYC`)
- **DON'T:** DO NOT operate a high-debt, high-turnover real estate developer in simultaneous breach of regulatory leverage thresholds while dependent on new institutional borrowing to service maturing debt.
- **WHEN:** Scaling or refinancing leveraged property developers under macroprudential credit caps (such as China's "three red lines" introduced in August 2020).
- **WHY:** Violating multiple regulatory leverage thresholds simultaneously triggers a statutory lending cutoff from financial institutions, immediately starving a debt-dependent developer of rollover credit needed to repay existing obligations.
- **PROOF:** Evergrande Group entered crisis in August 2020 when China's "three red lines" policy barred financial institutions from providing new financing to high-debt, high-turnover developers violating the metrics, leaving Evergrande unable to obtain funds to repay its debts. ([source](https://en.wikipedia.org/wiki/Collapse_of_Evergrande_Group))

### `REAL-024` — real_estate_finance (`ENCYC`)
- **DON'T:** DO NOT execute "betting agreements" carrying massive cash repurchase obligations tied to a conditional stock listing or reverse takeover that your balance sheet cannot absorb if the listing fails.
- **WHEN:** Structuring pre-IPO or restructuring equity financing around backdoor listings / reverse takeovers subject to regulatory approval.
- **WHY:** When the reverse takeover fails to close, the valuation-adjustment ("betting") repurchase clause converts contingent equity into an immediate cash debt; if the developer lacks liquidity to pay the buyback, its capital chain breaks.
- **PROOF:** In August 2020, after Evergrande failed to list in mainland China via a reverse takeover of Shenzhen Real Estate, it could not bear the huge repurchase amount required by its betting agreement and faced an imminent broken capital chain requiring investor and government intervention. ([source](https://en.wikipedia.org/wiki/Collapse_of_Evergrande_Group))

### `REAL-025` — structural_engineering (`ENCYC`)
- **DON'T:** DO NOT construct high-rise residential buildings using bolted precast concrete large-panel systems whose load-bearing walls lack resistance to localized blowout.
- **WHEN:** High-rise tower blocks (e.g., 22-storey residential buildings) built from off-site cast precast concrete sections bolted together with load-bearing walls and potential gas-explosion exposure.
- **WHY:** In a bolted precast large-panel system where exterior panels act as load-bearing walls, a localized internal gas explosion blowing out a small number of load-bearing walls removes vertical support for the bolted panels above, causing an entire corner of the tower to collapse.
- **PROOF:** A gas explosion blew out some load-bearing walls, causing the collapse of one entire corner of the building; four people died and 17 were injured. The nature of the failure (caused by both poor design and poor construction)... using the large panel system building technology, which involves casting large concrete sections off-site and bolting them together to construct the building. ([source](https://en.wikipedia.org/wiki/Ronan_Point))

### `REAL-026` — structural_engineering (`ENCYC`)
- **DON'T:** DO NOT add upper stories (such as fifth through eighth floors) onto a building without structural supporting walls.
- **WHEN:** Vertical expansion of a multi-story commercial or industrial building (such as adding floors 5–8 to an existing structure).
- **WHY:** Adding upper floors without supporting walls interrupts the vertical load path so upper-story structural and operational loads cannot be safely transferred to the lower structure, leading to catastrophic structural collapse.
- **PROOF:** The fifth through eighth floors were added onto the building without supporting walls; the heavy equipment from the garment factories was more than the structure could support. ([source](https://en.wikipedia.org/wiki/Rana_Plaza_collapse))

### `REAL-027` — structural_engineering (`ENCYC`)
- **DON'T:** DO NOT place heavy industrial machinery (such as garment-factory equipment) in a commercial or mixed-use building whose structure cannot support those loads.
- **WHEN:** Operating heavy manufacturing or factory equipment inside a multi-story building also housing retail/banking/apartments.
- **WHY:** Industrial equipment imposes loads exceeding the structural capacity of the building, overstressing load-bearing members until global structural failure occurs.
- **PROOF:** The building housed five garment factories, a bank, and apartments... the heavy equipment from the garment factories was more than the structure could support. ([source](https://en.wikipedia.org/wiki/Rana_Plaza_collapse))

### `REAL-033` — structural_maintenance (`ENCYC`)
- **DON'T:** DO NOT permit chronic water penetration onto reinforced concrete structural supports in coastal or beachfront multi-story buildings (such as basement garages under pool decks).
- **WHEN:** Designing, waterproofing, and maintaining coastal reinforced-concrete buildings with pool decks over sub-grade parking structures.
- **WHY:** Persistent water infiltration through concrete slabs penetrates to the internal reinforcing steel, corroding the rebar and causing progressive long-term structural degradation of primary basement supports until sudden collapse occurs.
- **PROOF:** Investigation of the June 24, 2021 partial collapse of Champlain Towers South (12-story Surfside beachfront condo, 98 deaths) identified long-term degradation of reinforced concrete structural support in the basement parking garage under the pool deck from water penetration and reinforcing steel corrosion. ([source](https://en.wikipedia.org/wiki/Surfside_condominium_collapse))

## Tier A — Empirical Failure Modes & Postmortems (9)

### `REAL-038` — capital_allocation_hold_vs_sell (`PRIMARY`)
- **DON'T:** Do not sell a modestly negative-cash-flow property in an appreciating market solely to fund a business or alternative deal unless that venture can out-earn both the monthly cash deficit and the property's combined equity appreciation, principal paydown, and rent growth.
- **WHEN:** Deciding whether to liquidate a good-condition property losing a small amount monthly (e.g., -$100/month) in a growing market (such as South Carolina) with $20k–$30k+ in equity.
- **WHY:** Projecting Year-1 negative cash flow into perpetuity ignores rising rents that push the asset past breakeven, ongoing mortgage principal paydown, and leveraged equity appreciation; selling into a merely breakeven or slower-growing business destroys long-term net worth.
- **PROOF:** David Greene, "How to Handle Negative Cash Flow in Real Estate (Part 2)" -$100/month holding cost vs. $20-30k-to-$100k equity compounding analysis. ([source](https://www.youtube.com/watch?v=yrX4HlM470s))

### `REAL-040` — electrical_safety (`PRIMARY`)
- **DON'T:** DO NOT use uninsulated tools on circuits presumed to be shut off, and DO NOT treat insulated screwdrivers as permission to work on live circuits.
- **WHEN:** Performing maintenance or repairs on residential electrical circuits believed to be de-energized.
- **WHY:** Relying on a single shutoff barrier fails when concurrent human or mechanical lapses occur—such as a lockout failing, someone re-energizing the breaker, a missed isolator, wet footing, and physical startle—making insulated tools an essential redundant layer rather than a substitute for de-energizing.
- **PROOF:** Answer emphasizes avoiding single points of failure: fatal electrocution occurs when multiple lapses align simultaneously (lockout padlock falls off, someone turns breaker back on, isolator switch missed, standing in a puddle, uninsulated screwdriver, and startle). ([source](https://diy.stackexchange.com/a/138368))

### `REAL-041` — market_regime_strategy_fit (`PRIMARY`)
- **DON'T:** Do not demand immediate monthly cash flow from appreciation-market real estate or abandon appreciation assets without evaluating equity rotation, and do not buy appreciation-heavy negatively cash-flowing properties without active earned income to cover holding costs.
- **WHEN:** Investing during high-interest-rate, landlord-crowded regimes or in high-appreciation coastal markets (such as California) where initial cash flow is zero or negative.
- **WHY:** Forcing cash-flow underwriting onto appreciation markets causes investors either to miss millionaire-making equity gains or to run out of liquidity if they lack outside income, whereas matching strategy to regime—sustaining holding costs via active income in appreciation markets and rotating harvested equity into multi-unit cash-flow markets (e.g., Phoenix/Jacksonville)—captures both compounding equity and scalable cash flow.
- **PROOF:** David Greene, "How to Handle Negative Cash Flow in Real Estate (Part 1 & Part 3)" California equity vs. Phoenix (6-7x units) and 2021 BiggerPockets 35%-appreciation survey. ([source](https://www.youtube.com/watch?v=yrX4HlM470s))

### `REAL-044` — rental_financing_heloc (`PRIMARY`)
- **DON'T:** Do not count on expanding or increasing a Home Equity Line of Credit (HELOC) on a property after you move out and convert it to a tenant-occupied rental.
- **WHEN:** Trying to tap additional equity via a HELOC on a property owned outright or with high equity where a tenant resides and you no longer live there.
- **WHY:** Lenders curtail or refuse HELOC limit increases once a property loses owner-occupied primary-residence status, stranding usable equity unless you sell or pursue investment-property refinancing.
- **PROOF:** David Greene, "How to Handle Negative Cash Flow in Real Estate (Part 1)" Elijah South Carolina rental property HELOC case. ([source](https://www.youtube.com/watch?v=yrX4HlM470s))

### `REAL-045` — rental_underwriting_property_tax (`PRIMARY`)
- **DON'T:** Do not underwrite a converted primary-residence rental using your owner-occupied property tax rate.
- **WHEN:** Evaluating whether to rent out or sell a former primary residence (e.g., in South Carolina) after moving out.
- **WHY:** Removing primary-residence status triggers a sharp property tax hike upon conversion to rental classification, which can wipe out thin projected margins and push an otherwise healthy property into negative monthly cash flow.
- **PROOF:** David Greene, "How to Handle Negative Cash Flow in Real Estate (Part 1)" South Carolina 2017 townhouse primary-to-rental tax jump analysis. ([source](https://www.youtube.com/watch?v=yrX4HlM470s))

### `REAL-037` — building_operations_and_safety (`ENCYC`)
- **DON'T:** DO NOT continue occupying or operating upper floors of a building once large structural cracks appear.
- **WHEN:** Immediately after large structural cracks are discovered in a loaded multi-story commercial/industrial building.
- **WHY:** Large visible structural cracks indicate imminent structural failure; failing to evacuate and shut down all occupancy after crack discovery exposes occupants to fatal total collapse within hours or days.
- **PROOF:** On 23 April 2013, large cracks were discovered in the building. The shops and the bank on the lower floors immediately closed, but the... [collapsed on 24 April 2013, with a confirmed death toll of 1,134]. ([source](https://en.wikipedia.org/wiki/Rana_Plaza_collapse))

### `REAL-039` — construction_permitting_and_geotech (`ENCYC`)
- **DON'T:** DO NOT construct multi-story commercial or industrial buildings on the site of a former pond without proper permits.
- **WHEN:** Siting and erecting a multi-story commercial/factory building over a former pond footprint while bypassing permitting.
- **WHY:** Bypassing proper permits eliminates regulatory structural and site-suitability oversight on a compromised former-pond site, allowing unsafe multi-story construction that culminates in catastrophic structural failure.
- **PROOF:** It was constructed in 2006 on the site of a former pond, and was built without proper permits. ([source](https://en.wikipedia.org/wiki/Rana_Plaza_collapse))

### `REAL-042` — real_estate_finance (`ENCYC`)
- **DON'T:** DO NOT rely on high credit-agency risk ratings or above-government yields when buying or holding mortgage-backed securities (MBSes) and collateralized debt obligations (CDOs) backed by high-risk subprime mortgages.
- **WHEN:** During housing bubbles when securitized debt (MBSes, CDOs) offers higher yields than government securities alongside high agency risk ratings.
- **WHY:** High agency ratings and attractive yields conceal the underlying credit fragility of high-risk subprime mortgage pools; when the housing bubble collapses and interest rates rise, widespread borrower delinquencies trigger mass foreclosures and severe devaluation of the housing-related securities.
- **PROOF:** The housing bubble preceding the crisis was financed with mortgage-backed securities (MBSes) and collateralized debt obligations (CDOs), which initially offered higher interest rates (i.e., better returns) than government securities, along with attractive risk ratings from rating agencies. Despite being highly rated, most of these financial instruments were made up of high-risk subprime mortgages. ([source](https://en.wikipedia.org/wiki/Subprime_mortgage_crisis))

### `REAL-043` — real_estate_finance (`ENCYC`)
- **DON'T:** DO NOT underwrite or finance housing-bubble expansion with high-risk subprime mortgages exposed to high interest rates.
- **WHEN:** Late-cycle housing bubbles where high-risk subprime borrowers face elevated or rising interest rates.
- **WHY:** High interest rates combined with a collapsing housing bubble push unprecedented numbers of subprime borrowers into missed repayments and delinquency, setting off mass foreclosures that destroy collateral recovery and devalue mortgage-linked securities.
- **PROOF:** The collapse of the 2000s United States housing bubble and high interest rates led to unprecedented numbers of borrowers missing mortgage repayments and becoming delinquent. This ultimately led to mass foreclosures and the devaluation of housing-related securities. ([source](https://en.wikipedia.org/wiki/Subprime_mortgage_crisis))
