# Optics, Lasers & Photonics (`69` constraints)

> Invisible IR retinal burns, back-reflection diode kill, fiber fuse & thermal lensing  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (34)

### `OPT-058` — spatial_sampling_moire_aliasing (`PRIMARY`)
- **DON'T:** NEVER assume finite-resolution pixel sampling can faithfully represent spatially bounded or conformally warped binary patterns without Moire aliasing.
- **WHEN:** When rendering or imaging sharp high-contrast spatial patterns (such as checkerboards under Mobius inversion) onto a discrete pixel grid.
- **WHY:** Any signal with finite spatial extension necessarily has infinite support in the Fourier domain; evaluating it at discrete non-infinitesimal pixel spacings folds frequencies above the spatial Nyquist rate back into low-frequency Moire interference patterns.
- **PROOF:** dsp.SE question "Why does this Moiré pattern look like this?" analyzing Mobius-inverted checkerboard GIFs in MATLAB. ([source](https://dsp.stackexchange.com/questions/38382/why-does-this-moir%c3%a9-pattern-look-like-this))

### `OPT-059` — nonlinear_clipping_aliasing (`PRIMARY`)
- **DON'T:** DO NOT apply digital hard clipping or other sharp non-linearities directly at the base sampling rate of a band-limited signal.
- **WHEN:** When amplifying and clipping or saturating a discrete-time sinusoid or waveform without prior oversampling or continuous-time interpolation.
- **WHY:** Non-linearities generate an infinite series of harmonics whose high-order terms exceed Nyquist and fold back below the fundamental as aliased distortion; avoiding Gibbs ripple does not prevent aliasing, requiring oversampling or continuous-time interpolation plus low-pass filtering before resampling.
- **PROOF:** dsp.SE question "Is there such a thing as band-limited non-linear distortion?" comparing amplified hard-clipped digital sine waves against band-limited synthesis. ([source](https://dsp.stackexchange.com/questions/2608/is-there-such-a-thing-as-band-limited-non-linear-distortion))

### `OPT-060` — multi_frame_superresolution_imaging (`PRIMARY`)
- **DON'T:** NEVER attempt multi-frame spatial superresolution or anti-aliasing from identical stationary camera exposures relying only on sensor noise.
- **WHEN:** When capturing multiple still frames with a fixed 2D image sensor (e.g., 16 MP) to reconstruct higher spatial resolution (e.g., 32 MP) or remove spatial aliasing.
- **WHY:** Superresolution requires slight sub-pixel spatial offsets between frames to supply new spatial sampling phases; without inter-frame motion or shift, averaging identical frames with CCD/CMOS noise only reduces random noise level and adds zero high-frequency spatial information.
- **PROOF:** dsp.SE question "Increasing Image Resolution" evaluating 4-frame 16MP-to-32MP reconstruction vs DSA8300 equivalent-time sampling. ([source](https://dsp.stackexchange.com/questions/4788/increasing-image-resolution))

### `OPT-062` — decimated_autocorrelation_snr (`PRIMARY`)
- **DON'T:** DO NOT decimate a noisy time series by factor D before computing its autocorrelation, even if you only need lags spaced by D.
- **WHEN:** When estimating autocorrelation functions or spectral moments of a second-order stationary signal embedded in white noise.
- **WHY:** Decimating the input sequence reduces the number of lagged products averaged from (N - kD) to (N - k)/D, throwing away D-fold sample averaging; while the expected value matches, variance from white noise increases and degrades autocorrelation SNR.
- **PROOF:** dsp.SE mathematical derivation in "What is the effect of aliasing on the magnitude of the autocorrelation?" comparing A_x[kD] against A_{x_d}[k]. ([source](https://dsp.stackexchange.com/questions/238/what-is-the-effect-of-aliasing-on-the-magnitude-of-the-autocorrelation))

### `OPT-063` — sinusoidal_aliasing_observability (`PRIMARY`)
- **DON'T:** DO NOT test an ADC or optical/RF sampling chain for aliasing using a single fixed-frequency sinusoid.
- **WHEN:** When verifying whether an acquisition pipeline is free of Nyquist foldover or sub-Nyquist modulation artifacts.
- **WHY:** An aliased stationary sinusoid at 2*fs - Q Hz produces discrete samples mathematically indistinguishable from an unaliased Q Hz sinusoid; only a time-varying frequency sweep (chirp) or multi-component waveform reveals spectral folding at fs/2.
- **PROOF:** dsp.SE question "Demonstrating the effect of aliasing" showing 8 kHz chirp spectrogram foldover vs fixed-tone ambiguity. ([source](https://dsp.stackexchange.com/questions/2326/demonstrating-the-effect-of-aliasing))

### `OPT-065` — bandlimited_white_noise_sampling (`PRIMARY`)
- **DON'T:** DO NOT expect oversampling continuous band-limited white noise to reduce per-sample noise power or keep adjacent noise samples uncorrelated.
- **WHEN:** When digitizing or simulating continuous-time white noise of one-sided PSD N0 filtered to bandwidth [-B, B] at sample rate fs.
- **WHY:** Sampled noise power equals R_Y[0] = R_X(0) = B*N0 regardless of sampling rate fs, and its autocorrelation R_Y[k] = B*N0*sinc(2Bk/fs) vanishes only at integer multiples of 1/(2B); sampling at rates other than fs = 2B/i yields correlated discrete noise samples.
- **PROOF:** dsp.SE derivation in "Sampling of band-limited white noise" analyzing continuous B = 10 kHz white noise with autocorrelation zeros at multiples of 50 microseconds. ([source](https://dsp.stackexchange.com/questions/24874/sampling-of-band-limited-white-noise))

### `OPT-066` — spectral_sampling_time_aliasing (`PRIMARY`)
- **DON'T:** DO NOT synthesize an inverse filter or impulse response via an N-point IFFT of frequency-domain samples without zero-padding beyond the full impulse decay.
- **WHEN:** When computing compensation filters or impulse responses via ifft(H0[f] - H[f]) from N discrete frequency samples of a DTFT.
- **WHY:** Sampling the frequency-domain spectrum at spacing 2*pi/N is mathematically dual to time-domain sampling: the N-point IDFT reconstructs the periodically folded sum sum_l y[n + lN], causing time-domain aliasing whenever y[n] extends beyond length N.
- **PROOF:** dsp.SE derivation in "Does sampling in the frequency domain cause time-domain aliasing?" deriving y_tilde[n] = sum_{l=-inf}^{inf} y[n + lN]. ([source](https://dsp.stackexchange.com/questions/26940/does-sampling-in-the-frequency-domain-cause-time-domain-aliasing))

### `OPT-067` — boxcar_decimation_aliasing (`PRIMARY`)
- **DON'T:** DO NOT use a length-K moving average (boxcar) filter as the sole anti-aliasing prefilter before decimating by factor K.
- **WHEN:** When downsampling high-rate sensor data by factor K to a new Nyquist frequency fs/(2K) in noisy or spiky measurement streams.
- **WHY:** Averaging does not alter the output Nyquist frequency, and a length-K rectangular moving average has a sinc frequency response with large sidelobes past fs/(2K) that leak high-frequency energy into aliased baseband bins while rigidly locking filter length to K.
- **PROOF:** dsp.SE analysis "Moving average before downsampling: effect on Nyquist frequency?" comparing a decimate-by-10 length-10 moving average against order-30 FIR filters. ([source](https://dsp.stackexchange.com/questions/85458/moving-average-before-downsampling-effect-on-nyquist-frequency))

### `OPT-068` — unfiltered_pulse_edge_aliasing (`PRIMARY`)
- **DON'T:** DO NOT sample an unfiltered square wave or step pulse assuming its low fundamental frequency prevents aliasing.
- **WHEN:** When digitizing rectangular pulses, digital clocks, or sharp spatial/temporal edges without an analog anti-aliasing low-pass filter.
- **WHY:** Any pulse-edge shift occurring between consecutive discrete sample instants leaves the sampled values completely identical, permanently destroying sub-sample edge-timing information and folding infinite edge harmonics into low-frequency aliased tones and constant-amplitude Gibbs edge overshoot.
- **PROOF:** dsp.SE question "Why is a square wave aliased?" demonstrating two distinct analog square pulses with edges in ]0.7, 0.8[ producing identical discrete samples, citing Stilson & Smith and He et al. (ICASSP 2015). ([source](https://dsp.stackexchange.com/questions/28154/why-is-a-square-wave-aliased))

### `OPT-069` — linear_chirp_phase_derivative (`PRIMARY`)
- **DON'T:** NEVER parameterize a linear frequency sweep as sin(2*pi*(a + b*t)*t) expecting instantaneous frequency to equal a + b*t.
- **WHEN:** When synthesizing or calibrating a linearly swept chirp signal up to the Nyquist frequency at constant sample rate.
- **WHY:** Instantaneous frequency is the time derivative (1/(2*pi)) * d(phi)/dt, not phase divided by time; setting phi(t) = 2*pi*(a*t + b*t^2) produces instantaneous frequency a + 2*b*t, hitting Nyquist twice as early (e.g., at t = (0.5 - a)/(2b) = 300 instead of 600).
- **PROOF:** dsp.SE question "Nyquist frequency isn't working" debugging a chirp with a = 0.2, b = 0.0005, fs = 1 Hz hitting Nyquist at t = 300 instead of t = 600. ([source](https://dsp.stackexchange.com/questions/76101/nyquist-frequency-isnt-working))

### `OPT-001` — coherent_imaging_metrology (`ENCYC`)
- **DON'T:** DO NOT treat speckle noise in radar, SAR, medical ultrasound, or optical coherence tomography (OCT) as external additive detector noise.
- **WHEN:** Coherent illumination or coherent signal processing across finite-resolution cells containing distributed scatterers
- **WHY:** Speckle is an inherent deterministic fluctuation in diffuse reflections caused by non-identical scatterers within each resolution cell whose phase-sensitive scattered waveforms sum constructively and destructively into bright and dark dots.
- **PROOF:** Coherent speckle interference in SAR, medical ultrasound, and optical coherence tomography ([source](https://en.wikipedia.org/wiki/Speckle_%28interference%29))

### `OPT-002` — diffraction_imaging (`ENCYC`)
- **DON'T:** DO NOT attempt to increase resolution beyond a system's diffraction limit by eliminating lens manufacturing flaws or recalculating geometric aberrations.
- **WHEN:** When a microscope, telescope, or camera has already reached diffraction-limited performance.
- **WHY:** Lens imperfections and aberrations arise from manufacturing or calculation errors below the ideal ceiling, whereas the diffraction limit is imposed by wave diffraction physics and defines the absolute maximum resolution of a theoretically perfect optical system.
- **PROOF:** Diffraction limit of optical resolution ([source](https://en.wikipedia.org/wiki/Diffraction-limited_system))

### `OPT-003` — fiber_optic_communications (`ENCYC`)
- **DON'T:** DO NOT transmit high-rate optical pulses over long fiber links assuming both polarization modes propagate at identical speeds.
- **WHEN:** High-speed optical pulse transmission through fiber waveguides containing random imperfections and asymmetries
- **WHY:** Random waveguide imperfections and asymmetries cause the two orthogonal polarizations to travel at different speeds, creating random pulse spreading (PMD) that is difficult to compensate and ultimately limits data transmission rate.
- **PROOF:** Polarization mode dispersion (PMD) random pulse spreading and fiber bit-rate limit ([source](https://en.wikipedia.org/wiki/Polarization_mode_dispersion))

### `OPT-004` — fiber_optics (`ENCYC`)
- **DON'T:** NEVER construct a waveguide optical fiber with a cladding refractive index equal to or higher than the core refractive index.
- **WHEN:** When designing or drawing glass or plastic core-cladding optical fibers.
- **WHY:** Optical confinement inside the core depends on total internal reflection at the core-cladding interface, which fails unless the transparent cladding has a lower index of refraction than the core.
- **PROOF:** Total internal reflection failure when cladding refractive index >= core ([source](https://en.wikipedia.org/wiki/Optical_fiber))

### `OPT-005` — geometric_optics_refraction (`ENCYC`)
- **DON'T:** DO NOT attempt to refract visible light out of common glass into air beyond 42° incidence or out of water into air beyond 49° incidence.
- **WHEN:** Visible light propagating from a higher-refractive-index (lower wave speed) medium into a lower-refractive-index (higher wave speed) medium above the critical angle
- **WHY:** As incidence approaches the critical angle, the refracted ray approaches 90° (parallel to the interface); beyond the critical angle, refraction conditions can no longer be satisfied, eliminating the transmitted refracted ray and forcing total reflection back into the internal medium.
- **PROOF:** Total internal reflection (TIR) at common glass-to-air (~42°) and water-to-air (~49°) boundaries ([source](https://en.wikipedia.org/wiki/Total_internal_reflection))

### `OPT-006` — geometric_optics_refraction (`ENCYC`)
- **DON'T:** NEVER design a total-internal-reflection boundary for light traveling from a lower-refractive-index medium into a higher-refractive-index medium.
- **WHEN:** Electromagnetic, acoustic, or water waves incident on an interface whose second medium has a lower wave speed (higher refractive index) than the first
- **WHY:** Total internal reflection requires the second medium to have a higher wave speed (lower refractive index) so the refracted angle exceeds the incident angle and reaches 90°; entering a slower, higher-index medium fails to produce a critical-angle cutoff.
- **PROOF:** Absence of critical-angle reflection in low-index-to-high-index transitions ([source](https://en.wikipedia.org/wiki/Total_internal_reflection))

### `OPT-007` — high_energy_lasers (`ENCYC`)
- **DON'T:** DO NOT scale high-energy laser intensity through air, glass, or a gain medium without accounting for wavelength-dependent absorption.
- **WHEN:** Propagating high-energy laser beams through air, glass, or solid gain media at wavelengths with nonzero medium absorption
- **WHY:** Absorbing a wavelength-dependent fraction of the radiation heats the medium and induces a self-generated thermal lens whose dioptric power scales with laser intensity, distorting the beam via thermal blooming (air) or thermal lensing (gain medium).
- **PROOF:** Thermal blooming in atmospheric air and thermal lensing in laser gain media ([source](https://en.wikipedia.org/wiki/Thermal_blooming))

### `OPT-008` — laser_beam_metrology (`ENCYC`)
- **DON'T:** DO NOT measure beam diameter D_m at the beam's actual shifted focus when calculating divergence via Θ = D_m / f.
- **WHEN:** Measuring the beam divergence of a divergent laser beam focused by a lens of focal length f
- **WHY:** For a divergent beam, the actual focus lies behind the lens's rear focal plane; Θ = D_m / f holds strictly when D_m is measured at the rear focal plane where a truly collimated beam would focus, not at the shifted actual focus.
- **PROOF:** Rear-focal-plane vs. actual-focus error in lens-based divergence measurement (Θ = D_m / f) ([source](https://en.wikipedia.org/wiki/Beam_divergence))

### `OPT-009` — laser_beam_metrology (`ENCYC`)
- **DON'T:** DO NOT compute beam divergence Θ = 2 arctan((D_f - D_i) / (2l)) from beam diameters sampled in the near field or close to any focus.
- **WHEN:** Characterizing laser or RF aperture beam spreading near a beam focus or inside the near-field region
- **WHY:** Beam divergence is defined strictly in the far field away from any focus, so diameters measured near a focus or inside the near field violate the far-field linear expansion geometry.
- **PROOF:** Near-field / focal-zone invalidation of far-field divergence Θ ([source](https://en.wikipedia.org/wiki/Beam_divergence))

### `OPT-010` — laser_beam_metrology (`ENCYC`)
- **DON'T:** DO NOT narrow a laser beam's minimum waist diameter expecting to reduce its far-field beam divergence.
- **WHEN:** Shaping a laser beam at fixed wavelength when poor beam quality is negligible
- **WHY:** Laser divergence is proportional to wavelength and inversely proportional to the beam diameter at its narrowest point, so reducing the waist diameter increases far-field divergence.
- **PROOF:** Inverse waist-diameter scaling of diffraction-limited laser divergence ([source](https://en.wikipedia.org/wiki/Beam_divergence))

### `OPT-011` — laser_ocular_safety (`ENCYC`)
- **DON'T:** NEVER rely on the human blink reflex to protect the retina from moderate- or high-power laser exposure.
- **WHEN:** When working near unenclosed moderate- to high-power, low-divergence coherent laser beams.
- **WHY:** The eye's lens focuses low-divergence coherent laser light onto an extremely small retinal spot, delivering destructive energy that causes permanent retinal injury in a fraction of a second—faster than the blink of an eye.
- **PROOF:** Sub-blink permanent retinal laser burn ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-012` — laser_ocular_safety (`ENCYC`)
- **DON'T:** NEVER allow laser-induced retinal heating to reach even a +10°C (+18°F) transient temperature excursion.
- **WHEN:** When laser radiation penetrates the eye and focuses onto retinal tissue.
- **WHY:** A transient temperature increase of only +10°C (+18°F) is sufficient to thermally destroy retinal photoreceptor cells, resulting in permanent vision loss.
- **PROOF:** Thermal destruction of retinal photoreceptor cells at +10°C (+18°F) ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-013` — laser_ocular_safety (`ENCYC`)
- **DON'T:** NEVER omit laser safety eyewear or assume diffuse reflections off non-specular surfaces are eye-safe around high-power lasers.
- **WHEN:** When operating high-power lasers in rooms or enclosures with diffusely reflecting surfaces.
- **WHY:** Sufficiently powerful beams retain hazardous irradiance even after diffuse scattering off a surface, exceeding ocular Maximum Permissible Exposure (MPE) and injuring the eye.
- **PROOF:** Ocular injury from diffuse high-power laser reflection (ANSI Z136 / IEC 60825) ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-014` — laser_ocular_safety (`ENCYC`)
- **DON'T:** NEVER expose an unprotected eye to visible or near-infrared laser radiation between 400 nm and 1400 nm assuming the cornea will shield the retina.
- **WHEN:** When operating sufficiently powerful lasers in the 400–1400 nm visible-to-near-infrared band.
- **WHY:** Wavelengths from 400 nm to 1400 nm penetrate the eyeball unimpeded and are focused by the ocular lens onto the retina, causing concentrated retinal heating and photoreceptor destruction.
- **PROOF:** 400–1400 nm retinal thermal hazard window ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-015` — laser_ocular_safety (`ENCYC`)
- **DON'T:** NEVER treat laser wavelengths below 400 nm or above 1400 nm as ocularly benign merely because they fail to reach the retina.
- **WHEN:** During ocular exposure to laser radiation at wavelengths <400 nm (UV) or >1400 nm (mid/far-IR).
- **WHY:** Radiation <400 nm or >1400 nm is heavily absorbed by the cornea and crystalline lens, damaging anterior ocular structures and inducing cataract development.
- **PROOF:** Corneal injury and cataract formation from <400 nm and >1400 nm laser absorption ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-016` — laser_tissue_safety (`ENCYC`)
- **DON'T:** NEVER restrict high-power laser hazard controls to eye protection while leaving skin unprotected against beam contact.
- **WHEN:** When working around high-power laser beams capable of intersecting exposed skin.
- **WHY:** High-power laser energy absorbed by dermal tissue causes direct thermal skin burns in addition to ocular damage.
- **PROOF:** High-power laser thermal skin burns ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-017` — nonlinear_acousto_optics (`ENCYC`)
- **DON'T:** DO NOT assume laser light transmitted through a crystal, macromolecular chain condensate, viscous liquid, or gas retains its input frequency, energy, and propagation direction under deformation or intense fields.
- **WHEN:** Light traversing a transparent medium coupled via electrostriction, magnetostriction, or radiation pressure to acoustic phonons, dielectric polarons, or magnetic magnons
- **WHY:** Because the medium's refractive index depends on compression-distension and shear-skewing deformation, low-frequency material-deformation waves act as an oscillating 3D diffraction grating that redirects a fraction of transmitted light into preferential directions with shifted momentum, frequency, and energy.
- **PROOF:** Brillouin light-scattering (BLS) frequency and momentum shift ([source](https://en.wikipedia.org/wiki/Brillouin_scattering))

### `OPT-018` — nonlinear_optics (`ENCYC`)
- **DON'T:** NEVER apply the optical superposition principle or assume polarization density P scales linearly with electric field E in high-field laser media.
- **WHEN:** When optical electric fields in a material medium exceed ~10^8 V/m (approaching atomic electric fields of ~10^11 V/m).
- **WHY:** Intense fields push bound-electron Coulomb oscillators into an anharmonic regime and trigger vibrational, orientational, acoustic, and thermal responses, making material polarization nonlinear in E and invalidating linear superposition.
- **PROOF:** Breakdown of optical superposition principle in nonlinear optical media ([source](https://en.wikipedia.org/wiki/Nonlinear_optics))

### `OPT-019` — nonlinear_optics (`ENCYC`)
- **DON'T:** NEVER use textbook perturbative polynomial-series polarization expansions at laser intensities at or above 10^14 W/cm^2.
- **WHEN:** When input laser intensity in a nonlinear medium reaches or exceeds 10^14 W/cm^2.
- **WHY:** The perturbative polynomial sum of order n for material polarization is valid only below 10^14 W/cm^2; at or above this threshold the perturbative regime breaks down.
- **PROOF:** Breakdown of perturbative nonlinear optics expansion above 10^14 W/cm^2 ([source](https://en.wikipedia.org/wiki/Nonlinear_optics))

### `OPT-020` — nonlinear_optics (`ENCYC`)
- **DON'T:** NEVER expect nonlinear optical polarization or wave-mixing interactions in vacuum below the QED Schwinger limit.
- **WHEN:** When propagating intense laser beams through vacuum at field strengths below the Schwinger limit.
- **WHY:** Maxwell's equations are strictly linear in vacuum, so nonlinear optical processes require a material medium unless QED field intensities exceed the Schwinger limit.
- **PROOF:** Vacuum linearity of Maxwell's equations below the QED Schwinger limit ([source](https://en.wikipedia.org/wiki/Nonlinear_optics))

### `OPT-021` — photodermatology (`ENCYC`)
- **DON'T:** NEVER expose skin in humans or animals to strong light after topical contact or oral/parenteral dosing of photoactive compounds such as tetracyclines or fluoroquinolones without photoprotection.
- **WHEN:** When photoactive drugs (e.g., tetracyclines, fluoroquinolones) or plant/surface chemicals reach the skin topically or via systemic circulation and absorb light.
- **WHY:** Light absorption by the photoactive molecule drives direct chemical changes that cause cellular toxicity, producing non-immune skin injury resembling an exaggerated sunburn (phototoxicity, photodermatitis, or phytophotodermatitis).
- **PROOF:** Drug-induced phototoxicity, photodermatitis, and phytophotodermatitis ([source](https://en.wikipedia.org/wiki/Phototoxicity))

### `OPT-022` — polarization_crystal_optics (`ENCYC`)
- **DON'T:** DO NOT treat non-cubic crystalline optics such as calcite (Iceland spar) as isotropic single-ray refractors.
- **WHEN:** Propagating light through crystals with non-cubic crystal structures
- **WHY:** Non-cubic crystal symmetry gives a refractive index that varies with propagation direction and transverse field polarization, splitting an incident ray into two distinct refracted paths.
- **PROOF:** Double refraction in Iceland spar (calcite) and non-cubic crystals ([source](https://en.wikipedia.org/wiki/Birefringence))

### `OPT-023` — polarization_optics (`ENCYC`)
- **DON'T:** DO NOT use a transparent dielectric surface at Brewster's angle as a non-polarizing reflector or to reflect the perfectly transmitted polarization state.
- **WHEN:** When unpolarized light or light of the zero-reflection polarization strikes a transparent dielectric interface at Brewster's angle.
- **WHY:** At Brewster's angle, that polarization state is 100% transmitted with zero reflection, so any reflected beam from unpolarized incident light emerges completely polarized in the orthogonal state.
- **PROOF:** Brewster's angle zero-reflection transmission and complete reflection polarization ([source](https://en.wikipedia.org/wiki/Brewster%27s_angle))

### `OPT-024` — x_ray_euv_optics (`ENCYC`)
- **DON'T:** DO NOT apply visible-light total internal reflection (TIR) design rules to extreme ultraviolet (EUV) or X-ray optics.
- **WHEN:** Oblique boundary reflection in the extreme ultraviolet and X-ray spectral regimes
- **WHY:** In the extreme ultraviolet and X-ray regimes, the boundary reflection physics inverts relative to visible light, producing total external reflection rather than total internal reflection.
- **PROOF:** Total external reflection in extreme ultraviolet (EUV) and X-ray regimes ([source](https://en.wikipedia.org/wiki/Total_internal_reflection))

## Tier A — Empirical Failure Modes & Postmortems (31)

### `OPT-047` — plasmonic_metasurface_slr_lidt (`PRIMARY`)
- **DON'T:** NEVER excite a surface lattice resonance (SLR) at the fundamental pump wavelength to boost second-harmonic generation (SHG) in high-power periodic plasmonic metasurfaces.
- **WHEN:** When designing or operating periodic gold nanobar metasurfaces for high-power SHG where both nonlinear conversion efficiency and laser-induced damage threshold (LIDT) are constrained.
- **WHY:** Angle-resolved measurements and simulations show that exciting an SLR at the fundamental pump wavelength intensifies sub-wavelength field confinement at the driving frequency, simultaneously enhancing SHG and lowering the metasurface LIDT, whereas exciting an SLR at the second-harmonic wavelength maximizes SHG without reducing LIDT.
- **PROOF:** Laser-induced damage threshold of periodic plasmonic metasurfaces (angle-resolved SHG and LIDT measurements on periodic gold nanobar metasurfaces) ([source](http://arxiv.org/abs/2611.15590v1))

### `OPT-048` — silica_fiber_fuse_defect_absorption (`PRIMARY`)
- **DON'T:** NEVER estimate fiber-fuse initiation thresholds in high-power silica ytterbium-doped fiber (YDF) amplifiers using intrinsic silica absorption or isothermal core assumptions.
- **WHEN:** When evaluating critical optical power and thermal limits against spontaneous fiber-fuse initiation in 976-nm laser-diode-pumped or 1018-nm tandem-pumped 10/130-um silica YDF amplifiers.
- **WHY:** Initiation of fiber fuse (IFF) in silica fibers is triggered by localized defect-induced absorption acting as a concentrated heat source in 3D solid-state heat transfer, coupled with spatially varying operating temperatures along the gain fiber; exceeding the resulting local critical temperature initiates catastrophic self-propagating fiber destruction.
- **PROOF:** On the initiation of fiber fuse damage in high-power ytterbium-doped fiber lasers (3D solid-state heat-transfer IFF model and analytical gain-fiber temperature profiles for 10/130-um YDFs) ([source](http://arxiv.org/abs/2206.05656v1))

### `OPT-049` — lidt_vacuum_hene_resolution_limit (`PRIMARY`)
- **DON'T:** DO NOT rely on 4x He-Ne laser reflective external imaging to rule out incipient laser-induced damage features smaller than 35 um during vacuum LIDT testing.
- **WHEN:** When performing non-intrusive external in-situ damage detection through a vacuum chamber viewport on opaque silica wafers or transparent 1030-nm dielectric mirrors.
- **WHY:** Although external 4x He-Ne reflective imaging keeps imaging optics outside the vacuum chamber to preserve chamber cleanliness, validation on both opaque silica wafers and 1030-nm dielectric mirrors establishes 35 um as the minimum damage size reliably recognized, leaving smaller damage pits unresolvable.
- **PROOF:** Detection of the laser induced damage using a He Ne laser reflective imaging technique (verified on opaque silica wafer and 1030-nm dielectric mirror samples with a 35 um minimum distinguishable damage size) ([source](http://arxiv.org/abs/2509.10217v4))

### `OPT-050` — hybrid_grating_ultrafast_lidt_scaling (`PRIMARY`)
- **DON'T:** NEVER extrapolate ultrafast laser-induced damage thresholds (LIDT) of hybrid multilayer dielectric gratings across 10-500 fs using a single fixed pulse-duration scaling exponent.
- **WHEN:** When designing or qualifying hybrid metallic/multilayer-dielectric (MLD) gratings for ultrahigh-intensity laser systems across pulse durations from 10 fs to 500 fs.
- **WHY:** Dynamic finite-difference time-domain modeling with linear and nonlinear absorption reveals that LIDT pulse-duration scaling exponents vary across the 10-500 fs window and depend strongly on both material bandgap and internal grating field distribution, so fixed-exponent scaling mispredicts damage onset.
- **PROOF:** Pulse-Duration Scaling of Ultrafast Laser-Induced Damage Threshold in Hybrid Gratings (dynamic FDTD + linear/nonlinear absorption model validated against three representative grating designs across 10-500 fs) ([source](http://arxiv.org/abs/2606.11395v1))

### `OPT-051` — polymer_fiber_fuse_threshold_scaling (`PRIMARY`)
- **DON'T:** NEVER apply standard silica optical fiber fuse power-density thresholds or propagation-velocity scaling constants to polymer optical fibers (POFs).
- **WHEN:** When setting safe optical power-density limits or fuse-propagation budgets for high-transmission-capacity polymer optical fiber links.
- **WHY:** Experimental measurements show POF fiber fuse initiates at a threshold power density equal to 1/186 of standard silica fiber's threshold and exhibits a velocity-to-power-density proportionality constant 16.8 times silica's (propagating at 21.9 mm/s, 1-2 orders of magnitude slower), causing destructive fuse onset far below silica power limits.
- **PROOF:** Polymer optical fiber fuse (experimental POF fuse measurements: 21.9 mm/s propagation velocity, 1/186 silica threshold power density, and 16.8x velocity-to-power-density constant) ([source](http://arxiv.org/abs/1307.2329v1))

### `OPT-052` — polymer_fiber_fuse_void_morphology (`PRIMARY`)
- **DON'T:** DO NOT screen polymer optical fibers (POFs) for fiber-fuse failure by searching exclusively for the periodic void arrays characteristic of silica fibers.
- **WHEN:** When conducting post-mortem optical inspection of damaged polymer optical fibers suspected of undergoing a fiber-fuse event.
- **WHY:** Unlike standard silica optical fibers that leave periodic voids in the core after fuse passage, a fiber fuse in a polymer optical fiber forms an oscillatory continuous curve along the damaged core, causing silica-trained morphology checks to misclassify or miss POF fuse tracks.
- **PROOF:** Polymer optical fiber fuse (experimental demonstration showing oscillatory continuous curve formation instead of periodic voids after POF fuse passage) ([source](http://arxiv.org/abs/1307.2329v1))

### `OPT-053` — multilayer_interface_franz_keldysh_lidt (`PRIMARY`)
- **DON'T:** NEVER assume that eliminating isolated coating defects makes discrete-layer optical multilayers immune to ultrafast laser-induced damage or apply rugate-filter LIDT expectations to sharp-interface stacks.
- **WHEN:** When designing, simulating, or depositing multilayer dielectric coatings for ultrafast high-power laser systems where interface-free rugate filters show higher thresholds.
- **WHY:** Even at pristine discrete coating interfaces without defects, ultrafast laser-interface interaction drives free-carrier generation, electron diffusion, charge separation, local electric-field buildup, and the Franz-Keldysh effect, collectively transforming the interface into a nanometer-thick absorbing layer that initiates flat-bottom pit ablation.
- **PROOF:** Ultrafast laser-interface interaction as a mechanism of laser-induced damage and ablation of optical multilayers (explaining flat-bottom pit formation and higher LIDTs of interface-free rugate filters) ([source](http://arxiv.org/abs/2612.31718v1))

### `OPT-054` — kdp_nanosecond_thermal_reconstruction (`PRIMARY`)
- **DON'T:** DO NOT use an MLP trained on sparse temporal FEM snapshots to predict spatial hotspot peak locations or reconstruct early-irradiation and thermal-relaxation temperature fields in KDP crystals.
- **WHEN:** When reconstructing 2D transient temperature fields during nanosecond laser irradiation of potassium dihydrogen phosphate (KDP) crystals from temporally sparse data.
- **WHY:** Hotspot reconstruction accuracy across interpolation methods is stage-dependent: while MLP671 improves local peak-temperature accuracy (~5.01% relative error) during late irradiation and early post-irradiation, PCHIP outperforms it during early/intermediate irradiation and thermal relaxation, and Linear/PCHIP yield more accurate peak spatial coordinates across most test times.
- **PROOF:** Spatiotemporal Reconstruction of Transient Temperature Fields during Nanosecond Laser-Induced Damage in KDP Crystals Using Sparse Temporal Data (FEM benchmark comparing MLP671, PCHIP, and Linear interpolation) ([source](http://arxiv.org/abs/2612.31616v1))

### `OPT-055` — large_aperture_layercam_underactivation (`PRIMARY`)
- **DON'T:** DO NOT deploy standard LayerCAM weakly supervised segmentation without multi-scale nonlinear gradient fusion for online laser-damage segmentation on large-aperture optics.
- **WHEN:** When segmenting multi-size laser-induced damage sites online using image-level labels under uneven illumination and stray light interference in high-power laser facilities.
- **WHY:** Under complicated damage morphology, uneven illumination, and stray light interference, standard LayerCAM produces scattered and partially under-activated class activation maps across differently sized damage sites, degrading online segmentation completeness unless multi-scale continuous gradient fusion is used.
- **PROOF:** CG-fusion CAM: Online segmentation of laser-induced damage on large-aperture optics (dataset evaluation showing LayerCAM produces scattered and under-activated regions vs CG-fusion CAM) ([source](http://arxiv.org/abs/2307.09161v1))

### `OPT-056` — ultrathin_target_bulk_dtf_trap (`PRIMARY`)
- **DON'T:** NEVER budget laser temporal contrast or prepulse fluence for free-standing ultrathin ion-acceleration targets using bulk material damage threshold fluences (DTFs).
- **WHEN:** When setting laser contrast requirements for free-standing ultrathin foils irradiated in vacuum by 800-nm laser pulses spanning 50 fs to 200 ps.
- **WHY:** Single-shot vacuum LIDT measurements demonstrate that free-standing ultrathin foils exhibit significantly lower damage threshold fluences than the corresponding bulk materials, so budgeting contrast from bulk DTFs permits prepulses or pedestals to damage the foil prematurely.
- **PROOF:** Laser-induced damage thresholds of ultrathin targets and their constrain on laser contrast in laser-driven ion acceleration experiments (single-shot 800-nm vacuum DTF measurements across 50 fs-200 ps) ([source](http://arxiv.org/abs/2012.02574v1))

### `OPT-057` — ultrathin_target_conductor_contrast (`PRIMARY`)
- **DON'T:** NEVER apply laser-contrast or prepulse budgets validated on wide-bandgap dielectric ultrathin foils (such as SiN or formvar) to conductive or semiconductive ultrathin targets.
- **WHEN:** When switching target foil materials in vacuum laser-driven ion acceleration experiments using 800-nm pulses from 50 fs to 200 ps.
- **WHY:** Across 50 fs to 200 ps pulse durations, wide-bandgap dielectric ultrathin foils (SiN, formvar) possess single-shot damage threshold fluences 1 to 3 orders of magnitude higher than semiconductive and conductive foils, so dielectric-safe prepulse fluences exceed conductive-target damage limits.
- **PROOF:** Laser-induced damage thresholds of ultrathin targets and their constrain on laser contrast in laser-driven ion acceleration experiments (1-3 orders of magnitude higher DTFs for SiN and formvar than conductive/semiconductive foils) ([source](http://arxiv.org/abs/2012.02574v1))

### `OPT-061` — inband_sweep_harmonic_foldover (`PRIMARY`)
- **DON'T:** DO NOT assume an input frequency sweep strictly below Nyquist is immune to aliasing if downstream gain, quantization, or data-format stages can distort.
- **WHEN:** When transmitting or digitizing a linear sweep below fs/2 (such as 30-3400 Hz at 8 kHz) through an active channel or converter with finite headroom.
- **WHY:** Excessive drive clipping, quantization, rounding, or endianness errors introduce 2x, 3x, 5x, and higher harmonics of the sweep; once these harmonics cross fs/2, they reflect back at Nyquist with reversed sweep slope, intersecting the fundamental at sub-Nyquist fractions (e.g., 1350, 800, 560, and 440 Hz).
- **PROOF:** dsp.SE postmortem "Where are these aliasing artifacts coming from in transmitting audio?" on a SIM7600G 4G modem 30-3400 Hz chirp at 8 kHz sampling. ([source](https://dsp.stackexchange.com/questions/86675/where-are-these-aliasing-artifacts-coming-from-in-transmitting-audio-frequency))

### `OPT-064` — finite_precision_arithmetic_aliasing (`PRIMARY`)
- **DON'T:** DO NOT assume linearly summing two strictly band-limited digital signals cannot produce out-of-band harmonics and aliasing.
- **WHEN:** When adding or mixing band-limited signals in fixed-point DSP hardware or floating-point pipelines with constrained dynamic range.
- **WHY:** Finite dynamic range causes fixed-point addition to clip on overflow and floating-point arithmetic to introduce non-uniform quantization rounding discontinuities at small scales; both non-linearities generate frequencies above Nyquist that fold into baseband.
- **PROOF:** dsp.SE question "Can addition of two band limited signals create aliasing?" detailing fixed-point clipping and floating-point non-uniform rounding. ([source](https://dsp.stackexchange.com/questions/47988/can-addition-of-two-band-limited-signals-create-aliasing))

### `OPT-025` — coherent_imaging_metrology (`ENCYC`)
- **DON'T:** DO NOT illuminate paper, wood, or painted surfaces with coherent visible light expecting uniform, non-granular diffuse reflection.
- **WHEN:** Reflecting coherent visible light off common synthetic or natural surfaces whose profile fluctuations exceed the optical wavelength
- **WHY:** Surface height variations larger than the visible wavelength make common materials optically rough, randomizing the phases of scattered waves within each resolution cell and producing granular constructive/destructive interference speckle.
- **PROOF:** Optically rough surface speckle pattern in visible coherent light ([source](https://en.wikipedia.org/wiki/Speckle_%28interference%29))

### `OPT-026` — fiber_optics (`ENCYC`)
- **DON'T:** DO NOT deploy multi-mode optical fiber by default for communication links exceeding 1,050 meters (3,440 ft).
- **WHEN:** When designing fiber-optic communication links longer than 1,050 meters (3,440 ft).
- **WHY:** Multi-mode fibers have wider cores supporting many transverse propagation paths and are suited for short-distance or high-power links, whereas links beyond 1,050 meters require single-mode fibers (SMF) supporting a single mode.
- **PROOF:** Single-mode fiber transition threshold above 1,050 meters (3,440 ft) ([source](https://en.wikipedia.org/wiki/Optical_fiber))

### `OPT-027` — fiber_optics (`ENCYC`)
- **DON'T:** DO NOT join optical fibers using electrical wire-splicing methods without precision end-face cleaving and core-to-core alignment.
- **WHEN:** When creating permanent electric-arc fusion splices, mechanical splices, or connectorized joints between optical fibers.
- **WHY:** Signal propagation is confined to aligned microscopic waveguide cores rather than bulk electrical conductors; un-cleaved end faces or misaligned cores prevent optical coupling and induce severe splice loss.
- **PROOF:** High insertion loss from poor fiber cleaving and core misalignment ([source](https://en.wikipedia.org/wiki/Optical_fiber))

### `OPT-028` — fluorescence_microscopy (`ENCYC`)
- **DON'T:** NEVER run time-lapse or single-molecule fluorescence imaging at excessive illumination intensity, long exposure durations, or high photon energy without budgeting total excitation cycles.
- **WHEN:** During time-lapse microscopy or real-time single-molecule fluorescence imaging (0.1–1 kW/cm^2).
- **WHY:** Each absorption-emission cycle carries an equal probability of singlet-to-triplet transition that cleaves covalent bonds or triggers non-specific reactions, permanently destroying the fluorophore after a fixed cumulative exposure (intensity x time x cycles).
- **PROOF:** Irreversible triplet-state photobleaching (fading) of fluorophores ([source](https://en.wikipedia.org/wiki/Photobleaching))

### `OPT-029` — fluorescence_microscopy (`ENCYC`)
- **DON'T:** NEVER perform pre-bleaching light exposure to quench sample autofluorescence after applying antibody-linked fluorescent probes.
- **WHEN:** When pre-bleaching a specimen to suppress background autofluorescence and raise signal-to-noise ratio in fluorescence microscopy.
- **WHY:** Photobleaching permanently destroys fluorophores via irreversible covalent bond modification; applying the bleaching exposure after labeling destroys the antibody-linked reporter molecules along with the autofluorescence.
- **PROOF:** Irreversible destruction of antibody-linked fluorophores by post-staining pre-bleaching ([source](https://en.wikipedia.org/wiki/Photobleaching))

### `OPT-030` — imaging_astronomy_optics (`ENCYC`)
- **DON'T:** DO NOT build multi-element cameras, binoculars, microscopes, or planetary-astronomy telescopes with uncoated air-glass surfaces when high contrast is required.
- **WHEN:** High-contrast imaging applications such as planetary astronomy using multi-element optical trains
- **WHY:** Each uncoated surface reflects a fraction of incident light, reducing transmission efficiency and injecting reflected stray light into the imaging path that lowers image contrast.
- **PROOF:** Stray-light contrast degradation and reflection efficiency loss in uncoated multi-element optics ([source](https://en.wikipedia.org/wiki/Anti-reflective_coating))

### `OPT-031` — imaging_lens_design (`ENCYC`)
- **DON'T:** DO NOT aim a multi-element zoom lens toward the Sun or an intense bright light source without a lens hood or shade.
- **WHEN:** Shooting sunward or with a very bright light source near or inside the frame using high-element-count zoom lenses
- **WHY:** Zoom lenses have many internal interfaces that multiply internal surface reflections and forward scatter from material imperfections, producing iris-diaphragm-shaped artifacts and washed-out glare.
- **PROOF:** Multi-interface iris-shaped lens flare and glare in zoom lenses ([source](https://en.wikipedia.org/wiki/Lens_flare))

### `OPT-032` — imaging_lens_design (`ENCYC`)
- **DON'T:** DO NOT validate a zoom lens for uniform frame exposure solely at mid-range or telephoto focal lengths.
- **WHEN:** Evaluating vignetting across a zoom lens's focal-length and aperture range
- **WHY:** Vignetting can occur throughout the zoom range depending on aperture and focal length while remaining visually unnoticeable until the widest end (shortest focal length), where peripheral falloff can reach up to 3 EV.
- **PROOF:** Wide-end zoom lens vignetting causing up to 3 EV peripheral exposure drop ([source](https://en.wikipedia.org/wiki/Vignetting))

### `OPT-033` — laser_cavities (`ENCYC`)
- **DON'T:** NEVER couple a laser cavity or optical oscillator to reflective downstream optics without an optical isolator (optical diode) in the path.
- **WHEN:** When downstream components can reflect light backward toward an active optical oscillator or laser cavity.
- **WHY:** Without an optical isolator permitting unidirectional transmission (such as a magneto-optic Faraday rotator device), backward-propagating reflections re-enter the laser cavity as destabilizing optical feedback.
- **PROOF:** Unwanted backward optical feedback into a laser cavity ([source](https://en.wikipedia.org/wiki/Optical_isolator))

### `OPT-034` — laser_ocular_safety (`ENCYC`)
- **DON'T:** NEVER calculate laser Maximum Permissible Exposure (MPE) using thermal injury thresholds alone across all wavelengths.
- **WHEN:** When setting exposure limits or specifying PPE under ANSI Z136, IEC 60825, or 21 CFR Part 1040 for specific photochemical-active laser wavelengths.
- **WHY:** Although thermal effects predominate in most laser accidents, specific laser wavelengths drive photochemical tissue injury mechanisms that violate purely thermal safety assumptions.
- **PROOF:** Photochemical laser radiation injury ([source](https://en.wikipedia.org/wiki/Laser_safety))

### `OPT-035` — polarization_crystal_optics (`ENCYC`)
- **DON'T:** DO NOT clamp or subject optical plastics to mechanical stress in polarization-sensitive or single-path imaging assemblies.
- **WHEN:** Transparent plastic optical elements under mechanical load, mounting strain, or residual molding stress
- **WHY:** Mechanical stress makes plastics optically anisotropic (birefringent) so their refractive index depends on transverse polarization and propagation direction, splitting an incident ray into two orthogonally polarized rays taking slightly different paths.
- **PROOF:** Stress-induced birefringence and double refraction in plastics ([source](https://en.wikipedia.org/wiki/Birefringence))

### `OPT-036` — radar_sar_imaging (`ENCYC`)
- **DON'T:** DO NOT assume speckle in conventional radar leaves the local average brightness of a region unbiased.
- **WHEN:** Evaluating local intensity or grey-level averages in conventional coherent radar imagery
- **WHY:** Coherent superposition of scattered returns across distributed resolution cells in conventional radar systematically increases the mean grey level of a local area.
- **PROOF:** Local mean grey-level elevation from conventional radar speckle ([source](https://en.wikipedia.org/wiki/Speckle_%28interference%29))

### `OPT-037` — radar_sar_imaging (`ENCYC`)
- **DON'T:** DO NOT interpret synthetic aperture radar (SAR) ocean-wave profiles directly without accounting for the underlying speckle pedestal.
- **WHEN:** Performing SAR oceanography over sea surfaces covered by gravity-capillary ripples
- **WHY:** Coherent processing of backscattered signals from elementary scatterers (gravity-capillary ripples) generates severe speckle that manifests as a pedestal image sitting beneath the sea-wave image.
- **PROOF:** SAR oceanography gravity-capillary ripple speckle pedestal image ([source](https://en.wikipedia.org/wiki/Speckle_%28interference%29))

### `OPT-038` — refractive_imaging (`ENCYC`)
- **DON'T:** DO NOT use an uncorrected single-material refractive lens for broadband multi-color imaging expecting a common focal plane and uniform magnification.
- **WHEN:** When imaging polychromatic light across dark-bright boundaries through dispersive transparent lens elements.
- **WHY:** Optical dispersion causes the refractive index of transparent lens materials to vary (typically decreasing) with increasing wavelength, shifting focal length and magnification by color and producing color or purple fringes along high-contrast edges.
- **PROOF:** Chromatic aberration (color fringing and purple fringing) ([source](https://en.wikipedia.org/wiki/Chromatic_aberration))

### `OPT-039` — refractive_imaging (`ENCYC`)
- **DON'T:** DO NOT rely on uncorrected spherical lenses or spherical curved mirrors at wide apertures expecting off-center rays and central rays to share a common focus.
- **WHEN:** When imaging through optical elements shaped with spherical surfaces where rays strike off-center.
- **WHY:** Spherical surfaces refract or reflect off-center rays more or less strongly than rays striking near the center, spreading focal distance across radial zones and degrading image quality.
- **PROOF:** Spherical aberration (paraxial vs off-center focal deviation) ([source](https://en.wikipedia.org/wiki/Spherical_aberration))

### `OPT-040` — telescopy_aberrations (`ENCYC`)
- **DON'T:** DO NOT extrapolate on-axis point-source sharpness to wide off-axis fields in telescopes or lenses with entrance-pupil magnification variation.
- **WHEN:** When imaging off-axis point sources such as stars through optical designs or imperfect lenses exhibiting comatic aberration.
- **WHY:** Variation in magnification across the entrance pupil displaces off-axis rays passing through different pupil zones, distorting point sources into comet-like tails.
- **PROOF:** Comatic aberration (comet-tail off-axis point-source distortion) ([source](https://en.wikipedia.org/wiki/Coma_%28optics%29))

### `OPT-041` — telescopy_aberrations (`ENCYC`)
- **DON'T:** DO NOT assume comatic aberration calibrated at one wavelength remains constant across a wide spectral band in refractive or diffractive optics.
- **WHEN:** When operating refractive or diffractive optical systems across a broad spectral range.
- **WHY:** In refractive and diffractive systems, coma can vary as a function of wavelength, turning pupil-magnification distortion into wavelength-dependent chromatic aberration.
- **PROOF:** Wavelength-dependent chromatic coma in wide-band refractive/diffractive systems ([source](https://en.wikipedia.org/wiki/Coma_%28optics%29))

### `OPT-042` — thin_film_coatings (`ENCYC`)
- **DON'T:** DO NOT deploy a thin-film anti-reflective (AR) coating at steep oblique angles or outside its specified UV, visible, or IR design band.
- **WHEN:** Using alternating high- and low-refractive-index thin-film AR coatings at oblique incidence or mismatched wavelengths
- **WHY:** Thin-film AR coatings depend on exact layer thicknesses to create destructive interference for reflected beams and constructive interference for transmitted beams; changing wavelength or incidence angle alters the interference phase condition, degrading reflection suppression and producing oblique color artifacts.
- **PROOF:** Oblique-angle color shift and band-limited reflection failure in multi-layer AR coatings ([source](https://en.wikipedia.org/wiki/Anti-reflective_coating))

## Tier B — Behavioral, Cognitive & Social Mechanics (4)

### `OPT-043` — imaging_lens_design (`ENCYC`)
- **DON'T:** DO NOT assume an image without visible aperture-shaped ghost artifacts is unaffected by lens flare.
- **WHEN:** Evaluating optical imaging contrast and saturation in good-quality lenses without discrete bright-source ghosts
- **WHY:** Widely distributed secondary flare acts as veiling glare that adds light to dark regions and adds white to saturated regions, degrading image contrast and color saturation even when discrete flare shapes are invisible.
- **PROOF:** Widely distributed veiling glare reducing contrast and color saturation ([source](https://en.wikipedia.org/wiki/Lens_flare))

### `OPT-044` — imaging_lens_design (`ENCYC`)
- **DON'T:** DO NOT photograph projected images or videos off a projection screen expecting uniform center-to-edge brightness and saturation.
- **WHEN:** Capturing photographs or video of an image projected onto a projection screen
- **WHY:** Off-screen projection geometry produces a central hotspot with progressive reduction in brightness and saturation toward the frame periphery, mimicking lens vignetting.
- **PROOF:** Projection-screen "hotspot" peripheral brightness and saturation falloff ([source](https://en.wikipedia.org/wiki/Vignetting))

### `OPT-045` — laser_beam_metrology (`ENCYC`)
- **DON'T:** DO NOT report a single unoriented scalar beam divergence for an elliptical laser or RF beam.
- **WHEN:** Characterizing far-field angular spread of an elliptical-cross-section optical or RF beam
- **WHY:** Because an elliptical cross section expands differently along its major and minor axes, beam divergence is undefined unless its axis orientation is explicitly specified.
- **PROOF:** Major- vs. minor-axis divergence ambiguity in elliptical-cross-section beams ([source](https://en.wikipedia.org/wiki/Beam_divergence))

### `OPT-046` — photodermatology (`ENCYC`)
- **DON'T:** DO NOT misdiagnose acute light-triggered, sunburn-like skin irritation as an immune-mediated allergic reaction without checking for systemic photoactive drugs or topical plant/chemical contact.
- **WHEN:** When a human or veterinary patient presents with exaggerated sunburn-like skin lesions restricted to light-exposed areas.
- **WHY:** Phototoxicity is chemically induced by light-activated molecular changes and does not involve the immune system; framing it as an immune allergy overlooks the causative photoactive drug (e.g., tetracyclines, fluoroquinolones) or plant exposure.
- **PROOF:** Non-immune mechanism of phototoxicity vs immune photosensitivity ([source](https://en.wikipedia.org/wiki/Phototoxicity))
