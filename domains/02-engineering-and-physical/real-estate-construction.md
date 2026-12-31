# Real Estate & Construction (`364` constraints)

> Structural collapses, defective materials, liens, zoning & leveraged busts  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (270)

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

### `REAL-129` — crane_panel_rigging (`PRIMARY`)
- **DON'T:** NEVER lift long-span insulated wall panels by threaded bail inserts without verifying full thread engagement on every panel and clearing personnel from the fall zone.
- **WHEN:** When hoisting heavy insulated cold-storage panels (e.g., 490 lb, 49 ft long) 16 ft or higher with a mobile crane using screw-in lifting bails.
- **WHY:** An incompletely threaded lifting bail strips or backs out as soon as crane tension transfers the 490-lb panel weight onto the partial threads, releasing a 49-ft rigid panel vertically onto riggers below.
- **PROOF:** OSHA ConstructCIE Case #118857.015: 490-lb, 49-ft cold-storage panel detached mid-lift at 16 ft from a 55-ton Terex crane because the bail was improperly screwed in, fatally striking an unhelmeted director. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-130` — elevated_panel_staging (`PRIMARY`)
- **DON'T:** NEVER unstrap stacked exterior wall panels on an elevated deck in gusty wind without independent lateral bracing or immediate panel-by-panel tie-off.
- **WHEN:** When staging or unbundling multi-hundred-pound flat exterior wall panels (approx. 250 lb each) on an open second-floor framing deck.
- **WHY:** Cutting the shipping straps converts high-surface-area flat panels into unconstrained sails; a sudden wind gust generates rapid aerodynamic uplift that launches multiple 250-lb panels horizontally, pinning workers or sweeping them off the open deck edge.
- **PROOF:** OSHA ConstructCIE Case #118894.015: Two framing workers unstrapping 250-lb exterior wall panels on a second-floor deck were struck when a wind gust lifted two panels, pinning one and knocking the other to ground level (fractured collarbone and ribs). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-131` — medium_voltage_vault_work (`PRIMARY`)
- **DON'T:** NEVER manipulate loose, unterminated transformer cables inside a 7.6 kV electrical vault while the adjacent main cabinet switch remains energized, even in 17 kV Class 2 gloves.
- **WHEN:** When pulling or positioning new high-voltage cables from transformers toward a main switchgear cabinet energized at ~7.6 kV inside a confined residential electrical vault.
- **WHY:** Heavy cable stiffness and recoil cause handlers to lose grip; if the free end contacts an energized 7.6 kV cabinet top or RA switch, it initiates a high-energy arc flash and delivers direct shock current that defeats glove-only hand protection.
- **PROOF:** OSHA ConstructCIE Case #118873.015: Electrician in a condo vault wearing 17,000V Class 2 Salisbury gloves, FR shirt, and hard hat lost control of a transformer cable, which touched an energized 7.6 kV cabinet top, causing arc-flash burns and hospitalization. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-132` — residential_appliance_grounding (`PRIMARY`)
- **DON'T:** NEVER contact ungrounded sheet-metal appliance exhaust ductwork in a damp crawlspace while troubleshooting a live electric stove without first testing the metal duct for stray voltage.
- **WHEN:** When repairing an electric stove or tracing its metal exhaust vent/duct inside a residential under-floor crawlspace where equipment grounding integrity is unverified.
- **WHY:** A missing equipment ground wire allows an internal stove electrical fault to energize the entire conductive metal exhaust duct casing; touching the energized duct while lying on conductive crawlspace earth completes a low-impedance path to ground.
- **PROOF:** OSHA ConstructCIE Case #118623.015: Electrical services worker repairing a residential electric stove crawled under the house and was fatally electrocuted upon touching the metal exhaust duct whose casing lacked a ground wire and was energized. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-133` — wood_frame_gable_bracing (`PRIMARY`)
- **DON'T:** NEVER hoist and fit an intermediate gable wall between tall, temporarily braced flanking gables during high winds without independent wind-rated lateral stabilization.
- **WHEN:** When erecting multi-gable wood-frame roofs (e.g., positioning a 10x16 ft 2x4 wall between previously erected 30x22 ft gables) under strong wind exposure.
- **WHY:** Tall 30x22 ft framed gables act as massive wind sails; if lateral wind topples one outer gable into the temporary braces of the center gable, it triggers a progressive domino collapse that crushes the framing crew positioned in the middle.
- **PROOF:** OSHA ConstructCIE Case #118869.015: Strong wind blew a 30x22 ft right gable into center gable braces while six framers positioned a 10x16 ft center gable wall, killing two workers and crushing two others. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-134` — site_clearing_utv_operation (`PRIMARY`)
- **DON'T:** NEVER drive an off-road utility vehicle (UTV) without a reinforced steel firewall up inclined trails containing uncleared protruding tree limbs.
- **WHEN:** When operating light off-road UTVs (e.g., Yamaha Rhino 660) uphill on wooded construction or land-clearing trails littered with fallen trees.
- **WHY:** Climbing an incline tilts the front fascia directly into horizontal protruding limbs, and stock UTV plastic/lightweight firewalls lack puncture resistance—allowing rigid branches to spear straight through the firewall into the operator's abdomen.
- **PROOF:** OSHA ConstructCIE Case #118621.015: Worker driving a Yamaha Rhino 660 uphill while clearing fallen trees on a wooded park trail was fatally impaled in the stomach when a protruding tree limb pierced the front firewall. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-135` — tank_floating_roof_jacking (`PRIMARY`)
- **DON'T:** NEVER support or lift an industrial tank's interior floating roof using shop-fabricated or employee-designed jack stands lacking engineered load ratings.
- **WHEN:** When performing structural or bottom maintenance beneath a refinery storage tank's floating roof inside a permit-required confined space.
- **WHY:** Unengineered field-fabricated jack stands fail unpredictably under concentrated floating-roof dead loads and eccentric shear; when a stand buckles, heavy steel load-bearing plates (e.g., 24x24 in, 50 lb) violently eject inside the confined tank.
- **PROOF:** OSHA ConstructCIE Case #117915.015: Boilermaker in a refinery tank farm was killed when an employee-designed/fabricated jack stand lifting a tank floating roof broke, launching its 24x24-inch, 50-lb steel top plate into his face. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-136` — trench_hydraulic_shoring (`PRIMARY`)
- **DON'T:** NEVER enter a deep excavation shored by a hydraulic brace system if any manufacturer-specified restraining chains are omitted or disconnected.
- **WHEN:** When working inside deep utility excavations (e.g., 16-ft trench with a 20x20-ft trench box) supported by hydraulic Megabrace shoring systems.
- **WHY:** Hydraulic braces rely on positive mechanical restraining chains as fail-safe arrestors; without all required chains (e.g., 12 chains on a 3M Megabrace), any hydraulic pressure loss or mechanical slip drops multi-ton steel support beams straight onto workers.
- **PROOF:** OSHA ConstructCIE Case #117799.015: Groundforce Shorco 3M Megabrace system in a 16-ft steam manhole excavation collapsed because 12 manufacturer-required restraining chains were not installed, striking one worker and pinning another under a support beam. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-137` — commercial_wire_pulling (`PRIMARY`)
- **DON'T:** NEVER feed or pull wire with a fish tape near unenclosed 480V electrical cabinets without first deenergizing and locking out the power source.
- **WHEN:** When pulling conductors with fish tape during commercial building rehabilitation in the immediate vicinity of open or unenclosed 480V distribution cabinets.
- **WHY:** Spring-coil fish tape naturally whips, curls, and retains kinetic memory as it exits conduit; near unenclosed 480V live busbars, even momentary contact bridges 480V to ground or between phases, igniting a severe arc flash.
- **PROOF:** OSHA ConstructCIE Case #117789.015: Electrician pulling wire with fish tape near unenclosed, energized 480V commercial cabinets triggered an arc flash upon 480V contact, resulting in hospitalized third-degree arm burns. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-138` — overhead_utility_pole_replacement (`PRIMARY`)
- **DON'T:** NEVER cut or strip hardware from a utility pole solely because secondary lines are de-energized while overhead primary conductors remain live at 21 kV.
- **WHEN:** When removing wires and equipment from a deteriorating utility pole during pole-replacement work in a residential distribution corridor.
- **WHY:** Distribution poles carry distinct circuits on shared structures; de-energizing the low-voltage secondary service creates a false sense of safety while adjacent 21 kV primary lines remain lethal to direct cutting or contact.
- **PROOF:** OSHA ConstructCIE Case #117429.015: Electrical worker stripping a deteriorating pole after secondary lines were de-energized cut into a still-energized 21 kV primary line, suffering severe shock and hand burns requiring aerial rescue. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-139` — commercial_lighting_retrofit (`PRIMARY`)
- **DON'T:** NEVER strip live 227V/277V lighting conductors with non-insulated wire strippers during fixture retrofits on multiemployer job sites.
- **WHEN:** When replacing commercial fluorescent troffers (e.g., 2x4 fixtures) with LED assemblies on 227V/277V commercial lighting branch circuits.
- **WHY:** Commercial lighting circuits operate well above 120V phase-to-ground and are often kept live across multiemployer floors; biting through insulation with bare metal wire strippers creates direct skin-to-conductor contact across 227V.
- **PROOF:** OSHA ConstructCIE Case #117191.015: Electrician swapping a 2x4 fluorescent assembly for a 2x2 LED fixture at a multiemployer site was fatally electrocuted while holding non-insulated wire strippers to strip a live 227V wire. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-140` — site_trailer_towing_safety (`PRIMARY`)
- **DON'T:** NEVER drive a work truck away with an attached equipment trailer without visually clearing the trailer bed of personnel and pinning the loading ramps.
- **WHEN:** When wrapping up end-of-day tool loading onto flatbed or utility trailers (e.g., Marksman trailers) hitched to site trucks at residential jobsites.
- **WHY:** Unchecked departure while a crew member stands on the deck and unpinned ramps swing loose causes the cornering force to eject the worker off the elevated bed onto pavement while the unlatched trailer structure strikes their head.
- **PROOF:** OSHA ConstructCIE Case #117574.015: Foreman drove a work truck around a corner without checking a Marksman trailer or pinning its ramps, ejecting a loading laborer 13 ft to blacktop where the trailer struck his head (skull fracture, brain swelling). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-141` — rooftop_weatherhead_clearance (`PRIMARY`)
- **DON'T:** NEVER inspect, measure, or traverse a residential roof perimeter near the electrical weatherhead without maintaining clearance from uninsulated service-drop lines.
- **WHEN:** When accessing a residential rooftop—even solely for pre-bid scope inspection or measurement—near overhead electric service drops.
- **WHY:** Overhead service conductors terminating at residential weatherheads are frequently uninsulated or weather-degraded and remain continuously energized by the utility, turning routine tape-measure or visual roof surveys into shock events.
- **PROOF:** OSHA ConstructCIE Case #120362.015: Roofing estimator inspecting a residential rooftop to scope work contacted energized, uninsulated electric power lines at the weatherhead and was hospitalized for electric shock. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-142` — transmission_line_grounding (`PRIMARY`)
- **DON'T:** NEVER remove a protective grounding lead from an electrical transmission line using gloved hands instead of the required live-line hot stick.
- **WHEN:** When working from an elevated aerial lift to detach grounding leads from high-voltage transmission conductors.
- **WHY:** Removing a grounding jumper exposes the worker to induced voltage, step/touch potentials, or line re-energization transients that exceed rubber glove ratings or bridge cuffs, bypassing the air-gap isolation a hot stick provides.
- **PROOF:** OSHA ConstructCIE Case #116744.015: Electrical worker in an aerial lift attempting to remove a grounding lead from a transmission line with gloved hands rather than the provided hot stick suffered a fatal electrical shock through his gloves. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-143` — industrial_electrical_demolition (`PRIMARY`)
- **DON'T:** NEVER cut large-gauge copper feeders inside an uncovered electrical panel with a rotary grinder/cutting wheel unless all upstream power is disconnected and locked out.
- **WHEN:** When dismantling or salvaging heavy industrial equipment wiring from open electrical panels in closing or decommissioned facilities.
- **WHY:** A spinning metallic cutting wheel or severed heavy-gauge copper strands simultaneously bridge energized conductors across different phases inside an open panel, triggering an explosive phase-to-phase arc flash and thermal blast.
- **PROOF:** OSHA ConstructCIE Case #121644.015: Supervisor used a battery-powered grinder with a cutting wheel on large-gauge copper wiring in an uncovered, energized factory panel, shorting live phases and causing a phase arc-flash explosion that severely burned three workers. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-144` — plumbing_pressurized_piping (`PRIMARY`)
- **DON'T:** NEVER install push-to-connect couplings onto a corroded boiler relief valve while the tank remains hot and pressurized, even in full FR PPE.
- **WHEN:** When modifying or redirecting discharge piping on an existing, corroded hot-water boiler tank that has not been cooled and depressurized.
- **WHY:** Insertion force or lateral torque on the coupling fractures the corroded boiler top or valve neck, releasing scalding pressurized water that penetrates beneath protective gloves, shoes, and FR pants across the torso and limbs.
- **PROOF:** OSHA ConstructCIE Accident ID 117029.015: plumber wearing safety glasses, protective gloves, protective shoes, and fire-resistant pants installed a SharkBite coupling onto a boiler release valve; the corroded top of the boiler unit and pipe came off, causing 2nd-degree burns across 20% of his body. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-145` — plumbing_demolition_sawing (`PRIMARY`)
- **DON'T:** DO NOT cut mechanically stressed or unsupported copper piping in place with a cordless reciprocating saw without relieving pipe tension first.
- **WHEN:** During residential or commercial plumbing rehabilitation when cutting out existing gate valves or tied-in copper supply lines under residual stress.
- **WHY:** As the kerf deepens, stored bending or axial stress pinches the reciprocating blade or snaps the pipe against the stroke, converting stored pipe tension into violent sawblade kickback toward the operator's leading wrist.
- **PROOF:** OSHA ConstructCIE Accident ID 120287.015: plumber cutting copper pipes with a Ridgid R8642 Gen5X cordless reciprocating saw to swap gate valves for ball valves suffered violent blade kickback from a stressed copper pipe, causing a hospitalized deep left wrist laceration. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-146` — concrete_pump_stabilization (`PRIMARY`)
- **DON'T:** NEVER deploy concrete pump truck outriggers onto unverified subgrade or undersized cribbing before extending the boom for a pour.
- **WHEN:** When setting up a boom-mounted concrete pump truck on unpaved, backfilled, or unassessed parking-lot subgrades to pour slab or pavement.
- **WHY:** Boom extension and slurry pumping concentrate peak dynamic bearing loads onto the pouring-side outriggers; inadequate soil bearing capacity or cribbing causes sudden outrigger punch-through, overturning the truck and swinging the steel boom onto the hose crew.
- **PROOF:** OSHA ConstructCIE Accident ID 116346.015: during a multiemployer parking lot pour, pouring-side outriggers sank into inadequate ground and cribbing, tipping the concrete pump truck and fatally striking the end-hose operator in the head and shoulder with the steel boom. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-147` — structural_steel_staging (`PRIMARY`)
- **DON'T:** DO NOT land or stage bundled steel materials on upper-floor metal decking that has not been permanently fastened and engineered for the point load.
- **WHEN:** On multi-story steel erection sites where crews are working at grade below elevated floor bays with newly laid or temporary decking.
- **WHY:** Unsecured decking sheets lack shear attachment to the structural framing and slide or buckle under concentrated pallet loads, collapsing straight through the bay and dropping tons of steel onto workers staging materials below.
- **PROOF:** OSHA ConstructCIE Accident ID 117233.015: a 2,340-lb pallet of 144 vertical 2-inch angle iron posts placed on unsecured second-floor decking fell through onto two steel erectors working at grade, killing one and injuring the other. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-148` — electrical_diagnostics_arc_flash (`PRIMARY`)
- **DON'T:** NEVER probe the energized power-supply side of a malfunctioning 480V circuit breaker with standard multimeter leads without full arc-flash PPE and voltage-rated procedures.
- **WHEN:** When troubleshooting a tripped or non-functioning high-voltage industrial panel circuit breaker (such as a 480V 50A feeder) while energized.
- **WHY:** The supply-side terminals sit upstream of the breaker's overcurrent trip element and carry full available fault current; any probe contact or lead fault initiates an unmitigated arc flash that vaporizes the test leads and burns exposed hands.
- **PROOF:** OSHA ConstructCIE Accident ID 115739.015: highway worker probing the power-supply side of a malfunctioning 480V 50A ITE breaker in an emulsion tank panel with an Extech 430 multimeter without PPE triggered an arc flash that burned the test leads and hospitalized him with finger burns. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-149` — abrasive_wheel_grinding_ppe (`PRIMARY`)
- **DON'T:** DO NOT power on a stone-wheel tile grinder without wearing a full face shield in addition to eye protection, even before contacting the workpiece.
- **WHEN:** During interior tile finishing or masonry grinding whenever starting up a handheld grinder fitted with a stone abrasive wheel.
- **WHY:** Hidden micro-fractures or centrifugal flaws in a stone grinding wheel cause catastrophic disintegration immediately at no-load spin-up before cutting begins, launching high-velocity shrapnel straight into the operator's unprotected face.
- **PROOF:** OSHA ConstructCIE Accident ID 114588.015: an interior tile worker turned on a tile grinder and the stone wheel exploded before any work began; lacking a face shield, he suffered a severe facial laceration requiring hospital admission and stitches. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-150` — aerial_lift_high_voltage (`PRIMARY`)
- **DON'T:** NEVER pull aerial cable strand from a non-insulating bucket truck in proximity to overhead high-voltage electrical transmission lines.
- **WHEN:** When installing aerial telecom or cable strand near energized overhead transmission corridors where foliage or obstructions can snag the line.
- **WHY:** A non-insulating boom removes dielectric isolation to ground; any sudden upward arm movement—including an involuntary reflex when snagged strand hangs in trees—bridges the clearance to transmission voltage and causes fatal electrocution and ignition.
- **PROOF:** OSHA ConstructCIE Accident ID 114328.015: a cable TV installer pulling strand from a non-insulating bucket truck threw up his hands in frustration when strand snagged in trees, contacting high-voltage transmission lines and catching fire in a fatal electric shock. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-151` — crane_rigging_powerline_clearance (`PRIMARY`)
- **DON'T:** NEVER use bare or gloved hands instead of non-conductive tag lines to stabilize a crane-suspended metal pole near energized distribution lines.
- **WHEN:** During crane removal or setting of conductive streetlight poles, columns, or long steel members within swinging radius of overhead medium-voltage lines.
- **WHY:** Once unbolted from its foundation plate, a suspended metal pole rotates unpredictably and can breach air-gap clearance (triggering arc-over at ~6 ft on 12.5 kV), energizing the pole and routing fault current directly through the guiding worker to ground.
- **PROOF:** OSHA ConstructCIE Accident ID 114557.015: an electrical worker hand-stabilizing a crane-lifted metal streetlight pole was hospitalized for shock and burns when the pole rotated to within ~6 feet of a 12.5 kV distribution line, triggering an arc flash through his body to ground. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-152` — electrical_panel_enclosure_safety (`PRIMARY`)
- **DON'T:** DO NOT remove or reinstall conductive panel covers over live busbars in an energized electrical panel.
- **WHEN:** During commercial renovation or electrical estimating when opening panel sections to measure wire lengths or closing them back up without de-energizing upstream power.
- **WHY:** If a metal dead-front or upper panel cover fails to seat cleanly on its lip or tabs, gravity drops the conductive sheet directly onto exposed energized busbars inside the enclosure, creating a dead short and violent arc flash directly in front of the worker's face.
- **PROOF:** OSHA ConstructCIE Accident ID 114510.015: an electrician measuring wire at an office renovation tried to replace an energized panel's upper cover; it failed to seat, fell into energized equipment, and caused an arc flash resulting in hospitalized 1st and 2nd degree facial burns. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-153` — sheet_metal_wind_powerlines (`PRIMARY`)
- **DON'T:** NEVER pass or receive long conductive sheet-metal flashing outdoors near energized overhead power lines under gusty or unmonitored wind conditions.
- **WHEN:** When handing up roof flashing, trim, or sheet metal from ground to elevated work zones adjacent to overhead utility lines (such as 19 kV feeders).
- **WHY:** Flat sheet-metal flashing acts as an aerodynamic sail with high surface-area-to-weight ratio; a sudden wind gust overpowers manual grip and whips the conductive edge directly into the overhead phase conductor.
- **PROOF:** OSHA ConstructCIE Accident ID 111441.015: a sheet metal worker receiving metal flashing from a coworker on the ground was shocked and hospitalized for two or more days when a gust of wind blew the flashing into an energized 19 kV overhead power line. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-154` — electrical_confined_crawlspace (`PRIMARY`)
- **DON'T:** NEVER trace or handle known energized 277/480V conductors inside an above-ceiling crawlspace accessible only through a restricted hatch.
- **WHEN:** During commercial or hospital ceiling rough-in and diagnostics when conductors have already tested live inside cramped overhead chases with small access hatches.
- **WHY:** Contacting 277/480V inside a tight crawlspace causes immediate loss of consciousness, while live power blocks firefighters and EMTs from entering for rescue (~10-minute shutdown delay) and an 18-inch hatch severely delays medical extraction.
- **PROOF:** OSHA ConstructCIE Accident ID 115601.015: a superintendent tracing known-live 277/480V lighting lines in a hospital above-ceiling crawlspace was shocked unconscious; firefighters and EMTs were delayed ~10 minutes waiting for power shutdown before extracting him through an 18-inch hatch, resulting in ~1 month hospitalization. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-155` — ladder_access_geometry (`PRIMARY`)
- **DON'T:** NEVER use an A-frame ladder shorter than the ceiling height or jump off a ladder's top cap to enter an overhead attic hatch.
- **WHEN:** When accessing residential or commercial attic equipment (such as HVAC units) where the floor-to-hatch height exceeds the safe standing height of the available stepladder.
- **WHY:** Launching upward from the top cap eliminates three-point contact and destabilizes the A-frame; if the climber wedges in the tight attic opening without footing beneath them, slipping free causes an unarrested full-height fall to the floor.
- **PROOF:** OSHA ConstructCIE Accident ID 108989.015: an HVAC tech used a 10-ft Type IA A-frame ladder for a 12-ft residential attic entry, jumped from the top cap into the opening, became wedged, slipped out, and fell 12 feet to the floor, suffering a hospitalized head laceration. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-156` — telehandler_improvised_scaffolding (`PRIMARY`)
- **DON'T:** NEVER ride telehandler forks or stand on loose planks laid across fork blades as an improvised elevated work platform.
- **WHEN:** During residential framing or exterior trim tasks (such as removing roof outriggers) when elevated ~15 feet without an engineered, fork-pinned personnel basket.
- **WHY:** Unsecured planks resting on smooth steel forks offer zero guardrail restraint and zero anti-tip anchoring; any machine jerk or backward creep shifts the worker's foot past the fork blade onto the cantilevered plank tip, flipping the plank immediately.
- **PROOF:** OSHA ConstructCIE Accident ID 113362.015: a framing worker riding a JLG G10-55A telescopic forklift stood on two loose roof planks laid across the fork blades; when the forklift backed up and jerked, he stepped past the blade, tipping the plank 15 feet and fracturing his left femur, both arms/wrists, and back. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-157` — concrete_pump_hose_whip (`PRIMARY`)
- **DON'T:** NEVER stand inside the whip radius or hold an unrestrained concrete pump end-hose when resuming pumping after downtime or a suspected line blockage.
- **WHEN:** During concrete boom-truck placement when restarting slurry flow through a 4-to-5-inch rubber delivery hose after a pump pause or line clog.
- **WHY:** Trapped compressed air and hydraulic pump pressure build upstream of a concrete plug; the instant the blockage clears, stored energy vents into the flexible rubber end-hose, causing violent multi-directional whip strikes capable of severe head and clavicle trauma.
- **PROOF:** OSHA ConstructCIE Accident ID 115727.015: while pouring a concrete parking structure, resuming pumping after downtime cleared a clog in a 4–5 inch rubber boom hose, which whipped violently into the hoseman's head and whipped back to fracture his right clavicle/shoulder. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-158` — trench_pipe_rigging (`PRIMARY`)
- **DON'T:** NEVER release track-hoe chain tension on a heavy suspended or guided pipe while a worker is in the trench aligning it.
- **WHEN:** During utility trench installation when fitting heavy drain pipes (e.g., 2,000 lb) into manholes using excavator chains.
- **WHY:** Releasing chain tension transfers the unseated pipe's 2,000-lb weight and eccentric moment directly into an uncontrolled lateral swing inside a confined trench, crushing workers against the trench wall or manhole.
- **PROOF:** OSHA ConstructCIE #108784.015: track hoe operator released chain tension guiding a 2,000-lb drain pipe into a manhole, swinging the pipe into the trench worker and causing a pelvis fracture and bladder rupture. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-159` — roof_anchor_installation (`PRIMARY`)
- **DON'T:** NEVER step onto an unprotected residential roof to install the primary fall-protection anchor plate without interim tie-off or access protection.
- **WHEN:** During the initial setup phase of residential roof installation before permanent roof anchors are fastened.
- **WHY:** Installing the anchor plate requires bending, driving fasteners, and shifting weight on an unguarded pitched deck with zero arrest system connected, turning the setup step itself into an unmitigated fatal fall.
- **PROOF:** OSHA ConstructCIE #108517.015: residential roofing worker fell to his death while installing the roof anchor plate before connecting his fall protection system. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-160` — harness_tieoff_continuity (`PRIMARY`)
- **DON'T:** NEVER unclip a harness O-ring from its lifeline or anchor—even briefly—to extend reach for tools or sheathing on an elevated roof.
- **WHEN:** During residential roof sheathing, framing, or repair work at height (e.g., second-story 19-ft eave height) while wearing a personal fall arrest system.
- **WHY:** Detaching the O-ring clip eliminates 100% of fall-arrest continuity at the exact instant the worker shifts center of gravity outward to reach an item, converting a minor slip into an unarrested drop onto concrete.
- **PROOF:** OSHA ConstructCIE #108668.015: worker adding roof sheath removed his harness O-ring clip to reach an item, falling 19 feet from a second-story roof onto concrete and fracturing his elbow and ankle. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-161` — scaffold_overturning_moment (`PRIMARY`)
- **DON'T:** NEVER lean over the guardrail of a narrow or freestanding 6-foot scaffold to extend lateral reach during exterior finishing.
- **WHEN:** While working on freestanding or low-height scaffolds (e.g., 6-foot exterior plastering scaffolds) adjacent to building facades.
- **WHY:** A scaffold guardrail resists light contact, not cantilevered body weight; leaning past the rail shifts the combined worker-and-scaffold center of mass outside the base footprint, tipping the entire scaffold over.
- **PROOF:** OSHA ConstructCIE #108384.015: exterior plasterer leaned over a 6-foot scaffold guardrail on a nine-story renovation, tipping the scaffold over and falling 5.8 feet onto concrete with two left ankle fractures. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-162` — multiemployer_floor_openings (`PRIMARY`)
- **DON'T:** NEVER leave interior stairway openings unguarded during end-of-day cleanup or trade handoffs on multiemployer construction sites.
- **WHEN:** During multiemployer residential or commercial framing and rough-in phases, especially during end-of-shift cleanup.
- **WHY:** Multiemployer sites diffuse ownership of temporary guardrails while end-of-shift cleanup pulls worker attention downward and backward toward debris, turning unguarded stairwell cutouts into hidden 14-ft drops onto concrete slabs.
- **PROOF:** OSHA ConstructCIE #109638.015: carpenter cleaning up at workday end on a multiemployer two-story residential build fell 14 feet through an unguarded stairway opening onto a concrete floor, suffering serious head injuries. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-163` — unfinished_stairway_material_handling (`PRIMARY`)
- **DON'T:** NEVER carry trays, drywall tools, or bulky materials up or down unfinished stairways lacking completed treads or handrails.
- **WHEN:** During interior finish trades (drywall, painting) moving between floors before permanent stair treads and railings are installed.
- **WHY:** Carrying materials occupies both hands (preventing self-arrest) and occludes downward sightlines over irregular, unfinished stringers or temporary steps, amplifying any misstep into a multi-step tumble.
- **PROOF:** OSHA ConstructCIE #113325.015: drywall and painting worker carrying a tray and materials down an unfinished residential stairway slipped and fell 10 feet, sustaining a fractured clavicle and multiple rib fractures requiring surgery. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-164` — roof_ladder_dismount_skylights (`PRIMARY`)
- **DON'T:** NEVER leave unguarded skylights unprotected near roof fixed-ladder landings or material-transfer routes.
- **WHEN:** During commercial roof renovations involving fixed roof-level ladders and debris or window-material movement across roof tiers.
- **WHY:** A stumble while stepping off a fixed ladder forces immediate reflexive foot placement into the landing zone; an unguarded skylight glazing panel cannot carry dynamic foot impact and shatters into a full-height interior drop.
- **PROOF:** OSHA ConstructCIE #109418.015: window installer moving roof debris stumbled while stepping off a 3-foot fixed ladder and stepped onto an unguarded skylight, which gave way and caused a 23.7-foot fall onto concrete. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-165` — overhead_line_arc_clearance (`PRIMARY`)
- **DON'T:** NEVER maneuver long conductive metal sheets (such as aluminum canopy panels) inside the arc-flash clearance envelope of overhead high-voltage lines.
- **WHEN:** When installing metal roofing, coping, or aluminum canopy cladding near energized overhead distribution or transmission lines.
- **WHY:** Long conductive panels extend the worker's electrical reach and distort local electric fields; even without physical wire contact, bringing the sheet too close ionizes the air gap and triggers a high-energy electric arc through the body to ground.
- **PROOF:** OSHA ConstructCIE #106888.015: worker installing an aluminum sheet on a gas station canopy brought it too close to a high-voltage line, initiating an electric arc causing hand burns and a foot exit wound. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-166` — roof_edge_trim_painting (`PRIMARY`)
- **DON'T:** NEVER lie prone on a roof surface and lean over the eaves edge to paint exterior trim instead of using proper access or fall arrest.
- **WHEN:** When painting exterior fascia, trim, or upper-story eaves on existing multi-story residential buildings.
- **WHY:** Lying flat on a roof creates a false sense of stability while sliding the torso and painting arm past the roof edge shifts center of gravity beyond friction limits, causing an unarrested head-first slide off the eave.
- **PROOF:** OSHA ConstructCIE #107590.015: painter lying down on the roof of a two-story multifamily building and leaning over the edge to paint trim lost balance and fell, sustaining face and arm contusions. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-167` — multiemployer_circuit_verification (`PRIMARY`)
- **DON'T:** NEVER rely on circuit breaker panel labels alone to assume a lighting or branch circuit is de-energized on a multiemployer renovation.
- **WHEN:** During electrical installation or ballast replacement on commercial renovations where multiple trades share panel access.
- **WHY:** Commercial renovations frequently have mislabeled, crossed, or undocumented breaker schedules; trusting panel text without zero-energy testing and lockout leaves the conductor energized and turns ballast wiring into a shock and burn path.
- **PROOF:** OSHA ConstructCIE #106785.015: electrical worker installing a light ballast on a multiemployer commercial renovation assumed the circuit was de-energized based on mislabeled breakers and suffered electric shock and burns. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-168` — low_slope_roof_debris_disposal (`PRIMARY`)
- **DON'T:** NEVER toss tear-off debris directly over an unguarded low-sloped roof perimeter without fall arrest, guardrails, or a debris chute.
- **WHEN:** During commercial reroofing tear-off operations on low-sloped multi-story roofs lacking perimeter guardrails.
- **WHY:** Low-slope roofs lull workers into bypassing fall protection, while throwing heavy trash generates forward torso momentum right at an unguarded edge, turning a misstep or snagged load into a multi-story free fall.
- **PROOF:** OSHA ConstructCIE #106691.015: reroofing worker without fall protection threw trash off an unguarded three-story low-sloped commercial roof and fell 31 feet, suffering brain swelling, a fractured skull, a ruptured left eye, and memory loss. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-169` — vertical_lifeline_fall_clearance (`PRIMARY`)
- **DON'T:** NEVER rely on a vertical lifeline arrest system on low-elevation roofs without verifying total deployment, slack, and elongation distance is less than eave height.
- **WHEN:** When moving lumber or heavy materials near the peak or eaves of low-height commercial roofs (e.g., 14-ft eave height) using vertical lifelines.
- **WHY:** On a 14-ft roof, excess lifeline slack, rope stretch, deceleration-pack deployment, and harness D-ring shift can exceed the total vertical drop distance, causing the worker to hit the ground before the lifeline locks and arrests the fall.
- **PROOF:** OSHA ConstructCIE #106532.015: reroofing worker moving forklift-delivered lumber lost grip, slipped down a one-story commercial roof, and fell 14 feet to the ground despite wearing a harness connected to a vertical lifeline that failed to arrest the fall. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-170` — heavy_truck_haul_path_debris (`PRIMARY`)
- **DON'T:** NEVER drive loaded concrete mixer trucks over un-cleared road or jobsite debris while pour crews are stationed adjacent to the wheel path.
- **WHEN:** During road paving and concrete pour operations where heavy concrete trucks maneuver near ground crews.
- **WHY:** Loaded mixer trucks impose extreme tire casing pressure; striking sharp jobsite debris triggers explosive high-pressure tire blowout that launches rubber and debris shrapnel horizontally into nearby crew chests.
- **PROOF:** OSHA ConstructCIE #106852.015: concrete truck pouring for a road paving project struck road debris, exploding a tire whose debris struck a nearby worker's chest and caused musculoskeletal chest pain and an atrial septal defect (ASD). ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-171` — low_tier_scaffold_planking (`PRIMARY`)
- **DON'T:** NEVER stand or work on overlapping, unsecured metal scaffold planks—even on the first tier under 6 feet—during active masking or plastering.
- **WHEN:** During plastering, lathing, or masking work performed from first-tier metal scaffolds (e.g., ~55 inches above concrete).
- **WHY:** Unsecured overlapping planks creep and separate under lateral foot shear as workers move laterally to mask or lath, opening a sudden gap between planks that drops the worker onto concrete from an elevation often dismissed as safe.
- **PROOF:** OSHA ConstructCIE #106828.015: journeyman plasterer working on the first tier of a metal scaffold with overlapping unsecured planks fell 55 inches when the planks shifted, sustaining multiple rib fractures that proved fatal in the hospital. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-172` — commercial_roofing_perimeter_work (`PRIMARY`)
- **DON'T:** NEVER step outside roof warning lines to secure wet TPO membrane strips over a deck edge without personal fall arrest.
- **WHEN:** During low-slope commercial roofing when fastening or welding wet 6-inch TPO membrane along an unguarded roof deck perimeter.
- **WHY:** Wet TPO membrane has near-zero surface friction, and leaning or reaching over the roof edge places the worker's center of gravity beyond the warning-line buffer so any slip immediately converts into an unobstructed fall off the deck.
- **PROOF:** OSHA Investigation #106542.015: roofer securing a wet, slippery 6-inch TPO membrane over a two-story commercial roof edge outside warning lines without fall protection fell 21 feet, fracturing six ribs, pelvis, and wrist. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-173` — wood_truss_temporary_bracing (`PRIMARY`)
- **DON'T:** DO NOT set consecutive 40-foot roof trusses or straddle installed trusses while relying on single-nail 2x4 top-chord lateral braces and partial-bay web bracing.
- **WHEN:** During crane-assisted wood roof truss erection (4 ft o.c.) before full BCSI-specified diagonal, top-chord, and web bracing is installed across all bays.
- **WHY:** A single 16d nail per end in a lateral 2x4 acts as a hinge rather than a rigid diaphragm, and web bracing limited to the first two end trusses cannot resist lateral wind loads across trusses 3 through 12, causing a progressive domino tip-over when wind strikes.
- **PROOF:** OSHA Investigation #106395.015: setting the 13th 40-foot truss at 4 ft o.c. with only one 16d-nailed 2x4 south top-chord brace and web bracing on only the first two east trusses caused a wind gust to tip trusses 3-12 westward, fatally dropping a straddling worker 14 feet onto concrete. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-174` — mezzanine_metal_decking_leading_edge (`PRIMARY`)
- **DON'T:** NEVER walk or step backward while laying mezzanine metal decking near an undecked bay without clipping your lanyard into a horizontal lifeline.
- **WHEN:** During commercial structural steel and metal decking installation adjacent to open, undecked mezzanine floor bays.
- **WHY:** Positioning and aligning metal deck sheets naturally induces backward footwork away from the sheet edge, eliminating visual awareness of the open structural bay behind the worker so a single backward step drops straight through to the slab below.
- **PROOF:** OSHA Investigation #106625.015: metal decking installer on a commercial mezzanine stepped backward without attaching his lanyard to the horizontal lifeline and fell 18 feet through an undecked portion to the concrete floor, suffering a concussion. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-175` — balcony_guardrail_removal_finishing (`PRIMARY`)
- **DON'T:** DO NOT remove permanent balcony railings to perform trim, labeling, or finish work without first installing temporary edge protection or tying off.
- **WHEN:** During residential remodel or exterior finish work on elevated balconies or decks where existing guardrails obstruct access to columns or trim.
- **WHY:** Workers habituated to the balcony's prior guardrail boundary continue moving near the slab edge under the false spatial expectation of a physical barrier, turning a routine finish task into an unarrested drop onto hardscape below.
- **PROOF:** OSHA Investigation #107374.015: residential builder employee removed balcony railings on a two-story house to label column trim without fall protection and fell 13.75 feet onto stone pavers, fracturing skull, ribs, vertebrae, and collarbone. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-176` — utility_power_line_deenergization (`PRIMARY`)
- **DON'T:** NEVER assume overhead or distribution power lines are de-energized after a grid outage without independent utility switching confirmation and point-of-work verification.
- **WHEN:** During electrical restoration or line repair immediately following a power outage where utility isolation has not been positively verified at the exact work zone.
- **WHY:** Outage conditions frequently leave back-fed circuits, unisolated feeder segments, or automatically or manually reclosed lines energized, so touching conductors without verified isolation and grounding creates an immediate high-voltage fault path through the worker.
- **PROOF:** OSHA Investigation #106457.015: electrical services worker repairing power lines following an outage sustained hospitalized electric shock and electrical burns because the utility company failed to ensure power was switched off at the work location. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-177` — window_installation_exterior_access (`PRIMARY`)
- **DON'T:** NEVER step through an interior wall or window opening onto an unguarded exterior balcony or ledge while carrying tools, nor rely on a window frame for support.
- **WHEN:** During multi-story residential window and millwork installation when accessing the exterior face of a 5-by-7-foot window opening from inside.
- **WHY:** Carrying a loaded tool utility bag shifts the center of mass while stepping over a sill onto an unguarded narrow ledge, and unanchored or freshly set window frames cannot resist dynamic pull loads when balance fails, resulting in an immediate fall.
- **PROOF:** OSHA Investigation #106791.015 (T8CCR 1670(a) serious violation): millwork installer carrying a tool bag stepped from a second-floor condo through a window opening onto an unprotected balcony without fall protection, failed to hold the window frame, and fell 13 feet, fracturing a rib and clavicle. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-178` — mobile_crane_outrigger_exclusion (`PRIMARY`)
- **DON'T:** DO NOT hoist HVAC equipment with a crane whose stabilizers are partially retracted, and NEVER allow ground crew to wait within the boom's tip-over radius.
- **WHEN:** During residential or commercial crane picks (such as setting roof or pad-mounted AC condensers) on site approaches with constrained setup footprints.
- **WHY:** Incomplete stabilizer extension sharply reduces the crane's tipping moment capacity; when the boom and load torque exceed the narrowed outrigger fulcrum, the crane overturns violently onto any personnel waiting near the set zone.
- **PROOF:** OSHA Investigation #109472.015: crane setting an AC condenser at a new residential build tipped over because its stabilizers were not fully extended, dropping the boom onto a waiting worker and fracturing his wrist, shoulder, and multiple ribs. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-179` — high_voltage_bucket_truck_contact (`PRIMARY`)
- **DON'T:** NEVER make simultaneous hand contact with an energized phase conductor and a neutral or grounded line, even when working from an insulated bucket truck.
- **WHEN:** During energized overhead distribution line work (e.g., 7,620V phase conductors) from an aerial bucket lift near neutral conductors.
- **WHY:** An insulated boom only isolates the worker from ground potential; bridging a live phase line with one hand and a neutral line with the other establishes a full phase-to-neutral circuit directly across both arms and the chest, driving amputating current through the torso.
- **PROOF:** OSHA Investigation #106290.015: power-line worker elevated in a bucket truck grabbed a 7,620-volt road phase line with his right hand while his left hand contacted a neutral line, suffering severe burns to hands, arms, and chest and mid-forearm amputation of the left arm. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-180` — steep_slope_post_rain_roofing (`PRIMARY`)
- **DON'T:** NEVER resume work on a steep-pitch roof (such as 10:12) or walk its peak immediately after a rain shower without first tying off to a fall-arrest anchor.
- **WHEN:** During residential re-roofing on steep slopes (10 in 12 pitch) when crews return to the roof immediately after rain passes.
- **WHY:** Residual water film on steep roofing surfaces lowers boot-to-deck static friction below the tangential gravity component on a 10:12 slope, and walking the untied ridge peak leaves zero arrest margin before sliding off the eave onto hardscape.
- **PROOF:** OSHA Investigation #106174.015: roofer returned after rain to a 10-in-12 pitched house roof untied, slipped while walking the peak, and fell 11 feet 9.5 inches onto a concrete patio, sustaining a fatal brain hemorrhage. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-181` — roof_lanyard_snag_management (`PRIMARY`)
- **DON'T:** NEVER unhook your fall-protection lanyard at height to free a lifeline snagged on a roof jack or roof hardware, especially while working over sheet-metal valley tin.
- **WHEN:** During residential roof valley flashing or shingle installation when roof jacks are mounted along the fall-arrest rope's sweep path.
- **WHY:** Disconnecting the lanyard to clear a snag creates a 100% unarrested exposure window at the exact moment the worker leans or pulls to free the taut rope; losing balance drops the worker onto sharp-edged valley tin before sliding off the eave.
- **PROOF:** OSHA Investigation #106097.015: exterior home-improvement worker installing valley tin on a two-story roof unhooked his lanyard because the rope caught on a roof jack, then fell onto the valley tin and 20 feet to the ground, suffering facial and arm lacerations. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-182` — scaffold_ladder_three_point_contact (`PRIMARY`)
- **DON'T:** DO NOT climb a fixed scaffold ladder while carrying a hand tool in one hand or attempt to switch a tool between hands mid-climb.
- **WHEN:** During multi-level masonry, lath, or plaster scaffold access (20+ ft elevations) using fixed vertical scaffold ladders.
- **WHY:** Carrying a trowel reduces climbing contact to three points at best, and transferring the tool from one hand to the other mid-climb forces a momentary two-point or one-foot balance state; any slight weight shift peels the climber backward off the rungs.
- **PROOF:** OSHA Investigation #105536.015: plastering foreman climbing a fixed scaffold ladder to a 20-22 ft third-tier deck while holding a trowel lost his balance while switching the trowel between hands and fell over 20 feet, fracturing his right ankle and left leg. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-183` — powered_gate_control_lockout (`PRIMARY`)
- **DON'T:** NEVER replace control circuit boards or install surge suppressors inside a powered gate operator housing without first isolating and verifying zero voltage on all incoming conductors.
- **WHEN:** During automated gate controller servicing, board swaps (e.g., Q019 to Q400), or surge suppressor retrofits inside metal operator enclosures.
- **WHY:** Gate operator cabinets pack exposed line-voltage supply terminals adjacent to low-voltage control boards within tight grounded metal housings, so live board replacement exposes the technician's hands and tools to lethal line-to-ground contact.
- **PROOF:** OSHA Investigation #106093.015: architectural metalwork employee replacing a Q019 circuit board with a Q400 board and installing an Omni Control surge suppressor inside a powered gate opener contacted exposed energized wires and was electrocuted. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-184` — manual_duct_lift_and_tool_carry (`PRIMARY`)
- **DON'T:** DO NOT hoist heavy HVAC ductwork on dual manual lifts without positively strapping the load to the forks, and NEVER carry rigid hand tools in coverall pockets while rigging overhead loads.
- **WHEN:** During multi-person commercial ductwork hoisting (e.g., 350-lb sections raised with paired manual material lifts) from grade.
- **WHY:** Unstrapped duct sections easily shift off synchronized manual forks if the two lifts rise unevenly, forcing ground workers to dive away; rigid tools stowed in coverall pockets concentrate the impact of a hard fall directly into the hip joint and femur.
- **PROOF:** OSHA Investigation #106558.015: crew raising a 350-lb HVAC duct on two manual lifting devices failed to secure it to the forks; as the duct fell, a worker dodging it landed on a tool inside his coveralls and fractured his femur at the hip joint. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-185` — energized_panel_metal_fish_tape (`PRIMARY`)
- **DON'T:** NEVER feed or pull a conductive metal fish tape through conduit terminating near an energized 480V busbar, and NEVER remove an insulated or work glove to reach into the conduit mouth.
- **WHEN:** During electrical wire-pulling prep inside metal conduit runs entering energized 480V switchgear or busbar enclosures.
- **WHY:** Rigid spring-steel fish tape emerging from a conduit can curl or spring directly onto an exposed 480V busbar, instantly triggering a high-energy arc flash and energizing the tape; removing a glove to bare-hand the tape eliminates barrier protection against thermal and shock injury.
- **PROOF:** OSHA Investigation #105917.015: electrician removed his left glove to reach into a 3.5-ft metal conduit and grab a metal fish line being fed by a coworker; the emerging fish line hit an energized 480-volt busbar, causing an arc flash and second-degree burns to his hand. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-186` — rolling_scaffold_roof_travel (`PRIMARY`)
- **DON'T:** NEVER roll or reposition a mobile scaffold across an existing roof deck without continuous personal fall arrest tie-off.
- **WHEN:** When relocating a rolling scaffold on a commercial roof deck that contains skylights, hatches, or unfinished roof openings.
- **WHY:** Pushing a rolling scaffold diverts visual attention to wheel alignment and overhead clearance while adding horizontal momentum, causing the worker to step backward or sideways into a roof opening and fall onto the interior concrete slab.
- **PROOF:** OSHA Accident Report 106430.015: a construction worker moving a rolling scaffold untied on a one-story commercial roof fell 9 feet through a roof opening onto a cement floor, fracturing his hip and leg. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-187` — demolition_fall_arrest_transition (`PRIMARY`)
- **DON'T:** NEVER unclip or detach a personal fall arrest harness inside a demolition zone before physically reaching a protected safe landing.
- **WHEN:** During elevated interior or exterior structural demolition (such as breaking second-floor concrete with a rivet buster) prior to egress.
- **WHY:** Detaching tie-off while still standing on compromised or debris-strewn demolition decking leaves zero arrest margin during the transition step across unguarded edges or weakened slabs, turning any slip into a free fall.
- **PROOF:** OSHA Accident Report 105800.015: a demolition worker using a rivet buster on a two-story commercial building detached his safety harness before moving to a safe location and fell 16 feet, sustaining a hospitalized concussion. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-188` — manual_wall_panel_rigging (`PRIMARY`)
- **DON'T:** DO NOT walk backward while two-person carrying a prefabricated wood-framed wall panel across ungraded or uneven jobsite terrain.
- **WHEN:** When manually transporting erected or assembled wood frame walls (e.g., 12 ft by 9 ft, ~200 lb panels) across rough residential building pads.
- **WHY:** Walking backward removes visual feedback for ruts, debris, and grade breaks; once the trailing carrier's heel catches, the panel's rotational inertia and 200-pound dead weight pin the fallen worker directly beneath the frame.
- **PROOF:** OSHA Accident Report 108066.015: a residential framer walking backward while carrying a 200-pound, 12-by-9-foot wood frame wall over uneven ground tripped and was pinned under the falling wall, sustaining a back strain. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-189` — scissor_lift_guardrail_bracing (`PRIMARY`)
- **DON'T:** NEVER lean body weight or brace fastening tools against a scissor lift's top guardrail to generate upward or lateral driving force.
- **WHEN:** When installing overhead finishes such as ceiling drywall from an elevated scissor lift at full extension.
- **WHY:** Top guardrails are rated only as passive fall barriers, not structural reaction points for screw-gun pressure plus leaning body mass; concentrated lateral or outward loading snaps or unlatches the rail, ejecting the worker from height.
- **PROOF:** OSHA Accident Report 105879.015: a drywall installer leaning against a scissor lift's top guardrail while screwing ceiling drywall caused the guardrail to break and collapse, resulting in a 34-foot fall onto concrete with head and shoulder fractures. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-190` — interior_material_cart_housekeeping (`PRIMARY`)
- **DON'T:** DO NOT push loaded drywall or material carts along corridors containing trailing floor cords near unguarded slab or wall openings.
- **WHEN:** During interior partition installation on multi-story residential floors where temporary electrical cords cross travel paths near unguarded openings.
- **WHY:** A stacked drywall cart blocks downward sightlines to floor-level wires while adding forward kinetic momentum; snagging a foot on a cord projects the operator forward past the cart directly through the unguarded opening.
- **PROOF:** OSHA Accident Report 106017.015: a drywall worker pushing a loaded cart on a two-story multifamily project tripped over a wire and fell through an unguarded opening, fracturing his spine and scapula. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-191` — sheetrock_cart_securement (`PRIMARY`)
- **DON'T:** NEVER transport 12-foot sheetrock sheets unsecured on a rolling A-frame or flatbed cart over uneven or unfinished floor slabs.
- **WHEN:** When wheeling stacked full-length gypsum boards through multi-story hallways with slab joints, debris, or elevation variations.
- **WHY:** Uneven floor transitions jar the cart casters and tilt the high center of gravity of 12-foot boards past the base footprint; without straps or positive retention, the sheets peel sideways off the cart onto the pusher's lower legs.
- **PROOF:** OSHA Accident Report 106211.015: a worker pushing unsecured 12-foot sheetrock on a cart down an uneven five-story multifamily hallway was struck in the shoulder and leg by falling sheets, fracturing his tibia. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-192` — pitched_roof_debris_staging (`PRIMARY`)
- **DON'T:** NEVER stage loose roofing materials or cutoffs underfoot in active walking lanes on a pitched residential roof.
- **WHEN:** When carrying and placing roofing materials on sloped roofs (such as a 22-degree pitch) without positive perimeter fall protection.
- **WHY:** On a 22-degree slope, loose shingles, underlayment scraps, or fasteners act as low-friction rollers or trip snags directly under shifted load weight, initiating an immediate down-slope slide off the eave.
- **PROOF:** OSHA Accident Report 106626.015: a worker placing material on a 22-degree pitched residential roof tripped on loose roofing material and fell 10 to 12 feet, suffering a compound ankle/leg fracture and fractured hand requiring 2.5 weeks hospitalization. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-193` — handheld_concrete_mixer_lockout (`PRIMARY`)
- **DON'T:** NEVER reach a gloved hand onto a concrete-mixing drill paddle to tighten or adjust it while the drill remains powered or connected.
- **WHEN:** When using a handheld power drill with an attached mixing paddle to batch concrete or mortar and the chuck or paddle loosens mid-mix.
- **WHY:** Work gloves easily snag on paddle flutes or set screws; any accidental trigger bump or residual drive torque winds the glove fabric tightly around the spinning shaft before the operator can pull clear, crushing or amputating fingers.
- **PROOF:** OSHA Accident Report 105691.015: a worker mixing concrete with a handheld Milwaukee power drill reached in to tighten a loose mixing paddle without turning off the tool; his left glove caught in the mixer and amputated his left pinky finger. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-194` — formwork_attached_pour_platform (`PRIMARY`)
- **DON'T:** NEVER stand on an unguarded narrow plank platform hung directly from vertical concrete formwork while holding a live pump-truck hose.
- **WHEN:** During active pumped concrete pours into tall aluminum wall forms (e.g., 12-foot forms) with workers perched on form-mounted 2x8 brackets.
- **WHY:** Fluid concrete hydrostatic pressure and pump-hose surge loads can blow out the bottom form tie or panel; when the form blows out, the shock wave violently shakes any platform cantilevered from the form, throwing the unguarded hose operator off.
- **PROOF:** OSHA Accident Report 107348.015: a worker holding a concrete pump hose on an unguarded 2x8x16-foot platform attached to a 12-foot aluminum form was thrown 11.75 feet onto compacted soil when the bottom of the form blew out. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-195` — elevated_wall_wind_bracing (`PRIMARY`)
- **DON'T:** NEVER stand or leave a tall exterior wood-framed wall unbraced on an elevated deck when wind gusts can load its sheathing or framing plane.
- **WHEN:** When erecting multi-story exterior wood-framed walls (e.g., 10 ft by 20 ft assemblies) on exposed second-floor residential decks.
- **WHY:** A 10-by-20-foot wall presents a 200-square-foot sail area at second-story exposure; even moderate wind gusts generate overturning moment exceeding manual holding capacity, slamming the entire framed assembly backward onto the crew.
- **PROOF:** OSHA Accident Report 105784.015: a worker erecting a 10-by-20-foot second-floor exterior wood-framed wall was struck when a gust of wind blew the wall over, causing multiple fractured spinal vertebrae. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-196` — hvac_furnace_breaker_isolation (`PRIMARY`)
- **DON'T:** NEVER disconnect, pull, or handle metal-clad wiring around a residential furnace cabinet before turning off and verifying the supply breaker.
- **WHEN:** When replacing or servicing HVAC furnace equipment connected to branch circuits routed via metal-clad (MC) cable.
- **WHY:** Metal-clad armor can become energized via damaged internal insulation or miswired bonding, or conceal live conductors exposed during cabinet removal; working hot turns routine mechanical contact into a direct arm-to-ground shock path.
- **PROOF:** OSHA Accident Report 105640.015: an HVAC technician replacing a residential furnace without shutting off the breaker contacted an energized metal-clad cable and was hospitalized with an electric shock to his left arm. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-197` — solar_conduit_roof_recon (`PRIMARY`)
- **DON'T:** NEVER perform pre-installation roof scouting, measurement, or solar conduit layout walkdowns on an unprotected eave without fall protection.
- **WHEN:** During initial rooftop site surveys by electrical or solar crews prior to mounting racking, anchors, or staging installation gear.
- **WHY:** Crews routinely treat quick visual layout walks as exempt from tie-off; looking upward or at roof penetrations while tracing conduit routes removes edge awareness, causing unarrested 15+ foot falls onto hardscape below.
- **PROOF:** OSHA Accident Report 105632.015: an electrical worker scouting a one-story residential roof for solar panel conduit locations without fall protection fell approximately 16.7 feet, sustaining a fractured finger and head lacerations. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-198` — multiemployer_guardrail_removal (`PRIMARY`)
- **DON'T:** NEVER traverse or carry long materials across an upper-story landing whose temporary perimeter guardrail has been removed by another trade.
- **WHEN:** On multiemployer multi-story residential builds where trades temporarily strip stair/landing guardrails for material loading.
- **WHY:** On multiemployer sites, trades assume perimeter protection remains intact; carrying a plank occupies both hands and narrows peripheral vision, leaving zero physical barrier or recovery grip if a foot slips near the stripped landing edge.
- **PROOF:** OSHA Accident Report 105665.015: a worker carrying a plank on a second-story multifamily landing from which a guardrail had been removed fell 15 feet and was hospitalized with a dislocated shoulder. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-199` — ladder_impact_over_uncapped_rebar (`PRIMARY`)
- **DON'T:** NEVER work with hammering or prying tools from an unsecured extension ladder positioned above uncapped vertical concrete rebar.
- **WHEN:** During concrete formwork erection where workers climb portable extension ladders to nail 2x4 panels above exposed foundation or column dowels.
- **WHY:** Hammering imposes lateral reaction forces that kick an untied ladder's base rails out from under the climber; even a modest 13-foot fall directly over uncapped vertical rebar concentrates body weight onto a narrow steel tip, causing impalement.
- **PROOF:** OSHA Accident Report 107073.015: a concrete framer hammering a 2x4 panel from an unsecured extension ladder fell 13 feet when the ladder slid out and was impaled on uncapped rebar below. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-200` — roof_toolbelt_snag_hazard (`PRIMARY`)
- **DON'T:** NEVER reposition or step past stacked roofing material bundles on an unguarded pitched roof while wearing an untethered protruding tool belt.
- **WHEN:** During multi-person reroofing on a two-story structure while turning or stepping around staged shingle/covering stacks, even under direct supervision.
- **WHY:** Loose pouches and hammer loops extend beyond the hip silhouette and catch on shingle bundle corners or strapping during routine turns; the sudden snag arrests stride momentum mid-step and pitches the untied worker headlong off the eave.
- **PROOF:** OSHA Accident Report 109437.015: an untied roofer receiving supervisor instructions on a two-story roof snagged his tool belt on a stack of roofing coverings while repositioning and fell 13.5 feet, fracturing his heel and two lumbar vertebrae. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-201` — roofing_wind_material_handling (`PRIMARY`)
- **DON'T:** NEVER stage, carry, or install unsecured oriented strand board (OSB) sheets on an elevated roof deck during high-wind conditions.
- **WHEN:** When performing residential or commercial roof carpentry and sheathing at elevation (e.g., 18 ft two-story eave heights) in high winds.
- **WHY:** Large flat sheet goods act as aerodynamic sails in wind gusts, turning panels into high-impulse projectiles that can strike workers in the head, induce immediate unconsciousness, and trigger an unarrested secondary fall from the roof.
- **PROOF:** OSHA ConstructCIE #105587.015: High winds blew an OSB panel into a roof carpenter's head, knocking him unconscious and causing an 18-foot fall resulting in orbital and rib fractures and a major liver laceration. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-202` — trench_shoring_shield_clearance (`PRIMARY`)
- **DON'T:** NEVER position a trench shield or box more than 2 feet above the trench floor, especially in rain-saturated or wet soil.
- **WHEN:** When connecting utility pipes or working inside an excavated trench where rainwater has saturated the surrounding soil walls.
- **WHY:** Exceeding the 2-foot maximum bottom clearance leaves the lower toe of the trench wall unsupported; water saturation reduces soil cohesion and increases hydrostatic lateral pressure, causing the lower unshored wall to shear inward beneath the shield and crush workers' lower extremities.
- **PROOF:** OSHA ConstructCIE #103240.015: A trench box set 4.83 feet above the trench bottom in rain-saturated soil failed to contain a lower-wall cave-in, burying a pipefitter's foot and fracturing his ankle. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-203` — high_voltage_ppe_inspection (`PRIMARY`)
- **DON'T:** NEVER perform maintenance on energized high-voltage lines without air-testing and inspecting insulating rubber and leather gloves for pinholes immediately prior to use.
- **WHEN:** When working from an aerial lift on or near energized high-voltage electrical distribution lines.
- **WHY:** Even a microscopic puncture or hole in the thumb of an insulating rubber glove breaks the dielectric barrier at the primary contact point, allowing high-voltage current to arc into the hand and exit through the lower extremities via capacitive or conductive paths to the lift.
- **PROOF:** OSHA ConstructCIE #103140.015: An electrical technician wearing rubber and leather gloves with an undetected hole in the left thumb suffered second-degree electric burns to his left thumb, left thigh, and left lower leg while working from an aerial lift on an energized high-voltage line. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-204` — excavator_suspended_load_hydraulics (`PRIMARY`)
- **DON'T:** NEVER shut off an excavator or leave personnel beneath a raised bucket filled with material, even momentarily when distracted.
- **WHEN:** When operating hydraulic earthmoving equipment over or adjacent to ground crew members near an open trench.
- **WHY:** Hydraulic system valves can fail, leak, or release pressure spontaneously after engine shutdown, causing the suspended bucket and its entire gravel payload to drop abruptly without warning and strike or knock ground workers into the excavation.
- **PROOF:** OSHA ConstructCIE #103300.015: An excavator operator shut off the machine with a gravel-loaded bucket suspended above a worker holding plastic sheeting near a trench; a hydraulic valve failed, dropping the gravel and rear of the bucket onto the worker's back and knocking him into the trench. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-205` — steel_decking_surface_traction (`PRIMARY`)
- **DON'T:** NEVER walk or stand on newly hoisted metal roof decking to tack it in place while residual mill oil or surface ice remains on the panels.
- **WHEN:** When installing crane-hoisted metal decking over open roof joists during cold or wet weather conditions.
- **WHY:** Factory protective oil combined with surface ice creates a near-zero-friction film on smooth steel decking, guaranteeing loss of footing during welding or tacking maneuvers and dropping the worker directly between unbridged joists to the slab below.
- **PROOF:** OSHA ConstructCIE #103279.015: A steel worker tacking metal roof decking coated with both oil and weather-induced surface ice slipped and fell 16 feet between joists onto concrete, suffering wrist and elbow fractures and a head laceration. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-206` — temporary_power_gfci_grounding (`PRIMARY`)
- **DON'T:** NEVER power handheld grinders or rotating tools through an ungrounded extension cord routed across a wet surface without GFCI protection.
- **WHEN:** When operating corded power tools during building renovations on damp or wet concrete or subfloor surfaces.
- **WHY:** Without a ground-fault circuit interrupter to trip on milliamp-level leakage or an intact equipment grounding conductor, surface moisture bridges the ungrounded cord insulation to the wet floor and conductive tool housing, routing incapacitating shock current through the operator.
- **PROOF:** OSHA ConstructCIE #104503.015: A renovation worker operating a grinder on a wet floor via an ungrounded extension cord plugged into a non-GFCI source received a severe electric shock, lost consciousness, and required hospitalization. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-207` — machine_guarding_live_setup (`PRIMARY`)
- **DON'T:** NEVER wear loose clothing such as sweatshirts or allow protruding shaft bolts to remain exposed while setting up or jogging unguarded rotating machinery.
- **WHEN:** When adjusting, threading, or setting up fabrication machinery whose process requires rotating shafts or components to move with guards removed.
- **WHY:** Protruding bolts or set-screws on an exposed rotating shaft act as high-torque snag hooks that catch loose fabric instantaneously, wrapping the garment and pulling the operator's limb into the nip point faster than human reaction time until an overload fuse blows.
- **PROOF:** OSHA ConstructCIE #105012.015: While setting up a chain-link fence fabrication machine with moving unguarded parts, a worker's sweatshirt snagged on a bolt protruding from a rotating shaft, pulling his arm in and fracturing his forearm twice before a blown fuse stopped the machine. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-208` — forklift_attachment_retention_rigging (`PRIMARY`)
- **DON'T:** NEVER use a forklift with a missing fork retention pin, and DO NOT use forks to push posts into the ground while a coworker holds the post.
- **WHEN:** When installing sign posts or performing ground-penetration tasks using mobile rough-terrain or industrial forklifts.
- **WHY:** Without the locking pin seated on the carriage bar, upward or off-axis reaction forces from pushing a post unhook the fork from the mast carriage, causing the heavy steel fork assembly to detach and fall directly onto the ground worker stabilizing the post.
- **PROOF:** OSHA ConstructCIE #103106.015: While a coworker held a sign post and an operator used a forklift to drive it into the ground, a missing fork locking pin allowed the forks to fall off the forklift onto the ground worker, causing hospitalized lip and back injuries. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-209` — wall_opening_housewrap_concealment (`PRIMARY`)
- **DON'T:** NEVER cover unguarded window or wall openings with Tyvek or housewrap without installing rigid guardrails or solid coverings before adjacent roof or scaffold work begins.
- **WHEN:** When working on lower roofs (even low-slope 1:12 pitches while tied off) or platforms adjacent to framed upper-story walls wrapped in weather-resistive barriers.
- **WHY:** Opaque or translucent housewrap stretched taut across framed window openings creates the visual illusion of a solid sheathed wall while providing zero structural resistance, so a worker leaning against the wall falls straight through the concealed void before lanyard slack arrests the drop.
- **PROOF:** OSHA ConstructCIE #103055.015: A tied-off worker on a 1:12 pitch first-story roof leaned against a Tyvek-wrapped second-story wall, did not see an unguarded open window concealed behind the Tyvek, and fell through, fracturing two neck vertebrae and an eye socket. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-210` — fall_protection_lifeline_transition (`PRIMARY`)
- **DON'T:** NEVER use a single-lanyard fall arrest setup that requires unhooking from one lifeline before connecting to the next on icy or slick roof surfaces.
- **WHEN:** When traversing a sloped or elevated commercial roof where black ice is present and workers must transfer between independent lifelines.
- **WHY:** Single-leg tie-off forces 100% disconnection during the exact moment a worker shifts stance and reaches to swap snap hooks, leaving zero fall arrest during a transition where black ice makes sudden foot slip highly probable.
- **PROOF:** OSHA ConstructCIE #102914.015: A roofer on a two-story commercial building slipped on black ice at the exact moment he was attempting to transfer his harness connection from one lifeline to another, falling and sustaining multiple rib fractures and a punctured lung. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-211` — heavy_equipment_loto_hydraulics (`PRIMARY`)
- **DON'T:** NEVER replace linkage pins or service hydraulic plungers on heavy mobile equipment without full lockout/tagout (LOTO) and zero-energy hydraulic isolation.
- **WHEN:** When performing two-person mechanical repairs on front-end loaders or hydraulic actuators inside a maintenance yard or jobsite.
- **WHY:** Without positive LOTO disabling controls and relieving stored hydraulic energy, accidental actuation or pressure cycling drives the plunger instantaneously across the pin bore, shearing or crushing fingers positioned inside the mechanical pinch point.
- **PROOF:** OSHA ConstructCIE #105580.015: While replacing a roll pin on the right plunger of a John Deere 544G front-end loader without LOTO, the hydraulics cycled and caught a worker's left middle finger, causing two fractures. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-212` — extension_ladder_material_carrying (`PRIMARY`)
- **DON'T:** NEVER climb an unsecured extension ladder while carrying roofing materials onto a roof, even at low eave or platform heights over concrete.
- **WHEN:** When accessing a roof deck or elevated work area with an extension ladder footed on a concrete slab or smooth hard floor.
- **WHY:** Carrying materials compromises three-point contact and shifts the climber's center of gravity away from the rails, imparting horizontal kick-out force to an untied ladder base on low-friction concrete; even a 5.5-to-6-foot head-first impact onto concrete causes catastrophic traumatic brain injury.
- **PROOF:** OSHA ConstructCIE #107105.015: A roofer carrying materials up an unsecured extension ladder fell 5.5 to 6 feet onto concrete when the ladder slipped, suffering a skull fracture, subdural hematoma, subarachnoid hemorrhage, and acute blood loss anemia. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-213` — scaffold_platform_load_capacity (`PRIMARY`)
- **DON'T:** NEVER stack full lifts of drywall sheets (e.g., 30 sheets totaling ~2,550 lb) onto a scaffold platform alongside multiple installation and supervisory personnel.
- **WHEN:** When staging heavy finish materials such as 4x8 drywall sheets on multi-worker elevated scaffold platforms.
- **WHY:** Concentrating ~2,550 lb of dead material load plus seven workers' live weight at mid-span exceeds the bending capacity of scaffold planks and center trusses, causing sudden mid-platform structural collapse and simultaneous multi-worker falls.
- **PROOF:** OSHA ConstructCIE #105499.015: A scaffold loaded with approximately 30 sheets of 4x8 drywall (~85 lb each) and seven personnel collapsed at its center over the center truss, dropping three workers 13 feet and hospitalizing two with fractured ankles. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-214` — paving_equipment_live_clearing (`PRIMARY`)
- **DON'T:** NEVER send a worker underneath a running asphalt paver to clear material, and DO NOT actuate paver hopper or gate controls on an assumption of clearance without positive visual and verbal lock-off.
- **WHEN:** When clearing jammed or residual asphalt from beneath a Leeboy Conveyor Paver or similar paving machine during active roadway or field leveling.
- **WHY:** While the paver remains powered in operation mode, the operator's station lacks line-of-sight underneath the chassis; assuming a worker has finished clearing and opening the hydraulic gate crushes limbs trapped between the descending gate edge and the ground.
- **PROOF:** OSHA ConstructCIE #104281.015: A worker clearing old asphalt from beneath a running Leeboy Conveyor Paver had his arm crushed and fractured between the paver's gate and the ground when the coworker returned to the controls and opened the gate assuming he was clear. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-215` — ladder_footing_human_spotter (`PRIMARY`)
- **DON'T:** NEVER rely solely on a coworker holding the base of an unsecured extension ladder set on loose gravel instead of mechanically tying off or staking the ladder.
- **WHEN:** When ascending or descending an extension ladder footed on loose, uncompacted aggregate or gravel surfaces at multi-story sites.
- **WHY:** Loose gravel stones roll like ball bearings under angled ladder feet when descending weight transfers outward; if the human spotter gets distracted or releases grip for even a second, the ladder base shoots backward and drops the climber onto hard ground.
- **PROOF:** OSHA ConstructCIE #102855.015: A roofer climbing down an unsecured extension ladder set on gravel fell and fractured his spine when the coworker holding the ladder failed to maintain his hold and the ladder slipped. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-216` — forklift_aerial_lift_transport (`PRIMARY`)
- **DON'T:** NEVER transport a scissor lift on forklift tines unsecured or attempt to hand-stabilize the load from the ground while it is being moved.
- **WHEN:** When relocating a wheeled scissor lift across a multi-story building site using a forklift instead of driving the lift under its own power or securing it to a rated trailer.
- **WHY:** A scissor lift has a narrow footprint, high center of gravity, and rigid metal base that lacks positive mechanical engagement with bare forklift tines; lateral acceleration or ground unevenness causes it to slip off the forks, and manual stabilization puts workers directly inside its crush and tip-over envelope.
- **PROOF:** OSHA ConstructCIE ID 102560.015 (OSHA Construction Causal #428): an employee attempting to stabilize an unsecured scissor lift being moved by a forklift was struck when the lift slipped off and fell onto him, causing multiple leg, ankle, and upper arm fractures requiring surgical repair. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-217` — excavation_spoil_pile_setback (`PRIMARY`)
- **DON'T:** DO NOT stack excavated spoil piles directly along the rim of an active concrete-forming excavation, even when the cut itself is under 5 feet deep.
- **WHEN:** When carpenters or concrete crews work inside shallow excavations (e.g., 4 feet deep) installing concrete forms near unretained excavated soil along the perimeter.
- **WHY:** Unstabilized spoil placed at the excavation edge adds vertical surcharge weight to the upper wall face and increases the effective collapse height beyond the cut depth; a sudden slump sends loose soil directly onto workers kneeling or bending to set forms, pinning them from waist to head.
- **PROOF:** OSHA ConstructCIE ID 102501.015 (OSHA Construction Causal #429): a carpenter installing Simon concrete forms inside an 11 ft by 22 ft by 4 ft deep excavation was pinned from waist to head and suffered a fractured left hand when an unstable spoil pile along the west edge collapsed into the cut. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-218` — aerial_lift_power_line_clearance (`PRIMARY`)
- **DON'T:** NEVER position or maneuver an aerial lift boom near light pole fixtures without first verifying power line de-energization or enforcing minimum approach clearance.
- **WHEN:** When electrical service workers operate elevated aerial lifts to replace or service outdoor light pole fixtures adjacent to live overhead distribution lines.
- **WHY:** Light poles frequently share right-of-way corridors with energized overhead conductors; while focusing upward or laterally on fixture hardware, small boom or bucket movements breach the air-gap breakdown or contact threshold, creating a lethal current path through the worker and aerial platform.
- **PROOF:** OSHA ConstructCIE ID 102434.015 (OSHA Construction Causal #430): an electrical services worker changing light pole fixtures from an aerial lift moved too close to a live power line, sustaining an electrical shock and third-degree electrical burns requiring hospitalization. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-219` — post_rain_trench_toe_excavation (`PRIMARY`)
- **DON'T:** NEVER send a worker into an unshored trench over 5 feet deep after rainfall to hand-shovel sloughed dirt and sand from the trench floor.
- **WHEN:** When earthwork or residential utility crews clear accumulated mud, dirt, and sand from the bottom of a 7-to-9-foot-deep trench following rain beneath steep or piled overburden.
- **WHY:** Rainwater infiltration saturates soil pores, increases unit weight, and destroys apparent cohesion along the trench wall and overlying spoil bank; excavating sloughed material at the bottom removes passive toe resistance supporting the upper mass, triggering rapid rotational cave-ins that bury workers.
- **PROOF:** OSHA ConstructCIE ID 103598.015 (OSHA Construction Causal #432): a worker using a shovel to clear post-rain dirt and sand in a 5 ft wide, 7.25-to-9 ft deep residential trench was buried up to his hair with both legs fractured when a 14 ft high by 8 ft wide dirt pile above him caved in. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-220` — skid_steer_cab_gear_snag (`PRIMARY`)
- **DON'T:** DO NOT store backpacks or strapped personal gear inside a skid steer cab or retrieve loose bags while the machine is live during an operator handoff.
- **WHEN:** When exiting or entering a skid steer loader during shift or operator handoffs on active multiemployer road or earthwork sites.
- **WHY:** Skid steer travel and lift joysticks sit close to the operator ingress path with minimal physical guarding; loose straps or bags dragged across the cab snag drive levers, imparting immediate hydraulic travel command that lurches the machine forward over the exiting worker's lower extremities.
- **PROOF:** OSHA ConstructCIE ID 102113.015 (OSHA Construction Causal #433): while turning skid steer operation over to a coworker on a road project, a worker retrieved a backpack whose straps caught the controls, causing the loader to lurch forward and run over his foot and leg, fracturing his leg. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-221` — breaker_injection_testing_loto (`PRIMARY`)
- **DON'T:** DO NOT reach inside a breaker panel during injection testing without verifying zero-energy isolation across every bus and compartment you can touch.
- **WHEN:** When electrical technicians perform primary or secondary injection testing on circuit breakers inside multiemployer commercial or industrial electrical panels.
- **WHY:** Testing an isolated breaker module creates a false mental model that the surrounding enclosure is dead; reaching into an unverified or adjacent energized bus section initiates a low-impedance fault across tools, hands, or ionized air, producing an explosive arc flash and severe thermal burns.
- **PROOF:** OSHA ConstructCIE ID 104811.015 (OSHA Construction Causal #434): a worker conducting injection testing of breakers on a multiemployer project reached into a breaker panel that had not been de-energized, triggering an electric arc flash and hospitalized upper-body burns. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-222` — cement_mixer_discharge_guarding (`PRIMARY`)
- **DON'T:** NEVER operate a powered cement mixer with an unguarded bottom discharge or cleanout opening, or place hands near the lower housing while blades rotate.
- **WHEN:** When concrete workers operate portable or stationary cement mixers on commercial construction sites during mixing, discharge, or clearing operations.
- **WHY:** Missing bottom guards expose the high-torque rotating mixing paddles directly at hand height beneath the drum or hopper; gravity-fed mortar and visual occlusion mask the blade sweep radius, pulling fingers into a rigid shear pinch point with the housing rim.
- **PROOF:** OSHA ConstructCIE ID 102015.015 (OSHA Construction Causal #435): a worker operating a cement mixer at a commercial building site caught his hand in an unguarded bottom opening, where the rotating blade lacerated his left index finger and forced amputation at the knuckle. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-223` — temporary_site_fence_bracing (`PRIMARY`)
- **DON'T:** DO NOT leave temporary 8-foot chain-link perimeter fence panels unbraced or unballasted adjacent to active concrete pours or high-traffic work zones.
- **WHEN:** When concrete crews pour slabs, footings, or walls beside tall temporary site fencing on multiemployer construction projects.
- **WHY:** An 8-foot chain-link panel acts as a high-aspect-ratio sail and rigid lever arm with almost no base moment resistance if unbraced; minor wind gusts, concrete hose contact, or ground vibration overturn the full panel without warning onto workers whose attention is locked on the pour.
- **PROOF:** OSHA ConstructCIE ID 101609.015 (OSHA Construction Causal #437): while pouring concrete on a multiemployer project, a concrete worker was struck by an unbraced 8-foot-high chain-link fence that toppled onto him, resulting in a hospitalized fractured left ankle. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-224` — structural_steel_uneven_staging (`PRIMARY`)
- **DON'T:** NEVER land or stage long, narrow structural I-beams on uneven ground without engineered cribbing, dunnage, and lateral tip-over restraint.
- **WHEN:** When steel erection crews set down hoisted wide-flange or I-beams (e.g., 32 ft long, 1,500 lb) onto ungraded or sloped construction surfaces.
- **WHY:** Long I-beams have a high height-to-flange-width aspect ratio and high rotational inertia; resting them on uneven soil concentrates contact at two unstable points, inducing eccentric torque that causes the beam to topple onto its web edge and roll rapidly across the grade.
- **PROOF:** OSHA ConstructCIE ID 105633.015 (OSHA Construction Causal #438): a 1,500-pound, 32-foot-long I-beam that had been set upon uneven ground during five-story commercial steel erection fell and rolled onto a worker's left leg, causing a hospitalized fracture. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-225` — steel_erection_tagline_standoff (`PRIMARY`)
- **DON'T:** DO NOT walk up to a hoisted or newly landed structural steel beam while functioning as a tag liner before rigging tension is released and the beam is stabilized.
- **WHEN:** When tag-line operators guide or approach long structural steel members during crane hoisting and landing operations on multi-story commercial builds.
- **WHY:** Walking inside the beam's length eliminates tag-line angular leverage and places the worker inside the immediate roll and swing envelope; any shift in crane load line tension or ground contact releases stored gravitational potential directly onto the worker's lower legs.
- **PROOF:** OSHA ConstructCIE ID 105633.015 (OSHA Construction Causal #438): a steel-erection tag liner on a five-story commercial project walked directly up to a 1,500-lb, 32-ft I-beam being hoisted and set on uneven ground, and the beam fell and rolled onto his left leg, fracturing it. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-226` — energized_busbar_installation (`PRIMARY`)
- **DON'T:** NEVER install, align, or fasten electrical busbars inside distribution gear while upstream power remains energized.
- **WHEN:** When electrical contractors assemble or modify busbar connections on multifamily residential or commercial construction projects.
- **WHY:** Mechanically maneuvering a rigid, uninsulated metallic busbar near live terminals leaves zero clearance margin; incidental contact creates a direct low-resistance phase-to-phase or phase-to-ground fault, vaporizing metal into an expanding plasma arc flash that burns every worker within the panel blast radius.
- **PROOF:** OSHA ConstructCIE ID 101452.015 (OSHA Construction Causal #439): two electrical workers installing a busbar at a multifamily residential site with power turned on triggered an arc flash when one touched the busbar, injuring both and hospitalizing one for electrical burns. ([source](https://huggingface.co/datasets/lab-flair/constructcie))

### `REAL-231` — earthfill_dam_spillway_hydraulics (`PRIMARY`)
- **DON'T:** NEVER leave an earthfill embankment dam operating with inadequate spillway capacity even when regulatory disputes or hydropower license revocations stall repairs.
- **WHEN:** Managing aging earthfill embankment dams whose spillway discharge capacity fails federal or state storm-routing standards upstream of populated areas and downstream dams.
- **WHY:** An extreme rainfall event drives reservoir levels above the embankment crest, overtopping and breaching the earthfill dam and unleashing a flood wave that overwhelms downstream dams, impacting over 2,500 structures.
- **PROOF:** Grady Hillhouse (Practical Engineering) analyzing the May 2020 Edenville and Sanford Dams forensic investigation along Michigan's Tittabawassee River. ([source](https://www.youtube.com/watch?v=sKeQe7oc2gk))

### `REAL-233` — cantilever_retaining_wall_design (`PRIMARY`)
- **DON'T:** DO NOT extend the main footing of a cantilever retaining wall outward away from the slope like a crane outrigger instead of extending it inward beneath the retained backfill.
- **WHEN:** Designing or pouring the horizontal base footing of a cantilever retaining wall resisting sideways lateral earth pressure.
- **WHY:** Extending the footing inward lets the weight of the retained soil sit directly on top of the footing as a stabilizing counterweight lever; omitting that inward heel sacrifices the backfill's dead weight against overturning.
- **PROOF:** Grady Hillhouse (Practical Engineering) garage dowel-model demonstration in "Why Retaining Walls Collapse" on gravity and cantilever retaining wall mechanics. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-236` — tieback_anchor_grouting (`PRIMARY`)
- **DON'T:** NEVER grout the entire length of a post-tensioned tieback anchor; keep the near-wall unbonded section inside a grease-filled sleeve before curing and hydraulic jacking.
- **WHEN:** Installing active tensioned tieback anchors through drilled retaining wall holes before stressing with a hydraulic jack and locking off at walers or bearing plates.
- **WHY:** Grouting the full borehole bonds the tendon near the wall face so the unbonded length cannot stretch like a rubber band during hydraulic jacking, preventing elastic tension storage against the lock-off nut and wedge washer.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse" explaining bonded vs. unbonded tieback anchor construction and lock-off tensioning. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-239` — retaining_wall_drainage_frost (`PRIMARY`)
- **DON'T:** NEVER build a retaining wall without positive subsurface drainage such as weepholes or collector pipes to prevent groundwater buildup behind the face.
- **WHEN:** Constructing earth-retaining walls in sites subject to rainfall infiltration, groundwater flow, or freezing winter temperatures.
- **WHY:** Trapped water adds substantial hydrostatic pressure on top of soil pressure, and in cold climates freezing water expands with forces nearly impossible to restrain against the wall face.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse" explaining hydrostatic and freeze-thaw pressures on retaining structures. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-240` — retaining_wall_global_stability (`PRIMARY`)
- **DON'T:** NEVER omit global stability analysis when designing tall retaining walls, multi-tiered walls, or walls on poor soils and high-groundwater slopes.
- **WHEN:** Engineering tall, multi-tiered, or groundwater-exposed retaining walls in weak soils where internal wall overturning and sliding checks alone are insufficient.
- **WHY:** Even if the wall itself is structurally sound, the surrounding soil mass can shear along a deep failure plane behind and beneath the wall, carrying the entire wall downslope intact.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse" detailing deep shear planes that bypass retaining walls entirely. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-241` — dam_spillway_hydraulic_modeling (`PRIMARY`)
- **DON'T:** NEVER commit to routing peak spillway discharges through an armored natural scour hole or erosion channel without first verifying flow behavior in a physical hydraulic scale model.
- **WHEN:** Evaluating rapid post-failure spillway reconstruction alternatives under tight flood-season deadlines where reusing a 100-foot scoured chasm looks faster and cheaper than rebuilding a concrete chute.
- **WHY:** When tested at Utah State University, armoring and routing peak flows through Oroville's modified scour hole produced enormous standing waves that rendered the alignment hydraulically infeasible and unsafe.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Rebuilding the Oroville Dam Spillways" describing Utah State University scale-model testing of the discarded "Use the Hole" option. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-242` — dam_spillway_mass_concrete (`PRIMARY`)
- **DON'T:** DO NOT place massive deep scour-hole fills on an aggressive emergency schedule using conventional high-water flowable concrete instead of low-water roller-compacted concrete (RCC).
- **WHEN:** Filling large, deep hydraulic scour voids under a spillway chute on a compressed multi-month construction schedule
- **WHY:** High-water conventional concrete generates excessive heat of hydration and cures too slowly in massive pours, causing severe internal thermal gradients that crack the backfill apart under rapid placement.
- **PROOF:** Practical Engineering (Grady Hillhouse) on Rebuilding the Oroville Dam Spillways (part 3): engineers filled the scoured spillway holes with low-water RCC placed by paving equipment and vibratory rollers so massive volumes could cure rapidly without thermal cracking. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-244` — spillway_emergency_remediation (`PRIMARY`)
- **DON'T:** DO NOT leave vulnerable hillside soils immediately downstream of an emergency spillway weir unarmored without an erosion-resistant apron and an upstream cutoff wall.
- **WHEN:** Designing or retrofitting an emergency overflow weir situated above erodible natural hillside soils and weathered rock
- **WHY:** Spillway overflow scours unprotected hillside soil rapidly, allowing headcut erosion to march upstream toward the concrete weir, undermining its foundation and threatening catastrophic breach.
- **PROOF:** Practical Engineering on Rebuilding the Oroville Dam Spillways (part 4): engineers remediated the Oroville emergency spillway by adding a weir buttress, an RCC apron over vulnerable hillside soils, and a cutoff wall to halt upstream erosion. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-248` — driven_concrete_pile_design (`PRIMARY`)
- **DON'T:** DO NOT size or reinforce driven concrete piles solely for the static service loads of the finished bridge without designing for higher dynamic hammer-driving forces.
- **WHEN:** Specifying cross-sectional dimensions and structural capacity for precast concrete piles driven by impact hammers
- **WHY:** Repeated impact blows from the pile driver subject the concrete shaft to transient stresses far exceeding the finished bridge's dead and live loads, causing undersized piles to crack or shatter during installation before reaching target depth.
- **PROOF:** Practical Engineering (Grady Hillhouse) on Why Bridges Don't Sink (parts 1 & 3): concrete piles must reach up to 30 inches (75 cm) wide because installation hammer forces are much higher than the final superstructure loads they support. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-249` — deep_foundation_geology_bearing (`PRIMARY`)
- **DON'T:** DO NOT rely on a simplified assumption of uniform shallow 'bedrock' across a foundation footprint without accounting for complex geology and shaft skin friction.
- **WHEN:** Designing deep bridge or building foundations in variable alluvial, marine, or riverine subsurface profiles
- **WHY:** Firm bearing strata frequently lie at uneven or uneconomical depths; failing to account for skin friction and variable geology leads to unexpected pile lengths, premature refusal on false layers, or differential settlement.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 2): Grady notes that textbook 'bedrock' is an oversimplification of real subsurface geology and demonstrates via backyard pipe-pile blow-count tests how soil densification and skin friction build capacity to refusal. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-250` — bridge_scour_foundation_design (`PRIMARY`)
- **DON'T:** DO NOT count on post-construction streambed soil elevation for permanent bridge pile skin friction or lateral restraint without designing for long-term hydraulic scour.
- **WHEN:** Designing river or coastal bridge piers, pile caps, and deep foundations exposed to flood currents
- **WHY:** Natural channel migration and turbulence around bridge piers strip away upper streambed soils during floods, eliminating assumed upper-shaft friction and lateral soil support and causing unbraced pile buckling or collapse.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 3): floodwaters and bridge-induced flow changes scour away streambed soil over time, so bridge foundations must be engineered for the post-scour soil profile rather than initial grade. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-251` — lateral_pile_group_design (`PRIMARY`)
- **DON'T:** DO NOT specify an exclusively vertical pile group under a bridge pier or structure that will experience major lateral loads from water flow, ice, vessels, or wind.
- **WHEN:** Designing pile caps and substructures subjected to high horizontal river, ice, boat-impact, or wind loads
- **WHY:** Purely vertical piles cannot mobilize axial shaft resistance against horizontal forces and are forced to resist lateral shear through bending alone, leading to excessive lateral deflection or pile-head failure under impact or flood loads.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 3): when engineers expect serious lateral loads on bridge piers, they incline a subset of piles (battered piles) so axial shaft resistance helps carry horizontal forces. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-253` — driven_pile_obstruction_geology (`PRIMARY`)
- **DON'T:** DO NOT expect blind impact-driven piles to advance straight along design alignment through cobble beds, boulders, or hard subsurface rock lenses.
- **WHEN:** Installing driven foundation piles in glacial till, river alluvium, or strata containing cobbles, boulders, or cemented layers
- **WHY:** Because the pile tip advances blind underground, striking oblique cobbles or boulders deflects the shaft off plumb or stalls driving prematurely, placing the pile outside the pile cap's design eccentricity and reducing axial capacity.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 3): driven piles cannot easily penetrate hard geological layers, cobbles, or boulders and can wander off path underground because operators cannot see where the tip is going. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-254` — drilled_shaft_borehole_stabilization (`PRIMARY`)
- **DON'T:** DO NOT auger an uncased drilled shaft in soft, loose, or water-saturated soils and expect the borehole walls to remain open for rebar and concrete placement.
- **WHEN:** Excavating drilled shafts in soft, cohesionless, or submerged soils beneath rivers or high water tables
- **WHY:** Without a structural casing advanced with or ahead of the auger, saturated soft soils immediately cave inward, collapsing the shaft wall, trapping drilling tools, and fouling the reinforcement zone.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 4): using a transparent saturated polymer-bead soil simulator, Grady demonstrates an uncased augered hole immediately collapsing on itself, requiring a steel casing to hold the walls open. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-255` — underwater_shaft_dewatering (`PRIMARY`)
- **DON'T:** DO NOT assume pumping out a cased underwater drilled shaft extending above the waterline will yield a dry hole safe for free-fall concrete placement.
- **WHEN:** Preparing a cased drilled shaft installed underwater or below a high groundwater table for concreting
- **WHY:** Imperfect bottom seals between the casing toe and surrounding soil allow hydrostatic pressure to force groundwater back into the shaft, creating upward seepage that washes out cement paste if poured as a dry shaft.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 4): Grady shows that even when a casing extends above water and is pumped out, water still leaks in from the bottom around the casing-to-soil seal. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-256` — underwater_tremie_concrete_placement (`PRIMARY`)
- **DON'T:** NEVER drop fresh concrete freely through standing water or pull the tremie pipe discharge end above the rising concrete surface during an underwater shaft pour.
- **WHEN:** Placing structural concrete inside a water-filled drilled shaft or submerged bridge foundation form
- **WHY:** Any exposure of falling or jetting concrete to standing water mixes extra water into the paste, destroying the critical water-to-cement ratio, segregating aggregate, and leaving weak, honeycombed rubble instead of a load-bearing shaft.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 4): pumping bentonite concrete simulant via syringe, Grady shows free-falling mix dilutes and ruins the water-cement ratio, whereas keeping the tremie tip buried displaces lighter water upward cleanly. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-271` — bridge_structural_span_selection (`PRIMARY`)
- **DON'T:** DO NOT specify solid steel or concrete beam/plate-girder bridges for long spans where girder self-weight consumes structural capacity instead of switching to a truss.
- **WHEN:** Selecting the primary structural form for a bridge crossing a wide gap that must support both dead load and roadway or railway traffic.
- **WHY:** As span length increases, solid girders must grow disproportionately deep and massive to resist bending, until their own dead weight uses up nearly all structural capacity and leaves inadequate margin for deck and traffic loads.
- **PROOF:** Practical Engineering ('Every Kind of Bridge Explained in 15 Minutes', part 1) explains that solid beam girders grow so heavy over long spans they can barely hold their own weight, whereas trusses carry load axially in tension and compression. ([source](https://www.youtube.com/watch?v=DX_zkaK5PaI))

### `REAL-272` — embankment_dam_spillway_capacity (`PRIMARY`)
- **DON'T:** NEVER allow an earthfill embankment dam to keep operating with known spillway capacity below severe-storm requirements while owner-regulator disputes stall remediation.
- **WHEN:** Operating an aging earthfill embankment dam during prolonged regulatory disputes or jurisdictional handoffs between federal and state oversight agencies.
- **WHY:** When an extreme rainfall event exceeds the undersized spillway's discharge rate, reservoir water climbs above the dam crest, overtopping the earthen embankment and triggering rapid erosion and catastrophic breach.
- **PROOF:** Practical Engineering ('What Really Happened At Edenville and Sanford Dams?', part 1) details how FERC revoked Edenville Dam's license in 2018 over inadequate spillway capacity; in May 2020 heavy rain overtopped Wixom Lake and breached the dam, causing >$200M damage across 2,500+ structures. ([source](https://www.youtube.com/watch?v=sKeQe7oc2gk))

### `REAL-273` — cascade_dam_flood_routing (`PRIMARY`)
- **DON'T:** DO NOT size or certify a downstream dam's gated and emergency spillways for normal storm inflow alone without accounting for a potential upstream dam breach wave.
- **WHEN:** Evaluating spillway and flood-handling adequacy for dams built in series along the same river basin, such as the Tittabawassee River system.
- **WHY:** An upstream embankment failure releases a concentrated wall of impounded water far larger than natural watershed runoff, overwhelming downstream spillways and causing a cascading multi-dam collapse.
- **PROOF:** Practical Engineering ('What Really Happened At Edenville and Sanford Dams?', part 1) reports that when upstream Edenville Dam failed in May 2020, the resulting flood wave traveled down the Tittabawassee River and quickly overpowered downstream Sanford Dam's gated and emergency spillways. ([source](https://www.youtube.com/watch?v=sKeQe7oc2gk))

### `REAL-275` — fracture_critical_bridge_emergency_shutdown (`PRIMARY`)
- **DON'T:** NEVER delay an immediate 911 emergency shutdown of both highway traffic above and vessel traffic below upon discovering a near-through crack with offset in a primary bridge box beam.
- **WHEN:** Conducting structural inspections on major freight-corridor bridges crossing active navigable waterways.
- **WHY:** A crack extending through nearly an entire primary steel box beam with visible displacement between sides indicates imminent loss of load-carrying integrity, risking sudden collapse onto both vehicles above and ships below.
- **PROOF:** Practical Engineering ('What Really Happened at the Hernando de Soto Bridge?', part 1) recounts how climbing inspectors on May 11, 2021 immediately called 911 to close I-40 (50,000 vehicles/day) and halt hundreds of Mississippi River barges after spotting a near-through box-beam crack with offset. ([source](https://www.youtube.com/watch?v=e8PodEM4Y8g))

### `REAL-277` — arch_bridge_compression_load_path (`PRIMARY`)
- **DON'T:** DO NOT load primary arch-bridge members through perpendicular bending forces instead of channeling dead and live weight axially in compression along the arch curve.
- **WHEN:** Designing curved arch bridge elements, especially with materials whose tensile strength is substantially lower than their compressive strength.
- **WHY:** Perpendicular bending loads introduce tensile stresses into members that perform far better under pure axial compression, creating vulnerability to cracking and structural failure.
- **PROOF:** Practical Engineering ('What Really Happened at the Hernando de Soto Bridge?', part 1) explains that materials are stronger along their axis than against right-angle bending forces that introduce tension, which is why arch bridges transfer weight almost entirely through axial compression. ([source](https://www.youtube.com/watch?v=e8PodEM4Y8g))

### `REAL-278` — suspension_bridge_deck_stiffening (`PRIMARY`)
- **DON'T:** NEVER substitute narrow solid plate girders for open stiffening trusses on a long-span suspension bridge just to reduce construction cost or create a slender ribbon profile.
- **WHEN:** Value-engineering the deck stiffening system of a flexible, long-span suspension bridge across a wind-exposed crossing.
- **WHY:** Removing the open truss cuts torsional stiffness while solid vertical side plates block airflow, generating asymmetric low-pressure vortices whenever the deck twists that amplify oscillations until the suspension cables fail.
- **PROOF:** Practical Engineering ('Why the Tacoma Narrows Bridge Collapsed', parts 1 & 2) documents how financing constraints led designers to swap open trusses for two narrow plate girders on the 1940 Tacoma Narrows Bridge, triggering fatal torsional flutter four months after opening. ([source](https://www.youtube.com/watch?v=mXTSnZgrfxM))

### `REAL-279` — aeroelastic_flutter_vs_resonance (`PRIMARY`)
- **DON'T:** DO NOT verify long-span bridge wind safety solely against periodic vortex-shedding resonance while overlooking self-induced aeroelastic torsional flutter.
- **WHEN:** Analyzing aerodynamic stability of lightweight, slender suspension bridges exposed to steady crosswinds.
- **WHY:** Unlike external vortex-shedding resonance, aeroelastic flutter is self-induced by an aerodynamically unstable deck cross-section: every slight twist shifts low-pressure vortices to drive an even larger opposite twist until structural failure occurs.
- **PROOF:** Practical Engineering ('Why the Tacoma Narrows Bridge Collapsed', part 2) shows that although Tacoma Narrows first exhibited vertical vortex-shedding undulations, its collapse 45 minutes later was driven by self-induced torsional aeroelastic flutter that overstressed the cables. ([source](https://www.youtube.com/watch?v=mXTSnZgrfxM))

### `REAL-280` — bridge_deck_pressure_equalization (`PRIMARY`)
- **DON'T:** NEVER construct a wide, bluff-sided suspension bridge deck without either an aerodynamic profile or longitudinal center gaps to equalize wind pressure across both sides.
- **WHEN:** Detailing the cross-sectional geometry of modern wind-exposed suspension decks to prevent torsional aeroelastic instability.
- **WHY:** A continuous, non-aerodynamic deck traps pressure differentials between windward and leeward edges during small deflections, feeding cyclic lift and torque that sustain violent torsional flutter.
- **PROOF:** Practical Engineering ('Why the Tacoma Narrows Bridge Collapsed', part 2) demonstrates on a physical scale model that cutting a longitudinal slot down the middle of the deck equalized air pressure on both sides and almost completely stopped flutter vibrations. ([source](https://www.youtube.com/watch?v=mXTSnZgrfxM))

### `REAL-282` — slender_structure_wind_damping (`PRIMARY`)
- **DON'T:** NEVER omit vortex-disrupting geometry or dynamic damping hardware on slender wind-exposed structures such as tall chimneys, high-voltage cables, signs, or skyscrapers.
- **WHEN:** Designing slender vertical or cable-supported civil structures where reduced mass and stiffness make wind loads govern dynamic response.
- **WHY:** Without helical strakes, Stockbridge dampers, or tuned mass dampers to break up vortices or absorb energy, periodic wind forces matching the structure's natural frequency build into damaging large-amplitude oscillations.
- **PROOF:** Practical Engineering ('Why the Tacoma Narrows Bridge Collapsed', part 2) cites helical vanes on chimneys to break up vortex shedding, Stockbridge dampers near insulators on power lines and signs, and tuned mass dampers for wind-induced motion in skyscrapers. ([source](https://www.youtube.com/watch?v=mXTSnZgrfxM))

### `REAL-289` — concrete_waterproofing_curing (`PRIMARY`)
- **DON'T:** NEVER treat cured Portland cement concrete as waterproof on its own without dedicated coatings or moisture barriers.
- **WHEN:** Building below-grade footers, water-retaining structures like swimming pools, or exterior decks and bridges exposed to rain.
- **WHY:** Mixing water escapes concrete through microscopic pores during curing, leaving an open capillary network and shrinkage micro-cracks through which groundwater and rainwater continuously seep and leach minerals.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck shows stalactites from efflorescence weeping through a 100-year-old bridge, notes swimming pools still require interior waterproof coats over Portland shells, and reports every buried footer he rips out is wet. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-292` — masonry_rebar_corrosion (`PRIMARY`)
- **DON'T:** DO NOT embed unprotected steel rebar in cut stone or moisture-exposed porous concrete where water can reach the steel.
- **WHEN:** Reinforcing porous masonry, pinning exterior cut stone, or placing steel rebar in wet or coastal concrete structures.
- **WHY:** Water penetrates concrete pores and micro-cracks to rust the embedded steel; corrosion products expand dramatically in volume, exerting internal tensile bursting forces that spall concrete and split stone apart.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck displays corroded, swollen rebar extracted from a 1972 footer, deteriorated bridge undersides, and notes steel rebar used to pin stones at the Acropolis swelled and fractured the stonework. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-296` — concrete_freeze_thaw_durability (`PRIMARY`)
- **DON'T:** DO NOT treat elevated open-air concrete slabs like ground-supported pavement when exposed to de-icing salts and freeze-thaw cycles.
- **WHEN:** Designing, sealing, or maintaining elevated concrete decks, bridges, or suspended slabs in freezing climates with road salt.
- **WHY:** Open-air undersides lose ground thermal mass and freeze faster than grade-supported pavement; absorbed moisture and de-icing salts repeatedly freeze at night and thaw by day, popping off the concrete surface layer by layer.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck shows heavily spalled Pennsylvania highway bridges, explaining that exposed underside air circulation makes bridges freeze faster than road surfaces while road salt accelerates daily thaw-freeze popping. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-299` — concrete_slump_control (`PRIMARY`)
- **DON'T:** NEVER add excess water to push concrete beyond a 4-to-5-inch slump just to make wheelbarrowing and screeding easier.
- **WHEN:** Adjusting ready-mix water at the truck chute on-site before wheelbarrowing and screeding flatwork.
- **WHY:** Adding water past the target 4–5 inch slump dilutes the cement paste and raises the water-to-cement ratio, directly reducing cured compressive strength and leaving extra bleed water that weakens the finished surface.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): While noting the crew added only two gallons to 2.5 yards, The Handyman stresses keeping a 4–5 inch slump because wetter concrete gets weaker as it gets easier to work. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-304` — tower_crane_disassembly (`PRIMARY`)
- **DON'T:** NEVER remove structural tower pins prematurely to speed up disassembly while crane components remain aloft.
- **WHEN:** When disassembling a temporary tower crane on-site before upper components are fully supported or lowered.
- **WHY:** Pulling pins early leaves major crane sections completely disconnected and held only by gravity and loose sliding joints, so picking winds topple the structure—as in the Seattle collapse that killed four people.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) citing the Seattle tower crane collapse where crews prematurely removed tower pins to speed disassembly and wind toppled the disconnected crane, killing four. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-305` — tower_crane_tie_in_assembly (`PRIMARY`)
- **DON'T:** DO NOT attach a tower crane building collar outside the exact manufacturer manual sequence while erecting or climbing.
- **WHEN:** When bolting tower sections together and tying a tower crane into an adjacent building with structural collars.
- **WHY:** Temporary cranes are engineered for worst-case loads only when assembled strictly to spec; failing to properly attach the collar per manual guidelines causes catastrophic collapse—as in the 2008 New York City disaster that killed seven people.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) citing the 2008 New York City crane collapse where crews did not attach the collar according to manufacturer guidelines, killing seven. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-306` — crane_counterweight_configuration (`PRIMARY`)
- **DON'T:** NEVER install a heavier counterweight (e.g., 12 tons instead of 8 tons) by following the wrong assembly manual.
- **WHEN:** When configuring counterweights on a crane whose manual covers multiple models or structural configurations.
- **WHY:** Using the wrong manual puts the crane severely out of balance and overstresses critical connections, causing the slew-ring bolts to fail and the entire boom to break free—as in the 2006 Battersea, England collapse that killed two people.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) citing the 2006 Battersea, England collapse where the wrong manual led to a 12-ton counterweight instead of 8 tons, causing slew-ring bolt failure and killing the operator and a bystander. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-307` — crane_load_chart_planning (`PRIMARY`)
- **DON'T:** DO NOT evaluate lift capacity at the pick point or on a mismatched chart; NEVER lift without checking the furthest hook radius for your exact configuration.
- **WHEN:** When planning or executing lifts involving slewing, luffing, telescoping, traversing, or booming out with specific counterweight, jib, and boom setups.
- **WHY:** Tipping torque is force times distance from the tipping line, so allowable capacity drops proportionally as hook radius increases; checking the wrong configuration or underestimating the furthest radius pushes weight outside the tipping line and overturns the crane.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) spring-scale model demonstration plotting linear force-vs-distance tipping drop and explaining configuration-specific load charts. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-308` — mobile_crane_outrigger_setup (`PRIMARY`)
- **DON'T:** NEVER lift loads rated for outrigger-extended charts when outriggers are retracted due to tight site space.
- **WHEN:** When setting up a mobile crane in cramped construction zones where full outrigger extension is obstructed or skipped.
- **WHY:** Extending outriggers shifts the tipping line outward toward the load and shrinks the tipping lever arm; without outriggers deployed, capacity collapses so drastically the crane can barely hold a fraction of its rated load before tipping.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) garage crane test showing the model held several hundred grams with outriggers extended but could barely support the empty spring scale without them. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-309` — crane_ground_bearing_support (`PRIMARY`)
- **DON'T:** NEVER place crane feet or outriggers directly on loose sand or untested ground without geotechnical bearing checks and crane mats or steel plates.
- **WHEN:** When mobilizing a tower or mobile crane onto unpaved soil or coastal/fill ground prior to hoisting heavy loads.
- **WHY:** Concentrated vertical loads exceed weak soil shear strength, causing soil particles below the base to plunge downward and bulge laterally in a bearing capacity failure—as in the 2012 Vietnam ship-lift collapse that killed five people.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) dowel soil-shear demonstration, loose-sand crane tip-over test, and citation of the 2012 Vietnam collapse that killed five. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-310` — crane_subgrade_drainage (`PRIMARY`)
- **DON'T:** DO NOT rely on compacting clay subgrades or leave crane bearing pads undrained during heavy rainfall.
- **WHEN:** When preparing soil foundations under crane mats in clay-rich earth or operating after multi-day rainstorms.
- **WHY:** Clay resists compaction, and water infiltrating between soil particles pushes them apart and destroys inter-particle friction, triggering sudden bearing capacity failure unless replaced with free-draining crushed rock—as in the 2013 Brazil World Cup Stadium collapse.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) citing the 2013 Brazil World Cup Stadium roof-lift collapse from rain-weakened soil bearing failure. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-311` — tower_crane_wind_weathervaning (`PRIMARY`)
- **DON'T:** NEVER leave a tower crane locked or unable to weathervane freely into the wind when storms approach.
- **WHEN:** When securing an idle tower crane before severe thunderstorms or high-wind events.
- **WHY:** Tower cranes are engineered to withstand high design wind speeds only when free to weathervane with the wind; locking or failing to release slew brakes exposes the boom broadside to storm gusts—as in the 2019 Dallas collapse where a non-weathervaning crane fell while an adjacent weathervaning crane survived.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) analyzing the 2019 Dallas thunderstorm collapse where two cranes pointed differently and only the non-weathervaning crane failed, killing one. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-312` — heavy_lift_wind_loading (`PRIMARY`)
- **DON'T:** DO NOT omit wind loading on slender steel assemblies or hoist near 97% rated capacity when winds are blowing.
- **WHEN:** When lifting large structural steel trusses or roof sections that look slender and operate close to chart limits in wind.
- **WHY:** Even open steel trusses catch substantial wind, adding roughly 15% extra vertical hook load plus severe horizontal side-loads that cranes cannot resist—exceeding the slim margin at 97% capacity, as in the 1999 Miller Park collapse that killed three workers.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) leaf-blower steel-truss test showing ~15% added load and citation of the 1999 Miller Park 510-ton lift collapse at 97% capacity. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-313` — crawler_crane_wind_operations (`PRIMARY`)
- **DON'T:** NEVER lay down a crawler crane boom or continue maneuvering in high winds exceeding load-chart wind limits.
- **WHEN:** When booming down or laying down a crawler crane in windy urban conditions despite electronic LMI safeguards.
- **WHY:** Lowering the boom shifts the load geometry into high-torque configurations while high winds impart unrated horizontal and overturning forces that electronic overload lockouts cannot always arrest—as in the 2016 Manhattan crawler crane collapse.
- **PROOF:** Practical Engineering ('Why Cranes Collapse', Grady) citing the 2016 Manhattan crawler crane collapse while being laid down in high winds, killing one and injuring several. ([source](https://www.youtube.com/watch?v=LxdjSG5IFds))

### `REAL-318` — flat_roof_vinyl_siding_tie_in (`PRIMARY`)
- **DON'T:** NEVER assume vinyl siding terminates flush against the roof surface or block off a finger-width gap underneath it without removing the siding to flash behind it.
- **WHEN:** Tying a flat roof membrane into an exterior wall clad with vinyl siding, especially above an entrance or lower living space.
- **WHY:** Vinyl siding that appears to sit on the roof often hides a finger-width gap underneath; failing to pull the siding and run membrane and new metal flashing up behind it lets water drip behind the wall-to-roof joint and leak down into front entrances.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' diagnosed a leak dripping down a two-story front entrance where vinyl siding had a finger-width gap above the roof, requiring siding removal, behind-siding membrane tie-in, and new metal flashing. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))

### `REAL-322` — ice_dam_flashing_underlayment (`PRIMARY`)
- **DON'T:** NEVER butt flat-roof membranes against existing metal wall or transition flashing without pulling the metal and running ice-and-water shield and base sheet continuously underneath it.
- **WHEN:** Re-roofing flat-to-wall or metal-flashing intersections in cold climates subject to winter snow and ice accumulation.
- **WHY:** Snow and ice pack up against wall and roof transitions and back up meltwater under hydrostatic pressure when thawing; without continuous ice-and-water shield and base sheet tucked under the metal flashing, meltwater floods behind the joint.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' pulled the existing metal flashing specifically to run ice-and-water shield and base sheet underneath it before reinstalling the flashing, preventing winter snow/ice meltwater disasters. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))

### `REAL-324` — modified_bitumen_adhesion_voids (`PRIMARY`)
- **DON'T:** NEVER leave unlaminated pockets or air voids between a modified bitumen membrane and its supporting substrate.
- **WHEN:** Torching or adhering modified bitumen sheets over a flat roof deck or cover-board substrate.
- **WHY:** Where the membrane bridges over a pocket without solid substrate lamination underneath, the unsupported span flexes and fatigues under foot traffic or point loads until weight punches open physical holes directly through the membrane.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Goderich Damaged Flat Roof Quote' identified actual holes punched into a 5-year-old lower flat roof caused by pockets where the membrane was never laminated to the substrate underneath. ([source](https://www.youtube.com/watch?v=wMBS3nThXSo))

### `REAL-326` — vinyl_siding_wall_seam_adhesion (`PRIMARY`)
- **DON'T:** DO NOT leave un-adhered membrane gaps along a vinyl-siding wall line; pull at least two courses of siding and adhere ice-and-water shield directly to the wall substrate behind it.
- **WHEN:** Remediating a leaking low-slope roof where the existing membrane has gaps or failed adhesion along a vinyl-siding wall.
- **WHY:** Un-adhered membrane gaps along a siding wall allow wind-driven rain and runoff to bypass the perimeter seam behind the siding; only stripping at least two siding courses lets ice-and-water shield bond to solid wall sheathing beneath the cap sheet.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Goderich Damaged Flat Roof Quote' traced the lower-roof leak to un-adhered membrane gaps along the vinyl siding wall and planned to strip two siding courses, adhere ice-and-water shield to the substrate behind, and lap a cap layer over it. ([source](https://www.youtube.com/watch?v=wMBS3nThXSo))

### `REAL-338` — cre_bridge_refinance_sizing (`PRIMARY`)
- **DON'T:** NEVER assume interest rate cuts alone will let an 80% LTV bridge loan refinance cleanly into permanent debt without clearing debt yield and DSCR limits.
- **WHEN:** Underwriting or holding a value-add multifamily syndication financed with high-leverage short-term bridge debt ahead of a permanent agency or CMBS refinance.
- **WHY:** Permanent lenders size maximum loan proceeds using the lowest of three tests—LTV, DSCR (e.g., 1.25x), and debt yield (NOI / loan balance)—so passing an interest-rate or DSCR hurdle never overrides a binding debt yield ceiling when NOI falls short of projections.
- **PROOF:** The REIT Files ("Why Apartment Syndications Trigger Surprise LP Capital Calls") demonstrates on a $25M Sunbelt building with $1.25M NOI and a $20M bridge loan that even if rates drop to 4%, a 9% debt yield hurdle still rejects $20M and caps proceeds around $13.9M–$14.25M (57% LTV), creating a $5.75M refinance hole that exceeds the original $5M equity. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-339` — cre_multifamily_leverage_sizing (`PRIMARY`)
- **DON'T:** DO NOT finance value-add multifamily acquisitions with 80% floating-rate non-bank bridge debt (2.75%–3.5% initial rates) when permanent agencies cap leverage near 65%.
- **WHEN:** Structuring the initial capital stack for an apartment syndication where Fannie Mae and Freddie Mac limit stabilized proceeds to ~65% LTV.
- **WHY:** At 80% leverage, a 20% property value drop wipes out 100% of partner equity, and stepping from ~3.5% floating bridge debt to ~6.6% fixed permanent debt nearly doubles debt service, trapping the deal in a multi-million-dollar equity gap at maturity.
- **PROOF:** The REIT Files cites 2021–2022 Sunbelt syndications such as Tides Equities carrying $1.5B at 3.45% floating bridge debt; when rates stepped toward 6.6% fixed, annual debt service nearly doubled, triggering LP capital call warnings across up to 20% of deals and Arbor Realty suspending its dividend after an $85.4M loss. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-340` — cre_rate_cap_escrow_management (`PRIMARY`)
- **DON'T:** NEVER underwrite a 2-to-3-year floating-rate bridge loan without modeling quarterly rate-cap escrow recalculations and full cap-replacement cash drains at expiration.
- **WHEN:** Managing or modeling floating-rate CRE bridge loans with mandatory third-party interest rate caps and lender-controlled reserve escrows.
- **WHY:** Pre-funded interest reserves mask early occupancy lag while servicers automatically sweep operating cash for rising replacement cap escrows every quarter, creating an acute liquidity crunch right before the initial balloon term matures.
- **PROOF:** The REIT Files documents how 2022 bridge borrowers who bought 2-to-3-year rate caps upfront saw loan servicers recalculate future cap pricing quarterly and automatically debit fresh escrow charges, draining deal cash just as pre-funded interest reserves ran dry in 2024–2025. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-341` — cre_clo_extension_covenants (`PRIMARY`)
- **DON'T:** DO NOT treat 1-year bridge loan extension options (e.g., 3+1+1 structures) as automatic borrower rights when debt yield hurdles and fresh rate caps apply.
- **WHEN:** Planning hold periods and exit timelines around 2-to-3-year CRE CLO bridge loans that advertise two 1-year extension options.
- **WHY:** Each extension option is strictly gated behind passing a lender debt yield covenant and purchasing a new interest rate cap; if NOI lags, the extension locks shut and converts immediately into a principal curtailment demand or maturity default.
- **PROOF:** The REIT Files traces 2022 three-year CRE CLO bridge notes with two one-year extensions expiring in late 2026, showing that failing the extension debt yield test forces borrowers to either wire a principal paydown via an LP capital call or lose the asset. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-342` — cre_agency_effective_rent_underwriting (`PRIMARY`)
- **DON'T:** NEVER size permanent refinance proceeds on asking rents or 5-year pro-forma projections when competing complexes offer concessions like 2 months free rent.
- **WHEN:** Forecasting stabilized NOI and agency refinance proceeds in high-supply apartment submarkets where new deliveries use move-in concessions.
- **WHY:** Concessions reduce effective collected rent far below headline asking rent, and because agency underwriters size debt directly off trailing 90-day deposited cash, inflated pro-forma NOI overstates maximum loan proceeds and causes last-minute refinance shortfalls.
- **PROOF:** The REIT Files notes that two months free rent offered by competing new Sunbelt supply cuts actual collected cash by 16%, and agency underwriters (Fannie Mae and Freddie Mac) discard rosy 5-year decks to size loans strictly off trailing 90-day bank deposits. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-343` — cre_multifamily_io_refinance_math (`PRIMARY`)
- **DON'T:** DO NOT count on full-term interest-only (IO) permanent financing to bridge an 80% bridge refinance gap or assume IO is granted to stretched buildings.
- **WHEN:** Modeling permanent debt takeouts for over-levered bridge loans by toggling full-term interest-only amortization in the refinance tab.
- **WHY:** Even if an IO waiver were granted, the ~10-point leverage bump cannot close an 80%-to-57% proceeds gap, and institutional lenders withhold full-term IO from borderline coverage assets, forcing principal amortization (7.6%+ annual constant at 6.6%) that shrinks proceeds further.
- **PROOF:** The REIT Files calculates that at 6.6% permanent debt, full-term IO removes principal amortization and restores roughly 10 leverage points (lifting ~57% proceeds to ~67%), which still leaves a 13-point cash shortfall on an 80% bridge loan—and lenders reserve IO for lower-leverage buildings. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-353` — multifamily_bridge_debt_structuring (`PRIMARY`)
- **DON'T:** NEVER finance Class B or C value-add apartment acquisitions with short-term (2-to-3-year) monthly-floating bridge debt without interest rate caps or fixed-rate protection.
- **WHEN:** When acquiring working-class multifamily properties during low-rate environments where rent growth is naturally capped at a few percent per year.
- **WHY:** Debt service reprices upward every month with market rates while Class B/C tenant rents can only adjust slowly on annual leases, compressing cash flow spread to zero and turning properties cash-flow negative—as happened to Applesway's 3,200 Houston units when interest costs roughly doubled by an extra $10M/year on $229M of Arbor Realty Trust bridge loans.
- **PROOF:** Cashflow Anatomy ('How One Man Lost 3,200 Apartments in a Single Morning') autopsy of Applesway Investment Group's four 2021-2022 Houston complexes (Timber Ridge, The Reserve at Westwood, Redford Apartments, Heights at Post Oak). ([source](https://www.youtube.com/watch?v=yRr9z1RVWr0))

### `REAL-357` — texas_nonjudicial_foreclosure_recovery (`PRIMARY`)
- **DON'T:** NEVER assume a distressed syndication in a fast non-judicial foreclosure jurisdiction like Texas has long workout runway or that subordinated LP equity will recover residual value at auction.
- **WHEN:** When a borrower defaults on senior bridge debt secured by multifamily collateral in states with rapid statutory foreclosure timelines (e.g., Texas first-Tuesday-of-the-month courthouse auctions).
- **WHY:** Lenders can issue foreclosure notices in mid-March and auction the properties on the courthouse steps by the first Tuesday of April—roughly three weeks later—and because equity stands strictly behind senior debt, even a 10% to 14% lender haircut ($196M–$204M recovered on $229M owed) guarantees LP equity receives zero.
- **PROOF:** Cashflow Anatomy ('How One Man Lost 3,200 Apartments in a Single Morning') timeline of Arbor Realty Trust's March 13, 2023 foreclosure notices and April 4, 2023 Houston courthouse auction recovering ~$200M of $229M. ([source](https://www.youtube.com/watch?v=yRr9z1RVWr0))

### `REAL-361` — cre_clo_first_loss_and_oc_tests (`PRIMARY`)
- **DON'T:** DO NOT rely on uninterrupted interest distributions from a CRE CLO issuer holding the bottom 15%-20% first-loss slice once pool defaults trigger overcollateralization tests.
- **WHEN:** When investing in non-bank mortgage REITs or debt funds that retain the subordinate 15%–20% first-loss tranche in their own CLO securitization trusts.
- **WHY:** The issuer absorbs initial credit shocks before senior bondholders, and rising defaults trigger internal overcollateralization tests inside the CLO trust that mechanically redirect interest cash flows away from the issuer, starving the parent lender's cash earnings.
- **PROOF:** The REIT Files ('Why Apartment Syndications Trigger Surprise LP Capital Calls') explanation of CLO trust mechanics showing issuers holding the 15%–20% first-loss slice lose interest cash flow when overcollateralization tests trip. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-362` — cre_special_servicing_workouts (`PRIMARY`)
- **DON'T:** NEVER allow a troubled multifamily loan to sit unresolved in special servicing expecting a silent recovery, and DO NOT wait for a foreclosure filing before recognizing LP equity impairment.
- **WHEN:** When a commercial mortgage enters special servicing and the borrower is negotiating extensions, paydowns, or handbacks.
- **WHY:** Every month in special servicing stacks workout fees, legal bills, and default interest directly onto the loan payoff while trustees sweep property rents straight into lockboxes and order updated market appraisals—so by the time passive LPs receive an email halting quarterly distributions, equity is already severely eroded.
- **PROOF:** The REIT Files ('Why Apartment Syndications Trigger Surprise LP Capital Calls') analysis of special servicing (at 11.49% and Trepp apartment index at 8.04%), lockbox rent sweeps, stacked workout/legal/default-interest charges, and halted LP distribution emails. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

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

## Tier A — Empirical Failure Modes & Postmortems (84)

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

### `REAL-227` — dam_cascade_hydrology (`PRIMARY`)
- **DON'T:** DO NOT size or operate a downstream earthen dam's spillways assuming only natural watershed inflows when an upstream dam impounds a larger reservoir on the same river.
- **WHEN:** When managing cascading earthfill embankment dams with gated and emergency spillways along the same river (such as Edenville and Sanford Dams on the Tittabawassee River).
- **WHY:** Record rainfall pushing the upstream reservoir to unprecedented levels can trigger a sudden upstream embankment breach, sending a concentrated flood wave downstream that rapidly overpowers the downstream dam's spillways and embankment, impacting thousands of structures.
- **PROOF:** May 18-19, 2020 Edenville and Sanford Dam failures (Tittabawassee River, Michigan): record Wixom Lake level preceded sudden Edenville breach, whose flood wave overpowered Sanford Dam downstream, impacting >2,500 structures and causing >$200M in damage. ([source](https://www.youtube.com/watch?v=sKeQe7oc2gk))

### `REAL-228` — bridge_inspection_governance (`PRIMARY`)
- **DON'T:** NEVER keep a K-frame continuous steel girder bridge open to transit traffic for over a decade while rated in 'poor condition' with visible support deterioration.
- **WHEN:** When multi-jurisdictional bridges under strained budgets and rigid federal, state, and city oversight accumulate prolonged 'poor condition' ratings and visible support distress.
- **WHY:** Fragmented oversight and budget constraints allow numerous small individual mistakes in inspecting, analyzing, and prioritizing repairs to compound over years until the deteriorated supports fail suddenly without warning during active vehicle and bus traffic.
- **PROOF:** January 28, 2022 Fern Hollow Bridge collapse (Pittsburgh, PA): 1973 K-Frame bridge rated 'poor condition' >10 years with visible support issues photographed in 2018 collapsed before dawn, dropping 5 vehicles including an articulated bus (NTSB report). ([source](https://www.youtube.com/watch?v=4mn0mC0cbi8))

### `REAL-229` — bridge_emergency_closure (`PRIMARY`)
- **DON'T:** NEVER delay closing both overhead highway lanes and underlying navigable waterways for administrative sign-off once hands-on inspection finds a full-depth offset crack in a steel box beam.
- **WHEN:** When a detailed climbing inspection of a high-volume river-crossing steel arch bridge (e.g., 50,000 vehicles/day over an active barge corridor) uncovers a fracture across nearly an entire primary box beam with visible offset.
- **WHY:** A crack penetrating nearly the full box-beam section with measurable offset between sides signals imminent structural failure of a primary load-bearing member, risking sudden collapse onto highway freight above and commercial vessels below.
- **PROOF:** May 11, 2021 Hernando de Soto Bridge (I-40, Memphis, TN / West Memphis, AR) emergency shutdown: outside climbing inspectors found a crack through nearly an entire below-deck steel box beam with significant offset and called 911 to halt I-40 and Mississippi River barge traffic. ([source](https://www.youtube.com/watch?v=e8PodEM4Y8g))

### `REAL-230` — geotechnical_ground_improvement (`PRIMARY`)
- **DON'T:** DO NOT build heavy industrial pavements or crane yards directly over unstabilized, water-logged dredged ocean silt without either excavating the muck or confining it inside a 3D geocell network.
- **WHEN:** Reclaiming low-lying marine terminals or industrial yards using weak, saturated dredged spoils under 100-ton cranes, forklifts, and stacked containers.
- **WHY:** Saturated dredged silt behaves like a wet cake under concentrated machine and stack loads, causing severe bearing failure and rutting unless either replaced at massive cost or laterally confined with 3D geocells.
- **PROOF:** Grady Hillhouse (Practical Engineering) on the Port of Long Beach Pier T Marine Terminal expansion over an old dry dock filled with soft dredged ocean silt. ([source](https://www.youtube.com/watch?v=stQfGfUSLQg))

### `REAL-232` — earthwork_slope_stability (`PRIMARY`)
- **DON'T:** NEVER trust an unretained earth cut or fill slope steeper than 25 degrees for long-term stability just because the soil stands vertically during excavation.
- **WHEN:** Grading cuts or fills adjacent to buildings, roadways, or rail corridors where temporary vertical faces hold their shape during active earthwork.
- **WHY:** Granular and cohesive soils only hold steep or vertical faces temporarily; over time internal stresses relax and cause the oversteepened slope to slump and settle toward a flatter equilibrium angle.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse", explaining temporary vertical excavation behavior versus long-term slope angles. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-234` — mse_and_soil_nail_facings (`PRIMARY`)
- **DON'T:** NEVER treat the shotcrete or interlocking concrete panel facing of a soil-nailed or mechanically stabilized earth wall as the primary load-bearing structure, nor seal its joints against movement and drainage.
- **WHEN:** Specifying or inspecting concrete facings (shotcrete or precast interlocking panels) over mechanically stabilized earth or soil-nailed slopes.
- **WHY:** In MSE and soil-nail walls the buried inclusions carry the earth loads while the facing only prevents wind and water erosion; rigid load assumptions or sealed panel joints trap water and crack under normal wall movement.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse" detailing MSE and soil-nail wall facing functions on highway projects. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-235` — soil_nail_ground_movement (`PRIMARY`)
- **DON'T:** DO NOT specify passive soil nails where zero ground movement can be tolerated, because soil nails require initial soil settlement before their tensile resistance engages.
- **WHEN:** Selecting top-down excavation support adjacent to settlement-sensitive utilities, foundations, or roadways where active restraint is needed immediately.
- **WHY:** Unlike pre-tensioned tieback anchors, soil nails are passive reinforcements that cannot mobilize their holding strength until the retained earth mass settles and strains slightly outward.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse", contrasting passive soil nails against active post-tensioned tieback anchors. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-237` — retaining_wall_lateral_pressure (`PRIMARY`)
- **DON'T:** NEVER construct a retaining wall taller than 4 feet (1.5 meters) without professional engineering design for lateral earth pressure, even if the cut slope holds itself up during construction.
- **WHEN:** Building residential, commercial, or roadway retaining walls exceeding roughly 4 feet (1.5 meters) in height where unretained soil appears self-supporting during digging.
- **WHY:** Lateral earth pressure is counterintuitively large and builds gradually after backfilling; walls built without soil-mechanics design may look stable at completion and then fail catastrophically years later.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse", citing municipal 4 ft / 1.5 m PE thresholds and delayed retaining wall failures. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-238` — retaining_wall_surcharge_loads (`PRIMARY`)
- **DON'T:** NEVER introduce new surcharge loads—such as cranes, heavy vehicles driving near the crest, new buildings, or swimming pools—behind an existing retaining wall without prior engineering review.
- **WHEN:** Operating heavy equipment near a wall edge or adding pools, structures, or traffic lanes on top of the retained backfill zone.
- **WHY:** Surface weights above the backfill convert vertical gravity loads into additional horizontal lateral thrust against the wall face, pushing an already loaded retaining structure past its design capacity.
- **PROOF:** Grady Hillhouse (Practical Engineering) in "Why Retaining Walls Collapse" warning against unanticipated surcharge loads behind built walls. ([source](https://www.youtube.com/watch?v=--DKkzWVh-E))

### `REAL-243` — reservoir_flood_construction_phasing (`PRIMARY`)
- **DON'T:** DO NOT schedule a full spillway reconstruction assuming you can completely drain a multi-purpose reservoir or defer operational readiness past the start of winter flood season.
- **WHEN:** Rebuilding a catastrophically damaged dam spillway while operating a multi-purpose reservoir ahead of seasonal flood inflows
- **WHY:** Downstream water rights, environmental flow mandates, hydropower, and flood-control duties prohibit emptying the lake, so winter storms can still fill the reservoir and force releases over an unfinished spillway if Phase 1 operational readiness is missed.
- **PROOF:** Practical Engineering on Rebuilding the Oroville Dam Spillways (part 4): California DWR could not empty Lake Oroville due to downstream water rights, hydropower, and environmental flows, so they phased construction to restore functional spillway capacity before November 2017. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-245` — geotechnical_foundation_investigation (`PRIMARY`)
- **DON'T:** DO NOT design structural spillway replacements on top of a failed foundation without extensive multi-boring geotechnical drilling and laboratory testing of the underlying soil and rock.
- **WHEN:** Engineering repairs for hydraulic structures whose original failure involved foundation erosion or weak subsurface strata
- **WHY:** Pouring a new chute over poorly characterized soil and weathered rock repeats the original failure mechanism, exposing the rebuilt concrete slab to subsurface piping, uplift, and structural collapse under high-velocity flows.
- **PROOF:** Practical Engineering on Rebuilding the Oroville Dam Spillways (part 3): because poor underlying soil and rock caused the original spillway problems, DWR deployed up to ten drill rigs taking foundation borings for lab testing before finalizing replacement designs. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-246` — excavation_slope_stabilization (`PRIMARY`)
- **DON'T:** DO NOT mobilize main reconstruction crews into freshly scoured spillway canyons before blasting, excavating, and stabilizing the steep erosion-cut slopes above the work zone.
- **WHEN:** Opening access and staging areas inside steep canyons carved out by catastrophic hydraulic erosion
- **WHY:** Rapid hydraulic scour leaves over-steepened, fractured rock and soil walls above the work floor; sending crews and equipment underneath unstabilized slopes exposes them to fatal landslides and rockfalls.
- **PROOF:** Practical Engineering on Rebuilding the Oroville Dam Spillways (parts 3 & 4): DWR brought a contractor on early to stabilize steep erosion-created slopes via blasting and excavation before mobilizing main crews into the spillway chute. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-247` — emergency_dam_regulatory_review (`PRIMARY`)
- **DON'T:** DO NOT rely on standard sequential, off-site regulatory submittal-and-review cycles when executing emergency dam or spillway repairs against an imminent flood-season deadline.
- **WHEN:** Fast-tracking critical public-safety dam repairs with roughly six months between contractor award and flood season
- **WHY:** Conventional off-site regulatory review cycles consume months per design package, exhausting the dry-season construction window and leaving the spillway incomplete when winter flood inflows arrive.
- **PROOF:** Practical Engineering on Rebuilding the Oroville Dam Spillways (part 4): DSOD and FERC embedded full-time staff in the engineers' on-site trailers alongside an independent board of consultants to avoid multi-month normal approval delays. ([source](https://www.youtube.com/watch?v=ekUROM87vTA))

### `REAL-252` — urban_displacement_pile_installation (`PRIMARY`)
- **DON'T:** DO NOT drive full-displacement piles in dense urban corridors adjacent to existing utilities or sensitive structures without mitigating ground heave and driving vibrations.
- **WHEN:** Installing deep foundations in built-up city sites near buried pipelines, adjacent building foundations, or noise-sensitive neighborhoods
- **WHY:** Forcing solid or closed-end piles into the ground without excavation displaces soil upward and outward, heaving pavements and cracking neighboring utilities while impact vibrations damage nearby structures and trigger work stoppages.
- **PROOF:** Practical Engineering on Why Bridges Don't Sink (part 3): Grady explains that driven piles remove no soil as they advance—causing ground heave—and generate intense noise and vibrations that disrupt surrounding urban infrastructure. ([source](https://www.youtube.com/watch?v=XpTs1V2NQ24))

### `REAL-257` — multifamily_value_add_capex (`PRIMARY`)
- **DON'T:** NEVER underwrite value-add unit renovation budgets using historical per-unit cost comps from exited deals (such as 3-year-old $18,000 benchmarks) without live contractor bids.
- **WHEN:** Acquiring or underwriting a value-add multifamily apartment complex with planned unit-by-unit interior renovations.
- **WHY:** Material and labor inflation renders multi-year-old cost receipts obsolete, and any per-unit underwriting error scales linearly across every apartment in the complex, creating an immediate capex deficit on day one.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') notes that a standard kitchen and bath renovation costing $18,000 per unit in 2021 easily runs $26,000 for the identical scope today, baking a day-one capital shortfall into the deal. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-258` — multifamily_rent_comp_underwriting (`PRIMARY`)
- **DON'T:** DO NOT project top-of-market unit rents solely from upgraded interior finishes like quartz countertops or stainless appliances without verifying submarket demand, unit mix, property reputation, and competing supply.
- **WHEN:** Setting post-renovation rent targets in a multifamily value-add business plan based on an upgraded finish package.
- **WHY:** Market rent ceilings are dictated by submarket economics, unit mix, asset reputation, and nearby competing supply rather than finish quality alone, causing finish-driven projections to miss achievable rents by hundreds of dollars per unit.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') demonstrates that two identical renovations with the same cabinets, floors, and stainless appliances in different submarkets can still exhibit a $400/month gap in achievable rent. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-259` — multifamily_submarket_lease_comps (`PRIMARY`)
- **DON'T:** NEVER benchmark post-renovation rent projections against asking rents on newer properties or highway-adjacent new builds instead of currently signed leases in the exact target submarket.
- **WHEN:** Verifying achievable post-renovation rent comps during value-add multifamily acquisition due diligence.
- **WHY:** Asking rents on newer competing product reflect unvalidated landlord aspirations and superior vintage/location premiums, leading sponsors to overstate effective rents that existing-vintage units cannot clear upon lease-up.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') specifies that disciplined sponsors underwrite rent projections strictly from currently signed leases in the exact submarket rather than asking rents on brand-new builds down the highway. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-260` — value_add_sensitivity_modeling (`PRIMARY`)
- **DON'T:** DO NOT commit equity to a value-add multifamily deal on an un-stressed base case without modeling a combined 10% capex overrun and $100 monthly rent shortfall.
- **WHEN:** Evaluating a sponsor's value-add renovation pitch deck and projected return on renovation capital prior to wiring investor funds.
- **WHY:** Renovation ROI margins are razor-thin; a modest 10% cost creep paired with a $100/month lease-up miss cuts annual lift from $3,600 to $2,400 and slashes return on renovation capital by nearly 40% before downtime is even counted.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') walks through an $1,100-to-$1,400 rent plan with a $22,000 renovation (16.4% base ROI) that collapses to a 9.9% return on capital when capex rises 10% to $24,200 and rent misses by $100 to $1,300. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-261` — value_add_revenue_vs_capex_risk (`PRIMARY`)
- **DON'T:** NEVER treat a projected monthly rent shortfall as equivalent in risk to a one-time renovation cost overrun in value-add sensitivity underwriting.
- **WHEN:** Prioritizing downside risk mitigation and stress-testing cost versus revenue assumptions on a long-term multifamily hold.
- **WHY:** While a one-time construction cost overrun is absorbed once at completion, even a $100/month rent miss persists across every unit for every month of the entire hold period, permanently eroding NOI and exit valuation.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') contrasts a survivable one-time 10% renovation overrun ($2,200) against a $100/month rent miss, which compounds year after year over the hold and is frequently fatal to the deal. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-262` — value_add_roi_net_drag (`PRIMARY`)
- **DON'T:** DO NOT calculate return on renovation capital using only gross monthly rent lift divided by hard capex without deducting unit vacancy downtime, turnover expenses, and below-top-range leasing variance.
- **WHEN:** Underwriting the unit-turn cadence and net yield on capital for an occupied apartment repositioning program.
- **WHY:** Every turn incurs offline vacant days and make-ready turnover expenses while mixed unit desirability prevents 100% of units from hitting peak rent, causing gross rent-lift math to systematically overstate realized cash returns.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') warns that even a stressed 9.9% return calculation overstates reality because it excludes empty-unit downtime, turnover costs, and units that fail to lease at the top of the projected range. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-264` — construction_loan_rate_hedging (`PRIMARY`)
- **DON'T:** NEVER underwrite construction-period debt service assuming a fixed interest rate on a prime-indexed commercial construction loan that reprices monthly.
- **WHEN:** Modeling interest carry costs over a 6-to-18-month ground-up, spec, or tenant-improvement construction schedule.
- **WHY:** Because construction facilities carry floating rates tied to Prime with monthly resets, mid-build Federal Reserve rate hikes immediately inflate monthly interest-only draws and rapidly erode budgeted interest reserves on zero-income projects.
- **PROOF:** Ben Record and Matt Russell on Advice from the Deal Room ('Construction Loans: Draws & Why Your Budget Never Matches the Lender's') explain that commercial construction loans are typically floating interest-only at Prime plus a margin and adjust monthly whenever the Fed moves Prime. ([source](https://www.youtube.com/watch?v=Jx2iju5hKrI))

### `REAL-265` — construction_loan_stabilization_reserves (`PRIMARY`)
- **DON'T:** DO NOT size a construction loan interest reserve solely for the physical construction duration without adding a post-completion buffer for asset stabilization.
- **WHEN:** Structuring interest reserves on a ground-up commercial or spec construction facility before closing.
- **WHY:** Substantial completion does not immediately produce stabilized operating cash flow; without carry coverage bridging the post-construction lease-up period, the borrower must fund debt service out of pocket before revenue starts.
- **PROOF:** Advice from the Deal Room ('Construction Loans: Draws & Why Your Budget Never Matches the Lender's') highlights that there is zero income coming in on day one while costs accrue continuously, requiring interest reserves sized for both the 6–18 month build and post-completion stabilization time. ([source](https://www.youtube.com/watch?v=Jx2iju5hKrI))

### `REAL-266` — construction_loan_ltc_overruns (`PRIMARY`)
- **DON'T:** NEVER assume a construction lender will finance mid-project cost overruns at the original loan-to-cost ratio; 100% of any budget overrun must be funded out of pocket by borrower equity.
- **WHEN:** Budgeting capital requirements and contingency liquidity on a 60% to 70% LTC commercial construction loan.
- **WHY:** Construction loans are capped upfront against a fixed-budget LTC constraint, so lenders refuse to upsize debt for mid-build inflation or change orders, squeezing the capital stack and triggering an immediate out-of-pocket cash call on the sponsor.
- **PROOF:** Bill Rapp, CCIM (Medallion Funds) illustrates a $2.0M project at 65% LTC ($1.3M loan / $700k equity) where a 10% ($200k) cost overrun pushes total cost to $2.2M and forces the borrower's required equity up dollar-for-dollar to $900k. ([source](https://www.youtube.com/watch?v=7WqLYvJJ70A))

### `REAL-267` — construction_budget_contingency (`PRIMARY`)
- **DON'T:** DO NOT submit a construction budget with less than a 5% to 10% contingency reserve, nor treat that minimum lender buffer as sufficient for combined change orders and project delays.
- **WHEN:** Structuring hard-cost contingency reserves for ground-up development or renovation in volatile labor and material markets.
- **WHY:** Change orders, unforeseen site conditions, and schedule slippage consume a 5–10% contingency faster than anticipated while simultaneously extending interest carry, leaving the project unfunded mid-construction and exposed to lender default risk.
- **PROOF:** Bill Rapp, CCIM (Medallion Funds) notes that lenders require a minimum 5% to 10% contingency reserve, yet that entire buffer vanishes rapidly when mid-project change orders, site issues, and schedule delays compound with rising interest expense. ([source](https://www.youtube.com/watch?v=7WqLYvJJ70A))

### `REAL-268` — construction_interest_reserve_burn (`PRIMARY`)
- **DON'T:** NEVER rely on a 3-to-12-month construction interest reserve without stress-testing schedule delays that accelerate reserve burn and trigger mid-build cash injections.
- **WHEN:** Managing construction timelines and liquidity buffers when permit delays, labor shortages, or supply bottlenecks threaten schedule slippage.
- **WHY:** Every month a build slips extends the non-income-producing carry period while interest accrues on drawn principal; once the capped 3–12 month interest reserve is exhausted, the borrower must fund debt payments out of pocket to avoid default.
- **PROOF:** Bill Rapp, CCIM (Medallion Funds) warns that construction loans typically carry only 3 to 12 months of interest reserves (and some carry none), so permit or construction delays burn through the reserve early and force additional borrower equity injections. ([source](https://www.youtube.com/watch?v=7WqLYvJJ70A))

### `REAL-269` — construction_takeout_refinance_risk (`PRIMARY`)
- **DON'T:** DO NOT close a construction loan without underwriting the permanent takeout refinance at today's market rates against an inflated cost basis and flat rents.
- **WHEN:** Structuring exit financing and permanent takeout assumptions prior to closing a commercial construction loan.
- **WHY:** Higher development basis coupled with unyielding market rents compresses Debt Service Coverage Ratio (DSCR) below permanent lender thresholds at prevailing rates, trapping the borrower in an un-refinanceable high-rate bridge or construction loan at maturity.
- **PROOF:** Bill Rapp, CCIM (Medallion Funds) identifies exit risk as the #1 mistake borrowers make: rising construction costs raise loan basis while flat rents compress debt coverage (DSCR), eliminating viable refinance options before the project can stabilize. ([source](https://www.youtube.com/watch?v=7WqLYvJJ70A))

### `REAL-274` — post_collapse_traffic_barricade (`PRIMARY`)
- **DON'T:** DO NOT leave roadway approaches unbarricaded after a bridge span collapses, especially during pre-dawn darkness or low-visibility conditions.
- **WHEN:** Executing immediate emergency traffic control at a collapsed bridge site before daylight or permanent detours are established.
- **WHY:** In darkness or without physical barriers well ahead of the abutment, approaching motorists cannot perceive that the roadway deck has vanished across the gap and drive directly off the edge into the void.
- **PROOF:** Practical Engineering ('This Bridge Should Have Been Closed Years Before It Collapsed', part 1) notes that about an hour before dawn on Jan 28, 2022, a car drove straight off the Fern Hollow Bridge abutment after the collapse because the driver did not realize the span was gone. ([source](https://www.youtube.com/watch?v=4mn0mC0cbi8))

### `REAL-276` — bridge_inspection_hands_on_access (`PRIMARY`)
- **DON'T:** DO NOT skip detailed hands-on climbing inspections of sub-deck steel members simply because a bridge recently completed multi-year seismic retrofits.
- **WHEN:** Scheduling superstructure inspections on 1970s-era steel arch bridges designated as post-earthquake lifeline routes.
- **WHY:** Seismic retrofits address earthquake demands without preventing localized cracking or fatigue in existing sub-deck box beams, and remote observation cannot reliably detect severe member cracks without close-range physical access.
- **PROOF:** Practical Engineering ('What Really Happened at the Hernando de Soto Bridge?', part 1) notes that despite extensive New Madrid Seismic Zone retrofits performed from 2000 to 2015, the near-through box-beam crack on the 1973 Hernando de Soto Bridge was only uncovered during a 2021 climbing inspection. ([source](https://www.youtube.com/watch?v=e8PodEM4Y8g))

### `REAL-281` — construction_stage_oscillation_warnings (`PRIMARY`)
- **DON'T:** NEVER ignore excessive deck flexibility and wind-driven galloping observed by construction crews by opening a slender suspension bridge to traffic without aerodynamic stabilization.
- **WHEN:** Commissioning a newly erected long-span suspension bridge that already exhibits pronounced motion under moderate construction-phase winds.
- **WHY:** Substantial motion under moderate winds during construction proves the deck's stiffness and aerodynamic damping are inadequate, leaving the open bridge exposed to destructive flutter once sustained winds hit.
- **PROOF:** Practical Engineering ('Why the Tacoma Narrows Bridge Collapsed', part 1) reports that construction workers nicknamed the Tacoma Narrows Bridge 'Galloping Gertie' because it was visibly too flexible even under moderate winds prior to opening in July 1940—four months before collapsing. ([source](https://www.youtube.com/watch?v=mXTSnZgrfxM))

### `REAL-283` — hoa_maintenance_reserve_funding (`PRIMARY`)
- **DON'T:** DO NOT defer required building structural maintenance or omit a dedicated, age-adjusted monthly reserve fund separated from general operating HOA fees.
- **WHEN:** When budgeting multi-decade upkeep for shared residential buildings or condominium HOAs where major structural repairs will eventually arise.
- **WHY:** Pushing off required maintenance allows structural damage to worsen while repair costs nearly double, turning an affordable ongoing monthly contribution (such as ~1 EUR/month/sqm) into an unmanageable lump-sum bill that owners resist funding.
- **PROOF:** HN Veteran Xylakant in "Miami building collapse: Letter in April warned of worsening damage" comparing the deferred Miami condo maintenance (where costs nearly doubled) against Germany's mandatory Instandhaltungsrücklage reserve model. ([source](https://news.ycombinator.com/item?id=27686670))

### `REAL-284` — saltwater_structure_replacement_reserves (`PRIMARY`)
- **DON'T:** DO NOT assume code-compliant construction and routine maintenance eliminate full replacement costs for saltwater-exposed structures; start saving 10+ years ahead.
- **WHEN:** When an HOA or property association owns coastal or saltwater-exposed infrastructure such as docks that are built to code and regularly maintained.
- **WHY:** Even properly built and maintained saltwater structures degrade over a predictable service life until most of the structure must be replaced; failing to raise fees incrementally (e.g., ~10%) a decade in advance forces sudden, punitive special assessments.
- **PROOF:** HN Veteran matwood in "Miami building collapse: Letter in April warned of worsening damage" describing a neighborhood HOA with three saltwater docks that raised fees by ~10% and began saving over a decade in advance for inevitable replacement. ([source](https://news.ycombinator.com/item?id=27686670))

### `REAL-287` — concrete_aggregate_selection (`PRIMARY`)
- **DON'T:** DO NOT order or mix concrete with smooth river rock instead of crushed quarry gravel for slabs or structural work.
- **WHEN:** Batching concrete on-site or ordering ready-mix aggregate from a local concrete plant.
- **WHY:** Smooth, rounded river rock fails to mechanically bond with Portland cement paste, causing aggregate to float inside the mix and leading to surface delamination where the top layer peels off.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck's father rejected a ready-mix supplier in the 1960s for using smooth river stone, forcing the owner to haul crushed stone before he would buy their concrete. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-288` — concrete_mix_design (`PRIMARY`)
- **DON'T:** DO NOT substitute fine mason sand for coarse concrete sand (sharp sand) when mixing structural or flatwork concrete.
- **WHEN:** Selecting sand aggregates for Portland cement concrete versus mortar, block laying, or plaster.
- **WHY:** Fine, uniformly grainy mason sand lacks the coarser angular particles and small stone gradation of concrete sand, reducing interlocking filler strength and compromising concrete matrix density.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck contrasts fine creek-wash mason sand used for brick, block, and plaster against coarse concrete/sharp sand containing small stones required for concrete mixes. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-290` — concrete_surface_finishing (`PRIMARY`)
- **DON'T:** DO NOT paint freshly poured concrete before allowing roughly 30 days for internal mixing water to escape.
- **WHEN:** Applying paint or surface coatings over newly placed Portland cement slabs, walls, or masonry.
- **WHY:** Trapped mixing water continues migrating outward through concrete pores after placement, building vapor and hydrostatic pressure behind premature paint films and causing blistering or peeling.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck explicitly warns that concrete holds mixing water internally and normally needs 30 days for that moisture to exit through its pores before painting. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-291` — concrete_waterproofing_curing (`PRIMARY`)
- **DON'T:** DO NOT let newly poured concrete dry out rapidly instead of keeping it wet during hydration curing (up to 30 days on bridges).
- **WHEN:** Curing newly placed structural slabs, bridge decks, or exterior flatwork after finishing.
- **WHY:** Allowing moisture to evaporate too quickly starves the Portland cement hydration reaction before full crystal reformation occurs, leaving the surface weaker and prone to mud-pie shrinkage curling.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck notes that bridge crews keep concrete wet for 30 days because keeping water in longer makes the cured concrete significantly harder. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-293` — ready_mix_delivery_qc (`PRIMARY`)
- **DON'T:** NEVER accept a "hot load" of ready-mix concrete that has sat in the drum around 1.5 hours or been topped up over leftover mix.
- **WHEN:** Receiving ready-mix concrete trucks on commercial or residential pours, especially late-day or multi-truck deliveries.
- **WHY:** Concrete sitting in the drum begins hydrating and stiffening, forcing drivers to re-temper it with extra water to restore slump, which permanently destroys compressive strength and causes uneven premature setting across the slab.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck explains from 3 years of union warehouse pours in New Jersey that trucks returning with a yard left after 1.5 hours get five fresh yards loaded on top and are watered down to fake slump. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-294` — ready_mix_delivery_qc (`PRIMARY`)
- **DON'T:** DO NOT pour or leave in place a "weak load" coming off the truck chute that looks like bare rocks and sand without cement paste.
- **WHEN:** Inspecting concrete consistency visually as it discharges from the ready-mix truck chute into wheelbarrows or forms.
- **WHY:** Under-batched or poorly mixed loads lacking sufficient Portland cement paste cannot bind the sand and coarse aggregate together, producing porous, friable sections where gravel floats to the surface and crumbles under traffic.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Haduck documents a failed 12-to-13-foot bay inside a Walmart floor where a cement-starved load segregated so badly that bare gravel came straight to the top. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-295` — ready_mix_delivery_qc (`PRIMARY`)
- **DON'T:** DO NOT assume consecutive ready-mix trucks on a multi-load slab pour have uniform strength or drying speed without checking each load.
- **WHEN:** Placing large continuous warehouse or commercial floors supplied by multiple sequential concrete trucks.
- **WHY:** Load-to-load variations in drum dwell time, added re-tempering water, or cement proportioning create localized weak bays and mismatched set times that wreck finishing schedules and produce isolated structural failure zones.
- **PROOF:** Mike Haduck Masonry ('RULES OF CONCRETE part 1'): Drawing on New Jersey union warehouse pours, Haduck notes one truck dries much faster or cures weaker than the next depending on batch age and cement content. ([source](https://www.youtube.com/watch?v=90W90JLiFgY))

### `REAL-297` — flatwork_reinforcement_doweling (`PRIMARY`)
- **DON'T:** DO NOT pour an exterior sidewalk against a house without drilling and doweling rebar into the foundation wall and adding perimeter rebar.
- **WHEN:** Forming and pouring concrete sidewalks or patios directly abutting an existing residential foundation wall.
- **WHY:** Without mechanical dowels pinned into the foundation and continuous perimeter rebar tying the slab together, differential soil settlement causes the independent sidewalk to sink, heave, or tilt back toward the house wall.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): The Handyman contrasts his doweled, perimeter-reinforced sidewalk against every unreinforced neighbor's walk in the neighborhood that settled toward or away from their houses. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-298` — concrete_mix_specification (`PRIMARY`)
- **DON'T:** DO NOT specify 3,000 PSI concrete for residential sidewalks or driveways where long-term crack and breakage resistance is needed.
- **WHEN:** Ordering ready-mix concrete strength for residential flatwork, walkways, and vehicle driveways.
- **WHY:** Lower cement-to-sand ratios in 3,000 PSI mixes yield substantially weaker compressive and flexural resistance, causing slabs to fracture easily under point loads, soil movement, or eventual demolition compared to 4,000–4,500 PSI concrete.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): After tearing out brittle 3,000 PSI concrete that broke apart easily, The Handyman upgraded the sidewalk to 4,000 PSI and recommends ~4,500 PSI for driveways. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-300` — concrete_form_stripping_finishing (`PRIMARY`)
- **DON'T:** DO NOT wait until the day after pouring to strip step forms or repair rough spots and honeycombing on exposed faces, especially in 98°F heat.
- **WHEN:** Pouring formed concrete steps or vertical edges during hot weather (~98°F) where initial set accelerates rapidly.
- **WHY:** Once concrete hardens overnight, surface voids, form lines, and honeycombing cannot be floated or troweled smooth monolithically, forcing brittle thin-patch repairs that fail to bond like fresh same-day finishing.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): In ~98°F weather, the crew stripped the step form 20–25 minutes into the pour while still workable to trowel out honeycombing immediately rather than waiting until tomorrow. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-301` — concrete_pour_crew_logistics (`PRIMARY`)
- **DON'T:** DO NOT attempt a ready-mix truck delivery solo without at least two workers or verifying you can beat the driver's 10-minute-per-yard unload clock.
- **WHEN:** Scheduling a ready-mix concrete truck pour into wheelbarrows and forms on residential flatwork.
- **WHY:** A single worker wheeling, dumping, shoveling, and screeding cannot keep pace with the 10-minute-per-yard truck schedule, risking standby penalties, premature set in the forms before screeding, and cold joints between loads.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): Explains that drivers give a lone worker 10 minutes per yard (only 25 minutes for 2.5 yards) to move, shovel, and screed concrete, requiring one person on the wheelbarrow and one placing/screeding. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-302` — concrete_edge_tooling (`PRIMARY`)
- **DON'T:** DO NOT leave poured sidewalk edges square or finish with only square-cornered trowels when a bullnose edge and rounded trowel prevent defects.
- **WHEN:** Performing final edge tooling and fine troweling on fresh concrete sidewalks and slabs.
- **WHY:** Untooled 90-degree slab corners concentrate impact stress and chip away easily after curing, while sharp-cornered trowels dig into fresh paste and leave permanent ridges and drag lines across the finished surface.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): Shows using an edging trowel to form a chip-resistant bullnose corner and switching to a trowel circular on both ends to eliminate finishing lines. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-303` — flatwork_subbase_drainage (`PRIMARY`)
- **DON'T:** DO NOT pour an exterior sidewalk without compacting a road-base subbase and sloping the slab grade away from the house foundation.
- **WHEN:** Preparing ground subbase and setting string/chalk-line elevations for exterior flatwork next to a building.
- **WHY:** Uncompacted soil settles unevenly under concrete weight, and flat or inward-sloped walks channel rainwater directly against the foundation wall, causing frost heave, subbase washout, and basement or crawlspace water intrusion.
- **PROOF:** The Handyman ('How To Pour Concrete That Will NEVER Crack'): Compacts road base beneath the forms and sets positive slope away from the house, contrasting neighborhood walks that pitched back toward foundations. ([source](https://www.youtube.com/watch?v=BQNvl98qWxw))

### `REAL-314` — flat_roof_substrate_prep (`PRIMARY`)
- **DON'T:** DO NOT prime or lay cover board and base sheet over loose old granules or solidified asphalt lumps on an aged flat roof.
- **WHEN:** Preparing a weathered, granule-depleted flat roof deck for a recover board and two-ply modified bitumen overlay.
- **WHY:** Loose granules and solidified asphalt ridges prevent uniform contact and primer bonding, creating a compromised substrate that causes poor adhesion and premature separation of the new base and cap sheets.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Fix Flat Roof Bayfield Ontario' explicitly cleaned off heavy loose granules and solidified asphalt before priming and laying cover board (Sopra-board) so the new base and cap sheets had a clean substrate. ([source](https://www.youtube.com/watch?v=1q2Qwbf05JU))

### `REAL-315` — flat_to_pitched_shingle_tie_in (`PRIMARY`)
- **DON'T:** NEVER butt a flat roof cover board, base sheet, or cap sheet against the bottom edge of adjacent shingles without tucking them up underneath at least the third course of shingles.
- **WHEN:** Tying a flat roof modified bitumen replacement into an adjacent sloped shingled roof section.
- **WHY:** If the flat roof layers stop at or below the bottom shingle edge instead of running up under the third course, wind-driven rain and runoff shedding down the pitched slope will travel backward beneath the membrane edge and leak into the building.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Fix Flat Roof Bayfield Ontario' tucked the Sopra-board, base sheet, and cap sheet up underneath the third course of shingles so water shedding down the pitched roof cannot back-flow under the membrane. ([source](https://www.youtube.com/watch?v=1q2Qwbf05JU))

### `REAL-316` — phased_roof_tie_in_weatherproofing (`PRIMARY`)
- **DON'T:** DO NOT leave a flat-roof-to-shingle tie-in without completed base sheet tuck-in and metal drip flashing while waiting days or weeks for a separate shingle replacement.
- **WHEN:** Completing a flat roof recover adjacent to old shingles scheduled to be replaced in one to two weeks.
- **WHY:** Leaving the transition un-flashed or untucked between phases exposes the upper membrane edge to rain events, allowing runoff from the old shingles to infiltrate behind the new flat roof system before the roofers return.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Fix Flat Roof Bayfield Ontario' tucked the base sheet up under the existing shingles and installed new metal drip flashing immediately so the roof stayed 100% watertight during the 1-2 week gap before shingle replacement. ([source](https://www.youtube.com/watch?v=1q2Qwbf05JU))

### `REAL-317` — flat_roof_window_sill_flashing (`PRIMARY`)
- **DON'T:** DO NOT skip tucking roofing membrane beneath a tight window frame sill clearance (even a single finger-width gap) or omit re-flashing and re-caulking the sill bottom.
- **WHEN:** Replacing a flat roof that terminates tightly underneath an exterior window frame with minimal vertical clearance.
- **WHY:** When clearance under a window frame is roughly one finger wide, stopping the membrane short of the frame leaves an unsealed capillary path where wind-driven rain and snowmelt running down the window casing seep straight behind the roof edge.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' worked the modified bitumen up into a finger-width clearance beneath the window frame, re-flashed the bottom of the window, and re-caulked the joint to stop infiltration. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))

### `REAL-319` — modified_bitumen_wall_lapping (`PRIMARY`)
- **DON'T:** DO NOT terminate the cap sheet lower than or flush with the top edge of the base sheet at a siding or wall tie-in; always run the cap sheet higher than the base sheet.
- **WHEN:** Torch-welding and layering base and cap sheets up behind removed siding or wall flashing at a roof-to-wall intersection.
- **WHY:** If the base sheet extends above the cap sheet or terminates at the same elevation, water running down the wall sheathing or behind siding can catch the exposed base-sheet lip and migrate underneath the two-ply assembly.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' explicitly ran the base sheet high up the wall behind the removed vinyl siding and ran the cap sheet seal even higher above it so water had no path to get back underneath. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))

### `REAL-320` — siding_removal_reinstallation (`PRIMARY`)
- **DON'T:** DO NOT strip existing vinyl siding off a roof-to-wall tie-in without numbering every removed panel in sequence before stacking them.
- **WHEN:** Temporarily removing vinyl siding courses around complex roof, window, and flashing intersections to install behind-wall waterproofing.
- **WHY:** Custom-cut end pieces, J-channel notches, and weathered panels around tight roof-to-window transitions will not align cleanly if mixed up, turning reassembly into trial-and-error guesswork that risks damaged locks or visible gaps.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' numbered every single removed piece of vinyl siding in a box so each panel went back into its exact original slot after the behind-siding flashing was completed. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))

### `REAL-323` — modified_bitumen_recover_vs_tearoff (`PRIMARY`)
- **DON'T:** DO NOT tear off an existing adhered modified bitumen membrane blindly when removal threatens to damage the underlying roof substrate and a cover-board overlay is feasible.
- **WHEN:** Inspecting a curling or granule-delaminated modified bitumen roof whose underlying substrate remains structurally sound.
- **WHY:** Ripping fully or partially adhered modified bitumen off an existing deck can splinter, gouge, or delaminate the substrate beneath, multiplying structural repair costs when encapsulating with cover board and a new two-ply system preserves the deck.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Goderich Damaged Flat Roof Quote' declined to tear off a failing 5-year-old modified bitumen roof to avoid damaging the existing substrate, specifying a cover-board layer and new two-ply modified system over top instead. ([source](https://www.youtube.com/watch?v=wMBS3nThXSo))

### `REAL-325` — eave_ice_dam_redundancy (`PRIMARY`)
- **DON'T:** DO NOT rely on a single protective layer at the front eave of a low-slope roof with active ice-damming history; add a second layer of ice-and-water shield.
- **WHEN:** Quoting or installing a flat/low-slope roof recover on a building front experiencing recurring winter ice dams.
- **WHY:** Ice dams trap standing meltwater directly at the perimeter eave and drive water backward uphill underneath standard single-layer membrane edges, causing recurring interior leaks along the front wall.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Goderich Damaged Flat Roof Quote' specified adding a second layer of ice-and-water shield along the front of the building specifically to block recurring ice-dam meltwater from backing underneath the membrane. ([source](https://www.youtube.com/watch?v=wMBS3nThXSo))

### `REAL-327` — cre_multifamily_agency_debt_prepayment (`PRIMARY`)
- **DON'T:** NEVER place a fixed-rate agency loan with yield maintenance on a short-term 3-to-5-year value-add multifamily deal.
- **WHEN:** When financing a commercial apartment syndication whose business plan requires rapid renovation and sale or refinance within 3 to 5 years.
- **WHY:** Yield maintenance enforces a daily-calculated prepayment penalty designed to make loan investors whole over a 7-to-10-year horizon, which can consume around 20% of potential investor returns when you exit a value-add deal early.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) on fixed-rate vs. floating-rate apartment loans, citing their own early-exit deals where fixed-rate prepayment penalties wiped out ~20% of investor returns. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-328` — cre_yield_maintenance_refinance_trap (`PRIMARY`)
- **DON'T:** DO NOT underwrite an agency fixed-rate commercial loan assuming you can refinance cheaply if market interest rates fall.
- **WHEN:** When locking in a Fannie Mae or Freddie Mac fixed-rate apartment loan carrying yield maintenance during an elevated-rate environment.
- **WHY:** Unlike residential mortgages, yield maintenance computes your exit penalty from the gap between your note rate, current market rates, and remaining loan years—so when rates drop and you try to refinance, the prepayment penalty actually gets larger to make bondholders whole.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) explaining the daily yield-maintenance formula on Fannie/Freddie loans, where falling interest rates trigger larger prepayment penalties upon early exit. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-329` — cre_loan_term_sheet_diligence (`PRIMARY`)
- **DON'T:** DO NOT sign a commercial multifamily agency loan based on a lender's fixed-rate and non-recourse pitch without auditing prepayment clauses.
- **WHEN:** When reviewing loan quotes and closing documents for Fannie Mae or Freddie Mac commercial apartment debt.
- **WHY:** Lenders routinely omit mentioning yield maintenance upfront because its daily calculation only hurts at exit; borrowers who close without checking discover the prepayment penalty only after signing, trapping the syndication in rigid debt or forcing a massive exit fee.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) recounting an apartment investor who did not realize his fixed-rate agency loan had a yield-maintenance prepayment penalty until after he signed the loan. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-330` — cre_debt_spread_underwriting (`PRIMARY`)
- **DON'T:** NEVER assume fixed-rate agency loan coupons move 1-to-1 with SOFR or Federal Reserve rate hikes when underwriting debt quotes.
- **WHEN:** When modeling fixed-rate commercial apartment debt during a Fed tightening cycle when borrowers stampede into fixed loans.
- **WHY:** Lenders widen their credit spreads both to protect their own borrowing margins and to capitalize on fixed-debt demand, causing non-linear rate spikes—such as agency fixed rates jumping 150 bps while SOFR rose only 30 to 40 bps—which breaks linear debt-cost assumptions.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) citing recent agency debt performance where fixed-rate agency loans rose 150 basis points while SOFR increased only 30 to 40 basis points. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-331` — cre_bridge_debt_rate_cap_hedging (`PRIMARY`)
- **DON'T:** DO NOT wait until the Federal Reserve is actively announcing aggressive rate hikes to purchase an interest rate cap on floating-rate bridge debt.
- **WHEN:** When structuring or holding a floating-rate commercial apartment bridge loan before aggressive monetary tightening is priced in.
- **WHY:** Once the Fed begins aggressively announcing rate hikes, rate cap insurance becomes astronomically expensive to buy; failing to purchase a low-strike cap preemptively (such as a 25 bps / 0.25% cap bought before hikes) forfeits cheap protection that pays cash flow back as rates climb.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) contrasting astronomical cap pricing during Fed hike announcements with her team's prior-year 25 bps (0.25%) rate cap purchase that generated cash flows. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-332` — cre_bridge_debt_liquidity_reserves (`PRIMARY`)
- **DON'T:** DO NOT close a floating-rate bridge loan syndication without dedicated cash reserves sized to subsidize cash flow during rate spikes.
- **WHEN:** When capitalizing a value-add commercial apartment deal with floating-rate bridge debt exposed to base-rate hikes and downturns.
- **WHY:** Rising interest rates directly erode bottom-line operating cash flow as debt service climbs; without substantial cash reserves earmarked to cover shortfalls during down periods or rate surges, the property cannot ride out the bridge loan term.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) advising active commercial apartment investors to save large cash reserves to combat rising floating interest rates and ride out down periods. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-333` — cre_long_term_hold_bridge_mismatch (`PRIMARY`)
- **DON'T:** DO NOT finance a 7-to-10-year long-term buy-and-hold apartment investment with a 3-to-5-year floating-rate bridge loan.
- **WHEN:** When acquiring a commercial multifamily asset intended for a long-term 7-to-10-year hold rather than a rapid 3-to-5-year value-add exit.
- **WHY:** Bridge debt carries a short 3-to-5-year term and floating rates tied to Fed hikes, exposing a long-term hold to ongoing cash-flow compression, expensive rate-cap renewals, and maturity mismatch instead of utilizing lower, non-recourse long-term fixed agency debt.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) contrasting 3-to-5-year floating bridge loans for short value-add executions against 7-to-10-year non-recourse fixed agency loans for long-term holds. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-334` — cre_syndication_lp_due_diligence (`PRIMARY`)
- **DON'T:** DO NOT invest passively as an LP in a multifamily syndication without verifying the GP's exact loan type, prepayment penalties, and exit-strategy fit.
- **WHEN:** When vetting an apartment syndication offering as a passive limited partner before committing capital.
- **WHY:** If the GP pairs the wrong debt with the business plan—such as yield-maintenance agency debt on a quick value-add exit or under-reserved floating debt—prepayment penalties or rising debt service directly wipe out investor cash flow and equity returns.
- **PROOF:** Elisa Zhang (EZ Financial Independence University) urging passive apartment syndication investors to ask general partners what loan they are getting, how it fits the strategy, and what prepayment penalties apply. ([source](https://www.youtube.com/watch?v=DVr9rbNdenQ))

### `REAL-335` — cre_syndication_gp_team_structuring (`PRIMARY`)
- **DON'T:** NEVER attempt to syndicate and operate multifamily deals as a solo generalist GP using 2014-era underwriting assumptions when cap-rate spreads are compressed.
- **WHEN:** When structuring a commercial multifamily syndication in a mature market lacking 400 to 500 bps cap-rate-to-debt spreads and unrenovated mom-and-pop inventory.
- **WHY:** Buying 9–10% cap rates with 5% debt (400–500 bps spread) on low-debt mom-and-pop properties once yielded 10%+ cash-on-cash with huge margin for error; without that spread cushion or low-hanging value-add, operational amateurism breaks deals that now require specialized teams.
- **PROOF:** Dustin Miles (Momentum Multifamily, 18 deals since 2014, on Accredited Investor Edge) contrasting 2014's 9–10% cap / 5% debt solo syndication era with 2025's requirement for specialized multi-person teams. ([source](https://www.youtube.com/watch?v=1ItbU5unHN0))

### `REAL-344` — cre_exit_cap_rate_sensitivity (`PRIMARY`)
- **DON'T:** NEVER model flat or compressing exit cap rates in multifamily syndication pro-formas without stress-testing at least a 100 bps cap expansion and distressed comps.
- **WHEN:** Underwriting 3-to-5-year exit valuations and refinance appraisals on stabilized or value-add commercial multifamily properties.
- **WHY:** Cap-rate expansion destroys asset value even when property operations hold steady, and nearby forced foreclosure trades create lower comparable sales that drag down appraised values across healthy neighboring properties during refinance sizing.
- **PROOF:** The REIT Files shows that on a $25M apartment building with flat NOI, a 1 percentage point (100 bps) rise in exit cap rate drops appraised value by over $4M, while every discounted foreclosure sale in the submarket resets appraisal comps downward for spotless, fully leased neighbors. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-345` — cre_value_add_capex_budgeting (`PRIMARY`)
- **DON'T:** DO NOT underwrite value-add unit renovation budgets at static spot contractor and material prices without substantial inflation contingencies before half the units turn.
- **WHEN:** Budgeting multi-year heavy or light interior unit-renovation CapEx draws inside a short-term bridge-financed multifamily business plan.
- **WHY:** Cost escalation mid-project exhausts the CapEx reserve before enough units are renovated to lift property-wide NOI, leaving the asset stranded with unrenovated units, flat income, and an un-refinanceable bridge loan at maturity.
- **PROOF:** The REIT Files documents how 2022 Sunbelt syndicators saw contractor and material inflation chew through entire renovation budgets before half the units were turned over, stalling the rent lifts needed to clear bridge exit debt yield hurdles. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-346` — cre_syndication_opex_underwriting (`PRIMARY`)
- **DON'T:** NEVER extrapolate historical operating expense ratios or 8% annual rent growth into Sunbelt markets exposed to new supply, property insurance surges, and tax reassessments.
- **WHEN:** Building multi-year NOI projections for 1980s–1990s Sunbelt apartment acquisitions competing against newly delivered Class-A supply.
- **WHY:** Renters refuse to pay premiums for painted 1980s units when new properties across the street offer concessions, flattening top-line growth to ~1.4% while non-controllable insurance and tax hikes permanently compress NOI and break DSCR covenants.
- **PROOF:** The REIT Files highlights that across Texas and Florida, property insurance surges, tax reassessments, and elevated payroll, utilities, and turnover costs permanently raised OpEx ratios while Sunbelt vacancies ran 200–400 bps above 5-year averages and rent growth slowed to 1.4%. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-347` — cre_debt_market_risk_benchmarking (`PRIMARY`)
- **DON'T:** DO NOT use insured-bank multifamily delinquency rates (~1.41%) to gauge distress risk in securitized CMBS or private CRE CLO syndication bridge pools.
- **WHEN:** Evaluating market-wide multifamily credit health or pitching syndication safety to LPs using headline bank-book default statistics.
- **WHY:** Traditional banks underwrote lower initial leverage and grant quiet bilateral workout extensions, hiding the severe structural maturity defaults occurring inside non-bank CRE CLO bridge pools and securitized CMBS trusts governed by rigid bond-holder hurdles.
- **PROOF:** The REIT Files contrasts three distinct debt buckets: $667.6B in insured-bank apartment loans had 1.41% delinquency (down from 1.47% in Q1), whereas Trepp securitized multifamily CMBS hit 8.04% delinquency (11.49% special servicing; 81% matured balloons) and 2021–2022 CRE CLO bridge pools hit 28% distress in Credit IQ data—nearly 20x the bank rate. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-348` — cre_agency_exit_liquidity (`PRIMARY`)
- **DON'T:** NEVER assume Fannie Mae and Freddie Mac annual lending caps ($88B each) guarantee an open refinance exit for market-rate luxury Sunbelt value-add renovations.
- **WHEN:** Relying on headline agency liquidity figures as an assumed takeout backstop for market-rate value-add apartment deals.
- **WHY:** Half of the agency mandate is ring-fenced for affordable housing and the remaining capacity enforces strict 1.25x DSCR tests (requiring a >7.6% debt constant cushion at 6.6% over 30 years), leaving non-stabilized luxury renovations locked out of agency exits.
- **PROOF:** The REIT Files explains that although federal regulators set 2026 caps at $88B each ($176B total) for Fannie Mae and Freddie Mac, half of those caps prioritize affordable housing and every loan is strictly gated behind a 1.25x DSCR test, shutting the door on under-covered luxury renovations. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-349` — cre_multifamily_debt_structuring (`PRIMARY`)
- **DON'T:** NEVER rely on 95%+ physical occupancy and smooth day-to-day property operations to protect a multifamily deal financed with variable-rate floating debt.
- **WHEN:** Evaluating interest-rate risk on stabilized or near-stabilized commercial multifamily assets carrying floating or uncapped variable debt.
- **WHY:** Once occupancy approaches 95–96%, upside cash flow is capped while floating debt service scales without limit during rapid rate hikes, creating an unpayable negative-cash-flow gap that forces foreclosure even on well-operated buildings.
- **PROOF:** Stephen Lee-Thomas ("When Real Estate Gets Real" / Investor Pipeline Engine) recounts his own multifamily foreclosure battle scar where operations ran great at 95–96% occupancy yet the property still could not pay its variable-rate mortgage and went through foreclosure; The REIT Files likewise notes 90%-full apartments default the morning an 80% bridge balloon matures. ([source](https://www.youtube.com/watch?v=ImjL84AyefQ))

### `REAL-350` — cre_workout_and_capital_markets (`PRIMARY`)
- **DON'T:** DO NOT diagnose or underwrite a post-COVID high-rate over-leverage downturn as a 2008–2009 banking credit-liquidity freeze.
- **WHEN:** Structuring workouts, distressed acquisitions, or debt restructurings during a rate-shock cycle when capital remains available in the broader market.
- **WHY:** Waiting for credit markets to "unfreeze" fails when debt liquidity already exists; the underlying failure is an individual property capitalization math problem that requires writing down/right-sizing leverage or forcing a sale rather than expecting cheap liquidity to bail out excess debt.
- **PROOF:** Jacob Clopton (founder of Clopton Capital, ~20 years in CRE finance and interest-rate futures) distinguishes 2008–2009, when interbank and credit liquidity dried up overnight, from the current cycle where liquidity is abundant and 90%+ occupied properties fail purely due to over-levered capital stacks and higher cost of capital. ([source](https://www.youtube.com/watch?v=ImjL84AyefQ))

### `REAL-351` — cre_syndication_equity_sourcing (`PRIMARY`)
- **DON'T:** DO NOT take on a mandate to go out and cold-source LP equity for a specific CRE deal unless you already have aligned LP investors in your stable.
- **WHEN:** Deciding whether to commit to raising LP equity on a transaction-by-transaction basis as a capital advisor or co-GP.
- **WHY:** Unlike debt markets where standardized underwriting lets brokers locate new lenders on demand, LP equity relies on deep pre-existing trust and mandate fit; cold-prospecting LP checks mid-deal consistently stalls out and blows closing timelines.
- **PROOF:** Jacob Clopton (Clopton Capital) states that while his firm can build capital markets around senior or sub debt even without an existing lender in-house, for higher cap-stack LP equity "if I don't have an LP investor for this particular deal, I don't go out and try and find it, right? I mean that doesn't work." ([source](https://www.youtube.com/watch?v=ImjL84AyefQ))

### `REAL-356` — value_add_capex_operations (`PRIMARY`)
- **DON'T:** NEVER starve property maintenance, renovation CapEx, or contractor payments to cover rising debt service in a value-add apartment deal.
- **WHEN:** When rising interest expenses or operating costs begin squeezing net cash flow during a multifamily value-add business plan.
- **WHY:** Cutting maintenance triggers a value-subtract death spiral: physical deterioration (pests, broken windows, overflowing dumpsters, halted mail delivery) drives out good paying tenants, rising vacancy further slashes revenue, unpaid contractors file lawsuits, and insolvency accelerates.
- **PROOF:** Cashflow Anatomy ('How One Man Lost 3,200 Apartments in a Single Morning') breakdown of Timber Ridge—where USPS halted mail delivery amid roaches, rats, and broken windows—and a January 2023 contractor lawsuit for $1.6 million in unpaid work. ([source](https://www.youtube.com/watch?v=yRr9z1RVWr0))

### `REAL-358` — syndicator_track_record_underwriting (`PRIMARY`)
- **DON'T:** DO NOT back operators with no cross-cycle real estate track record who rapidly scale hundreds of millions in peak-market acquisitions using mostly other people's money.
- **WHEN:** When vetting a general partner during late-cycle bull markets (such as 2021–2022) where aggressive capital raising masks operational inexperience.
- **WHY:** Zero-rate bull markets reward leverage and rapid asset accumulation over underwriting discipline; an inexperienced operator scaling to 7,000 units and $500M in four years with other people's money lacks the balance sheet and cycle-tested risk controls to survive tightening, wiping out the entire empire in 18 months.
- **PROOF:** Cashflow Anatomy ('How One Man Lost 3,200 Apartments in a Single Morning') case study of former IT professional Jay Gajaveli (Applesway Investment Group), who built a $500M / 7,000-unit portfolio in ~4 years and lost 3,200 units in 18 months. ([source](https://www.youtube.com/watch?v=yRr9z1RVWr0))

### `REAL-359` — interest_rate_cycle_underwriting (`PRIMARY`)
- **DON'T:** NEVER underwrite a multi-year value-add acquisition on the assumption that near-zero entry interest rates will persist until refinance or exit.
- **WHEN:** When modeling debt service coverage and exit refinance proceeds at historic interest-rate troughs.
- **WHY:** Treating temporarily near-zero floating rates as a permanent baseline converts real estate investing into a naked directional macro bet on interest-rate policy; even a rapid tightening cycle doubles debt service and destroys exit refinance feasibility.
- **PROOF:** Cashflow Anatomy ('How One Man Lost 3,200 Apartments in a Single Morning') autopsy finding that betting on rates staying at 2021 near-zero levels was 'gambling with a lender's money and calling it strategy.' ([source](https://www.youtube.com/watch?v=yRr9z1RVWr0))

### `REAL-360` — cre_clo_pool_distress_analysis (`PRIMARY`)
- **DON'T:** DO NOT treat low early-stage CRE CLO pool distress rates as proof of collateral health while the 2-year reinvestment window is open or while issuers are buying troubled loans out of trusts.
- **WHEN:** When analyzing non-bank bridge loan securitization (CRE CLO) pools for signs of deteriorating multifamily credit quality.
- **WHY:** Once the 2-year reinvestment window closes, healthy loans pay off and leave troubled mortgages concentrated inside the pool, and the moment issuers prioritize conserving liquidity over buying stalled loans out of the trust, headline distress spikes sharply (jumping from 19% to 28%).
- **PROOF:** The REIT Files ('Why Apartment Syndications Trigger Surprise LP Capital Calls') breakdown of non-bank CRE CLO pool dynamics showing distress jumping from 19% to 28% once reinvestment closes and issuer buyouts stop. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-363` — mortgage_reit_10q_credit_audit (`PRIMARY`)
- **DON'T:** DO NOT buy high-yielding multifamily bridge mortgage REITs for steady income without auditing Form 10-Q non-performing loans, serial loan modifications, and consolidated VIE debt.
- **WHEN:** When underwriting public non-bank bridge lenders whose trailing dividend history appears stable to income investors.
- **WHY:** Bridge borrower defaults and serial loan modifications compress cash earnings and trigger net losses rapidly—erasing a decade of dividend growth as quarterly payouts step down to zero while consolidated variable interest entity (VIE) debt magnifies balance-sheet strain.
- **PROOF:** The REIT Files ('Why Apartment Syndications Trigger Surprise LP Capital Calls') walkthrough of Arbor Realty Trust's October 30 Form 10-Q showing an $85.4M Q3 net loss, 32 NPLs ($647.6M), 13 Q2–Q3 loan modifications, $3.64B VIE debt against $4.57B VIE assets, and dividend suspension from 43¢ to 30¢ to 17¢ to $0. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-364` — nonbank_bridge_adverse_selection (`PRIMARY`)
- **DON'T:** DO NOT equate aggressive non-bank debt-fund deal volume with sound collateral quality when regulated banks are passing on the same multifamily bridge loans.
- **WHEN:** When comparing conservative fixed-rate long-term housing operators against high-leverage non-bank bridge lenders competing for deal flow at market peaks.
- **WHY:** Regulated banks avoid aggressive bridge deals with stretched underwriting; non-bank debt funds win that exact adversely selected deal flow and package the floating-rate mortgages into CLOs, leaving them disproportionately exposed when market stress hits.
- **PROOF:** The REIT Files ('Why Apartment Syndications Trigger Surprise LP Capital Calls') contrast between banks that avoided aggressive boom-era bridge loans and non-bank debt funds/mortgage REITs that won them and packaged them into CLOs. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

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

## Tier B — Behavioral, Cognitive & Social Mechanics (10)

### `REAL-263` — sponsor_underwriting_audit (`PRIMARY`)
- **DON'T:** NEVER assume a sponsor who guessed renovation costs without contractor bids used conservative leasing assumptions elsewhere in the pro forma.
- **WHEN:** Auditing a syndicator or sponsor's value-add underwriting model when one side of the budget relies on unverified estimates.
- **WHY:** Unverified capex guesses and aggressive rent assumptions stem from the same behavioral root cause—wishful spreadsheet underwriting—meaning unvetted cost lines signal correlated overstatement across revenue and return projections.
- **PROOF:** Deko Capital Insights ('Why Value-Add Budgets Fails') observes that the exact deals running wildly over budget are frequently the same deals leasing below range because spreadsheet optimism in budgeting almost always guarantees optimism in leasing projections. ([source](https://www.youtube.com/watch?v=8ndp5yGEI7A))

### `REAL-270` — commercial_construction_underwriting (`PRIMARY`)
- **DON'T:** DO NOT underwrite or pitch commercial construction financing like a residential A-lender borrower-income box; commercial lenders qualify the asset's structure rather than binary borrower checklists.
- **WHEN:** Transitioning from residential mortgage brokering or borrowing into commercial construction and CMHC MLI Select takeout financing.
- **WHY:** Treating commercial construction as a rigid personal-income approval leads brokers and sponsors to misprice asset-level cash flow, capital structure, and non-traditional structuring levers needed to get complex construction-to-permanent deals approved.
- **PROOF:** Hardik Sohi (Peak Hill Capital, formerly Merix and CMI) on Clover Mortgage's 'Mortgages Uncensored' explains that residential A-lending is a black-and-white borrower-qualification box, whereas commercial and construction lending shifts focus to qualifying the asset and creatively structuring variable-heavy deals. ([source](https://www.youtube.com/watch?v=2D59omqS2sI))

### `REAL-285` — joint_ownership_repair_governance (`PRIMARY`)
- **DON'T:** DO NOT enter joint-ownership real estate without protections against a co-owner majority voting down or stalling critical structural repair assessments.
- **WHEN:** When evaluating or holding an individual unit in a jointly owned condominium or HOA building where major capital repairs require a majority vote.
- **WHY:** A cost-averse majority can hold safety-conscious minority owners hostage by delaying urgent remediation; if structural decay escalates toward collapse, the minority owner is trapped between staying in an unsafe building or selling a lethal defect to an unwitting buyer.
- **PROOF:** HN Veteran themaninthedark in "Miami building collapse: Letter in April warned of worsening damage" analyzing how joint-ownership voting traps minority condo owners when majorities block repairs. ([source](https://news.ycombinator.com/item?id=27686670))

### `REAL-286` — structural_warning_normalization (`PRIMARY`)
- **DON'T:** DO NOT discount repeated structural damage warnings simply because earlier engineering reports passed without immediate visible failure.
- **WHEN:** When reviewing sequential structural engineering inspection reports or letters warning of worsening building damage over multiple years.
- **WHY:** When earlier warnings produce no immediate catastrophe, boards and owners normalize the risk and defer action even as deterioration accelerates (as with the 2018 report and April warning letter preceding the Miami condo collapse).
- **PROOF:** HN Veteran themaninthedark and the BBC report cited in "Miami building collapse: Letter in April warned of worsening damage" discussing how earlier warnings (2018 report and April letter) can lull stakeholders into inaction when no immediate consequence occurs. ([source](https://news.ycombinator.com/item?id=27686670))

### `REAL-321` — shingle_tie_in_aesthetics (`PRIMARY`)
- **DON'T:** DO NOT discard intact aged shingles and substitute new shingles during a flat-roof tie-in when the existing shingles can be carefully salvaged and reinstalled.
- **WHEN:** Removing lower courses of an existing sloped shingle roof to tuck new flat-roof membrane and flashing underneath.
- **WHY:** New shingles have not weathered at the same rate as the surrounding roof, creating an obvious color mismatch and visible patch-job appearance that triggers homeowner dissatisfaction even when the roof is watertight.
- **PROOF:** Legacy Flat Roofing & Sheet Metal in 'Sampson Flat Roof Leak' carefully saved and reinstalled the original aged shingles after tying in the flat roof underneath so the finished repair blended seamlessly rather than looking like a patch job. ([source](https://www.youtube.com/watch?v=514s4P4jLu4))

### `REAL-336` — cre_operator_education_vetting (`PRIMARY`)
- **DON'T:** DO NOT pay upfront fees to real estate investing coaches or mentors who lack a verifiable physical office or public presence.
- **WHEN:** When hiring real estate coaches or educational programs while scaling from residential deals into multifamily syndication.
- **WHY:** Unanchored real estate coaches frequently collect upfront fees and disappear without delivering mentorship; selecting an organization with a real physical office and public accountability (such as radio presence) prevents total abandonment after payment.
- **PROOF:** Dustin Miles (Momentum Multifamily, on Accredited Investor Edge) recounting paying multiple early real estate coaches who disappeared before finding Lifestyles, which maintained a physical office and radio presence. ([source](https://www.youtube.com/watch?v=1ItbU5unHN0))

### `REAL-337` — cre_seminar_upsell_psychology (`PRIMARY`)
- **DON'T:** DO NOT bring payment methods or buy $1,000+ back-of-the-room course packages at real estate seminars using artificial scarcity pitches.
- **WHEN:** When attending real estate investing conferences where presenters transition from education into urgent product upsells.
- **WHY:** Seminar salespeople manufacture fake scarcity ('only what we have in the back of the room') to trigger social panic, driving attendees to sprint to the back and drop $1,000+ on replicable CD packages they would reject with normal due diligence.
- **PROOF:** Dustin Miles (Momentum Multifamily, on Accredited Investor Edge) describing early real estate conferences selling $1,000 CDs via tactical scarcity, advising attendees to leave their wallets at home. ([source](https://www.youtube.com/watch?v=1ItbU5unHN0))

### `REAL-352` — cre_syndication_lp_cashflow_metrics (`PRIMARY`)
- **DON'T:** NEVER treat an accruing 8% preferred return in a syndication model as proof of cash health or insulation against a dilutive LP capital call.
- **WHEN:** Reviewing quarterly LP updates or syndication pitch decks advertising high preferred returns alongside suspended distributions and bridge debt.
- **WHY:** Paper pref accruals mask ongoing operational and escrow cash burn; when a bridge maturity or cap renewal hits, LPs face a prisoner's dilemma between wiring fresh capital into a distressed loan or suffering severe dilution from rescue equity.
- **PROOF:** The REIT Files warns that 8% preferred return hurdles accrue purely on paper without a single dollar leaving the bank, leaving passive doctors, engineers, and retirees blindsided by formal capital call letters where declining to wire fresh cash allows rescue capital to dilute their equity stake. ([source](https://www.youtube.com/watch?v=OrzjEGuHsjY))

### `REAL-354` — lp_debt_underwriting_diligence (`PRIMARY`)
- **DON'T:** DO NOT wire LP equity into a real estate syndication based on pitch-deck income projections without reading the loan agreement debt terms and stress-testing cash flow for a 300-bps (3-point) rate hike.
- **WHEN:** When evaluating any syndication offering memorandum or webinar pitch as a passive limited partner before committing capital.
- **WHY:** Pitch decks highlight projected income and value-add upside while burying floating-rate reset mechanics inside a single paragraph of a 200-page loan agreement; failing to model what happens when the cost of money rises 3 points leaves LPs blind to immediate cash-flow wipeout and foreclosure.
- **PROOF:** Cashflow Anatomy ('How One Man Lost 3,200 Apartments in a Single Morning') postmortem noting hundreds of six-figure passive investors failed to ask whether the debt was fixed or floating or model a 3-point rate increase. ([source](https://www.youtube.com/watch?v=yRr9z1RVWr0))

### `REAL-355` — syndication_gp_fee_alignment (`PRIMARY`)
- **DON'T:** DO NOT invest in a multifamily syndication where the sponsor collects upfront acquisition fees at closing and ongoing gross-rent management fees without downside performance alignment.
- **WHEN:** When reviewing the sponsor compensation waterfall and fee schedule in a real estate syndication offering before wiring funds.
- **WHY:** Fees taken off the top at closing and on every dollar of collected rent allow the general partner to extract millions in cash even while the underlying deal bleeds out and incinerates 100% of passive LP equity, creating structural misalignment from day one.
- **PROOF:** Cashflow Anatomy ('How One Man Lost 3,200 Apartments in a Single Morning') analysis of Applesway Investment Group's fee structure, where Jay Gajaveli collected acquisition and management fees while LPs lost their retirement and college funds. ([source](https://www.youtube.com/watch?v=yRr9z1RVWr0))
