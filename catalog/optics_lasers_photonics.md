# Optics, Lasers, Photonics & Fiber — Negative-Space Constraints (`46` verified)

> Invisible IR retinal burns, back-reflection diode kill, fiber fuse, thermal lensing & aberrations  
> **Compressed constraints:** `46` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (24)

### `OPT-001` — coherent_imaging_metrology
- **DON'T:** DO NOT treat speckle noise in radar, SAR, medical ultrasound, or optical coherence tomography (OCT) as external additive detector noise.
- **WHEN (Context/Regime):** Coherent illumination or coherent signal processing across finite-resolution cells containing distributed scatterers
- **WHY IT BREAKS:** Speckle is an inherent deterministic fluctuation in diffuse reflections caused by non-identical scatterers within each resolution cell whose phase-sensitive scattered waveforms sum constructively and destructively into bright and dark dots.
- **PROOF:** Coherent speckle interference in SAR, medical ultrasound, and optical coherence tomography ([source](https://en.wikipedia.org/wiki/Speckle_%28interference%29))

### `OPT-002` — diffraction_imaging
- **DON'T:** DO NOT attempt to increase resolution beyond a system's diffraction limit by eliminating lens manufacturing flaws or recalculating geometric aberrations.
- **WHEN (Context/Regime):** When a microscope, telescope, or camera has already reached diffraction-limited performance.
- **WHY IT BREAKS:** Lens imperfections and aberrations arise from manufacturing or calculation errors below the ideal ceiling, whereas the diffraction limit is imposed by wave diffraction physics and defines the absolute maximum resolution of a theoretically perfect optical system.
- **PROOF:** Diffraction limit of optical resolution ([source](https://en.wikipedia.org/wiki/Diffraction-limited_system))

### `OPT-003` — fiber_optic_communications
- **DON'T:** DO NOT transmit high-rate optical pulses over long fiber links assuming both polarization modes propagate at identical speeds.
- **WHEN (Context/Regime):** High-speed optical pulse transmission through fiber waveguides containing random imperfections and asymmetries
- **WHY IT BREAKS:** Random waveguide imperfections and asymmetries cause the two orthogonal polarizations to travel at different speeds, creating random pulse spreading (PMD) that is difficult to compensate and ultimately limits data transmission rate.
- **PROOF:** Polarization mode dispersion (PMD) random pulse spreading and fiber bit-rate limit ([source](https://en.wikipedia.org/wiki/Polarization_mode_dispersion))

### `OPT-004` — fiber_optics
- **DON'T:** NEVER construct a waveguide optical fiber with a cladding refractive index equal to or higher than the core refractive index.
- **WHEN (Context/Regime):** When designing or drawing glass or plastic core-cladding optical fibers.
- **WHY IT BREAKS:** Optical confinement inside the core depends on total internal reflection at the core-cladding interface, which fails unless the transparent cladding has a lower index of refraction than the core.
- **PROOF:** Total internal reflection failure when cladding refractive index >= core ([source](https://en.wikipedia.org/wiki/Optical_fiber))

### `OPT-005` — geometric_optics_refraction
- **DON'T:** DO NOT attempt to refract visible light out of common glass into air beyond 42° incidence or out of water into air beyond 49° incidence.
- **WHEN (Context/Regime):** Visible light propagating from a higher-refractive-index (lower wave speed) medium into a lower-refractive-index (higher wave speed) medium above the critical angle
- **WHY IT BREAKS:** As incidence approaches the critical angle, the refracted ray approaches 90° (parallel to the interface); beyond the critical angle, refraction conditions can no longer be satisfied, eliminating the transmitted refracted ray and forcing total reflection back into the internal medium.
- **PROOF:** Total internal reflection (TIR) at common glass-to-air (~42°) and water-to-air (~49°) boundaries ([source](https://en.wikipedia.org/wiki/Total_internal_reflection))

### `OPT-006` — geometric_optics_refraction
- **DON'T:** NEVER design a total-internal-reflection boundary for light traveling from a lower-refractive-index medium into a higher-refractive-index medium.
- **WHEN (Context/Regime):** Electromagnetic, acoustic, or water waves incident on an interface whose second medium has a lower wave speed (higher refractive index) than the first
- **WHY IT BREAKS:** Total internal reflection requires the second medium to have a higher wave speed (lower refractive index) so the refracted angle exceeds the incident angle and reaches 90°; entering a slower, higher-index medium fails to produce a critical-angle cutoff.
- **PROOF:** Absence of critical-angle reflection in low-index-to-high-index transitions ([source](https://en.wikipedia.org/wiki/Total_internal_reflection))

### `OPT-007` — high_energy_lasers
- **DON'T:** DO NOT scale high-energy laser intensity through air, glass, or a gain medium without accounting for wavelength-dependent absorption.
- **WHEN (Context/Regime):** Propagating high-energy laser beams through air, glass, or solid gain media at wavelengths with nonzero medium absorption
- **WHY IT BREAKS:** Absorbing a wavelength-dependent fraction of the radiation heats the medium and induces a self-generated thermal lens whose dioptric power scales with laser intensity, distorting the beam via thermal blooming (air) or thermal lensing (gain medium).
- **PROOF:** Thermal blooming in atmospheric air and thermal lensing in laser gain media ([source](https://en.wikipedia.org/wiki/Thermal_blooming))

### `OPT-008` — laser_beam_metrology
- **DON'T:** DO NOT measure beam diameter D_m at the beam's actual shifted focus when calculating divergence via Θ = D_m / f.
- **WHEN (Context/Regime):** Measuring the beam divergence of a divergent laser beam focused by a lens of focal length f
- **WHY IT BREAKS:** For a divergent beam, the actual focus lies behind the lens's rear focal plane; Θ = D_m / f holds strictly when D_m is measured at the rear focal plane where a truly collimated beam would focus, not at the shifted actual focus.
- **PROOF:** Rear-focal-plane vs. actual-focus error in lens-based divergence measurement (Θ = D_m / f) ([source](https://en.wikipedia.org/wiki/Beam_divergence))

### `OPT-009` — laser_beam_metrology
- **DON'T:** DO NOT compute beam divergence Θ = 2 arctan((D_f - D_i) / (2l)) from beam diameters sampled in the near field or close to any focus.
- **WHEN (Context/Regime):** Characterizing laser or RF aperture beam spreading near a beam focus or inside the near-field region
- **WHY IT BREAKS:** Beam divergence is defined strictly in the far field away from any focus, so diameters measured near a focus or inside the near field violate the far-field linear expansion geometry.
- **PROOF:** Near-field / focal-zone invalidation of far-field divergence Θ ([source](https://en.wikipedia.org/wiki/Beam_divergence))

### `OPT-010` — laser_beam_metrology
- **DON'T:** DO NOT narrow a laser beam's minimum waist diameter expecting to reduce its far-field beam divergence.
- **WHEN (Context/Regime):** Shaping a laser beam at fixed wavelength when poor beam quality is negligible
- **WHY IT BREAKS:** Laser divergence is proportional to wavelength and inversely proportional to the beam diameter at its narrowest point, so reducing the waist diameter increases far-field divergence.
- **PROOF:** Inverse waist-diameter scaling of diffraction-limited laser divergence ([source](https://en.wikipedia.org/wiki/Beam_divergence))

### `OPT-011` — laser_ocular_safety
- **DON'T:** NEVER rely on the human blink reflex to protect the retina from moderate- or high-power laser exposure.
- **WHEN (Context/Regime):** When working near unenclosed moderate- to high-power, low-divergence coherent laser beams.
- **WHY IT BREAKS:** The eye's lens focuses low-divergence coherent laser light onto an extremely small retinal spot, delivering destructive energy that causes permanent retinal injury in a fraction of a second—faster than the blink of an eye.
- **PROOF:** Sub-blink permanent retinal laser burn ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-012` — laser_ocular_safety
- **DON'T:** NEVER allow laser-induced retinal heating to reach even a +10°C (+18°F) transient temperature excursion.
- **WHEN (Context/Regime):** When laser radiation penetrates the eye and focuses onto retinal tissue.
- **WHY IT BREAKS:** A transient temperature increase of only +10°C (+18°F) is sufficient to thermally destroy retinal photoreceptor cells, resulting in permanent vision loss.
- **PROOF:** Thermal destruction of retinal photoreceptor cells at +10°C (+18°F) ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-013` — laser_ocular_safety
- **DON'T:** NEVER omit laser safety eyewear or assume diffuse reflections off non-specular surfaces are eye-safe around high-power lasers.
- **WHEN (Context/Regime):** When operating high-power lasers in rooms or enclosures with diffusely reflecting surfaces.
- **WHY IT BREAKS:** Sufficiently powerful beams retain hazardous irradiance even after diffuse scattering off a surface, exceeding ocular Maximum Permissible Exposure (MPE) and injuring the eye.
- **PROOF:** Ocular injury from diffuse high-power laser reflection (ANSI Z136 / IEC 60825) ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-014` — laser_ocular_safety
- **DON'T:** NEVER expose an unprotected eye to visible or near-infrared laser radiation between 400 nm and 1400 nm assuming the cornea will shield the retina.
- **WHEN (Context/Regime):** When operating sufficiently powerful lasers in the 400–1400 nm visible-to-near-infrared band.
- **WHY IT BREAKS:** Wavelengths from 400 nm to 1400 nm penetrate the eyeball unimpeded and are focused by the ocular lens onto the retina, causing concentrated retinal heating and photoreceptor destruction.
- **PROOF:** 400–1400 nm retinal thermal hazard window ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-015` — laser_ocular_safety
- **DON'T:** NEVER treat laser wavelengths below 400 nm or above 1400 nm as ocularly benign merely because they fail to reach the retina.
- **WHEN (Context/Regime):** During ocular exposure to laser radiation at wavelengths <400 nm (UV) or >1400 nm (mid/far-IR).
- **WHY IT BREAKS:** Radiation <400 nm or >1400 nm is heavily absorbed by the cornea and crystalline lens, damaging anterior ocular structures and inducing cataract development.
- **PROOF:** Corneal injury and cataract formation from <400 nm and >1400 nm laser absorption ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-016` — laser_tissue_safety
- **DON'T:** NEVER restrict high-power laser hazard controls to eye protection while leaving skin unprotected against beam contact.
- **WHEN (Context/Regime):** When working around high-power laser beams capable of intersecting exposed skin.
- **WHY IT BREAKS:** High-power laser energy absorbed by dermal tissue causes direct thermal skin burns in addition to ocular damage.
- **PROOF:** High-power laser thermal skin burns ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-017` — nonlinear_acousto_optics
- **DON'T:** DO NOT assume laser light transmitted through a crystal, macromolecular chain condensate, viscous liquid, or gas retains its input frequency, energy, and propagation direction under deformation or intense fields.
- **WHEN (Context/Regime):** Light traversing a transparent medium coupled via electrostriction, magnetostriction, or radiation pressure to acoustic phonons, dielectric polarons, or magnetic magnons
- **WHY IT BREAKS:** Because the medium's refractive index depends on compression-distension and shear-skewing deformation, low-frequency material-deformation waves act as an oscillating 3D diffraction grating that redirects a fraction of transmitted light into preferential directions with shifted momentum, frequency, and energy.
- **PROOF:** Brillouin light-scattering (BLS) frequency and momentum shift ([source](https://en.wikipedia.org/wiki/Brillouin_scattering))

### `OPT-018` — nonlinear_optics
- **DON'T:** NEVER apply the optical superposition principle or assume polarization density P scales linearly with electric field E in high-field laser media.
- **WHEN (Context/Regime):** When optical electric fields in a material medium exceed ~10^8 V/m (approaching atomic electric fields of ~10^11 V/m).
- **WHY IT BREAKS:** Intense fields push bound-electron Coulomb oscillators into an anharmonic regime and trigger vibrational, orientational, acoustic, and thermal responses, making material polarization nonlinear in E and invalidating linear superposition.
- **PROOF:** Breakdown of optical superposition principle in nonlinear optical media ([source](https://en.wikipedia.org/wiki/Nonlinear_optics))

### `OPT-019` — nonlinear_optics
- **DON'T:** NEVER use textbook perturbative polynomial-series polarization expansions at laser intensities at or above 10^14 W/cm^2.
- **WHEN (Context/Regime):** When input laser intensity in a nonlinear medium reaches or exceeds 10^14 W/cm^2.
- **WHY IT BREAKS:** The perturbative polynomial sum of order n for material polarization is valid only below 10^14 W/cm^2; at or above this threshold the perturbative regime breaks down.
- **PROOF:** Breakdown of perturbative nonlinear optics expansion above 10^14 W/cm^2 ([source](https://en.wikipedia.org/wiki/Nonlinear_optics))

### `OPT-020` — nonlinear_optics
- **DON'T:** NEVER expect nonlinear optical polarization or wave-mixing interactions in vacuum below the QED Schwinger limit.
- **WHEN (Context/Regime):** When propagating intense laser beams through vacuum at field strengths below the Schwinger limit.
- **WHY IT BREAKS:** Maxwell's equations are strictly linear in vacuum, so nonlinear optical processes require a material medium unless QED field intensities exceed the Schwinger limit.
- **PROOF:** Vacuum linearity of Maxwell's equations below the QED Schwinger limit ([source](https://en.wikipedia.org/wiki/Nonlinear_optics))

### `OPT-021` — photodermatology
- **DON'T:** NEVER expose skin in humans or animals to strong light after topical contact or oral/parenteral dosing of photoactive compounds such as tetracyclines or fluoroquinolones without photoprotection.
- **WHEN (Context/Regime):** When photoactive drugs (e.g., tetracyclines, fluoroquinolones) or plant/surface chemicals reach the skin topically or via systemic circulation and absorb light.
- **WHY IT BREAKS:** Light absorption by the photoactive molecule drives direct chemical changes that cause cellular toxicity, producing non-immune skin injury resembling an exaggerated sunburn (phototoxicity, photodermatitis, or phytophotodermatitis).
- **PROOF:** Drug-induced phototoxicity, photodermatitis, and phytophotodermatitis ([source](https://en.wikipedia.org/wiki/Phototoxicity))

### `OPT-022` — polarization_crystal_optics
- **DON'T:** DO NOT treat non-cubic crystalline optics such as calcite (Iceland spar) as isotropic single-ray refractors.
- **WHEN (Context/Regime):** Propagating light through crystals with non-cubic crystal structures
- **WHY IT BREAKS:** Non-cubic crystal symmetry gives a refractive index that varies with propagation direction and transverse field polarization, splitting an incident ray into two distinct refracted paths.
- **PROOF:** Double refraction in Iceland spar (calcite) and non-cubic crystals ([source](https://en.wikipedia.org/wiki/Birefringence))

### `OPT-023` — polarization_optics
- **DON'T:** DO NOT use a transparent dielectric surface at Brewster's angle as a non-polarizing reflector or to reflect the perfectly transmitted polarization state.
- **WHEN (Context/Regime):** When unpolarized light or light of the zero-reflection polarization strikes a transparent dielectric interface at Brewster's angle.
- **WHY IT BREAKS:** At Brewster's angle, that polarization state is 100% transmitted with zero reflection, so any reflected beam from unpolarized incident light emerges completely polarized in the orthogonal state.
- **PROOF:** Brewster's angle zero-reflection transmission and complete reflection polarization ([source](https://en.wikipedia.org/wiki/Brewster%27s_angle))

### `OPT-024` — x_ray_euv_optics
- **DON'T:** DO NOT apply visible-light total internal reflection (TIR) design rules to extreme ultraviolet (EUV) or X-ray optics.
- **WHEN (Context/Regime):** Oblique boundary reflection in the extreme ultraviolet and X-ray spectral regimes
- **WHY IT BREAKS:** In the extreme ultraviolet and X-ray regimes, the boundary reflection physics inverts relative to visible light, producing total external reflection rather than total internal reflection.
- **PROOF:** Total external reflection in extreme ultraviolet (EUV) and X-ray regimes ([source](https://en.wikipedia.org/wiki/Total_internal_reflection))

## Tier A — Repeated Empirical Failure Modes & Postmortems (18)

### `OPT-025` — coherent_imaging_metrology
- **DON'T:** DO NOT illuminate paper, wood, or painted surfaces with coherent visible light expecting uniform, non-granular diffuse reflection.
- **WHEN (Context/Regime):** Reflecting coherent visible light off common synthetic or natural surfaces whose profile fluctuations exceed the optical wavelength
- **WHY IT BREAKS:** Surface height variations larger than the visible wavelength make common materials optically rough, randomizing the phases of scattered waves within each resolution cell and producing granular constructive/destructive interference speckle.
- **PROOF:** Optically rough surface speckle pattern in visible coherent light ([source](https://en.wikipedia.org/wiki/Speckle_%28interference%29))

### `OPT-026` — fiber_optics
- **DON'T:** DO NOT deploy multi-mode optical fiber by default for communication links exceeding 1,050 meters (3,440 ft).
- **WHEN (Context/Regime):** When designing fiber-optic communication links longer than 1,050 meters (3,440 ft).
- **WHY IT BREAKS:** Multi-mode fibers have wider cores supporting many transverse propagation paths and are suited for short-distance or high-power links, whereas links beyond 1,050 meters require single-mode fibers (SMF) supporting a single mode.
- **PROOF:** Single-mode fiber transition threshold above 1,050 meters (3,440 ft) ([source](https://en.wikipedia.org/wiki/Optical_fiber))

### `OPT-027` — fiber_optics
- **DON'T:** DO NOT join optical fibers using electrical wire-splicing methods without precision end-face cleaving and core-to-core alignment.
- **WHEN (Context/Regime):** When creating permanent electric-arc fusion splices, mechanical splices, or connectorized joints between optical fibers.
- **WHY IT BREAKS:** Signal propagation is confined to aligned microscopic waveguide cores rather than bulk electrical conductors; un-cleaved end faces or misaligned cores prevent optical coupling and induce severe splice loss.
- **PROOF:** High insertion loss from poor fiber cleaving and core misalignment ([source](https://en.wikipedia.org/wiki/Optical_fiber))

### `OPT-028` — fluorescence_microscopy
- **DON'T:** NEVER run time-lapse or single-molecule fluorescence imaging at excessive illumination intensity, long exposure durations, or high photon energy without budgeting total excitation cycles.
- **WHEN (Context/Regime):** During time-lapse microscopy or real-time single-molecule fluorescence imaging (0.1–1 kW/cm^2).
- **WHY IT BREAKS:** Each absorption-emission cycle carries an equal probability of singlet-to-triplet transition that cleaves covalent bonds or triggers non-specific reactions, permanently destroying the fluorophore after a fixed cumulative exposure (intensity x time x cycles).
- **PROOF:** Irreversible triplet-state photobleaching (fading) of fluorophores ([source](https://en.wikipedia.org/wiki/Photobleaching))

### `OPT-029` — fluorescence_microscopy
- **DON'T:** NEVER perform pre-bleaching light exposure to quench sample autofluorescence after applying antibody-linked fluorescent probes.
- **WHEN (Context/Regime):** When pre-bleaching a specimen to suppress background autofluorescence and raise signal-to-noise ratio in fluorescence microscopy.
- **WHY IT BREAKS:** Photobleaching permanently destroys fluorophores via irreversible covalent bond modification; applying the bleaching exposure after labeling destroys the antibody-linked reporter molecules along with the autofluorescence.
- **PROOF:** Irreversible destruction of antibody-linked fluorophores by post-staining pre-bleaching ([source](https://en.wikipedia.org/wiki/Photobleaching))

### `OPT-030` — imaging_astronomy_optics
- **DON'T:** DO NOT build multi-element cameras, binoculars, microscopes, or planetary-astronomy telescopes with uncoated air-glass surfaces when high contrast is required.
- **WHEN (Context/Regime):** High-contrast imaging applications such as planetary astronomy using multi-element optical trains
- **WHY IT BREAKS:** Each uncoated surface reflects a fraction of incident light, reducing transmission efficiency and injecting reflected stray light into the imaging path that lowers image contrast.
- **PROOF:** Stray-light contrast degradation and reflection efficiency loss in uncoated multi-element optics ([source](https://en.wikipedia.org/wiki/Anti-reflective_coating))

### `OPT-031` — imaging_lens_design
- **DON'T:** DO NOT aim a multi-element zoom lens toward the Sun or an intense bright light source without a lens hood or shade.
- **WHEN (Context/Regime):** Shooting sunward or with a very bright light source near or inside the frame using high-element-count zoom lenses
- **WHY IT BREAKS:** Zoom lenses have many internal interfaces that multiply internal surface reflections and forward scatter from material imperfections, producing iris-diaphragm-shaped artifacts and washed-out glare.
- **PROOF:** Multi-interface iris-shaped lens flare and glare in zoom lenses ([source](https://en.wikipedia.org/wiki/Lens_flare))

### `OPT-032` — imaging_lens_design
- **DON'T:** DO NOT validate a zoom lens for uniform frame exposure solely at mid-range or telephoto focal lengths.
- **WHEN (Context/Regime):** Evaluating vignetting across a zoom lens's focal-length and aperture range
- **WHY IT BREAKS:** Vignetting can occur throughout the zoom range depending on aperture and focal length while remaining visually unnoticeable until the widest end (shortest focal length), where peripheral falloff can reach up to 3 EV.
- **PROOF:** Wide-end zoom lens vignetting causing up to 3 EV peripheral exposure drop ([source](https://en.wikipedia.org/wiki/Vignetting))

### `OPT-033` — laser_cavities
- **DON'T:** NEVER couple a laser cavity or optical oscillator to reflective downstream optics without an optical isolator (optical diode) in the path.
- **WHEN (Context/Regime):** When downstream components can reflect light backward toward an active optical oscillator or laser cavity.
- **WHY IT BREAKS:** Without an optical isolator permitting unidirectional transmission (such as a magneto-optic Faraday rotator device), backward-propagating reflections re-enter the laser cavity as destabilizing optical feedback.
- **PROOF:** Unwanted backward optical feedback into a laser cavity ([source](https://en.wikipedia.org/wiki/Optical_isolator))

### `OPT-034` — laser_ocular_safety
- **DON'T:** NEVER calculate laser Maximum Permissible Exposure (MPE) using thermal injury thresholds alone across all wavelengths.
- **WHEN (Context/Regime):** When setting exposure limits or specifying PPE under ANSI Z136, IEC 60825, or 21 CFR Part 1040 for specific photochemical-active laser wavelengths.
- **WHY IT BREAKS:** Although thermal effects predominate in most laser accidents, specific laser wavelengths drive photochemical tissue injury mechanisms that violate purely thermal safety assumptions.
- **PROOF:** Photochemical laser radiation injury ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-035` — polarization_crystal_optics
- **DON'T:** DO NOT clamp or subject optical plastics to mechanical stress in polarization-sensitive or single-path imaging assemblies.
- **WHEN (Context/Regime):** Transparent plastic optical elements under mechanical load, mounting strain, or residual molding stress
- **WHY IT BREAKS:** Mechanical stress makes plastics optically anisotropic (birefringent) so their refractive index depends on transverse polarization and propagation direction, splitting an incident ray into two orthogonally polarized rays taking slightly different paths.
- **PROOF:** Stress-induced birefringence and double refraction in plastics ([source](https://en.wikipedia.org/wiki/Birefringence))

### `OPT-036` — radar_sar_imaging
- **DON'T:** DO NOT assume speckle in conventional radar leaves the local average brightness of a region unbiased.
- **WHEN (Context/Regime):** Evaluating local intensity or grey-level averages in conventional coherent radar imagery
- **WHY IT BREAKS:** Coherent superposition of scattered returns across distributed resolution cells in conventional radar systematically increases the mean grey level of a local area.
- **PROOF:** Local mean grey-level elevation from conventional radar speckle ([source](https://en.wikipedia.org/wiki/Speckle_%28interference%29))

### `OPT-037` — radar_sar_imaging
- **DON'T:** DO NOT interpret synthetic aperture radar (SAR) ocean-wave profiles directly without accounting for the underlying speckle pedestal.
- **WHEN (Context/Regime):** Performing SAR oceanography over sea surfaces covered by gravity-capillary ripples
- **WHY IT BREAKS:** Coherent processing of backscattered signals from elementary scatterers (gravity-capillary ripples) generates severe speckle that manifests as a pedestal image sitting beneath the sea-wave image.
- **PROOF:** SAR oceanography gravity-capillary ripple speckle pedestal image ([source](https://en.wikipedia.org/wiki/Speckle_%28interference%29))

### `OPT-038` — refractive_imaging
- **DON'T:** DO NOT use an uncorrected single-material refractive lens for broadband multi-color imaging expecting a common focal plane and uniform magnification.
- **WHEN (Context/Regime):** When imaging polychromatic light across dark-bright boundaries through dispersive transparent lens elements.
- **WHY IT BREAKS:** Optical dispersion causes the refractive index of transparent lens materials to vary (typically decreasing) with increasing wavelength, shifting focal length and magnification by color and producing color or purple fringes along high-contrast edges.
- **PROOF:** Chromatic aberration (color fringing and purple fringing) ([source](https://en.wikipedia.org/wiki/Chromatic_aberration))

### `OPT-039` — refractive_imaging
- **DON'T:** DO NOT rely on uncorrected spherical lenses or spherical curved mirrors at wide apertures expecting off-center rays and central rays to share a common focus.
- **WHEN (Context/Regime):** When imaging through optical elements shaped with spherical surfaces where rays strike off-center.
- **WHY IT BREAKS:** Spherical surfaces refract or reflect off-center rays more or less strongly than rays striking near the center, spreading focal distance across radial zones and degrading image quality.
- **PROOF:** Spherical aberration (paraxial vs off-center focal deviation) ([source](https://en.wikipedia.org/wiki/Spherical_aberration))

### `OPT-040` — telescopy_aberrations
- **DON'T:** DO NOT extrapolate on-axis point-source sharpness to wide off-axis fields in telescopes or lenses with entrance-pupil magnification variation.
- **WHEN (Context/Regime):** When imaging off-axis point sources such as stars through optical designs or imperfect lenses exhibiting comatic aberration.
- **WHY IT BREAKS:** Variation in magnification across the entrance pupil displaces off-axis rays passing through different pupil zones, distorting point sources into comet-like tails.
- **PROOF:** Comatic aberration (comet-tail off-axis point-source distortion) ([source](https://en.wikipedia.org/wiki/Coma_%28optics%29))

### `OPT-041` — telescopy_aberrations
- **DON'T:** DO NOT assume comatic aberration calibrated at one wavelength remains constant across a wide spectral band in refractive or diffractive optics.
- **WHEN (Context/Regime):** When operating refractive or diffractive optical systems across a broad spectral range.
- **WHY IT BREAKS:** In refractive and diffractive systems, coma can vary as a function of wavelength, turning pupil-magnification distortion into wavelength-dependent chromatic aberration.
- **PROOF:** Wavelength-dependent chromatic coma in wide-band refractive/diffractive systems ([source](https://en.wikipedia.org/wiki/Coma_%28optics%29))

### `OPT-042` — thin_film_coatings
- **DON'T:** DO NOT deploy a thin-film anti-reflective (AR) coating at steep oblique angles or outside its specified UV, visible, or IR design band.
- **WHEN (Context/Regime):** Using alternating high- and low-refractive-index thin-film AR coatings at oblique incidence or mismatched wavelengths
- **WHY IT BREAKS:** Thin-film AR coatings depend on exact layer thicknesses to create destructive interference for reflected beams and constructive interference for transmitted beams; changing wavelength or incidence angle alters the interference phase condition, degrading reflection suppression and producing oblique color artifacts.
- **PROOF:** Oblique-angle color shift and band-limited reflection failure in multi-layer AR coatings ([source](https://en.wikipedia.org/wiki/Anti-reflective_coating))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (4)

### `OPT-043` — imaging_lens_design
- **DON'T:** DO NOT assume an image without visible aperture-shaped ghost artifacts is unaffected by lens flare.
- **WHEN (Context/Regime):** Evaluating optical imaging contrast and saturation in good-quality lenses without discrete bright-source ghosts
- **WHY IT BREAKS:** Widely distributed secondary flare acts as veiling glare that adds light to dark regions and adds white to saturated regions, degrading image contrast and color saturation even when discrete flare shapes are invisible.
- **PROOF:** Widely distributed veiling glare reducing contrast and color saturation ([source](https://en.wikipedia.org/wiki/Lens_flare))

### `OPT-044` — imaging_lens_design
- **DON'T:** DO NOT photograph projected images or videos off a projection screen expecting uniform center-to-edge brightness and saturation.
- **WHEN (Context/Regime):** Capturing photographs or video of an image projected onto a projection screen
- **WHY IT BREAKS:** Off-screen projection geometry produces a central hotspot with progressive reduction in brightness and saturation toward the frame periphery, mimicking lens vignetting.
- **PROOF:** Projection-screen "hotspot" peripheral brightness and saturation falloff ([source](https://en.wikipedia.org/wiki/Vignetting))

### `OPT-045` — laser_beam_metrology
- **DON'T:** DO NOT report a single unoriented scalar beam divergence for an elliptical laser or RF beam.
- **WHEN (Context/Regime):** Characterizing far-field angular spread of an elliptical-cross-section optical or RF beam
- **WHY IT BREAKS:** Because an elliptical cross section expands differently along its major and minor axes, beam divergence is undefined unless its axis orientation is explicitly specified.
- **PROOF:** Major- vs. minor-axis divergence ambiguity in elliptical-cross-section beams ([source](https://en.wikipedia.org/wiki/Beam_divergence))

### `OPT-046` — photodermatology
- **DON'T:** DO NOT misdiagnose acute light-triggered, sunburn-like skin irritation as an immune-mediated allergic reaction without checking for systemic photoactive drugs or topical plant/chemical contact.
- **WHEN (Context/Regime):** When a human or veterinary patient presents with exaggerated sunburn-like skin lesions restricted to light-exposed areas.
- **WHY IT BREAKS:** Phototoxicity is chemically induced by light-activated molecular changes and does not involve the immune system; framing it as an immune allergy overlooks the causative photoactive drug (e.g., tetracyclines, fluoroquinolones) or plant exposure.
- **PROOF:** Non-immune mechanism of phototoxicity vs immune photosensitivity ([source](https://en.wikipedia.org/wiki/Phototoxicity))
