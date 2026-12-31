# Music Production, Audio Mastering & Industry Deals — Negative-Space Constraints (`34` verified)

> Phase cancellation, comb filtering, loudness war, tinnitus, 360 deals & sample-clearance traps  
> **Compressed constraints:** `34` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (21)

### `AUDIO-001` — acoustics_and_loudspeakers
- **DON'T:** DO NOT combine coherent acoustic waves or loudspeaker electrical signals across shared frequency bands without controlling relative phase alignment.
- **WHEN (Context/Regime):** Summing two coherent acoustic waves in air or electrical signals feeding loudspeakers where a phase difference exists.
- **WHY IT BREAKS:** Coherent waves sum their displacements or intensities according to phase difference: out-of-phase arrival drives destructive interference and amplitude cancellation nulls, while in-phase arrival produces constructive amplitude spikes.
- **PROOF:** Linear superposition of coherent acoustic and loudspeaker electrical waves under constructive and destructive wave interference. ([source](https://en.wikipedia.org/wiki/Wave_interference))

### `AUDIO-002` — acoustics_and_resonance
- **DON'T:** NEVER drive a rigid acoustic or mechanical structure with sustained sound waves tuned to its natural resonance frequency—even outside the human hearing range.
- **WHEN (Context/Regime):** Excitation frequency matches a natural vibrational mode of a resonant structure, including infrasonic or ultrasonic waves outside human auditory limits.
- **WHY IT BREAKS:** The resonant system absorbs energy selectively at its natural frequency, building vibrational amplitude until mechanical stress exceeds structural integrity and causes catastrophic failure of the vibrator.
- **PROOF:** Catastrophic shattering of a wine glass excited by sound waves matched to its exact natural resonant frequency. ([source](https://en.wikipedia.org/wiki/Acoustic_resonance))

### `AUDIO-003` — acoustics_and_resonance
- **DON'T:** DO NOT excite a multi-mode acoustic resonator with impulse transients or wideband noise expecting uniform, uncolored vibration across frequencies.
- **WHEN (Context/Regime):** Applying an impulse or broadband noise excitation to an acoustic object that possesses a primary resonance and harmonic resonance modes.
- **WHY IT BREAKS:** The object acts as a narrowband filter, picking out and vibrating strongly at its fundamental and harmonic resonance frequencies while vibrating weakly elsewhere, coloring or destabilizing the acoustic response.
- **PROOF:** Acoustic resonator mode selection under impulse and wideband noise excitation across fundamental and harmonic resonant frequencies. ([source](https://en.wikipedia.org/wiki/Acoustic_resonance))

### `AUDIO-004` — amplification_and_loudspeakers
- **DON'T:** NEVER overdrive a power amplifier into waveform clipping when driving loudspeaker systems with high-frequency tweeters.
- **WHEN (Context/Regime):** An amplifier is driven to attempt an output voltage or current beyond its maximum rail capability.
- **WHY IT BREAKS:** Clipping flattens waveform peaks toward a square wave—producing strong high-frequency harmonic weighting and potentially exceeding the amplifier's rated power output—which concentrates excess energy in the tweeter band and makes tweeter damage far more likely than with an unclipped signal.
- **PROOF:** Square-wave high-frequency harmonic generation in overdriven amplifiers causing loudspeaker tweeter failure. ([source](https://en.wikipedia.org/wiki/Clipping_%28audio%29))

### `AUDIO-005` — auditory_health
- **DON'T:** DO NOT treat tinnitus pulsing in rhythm with the heartbeat—or audible externally—as routine noise-induced ringing verified by an audiogram alone.
- **WHEN (Context/Regime):** Tinnitus symptoms synchronized with the patient's heartbeat or objective tinnitus detectable via stethoscope.
- **WHY IT BREAKS:** Heartbeat-synchronous or objective tinnitus can originate outside the cochlea from cardiovascular/blood-vessel disease, acoustic neuromas, brain tumors, or Ménière's disease; skipping otolaryngological, neurological, and MRI workup leaves life- or hearing-threatening pathology undiagnosed.
- **PROOF:** Clinical diagnostic differentiation of pulsatile and objective tinnitus (heart/blood-vessel disease, acoustic neuroma, brain tumor, Ménière's disease) requiring MRI and stethoscope auscultation. ([source](https://en.wikipedia.org/wiki/Tinnitus))

### `AUDIO-006` — digital_signal_processing
- **DON'T:** NEVER sample a continuous-time audio signal containing frequency energy above half the sampling rate (fs/2) without an input low-pass anti-aliasing filter (AAF).
- **WHEN (Context/Regime):** Analog-to-digital sampling at sampling frequency fs whenever input spectral content exceeds the Nyquist frequency fs/2.
- **WHY IT BREAKS:** Components above fs/2 produce sample sequences identical to lower-frequency aliases; standard reconstruction synthesizes those low-frequency aliases as permanent distortion artifacts absent from the original continuous signal.
- **PROOF:** Temporal aliasing under Nyquist-rate (fs/2) undersampling in digital audio signal processing without pre-sampling AAF low-pass filtering. ([source](https://en.wikipedia.org/wiki/Aliasing))

### `AUDIO-007` — digital_signal_processing
- **DON'T:** DO NOT downsample digital audio from a higher to a lower sampling rate without an anti-aliasing filter, or upsample/reconstruct without a suitable reconstruction filter.
- **WHEN (Context/Regime):** Converting digital audio between sampling rates or restoring discrete samples back to a continuous analog waveform.
- **WHY IT BREAKS:** Downsampling without pre-filtering violates the target Nyquist limit fs/2 and folds high frequencies into false low-frequency components, while omitting proper reconstruction filtering on upsampling or D/A output leaves alias distortion in the reconstructed signal.
- **PROOF:** Digital audio sample-rate conversion and continuous-domain restoration aliasing documented in DSP sampling theory. ([source](https://en.wikipedia.org/wiki/Aliasing))

### `AUDIO-008` — digital_signal_processing
- **DON'T:** DO NOT sum a dry audio signal with a time-delayed copy of itself in an acoustic or DSP chain when a flat frequency response is required.
- **WHEN (Context/Regime):** Combining an audio signal with a delayed replica of itself in either feedforward or feedback topology (continuous or discrete time).
- **WHY IT BREAKS:** Phase offset between the direct and delayed paths creates frequency-dependent constructive and destructive interference, carving a series of regularly spaced notches between regularly spaced peaks across the frequency response.
- **PROOF:** Feedforward and feedback comb-filter constructive/destructive interference producing periodic spectral notches and peaks. ([source](https://en.wikipedia.org/wiki/Comb_filter))

### `AUDIO-009` — digital_signal_processing
- **DON'T:** DO NOT repeatedly truncate or re-quantize audio signals into coarser finite value sets across ADC, fixed-point DSP, or lossy compression stages.
- **WHEN (Context/Regime):** Mapping continuous or high-precision audio values onto a smaller countable set via rounding or truncation in ADCs, DSP pipelines, or lossy codecs.
- **WHY IT BREAKS:** Every quantization step introduces a deterministic difference between the input value and the quantized output value, injecting cumulative quantization noise and nonlinear distortion into the signal.
- **PROOF:** Quantization round-off and truncation error mechanics in analog-to-digital converters (ADCs) and lossy compression algorithms. ([source](https://en.wikipedia.org/wiki/Quantization_%28signal_processing%29))

### `AUDIO-010` — electrical_grounding_and_safety
- **DON'T:** NEVER disconnect or remove equipment safety ground connections to eliminate a ground-loop hum in an audio, video, or computer rig.
- **WHEN (Context/Regime):** Diagnosing 50/60 Hz hum, noise, or interference across interconnected AC-powered audio, video, or computer chassis.
- **WHY IT BREAKS:** Removing the safety ground breaks the fault protection path that the safety earth connection is intended to provide, exposing operators to severe electrical shock risk; the loop must instead be mitigated via single-point ground referencing or differential signaling.
- **PROOF:** Electrical safety hazard created when equipment ground conductors are removed to silence ground-loop hum instead of using single-point grounding or differential signaling. ([source](https://en.wikipedia.org/wiki/Ground_loop_%28electricity%29))

### `AUDIO-011` — electrical_grounding_and_safety
- **DON'T:** DO NOT reference interconnected single-ended audio signal circuits to multiple separate ground points across an electrical installation.
- **WHEN (Context/Regime):** Two points in a circuit intended to share the same ground potential carry current (e.g., from electromagnetic induction) between separated ground connections.
- **WHY IT BREAKS:** Current flowing through the impedance between the two ground points generates a voltage drop, shifting their ground potentials apart and injecting persistent hum and interference into unbalanced signal circuits lacking differential rejection.
- **PROOF:** Audio/video ground-loop hum caused by electromagnetically induced or stray currents flowing between separated ground nodes. ([source](https://en.wikipedia.org/wiki/Ground_loop_%28electricity%29))

### `AUDIO-012` — hearing_conservation
- **DON'T:** NEVER expose unprotected ears to prolonged high-SPL concerts, studio monitoring, or personal listening devices without reducing source volume or limiting exposure duration.
- **WHEN (Context/Regime):** Chronic and repeated exposure to loud music or high ambient sound levels from any audio source over time.
- **WHY IT BREAKS:** Sustained loud acoustic energy overstimulates delicate inner-ear hearing cells until they suffer permanent injury or death—causing irreversible narrow-band hearing loss, sensitivity, or tinnitus that cannot be restored in humans.
- **PROOF:** Occupational and recreational noise-induced hearing loss (NIHL) epidemiology showing permanent cochlear cell death and ~15% leisure-noise exposure prevalence among young people. ([source](https://en.wikipedia.org/wiki/Noise-induced_hearing_loss))

### `AUDIO-013` — hearing_conservation
- **DON'T:** NEVER expose unprotected ears to even a single short-duration, high-intensity impulse noise transient (e.g., airhorn or gunshot).
- **WHEN (Context/Regime):** Acute, brief exposure to short high-intensity impulse noise without hearing protection or distance attenuation.
- **WHY IT BREAKS:** An instantaneous high-intensity pressure transient overstimulates and kills delicate cochlear hearing cells on impact, causing sudden, permanent, unrecoverable hearing loss in humans without requiring chronic repetition.
- **PROOF:** Sudden permanent noise-induced hearing loss from single impulse acoustic events causing immediate inner-ear sensory cell death. ([source](https://en.wikipedia.org/wiki/Noise-induced_hearing_loss))

### `AUDIO-014` — live_sound_reinforcement
- **DON'T:** NEVER operate a loudspeaker and microphone in an unattenuated acoustic path at high loop gain without directional pickup control (e.g., cardioid pattern), equalization, or feedback suppression.
- **WHEN (Context/Regime):** Live sound reinforcement / PA systems where loudspeaker output acoustically couples back into a microphone or guitar pickup across shared room and transducer resonance frequencies.
- **WHY IT BREAKS:** Amplified loudspeaker sound re-enters the microphone and is re-amplified in a runaway positive feedback loop (Larsen effect) locked onto the combined mic-amp-speaker-room resonance frequency, producing a destructive howl capable of damaging equipment and hearing.
- **PROOF:** Larsen effect (audio howlround) in PA and sound-reinforcement systems causing equipment damage and listener hearing injury. ([source](https://en.wikipedia.org/wiki/Audio_feedback))

### `AUDIO-015` — microphone_acoustics
- **DON'T:** DO NOT close-mic a vocal or acoustic source with a cardioid or other directional microphone when neutral, uncolored low-frequency response is required.
- **WHEN (Context/Regime):** Close source-to-capsule placement using a cardioid or directional microphone built with acoustic ports.
- **WHY IT BREAKS:** Ports used to create directional polar patterns introduce a pressure-gradient response that boosts bass and low-frequency output as the sound source moves closer to the capsule, coloring the low end.
- **PROOF:** Acoustic proximity effect in ported cardioid and directional-pattern microphones (contrasted with true omni-directional microphones). ([source](https://en.wikipedia.org/wiki/Proximity_effect_%28audio%29))

### `AUDIO-016` — microphone_acoustics
- **DON'T:** DO NOT assume switching a multipattern condenser microphone to its 'omni' setting eliminates proximity-effect bass boost during close-miking.
- **WHEN (Context/Regime):** Close-miking a source using a multipattern condenser microphone switched to omnidirectional mode.
- **WHY IT BREAKS:** Multipattern condenser mics synthesize the 'omni' polar pattern by summing two back-to-back cardioid capsules (which may or may not share a common backplate) rather than using a true portless omni capsule, so proximity low-frequency boost can still occur.
- **PROOF:** Dual-capsule back-to-back cardioid summation topology in multipattern condenser microphones. ([source](https://en.wikipedia.org/wiki/Proximity_effect_%28audio%29))

### `AUDIO-017` — music_copyright_and_clearance
- **DON'T:** DO NOT include even a minimal, fractional unlicensed sample of another sound recording in a U.S. commercial release under a 'de minimis' copying assumption.
- **WHEN (Context/Regime):** Reusing any portion of an existing copyrighted sound recording (melody, drum break, speech, or sound effect) in a new U.S. release without clearance or an established defense such as fair use.
- **WHY IT BREAKS:** U.S. federal court rulings established that unlicensed sampling of a sound recording, however minimal, is not protected as de minimis copying and constitutes actionable copyright infringement.
- **PROOF:** Grand Upright Music, Ltd. v. Warner Bros. Records Inc. (1991) and Bridgeport Music, Inc. v. Dimension Films (2005). ([source](https://en.wikipedia.org/wiki/Sampling_%28music%29))

### `AUDIO-018` — music_industry_law
- **DON'T:** NEVER pay a U.S. commercial radio station to play a song without the station disclosing the payment on air as sponsored airtime.
- **WHEN (Context/Regime):** Paying commercial broadcasters in the United States to spin recordings to inflate play counts and perceived popularity.
- **WHY IT BREAKS:** Under U.S. law, undisclosed payment for radio broadcast violates the Federal Communications Commission (FCC) Sponsorship Identification Rules and constitutes illegal payola.
- **PROOF:** FCC Sponsorship Identification Rules governing commercial radio payola (term coined by Variety in 1938). ([source](https://en.wikipedia.org/wiki/Payola))

### `AUDIO-019` — room_acoustics
- **DON'T:** DO NOT apply isolated discrete-resonance modeling or single-frequency modal EQ to room acoustics above the Schroeder frequency.
- **WHEN (Context/Regime):** Acoustic frequencies above the room's Schroeder crossover frequency (typically in the low hundreds of hertz).
- **WHY IT BREAKS:** Above the Schroeder frequency, individual room modes overlap so densely that discrete standing-wave resonances cease to separate, causing discrete-mode correction models to fail where statistical acoustic treatment is required.
- **PROOF:** Schroeder transition frequency regime (governed by reverberation time T and room volume V in cubic metres, falling in the low hundreds of hertz for typical rooms). ([source](https://en.wikipedia.org/wiki/Room_modes))

### `AUDIO-020` — room_acoustics
- **DON'T:** DO NOT rely on statistical diffuse-field assumptions when diagnosing or tuning loudspeaker bass response between 20 Hz and 200 Hz in an enclosed room.
- **WHEN (Context/Regime):** Loudspeaker reproduction in the 20 Hz to 200 Hz low- and low-mid-frequency region below the Schroeder frequency.
- **WHY IT BREAKS:** Discrete fundamental room modes tied to the room's physical dimensions and their divisors dominate below the Schroeder transition, producing severe localized frequency peaks and dips that distort bass reproduction.
- **PROOF:** Fundamental room-dimension modal resonances in the 20 Hz to 200 Hz band. ([source](https://en.wikipedia.org/wiki/Room_modes))

### `AUDIO-021` — vinyl_playback_and_phono
- **DON'T:** DO NOT ignore sub-audible turntable rumble or rely solely on frequency-weighted measurements when feeding vinyl playback into systems with extended bass response.
- **WHEN (Context/Regime):** Playing vinyl records on audio systems with strong low-frequency extension where turntable bearings, pulleys/belts, or disc irregularities emit very low-frequency noise.
- **WHY IT BREAKS:** Even when rumble lies below human hearing thresholds, the sub-bass mechanical energy causes intermodulation that modulates the amplitude of higher audible frequencies; weighted curves mask it, requiring unweighted measurement and a phono rumble filter.
- **PROOF:** Unweighted rumble response curve measurement and phono pre-amplifier rumble filtering preventing infrasonic intermodulation. ([source](https://en.wikipedia.org/wiki/Rumble_%28noise%29))

## Tier A — Repeated Empirical Failure Modes & Postmortems (10)

### `AUDIO-022` — amplification_and_loudspeakers
- **DON'T:** DO NOT rely solely on listening by ear to verify that an amplifier is operating free of waveform clipping.
- **WHEN (Context/Regime):** Setting maximum output gain on an amplifier near its voltage or current limits where distortion has not yet become audibly obvious.
- **WHY IT BREAKS:** Waveform clipping and excess power delivery can already be occurring and visible on an oscilloscope while still inaudible, silently exposing downstream tweeters and amplifier stages to overload stress.
- **PROOF:** Oscilloscope verification of overdriven audio amplifiers revealing waveform clipping before distortion becomes audible. ([source](https://en.wikipedia.org/wiki/Clipping_%28audio%29))

### `AUDIO-023` — audio_mastering
- **DON'T:** NEVER quantize or master digital audio down to final CD bit depth without applying dither noise at the late quantization stage.
- **WHEN (Context/Regime):** Final bit-depth reduction and quantization of processed digital audio when mastering to a fixed-resolution format such as Compact Disc.
- **WHY IT BREAKS:** Without intentional low-level dither noise to randomize quantization error, truncation produces deterministic, signal-correlated large-scale error patterns instead of benign uncorrelated noise.
- **PROOF:** Standard late-stage CD mastering practice of adding dither noise to eliminate correlated quantization artifacts. ([source](https://en.wikipedia.org/wiki/Dither))

### `AUDIO-024` — audio_mastering
- **DON'T:** NEVER apply extreme high-ratio dynamic range compression ("brickwalling") after hitting a CD's maximum peak amplitude solely to raise perceived loudness.
- **WHEN (Context/Regime):** Mastering digital audio for Compact Disc once signal peaks already reach the format's fixed maximum peak amplitude ceiling.
- **WHY IT BREAKS:** With zero remaining peak headroom, forcing loudness higher via high-ratio compression and equalization pins peaks repeatedly at full scale, inducing clipping and audible distortion while destroying audio fidelity.
- **PROOF:** Post-1990s digital "loudness war" CD releases suffering dynamic collapse, clipping, and audible distortion from brickwall mastering. ([source](https://en.wikipedia.org/wiki/Loudness_war))

### `AUDIO-025` — audio_mastering
- **DON'T:** DO NOT master analog physical media—such as 7-inch singles, vinyl records, or cassettes—beyond the maximum peak-level specifications of consumer playback electronics.
- **WHEN (Context/Regime):** Cutting or duplicating analog formats (7-inch singles, vinyl, cassette) played back through heterogeneous consumer electronics chains.
- **WHY IT BREAKS:** Electronic equipment along the analog chain from source to listener imposes hard maximum peak-level limits; exceeding those limits causes overload and fidelity degradation on playback hardware.
- **PROOF:** 1940s-era 7-inch single and subsequent vinyl/cassette loudness race bounded by physical playback equipment limits. ([source](https://en.wikipedia.org/wiki/Loudness_war))

### `AUDIO-026` — mixing_eq_dsp
- **DON'T:** Do not apply standard minimum-phase EQ cuts to carve low-end frequencies on overlapping bass and kick tracks without switching to linear-phase mode or checking post-EQ phase correlation.
- **WHEN (Context/Regime):** Carving low-end overlap between kick and bass tracks with an equalizer (such as FabFilter Pro-Q 3).
- **WHY IT BREAKS:** Standard (minimum-phase) EQ filtering alters the phase response and unseen waveform shape of the frequencies around the cutoff, which can shift two tracks into destructive phase alignment and create more phase cancellation than before (avoidable with linear-phase mode at the cost of slight latency).
- **PROOF:** "The Phase Cancellation Mistake Every Producer Makes (Part 1)" FabFilter Pro-Q 3 low-end EQ phase-shift demonstration. ([source](https://www.youtube.com/watch?v=t1jDVzkIppY))

### `AUDIO-027` — mixing_phase_alignment
- **DON'T:** Do not double or layer tracks with identical or nearly identical waveforms in the same frequency range without altering phase, timing, or mono/stereo waveform geometry.
- **WHEN (Context/Regime):** Layering instruments sharing the same low-end or mid-frequency range (e.g., kick and bass or doubled synths/tracks).
- **WHY IT BREAKS:** Identical or phase-opposed overlapping waveforms interfere destructively—canceling toward 0 dB or hollowing out shared frequencies—so stacking another track thins the sound instead of thickening it.
- **PROOF:** "The Phase Cancellation Mistake Every Producer Makes (Part 1)" freeze-and-flatten waveform cancellation demo. ([source](https://www.youtube.com/watch?v=t1jDVzkIppY))

### `AUDIO-028` — mixing_phase_alignment
- **DON'T:** Do not rely on a tiny timing nudge alone to cure phase cancellation between overlapping tracks without verifying the resulting waveform alignment.
- **WHEN (Context/Regime):** Shifting a layered or conflicting track slightly in time to separate it from another track in the same frequency band.
- **WHY IT BREAKS:** A small offset leaves the waveforms only marginally out of phase, preserving partial destructive interference so the summed tracks remain weak and thin compared to muting or properly decorrelating the conflicting layer.
- **PROOF:** "The Phase Cancellation Mistake Every Producer Makes (Part 1)" track-offset A/B comparison. ([source](https://www.youtube.com/watch?v=t1jDVzkIppY))

### `AUDIO-029` — music_copyright
- **DON'T:** DO NOT assume owning, licensing, or transferring a master recording grants rights to the underlying musical composition.
- **WHEN (Context/Regime):** Acquiring, licensing, sampling, or distributing a recorded audio performance and its post-recording mixes or edits.
- **WHY IT BREAKS:** A master recording covers only the recorded performance (and derived analog/digital copies), whereas the underlying musical composition remains a separate copyright owned by the songwriter unless explicitly sold or transferred separately.
- **PROOF:** Dual-copyright structure in recorded music separating the sound-recording master from the songwriter's composition copyright. ([source](https://en.wikipedia.org/wiki/Master_recording))

### `AUDIO-030` — music_copyright_and_clearance
- **DON'T:** DO NOT lock a sample-based production for commercial distribution before securing sample clearance for recognizable catalog recordings.
- **WHEN (Context/Regime):** Producing tracks built around samples from well-known commercial recordings using samplers or DAWs.
- **WHY IT BREAKS:** Clearance negotiations with rights holders of well-known sources are legally complex and can be prohibitively expensive, rendering an already completed mix unreleasable or financially unviable.
- **PROOF:** Commercial sample-clearance bottlenecks in hip-hop and electronic music (e.g., James Brown, Loleatta Holloway, and Led Zeppelin catalog clearances). ([source](https://en.wikipedia.org/wiki/Sampling_%28music%29))

### `AUDIO-031` — vinyl_playback_and_phono
- **DON'T:** DO NOT use a turntable built with low-quality ball bearings and a lightweight platter for wide-bandwidth phono reproduction.
- **WHEN (Context/Regime):** Mechanical vinyl playback on audio systems capable of reproducing deep low frequencies.
- **WHY IT BREAKS:** Low-quality ball bearings and light platters fail to suppress vibration from the centre bearing, drive pulleys/belts, and disc irregularities—unlike slide bearings and heavier platters—injecting continuous deep resonant rumble into the signal path.
- **PROOF:** Turntable mechanical drive noise comparing ball-bearing rumble against slide bearings and heavy-platter damping. ([source](https://en.wikipedia.org/wiki/Rumble_%28noise%29))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (3)

### `AUDIO-032` — recording_contracts
- **DON'T:** DO NOT sign a 360 deal expecting to retain traditional recording-contract control over non-recorded artist income streams.
- **WHEN (Context/Regime):** Negotiating a recording agreement in which a music company offers larger upfront advances plus marketing and touring support in exchange for expanded participation.
- **WHY IT BREAKS:** Unlike traditional recording contracts limited to recorded-music revenue, a 360 deal entitles the company to a percentage across live performances, merchandise sales, endorsement deals, and songwriting royalties, forfeiting what were previously exclusive artist revenue domains.
- **PROOF:** Early-2000s music industry 360-deal shift following the collapse of recorded-music profit margins, capturing artist touring, merch, and sponsorship shares. ([source](https://en.wikipedia.org/wiki/360_deal))

### `AUDIO-033` — vocal_processing
- **DON'T:** DO NOT substitute AutoTune for a vocoder or talk box (or vice versa) expecting equivalent vocal synthesis behavior.
- **WHEN (Context/Regime):** Choosing vocal signal processors for studio post-production mixing or real-time live performance.
- **WHY IT BREAKS:** AutoTune measures and corrects pitch on the input vocal signal via a proprietary pitch-detection/correction algorithm, operating on fundamentally different principles from vocoders or talk boxes and yielding completely different sonic results.
- **PROOF:** Antares AutoTune (released September 19, 1997) proprietary pitch-correction mechanism versus vocoder and talk box synthesis. ([source](https://en.wikipedia.org/wiki/AutoTune))

### `AUDIO-034` — vocal_processing
- **DON'T:** DO NOT engage aggressive 'Cher effect' AutoTune settings when the production requires transparent, naturalistic correction of off-key vocal pitch.
- **WHEN (Context/Regime):** Correcting off-key vocal inaccuracies with Antares AutoTune in post-production or live vocal chains.
- **WHY IT BREAKS:** Pushing AutoTune beyond subtle correction deliberately distorts the vocal contour into quantized pitch-step artifacts ('Cher effect') rather than transparently disguising off-key errors.
- **PROOF:** Cher's 1998 'Believe' ('Cher effect') deliberate AutoTune vocal distortion versus subtle pitch correction. ([source](https://en.wikipedia.org/wiki/AutoTune))
