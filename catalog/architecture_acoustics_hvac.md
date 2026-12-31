# Building Physics, Acoustics & HVAC — Negative-Space Constraints (`37` verified)

> Thermal bridging, dew-point condensation, Legionella, room modes, glare & fire-code traps  
> **Compressed constraints:** `37` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (29)

### `ARCH-001` — acoustics_fire_safety
- **DON'T:** NEVER install non-fire-rated flammable acoustic foam on walls and ceilings surrounding performance stages or occupied rooms.
- **WHEN (Context/Regime):** Nightclubs, concert venues, and enclosed stages where lighting, electrical gear, or pyrotechnics operate adjacent to acoustic wall and ceiling treatments.
- **WHY IT BREAKS:** Flammable acoustic foam forms a continuous, high-surface-area fuel layer across walls and ceilings; once ignited, flames race across overhead surfaces and engulf the entire building within minutes (six minutes at The Station), outpacing occupant evacuation.
- **PROOF:** 2003 The Station nightclub fire in West Warwick, Rhode Island (100 killed, 230 injured; flammable acoustic foam ignited and engulfed the entire building within six minutes). ([source](https://en.wikipedia.org/wiki/The_Station_nightclub_fire))

### `ARCH-002` — acoustics_signal_processing
- **DON'T:** DO NOT sum a direct audio signal with a delayed copy of itself (feedforward or feedback) in any acoustic or signal path requiring flat frequency response.
- **WHEN (Context/Regime):** Discrete-time or continuous-time audio processing, microphone mixing, or reflective acoustic paths where a signal is added to a time-delayed replica of itself.
- **WHY IT BREAKS:** The time delay creates frequency-dependent phase offsets that alternate between in-phase summation and 180-degree cancellation, carving a periodic series of deep destructive notches between constructive peaks (comb filtering) across the frequency response.
- **PROOF:** Feedforward and feedback comb filtering interference in discrete-time and continuous-time signal processing. ([source](https://en.wikipedia.org/wiki/Comb_filter))

### `ARCH-003` — acoustics_sound_reinforcement
- **DON'T:** NEVER place an unattenuated live microphone inside the acoustic emission path of an amplified PA loudspeaker without directional cardioid rejection, equalization, or feedback suppression.
- **WHEN (Context/Regime):** Live PA or sound reinforcement systems for speech or vocals where an open acoustic path couples loudspeaker output back to a microphone input at unity or greater loop gain.
- **WHY IT BREAKS:** Loudspeaker output re-enters the microphone, is re-amplified, and returns to the loudspeaker in a positive feedback loop (the Larsen effect), locking into a self-sustaining howl at room and transducer resonance frequencies that degrades intelligibility and can damage speakers, amplifiers, or hearing.
- **PROOF:** Larsen effect / PA howlround acoustic feedback instability documented by Søren Absalon Larsen in sound reinforcement systems. ([source](https://en.wikipedia.org/wiki/Audio_feedback))

### `ARCH-004` — architectural_acoustics
- **DON'T:** DO NOT apply statistical diffuse-field acoustic models below a room's Schroeder transition frequency.
- **WHEN (Context/Regime):** Low and low-mid frequencies below the Schroeder frequency (typically low hundreds of hertz, governed by reverberation time T and room volume V), especially 20 Hz to 200 Hz
- **WHY IT BREAKS:** Below the Schroeder frequency, discrete room modes do not overlap densely enough for statistical averaging; isolated standing resonances dominate, creating sharp frequency-response errors that invalidate diffuse-field assumptions.
- **PROOF:** Schroeder frequency modal-vs-statistical boundary in enclosed room acoustics (20–200 Hz fundamental resonances) ([source](https://en.wikipedia.org/wiki/Room_modes))

### `ARCH-005` — architectural_acoustics
- **DON'T:** NEVER place acoustic transducers or listeners inside a resonant cavity without accounting for fixed standing-wave nodes and antinodes.
- **WHEN (Context/Regime):** Opposite-traveling equal-amplitude waves reflecting back and forth inside a resonator at its resonant frequency
- **WHY IT BREAKS:** Counter-propagating waves interfere into a spatially stationary amplitude profile with zero average net energy propagation, locking permanent pressure nulls (nodes) and extreme maxima (antinodes) at fixed room coordinates.
- **PROOF:** Faraday (1831) and Melde (~1860) standing-wave resonance interference mechanics in bounded resonators ([source](https://en.wikipedia.org/wiki/Standing_wave))

### `ARCH-006` — building_aerodynamics_fire
- **DON'T:** NEVER leave vertical shafts, flue paths, or building-envelope openings unsealed in tall structures exposed to indoor-outdoor temperature or moisture differentials.
- **WHEN (Context/Regime):** Multi-story buildings with unsealed vertical openings under significant indoor-to-outdoor temperature and moisture density differences
- **WHY IT BREAKS:** Air buoyancy force scales with both structure height and indoor-outdoor thermal difference, driving continuous unwanted air infiltration in normal operation and converting vertical shafts into accelerated chimneys during a fire.
- **PROOF:** Building physics stack effect (chimney effect) buoyancy-driven air infiltration and vertical fire-spread hazard ([source](https://en.wikipedia.org/wiki/Stack_effect))

### `ARCH-007` — building_envelope
- **DON'T:** NEVER span high-thermal-conductivity structural members continuously from unconditioned exterior space into conditioned interior space without a continuous thermal break.
- **WHEN (Context/Regime):** Building envelope assemblies penetrated by structural elements bridging conditioned and unconditioned zones, especially in cold climates
- **WHY IT BREAKS:** The conductive member forms a path of least resistance for heat flow, depressing effective envelope thermal resistance, inflating heating/cooling loads, causing occupant thermal discomfort, and chilling interior surfaces enough to condense moisture inside the envelope.
- **PROOF:** Building envelope thermal-bridge energy-loss and interstitial moisture-condensation failure mechanism ([source](https://en.wikipedia.org/wiki/Thermal_bridge))

### `ARCH-008` — fire_life_safety_egress
- **DON'T:** NEVER lock emergency exit doors from the inside to prevent unauthorized entry in an occupied public assembly building.
- **WHEN (Context/Regime):** Nightclubs, theaters, or public assembly venues operating with occupants inside, especially during peak attendance.
- **WHY IT BREAKS:** When fire and smoke spread rapidly, fleeing crowds cannot open inside-locked exits, trapping occupants against closed doors until they succumb to smoke inhalation and burns.
- **PROOF:** 1942 Cocoanut Grove nightclub fire in Boston, Massachusetts (492 fatalities; triggered legislation mandating emergency exits remain unlocked from the inside). ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `ARCH-009` — fire_life_safety_egress
- **DON'T:** NEVER use a revolving door as the sole means of egress for a public assembly establishment.
- **WHEN (Context/Regime):** Public assembly buildings where dense crowds must evacuate simultaneously under rapid fire or smoke spread.
- **WHY IT BREAKS:** Simultaneous crowd surge against revolving door wings stalls rotation and bottlenecks egress flow, preventing rapid escape while fire and toxic smoke fill the compartment.
- **PROOF:** 1942 Cocoanut Grove nightclub fire in Boston, Massachusetts (492 fatalities; prompted laws prohibiting revolving doors from serving as the only exit). ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `ARCH-010` — fire_life_safety_egress
- **DON'T:** DO NOT permit occupant load in a public assembly venue to exceed rated legal capacity (such as >2x rated capacity).
- **WHEN (Context/Regime):** High-demand events (e.g., holiday weekends) in nightclubs and enclosed assembly spaces with fixed exit capacity.
- **WHY IT BREAKS:** Overcrowding multiplies occupant density against fixed exit width, exhausting evacuation time budgets as rapid fire and smoke spread overwhelm congested corridors and doors.
- **PROOF:** 1942 Cocoanut Grove nightclub fire in Boston, Massachusetts (492 fatalities; club was filled to more than twice its legal capacity on Thanksgiving weekend 1942). ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `ARCH-011` — fire_life_safety_materials
- **DON'T:** NEVER install flammable decorative props or finishes (such as combustible palm-tree decor) inside public assembly venues.
- **WHEN (Context/Regime):** Nightclubs and crowded assembly interiors containing potential ignition sources and high occupant density.
- **WHY IT BREAKS:** Combustible decorative materials provide continuous exposed fuel around and above occupants, allowing flames and dense smoke to propagate across all rooms faster than crowds can evacuate.
- **PROOF:** 1942 Cocoanut Grove nightclub fire in Boston, Massachusetts (492 fatalities; elaborate flammable palm tree decor fueled rapid fire spread, leading to bans on flammable decorations in public establishments). ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `ARCH-012` — fire_life_safety_venues
- **DON'T:** NEVER discharge stage pyrotechnics inside an enclosed venue containing combustible wall or ceiling finishes.
- **WHEN (Context/Regime):** Indoor live music concerts in nightclubs or small stages lacking non-combustible clearance around pyrotechnic discharge paths.
- **WHY IT BREAKS:** Pyrotechnic sparks and flame jets directly ignite surrounding combustible acoustic foam or finishes on stage walls and ceilings, triggering full-building engulfment within minutes, mass casualties, and criminal manslaughter liability.
- **PROOF:** 2003 The Station nightclub fire during Great White's concert in West Warwick, Rhode Island (100 dead, 230 injured; tour manager Daniel Biechele pleaded guilty to 100 counts of involuntary manslaughter). ([source](https://en.wikipedia.org/wiki/The_Station_nightclub_fire))

### `ARCH-013` — geotechnical_building_physics
- **DON'T:** DO NOT place shallow building foundations or pavements directly on frost-susceptible soil with an active groundwater capillary path into the freezing zone.
- **WHEN (Context/Regime):** Freezing conditions where the freezing front penetrates into soil porous enough for capillary action yet fine enough to maintain capillary continuity.
- **WHY IT BREAKS:** Capillary suction continuously feeds water upward to the freezing front, growing horizontal ice lenses whose expansion force lifts overlying soil by 0.30 m (1 ft) or more; differential uplift across the footprint cracks pavements (contributing to potholes) and damages building foundations.
- **PROOF:** Differential frost heaving foundation damage and springtime roadway pothole cracking in frost-susceptible soils. ([source](https://en.wikipedia.org/wiki/Frost_heaving))

### `ARCH-014` — geotechnical_structural
- **DON'T:** DO NOT found structures on poorly compacted or moisture-variable soil, nor apply undue additional loads after initial construction without foundation reassessment.
- **WHEN (Context/Regime):** Building foundations over poorly compacted soils or soils subject to drying/shrinking and wetting/softening, or existing structures receiving post-construction load additions.
- **WHY IT BREAKS:** Unequal soil compression, moisture-driven volume changes, or late uneven loading cause differential (non-uniform) foundation settlement across the footprint, distorting and disrupting structural frames and building fabric.
- **PROOF:** Differential structural settlement failures caused by unequal foundation compression, soil moisture changes, and post-construction overloading. ([source](https://en.wikipedia.org/wiki/Settlement_%28structural%29))

### `ARCH-015` — hvac_fire_safety
- **DON'T:** NEVER charge a building air conditioning system with a flammable refrigerant gas such as methyl chloride.
- **WHEN (Context/Regime):** HVAC and air conditioning installations in occupied buildings, even during supply shortages of nonflammable refrigerants such as Freon.
- **WHY IT BREAKS:** If heat or system failure breaches the cooling circuit, pressurized flammable refrigerant vents into the occupied volume and acts as an explosive fire accelerant, driving rapid flame spread across all connected areas.
- **PROOF:** 1942 Cocoanut Grove nightclub fire in Boston, Massachusetts (492 fatalities; fire was accelerated by methyl chloride venting from the air conditioning unit installed during a wartime Freon shortage). ([source](https://en.wikipedia.org/wiki/Cocoanut_Grove_fire))

### `ARCH-016` — hvac_microbiology
- **DON'T:** NEVER operate large HVAC cooling towers, hot water tanks, or hot tubs without rigorous water-system maintenance and disinfection against Legionella pneumophila.
- **WHEN (Context/Regime):** Warm freshwater HVAC cooling towers, hot water tanks, or whirlpool/hot-tub reservoirs, especially during summer and autumn peak operation
- **WHY IT BREAKS:** Legionella proliferates in poorly maintained warm water systems and aerosolizes into respirable mist; inhalation or aspiration causes atypical pneumonia with ~10% fatality in healthy adults and up to 25% in vulnerable patients, with no vaccine available.
- **PROOF:** 1976 American Legion convention outbreak (Philadelphia) & 8,000–18,000 annual US Legionnaires' disease hospitalizations ([source](https://en.wikipedia.org/wiki/Legionnaires%27_disease))

### `ARCH-017` — hvac_refrigeration_geotechnical
- **DON'T:** NEVER construct mechanically refrigerated cold-storage buildings or indoor ice rinks over frost-susceptible, water-bearing soil without isolating the freezing front from the subgrade.
- **WHEN (Context/Regime):** Continuously refrigerated buildings (cold-storage facilities, ice rinks) operating below freezing regardless of ambient outdoor climate.
- **WHY IT BREAKS:** Continuous mechanical refrigeration drives a sub-zero freezing front into underlying frost-susceptible soil, drawing groundwater upward via capillary action to grow ice lenses that heave slabs and structural elements by up to 0.30 m or more.
- **PROOF:** Sub-slab frost heaving observed in mechanically refrigerated cold-storage buildings and ice rinks. ([source](https://en.wikipedia.org/wiki/Frost_heaving))

### `ARCH-018` — indoor_air_quality
- **DON'T:** NEVER burn biomass fuels (wood, charcoal, dung, or crop residue) indoors without dedicated exhaust ventilation.
- **WHEN (Context/Regime):** Indoor cooking or heating via solid biomass combustion in unventilated or poorly ventilated enclosures
- **WHY IT BREAKS:** Lack of exhaust ventilation traps combustion particulates, carbon monoxide, and toxic smoke indoors at high concentrations, driving severe acute and chronic respiratory health hazards.
- **PROOF:** World Health Organization (WHO) household air pollution findings affecting ~3 billion people in developing countries ([source](https://en.wikipedia.org/wiki/Indoor_air_quality))

### `ARCH-019` — moisture_masonry_durability
- **DON'T:** DO NOT allow water ingress or external salt-bearing solutions to migrate through unsealed porous masonry (such as brick) toward an evaporative surface.
- **WHEN (Context/Regime):** Porous construction materials containing internal soluble salts (primary efflorescence) or exposed to external dissolved salts (secondary efflorescence) paired with moisture transport and surface evaporation.
- **WHY IT BREAKS:** Water dissolves internal or external salts, carries them in solution to the surface, and evaporates, precipitating salt crystals that clog masonry pores; trapped water behind the clogged surface builds internal pressure that fractures and spalls the brick face.
- **PROOF:** Efflorescence-driven pore clogging and brick spalling in porous masonry structures. ([source](https://en.wikipedia.org/wiki/Efflorescence))

### `ARCH-020` — moisture_thermodynamics
- **DON'T:** NEVER allow an interior or building-envelope surface in contact with moist air to cool at or below the air's dew point temperature (or frost point below 0 °C).
- **WHEN (Context/Regime):** Air at constant absolute humidity and pressure cools until relative humidity reaches 100% upon contacting a colder surface
- **WHY IT BREAKS:** Cooling moist air below its dew point reduces its water-vapor capacity until excess vapor precipitates directly onto the cold surface as liquid water (dew), or deposits directly as ice (frost point) below freezing, saturating envelope materials.
- **PROOF:** Thermodynamic dew point / frost point phase-change condensation law at 100% relative humidity ([source](https://en.wikipedia.org/wiki/Dew_point))

### `ARCH-021` — moisture_thermodynamics
- **DON'T:** DO NOT rely on a fixed surface temperature threshold as permanently condensation-safe when indoor moisture generation varies.
- **WHEN (Context/Regime):** Indoor absolute humidity increases while envelope surface temperatures and ambient pressure remain unchanged
- **WHY IT BREAKS:** Raising absolute humidity elevates the dew point temperature itself, shifting the 100% relative-humidity condensation threshold upward so previously dry surfaces cross below the new dew point and precipitate liquid water.
- **PROOF:** Thermodynamic dependence of dew point temperature on absolute humidity and pressure ([source](https://en.wikipedia.org/wiki/Dew_point))

### `ARCH-022` — solar_facade_optics
- **DON'T:** NEVER design a concave, sun-facing skyscraper curtain wall clad in reflective glass overlooking occupied outdoor decks or plazas.
- **WHEN (Context/Regime):** Concave curved high-rise facade geometry surfaced with reflective glazing exposed to direct sunlight above occupied exterior spaces
- **WHY IT BREAKS:** The concave reflective curtain wall acts as a giant parabolic mirror, concentrating reflected solar radiation onto a focal zone on the pool deck below and creating dangerously extreme temperatures.
- **PROOF:** 2008 Vdara Hotel & Spa (57-story tower, CityCenter, Las Vegas Strip, designed by Rafael Viñoly) solar parabolic reflector defect at its pool deck ([source](https://en.wikipedia.org/wiki/Vdara))

### `ARCH-023` — structural_aerodynamics
- **DON'T:** DO NOT design long-span suspension decks whose self-exciting torsional aeroelastic flutter threshold falls below moderate sustained wind speeds (~35 mph / 56 km/h).
- **WHEN (Context/Regime):** Long-span flexible suspension bridges exposed to constant sustained winds above ~35 mph (56 km/h), well below extreme storm loads (collapse occurred at 40 mph / 64 km/h).
- **WHY IT BREAKS:** Above the critical wind speed, steady airflow drives self-exciting, unbounded torsional aeroelastic flutter (not simple bounded forced mechanical resonance), continuously feeding energy into alternating twisting oscillations until amplitude increases uncontrollably and tears the deck apart.
- **PROOF:** Collapse of the 1940 Tacoma Narrows Bridge ('Galloping Gertie') on November 7, 1940 in 40 mph (64 km/h) winds, four months after opening. ([source](https://en.wikipedia.org/wiki/Tacoma_Narrows_Bridge_%281940%29))

### `ARCH-024` — structural_aerodynamics
- **DON'T:** DO NOT rely solely on supplemental mechanical damping measures to stabilize a suspension deck already exhibiting wind-induced oscillation without eliminating its aeroelastic flutter instability.
- **WHEN (Context/Regime):** Slender bridge decks exhibiting persistent wind-induced vertical motion from construction onward once sustained winds exceed the torsional flutter threshold (~35 mph / 56 km/h).
- **WHY IT BREAKS:** Added damping measures cannot bound a self-exciting aeroelastic flutter loop above the critical wind speed, allowing alternating twisting oscillations to amplify until structural failure.
- **PROOF:** 1940 Tacoma Narrows Bridge, which oscillated vertically from construction onward ('Galloping Gertie') and collapsed on November 7, 1940 despite several installed damping measures. ([source](https://en.wikipedia.org/wiki/Tacoma_Narrows_Bridge_%281940%29))

### `ARCH-025` — structural_facade_engineering
- **DON'T:** NEVER deploy high-rise curtain-wall glass panels without validating glass-to-frame retention under facade deflection and wind loading.
- **WHEN (Context/Regime):** Tall skyscrapers (e.g., 60 stories / 790 ft / 240 m) clad in large, heavy (500-lb / 230 kg) curtain-wall glazing units
- **WHY IT BREAKS:** A glazing assembly design flaw lets structural/wind loads unseat panes from their frames, dropping 500-pound glass sheets up to the full height of the tower onto pedestrian zones below.
- **PROOF:** 1970s John Hancock Tower (200 Clarendon Street, Boston, 1976) 500-lb (230 kg) blue window pane detachment failures ([source](https://en.wikipedia.org/wiki/John_Hancock_Tower))

### `ARCH-026` — structural_facade_engineering
- **DON'T:** NEVER omit full-envelope wind-load overturning stability analysis for slender skyscrapers.
- **WHEN (Context/Regime):** High-aspect-ratio skyscrapers (60 stories, 790 ft / 240 m) exposed to critical directional wind-load regimes
- **WHY IT BREAKS:** Aerodynamic wind pressure integrated across a tall, broad facade generates global overturning moments that can exceed the structure's stabilizing capacity under specific wind directions.
- **PROOF:** John Hancock Tower (Boston, 1976) structural analysis identifying overturning risk under specific wind loads ([source](https://en.wikipedia.org/wiki/John_Hancock_Tower))

### `ARCH-027` — structural_materials_historic
- **DON'T:** DO NOT use rigid Portland cement mortar instead of elastic lime mortar in green oak-framed or intentionally settling structures.
- **WHEN (Context/Regime):** Timber-framed buildings built with unseasoned green oak that shrinks, warps, and settles as its moisture content adjusts over time.
- **WHY IT BREAKS:** Green oak frames undergo inevitable differential settlement and warping during seasoning; rigid Portland cement lacks the elasticity of lime mortar to deform with the frame, causing cracking and disruption of infill masonry.
- **PROOF:** Traditional green oak-framed construction requiring elastic lime mortar rather than Portland cement to tolerate seasoning settlement. ([source](https://en.wikipedia.org/wiki/Settlement_%28structural%29))

### `ARCH-028` — vapor_control_codes
- **DON'T:** NEVER install Class I impermeable (<0.1 US perm / ≤5.7 SI perm) or Class II semi-impermeable (0.1–1 US perm) materials without verifying ASTM E96 Method A permeability and assembly drying paths.
- **WHEN (Context/Regime):** Wall, floor, ceiling, or roof assemblies incorporating polyethylene sheet, sheet metal, rubber membrane, vinyl wall coverings, glass (<0.1 US perm), or exterior oil-based paint, OSB, plywood, and unfaced EPS/XPS (0.1–1 US perm)
- **WHY IT BREAKS:** Misplaced impermeable (<0.1 perm) or semi-impermeable (0.1–1 perm) layers block water-vapor diffusion, trapping migrating moisture inside the assembly and driving hidden interstitial condensation.
- **PROOF:** 2007 International Residential Code (IRC) Supplement vapor retarder classification & ASTM E96 dry-cup Method A standard ([source](https://en.wikipedia.org/wiki/Vapor_barrier))

### `ARCH-029` — vapor_control_codes
- **DON'T:** DO NOT specify spunbonded polyolefin building wraps, unpainted gypsum board, unpainted stucco, cement sheathings, or unfaced fiberglass/cellulose insulation to stop water vapor diffusion.
- **WHEN (Context/Regime):** Building envelope assemblies requiring vapor-diffusion resistance tested under ASTM E96 desiccant dry-cup Method A (1.0 US perm ≈ 57 ng/s·m2·Pa)
- **WHY IT BREAKS:** These materials exceed 10 US perms (>570 SI perm) and offer virtually no vapor-diffusion resistance, allowing indoor or outdoor water vapor to pass freely to cold planes and condense interstitially.
- **PROOF:** ASTM E96 Method A / 2007 IRC permeable material classification (>10 US perm / >570 SI perm) ([source](https://en.wikipedia.org/wiki/Vapor_barrier))

## Tier A — Repeated Empirical Failure Modes & Postmortems (8)

### `ARCH-030` — architectural_acoustics
- **DON'T:** DO NOT leave hard sound-reflective surfaces untreated in speech-critical rooms or automatic-speech-recognition spaces when background noise is present.
- **WHEN (Context/Regime):** Enclosed rooms where multiple surface reflections arrive within <50 ms (distinct from >=50–100 ms echoes) at frequency-dependent decay rates exceeding speech-activity targets
- **WHY IT BREAKS:** Dense <50 ms reflections persist after each spoken syllable and combine with ambient noise to mask subsequent speech cues, crippling speech intelligibility (especially for hearing-aid users) and inducing ASR transcription failures.
- **PROOF:** Architectural acoustics speech-intelligibility failure for hearing-aid users and automatic speech recognition (ASR) error degradation under reverberation ([source](https://en.wikipedia.org/wiki/Reverberation))

### `ARCH-031` — architectural_acoustics
- **DON'T:** DO NOT design listening rooms or position loudspeakers ignoring room dimensions and their divisors in the 20 Hz to 200 Hz band.
- **WHEN (Context/Regime):** Loudspeaker excitation of an enclosed room at wavelengths matching room dimensions or integer divisors thereof between 20 Hz and 200 Hz
- **WHY IT BREAKS:** Boundary reflections lock into fundamental dimensional resonances, severely skewing low- and low-mid-frequency response and preventing accurate sound reproduction.
- **PROOF:** Architectural room acoustics discrete modal resonance distortion in the 20–200 Hz band ([source](https://en.wikipedia.org/wiki/Room_modes))

### `ARCH-032` — building_envelope_glazing
- **DON'T:** DO NOT glaze green or moisture-settling timber frames with large monolithic glass panes instead of small leaded lights.
- **WHEN (Context/Regime):** Timber-framed structures undergoing differential settlement and frame warping as wood moisture content equilibrates.
- **WHY IT BREAKS:** Large rigid glass panes cannot accommodate frame distortion and unequal settlement across their edges, whereas small leaded lights absorb movement across ductile lead joints without fracturing.
- **PROOF:** Traditional green oak-framed building practice employing small leaded lights rather than large panes to accept seasoning settlement. ([source](https://en.wikipedia.org/wiki/Settlement_%28structural%29))

### `ARCH-033` — hvac_microbiology
- **DON'T:** DO NOT rule out a building's HVAC cooling tower or plumbing system as an outbreak source merely because cases show no person-to-person spread and symptoms lag exposure.
- **WHEN (Context/Regime):** Clustered atypical pneumonia cases presenting 2–10 days post-occupancy without direct human-to-human transmission
- **WHY IT BREAKS:** Legionella transmits via contaminated water mist rather than person-to-person contagion and has a 2–10 day incubation period, allowing an unmaintained cooling tower or water tank to keep infecting occupants before being traced.
- **PROOF:** 1976 American Legion convention Legionnaires' disease outbreak investigation ([source](https://en.wikipedia.org/wiki/Legionnaires%27_disease))

### `ARCH-034` — indoor_air_quality
- **DON'T:** DO NOT rely solely on increasing outdoor-air dilution ventilation to control indoor air quality when outdoor air is polluted.
- **WHEN (Context/Regime):** Outdoor ambient air contains elevated particulates, ozone, or chemical pollutants above indoor targets
- **WHY IT BREAKS:** Without source control and dedicated air treatment such as filtration, high ventilation rates pull contaminated outdoor air directly into the occupied zone, deteriorating rather than improving indoor air quality.
- **PROOF:** Indoor Air Quality engineering & WHO pollution-control principles for outdoor-to-indoor contaminant infiltration ([source](https://en.wikipedia.org/wiki/Indoor_air_quality))

### `ARCH-035` — indoor_air_quality
- **DON'T:** DO NOT omit indoor moisture and mold remediation in residential buildings on the assumption that affluent construction prevents indoor biological contamination.
- **WHEN (Context/Regime):** Multi-family residential apartments in humid climates with unaddressed moisture intrusion or inadequate air exchange
- **WHY IT BREAKS:** Persistent dampness allows molds and allergens to colonize interior surfaces and aerosolize into indoor air, causing respiratory illness and sick-building complaints even in modern, affluent locales.
- **PROOF:** Riviera Beach, Florida apartment complex indoor mold outbreak causing illness in resident children ([source](https://en.wikipedia.org/wiki/Indoor_air_quality))

### `ARCH-036` — indoor_air_quality
- **DON'T:** NEVER operate ozone-generating office machines or install VOC-outgassing materials in spaces lacking dedicated local exhaust, adequate fresh-air intake, or sufficient MERV air filtration.
- **WHEN (Context/Regime):** Occupied post-war or tightly sealed buildings housing office machines, light industrial chemicals, or outgassing construction materials with deficient ventilation/MERV filtration
- **WHY IT BREAKS:** Unexhausted machine-generated ozone, VOCs, and chemical off-gassing accumulate indoors in proportion to poor air change, triggering time-dependent occupant symptoms (headache, eye/nose/throat irritation, fatigue, dizziness, nausea) that ease only when leaving the building.
- **PROOF:** 1984 World Health Organization (WHO) 484-page Indoor Air Quality / Sick Building Syndrome investigation & 1989 OED-documented SBS building outbreaks ([source](https://en.wikipedia.org/wiki/Sick_building_syndrome))

### `ARCH-037` — moisture_masonry_durability
- **DON'T:** DO NOT dismiss recurring surface efflorescence on structural porous masonry as purely cosmetic staining without investigating internal material degradation.
- **WHEN (Context/Regime):** Porous building elements exhibiting primary or secondary efflorescence coatings in moisture-exposed envelopes.
- **WHY IT BREAKS:** Salt migration to the surface can reflect active dissolution and degradation of internal component materials, weakening structural integrity while progressive pore clogging primes the masonry for pressure-driven spalling.
- **PROOF:** Primary and secondary efflorescence structural weakness and masonry degradation mechanisms. ([source](https://en.wikipedia.org/wiki/Efflorescence))
