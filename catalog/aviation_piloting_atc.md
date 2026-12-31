# Piloting, IFR/IMC, Aerodynamics & ATC — Negative-Space Constraints (`49` verified)

> Spatial disorientation, graveyard spiral, density altitude, coffin corner, icing & mode confusion  
> **Compressed constraints:** `49` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (40)

### `AVIA-001` — aircraft_fuel_systems
- **DON'T:** DO NOT feed an engine from an empty fuel tank while usable fuel remains in another tank, and DO NOT equate fuel-system power loss solely with empty tanks.
- **WHEN (Context/Regime):** In-flight engine power loss or stoppage in multi-tank internal-combustion aircraft with fuel still aboard.
- **WHY IT BREAKS:** Selecting an empty tank—or encountering line blockage, vapor lock, water contamination, or fuel-pump malfunction—prevents fuel delivery to the engine (fuel starvation), causing engine stoppage identical to total fuel exhaustion despite usable fuel remaining.
- **PROOF:** Fuel starvation from tank mismanagement, blockage, vapor lock, or pump failure ([source](https://en.wikipedia.org/wiki/Fuel_starvation_and_fuel_exhaustion))

### `AVIA-002` — aircraft_fuel_systems
- **DON'T:** NEVER perform hard maneuvers, steep climbs, or uncoordinated flight when tank fuel levels are low.
- **WHEN (Context/Regime):** Low-fuel flight regimes in aircraft susceptible to unporting or restricted by steep-climb low-fuel operating limitations.
- **WHY IT BREAKS:** Inertial and lateral accelerations from steep climbs, hard maneuvers, or uncoordinated flight slosh shallow remaining fuel away from the tank pickup line (unporting), interrupting fuel flow and stopping the engine mid-maneuver.
- **PROOF:** Low-fuel tank unporting starvation ([source](https://en.wikipedia.org/wiki/Fuel_starvation_and_fuel_exhaustion))

### `AVIA-003` — aircraft_fuel_systems
- **DON'T:** NEVER fly with wing- or fuselage-mounted fuel tank filler caps omitted or improperly refitted.
- **WHEN (Context/Regime):** Flight in aircraft equipped with fuel tank filler caps located on upper wing or external fuselage surfaces.
- **WHY IT BREAKS:** Airflow over the wing or fuselage drops external static air pressure below internal tank pressure, actively sucking fuel out of an unsealed filler opening during flight until fuel exhaustion occurs.
- **PROOF:** In-flight aerodynamic low-pressure fuel siphon exhaustion ([source](https://en.wikipedia.org/wiki/Fuel_starvation_and_fuel_exhaustion))

### `AVIA-004` — aircraft_fuel_systems
- **DON'T:** DO NOT wash an aircraft or park it outdoors in wet weather with defective fuel filler cap seals without draining and inspecting fuel afterward.
- **WHEN (Context/Regime):** Aircraft with wing or fuselage filler caps exposed to rain or washing when cap seals are worn or unmaintained.
- **WHY IT BREAKS:** A defective cap seal admits water into the fuel tank during washing or wet outdoor parking, contaminating the fuel supply and causing in-flight fuel starvation and engine stoppage.
- **PROOF:** Water ingress fuel starvation via degraded filler cap seals ([source](https://en.wikipedia.org/wiki/Fuel_starvation_and_fuel_exhaustion))

### `AVIA-005` — aircraft_structures_tailstrike
- **DON'T:** NEVER return an aircraft to service after an apparently minor tailstrike without thorough structural inspection and repair.
- **WHEN (Context/Regime):** Post-incident inspection and dispatch following any takeoff, landing, or ground-proximity tailstrike, regardless of superficial appearance.
- **WHY IT BREAKS:** Even a minor tailstrike can weaken load-bearing empennage or aft-fuselage structure without immediate loss of control, allowing latent damage to progress into a catastrophic structural failure later in operating life.
- **PROOF:** Latent structural weakening following minor tailstrike incident ([source](https://en.wikipedia.org/wiki/Tailstrike))

### `AVIA-006` — aircraft_turnaround_maintenance_isolation
- **DON'T:** Do NOT re-engage a tagged-out circuit breaker on a faulted dual-channel FQIS processor during an aircraft turnaround to verify an earlier diagnosis without restoring single-channel isolation (or grounding the aircraft if gauges remain blank).
- **WHEN (Context/Regime):** During a line turnaround when channel 2 of a dual-channel FQIS processor with a failover-lockup bug has been collared/tagged out under an MEL to keep healthy channel 1 online.
- **WHY IT BREAKS:** Powering both channels up simultaneously re-triggers the processor's fault-transfer flaw, locking the system onto the defective channel and wiping out cockpit fuel indications right before the next crew arrives.
- **PROOF:** At Dorval Airport on July 23, 1983 ('The WORST Pilot Mistakes In Aviation!'), an avionics technician alone in the Air Canada Boeing 767 C-GAUN cockpit re-engaged the yellow-tagged channel 2 FQIS breaker to power both channels and verify the Edmonton diagnosis, causing all cockpit fuel gauges to immediately go blank again. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-007` — airframe_and_engine_icing
- **DON'T:** DO NOT fly an aircraft lacking Flight Into Known Icing (FIKI) certification into areas where icing conditions are certain or likely.
- **WHEN (Context/Regime):** General aviation or non-FIKI-certified flights when pilot reports, observations, or forecasts indicate certain or likely icing conditions.
- **WHY IT BREAKS:** Without certified ice protection systems, water ice accretes unchecked on external aerodynamic surfaces or engine intakes/carburetors, degrading lift/control or engine power and causing fatal accidents.
- **PROOF:** Non-FIKI ice accretion on unprotected airframes and engines ([source](https://en.wikipedia.org/wiki/Icing_%28aeronautics%29))

### `AVIA-008` — airframe_and_engine_icing
- **DON'T:** DO NOT assume clean external airframe surfaces guarantee the absence of carburetor or air-inlet icing.
- **WHEN (Context/Regime):** Flight in potential icing regimes where wings, windshield, and external airframe surfaces remain free of visible ice.
- **WHY IT BREAKS:** Airframe icing and engine icing (carburetor or air-inlet icing) do not necessarily occur together, allowing internal induction ice to accumulate and choke engine operation with zero external visual warning.
- **PROOF:** Decoupled airframe icing and engine/carburetor/inlet icing ([source](https://en.wikipedia.org/wiki/Icing_%28aeronautics%29))

### `AVIA-009` — airline_spare_parts_dispatch_readiness
- **DON'T:** Do NOT send an airline fleet's sole spare safety-critical avionics processor (FQIS) away to external test programs without retaining an inspected, serviceable spare on hand.
- **WHEN (Context/Regime):** When introducing and operating a new commercial aircraft fleet (e.g., initial Boeing 767 deliveries) with minimal component spare depth.
- **WHY IT BREAKS:** If the sole fleet spare is unavailable or returns defective from external testing, a single component failure forces prolonged operations on Minimum Equipment List workarounds with degraded system redundancy across the fleet.
- **PROOF:** In 'The WORST Pilot Mistakes In Aviation!' on the July 1983 Air Canada Boeing 767 C-GAUN incident, Air Canada's only spare FQIS processor was overseas in a manufacturer test program and arrived defective when recalled, leaving the entire fleet with zero replacement backup. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-010` — airport_surface_ops
- **DON'T:** NEVER position vehicles or personnel inside an active airport runway or its protected area during arrival or departure operations.
- **WHEN (Context/Regime):** Active airport runway and protected area while aircraft are arriving or departing, including ILS approaches
- **WHY IT BREAKS:** Unauthorized vehicles or personnel on the runway or protected zone create an immediate surface collision hazard and can interfere with Instrument Landing System (ILS) guidance signals.
- **PROOF:** Active runway incursion collision hazard and ILS signal interference ([source](https://en.wikipedia.org/wiki/Runway_incursion))

### `AVIA-011` — atmospheric_performance
- **DON'T:** DO NOT treat field elevation or pressure altitude as equivalent to aircraft lift and engine power capability in hot, low-pressure, or humid weather.
- **WHEN (Context/Regime):** Operations in high ambient temperature, low atmospheric pressure, or high humidity where density altitude rises significantly above true altitude
- **WHY IT BREAKS:** Lower air density simultaneously reduces lift generated by the airfoils and cuts engine power output due to reduced air density and altered atmospheric composition.
- **PROOF:** High density altitude aerodynamic lift and engine power degradation ([source](https://en.wikipedia.org/wiki/Density_altitude))

### `AVIA-012` — avionics_redundancy_failover_design
- **DON'T:** Do NOT design dual-channel safety-critical avionics processors (such as a Fuel Quantity Indicator System) such that a single-channel fault locks the system onto the failed channel instead of automatically transferring to the healthy channel.
- **WHEN (Context/Regime):** When a fault occurs in one processing channel of a dual-redundant cockpit instrumentation computer.
- **WHY IT BREAKS:** Failure to complete automatic fault isolation and channel transfer leaves the system frozen on the broken channel, causing total loss of cockpit instrument indication despite an intact redundant channel.
- **PROOF:** In 'The WORST Pilot Mistakes In Aviation!' detailing the July 1983 Air Canada Boeing 767 C-GAUN incident, a design flaw in the FQIS processor prevented automatic failover from defective channel 2 to healthy channel 1, causing all cockpit fuel gauges to go dark until a technician manually pulled both breakers and reset channel 1 only. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-013` — cabin_toxicology_co
- **DON'T:** DO NOT rely on odor, taste, visual cues, or floor-level pooling to detect carbon monoxide from fuel-burning heaters or blocked flues.
- **WHEN (Context/Regime):** Occupied enclosed spaces or cabins using fuel-burning heating systems (wood, kerosene, oil, natural gas, propane) or experiencing partial combustion / blocked flues.
- **WHY IT BREAKS:** Carbon monoxide is colorless, odorless, flavorless, and slightly less dense than air, so lethal concentrations from malfunctioning heaters or blocked flues mix invisibly throughout breathable cabin air without sensory warning.
- **PROOF:** Carbon monoxide sensory invisibility and acute air poisoning ([source](https://en.wikipedia.org/wiki/Carbon_monoxide))

### `AVIA-014` — carburetor_icing
- **DON'T:** DO NOT assume float-type carburetors are immune to icing in hot ambient air up to 38 °C (100 °F).
- **WHEN (Context/Regime):** Piston aircraft with float-type carburetors operating at outside air temperatures up to 38 °C (100 °F), particularly below 21 °C (70 °F) with relative humidity > 80%
- **WHY IT BREAKS:** Fuel vaporization and the venturi pressure drop cool intake air by up to 39 K (39 °C / 70 °F), dropping 38 °C air to −1 °C (30 °F) and freezing water vapor onto the throttle valve and internal carburetor surfaces.
- **PROOF:** Venturi-effect carburetor throat freezing at up to 38 °C OAT ([source](https://en.wikipedia.org/wiki/Carburetor_icing))

### `AVIA-015` — carburetor_icing
- **DON'T:** DO NOT reduce engine power to partial throttle during descent in humid air without applying carburetor heat.
- **WHEN (Context/Regime):** Partial-power descent in piston light aircraft with float-type carburetors when OAT < 21 °C (70 °F) and relative humidity > 80%
- **WHY IT BREAKS:** A partly closed butterfly throttle valve intensifies venturi cooling, accelerating throat ice accretion that initially strengthens the venturi drop further, then blocks airflow and jams mechanical throttle linkages.
- **PROOF:** Partial-power descent carburetor icing and butterfly throttle valve jamming ([source](https://en.wikipedia.org/wiki/Carburetor_icing))

### `AVIA-016` — carburetor_icing
- **DON'T:** DO NOT ignore an uncommanded rich-running piston engine symptom during humid flight without applying carburetor heat or leaning mixture.
- **WHEN (Context/Regime):** Carbureted piston aircraft operating in moist air (> 80% relative humidity) without carburetor heat or manual air–fuel ratio adjustment
- **WHY IT BREAKS:** Ice narrowing the carburetor throat chokes intake airflow while fuel delivery persists, driving the air–fuel ratio progressively richer until it falls outside the operable combustion range.
- **PROOF:** Carburetor throat airflow blockage causing over-rich combustion failure ([source](https://en.wikipedia.org/wiki/Carburetor_icing))

### `AVIA-017` — convective_downbursts
- **DON'T:** DO NOT treat the absence of rain beneath convective clouds or behind decaying squall lines as proof against severe downburst wind shear.
- **WHEN (Context/Regime):** Takeoff or approach beneath cumulus congestus/cumulonimbus with minimal rainfall, or on the backside of old outflow boundaries and squall lines.
- **WHY IT BREAKS:** Dry downbursts and heat bursts form without heavy precipitation; descending currents undergo compressional heating without rain-cooled air and strike the ground to burst radially outward in straight-line gusts, generating lethal vertical wind shear.
- **PROOF:** Dry downburst and compressional heat burst phenomenon ([source](https://en.wikipedia.org/wiki/Downburst))

### `AVIA-018` — convective_downbursts
- **DON'T:** DO NOT take off or land through an active convective downburst or airport wind-shear alert zone.
- **WHEN (Context/Regime):** Takeoff and landing phases beneath deep, moist convection (cumulus congestus or cumulonimbus) where airspeed performance windows are narrowest.
- **WHY IT BREAKS:** A downburst produces a transient (seconds-to-minutes) downward and radially outward straight-line wind system from a point source aloft, creating rapid vertical wind shear that overwhelms aircraft operating near minimum airspeed margins.
- **PROOF:** Convective downburst vertical wind shear in narrow takeoff/landing airspeed envelopes ([source](https://en.wikipedia.org/wiki/Downburst))

### `AVIA-019` — crew_maintenance_handover_communication
- **DON'T:** Do NOT rely on ambiguous verbal maintenance briefings ('worked on this problem before') that let incoming flight crews assume a fault has been continuously present on prior flights, rather than explicitly clarifying exact defect history against the technical logbook.
- **WHEN (Context/Regime):** During pre-flight crew handovers involving recurring avionics defects temporarily cleared via circuit-breaker reset and MEL deferral.
- **WHY IT BREAKS:** Ambiguous verbal phrasing induces pilots to misread fault recency and continuity, corrupting their mental model of system health and MEL applicability ahead of flight.
- **PROOF:** On July 23, 1983 in Edmonton on Air Canada Boeing 767 C-GAUN ('The WORST Pilot Mistakes In Aviation!'), when the technician told the outgoing crew he had worked on the FQIS issue before, the captain mistakenly assumed the aircraft had already been flying with that fault the previous day, which was false. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-020` — flight_dynamics
- **DON'T:** DO NOT operate swept-wing or high-wing transport aircraft at low airspeed and high altitude with the yaw damper inoperative or disengaged.
- **WHEN (Context/Regime):** Swept-wing, dihedral, or high-wing aircraft operating as airspeed decreases and altitude increases
- **WHY IT BREAKS:** High wing placement above the center of gravity, wing sweep, and dihedral amplify roll-restoring force while Dutch roll damping degrades at lower airspeed and higher altitude, sustaining out-of-phase yaw-roll coupling without a yaw damper.
- **PROOF:** High-altitude low-airspeed Dutch roll yaw-roll oscillation instability ([source](https://en.wikipedia.org/wiki/Dutch_roll))

### `AVIA-021` — flight_management_automation_verification
- **DON'T:** Do NOT rely on a two-pilot glass-cockpit Flight Management System (FMS) to detect, sanity-check, or reject erroneous pilot-entered fuel or performance data.
- **WHEN (Context/Regime):** When entering fuel and flight-planning parameters into an automated glass-cockpit FMS on a two-crew wide-body aircraft lacking an onboard flight engineer.
- **WHY IT BREAKS:** Without a third crewmember providing an independent human backup, the automated system propagates garbage-in-garbage-out inputs without warning, silently corrupting all downstream range and fuel burn outputs.
- **PROOF:** As recounted in 'The WORST Pilot Mistakes In Aviation!' on the 1983 Air Canada Boeing 767 (registration C-GAUN, Ottawa to Edmonton), removing the flight engineer left two pilots whose FMS blindly computed fuel burn, range, climb, and descent profiles under garbage-in-garbage-out behavior without flagging bad entered data. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-022` — high_altitude_aerodynamics
- **DON'T:** DO NOT execute turning maneuvers or fly unstabilized through clear air turbulence near the high-altitude aerodynamic ceiling.
- **WHEN (Context/Regime):** High-altitude steady flight at the aerodynamic ceiling (coffin corner / Q corner), where high-speed Mach buffet and low-speed stall buffet boundaries converge
- **WHY IT BREAKS:** The allowable speed corridor between Mach buffet and stall buffet narrows so severely that turning load factors or clear air turbulence gusts push the aircraft beyond either aerodynamic limit, inducing loss of control.
- **PROOF:** Coffin corner (Q corner) dual Mach-buffet and stall-buffet loss of control ([source](https://en.wikipedia.org/wiki/Coffin_corner_%28aerodynamics%29))

### `AVIA-023` — high_altitude_physiology
- **DON'T:** DO NOT continue ascending or remain at high altitude without supplemental oxygen once generalized hypoxia or altitude sickness develops.
- **WHEN (Context/Regime):** Ascent to high altitude breathing ambient hypoxic air without pressurization or supplemental oxygen.
- **WHY IT BREAKS:** Inadequate inspired oxygen causes generalized tissue hypoxia and altitude sickness that can progress to potentially fatal high-altitude pulmonary edema (HAPE) and high-altitude cerebral edema (HACE).
- **PROOF:** High-altitude pulmonary edema (HAPE) and high-altitude cerebral edema (HACE) ([source](https://en.wikipedia.org/wiki/Hypoxia_%28medicine%29))

### `AVIA-024` — high_altitude_physiology
- **DON'T:** DO NOT breathe from a closed-circuit rebreather or mixed-gas loop without verifying delivered oxygen concentration.
- **WHEN (Context/Regime):** Use of closed-circuit rebreather systems or artificial gas mixtures regulating oxygen fraction.
- **WHY IT BREAKS:** A malfunctioning oxygen-control system supplies a gas mixture with insufficient oxygen content, inducing acute generalized hypoxia even in healthy individuals with normal lungs and circulation.
- **PROOF:** Closed-circuit rebreather hypoxic breathing-gas failure ([source](https://en.wikipedia.org/wiki/Hypoxia_%28medicine%29))

### `AVIA-025` — minimum_equipment_list_compliance
- **DON'T:** Do NOT dispatch an aircraft under a single-channel FQIS Minimum Equipment List (MEL) deferral if cockpit fuel gauges are blank or without performing a manual dripstick check of the fuel load.
- **WHEN (Context/Regime):** When dispatching a commercial aircraft with one Fuel Quantity Indicator System channel tagged inoperative under MEL provisions.
- **WHY IT BREAKS:** The MEL permits single-channel operation solely because active cockpit display on the healthy channel plus manual dripstick verification preserves fuel-monitoring redundancy; departing with blank gauges leaves pilots with zero in-flight fuel indication.
- **PROOF:** As documented in 'The WORST Pilot Mistakes In Aviation!' regarding Air Canada Boeing 767 C-GAUN in July 1983, the MEL strictly forbade total loss of cockpit fuel indication (requiring grounding if blank) and allowed single-channel flight only when channel 1 gauges displayed fuel and a manual dripstick check replaced lost redundancy. ([source](https://www.youtube.com/watch?v=ev053zAeAE0))

### `AVIA-026` — pitot_static_instruments
- **DON'T:** DO NOT treat an erroneous airspeed, Mach, or altitude indication as an isolated single-instrument fault when pitot-static pressure is suspect.
- **WHEN (Context/Regime):** Any flight regime exhibiting erratic or implausible airspeed, Mach number, altitude, or altitude-trend readings.
- **WHY IT BREAKS:** The pitot tube and static port simultaneously supply pressure data to airspeed/altimeter indicators, air data computers, flight data recorders, altitude encoders, cabin pressurization controllers, and airspeed switches, causing correlated multi-system failure.
- **PROOF:** Pitot-static shared pressure bus multi-system corruption ([source](https://en.wikipedia.org/wiki/Pitot%E2%80%93static_system))

### `AVIA-027` — runway_hydroplaning
- **DON'T:** DO NOT expect steering or braking control authority once standing runway water separates all tires from the pavement.
- **WHEN (Context/Regime):** High-speed takeoff or landing rolls on flooded runways where a layer of water builds beneath the tires.
- **WHY IT BREAKS:** Water trapped between tire treads and pavement eliminates tire-surface traction, preventing control inputs from steering or decelerating; when all wheels aquaplane simultaneously, the aircraft slides as an uncontrolled sled.
- **PROOF:** Simultaneous all-wheel aquaplaning (uncontrolled sled state) ([source](https://en.wikipedia.org/wiki/Aquaplaning))

### `AVIA-028` — spatial_disorientation
- **DON'T:** NEVER fly by "seat of the pants" equilibrium sensations at night or in instrument meteorological conditions (IMC) without a visible horizon.
- **WHEN (Context/Regime):** Night flight or poor weather in actual or simulated IMC lacking a natural horizon, especially for pilots not trained or proficient in instrument flight
- **WHY IT BREAKS:** Without visual horizon feedback, misleading inner-ear equilibrium cues distort perceived attitude, leading the pilot into an unrecognized tightening spiral dive ending in CFIT or secondary mechanical failure.
- **PROOF:** Graveyard spiral (deadly/suicide spiral) and controlled flight into terrain (CFIT) ([source](https://en.wikipedia.org/wiki/Graveyard_spiral))

### `AVIA-029` — stall_spin_aerodynamics
- **DON'T:** NEVER apply sustained yaw input while at the stall point in any flight attitude unless intentionally entering a spin.
- **WHEN (Context/Regime):** Any flight attitude while the wing reaches its stall point with sufficient yaw present
- **WHY IT BREAKS:** Yaw creates unequal angle of attack, lift, and drag between the inside and outside wings (inside wing stalled while outside wing flies, or uneven dual stall), driving uncommanded autorotation toward the higher-drag stalled wing.
- **PROOF:** Asymmetric-wing stall autorotation spin entry ([source](https://en.wikipedia.org/wiki/Spin_%28aerodynamics%29))

### `AVIA-030` — stall_spin_aerodynamics
- **DON'T:** NEVER confuse an aerodynamic spin with a spiral dive or apply spiral-dive recovery controls to a spin (or vice versa).
- **WHEN (Context/Regime):** Rotating downward flight upset requiring discrimination between high-AoA stalled autorotation (airspeed below stall on at least one wing, shallow descent) and low-AoA high-airspeed spiral dive
- **WHY IT BREAKS:** In a spin at least one wing is stalled and conventional control inputs fail, whereas in a spiral dive neither wing is stalled and controls respond conventionally—each requires a distinct recovery procedure.
- **PROOF:** Spin vs. spiral dive misidentification and mismatched recovery control inputs ([source](https://en.wikipedia.org/wiki/Spin_%28aerodynamics%29))

### `AVIA-031` — stall_spin_aerodynamics
- **DON'T:** DO NOT attempt to arrest an established aerodynamic spin using intuitive conventional roll/pitch control inputs.
- **WHEN (Context/Regime):** Established spin with high angle of attack, below-stall airspeed on at least one wing, and shallow rotating downward path
- **WHY IT BREAKS:** Differential lift loss and higher drag on the stalled inside wing sustain autorotation about the longitudinal axis, requiring a specific counter-intuitive recovery sequence to break the stall and rotation.
- **PROOF:** Established autorotation spin ("tailspin") crash from intuitive control misuse ([source](https://en.wikipedia.org/wiki/Spin_%28aerodynamics%29))

### `AVIA-032` — stall_spin_aerodynamics
- **DON'T:** DO NOT equate an aerodynamic stall with engine failure or zero forward motion, or assume engine power prevents a stall.
- **WHEN (Context/Regime):** Fixed-wing aircraft or unpowered glider flight whenever wing angle of attack exceeds the critical angle (~15°, varying with foil shape, size, finish, and Reynolds number)
- **WHY IT BREAKS:** Stall is caused by upper-surface airflow separation when critical angle of attack is exceeded, producing sudden lift loss regardless of whether engines are running or stopped.
- **PROOF:** Power-independent critical-angle-of-attack upper-surface airflow separation stall ([source](https://en.wikipedia.org/wiki/Stall_%28fluid_dynamics%29))

### `AVIA-033` — stall_spin_aerodynamics
- **DON'T:** NEVER rely on clean-wing critical angle of attack (~15°) or clean stall speeds once ice has accreted on the wings.
- **WHEN (Context/Regime):** Fixed-wing flight with ice accretion altering wing airfoil shape and surface finish
- **WHY IT BREAKS:** Ice contamination reduces the wing's critical angle of attack below its clean value (~15°), causing sudden upper-surface airflow separation and lift loss at lower angles of attack and higher airspeeds than expected.
- **PROOF:** Wing-ice accretion lowering critical angle of attack and triggering premature stall ([source](https://en.wikipedia.org/wiki/Stall_%28fluid_dynamics%29))

### `AVIA-034` — takeoff_landing_aerodynamics
- **DON'T:** DO NOT rotate the nose upward too rapidly during takeoff in a tricycle-undercarriage fixed-wing aircraft.
- **WHEN (Context/Regime):** Takeoff rotation roll on tricycle-gear fixed-wing aircraft before main wheels leave the runway.
- **WHY IT BREAKS:** Excessive pitch-up rate pivots the aft fuselage around the main undercarriage past geometric ground clearance, driving the tail or empennage directly into the runway surface.
- **PROOF:** Takeoff over-rotation empennage tailstrike ([source](https://en.wikipedia.org/wiki/Tailstrike))

### `AVIA-035` — takeoff_landing_aerodynamics
- **DON'T:** DO NOT raise the nose sharply during final approach or flare in an attempt to land right near the runway threshold.
- **WHEN (Context/Regime):** Final approach and landing flare in tricycle-undercarriage fixed-wing aircraft aiming for an early touchdown near the threshold.
- **WHY IT BREAKS:** Abrupt pitch-up close to the surface lowers the empennage below safe clearance while sink rate persists, striking the tail against the runway before or during main-gear touchdown.
- **PROOF:** Landing excessive-flare threshold tailstrike ([source](https://en.wikipedia.org/wiki/Tailstrike))

### `AVIA-036` — takeoff_landing_aerodynamics
- **DON'T:** DO NOT maneuver a helicopter close to the ground near stationary objects without maintaining verified tail clearance.
- **WHEN (Context/Regime):** Helicopter low-hover, taxi, or confined-area operations close to ground level and stationary obstacles.
- **WHY IT BREAKS:** Inadvertent contact between the helicopter's extended tail assembly and a stationary ground object causes immediate structural impact and potential loss of directional control.
- **PROOF:** Helicopter ground-proximity tailstrike ([source](https://en.wikipedia.org/wiki/Tailstrike))

### `AVIA-037` — transonic_aerodynamics
- **DON'T:** DO NOT assume transonic nose-down pitch instability ("Mach tuck" / tuck under) only begins at Mach 1.0.
- **WHEN (Context/Regime):** High-subsonic flight significantly below Mach 1.0 as local airflow over the wing reaches supersonic speed
- **WHY IT BREAKS:** Supersonic flow develops locally over the wing well before aircraft flight Mach reaches 1.0, pitching the nose downward in an uncommanded tuck-under diving tendency.
- **PROOF:** Sub-Mach-1 onset of transonic Mach tuck (tuck under) diving tendency ([source](https://en.wikipedia.org/wiki/Mach_tuck))

### `AVIA-038` — turbine_propulsion
- **DON'T:** NEVER allow local compressor blade airflow disruption to persist unchecked in early or non-FADEC gas turbine engines.
- **WHEN (Context/Regime):** Gas turbine or turbocharger operation with simple aerodynamics and manual or hydromechanical fuel control units lacking FADEC protection
- **WHY IT BREAKS:** A local disruption of compressor airflow can propagate through the entire compressor stage as a compressor surge, escalating from momentary power loss to complete loss of compression.
- **PROOF:** Gas turbine compressor stall propagating into full compressor surge ([source](https://en.wikipedia.org/wiki/Compressor_stall))

### `AVIA-039` — wake_turbulence
- **DON'T:** DO NOT trail closely behind another aircraft during takeoff or landing phases near an airport.
- **WHEN (Context/Regime):** Low-speed, low-altitude airport takeoff and landing phases behind lift-generating aircraft operating at high angle of attack
- **WHY IT BREAKS:** High angle of attack maximizes trailing wingtip vortex strength while low speed and low altitude leave insufficient height above ground to recover from a wake-induced upset.
- **PROOF:** High-AoA wingtip-vortex wake turbulence upset at low recovery altitude ([source](https://en.wikipedia.org/wiki/Wake_turbulence))

### `AVIA-040` — wind_shear_meteorology
- **DON'T:** DO NOT assume clear skies and calm surface winds exclude severe low-level vertical wind shear.
- **WHEN (Context/Regime):** Operations under clear skies and calm surface winds where radiation inversions form, or near low-level jets, mountains, buildings, and wind turbines.
- **WHY IT BREAKS:** Radiation inversions and local terrain obstacles decouple air layers, creating steep changes in wind speed or direction over a short vertical or horizontal distance that abruptly alter aircraft control response.
- **PROOF:** Radiation-inversion vertical wind shear under clear skies and calm winds ([source](https://en.wikipedia.org/wiki/Wind_shear))

## Tier A — Repeated Empirical Failure Modes & Postmortems (4)

### `AVIA-041` — atmospheric_performance
- **DON'T:** DO NOT use indicated airspeed (IAS) as a direct proxy for true airspeed (TAS) margins at high density altitude.
- **WHEN (Context/Regime):** Hot, humid, or low-pressure atmospheric conditions producing elevated density altitude
- **WHY IT BREAKS:** Air-density reductions shift the relationship between IAS and TAS so a normal IAS corresponds to a significantly higher TAS, masking degraded climb, takeoff, and maneuvering margins.
- **PROOF:** Density-altitude IAS-to-TAS divergence masking reduced performance margins ([source](https://en.wikipedia.org/wiki/Density_altitude))

### `AVIA-042` — flight_dynamics
- **DON'T:** NEVER design a high-wing aircraft with excessive positive dihedral without compensating roll-to-yaw coupling via anhedral or artificial yaw damping.
- **WHEN (Context/Regime):** Aircraft airframes with wings mounted well above the center of gravity or with swept wings
- **WHY IT BREAKS:** Excessive roll-restoring stiffness overpowers directional damping and drives persistent out-of-phase tail-wagging yaw and side-to-side roll oscillations (Dutch roll), requiring slight anhedral or yaw dampers.
- **PROOF:** High-wing dihedral-driven Dutch roll tendency requiring anhedral geometry ([source](https://en.wikipedia.org/wiki/Dutch_roll))

### `AVIA-043` — pitot_static_instruments
- **DON'T:** DO NOT operate a US-registered aircraft beyond 24 calendar months without testing and inspecting its pitot-static system.
- **WHEN (Context/Regime):** US-registered aircraft approaching or exceeding 24 calendar months since the previous pitot-static test and inspection.
- **WHY IT BREAKS:** Uninspected leaks, obstructions, or calibration drift in pitot tubes, static ports, or connected encoders corrupt safety-critical altitude and airspeed outputs relied upon for flight control, pressurization, and separation.
- **PROOF:** CFR 24-calendar-month pitot-static inspection requirement ([source](https://en.wikipedia.org/wiki/Pitot%E2%80%93static_system))

### `AVIA-044` — runway_hydroplaning
- **DON'T:** DO NOT assume dry-runway braking or directional traction remains intact on wet pavement simply because full aquaplaning has not occurred.
- **WHEN (Context/Regime):** Ground roll, braking, or cornering on wet runways with surface moisture insufficient to lift tires into full hydroplaning.
- **WHY IT BREAKS:** Even before hydrodynamic separation occurs, surface water acts as a lubricant between tire rubber and pavement, measurably diminishing friction and directional/braking traction.
- **PROOF:** Wet-pavement boundary lubrication traction loss ([source](https://en.wikipedia.org/wiki/Aquaplaning))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (5)

### `AVIA-045` — cockpit_automation_human_factors
- **DON'T:** DO NOT bind identical operator control gestures to multiple different responses governed by a system state outside the operator's current locus of attention.
- **WHEN (Context/Regime):** Flight-deck, avionics, or human-machine interfaces where the operator's locus of attention ("heedstead") shifts away from mode indicators.
- **WHY IT BREAKS:** Per Jef Raskin's modality definition, once the current interface state leaves the operator's locus of attention, the operator loses state awareness and the identical physical gesture triggers an unintended mode-dependent system response.
- **PROOF:** Jef Raskin's locus-of-attention modality trap ([source](https://en.wikipedia.org/wiki/Mode_%28user_interface%29))

### `AVIA-046` — cockpit_automation_human_factors
- **DON'T:** DO NOT allow automated system mode transitions without strong state-change annunciation directly at the operator's locus of interaction.
- **WHEN (Context/Regime):** Automated or modal control interfaces undergoing state changes not explicitly initiated by the operator or occurring while attention is directed elsewhere.
- **WHY IT BREAKS:** Operators maintain mode awareness only when state changes are purposefully self-initiated or strongly signaled at the exact point of interaction; peripheral or silent transitions detach system behavior from the operator's mental model.
- **PROOF:** Silent/peripheral mode-change loss of operator state awareness ([source](https://en.wikipedia.org/wiki/Mode_%28user_interface%29))

### `AVIA-047` — high_altitude_physiology
- **DON'T:** DO NOT rule out tissue hypoxia solely because blood oxygen concentration is normal (absence of hypoxemia).
- **WHEN (Context/Regime):** Clinical or physiological evaluation where arterial blood oxygenation appears adequate despite suspected cellular oxygen deprivation.
- **WHY IT BREAKS:** Hypoxia is insufficient oxygen at the tissue level rather than in the blood; compromised local or general perfusion or inability of tissues to extract or metabolically process oxygen from oxygenated blood still produces tissue hypoxia.
- **PROOF:** Hypoxia vs. hypoxemia dissociation via perfusion or cellular extraction failure ([source](https://en.wikipedia.org/wiki/Hypoxia_%28medicine%29))

### `AVIA-048` — spatial_disorientation
- **DON'T:** DO NOT override or ignore flight-instrument attitude readings when somatic sensations conflict during IMC maneuvers.
- **WHEN (Context/Regime):** Actual or simulated IMC when physiological sensory illusions produce spatial disorientation
- **WHY IT BREAKS:** The pilot's misperceived sense of equilibrium masks an accelerating spiral dive; failing to recognize and respond to instrument readings is a primary cause of controlled flight into terrain.
- **PROOF:** Sensory-illusion graveyard spiral from failure to trust instrument attitude indications ([source](https://en.wikipedia.org/wiki/Graveyard_spiral))

### `AVIA-049` — spatial_disorientation
- **DON'T:** NEVER rely on vestibular, auditory, or proprioceptive cues to determine aircraft pitch or bank when external visual references are lost.
- **WHEN (Context/Regime):** Night operations or poor weather visibility without a visible horizon
- **WHY IT BREAKS:** Vision is the dominant orientation sense; without it, inner-ear vestibular, auditory, and skin/muscle/joint proprioceptive receptors generate illusory motion cues that cause inadvertent turns, climbs, or descents unless referenced to an attitude indicator.
- **PROOF:** Nonvisual sensory illusions causing inadvertent turning, climbing, or descending in degraded visibility ([source](https://en.wikipedia.org/wiki/Spatial_disorientation))
