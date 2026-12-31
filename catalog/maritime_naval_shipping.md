# Naval Architecture, Submarines & Shipping — Negative-Space Constraints (`40` verified)

> Free surface effect, parametric rolling, bow-door capsizing (Estonia/Herald), Vasa & squat  
> **Compressed constraints:** `40` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (29)

### `SHIP-001` — ballast_water_biosecurity
- **DON'T:** DO NOT discharge untreated coastal ballast water taken from one region into a different port of call during cargo loading.
- **WHEN (Context/Regime):** Cruise ships, large tankers, and bulk cargo carriers taking on coastal ballast after unloading cargo or discharging wastewater in one region and deballasting while loading cargo at the next port of call.
- **WHY IT BREAKS:** Coastal ballast water entrains plants, animals, viruses, and bacteria—including non-native, nuisance, and exotic species—that establish in destination waters, causing extensive ecological and economic damage to aquatic ecosystems plus severe human health hazards including death.
- **PROOF:** Ballast Water Management Convention (entered into force September 2017) and U.S. national regulations governing cruise ships, large tankers, and bulk cargo carriers. ([source](https://en.wikipedia.org/wiki/Ballast_water_discharge_and_the_environment))

### `SHIP-002` — bulk_cargo_stability
- **DON'T:** DO NOT carry unbound aggregates of small solid objects (seeds, gravel, or crushed ore) across cargo holds or decks without securing against lateral shift.
- **WHEN (Context/Regime):** Carriage of granular bulk solids in holds or on decks exposed to operator-induced motions or wave and wind sea states.
- **WHY IT BREAKS:** Unbound small solid aggregates approximate the behavior of liquids under hull attitude changes, flowing laterally to generate a free-surface destabilizing moment that can make the vessel unstable and capsize.
- **PROOF:** Free surface effect instability documented for unbound seeds, gravel, and crushed ore cargoes. ([source](https://en.wikipedia.org/wiki/Free_surface_effect))

### `SHIP-003` — damage_stability_and_lifesaving
- **DON'T:** DO NOT rely solely on conventional port-and-starboard lifeboat capacity incapable of steep-list deployment on a top-heavy passenger ship.
- **WHEN (Context/Regime):** Side-impact hull breach and asymmetric water ingress on a top-heavy passenger liner.
- **WHY IT BREAKS:** Asymmetric flooding in a top-heavy hull produces an immediate, severe list that prevents lowering davit lifeboats on the high/tilted side, instantly eliminating half the vessel's lifesaving craft during emergency abandonment.
- **PROOF:** Collision and sinking of Italian ocean liner SS Andrea Doria off Nantucket on 25–26 July 1956, where immediate severe starboard listing rendered half of her lifeboats unusable (46 dead; 1,660 rescued only because nearby ships arrived while she remained afloat >11 hours). ([source](https://en.wikipedia.org/wiki/SS_Andrea_Doria))

### `SHIP-004` — evacuation_and_lifesaving
- **DON'T:** NEVER rely on slow sequential davit-lowering of lifeboats as primary evacuation when underwater hull breaches can sink a liner in under 20 minutes.
- **WHEN (Context/Regime):** Catastrophic underwater hull breaches (such as torpedo impacts) on large passenger liners producing rapid sink times (~18 minutes).
- **WHY IT BREAKS:** Manual davit lowering of dozens of boats requires far longer than 18 minutes and jams under rapid list, stranding the majority of boats and passengers before the ship goes under.
- **PROOF:** RMS Lusitania sank ~18 minutes after U-20's torpedo strike on 7 May 1915; only 6 of several dozen lifeboats and rafts were successfully lowered, leaving 763 survivors out of 1,960 aboard. ([source](https://en.wikipedia.org/wiki/RMS_Lusitania))

### `SHIP-005` — extreme_sea_states
- **DON'T:** DO NOT size open-ocean ships or isolated offshore structures (lighthouses, platforms) solely for forecast significant wave height (Hs) without margin for waves exceeding 2× Hs (or crests > 1.25× Hs).
- **WHEN (Context/Regime):** Open-ocean transit and offshore structures in high winds and strong currents where crest-trough linear superposition or nonlinear modulational instability (Peregrine soliton / NLS) concentrates wave energy.
- **WHY IT BREAKS:** Physical wave merging and modulational instability draw energy from surrounding waves to create transient rogue waves exceeding 2× Hs—up to ~3× surrounding wave height for Peregrine solitons and ~5× for higher-order breathers—overwhelming structural strength and freeboard designed only for Hs.
- **PROOF:** Oceanographic rogue-wave threshold (>2× Hs height, >1.25× Hs crest) and Peregrine soliton / higher-order breather wave-tank demonstrations. ([source](https://en.wikipedia.org/wiki/Rogue_wave))

### `SHIP-006` — extreme_sea_states
- **DON'T:** DO NOT ignore inverse "rogue hole" trough depths exceeding 2× Hs when assessing hull girder sag, slamming, and offshore air-gap/buoyancy margins.
- **WHEN (Context/Regime):** Open-ocean and continental-shelf sea states (such as the North Sea) subject to nonlinear wave focusing.
- **WHY IT BREAKS:** A rogue hole depresses the sea surface more than twice the significant wave height below surrounding waves, abruptly removing local hull buoyancy support and exposing hulls and platforms to extreme drop/slamming loads.
- **PROOF:** North Sea oil platform rogue-hole field recording and wave-tank replication (>2× Hs trough depth). ([source](https://en.wikipedia.org/wiki/Rogue_wave))

### `SHIP-007` — hull_hydrodynamics
- **DON'T:** NEVER assume a displacement sailing hull's level-trim waterline length remains constant when predicting hull speed under heel.
- **WHEN (Context/Regime):** Displacement sailing vessels heeling significantly away from a level-trimmed flotation plane under wind load.
- **WHY IT BREAKS:** Heeling alters the three-dimensional intersection between hull geometry and the water surface, significantly shifting effective waterline length and dynamically changing wave-making hull speed.
- **PROOF:** Displacement-hull lines-plan hydrodynamics where sailing boat waterline length changes significantly as the boat heels, dynamically altering hull speed. ([source](https://en.wikipedia.org/wiki/Waterline))

### `SHIP-008` — hull_hydrodynamics_propulsion
- **DON'T:** DO NOT operate marine vessel hulls or submerged propulsion systems without anti-fouling coatings (biocidal or non-toxic) or biofouling removal.
- **WHEN (Context/Regime):** Continuous water immersion of watercraft hulls and propulsion components where microorganisms, plants, algae, and small animals accumulate.
- **WHY IT BREAKS:** Biofouling accumulation increases both hydrodynamic volume and hydrodynamic friction—raising drag by up to 60%, cutting speeds by up to 10%, requiring up to 40% more fuel (where fuel is up to half of marine transport costs), damaging hull structure and propulsion systems, and raising CO2 and SO2 emissions by 38% to 72%.
- **PROOF:** Marine vessel biofouling measurements showing up to 60% drag penalty, 10% speed loss, and 40% fuel-burn increase. ([source](https://en.wikipedia.org/wiki/Biofouling))

### `SHIP-009` — hydrostatic_stability
- **DON'T:** NEVER concentrate heavy ordnance and decorative superstructure mass high in the upper hull without compensating lower-hull ballast and stability margin.
- **WHEN (Context/Regime):** Design and outfitting of heavily armed multi-deck warships prior to sea trials in open harbor winds.
- **WHY IT BREAKS:** Excess topside weight raises the vessel's center of gravity so close to or above its stability margin that even a modest wind gust slightly stronger than a breeze generates an unrecoverable heeling moment, capsizing and flooding the hull within minutes.
- **PROOF:** Vasa (10 August 1628) carried heavy bronze cannons and ornate upper-hull structures that left her dangerously top-heavy; she capsized and sank ~1,300 m into her maiden voyage in Stockholm harbor after encountering a wind stronger than a breeze. ([source](https://en.wikipedia.org/wiki/Vasa_%28ship%29))

### `SHIP-010` — hydrostatic_stability
- **DON'T:** NEVER execute sharp turns at high speed or allow cargo shifts and flooding to heel a vessel past its angle of positive static stability.
- **WHEN (Context/Regime):** High-speed planing turns, beam-sea wave knockdowns/broaching, or vessels with unsecured cargo or compartment flooding.
- **WHY IT BREAKS:** Lateral turning acceleration, wave torque, or internal mass shift drives roll angle beyond the angle of positive static stability where righting arm disappears, rolling the vessel onto its side or inverting it upside down.
- **PROOF:** Marine hydrostatic capsizing mechanics observed across high-speed boats turning too fast and displacement ships suffering broaching, knockdown, cargo shifting, or internal flooding. ([source](https://en.wikipedia.org/wiki/Capsizing))

### `SHIP-011` — hydrostatic_stability
- **DON'T:** NEVER expect a capsized vessel to self-right passively unless it retains enough flotation to stay afloat and is unstable while inverted.
- **WHEN (Context/Regime):** Post-capsize recovery of boats rolled inverted by wave action or wind knockdown without external mechanical righting.
- **WHY IT BREAKS:** Without adequate reserve flotation the inverted hull sinks, and if its hull/mass distribution has a stable inverted equilibrium, it remains trapped upside down indefinitely unless external mechanical work rights it.
- **PROOF:** Self-righting naval design criteria requiring both sufficient intact flotation to prevent sinking and an absence of static stability in the inverted attitude. ([source](https://en.wikipedia.org/wiki/Capsizing))

### `SHIP-012` — intact_and_damage_stability
- **DON'T:** NEVER operate a vessel with partially filled ("slack") liquid tanks instead of keeping tanks "pressed up" (full) or empty when stability margin is constrained.
- **WHEN (Context/Regime):** Watercraft undergoing operator-induced maneuvers or wave- and wind-driven sea states that change hull attitude with unpressed liquid tanks.
- **WHY IT BREAKS:** Unrestrained liquid in a slack tank shifts dynamically with changes in tank attitude, creating the free surface effect that degrades transverse stability and can cause the watercraft to capsize.
- **PROOF:** Free surface effect capsize mechanism in slack vs. pressed-up marine tanks. ([source](https://en.wikipedia.org/wiki/Free_surface_effect))

### `SHIP-013` — intact_ship_stability
- **DON'T:** DO NOT maximize a passenger ship's metacentric height (GM) without an upper bound in pursuit of static overturning resistance.
- **WHEN (Context/Regime):** Designing or ballasting passenger vessels where GM equals the vertical distance between center of gravity and metacentre.
- **WHY IT BREAKS:** While larger GM increases initial static stability against overturning, GM governs the hull's natural rolling period; an excessively large GM shortens the roll period into stiff, violent accelerations that are severely uncomfortable and hazardous for passengers.
- **PROOF:** Naval architecture metacentric height (GM) vs. natural roll-period trade-off for passenger ships. ([source](https://en.wikipedia.org/wiki/Metacentric_height))

### `SHIP-014` — intact_ship_stability
- **DON'T:** DO NOT allow a floating hull's metacentric height (GM)—the vertical distance from center of gravity to metacentre—to drop too low during loading or weight growth.
- **WHEN (Context/Regime):** Vessel loading, weight additions, or ballasting affecting the vertical separation between center of gravity and metacentre.
- **WHY IT BREAKS:** Because GM measures initial static stability against overturning, shrinking GM erodes the hull's righting resistance to external heeling forces and risks capsize.
- **PROOF:** Static initial stability mechanics defined by metacentric height (GM) in ship design. ([source](https://en.wikipedia.org/wiki/Metacentric_height))

### `SHIP-015` — load_line_hydrostatics
- **DON'T:** NEVER load a vessel past the Plimsoll (load) line calibrated for the specific water type and temperature of its operating route.
- **WHEN (Context/Regime):** Cargo loading operations across varying water salinities and temperatures where reserve buoyancy is bounded by freeboard.
- **WHY IT BREAKS:** Water density and temperature govern buoyant lift per unit immersed volume; submerging the hull beyond the water-specific Plimsoll line eliminates the legal reserve buoyancy margin required to stay afloat under trim and wave loads.
- **PROOF:** International naval architecture load-line (Plimsoll line) standard specifying distinct maximum submergence marks per water type and temperature to maintain buoyancy. ([source](https://en.wikipedia.org/wiki/Waterline))

### `SHIP-016` — load_line_hydrostatics
- **DON'T:** NEVER calculate Deadweight Tonnage (DWT) from cargo weight alone while omitting fuel, fresh water, ballast water, provisions, passengers, and crew.
- **WHEN (Context/Regime):** Voyage load planning when loading a ship toward its maximum permissible deadweight (Plimsoll line at water level).
- **WHY IT BREAKS:** Bunkers, ballast water, fresh water, provisions, passengers, and crew consume the exact same displacement budget as payload; excluding any of them exceeds maximum permissible DWT and forces the Plimsoll line below safe water level.
- **PROOF:** Standard naval DWT definition tying maximum permissible deadweight at the Plimsoll line to the sum of cargo, fuel, fresh water, ballast water, provisions, passengers, and crew. ([source](https://en.wikipedia.org/wiki/Deadweight_tonnage))

### `SHIP-017` — navigation_collision_avoidance
- **DON'T:** DO NOT converge on opposing shipping traffic in thick coastal fog without resolving separation before ships enter an unrecoverable close-quarters collision course.
- **WHEN (Context/Regime):** High-value passenger liners navigating busy coastal approaches (such as Nantucket, Massachusetts) in thick fog.
- **WHY IT BREAKS:** Detecting an approaching vessel only when already too close leaves insufficient sea room and maneuvering time to clear a crossing trajectory, causing a fatal side-shell breach and capsizing.
- **PROOF:** Collision of SS Andrea Doria and Swedish liner Stockholm in thick fog approaching Nantucket on 25 July 1956, causing Andrea Doria to list immediately and capsize the next morning. ([source](https://en.wikipedia.org/wiki/SS_Andrea_Doria))

### `SHIP-018` — oil_spill_mitigation
- **DON'T:** NEVER bomb a grounded crude-oil supertanker wreck or deploy unvetted mitigation chemicals near coastlines without modeling combined coastal toxicity and drift.
- **WHEN (Context/Regime):** Catastrophic nearshore supertanker crude spills (25–36 million gallons) adjacent to multi-jurisdiction coastal waters.
- **WHY IT BREAKS:** Aerial bombing fails to contain massive crude volumes cleanly, while aggressive mitigation substances add secondary chemical toxicity that spreads with oil across hundreds of miles of shoreline.
- **PROOF:** SS Torrey Canyon (1967) grounded off south-west UK spilling 25–36 million gallons (94–164 million litres) of crude; Royal Navy/RAF bombing and chemical mitigation damaged hundreds of miles of UK, French, Guernsey, and Spanish coastline via both oil and mitigation substances. ([source](https://en.wikipedia.org/wiki/Torrey_Canyon_oil_spill))

### `SHIP-019` — roro_damage_stability
- **DON'T:** NEVER design roll-on/roll-off (RORO) ferries with undivided vehicle decks where watertight compartments terminate below the car deck.
- **WHEN (Context/Regime):** High-throughput RORO car and passenger ferries operating outside sheltered waters where end doors guard the vehicle deck.
- **WHY IT BREAKS:** Because transverse watertight bulkheads stop beneath the car deck, any breach or unclosed bow door allows seawater to spread unimpeded across the entire beam of the undivided deck, creating catastrophic free-surface instability that capsizes the ship within minutes.
- **PROOF:** MS Herald of Free Enterprise (6 March 1987) had watertight compartments terminating below an undivided vehicle deck; water pouring through her open bow door flooded the deck and rolled her onto her side in minutes, killing 193 (leading to bans on undivided decks). ([source](https://en.wikipedia.org/wiki/Herald_of_Free_Enterprise))

### `SHIP-020` — roro_damage_stability
- **DON'T:** NEVER dispatch a RORO ferry without dedicated bridge indicators confirming bow-door closure and inner watertight ramps.
- **WHEN (Context/Regime):** Rapid-turnaround RORO departures where bow-door sealing is the sole barrier against sea ingress onto the vehicle deck.
- **WHY IT BREAKS:** Without positive bridge telemetry showing door state or a secondary watertight ramp, a single crew omission leaves the bow aperture open undetected on the bridge, admitting seawater immediately upon accelerating out of harbor.
- **PROOF:** MS Herald of Free Enterprise sailed from Zeebrugge on 6 March 1987 with her bow door open and immediately flooded, killing 193; subsequent RORO regulations mandated watertight ramps and bridge bow-door position indicators. ([source](https://en.wikipedia.org/wiki/Herald_of_Free_Enterprise))

### `SHIP-021` — roro_ferry_watertight_integrity
- **DON'T:** NEVER operate a bow-visor car-passenger Ro-Ro ferry in open seas with under-engineered or unredundant visor locking mechanisms shielding an unobstructed vehicle deck.
- **WHEN (Context/Regime):** Bow-loading Ro-Ro car-passenger ferries operating in open-sea wave states such as the Baltic Sea.
- **WHY IT BREAKS:** Construction flaws and failure of the bow visor locks allow sea water to pour directly onto the wide car deck, rapidly destroying transverse stability via free-surface flooding and capsizing the vessel before evacuation can succeed.
- **PROOF:** Sinking of car-passenger ferry MS Estonia in the Baltic Sea on 28 September 1994 (852 lives lost), caused by bow visor lock failure flooding the car deck (with additional bow visor construction flaws noted in 2023). ([source](https://en.wikipedia.org/wiki/MS_Estonia))

### `SHIP-022` — salvage_and_pollution_control
- **DON'T:** NEVER leave unpumped bunker fuel aboard a bulk carrier grounded on a coral reef across multi-week wave exposure without rapid complete defueling.
- **WHEN (Context/Regime):** Bulk carrier groundings on coastal coral reefs exposed to ocean swell during prolonged (~3-week) salvage operations.
- **WHY IT BREAKS:** Delaying complete oil removal allows wave-induced hull stress to fracture the ship in half while residual bunkers remain onboard, abruptly discharging ~1,000 tonnes of fuel oil onto sensitive coastal reefs.
- **PROOF:** MV Wakashio ran aground on a Mauritius coral reef on 25 July 2020, began leaking fuel oil, and broke apart in mid-August before all oil was pumped out, spilling ~1,000 tonnes into the Indian Ocean. ([source](https://en.wikipedia.org/wiki/MV_Wakashio_oil_spill))

### `SHIP-023` — salvage_structural_integrity
- **DON'T:** NEVER assume a container ship grounded on an exposed offshore reef will stay structurally intact through months of rough seas.
- **WHEN (Context/Regime):** Multi-month salvage of large container ships (e.g., 3,351 TEU class) unevenly supported on exposed reefs under heavy wind and sea states.
- **WHY IT BREAKS:** Sustained cyclic wave pounding across an unevenly grounded hull induces progressive structural fatigue until the girder snaps in two, allowing severed hull sections to slide off the reef into deep water and release oil.
- **PROOF:** MV Rena ran aground on Astrolabe Reef near Tauranga, New Zealand on 5 October 2011; after months of heavy winds and rough seas she broke in two on 8 January 2012, and her stern section slipped off the reef bank and sank almost completely by 10 January alongside an oil spill. ([source](https://en.wikipedia.org/wiki/MV_Rena))

### `SHIP-024` — shallow_water_hydrodynamics
- **DON'T:** DO NOT base under-keel clearance (UKC) calculations on static draft alone when transiting shallow water (depth/draft ratio < 4) or sailing near a channel bank.
- **WHEN (Context/Regime):** Vessel transit in confined or shallow waters where depth/draft ratio is less than 4 or close to a bank.
- **WHY IT BREAKS:** Water accelerating through the constricted gap between hull and seabed drops hydrodynamic pressure, pulling the ship downward via vertical sinkage and trim change—unexpectedly reducing under-keel clearance and causing bottom grounding.
- **PROOF:** Hydrodynamic squat effect and mandatory UKC correction in shallow-water marine navigation. ([source](https://en.wikipedia.org/wiki/Squat_effect))

### `SHIP-025` — shallow_water_hydrodynamics
- **DON'T:** DO NOT hold transit speed in shallow water (depth/draft < 4) assuming squat scales linearly with speed, or ignore vibration, sluggish helm response, sheering off course, trim change, or wash shifts.
- **WHEN (Context/Regime):** Transiting shallow or bank-confined waters (depth/draft < 4) when vibration, poor helm response, sheering, trim change, or wash alteration appears.
- **WHY IT BREAKS:** Squat effect scales approximately with the square of ship speed (halving speed cuts squat by a factor of four), so excess speed sharply erodes under-keel clearance while directional control degrades into sheering and grounding.
- **PROOF:** Quadratic speed scaling (squat proportional to speed²) and shallow-water grounding indicators of the squat effect. ([source](https://en.wikipedia.org/wiki/Squat_effect))

### `SHIP-026` — shallow_water_hydrodynamics
- **DON'T:** NEVER assume a uniform squat trim direction across hull forms—do not apply stern-squat assumptions to full-bodied hulls (Cb > 0.7) or bow-squat assumptions to fine-lined hulls (Cb < 0.7).
- **WHEN (Context/Regime):** Calculating bow vs. stern under-keel clearance margins in shallow or confined waters across vessels with differing block coefficients (Cb).
- **WHY IT BREAKS:** Finer-lined vessels (Cb < 0.7) squat by the stern while fuller-bodied vessels (Cb > 0.7) squat by the head (bow), causing unanticipated grounding at the opposite extremity if the wrong trim sign is assumed.
- **PROOF:** Block-coefficient (Cb = 0.7 threshold) squat trim bifurcation in shallow-water naval hydrodynamics. ([source](https://en.wikipedia.org/wiki/Squat_effect))

### `SHIP-027` — submarine_ordnance_safety
- **DON'T:** NEVER load a high-test peroxide (HTP) torpedo—even a dummy exercise round—with a faulty or unverified casing weld into an enclosed submarine torpedo tube.
- **WHEN (Context/Regime):** Submarine loading and exercise operations with HTP-fueled torpedoes (such as a dummy 65-76 "Kit" torpedo) in a compartment housing additional live torpedo warheads.
- **WHY IT BREAKS:** HTP leaking through a faulty casing weld inside the confined torpedo tube triggers a catalytic explosion that blows off both inner and outer tube doors, ignites a fire, destroys the bulkhead between compartments 1 and 2, incapacitates the torpedo and control rooms, and cooks off 5 to 7 torpedo warheads 2 minutes 15 seconds later—tearing a large hole in the hull and collapsing the first three compartment bulkheads.
- **PROOF:** Sinking of Russian Project 949A (Oscar II-class) nuclear submarine K-141 Kursk in the Barents Sea on 12 August 2000 (all 118 personnel killed). ([source](https://en.wikipedia.org/wiki/Kursk_submarine_disaster))

### `SHIP-028` — submarine_rescue_systems
- **DON'T:** NEVER intentionally disable a submarine's emergency rescue buoy prior to operational patrols or naval exercises.
- **WHEN (Context/Regime):** Submarine deployments and fleet exercises over continental-shelf depths (e.g., 108 m / 354 ft).
- **WHY IT BREAKS:** Disabling the emergency rescue buoy prevents the sunken boat from releasing a surface localization marker, forcing search forces to hunt blindly and delaying wreck discovery past 16 hours while trapped survivors face flooding and oxygen depletion.
- **PROOF:** K-141 Kursk disaster (12 August 2000), where a rescue buoy disabled during an earlier mission delayed locating the wreck at 108 m depth in the Barents Sea for over 16 hours. ([source](https://en.wikipedia.org/wiki/Kursk_submarine_disaster))

### `SHIP-029` — wartime_transit_survivability
- **DON'T:** NEVER operate civilian passenger liners carrying war materials through active submarine warfare zones assuming non-combatant status confers protection.
- **WHEN (Context/Regime):** Wartime passenger crossings near hostile submarine patrol areas (e.g., 11 nmi off Ireland in 1915) with munitions/war cargo onboard.
- **WHY IT BREAKS:** Dual-use war cargo strips practical immunity in submarine warfare zones; an unarmored passenger liner struck by a single torpedo suffers catastrophic rapid flooding, massive civilian death tolls, and geopolitical escalation.
- **PROOF:** RMS Lusitania continued transatlantic passenger service while sometimes carrying war materials in cargo and was torpedoed by German submarine U-20 on 7 May 1915 off Kinsale, Ireland, killing 1,197 of 1,960 aboard (including 128 US citizens). ([source](https://en.wikipedia.org/wiki/RMS_Lusitania))

## Tier A — Repeated Empirical Failure Modes & Postmortems (8)

### `SHIP-030` — evacuation_and_lifesaving
- **DON'T:** NEVER size ocean-liner lifeboat capacity to outdated statutory minimums instead of total souls aboard, even if slightly exceeding regulatory counts.
- **WHEN (Context/Regime):** Certifying large passenger liners (2,200+ souls aboard) under legacy tonnage-based lifeboat rules like the 1912 British Board of Trade schedule.
- **WHY IT BREAKS:** Tonnage-linked minimums decouple evacuation seats from headcount; even near-complete launch execution (18 of 20 boats) leaves more than half the complement stranded when a hull breach sinks the liner.
- **PROOF:** RMS Titanic (15 April 1912) carried 20 lifeboats—four more than British Board of Trade regulations required—and launched 18 successfully, yet ~1,500 of the 2,207 passengers and crew aboard died, spurring major maritime safety reforms. ([source](https://en.wikipedia.org/wiki/Titanic))

### `SHIP-031` — evacuation_and_lifesaving
- **DON'T:** NEVER lock life jackets away out of passenger reach on an active passenger ferry.
- **WHEN (Context/Regime):** Overcrowded nighttime passenger ferry crossings in busy shipping corridors.
- **WHY IT BREAKS:** During sudden collision and rapid sinking at night, locked storage physically blocks passengers from accessing personal flotation in the brief window before abandonment, driving survival rates below 1%.
- **PROOF:** MV Doña Paz sailed on 20 December 1987 with life jackets locked away; following collision with MT Vector, only 26 of ~4,389 aboard survived. ([source](https://en.wikipedia.org/wiki/Do%C3%B1a_Paz))

### `SHIP-032` — maritime_sar_crisis_response
- **DON'T:** NEVER broadcast unverified "everyone rescued" assurances or refuse foreign rescue assistance to protect government or operator public image during an active mass-casualty sinking.
- **WHEN (Context/Regime):** Active passenger-ferry sinking (476 aboard) while Coast Guard mobilization lags civilian responders and extraction remains incomplete.
- **WHY IT BREAKS:** Downplaying severity, falsely reporting full rescue, and prioritizing public optics over accepting international rescue capacity delays urgent extraction and compounds fatal outcomes when on-scene official rescue vessels remain passive.
- **PROOF:** Sinking of 6,825-ton ferry MV Sewol off Byeongpungdo on 16 April 2014 (304 of 476 dead, ~250 Danwon High School students; Korea Coast Guard arrived ~40 minutes after fishing and commercial boats that rescued over half the 172 survivors, while government and media falsely claimed all were rescued and refused foreign help). ([source](https://en.wikipedia.org/wiki/Sinking_of_MV_Sewol))

### `SHIP-033` — navigation_and_communications
- **DON'T:** NEVER clear a passenger ferry for open-sea transit without an operational marine radio.
- **WHEN (Context/Regime):** Nighttime inter-island passenger ferry crossings intersecting commercial tanker traffic lanes.
- **WHY IT BREAKS:** Absence of a radio eliminates bridge-to-bridge collision-avoidance coordination before impact and prevents immediate distress/SAR broadcasting afterward, delaying rescue until most passengers perish.
- **PROOF:** MV Doña Paz had no radio when she sailed from Leyte to Manila on 20 December 1987 and collided with MT Vector, resulting in 4,363 deaths and 26 survivors. ([source](https://en.wikipedia.org/wiki/Do%C3%B1a_Paz))

### `SHIP-034` — organizational_safety_culture
- **DON'T:** NEVER rely on unverified single-crewmember execution in competitive rapid-turnaround ferry schedules without active supervisory verification.
- **WHEN (Context/Regime):** Compressed commercial loading/unloading schedules (such as Dover–Calais cross-channel ferry turnarounds) reliant on manual safety steps.
- **WHY IT BREAKS:** A culture of poor communication and absent supervisory cross-checks turns an ordinary single-point human lapse (a crewmember asleep in his cabin) into an undetected unseaworthy departure and immediate capsize.
- **PROOF:** The official inquiry into the 1987 Herald of Free Enterprise capsize placed greater blame on supervisors and Townsend Thoresen's culture of poor communication than solely on the assistant boatswain who fell asleep in his cabin instead of closing the bow door. ([source](https://en.wikipedia.org/wiki/Herald_of_Free_Enterprise))

### `SHIP-035` — submarine_rescue_operations
- **DON'T:** NEVER refuse nearby foreign submarine-rescue ships or delay authorizing international diver assistance for days while domestic diving bells repeatedly fail hatch attachment.
- **WHEN (Context/Regime):** Submarine grounded at survivable depth (108 m) when multiple domestic diving bells or submersibles fail to mate with the escape hatch and foreign rescue vessels are nearby.
- **WHY IT BREAKS:** Persisting through four days of failed domestic mating attempts while withholding authorization for nearby foreign rescue teams for five days exhausts the breathable survival window before the aft escape trunk can be opened.
- **PROOF:** K-141 Kursk rescue failure (August 2000): four days of failed Russian attempts with four diving bells/submersibles and a five-day delay authorizing British and Norwegian assistance, whose divers reached the flooded ninth-compartment escape trunk two days later with zero survivors among 118 aboard. ([source](https://en.wikipedia.org/wiki/Kursk_submarine_disaster))

### `SHIP-036` — vessel_loading_and_manifest_discipline
- **DON'T:** NEVER overload a passenger ferry beyond its certified design capacity or carry unmanifested passengers.
- **WHEN (Context/Regime):** High-demand inter-island passenger ferry sailings (e.g., Leyte–Manila) operating at several multiples of certified 608-passenger capacity.
- **WHY IT BREAKS:** Carrying thousands of unmanifested riders above certified capacity saturates deck egress, overwhelms lifesaving capacity, and destroys casualty accountability, converting a collision into near-total mortality (4,363 dead, 26 survivors).
- **PROOF:** MV Doña Paz (20 December 1987), built as Himeyuri Maru with a 608-passenger capacity, sailed from Leyte to Manila with at least 2,000 unmanifested passengers; after colliding with MT Vector, an estimated 4,363 died and only 26 survived. ([source](https://en.wikipedia.org/wiki/Do%C3%B1a_Paz))

### `SHIP-037` — vessel_manning_and_compliance
- **DON'T:** NEVER allow an oil tanker to sail unseaworthy, unlicensed, without a dedicated lookout, or without a qualified master.
- **WHEN (Context/Regime):** Nighttime coastal petroleum tanker transit crossing high-density passenger ferry routes.
- **WHY IT BREAKS:** Sending an unseaworthy tanker to sea without a licensed watch, qualified master, or dedicated lookout strips collision-avoidance vigilance and command competence, causing direct high-energy impact with passenger traffic.
- **PROOF:** Official investigation of the 20 December 1987 Doña Paz collision placed blame on the oil tanker MT Vector, which was found to be unseaworthy and operating without a license, a lookout, or a qualified master, causing 4,363 fatalities. ([source](https://en.wikipedia.org/wiki/Do%C3%B1a_Paz))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (3)

### `SHIP-038` — damage_stability_complacency
- **DON'T:** NEVER treat watertight compartments and remotely activated watertight doors as grounds to deem a passenger ship "unsinkable".
- **WHEN (Context/Regime):** Maiden transatlantic operations of compartmentalized ocean liners crossing iceberg-prone North Atlantic lanes.
- **WHY IT BREAKS:** Overconfidence in passive compartmentalization suppresses evacuation margin and hazard caution; once hull damage breaches enough compartments to overwhelm design assumptions, the vessel still sinks with mass loss of life.
- **PROOF:** RMS Titanic (1912), fitted with Harland and Wolff watertight compartments and remote watertight doors that earned her an "unsinkable" reputation, sank on her maiden voyage after striking an iceberg with ~1,500 fatalities. ([source](https://en.wikipedia.org/wiki/Titanic))

### `SHIP-039` — naval_command_and_sar
- **DON'T:** DO NOT dismiss dual underwater explosion signatures felt by nearby ships during a submarine exercise without immediately polling the submarine and launching search-and-rescue.
- **WHEN (Context/Regime):** Major naval exercises involving submarines and torpedoes when nearby surface units physically feel sequential underwater explosions.
- **WHY IT BREAKS:** Normalizing detected explosion shocks as routine exercise activity delays accident recognition and search initiation for over six hours, forfeiting critical early rescue hours for survivors in aft compartments.
- **PROOF:** K-141 Kursk sinking (12 August 2000), where crews of nearby ships felt an initial explosion and a larger second explosion, yet the Russian Navy failed to realize an accident occurred and waited over six hours to initiate a search. ([source](https://en.wikipedia.org/wiki/Kursk_submarine_disaster))

### `SHIP-040` — organizational_safety_culture
- **DON'T:** NEVER allow executive impatience or subordinate fear of political fallout to suppress known stability defects and force an unverified warship to sail.
- **WHEN (Context/Regime):** Maiden departure of a prestige flagship under wartime political urgency when builders or officers suspect inadequate stability.
- **WHY IT BREAKS:** Subordinates concealing stability problems to avoid displeasing an impatient sovereign bypasses the final operational go/no-go gate, exposing an unstable hull to open-water wind loads and causing immediate sinking and fatalities (at least 15 dead on Vasa) with zero accountability.
- **PROOF:** Vasa (1628) was ordered to sea for Älvsnabben despite known instability because King Gustavus Adolphus (leading forces in Poland) was impatient to deploy her and subordinates lacked the political courage to postpone the maiden voyage. ([source](https://en.wikipedia.org/wiki/Vasa_%28ship%29))
