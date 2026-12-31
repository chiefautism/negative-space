# Optics, Lasers & Photonics (`134` constraints)

> Invisible IR retinal burns, back-reflection diode kill, fiber fuse & thermal lensing  
> Pillar: [Engineering, Hardware & Physical World](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (62)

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

### `OPT-082` — clinical_ipl_laser_liability (`PRIMARY`)
- **DON'T:** NEVER plead or litigate injuries from Intense Pulsed Light (IPL) laser treatments—even when framed solely as negligent employee training or supervision—as ordinary negligence exempt from statutory medical expert-report deadlines.
- **WHEN:** Litigating or defending cosmetic IPL or medical laser thermal-burn claims under health-care liability statutes requiring early expert reports.
- **WHY:** Claims alleging negligent training or supervision of clinic employees operating Intense Pulsed Light (IPL) lasers constitute health care liability claims rather than ordinary negligence, so omitting the mandatory 120-day expert report triggers compulsory dismissal.
- **PROOF:** Padmaneel B. Kanase, M.D., d/b/a America Laser Centers and Laser Physicians, PA v. Shelley Dodson, No. 07-08-0472-CV (Tex. App. Amarillo Oct. 26, 2009) (reversing denial of dismissal where IPL burns caused severe permanent arm damage and plaintiff omitted 120-day expert report under Tex. Civ. Prac. & Rem. Code § 74.351(a)). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-083` — eyewear_mechanical_retention (`PRIMARY`)
- **DON'T:** NEVER issue protective eyewear with standard temple bows instead of a cranial head strap for operators performing vigorous impact or dynamic-motion work.
- **WHEN:** Equipping operators with protective eyewear during sledging, hammering, high-vibration, or rapid head-motion tasks where frame slippage can occur mid-stroke.
- **WHY:** Temple-bow frames lack positive retention around the head and can dislodge at the exact instant of tool impact, leaving the eyeball completely exposed to high-velocity fragments and forcing enucleation.
- **PROOF:** Newell v. Detroit, Toledo & Ironton Railroad (Mich. Sup. Ct. Oct. 27, 1925) (goggles with usual bows fell off boiler maker's face while swinging a sledge onto an over-tempered flatter, allowing a steel splinter to strike and destroy his eye). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-084` — eyewear_duty_of_adequacy (`PRIMARY`)
- **DON'T:** DO NOT assume an organization avoids liability for unsuitable protective eyewear merely because common law might not have required issuing goggles originally.
- **WHEN:** Supplying protective eyewear to workers under a printed mandatory-wear policy, especially after an operator complains the frames are unsuitable for the task.
- **WHY:** Once an employer voluntarily furnishes protective eyewear and mandates its use by rule, the legal inquiry shifts from whether goggles were required at all to whether the supplied eyewear reasonably serves its protective purpose for that work.
- **PROOF:** Newell v. Detroit, Toledo & Ironton Railroad (Mich. Sup. Ct. Oct. 27, 1925) (holding that because the railroad furnished bow-style goggles and mandated use by printed rule, a jury must decide whether they reasonably served their intended purpose). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-085` — eyewear_anti_fog_ergonomics (`PRIMARY`)
- **DON'T:** NEVER supply enclosed protective goggles known to fog over during active use without anti-fog mitigation or explicit warning to inexperienced users.
- **WHEN:** Issuing enclosed eye-protection goggles to novices or active participants in physically demanding or humid environments where lens condensation develops.
- **WHY:** Condensation on unmitigated lenses rapidly occludes visual transmission, creating a predictable behavioral failure mode in which the wearer removes the goggles mid-hazard to see and suffers direct ocular projectile trauma.
- **PROOF:** Leonard Ex Rel. Meyer v. Behrens, 601 N.W.2d 76 (Iowa 1999) (first-time 15-year-old paintball player removed fogged goggles supplied by host and was struck in the eye by a propelled capsule). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-086` — recreational_eyewear_liability (`PRIMARY`)
- **DON'T:** DO NOT rely on an ordinary-negligence theory when seeking tort recovery for failure to warn about fog-prone protective goggles in a contact sport.
- **WHEN:** Litigating eye-injury claims arising from recreational projectile or contact games where a co-participant supplied defective or fogging goggles.
- **WHY:** The contact-sports exception displaces ordinary negligence with a recklessness threshold, so evidence that a supplier knew goggles tended to fog without proving reckless disregard results in a directed verdict against the injured plaintiff.
- **PROOF:** Leonard Ex Rel. Meyer v. Behrens, 601 N.W.2d 76 (Iowa 1999) (affirming directed verdict dismissing ordinary negligence and failure-to-warn claims over fogging paintball goggles under the contact-sports recklessness standard). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-087` — splash_goggle_sealing (`PRIMARY`)
- **DON'T:** NEVER substitute open-perimeter wraparound safety glasses when a hazard protocol, product label, or MSDS specifies splash-proof goggles or a face shield.
- **WHEN:** Working with reactive fluids or pressurized drain/process openings capable of upward blowback or splash toward the face and orbital perimeter.
- **WHY:** Wraparound safety glasses leave unsealed gaps along the brow, cheeks, and temples, permitting upward-erupting or splashing chemicals to bypass the lens barrier and cause permanent ocular burns.
- **PROOF:** Cecere v. Zep Manufacturing Co. (N.Y. App. Div. Apr. 23, 2014) (worker wearing wraparound safety glasses suffered chemical burns and permanent damage to one eye when Zep Sewer-Aid EA blew back out of a floor drain). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-088` — ppe_noncompliance_causation (`PRIMARY`)
- **DON'T:** DO NOT move for summary judgment assuming a user's substitution of wraparound safety glasses for MSDS-specified splash-proof goggles is automatically sole proximate cause.
- **WHEN:** Defending strict products liability and defective-design claims where the injured user wore partial eye protection that deviated from label and MSDS eyewear instructions.
- **WHY:** Wearing non-compliant eye protection (wraparound glasses rather than sealed goggles or a face shield) does not establish sole proximate cause as a matter of law when design-defect and warning issues remain triable.
- **PROOF:** Cecere v. Zep Manufacturing Co. (N.Y. App. Div. Apr. 23, 2014) (modifying order to deny summary judgment on negligence and strict products liability despite plaintiff wearing wraparound glasses instead of label-specified splash-proof goggles or face shield). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-089` — optical_lens_maintenance (`PRIMARY`)
- **DON'T:** NEVER leave scratched, optically degraded protective glasses in shared tool kits while restricting mandatory-eyewear policies solely to power tools.
- **WHEN:** Managing shared optical PPE inventories in construction, shop, or lab environments involving both powered machinery and manual impact fastening.
- **WHY:** Surface scratches impair visual acuity and deter operators from donning available eyewear, while narrow PPE rules that omit manual hammering leave workers exposed to high-speed ricochet eye injuries.
- **PROOF:** Maldonado v. State (N.Y. App. Div. Nov. 5, 1998) (inmate hammering a 16-penny nail into 2x4 lumber declined available goggles because they were scratched, under a power-tool-only PPE rule, and lost vision from nail ricochet). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-090` — eyewear_defect_notice (`PRIMARY`)
- **DON'T:** DO NOT expect an ocular-injury claim based on scratched facility goggles to survive appeal without proof the user inspected them or notified supervisors.
- **WHEN:** Litigating negligent-equipment claims against a facility where protective eyewear was available on site but allegedly unusable due to lens scratching.
- **WHY:** Where protective eyewear is accessible and the task falls outside mandatory goggle rules, failing to inspect the lenses, request replacements, or alert supervisors to scratches defeats facility liability on appeal.
- **PROOF:** Maldonado v. State (N.Y. App. Div. Nov. 5, 1998) (reversing $12,000 Court of Claims award because claimant never examined the goggles on the day of injury, requested usable eyewear, or notified supervisors of scratches). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-091` — eyewear_mandate_enforcement (`PRIMARY`)
- **DON'T:** NEVER rely solely on posted bulletin-board goggle mandates to establish a statutory willful-refusal defense against workplace eye-injury compensation.
- **WHEN:** Asserting statutory forfeiture defenses (such as willful failure or refusal to use a safety appliance) where the employer bears the burden of proof.
- **WHY:** Printed shop circulars mandating goggles for chipping, grinding, sledging, or electric welding only prove notice of a rule—and routine shop-floor disregard undercuts proof of the worker's intentional, willful refusal required to bar compensation.
- **PROOF:** Nashville, C. & St. L. Ry. Co. v. Wright (Tenn. Sup. Ct. Dec. 15, 1922) (affirming award after flatter sliver pierced eyeball despite shop circular mandating goggles and noting shopmen paid little attention to repeated goggle instructions). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-092` — eyewear_procurement_assurance (`PRIMARY`)
- **DON'T:** NEVER invoke assumption of risk to bar an eye-injury claim after a supervisor has promised to procure requested protective goggles for the worker.
- **WHEN:** Evaluating Federal Liability Act or workplace assumption-of-risk defenses where a worker reported missing eye PPE and kept working pending delivery.
- **WHY:** Under the Seaboard v. Horton rule, once an employee objects to missing protective goggles and obtains a supervisor's assurance that they will be supplied, assumption of risk is suspended and the eye-injury claim reaches the jury.
- **PROOF:** Etheridge v. Atlantic Coast Line Railroad (N.C. Sup. Ct. Jan. 22, 1936) (worker asked foreman for goggles two weeks before rust/steel particle struck his eye and received foreman's assurance he would get them as soon as possible). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-093` — eyewear_custom_standard (`PRIMARY`)
- **DON'T:** DO NOT assume omitting unbreakable goggles or safety glasses establishes common-law negligence per se without proving trade custom or inherent ocular danger.
- **WHEN:** Litigating common-law employer negligence for omitted unbreakable eyewear during manual non-machining work such as adzing wooden cross-ties.
- **WHY:** Under the Schaum ordinary-care standard, failure to furnish goggles is only negligent if prudent employers in similar work customarily provide them or the task is so inherently dangerous that eye injury must be reasonably anticipated without them.
- **PROOF:** Johnson v. Wichita Valley Ry. Co. (Tex. Civ. App. Jan. 25, 1937) (affirming peremptory instruction for employer where 30-year section foreman lost eye to a wood chip while leveling a cross-tie with an adz without unbreakable goggles). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-094` — laser_diagnostic_pressure_hazard (`PRIMARY`)
- **DON'T:** NEVER adjust a pressure valve manually on an optical light-pipe diagnostic coupled to a pressurized CO2 gas cell while the assembly remains pressurized in a laser target bay.
- **WHEN:** Operating or servicing a High Yield Neutron Temporal Diagnostic light pipe linking a pressurized carbon dioxide cell to a streak camera and fast PMT in a laser target bay.
- **WHY:** Stored gas pressure inside a sealed optical light-pipe column can trigger an explosive rupture during live valve manipulation, turning mechanical fittings into high-energy projectiles in the immediate work zone.
- **PROOF:** United States District Court for the Western District of New York, Roberts v. Los Alamos National Security, LLC (2013): on Aug 6, 2008 at UR's OMEGA Laser Facility, adjusting a pressure valve on the pressurized CO2 light-pipe diagnostic caused an explosion that rendered the technician a quadriplegic. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-095` — optical_diagnostic_catwalk_mounting (`PRIMARY`)
- **DON'T:** DO NOT anchor support brackets for pressurized laser-diagnostic light pipes directly to raised personnel catwalks without blast containment or mechanical retention shielding.
- **WHEN:** Routing a ~2-inch polished steel optical light pipe from a raised personnel platform down through a laser target-bay floor to streak cameras and photomultiplier tubes.
- **WHY:** When a pressurized diagnostic light pipe fails explosively, rigid mounting brackets bolted to the occupied catwalk transfer blast impulse directly into head- and neck-level structural projectiles aimed at operators.
- **PROOF:** Roberts v. Los Alamos National Security, LLC (W.D.N.Y. 2013): the 2-inch polished steel OMEGA light pipe hung from a support bracket on a raised target-bay catwalk through the floor; when the pipe exploded, the support bracket struck the worker's head and neck. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-096` — shared_laser_facility_liability (`PRIMARY`)
- **DON'T:** NEVER assume external Principal Investigators' institutions at a shared laser facility are insulated from personal-injury tort claims merely because host staff under a Shot Director execute the laser shots.
- **WHEN:** Hosting multi-institution laser-target experiments where external laboratories propose experiments and assign Principal Investigators using facility-owned optical diagnostics.
- **WHY:** Workers' compensation exclusivity bars injured facility technicians from suing their own employer even when the Shot Director controls all shots, redirecting third-party negligence litigation onto the external PIs' institutions.
- **PROOF:** Roberts v. Los Alamos National Security, LLC (W.D.N.Y. 2013): New York Workers' Compensation Law barred the injured UR technician from suing UR despite the UR Shot Director's exclusive shot control, leading to negligence claims against external PIs' employers Los Alamos, AWE, and MIT. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-097` — aesthetic_laser_regulatory_scope (`PRIMARY`)
- **DON'T:** NEVER treat an injury claim from a hair-removal laser restricted by federal regulation to supervised medical use as an ordinary non-medical negligence tort unless the medical-claim presumption is rebutted.
- **WHEN:** Operating, insuring, or litigating claims over improper laser hair-removal procedures at vein or aesthetic clinics using lasers federally restricted to supervised medical-practice use.
- **WHY:** Federal restrictions mandating supervised medical-practice use create a legal presumption that expert medical testimony is needed to prove or refute improper laser operation, converting the dispute into a statutory health care liability claim.
- **PROOF:** Rio Grande Valley Vein Clinic, P.A. v. Yvette Guerrero, No. 12-0843 (Tex. 2014), applying Bioderm Skin Care, LLC v. Sok (Tex. 2014): Texas Supreme Court held the hair-removal laser's federal supervision restriction triggers a health care liability claim presumption. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-098` — laser_malpractice_procedural_gate (`PRIMARY`)
- **DON'T:** DO NOT rely on trial-court or intermediate appellate denials of dismissal to skip serving a statutory medical expert report in an aesthetic-laser injury suit governed by medical-liability rules.
- **WHEN:** Prosecuting or defending an improper laser hair-removal suit against a clinic or physician where the claimant has not rebutted the health care liability claim presumption.
- **WHY:** An unrebutted medical-liability presumption combined with failure to serve the mandatory expert report is fatal as a matter of law, forcing appellate reversal of lower-court denials and mandatory dismissal of the claim.
- **PROOF:** Rio Grande Valley Vein Clinic, P.A. v. Yvette Guerrero, No. 12-0843 (Tex. 2014): although the trial court denied dismissal and the Thirteenth Court of Appeals affirmed, the Texas Supreme Court reversed and remanded for dismissal because no expert report was served. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-099` — ophthalmic_laser_treatment_fraud (`PRIMARY`)
- **DON'T:** NEVER operate an ophthalmic diagnostic-testing-to-laser-treatment pipeline on elderly patients for wet age-related macular degeneration without clinically valid, auditable indications.
- **WHEN:** Running diagnostic eye exams followed by ocular laser procedures for elderly patients in a clinical ophthalmology practice billing health care payers.
- **WHY:** Systematically diagnosing patients with an incurable disease (wet age-related macular degeneration) and lasering their eyes to generate billings constitutes felony health care fraud under 18 U.S.C. § 1347, carrying multi-million-dollar loss liability and decade-long incarceration.
- **PROOF:** United States v. David Ming Pon, No. 17-11455 (11th Cir. 2020): ophthalmologist convicted on 20 counts of health care fraud under 18 U.S.C. § 1347 ($7M loss, 121-month sentence) after diagnosing hundreds of elderly patients with incurable WMD and lasering their eyes. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-100` — arc_flash_bystander_shielding (`PRIMARY`)
- **DON'T:** NEVER station non-welding shop personnel adjacent to active arc-welding operations without adequate optical shields blocking bystander lines of sight from arc flashes.
- **WHEN:** Operating arc-welding equipment inside shared workshops or industrial bays where nearby non-welding employees work within line of sight of the arc.
- **WHY:** Unshielded optical arc-welding flashes expose adjacent bystanders' eyes to intense optical radiation, creating both preventable ocular injury risk and employer/insurer workers' compensation disability liability.
- **PROOF:** Guarantee Insurance v. Industrial Accident Commission (Cal. Ct. App. 1948): blacksmith stationed near a welding worker testified no adequate shields protected his eyes from arc welding flashes, resulting in a temporary total disability award and appellate litigation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-101` — optical_injury_causation_proof (`PRIMARY`)
- **DON'T:** DO NOT rely solely on lay testimony of arc-flash exposure to sustain an optical injury disability finding when uncontradicted examining physicians attribute vision loss to age-related decline.
- **WHEN:** Adjudicating or defending an occupational arc-flash eye-injury claim where the claimant has prior glasses/ocular history and examining physicians find natural age-related vision diminution.
- **WHY:** Where medical causation of visual impairment is contested and examining specialists unanimously attribute the deficit to pre-existing or age-related decline, awards lacking contrary medical expert testimony are vulnerable to judicial annulment.
- **PROOF:** Guarantee Insurance v. Industrial Accident Commission (Cal. Ct. App. 1948): insurer sought certiorari to annul a blacksmith's arc-flash disability award because two examining physicians reported his vision defect stemmed from age (59) and natural diminution with no contrary medical expert witness. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `OPT-119` — photoelectric_sensor_plc_wiring (`PRIMARY`)
- **DON'T:** DO NOT wire a PNP photoelectric sensor's positive output signal to a sourcing PLC input card, or an NPN sensor's negative output to a sinking PLC input card.
- **WHEN:** Integrating Through-Beam, Retroreflective, or Diffused industrial photoelectric sensors into a PLC input card on an automated line.
- **WHY:** PNP sensors source a positive signal requiring a sinking PLC input card and NPN sensors sink a negative signal requiring a sourcing card; wiring mismatched polarity prevents current flow from registering object detection on the PLC input.
- **PROOF:** RealPars ('Photoelectric Sensor Explained, 3 Types and How They Work') states that a PNP positive-output sensor wire must connect to a sinking PLC input card, whereas an NPN negative-output sensor wire must connect to a sourcing PLC input card. ([source](https://www.youtube.com/watch?v=l1rjErRvbgw))

### `OPT-120` — retroreflective_sensor_specular_alignment (`PRIMARY`)
- **DON'T:** DO NOT align a retroreflective photoelectric sensor perpendicular to shiny or specular objects without angling both the sensor and the reflector.
- **WHEN:** Detecting glossy, metallic, or reflective objects on a conveyor or production line with a retroreflective sensor and opposite reflector.
- **WHY:** Because the retroreflective beam is less focused than a through-beam and keeps the output active whenever light returns, a perpendicular shiny object reflects the beam straight back into the receiver and triggers a false unblocked output.
- **PROOF:** RealPars ('Photoelectric Sensor Explained, 3 Types and How They Work') warns that shiny objects can turn on a retroreflective sensor's output instead of the reflector and recommends adjusting the angle of the sensor and reflector relative to the object. ([source](https://www.youtube.com/watch?v=l1rjErRvbgw))

### `OPT-121` — diffused_photoelectric_sensor_selection (`PRIMARY`)
- **DON'T:** DO NOT deploy a diffused photoelectric sensor for long-range detection or targets with dark, absorptive, small, or irregular surfaces.
- **WHEN:** Specifying non-contact optical detection across varying target colors, small geometries, or longer industrial sensing distances.
- **WHY:** Diffused sensors rely entirely on light bouncing off the workpiece itself back to the co-located receiver; low surface reflectance from dark colors, small cross-sections, or angled shapes starves the receiver of signal and causes missed detections.
- **PROOF:** RealPars ('Photoelectric Sensor Explained, 3 Types and How They Work') notes that diffused sensors have the shortest detection range of the three sensor types because an object's shape, size, and color may fail to reflect enough light back to the receiver. ([source](https://www.youtube.com/watch?v=l1rjErRvbgw))

### `OPT-122` — retroreflective_vs_through_beam_range (`PRIMARY`)
- **DON'T:** DO NOT specify a retroreflective photoelectric sensor at through-beam span distances expecting equivalent optical reach and beam focus.
- **WHEN:** Designing wide-span optical gates (such as automatic doors or wide material-handling lanes) near the maximum rated sensing distance.
- **WHY:** Retroreflective light must travel twice the gap (emitter to reflector and back to receiver) with a less focused beam than a one-way through-beam emitter-receiver pair, cutting effective optical margin and causing dropouts across wide spans.
- **PROOF:** RealPars ('Photoelectric Sensor Explained, 3 Types and How They Work') explains that through-beam sensors achieve longer detection ranges and a more focused beam than retroreflective sensors because light travels one-way rather than round-trip to a reflector. ([source](https://www.youtube.com/watch?v=l1rjErRvbgw))

### `OPT-124` — corneal_refractive_emr_diopter_limit (`PRIMARY`)
- **DON'T:** DO NOT assume electromechanical corneal reshaping (EMR) can replace LASIK for refractive prescriptions exceeding roughly -3 to +3 diopters.
- **WHEN:** Evaluating candidates with moderate-to-high myopia, hyperopia, or unknown corneal astigmatism severity for non-laser corneal reshaping versus LASIK.
- **WHY:** Current EMR prototypes loosen corneal collagen electrically and mold it with a custom contact disc only up to roughly +/-3 diopters with unproven astigmatism correction capacity, leaving higher-prescription patients outside its optical correction envelope.
- **PROOF:** Dr. EyeGuy ('New Eye Surgery With No Lasers!') reports that EMR currently shows correction potential only up to about 3 diopters (-3 to +3), whereas LASIK can correct substantially higher prescriptions depending on corneal thickness. ([source](https://www.youtube.com/watch?v=2znfr8gEPMY))

### `OPT-125` — experimental_corneal_emr_clinical_readiness (`PRIMARY`)
- **DON'T:** DO NOT treat electromechanical corneal reshaping (EMR) as a clinically proven human procedure before human clinical trials establish safety and stability.
- **WHEN:** Assessing or recommending emerging non-laser corneal reshaping technology reported from preclinical laboratory studies as a current LASIK alternative.
- **WHY:** Collagen loosening via low-level electrical current and disc molding has only shown stability in rabbit eyes in lab tests; without human trials, long-term corneal transparency, biomechanical regression, and complication rates in human eyes remain unverified.
- **PROOF:** Dr. EyeGuy ('New Eye Surgery With No Lasers!') explicitly notes that EMR stability has only been demonstrated in laboratory settings on rabbit eyes and that no human trials have been conducted yet. ([source](https://www.youtube.com/watch?v=2znfr8gEPMY))

### `OPT-127` — reflex_optic_threadlocker_retention (`PRIMARY`)
- **DON'T:** DO NOT mount a red dot reflex optic onto a firearm slide or rail without applying threadlocker (Loctite) to the mounting screws.
- **WHEN:** Installing miniature pistol red dots or rifle reflex sights subject to live-fire slide reciprocation and recoil impulse.
- **WHY:** High-acceleration recoil cycles rapidly back out unretained mounting screws, causing zero shift followed by complete mechanical detachment where the entire optical housing pops off the firearm during firing.
- **PROOF:** TriggerSmart ('How To Aim A Pistol Using Iron Sights Or A Red Dot... And Why You Miss') recounts seeing optics pop completely off at the range multiple times—including on his own firearm—when shooters failed to use Loctite. ([source](https://www.youtube.com/watch?v=neUQXRJa7F4))

### `OPT-128` — reflex_emitter_astigmatism_bloom (`PRIMARY`)
- **DON'T:** DO NOT select a red-wavelength reflex dot optic for a shooter with astigmatism without first checking whether a green-wavelength dot renders crisper.
- **WHEN:** Choosing or zeroing a reflex sight for an operator with corneal astigmatism, particularly under bright daylight shooting conditions.
- **WHY:** An astigmatic cornea focuses wavelengths unevenly across meridians, causing red LED emitters to bloom into a smeared starfish reticle that obscures small aiming points and slows daylight target acquisition compared to green emitters.
- **PROOF:** TriggerSmart ('How To Aim A Pistol Using Iron Sights Or A Red Dot... And Why You Miss') shares from personal astigmatism experience that a red dot appears as a blurry starfish while a green dot is often much crisper, especially in daylight. ([source](https://www.youtube.com/watch?v=neUQXRJa7F4))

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

## Tier A — Empirical Failure Modes & Postmortems (65)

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

### `OPT-070` — fiber_amplifier_ase_suppression (`PRIMARY`)
- **DON'T:** DO NOT feed a sub-picojoule (0.33 pJ) picosecond gain-switched diode seed directly into cladding-pumped large-mode-area or rod-type Yb fiber stages without prior core-pumped single-clad preamplification.
- **WHEN:** When amplifying 11-ps pulses at 1063 nm from a 40-MHz gain-switched laser diode delivering only 13 uW (0.33 pJ per pulse) of fiber-coupled average seed power.
- **WHY:** At 0.33 pJ seed pulse energy, inadequate signal extraction lets undesired amplified spontaneous emission (ASE) build up across high-gain stages while nonlinear and dispersive effects cause temporal and spectral broadening; multi-stage core-pumped single-clad Yb-doped preamplification is needed first to suppress ASE before 72 dB total amplification.
- **PROOF:** Gain-switched laser diode seeded Yb-doped fiber amplifier delivering 11-ps pulses at repetition rates up to 40-MHz (arXiv:1412.3737v1): a 1063-nm, 40-MHz seed at 13 uW (0.33 pJ/pulse) required a multi-stage core-pumped single-clad Yb preamplifier to keep ASE low and minimize temporal/spectral broadening before cladding-pumped LMA and rod-type stages reached 5.7 uJ and >0.6 MW. ([source](http://arxiv.org/abs/1412.3737v1))

### `OPT-071` — fiber_mopa_pulse_picking (`PRIMARY`)
- **DON'T:** DO NOT insert the repetition-rate pulse-picker before the core-pumped preamplifier when seeding a high-energy Yb-fiber MOPA with a 13-uW, 40-MHz gain-switched laser diode.
- **WHEN:** When stepping repetition rate down from 40 MHz to 1 MHz to scale 11-ps, 1063-nm diode seed pulses up to 5.7 uJ (>0.6 MW peak power) in cladding-pumped LMA and rod-type fibers.
- **WHY:** Cutting repetition rate from 40 MHz to 1 MHz reduces the already tiny 13 uW average seed power by 40x before amplification, starving the preamplifier and letting ASE dominate; preamplifying the full 40-MHz train in core-pumped single-clad Yb stages first preserves SNR before picking down to 1 MHz for high-energy LMA/rod amplification.
- **PROOF:** Gain-switched laser diode seeded Yb-doped fiber amplifier delivering 11-ps pulses at repetition rates up to 40-MHz (arXiv:1412.3737v1): the fiber-coupled pulse-picker reducing 40 MHz to 1 MHz had to be placed after the multi-stage core-pumped single-clad Yb preamplifier and before the cladding-pumped Yb-LMA and rod-type final stages. ([source](http://arxiv.org/abs/1412.3737v1))

### `OPT-072` — soliton_fiber_polarization (`PRIMARY`)
- **DON'T:** DO NOT model standard single-mode fiber (SMF) soliton cavities as strictly scalar or assume dark-dark and dark-bright vector solitons are readily realized experimentally.
- **WHEN:** When analyzing or designing vector soliton states in single-mode fibers or passively mode-locked erbium-doped fiber lasers across anomalous and normal dispersion regimes.
- **WHY:** In reality, an SMF always supports two orthogonal polarization modes coupled by fiber birefringence, breaking purely scalar soliton assumptions; furthermore, while birefringent SMF theory predicts bright-bright, dark-dark, and dark-bright vector solitons, dark-dark and dark-bright types lack clear experimental confirmation in practice.
- **PROOF:** Vector Soliton Fiber Lasers (arXiv:1111.4502v1): notes that real SMFs always support two orthogonal polarization modes with birefringence, and that unlike bright-bright vector solitons, theoretically predicted dark-dark and dark-bright vector solitons lack clear experimental evidence. ([source](http://arxiv.org/abs/1111.4502v1))

### `OPT-073` — diode_laser_spectroscopy (`PRIMARY`)
- **DON'T:** NEVER extrapolate sub-5 us free-running linewidth measurements (<2 MHz) of a 778-780 nm DFB laser diode to continuous-wave atomic spectroscopy without active frequency stabilization.
- **WHEN:** When using an 80-mW single-mode CW distributed feedback (DFB) diode laser at 778-780 nm for near-natural-linewidth 85Rb/87Rb D2 saturation or 5S-5D two-photon spectroscopy.
- **WHY:** While the DFB diode linewidth drops below 2 MHz over timescales shorter than 5 us, longer-timescale frequency fluctuations double its free-running linewidth to 4 MHz without active stabilization, degrading resolution unless actively servo-locked to Doppler-free rubidium transitions.
- **PROOF:** Rubidium Spectroscopy at 778-780 nm with a Distributed Feedback Laser Diode (arXiv:physics/0410256v1): Doppler-free two-photon spectroscopy measured an unstabilized DFB linewidth of 4 MHz overall compared to <2 MHz on timescales below 5 us, requiring active locking to Doppler-free transitions to achieve better than 7 parts in 10^9 relative accuracy. ([source](http://arxiv.org/abs/physics/0410256v1))

### `OPT-074` — nonlinear_waveguide_lattices (`PRIMARY`)
- **DON'T:** DO NOT attempt to excite localized discrete breather modes in nonlinear Schrödinger lattices with nonlinear hopping below the dimension- and frequency-dependent critical power bound.
- **WHEN:** When operating discrete nonlinear Schrödinger (DNLS) lattices with nonlinear hopping, including supercritical power-nonlinearity regimes.
- **WHY:** Variational and fixed-point analysis—coupled in supercritical nonlinearity regimes with the optimal constant of the discrete interpolation inequality—establishes a strict lower power threshold dependent on dimension, lattice parameters, and breather frequency below which breather solutions mathematically cannot exist.
- **PROOF:** Breathers for the Discrete Nonlinear Schrödinger equation with nonlinear hopping (arXiv:1104.1656v2): proves non-existence of discrete breather solutions below prescribed lower power bounds governed by dimension, lattice parameters, breather frequency, and the optimal discrete interpolation inequality constant in supercritical regimes. ([source](http://arxiv.org/abs/1104.1656v2))

### `OPT-075` — ultrafast_fiber_mode_locking (`PRIMARY`)
- **DON'T:** DO NOT deploy a conventional non-polarization-maintaining (non-PM) nonlinear polarization evolution (NPE) fiber oscillator when long-term mode-locking stability and low noise are required.
- **WHEN:** When building an erbium-doped ultrafast soliton fiber oscillator (~409 fs, ~33.3 MHz) that must pass short- and long-time stability and low-noise benchmarks.
- **WHY:** Conventional non-PM NPE cavities exhibit inferior short- and long-term stability and worse noise performance than a half-PM architecture using a reflective nonlinear multimodal interference saturable absorber (linearly polarized PM feed into 15 cm of graded-index MMF reflected via an SMF-pigtailed mirror).
- **PROOF:** Robust mode-locking in a hybrid ultrafast laser based on nonlinear multimodal interference (arXiv:2211.10600v1): demonstrates superior noise performance and short-/long-time stability of a 409-fs, 33.3-MHz half-PM NL-MMI oscillator (1.5% modulation depth, 0.6 W saturation peak power) over a conventional non-PM NPE fiber laser. ([source](http://arxiv.org/abs/2211.10600v1))

### `OPT-076` — mid_ir_frequency_combs (`PRIMARY`)
- **DON'T:** DO NOT use optically pumped supercontinuum or difference-frequency-generation (DFG) schemes for 3-5 um mid-infrared frequency combs when monolithic chip-scale miniaturization and sub-watt battery power are required.
- **WHEN:** When designing compact, monolithic, battery-powered 3-5 um mid-wave infrared dual-comb spectroscopy sources for chip-based real-time sensing.
- **WHY:** Supercontinuum and DFG MIR combs depend on external optical pumping setups that block unprecedented source miniaturization, monolithic integration, and fraction-of-a-watt electrical power consumption, whereas electrically pumped quantum well diode laser (QWDL) combs run directly from batteries.
- **PROOF:** Battery-operated mid-infrared diode laser frequency combs (arXiv:2112.03964v2): contrasts optical-pumping SC/DFG MIR comb architectures against electrically pumped monolithic QWDL combs delivering ~1 THz span at 3.04 um (10 GHz rep rate) and battery-operated dual-comb operation at a fraction of a watt. ([source](http://arxiv.org/abs/2112.03964v2))

### `OPT-077` — mid_ir_frequency_combs (`PRIMARY`)
- **DON'T:** DO NOT assume high-brightness quantum cascade laser (QCL) or interband cascade laser (ICL) frequency combs deliver uniform comb spectra and narrow optical linewidths in the 3-5 um band.
- **WHEN:** When choosing an electrically pumped semiconductor frequency comb in the 3-5 um mid-infrared window for molecular absorption spectroscopy requiring uniform spectral lines and narrow linewidths.
- **WHY:** Although QCL and ICL structures achieve high-brightness MIR comb emission, they suffer from sub-optimal spectral properties compared to MIR quantum well diode laser (QWDL) frequency combs, which achieve spectral uniformity and narrow linewidths at milliwatt output powers.
- **PROOF:** Battery-operated mid-infrared diode laser frequency combs (arXiv:2112.03964v2): notes that prior high-brightness MIR OFC demonstrations in QCLs and ICLs exhibited sub-optimal spectral properties, whereas a MIR QWDL OFC at 3.04 um achieved spectral uniformity and narrow optical linewidths. ([source](http://arxiv.org/abs/2112.03964v2))

### `OPT-078` — visible_fiber_lasers (`PRIMARY`)
- **DON'T:** DO NOT size a 445-nm GaN-diode-core-pumped Dy3+-doped aluminosilicate glass fiber laser for high slope efficiency or tens-of-milliwatts 581-nm yellow output.
- **WHEN:** When generating 581-nm visible yellow laser emission by directly core-pumping Dy3+-doped aluminosilicate silicate glass fiber with a 445-nm GaN laser diode.
- **WHY:** Pump-to-signal conversion in 445-nm core-pumped Dy3+-doped aluminosilicate glass fiber yields a slope efficiency of only ~1.8% relative to injected pump power, capping proof-of-concept 581-nm output power at just 3 mW.
- **PROOF:** Diode pumped silicate fiber for visible laser emission (arXiv:2110.06515v1): core pumping a Dy3+-doped aluminosilicate glass fiber with a 445-nm GaN diode laser produced a maximum 581-nm output of 3 mW at only ~1.8% slope efficiency with respect to injected pump power. ([source](http://arxiv.org/abs/2110.06515v1))

### `OPT-079` — fiber_laser_damage_threshold (`PRIMARY`)
- **DON'T:** NEVER certify an end-capped polarization-maintaining (PM) fiber for prolonged 532-nm sub-nanosecond operation at ~24 GW/cm^2 based on the absence of instantaneous damage above 10 GW/cm^2.
- **WHEN:** When delivering sub-nanosecond, 532-nm Q-switched DPSS pulses into end-capped PM fiber patchcords for extended nonlinear conversion runs such as stimulated Raman scattering (SRS).
- **WHY:** Short-term survivability above 10 GW/cm^2 without instantaneous catastrophic failure masks cumulative optical degradation: extended sub-nanosecond 532-nm illumination at ~24 GW/cm^2 peak power density gradually degrades the end-capped PM fiber even though ~13 GW/cm^2 survives >5 hours.
- **PROOF:** Coupling Efficiency and Laser-Induced Damage Threshold Characterization of an End-Capped Optical Fiber with a Sub-Nanosecond Pulsed Laser (arXiv:2606.29383v1): no instantaneous damage occurred above 10 GW/cm^2 and 30 kHz sustained >5 h at ~13 GW/cm^2, yet prolonged 1 kHz operation at ~24 GW/cm^2 caused gradual fiber degradation. ([source](http://arxiv.org/abs/2606.29383v1))

### `OPT-080` — fiber_laser_damage_threshold (`PRIMARY`)
- **DON'T:** DO NOT assume reducing pulse repetition rate from 30 kHz to 1 kHz prevents optical degradation in end-capped 532-nm PM fibers once peak power density reaches ~24 GW/cm^2.
- **WHEN:** When trading off pulse repetition rate against higher peak intensity during prolonged sub-nanosecond 532-nm pulse delivery into end-capped PM fibers.
- **WHY:** Degradation in this sub-nanosecond 532-nm regime is driven by peak power density rather than average thermal power: dropping the repetition rate 30x from 30 kHz (stable >5 h at ~13 GW/cm^2) to 1 kHz substantially reduces duty cycle and average power, yet ~24 GW/cm^2 peak intensity still triggers gradual degradation over prolonged runs.
- **PROOF:** Coupling Efficiency and Laser-Induced Damage Threshold Characterization of an End-Capped Optical Fiber with a Sub-Nanosecond Pulsed Laser (arXiv:2606.29383v1): sustained 30 kHz operation (>5 h) succeeded at ~13 GW/cm^2, whereas prolonged 1 kHz operation suffered gradual degradation at ~24 GW/cm^2. ([source](http://arxiv.org/abs/2606.29383v1))

### `OPT-081` — quantum_fiber_phase_stabilization (`PRIMARY`)
- **DON'T:** NEVER deploy unstabilized normal optical fiber links instead of active phase-coherent fiber (PCF) for twin-field QKD or ultra-stable monochromatic photon distribution.
- **WHEN:** Distributing phase-coherent, nearly monochromatic photons across multi-kilometer fiber links (e.g., 3.3 km field-deployed or 71 km spool) for TF-QKD or networked quantum/high-speed optical experiments.
- **WHY:** Unstabilized normal fiber introduces up to 47.5 dB excess phase noise relative to white-phase-noise-limited PCF (sigma_o = 1.9e-16 to 2.6e-16 * tau^-1) and leaves unavoidable slow source-laser frequency drift (e.g., 33.8 mHz/s) uncompensated, driving a nearly 73-fold increase in TF-QKD QBER.
- **PROOF:** Frequency drift corrected ultra-stable laser through phase-coherent fiber producing a quantum channel (arXiv:2509.08419v1): reports up to 47.5 dB phase-noise suppression over normal fiber and ~73-fold TF-QKD QBER reduction, alongside correcting 33.8 mHz/s source-laser drift down to ~0.05 mHz/s. ([source](http://arxiv.org/abs/2509.08419v1))

### `OPT-102` — geometric_imaging_defocus (`PRIMARY`)
- **DON'T:** DO NOT attribute apparent lateral shifts of a background image near a close foreground occluder to diffraction or thermal refraction before ruling out defocused partial-aperture clipping.
- **WHEN:** Imaging a distant target past an out-of-focus foreground edge located between the object and a finite-aperture lens.
- **WHY:** Under defocus, rays forming the blurred image traverse distinct regions of the lens pupil; an intermediate obstacle blocks rays on only one side, asymmetrically stopping down the aperture and shifting the blur centroid laterally (away from the occluder under near-focus defocus).
- **PROOF:** Physics.SE practitioner dissection of a 5 cm fingertip occluding a grid target, showing lateral background displacement opposite the obstacle when focus is too close. ([source](https://physics.stackexchange.com/questions/111006/how-does-light-bend-around-my-finger-tip))

### `OPT-103` — ultrafast_laser_amplification (`PRIMARY`)
- **DON'T:** NEVER amplify ultrashort mode-locked or Q-switched laser pulses directly to high peak power in a bulk gain medium without prior temporal chirping and stretching.
- **WHEN:** Scaling pulsed laser intensity into the nonlinear optical regime inside solid-state or bulk optical amplifiers.
- **WHY:** Excessive instantaneous intensity triggers third-order nonlinear breakdown and catastrophic self-focusing inside the amplifier medium, collapsing the beam transversely until peak fluence destroys the gain optics unless peak power is first lowered via temporal stretching.
- **PROOF:** Catastrophic self-focusing intensity wall overcome by Gérard Mourou and Donna Strickland's 2018 Nobel-winning Chirped Pulse Amplification technique. ([source](https://physics.stackexchange.com/questions/432137/what-is-chirped-pulse-amplification-and-why-is-it-important-enough-to-warrant-a))

### `OPT-104` — incoherent_wave_superposition (`PRIMARY`)
- **DON'T:** NEVER assume a large ensemble of N mutually incoherent photons with uniformly random phases destructively cancels to zero net irradiance at a detector.
- **WHEN:** Evaluating net detected power from N >> 1 independent thermal or incoherent light emitters with uniformly distributed random phases.
- **WHY:** Although the mean field amplitude <S> vanishes, cross-terms between independent phases average to zero (<X_i X_j> = 0 for i != j) while squared terms sum to <S^2> = N, producing RMS field fluctuations of sqrt(N) and linear power scaling with N.
- **PROOF:** Random-phase interference expectation calculation showing <S> = 0 yet <S^2> = N and sigma_S = sqrt(N) for N independent photons on (0, 2*pi). ([source](https://physics.stackexchange.com/questions/69929/why-do-we-actually-see-the-sun))

### `OPT-105` — diffraction_limited_imaging (`PRIMARY`)
- **DON'T:** DO NOT apply sub-pixel dithering or frame-shift micro-scanning expecting to resolve features finer than an optical aperture's diffraction limit (1.22 * lambda / D).
- **WHEN:** Designing multi-frame super-resolution or dithering pipelines when detector pixel spacing is already finer than or comparable to the Airy disk.
- **WHY:** Dithering only overcomes spatial under-sampling when sensor pixel pitch exceeds the optical point-spread width; once sampling satisfies the optical resolution limit (1.22 * lambda / D), shifted exposures carry no unattenuated higher spatial frequencies to reconstruct.
- **PROOF:** Analysis of a 9 mm pupil at lambda = 390 nm (5.3e-5 rad, 1.2 m linear resolution at 24 km) showing dithering only recovers photoreceptor undersampling up to the diffraction limit. ([source](https://physics.stackexchange.com/questions/122785/could-legolas-actually-see-that-far))

### `OPT-106` — glare_mitigation_glazing (`PRIMARY`)
- **DON'T:** NEVER install vertical (0-degree tilt) observation glazing in maritime bridge wings or air traffic control tower cabs instead of inclining windows top-out by 10 to 25 degrees.
- **WHEN:** Designing glazed operator enclosures exposed simultaneously to low-angle horizon sunlight and interior instrument or cabin lighting.
- **WHY:** Vertical panes reflect interior lights straight back along the operator's viewing axis—causing contrast loss, competing ghost images, and glare—while bouncing low-horizon sunlight horizontally across wide external zones to blind nearby crews and vessels.
- **PROOF:** UK maritime bridge specification 1.9.1 (requiring 10° to 25° top-out inclination) and FAA ATCT cab glare-mitigation guidelines. ([source](https://physics.stackexchange.com/questions/303815/why-are-the-windows-of-bridges-of-ships-always-inclined))

### `OPT-107` — metal_optical_properties (`PRIMARY`)
- **DON'T:** NEVER use non-relativistic electronic band-structure models to predict visible interband absorption edges and reflectance colors of high-Z metals such as gold (Z = 79).
- **WHEN:** Computing d->s transition energies and visible-spectrum optical reflectivity for heavy transition and noble metals.
- **WHY:** Neglecting relativistic contraction of nuclear-penetrating s orbitals in high-Z atoms leaves the 5d->6s gap in the ultraviolet like silver's 4d->5s transition, falsely predicting broadband silvery reflection instead of the blue-band absorption (400-500 nm) that makes gold yellow.
- **PROOF:** Comparison of relativistic 5d->6s blue absorption (400-500 nm) in gold (Z = 79) versus non-relativistic UV 4d->5s absorption in silver. ([source](https://physics.stackexchange.com/questions/72368/why-are-most-metals-gray-silver))

### `OPT-108` — porous_media_scattering (`PRIMARY`)
- **DON'T:** NEVER treat diffuse reflectance or albedo measurements of porous granular media as fixed material constants across dry and fluid-saturated states.
- **WHEN:** Performing reflectometry, machine vision, or albedo calibration on granular or fibrous substrates (sand, soil, brick, concrete, cloth) exposed to moisture or fluids.
- **WHY:** Dry opacity arises from strong Fresnel reflection at air-grain interfaces (Delta n ~ 0.54 for air/sand); replacing interstitial air (n = 1.004) with water (n = 1.33) or index-matching liquid (n = 1.54) slashes refractive index mismatch, collapsing diffuse backscatter and darkening or clearing the medium.
- **PROOF:** Fresnel boundary-contrast analysis for sand (n ~ 1.54) transitioning from air-filled pores (n = 1.004) to water (n = 1.33) or index-matched liquid (n = 1.54). ([source](https://physics.stackexchange.com/questions/30366/why-do-wet-objects-become-darker))

### `OPT-109` — subwavelength_point_imaging (`PRIMARY`)
- **DON'T:** NEVER infer the physical diameter of an isolated sub-wavelength fluorescent emitter from its apparent spot size in an optical camera image.
- **WHEN:** Imaging isolated atomic or nanoscale emitters whose physical spacing or size is orders of magnitude smaller than the detected optical wavelength.
- **WHY:** Because visible wavelengths exceed atomic dimensions by thousands of times, an isolated fluorescing atom behaves strictly as a zero-size point source whose imaged spot width is governed purely by the camera's point-spread function, conflating photon detectability with spatial resolution.
- **PROOF:** Optical resolution analysis of David Nadlinger's EPSRC prize-winning single trapped strontium atom photograph in an ion trap with cm-scale electrodes. ([source](https://physics.stackexchange.com/questions/386346/how-can-we-see-an-atom-now-what-was-the-scale-of-this-equipment))

### `OPT-110` — relativistic_ray_tracing (`PRIMARY`)
- **DON'T:** NEVER hardcode the Euclidean 50% single-viewpoint surface-visibility limit in ray-tracing or light-curve inversion models for compact objects with radius R < 1.76 R_s.
- **WHEN:** Simulating observable surface fractions or emission maps of ultra-compact astrophysical bodies such as neutron stars.
- **WHY:** At R < 1.76 Schwarzschild radii, gravitational deflection bends rays emitted tangentially from the far-side antipodal point by 90 degrees toward a distant observer, making 100% of the surface visible at once—and below critical R/R_s, multiple photon paths image the same surface patch repeatedly.
- **PROOF:** General Relativistic light-bending threshold R < 1.76 Schwarzschild radii established in Pechenik et al. (1983) and Kraus (1998) for neutron stars. ([source](https://physics.stackexchange.com/questions/350805/seeing-something-from-only-one-angle-means-you-have-only-seen-what-of-its-su))

### `OPT-111` — thermal_colorimetry (`PRIMARY`)
- **DON'T:** NEVER try to generate saturated green or purple chromatic emission solely by tuning the temperature of an incandescent blackbody radiator.
- **WHEN:** Designing colored light sources or pyrometric indicators using broadband thermal emission across varying temperatures.
- **WHY:** Convolving blackbody spectra with human color-matching functions pins thermal chromaticity strictly to the Planckian locus (red -> orange -> yellow -> white -> blue), bypassing green above the locus and purple below it because broad thermal tails simultaneously stimulate all cone channels near white.
- **PROOF:** Planckian locus chromaticity mapping derived from Planck blackbody spectra convolved with CIE color-matching functions. ([source](https://physics.stackexchange.com/questions/331899/why-do-metals-only-glow-red-yellow-and-white-and-not-through-the-full-range-of))

### `OPT-112` — quantum_non_demolition_optics (`PRIMARY`)
- **DON'T:** NEVER design quantum optical measurement protocols on the assumption that detecting a photon's presence inherently requires absorbing and destroying it.
- **WHEN:** Monitoring photon occupation in high-Q optical or microwave cavities where preserving the photonic state is required.
- **WHY:** In QND Ramsey interferometry, a cavity photon imparts a measurable relative phase shift to one component of an atomic probe superposition without energy exchange, allowing projective measurement solely on the atoms while leaving the photon intact inside the cavity.
- **PROOF:** Serge Haroche's 1999 quantum non-demolition (QND) Ramsey interferometry experiment detecting cavity photons via atomic superposition phase shifts. ([source](https://physics.stackexchange.com/questions/353142/can-photons-be-detected-without-being-absorbed))

### `OPT-113` — mechano_optical_polymers (`PRIMARY`)
- **DON'T:** NEVER assume constant optical density or blame dye degradation when a pigment-doped incompressible elastomer (Poisson's ratio nu = 1/2) lightens under tensile strain.
- **WHEN:** Measuring optical absorption, transmittance, or color consistency of pigment-loaded translucent elastomers under mechanical elongation.
- **WHY:** Inelastic pigment particles maintain fixed size while separating laterally along the stretch axis, and volume conservation (nu = 1/2) thins the transverse optical path length—jointly reducing pigment absorption per unit projected area and increasing apparent lightness and translucency.
- **PROOF:** Strain-dilution and cross-sectional thinning analysis of a stretched pink rubber band containing rigid pigment particles in a nu = 1/2 matrix. ([source](https://physics.stackexchange.com/questions/544445/why-does-a-rubber-band-become-a-lighter-color-when-stretched))

### `OPT-114` — thin_fibrous_transmission (`PRIMARY`)
- **DON'T:** DO NOT interpret front-lit darkening of a soaked thin fabric or oiled paper sheet as increased optical absorption without verifying backlit transmission.
- **WHEN:** Evaluating apparent color or opacity changes in thin fibrous sheets (textiles, paper) infiltrated by water or oil over an unlit opaque backing.
- **WHY:** Replacing interfiber air with closer-index water or oil suppresses internal multiple scattering and increases straight-through light transmission; the sheet looks darker in reflection only because incident light passes into an unlit dark backing (such as skin) instead of scattering back to the viewer.
- **PROOF:** Transmission-versus-reflection dissection of water-soaked fabric and oil-stained paper plates showing higher forward transmission masked by unlit backing. ([source](https://physics.stackexchange.com/questions/408432/why-does-soaking-a-fabric-make-it-more-transparent))

### `OPT-115` — digital_imaging_aliasing (`PRIMARY`)
- **DON'T:** DO NOT capture digital camera images of active display pixel grids without mitigating spatial grid beating
- **WHEN:** When photographing or optically inspecting a regular-grid monitor, TV, or CRT screen with a pixelated camera sensor
- **WHY:** Spatial frequency beating between the regular grid of the display pixels and the regular grid of the camera sensor pixels generates macro-scale moire interference patterns across the captured image.
- **PROOF:** T. Inoue et al., "Simulation and Analysis of Overall Raster Moire Patterns on Color CRTs," Soc. Inf. Display: International Symposium, Digest of Technical Papers 33, 256 (2012); Physics.SE #417927. ([source](https://physics.stackexchange.com/questions/417927/why-do-i-see-a-saddle-in-this-picture-of-a-computer-screen))

### `OPT-116` — optical_metrology_moire (`PRIMARY`)
- **DON'T:** DO NOT attribute hyperbolic or saddle-shaped moire fringes in a screen image solely to display non-planarity
- **WHEN:** When diagnosing surface flatness from moire patterns observed in handheld or off-axis camera images of a pixel grid
- **WHY:** Perspective projection of straight grids at an angle and camera lens optical distortion both bend straight moire fringes into identical hyperbolic saddle contours; separating true surface non-planarity requires fixing the camera on a tripod and flexing the screen to verify fringe shift.
- **PROOF:** Physics.SE #417927 tripod-and-screen-flex isolation test and off-axis straight-grid hyperbolae comparison, referencing T. Inoue et al., SID Digest of Technical Papers 33, 256 (2012). ([source](https://physics.stackexchange.com/questions/417927/why-do-i-see-a-saddle-in-this-picture-of-a-computer-screen))

### `OPT-117` — particulate_scatter_illumination (`PRIMARY`)
- **DON'T:** NEVER flood-illuminate an entire room or volume when trying to visually detect faint scattering from suspended dust
- **WHEN:** When attempting direct visual observation of suspended airborne particulates in an enclosed room or chamber
- **WHY:** Although the eye adapts over time to a wide brightness range, its simultaneous instantaneous contrast ratio is limited to roughly 100:1 to 1000:1; broad illumination scatters off surrounding surfaces and raises background luminance noise, dropping the faint particle-scatter signal-to-noise ratio below perceivable contrast, whereas a narrow slit beam in darkness preserves dark-background contrast.
- **PROOF:** Physics.SE #86141 comparison between fully lit window room (dust invisible) and narrow drape-slit sunlight beam or night torch beam (dust clearly visible) bounded by 100:1 to 1000:1 simultaneous eye contrast ratio. ([source](https://physics.stackexchange.com/questions/86141/why-can-we-see-the-dust-particles-in-a-narrow-beam-of-light-and-not-in-an-all-l))

### `OPT-118` — optical_imaging_dynamic_range (`PRIMARY`)
- **DON'T:** DO NOT capture single-exposure backlit optical images where background-to-subject luminance exceeds 100:1 to 1000:1
- **WHEN:** When imaging dark foreground subjects against a bright sky or intense background illuminator with a standard camera
- **WHY:** When the brightness ratio between the illuminated background and foreground target exceeds the simultaneous dynamic range of the imaging sensor or eye (roughly 100:1 to 1000:1), the bright background washes out to saturated white while non-black foreground objects collapse into dark silhouettes.
- **PROOF:** Physics.SE #86141 backlit horse photography failure case, where non-black horses appear as pure silhouettes against a washed-out white sky when scene luminance ratio exceeds instantaneous dynamic range. ([source](https://physics.stackexchange.com/questions/86141/why-can-we-see-the-dust-particles-in-a-narrow-beam-of-light-and-not-in-an-all-l))

### `OPT-123` — photoelectric_light_on_dark_on_logic (`PRIMARY`)
- **DON'T:** DO NOT commission or swap a photoelectric sensor without verifying its light-on versus dark-on mode selector switch against the PLC logic.
- **WHEN:** Installing, replacing, or troubleshooting Through-Beam, Retroreflective, or Diffused photoelectric sensors wired into PLC counting or stop logic.
- **WHY:** Light-on mode energizes the output when unblocked and drops it when blocked, whereas dark-on mode energizes only when blocked; leaving the switch in the wrong position completely inverts the PLC input state and causes false triggers or missed stops.
- **PROOF:** RealPars ('Photoelectric Sensor Explained, 3 Types and How They Work') details how the light-on/dark-on selector switch reverses whether the sensor output turns on when light reaches the receiver or when an object blocks the beam. ([source](https://www.youtube.com/watch?v=l1rjErRvbgw))

### `OPT-126` — orthokeratology_corneal_regression (`PRIMARY`)
- **DON'T:** DO NOT skip sleeping in Ortho-K rigid gas-permeable contact lenses beyond every night or every other night while expecting molded corneal refraction to hold.
- **WHEN:** Using orthokeratology hard contact lenses overnight for temporary daytime correction of corneal curvature without surgery.
- **WHY:** Without electrical or surgical collagen modification, mechanical molding during sleep is temporary and the cornea gradually rebounds toward its native curvature, degrading optical focus if overnight molding intervals are skipped.
- **PROOF:** Dr. EyeGuy ('New Eye Surgery With No Lasers!') explains that after Ortho-K lenses are removed in the morning, the cornea slowly reverts to its original shape, requiring wear every night or every other night depending on the patient. ([source](https://www.youtube.com/watch?v=2znfr8gEPMY))

### `OPT-129` — reflex_sight_battery_redundancy (`PRIMARY`)
- **DON'T:** DO NOT run a battery-powered red dot optic as your sole sighting system without mechanical backup iron sights.
- **WHEN:** Configuring a handgun or rifle with an illuminated reflex optic for defensive, duty, or critical field reliability.
- **WHY:** Reflex emitters are completely inert without battery power; once a cell depletes or contacts fail, an optic-only setup leaves an empty glass window with no physical front/rear reference plane to establish point of aim.
- **PROOF:** TriggerSmart ('How To Aim A Pistol Using Iron Sights Or A Red Dot... And Why You Miss') warns that red dots require batteries and if the battery dies without backup sights, you are reduced to aiming with hope and good intentions. ([source](https://www.youtube.com/watch?v=neUQXRJa7F4))

### `OPT-130` — reflex_optic_zero_verification (`PRIMARY`)
- **DON'T:** DO NOT mount a red dot optic on a rifle and shoot at distance (such as 200 yards) without zeroing the optic first.
- **WHEN:** Mounting a new or remounted reflex sight onto a rifle before engaging targets at extended range or relying on 50/200 or 25/300 trajectories.
- **WHY:** An unzeroed reflex optic has an arbitrary angular offset between its optical line of sight and the barrel bore axis; over 200 yards, even minor factory mounting misalignment compounds with ballistic drop to throw impacts off target.
- **PROOF:** TriggerSmart ('How To Aim A Pistol Using Iron Sights Or A Red Dot... And Why You Miss') notes that shooters routinely slap a red dot onto a rifle and expect hits at 200 yards without zeroing, resulting in guaranteed misses. ([source](https://www.youtube.com/watch?v=neUQXRJa7F4))

### `OPT-133` — iron_sight_factory_hold_mismatch (`PRIMARY`)
- **DON'T:** DO NOT assume all iron-sighted firearms use the same hold (center hold, combat hold, or 6 o'clock hold) without checking the factory zero.
- **WHEN:** Shooting a newly acquired handgun or rifle with iron sights where aligned shots consistently group vertically above or below the bullseye.
- **WHY:** Factory sights are regulated for either bisecting the bullseye (center), covering point of impact (combat), or sitting beneath the bullseye (6 o'clock); applying the wrong sight picture shifts point of impact vertically despite clean alignment.
- **PROOF:** TriggerSmart ('How To Aim A Pistol Using Iron Sights Or A Red Dot... And Why You Miss') notes that guns are often factory-zeroed for a specific hold and if rounds are landing low, the shooter is likely using the wrong hold for that setup. ([source](https://www.youtube.com/watch?v=neUQXRJa7F4))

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

## Tier B — Behavioral, Cognitive & Social Mechanics (7)

### `OPT-131` — reflex_sight_focal_plane_discipline (`PRIMARY`)
- **DON'T:** DO NOT stare at or focus on the illuminated red dot itself instead of looking through the glass window at the target.
- **WHEN:** Acquiring and tracking targets through a reflex sight window on a handgun or rifle with both eyes open.
- **WHY:** Focusing eye accommodation on the optic lens plane instead of looking through the glass onto the target plane breaks binocular target tracking, induces tunnel vision, and slows follow-up acquisition.
- **PROOF:** TriggerSmart ('How To Aim A Pistol Using Iron Sights Or A Red Dot... And Why You Miss') identifies 'shooting with a dot instead of through the glass' as one of the primary aiming mistakes made with red dot optics. ([source](https://www.youtube.com/watch?v=neUQXRJa7F4))

### `OPT-132` — iron_sight_focal_plane_accommodation (`PRIMARY`)
- **DON'T:** DO NOT focus your eye on the target or rear sight when aiming precision iron sights beyond close point-shooting range (over 5 yards).
- **WHEN:** Aligning pistol open sights or rifle peep-and-post iron sights where equal height and equal light in the notch determine accuracy.
- **WHY:** Human ocular accommodation cannot simultaneously hold sharp focus on the rear sight, front post, and distant target; focusing on the target blurs the front sight edges and hides angular misalignment across the short sight radius.
- **PROOF:** TriggerSmart ('How To Aim A Pistol Using Iron Sights Or A Red Dot... And Why You Miss') explains that focusing on the target instead of the front sight is a top iron-sight mistake; the front sight must stay sharp while the target and rear sight blur. ([source](https://www.youtube.com/watch?v=neUQXRJa7F4))

### `OPT-134` — reflex_sight_presentation_index (`PRIMARY`)
- **DON'T:** DO NOT present a red-dot handgun with an inconsistent grip or wrist angle expecting the projected dot to appear in the optical window without dry-fire indexing.
- **WHEN:** Drawing or presenting a pistol-mounted miniature reflex optic from a holster or low-ready position under time pressure.
- **WHY:** Because miniature pistol reflex windows have a narrow field of view, minor angular wrist deviations project the collimated dot outside the glass boundary, forcing the shooter to hunt and fish for the dot instead of firing cleanly.
- **PROOF:** TriggerSmart ('How To Aim A Pistol Using Iron Sights Or A Red Dot... And Why You Miss') warns that a sloppy draw makes the red dot 'ghost you', calling 'fishing for the dot' and poor presentation top red-dot failures unless trained via daily dryfire. ([source](https://www.youtube.com/watch?v=neUQXRJa7F4))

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
