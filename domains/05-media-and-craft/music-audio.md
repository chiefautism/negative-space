# Music Production & Audio Mastering (`56` constraints)

> Phase cancellation, comb filtering, loudness war, tinnitus & 360 deals  
> Pillar: [Media, Communication & Craft](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (23)

### `AUDIO-050` — floating_point_audio_distribution (`PRIMARY`)
- **DON'T:** NEVER distribute masters with peaks above 0 dBFS in fixed-point integer PCM if downstream clipping recovery is required.
- **WHEN:** When exporting or delivering multi-stage 32-bit float ADC recordings or DAW floating-point mixes with overs above 0 dBFS.
- **WHY:** Fixed-point integer PCM permanently truncates waveform excursions beyond 0 dBFS, forcing destructive brickwall limiting and locking in the loudness war; IEEE 754 binary32 floating-point lossless compression (e.g., FLAC with Dynamic Positional Alignment) preserves peaks above 0 dBFS so clipping can be undone while matching 24-bit integer FLAC storage (~44.1% ratio on multi-stage ADC audio, ~60.2% on complex DAW masters).
- **PROOF:** 8 Bits to End the Loudness War: Lossless Floating-Point Compression for Audio Streams (arXiv:2611.00732v1) ([source](http://arxiv.org/abs/2611.00732v1))

### `AUDIO-056` — closed_loop_neural_audio_dsp (`PRIMARY`)
- **DON'T:** NEVER deploy standard DNN downsampling/upsampling layers inside closed-loop real-time audio processing without preventing sampling aliasing.
- **WHEN:** When integrating deep neural networks into closed-loop audio signal processing such as hearing-aid algorithms or speech enhancement.
- **WHY:** Suboptimal or non-ideal sampling layers inside closed-loop DNN architectures introduce severe spurious tonal and aliasing artifacts that degrade perceptual sound quality across feedback iterations; an artifact-free architecture (dCoNNear) eliminates these architecture-induced tonal and aliasing distortions while faithfully simulating biophysical auditory processing.
- **PROOF:** dCoNNear: An Artifact-Free Neural Network Architecture for Closed-loop Audio Signal Processing (arXiv:2501.04116v3) ([source](http://arxiv.org/abs/2501.04116v3))

### `AUDIO-001` — acoustics_and_loudspeakers (`ENCYC`)
- **DON'T:** DO NOT combine coherent acoustic waves or loudspeaker electrical signals across shared frequency bands without controlling relative phase alignment.
- **WHEN:** Summing two coherent acoustic waves in air or electrical signals feeding loudspeakers where a phase difference exists.
- **WHY:** Coherent waves sum their displacements or intensities according to phase difference: out-of-phase arrival drives destructive interference and amplitude cancellation nulls, while in-phase arrival produces constructive amplitude spikes.
- **PROOF:** Linear superposition of coherent acoustic and loudspeaker electrical waves under constructive and destructive wave interference. ([source](https://en.wikipedia.org/wiki/Wave_interference))

### `AUDIO-002` — acoustics_and_resonance (`ENCYC`)
- **DON'T:** NEVER drive a rigid acoustic or mechanical structure with sustained sound waves tuned to its natural resonance frequency—even outside the human hearing range.
- **WHEN:** Excitation frequency matches a natural vibrational mode of a resonant structure, including infrasonic or ultrasonic waves outside human auditory limits.
- **WHY:** The resonant system absorbs energy selectively at its natural frequency, building vibrational amplitude until mechanical stress exceeds structural integrity and causes catastrophic failure of the vibrator.
- **PROOF:** Catastrophic shattering of a wine glass excited by sound waves matched to its exact natural resonant frequency. ([source](https://en.wikipedia.org/wiki/Acoustic_resonance))

### `AUDIO-003` — acoustics_and_resonance (`ENCYC`)
- **DON'T:** DO NOT excite a multi-mode acoustic resonator with impulse transients or wideband noise expecting uniform, uncolored vibration across frequencies.
- **WHEN:** Applying an impulse or broadband noise excitation to an acoustic object that possesses a primary resonance and harmonic resonance modes.
- **WHY:** The object acts as a narrowband filter, picking out and vibrating strongly at its fundamental and harmonic resonance frequencies while vibrating weakly elsewhere, coloring or destabilizing the acoustic response.
- **PROOF:** Acoustic resonator mode selection under impulse and wideband noise excitation across fundamental and harmonic resonant frequencies. ([source](https://en.wikipedia.org/wiki/Acoustic_resonance))

### `AUDIO-004` — amplification_and_loudspeakers (`ENCYC`)
- **DON'T:** NEVER overdrive a power amplifier into waveform clipping when driving loudspeaker systems with high-frequency tweeters.
- **WHEN:** An amplifier is driven to attempt an output voltage or current beyond its maximum rail capability.
- **WHY:** Clipping flattens waveform peaks toward a square wave—producing strong high-frequency harmonic weighting and potentially exceeding the amplifier's rated power output—which concentrates excess energy in the tweeter band and makes tweeter damage far more likely than with an unclipped signal.
- **PROOF:** Square-wave high-frequency harmonic generation in overdriven amplifiers causing loudspeaker tweeter failure. ([source](https://en.wikipedia.org/wiki/Clipping_%28audio%29))

### `AUDIO-005` — auditory_health (`ENCYC`)
- **DON'T:** DO NOT treat tinnitus pulsing in rhythm with the heartbeat—or audible externally—as routine noise-induced ringing verified by an audiogram alone.
- **WHEN:** Tinnitus symptoms synchronized with the patient's heartbeat or objective tinnitus detectable via stethoscope.
- **WHY:** Heartbeat-synchronous or objective tinnitus can originate outside the cochlea from cardiovascular/blood-vessel disease, acoustic neuromas, brain tumors, or Ménière's disease; skipping otolaryngological, neurological, and MRI workup leaves life- or hearing-threatening pathology undiagnosed.
- **PROOF:** Clinical diagnostic differentiation of pulsatile and objective tinnitus (heart/blood-vessel disease, acoustic neuroma, brain tumor, Ménière's disease) requiring MRI and stethoscope auscultation. ([source](https://en.wikipedia.org/wiki/Tinnitus))

### `AUDIO-006` — digital_signal_processing (`ENCYC`)
- **DON'T:** NEVER sample a continuous-time audio signal containing frequency energy above half the sampling rate (fs/2) without an input low-pass anti-aliasing filter (AAF).
- **WHEN:** Analog-to-digital sampling at sampling frequency fs whenever input spectral content exceeds the Nyquist frequency fs/2.
- **WHY:** Components above fs/2 produce sample sequences identical to lower-frequency aliases; standard reconstruction synthesizes those low-frequency aliases as permanent distortion artifacts absent from the original continuous signal.
- **PROOF:** Temporal aliasing under Nyquist-rate (fs/2) undersampling in digital audio signal processing without pre-sampling AAF low-pass filtering. ([source](https://en.wikipedia.org/wiki/Aliasing))

### `AUDIO-007` — digital_signal_processing (`ENCYC`)
- **DON'T:** DO NOT downsample digital audio from a higher to a lower sampling rate without an anti-aliasing filter, or upsample/reconstruct without a suitable reconstruction filter.
- **WHEN:** Converting digital audio between sampling rates or restoring discrete samples back to a continuous analog waveform.
- **WHY:** Downsampling without pre-filtering violates the target Nyquist limit fs/2 and folds high frequencies into false low-frequency components, while omitting proper reconstruction filtering on upsampling or D/A output leaves alias distortion in the reconstructed signal.
- **PROOF:** Digital audio sample-rate conversion and continuous-domain restoration aliasing documented in DSP sampling theory. ([source](https://en.wikipedia.org/wiki/Aliasing))

### `AUDIO-008` — digital_signal_processing (`ENCYC`)
- **DON'T:** DO NOT sum a dry audio signal with a time-delayed copy of itself in an acoustic or DSP chain when a flat frequency response is required.
- **WHEN:** Combining an audio signal with a delayed replica of itself in either feedforward or feedback topology (continuous or discrete time).
- **WHY:** Phase offset between the direct and delayed paths creates frequency-dependent constructive and destructive interference, carving a series of regularly spaced notches between regularly spaced peaks across the frequency response.
- **PROOF:** Feedforward and feedback comb-filter constructive/destructive interference producing periodic spectral notches and peaks. ([source](https://en.wikipedia.org/wiki/Comb_filter))

### `AUDIO-009` — digital_signal_processing (`ENCYC`)
- **DON'T:** DO NOT repeatedly truncate or re-quantize audio signals into coarser finite value sets across ADC, fixed-point DSP, or lossy compression stages.
- **WHEN:** Mapping continuous or high-precision audio values onto a smaller countable set via rounding or truncation in ADCs, DSP pipelines, or lossy codecs.
- **WHY:** Every quantization step introduces a deterministic difference between the input value and the quantized output value, injecting cumulative quantization noise and nonlinear distortion into the signal.
- **PROOF:** Quantization round-off and truncation error mechanics in analog-to-digital converters (ADCs) and lossy compression algorithms. ([source](https://en.wikipedia.org/wiki/Quantization_%28signal_processing%29))

### `AUDIO-010` — electrical_grounding_and_safety (`ENCYC`)
- **DON'T:** NEVER disconnect or remove equipment safety ground connections to eliminate a ground-loop hum in an audio, video, or computer rig.
- **WHEN:** Diagnosing 50/60 Hz hum, noise, or interference across interconnected AC-powered audio, video, or computer chassis.
- **WHY:** Removing the safety ground breaks the fault protection path that the safety earth connection is intended to provide, exposing operators to severe electrical shock risk; the loop must instead be mitigated via single-point ground referencing or differential signaling.
- **PROOF:** Electrical safety hazard created when equipment ground conductors are removed to silence ground-loop hum instead of using single-point grounding or differential signaling. ([source](https://en.wikipedia.org/wiki/Ground_loop_%28electricity%29))

### `AUDIO-011` — electrical_grounding_and_safety (`ENCYC`)
- **DON'T:** DO NOT reference interconnected single-ended audio signal circuits to multiple separate ground points across an electrical installation.
- **WHEN:** Two points in a circuit intended to share the same ground potential carry current (e.g., from electromagnetic induction) between separated ground connections.
- **WHY:** Current flowing through the impedance between the two ground points generates a voltage drop, shifting their ground potentials apart and injecting persistent hum and interference into unbalanced signal circuits lacking differential rejection.
- **PROOF:** Audio/video ground-loop hum caused by electromagnetically induced or stray currents flowing between separated ground nodes. ([source](https://en.wikipedia.org/wiki/Ground_loop_%28electricity%29))

### `AUDIO-012` — hearing_conservation (`ENCYC`)
- **DON'T:** NEVER expose unprotected ears to prolonged high-SPL concerts, studio monitoring, or personal listening devices without reducing source volume or limiting exposure duration.
- **WHEN:** Chronic and repeated exposure to loud music or high ambient sound levels from any audio source over time.
- **WHY:** Sustained loud acoustic energy overstimulates delicate inner-ear hearing cells until they suffer permanent injury or death—causing irreversible narrow-band hearing loss, sensitivity, or tinnitus that cannot be restored in humans.
- **PROOF:** Occupational and recreational noise-induced hearing loss (NIHL) epidemiology showing permanent cochlear cell death and ~15% leisure-noise exposure prevalence among young people. ([source](https://en.wikipedia.org/wiki/Noise-induced_hearing_loss))

### `AUDIO-013` — hearing_conservation (`ENCYC`)
- **DON'T:** NEVER expose unprotected ears to even a single short-duration, high-intensity impulse noise transient (e.g., airhorn or gunshot).
- **WHEN:** Acute, brief exposure to short high-intensity impulse noise without hearing protection or distance attenuation.
- **WHY:** An instantaneous high-intensity pressure transient overstimulates and kills delicate cochlear hearing cells on impact, causing sudden, permanent, unrecoverable hearing loss in humans without requiring chronic repetition.
- **PROOF:** Sudden permanent noise-induced hearing loss from single impulse acoustic events causing immediate inner-ear sensory cell death. ([source](https://en.wikipedia.org/wiki/Noise-induced_hearing_loss))

### `AUDIO-014` — live_sound_reinforcement (`ENCYC`)
- **DON'T:** NEVER operate a loudspeaker and microphone in an unattenuated acoustic path at high loop gain without directional pickup control (e.g., cardioid pattern), equalization, or feedback suppression.
- **WHEN:** Live sound reinforcement / PA systems where loudspeaker output acoustically couples back into a microphone or guitar pickup across shared room and transducer resonance frequencies.
- **WHY:** Amplified loudspeaker sound re-enters the microphone and is re-amplified in a runaway positive feedback loop (Larsen effect) locked onto the combined mic-amp-speaker-room resonance frequency, producing a destructive howl capable of damaging equipment and hearing.
- **PROOF:** Larsen effect (audio howlround) in PA and sound-reinforcement systems causing equipment damage and listener hearing injury. ([source](https://en.wikipedia.org/wiki/Audio_feedback))

### `AUDIO-015` — microphone_acoustics (`ENCYC`)
- **DON'T:** DO NOT close-mic a vocal or acoustic source with a cardioid or other directional microphone when neutral, uncolored low-frequency response is required.
- **WHEN:** Close source-to-capsule placement using a cardioid or directional microphone built with acoustic ports.
- **WHY:** Ports used to create directional polar patterns introduce a pressure-gradient response that boosts bass and low-frequency output as the sound source moves closer to the capsule, coloring the low end.
- **PROOF:** Acoustic proximity effect in ported cardioid and directional-pattern microphones (contrasted with true omni-directional microphones). ([source](https://en.wikipedia.org/wiki/Proximity_effect_%28audio%29))

### `AUDIO-016` — microphone_acoustics (`ENCYC`)
- **DON'T:** DO NOT assume switching a multipattern condenser microphone to its 'omni' setting eliminates proximity-effect bass boost during close-miking.
- **WHEN:** Close-miking a source using a multipattern condenser microphone switched to omnidirectional mode.
- **WHY:** Multipattern condenser mics synthesize the 'omni' polar pattern by summing two back-to-back cardioid capsules (which may or may not share a common backplate) rather than using a true portless omni capsule, so proximity low-frequency boost can still occur.
- **PROOF:** Dual-capsule back-to-back cardioid summation topology in multipattern condenser microphones. ([source](https://en.wikipedia.org/wiki/Proximity_effect_%28audio%29))

### `AUDIO-017` — music_copyright_and_clearance (`ENCYC`)
- **DON'T:** DO NOT include even a minimal, fractional unlicensed sample of another sound recording in a U.S. commercial release under a 'de minimis' copying assumption.
- **WHEN:** Reusing any portion of an existing copyrighted sound recording (melody, drum break, speech, or sound effect) in a new U.S. release without clearance or an established defense such as fair use.
- **WHY:** U.S. federal court rulings established that unlicensed sampling of a sound recording, however minimal, is not protected as de minimis copying and constitutes actionable copyright infringement.
- **PROOF:** Grand Upright Music, Ltd. v. Warner Bros. Records Inc. (1991) and Bridgeport Music, Inc. v. Dimension Films (2005). ([source](https://en.wikipedia.org/wiki/Sampling_%28music%29))

### `AUDIO-018` — music_industry_law (`ENCYC`)
- **DON'T:** NEVER pay a U.S. commercial radio station to play a song without the station disclosing the payment on air as sponsored airtime.
- **WHEN:** Paying commercial broadcasters in the United States to spin recordings to inflate play counts and perceived popularity.
- **WHY:** Under U.S. law, undisclosed payment for radio broadcast violates the Federal Communications Commission (FCC) Sponsorship Identification Rules and constitutes illegal payola.
- **PROOF:** FCC Sponsorship Identification Rules governing commercial radio payola (term coined by Variety in 1938). ([source](https://en.wikipedia.org/wiki/Payola))

### `AUDIO-019` — room_acoustics (`ENCYC`)
- **DON'T:** DO NOT apply isolated discrete-resonance modeling or single-frequency modal EQ to room acoustics above the Schroeder frequency.
- **WHEN:** Acoustic frequencies above the room's Schroeder crossover frequency (typically in the low hundreds of hertz).
- **WHY:** Above the Schroeder frequency, individual room modes overlap so densely that discrete standing-wave resonances cease to separate, causing discrete-mode correction models to fail where statistical acoustic treatment is required.
- **PROOF:** Schroeder transition frequency regime (governed by reverberation time T and room volume V in cubic metres, falling in the low hundreds of hertz for typical rooms). ([source](https://en.wikipedia.org/wiki/Room_modes))

### `AUDIO-020` — room_acoustics (`ENCYC`)
- **DON'T:** DO NOT rely on statistical diffuse-field assumptions when diagnosing or tuning loudspeaker bass response between 20 Hz and 200 Hz in an enclosed room.
- **WHEN:** Loudspeaker reproduction in the 20 Hz to 200 Hz low- and low-mid-frequency region below the Schroeder frequency.
- **WHY:** Discrete fundamental room modes tied to the room's physical dimensions and their divisors dominate below the Schroeder transition, producing severe localized frequency peaks and dips that distort bass reproduction.
- **PROOF:** Fundamental room-dimension modal resonances in the 20 Hz to 200 Hz band. ([source](https://en.wikipedia.org/wiki/Room_modes))

### `AUDIO-021` — vinyl_playback_and_phono (`ENCYC`)
- **DON'T:** DO NOT ignore sub-audible turntable rumble or rely solely on frequency-weighted measurements when feeding vinyl playback into systems with extended bass response.
- **WHEN:** Playing vinyl records on audio systems with strong low-frequency extension where turntable bearings, pulleys/belts, or disc irregularities emit very low-frequency noise.
- **WHY:** Even when rumble lies below human hearing thresholds, the sub-bass mechanical energy causes intermodulation that modulates the amplitude of higher audible frequencies; weighted curves mask it, requiring unweighted measurement and a phono rumble filter.
- **PROOF:** Unweighted rumble response curve measurement and phono pre-amplifier rumble filtering preventing infrasonic intermodulation. ([source](https://en.wikipedia.org/wiki/Rumble_%28noise%29))

## Tier A — Empirical Failure Modes & Postmortems (28)

### `AUDIO-026` — mixing_eq_dsp (`PRIMARY`)
- **DON'T:** Do not apply standard minimum-phase EQ cuts to carve low-end frequencies on overlapping bass and kick tracks without switching to linear-phase mode or checking post-EQ phase correlation.
- **WHEN:** Carving low-end overlap between kick and bass tracks with an equalizer (such as FabFilter Pro-Q 3).
- **WHY:** Standard (minimum-phase) EQ filtering alters the phase response and unseen waveform shape of the frequencies around the cutoff, which can shift two tracks into destructive phase alignment and create more phase cancellation than before (avoidable with linear-phase mode at the cost of slight latency).
- **PROOF:** "The Phase Cancellation Mistake Every Producer Makes (Part 1)" FabFilter Pro-Q 3 low-end EQ phase-shift demonstration. ([source](https://www.youtube.com/watch?v=t1jDVzkIppY))

### `AUDIO-027` — mixing_phase_alignment (`PRIMARY`)
- **DON'T:** Do not double or layer tracks with identical or nearly identical waveforms in the same frequency range without altering phase, timing, or mono/stereo waveform geometry.
- **WHEN:** Layering instruments sharing the same low-end or mid-frequency range (e.g., kick and bass or doubled synths/tracks).
- **WHY:** Identical or phase-opposed overlapping waveforms interfere destructively—canceling toward 0 dB or hollowing out shared frequencies—so stacking another track thins the sound instead of thickening it.
- **PROOF:** "The Phase Cancellation Mistake Every Producer Makes (Part 1)" freeze-and-flatten waveform cancellation demo. ([source](https://www.youtube.com/watch?v=t1jDVzkIppY))

### `AUDIO-028` — mixing_phase_alignment (`PRIMARY`)
- **DON'T:** Do not rely on a tiny timing nudge alone to cure phase cancellation between overlapping tracks without verifying the resulting waveform alignment.
- **WHEN:** Shifting a layered or conflicting track slightly in time to separate it from another track in the same frequency band.
- **WHY:** A small offset leaves the waveforms only marginally out of phase, preserving partial destructive interference so the summed tracks remain weak and thin compared to muting or properly decorrelating the conflicting layer.
- **PROOF:** "The Phase Cancellation Mistake Every Producer Makes (Part 1)" track-offset A/B comparison. ([source](https://www.youtube.com/watch?v=t1jDVzkIppY))

### `AUDIO-035` — film_background_panning_cuts (`PRIMARY`)
- **DON'T:** DO NOT automate background ambience panning to follow rapid POV camera cuts that flip an off-screen sound source left to right.
- **WHEN:** When mixing environmental beds (e.g., exterior rain) across dialogue scenes cutting repeatedly between opposing POVs.
- **WHY:** Panning shifts immediately draw conscious listener attention to the background layer; jumping ambience side-to-side on every cut distracts from dialogue and breaks narrative immersion.
- **PROOF:** Kitchen rain ambience hopping hard-left to hard-right across 30s+ POV cuts in dialogue editing, contrasted with Ren Klyce's deliberate scene-level perspective shifts in "Panic Room". ([source](https://sound.stackexchange.com/questions/3392/best-approaches-to-panning-backgrounds-when-camera-angles-change))

### `AUDIO-036` — digital_0dbfs_unity_gain_confusion (`PRIMARY`)
- **DON'T:** NEVER mix digital audio tracks to a 0 dB average assuming 0 dB means nominal analog unity gain as on instrument gear.
- **WHEN:** When setting mix levels or target loudness in a DAW operating in digital Full Scale (dBFS) rather than VU.
- **WHY:** In digital systems, 0 dBFS is the hard clipping ceiling rather than nominal unity (where 0 dB VU typically maps to -20 dBFS); targeting 0 dB average leaves zero headroom and clips peaks immediately.
- **PROOF:** Sound Design Challenge submission mixed to 0 dB average under a guitar unity-gain assumption, prompting a -10 dBFS peak cap and illustrating 0 dB VU = -20 dBFS vs 0 dBFS clipping. ([source](https://sound.stackexchange.com/questions/3069/how-loud-is-0db-and-what-is-a-good-db-to-mix-to))

### `AUDIO-038` — dialogue_whistle_dynamic_eq_trap (`PRIMARY`)
- **DON'T:** DO NOT try to fix isolated vocal whistles in dialogue or narration using dynamic notch EQs or de-essers during the mix stage.
- **WHEN:** When 2-3 discrete sibilant whistles (2.5-4 kHz) occur per minute in otherwise clean dialogue or narration.
- **WHY:** Tweaking dynamic notch EQs or suppressors (e.g., Oxford Suppressor) to breathe cleanly wastes ~80% more time and adds unwanted processing to the rest of the voice versus snipping and flying in a clean CH/S.
- **PROOF:** Dialogue mixer postmortem comparing 2.5-4 kHz dynamic notch/Oxford Suppressor parameter tweaking against waveform snipping and flying in copied "CH" and "S" syllables. ([source](https://sound.stackexchange.com/questions/6114/tips-for-mixing-dialogue))

### `AUDIO-039` — daw_panning_law_clipping_gain (`PRIMARY`)
- **DON'T:** DO NOT assume a 0 dBFS-normalized mono track hits 0 dBFS centered on a stereo bus or tolerates +3 dB hard-pan boost laws safely.
- **WHEN:** When mixing 0 dBFS-normalized mono audio files alongside stereo tracks in a DAW using stereo panning laws.
- **WHY:** To maintain equal loudness across the stereo field, DAW panning laws either cut centered mono signals by -3 dB (metering 0 dB files at -3 dB) or boost hard-panned signals by +3 dB, causing digital clipping.
- **PROOF:** DAW stereo master meter reading -3 dB for a 0 dB normalized centered mono file due to sine or square-root constant-power panning laws. ([source](https://sound.stackexchange.com/questions/25228/0db-mono-vs-0db-stereo))

### `AUDIO-041` — headphone_only_dynamics_monitoring (`PRIMARY`)
- **DON'T:** DO NOT rely exclusively on headphones—even models marketed as "flat"—for final compression and tonal balance decisions.
- **WHEN:** When mixing without nearfield monitor speakers and judging dynamic range or low-end balance on cans.
- **WHY:** No headphones achieve a truly flat response due to ear-proximity acoustics, and close-coupled drivers subjectively compress dynamic range, hiding punch and level flaws exposed on monitor speakers.
- **PROOF:** Headphone.com frequency-response comparison graphs (IDs 853, 223, 2361, 933) paired with practitioner observation that headphones perceptually compress dynamics compared to nearfield monitors. ([source](https://sound.stackexchange.com/questions/1888/would-you-rather-use-flat-headphones-for-monitoring))

### `AUDIO-042` — hard_panning_bass_and_essentials (`PRIMARY`)
- **DON'T:** DO NOT hard-pan bass instruments or place essential lead vocals and core rhythm tracks far off-center in general mixes.
- **WHEN:** When panning multi-track arrangements intended for general audiences on consumer headphones and room speakers.
- **WHY:** Listeners cannot localize low frequencies cleanly—making hard-panned bass distracting on headphones—and listeners on single-speaker or off-axis playback lose essential melody or rhythm parts.
- **PROOF:** Multi-track panning architecture for family songs (4 vocal tracks, strings/pads, acoustic guitar, electric bass) warning of headphone bass distraction and single-speaker channel loss. ([source](https://sound.stackexchange.com/questions/25842/general-rules-for-panning))

### `AUDIO-043` — multimic_phase_cancellation_summing (`PRIMARY`)
- **DON'T:** DO NOT combine multiple microphones or layered takes without checking phase polarity when the summed tone turns hollow or thin.
- **WHEN:** When blending two mics on a source or checking a stereo correlation meter reading toward -1 with hollow tone.
- **WHY:** Linear amplitude summing cancels opposite-polarity components (+1 + -1 = 0) while boosting other bands, hollowing out the combined spectrum until one channel's phase is inverted.
- **PROOF:** Multi-mic amplitude cancellation mechanism (1 + (-1) = 0 sine-wave summation and Flux Stereo Tool -1 to +1 phase correlation diagnostics for hollow combined signals). ([source](https://sound.stackexchange.com/questions/22318/can-someone-explain-phase-and-related-terminology-in-audio-production))

### `AUDIO-044` — subtractive_eq_before_fader_balance (`PRIMARY`)
- **DON'T:** DO NOT stack heavy EQ boosts across dense layered tracks before setting relative mix balances with neutral 0 dB EQ bands.
- **WHEN:** When mixing densely layered electronic arrangements that sound smudgy or lose individual tone.
- **WHY:** Over-EQing instruments before fader leveling compounds overlapping frequency peaks into mud and ruins core timbre; setting faders first and applying small cuts to standout peaks keeps clarity.
- **PROOF:** Layered electronic mix failure mode ("smudgy" wall of sound and degraded instrument timbre from over-EQing) fixed by starting at 0 dB EQ, balancing faders, and cutting resonant peaks. ([source](https://sound.stackexchange.com/questions/26030/rules-of-thumb-for-eqing))

### `AUDIO-045` — dynamic_range_control_inversion (`PRIMARY`)
- **DON'T:** NEVER invert unknown dynamic range compression or expansion with pure end-to-end neural networks or parameter-blind estimators.
- **WHEN:** When restoring dynamics, remixing, or inverting compressed or expanded music and speech recordings without known effect settings.
- **WHY:** Analytical Dynamic Range Control (DRC) inversion depends on accurate parameter recovery across both compression and expansion regimes; omitting key DRC parameters or estimating them inaccurately causes signal recovery to diverge, whereas hybrid profile classification plus constrained parameter regression fed into an analytical model outperforms evaluated neural baselines.
- **PROOF:** Hybrid Model-Driven Inversion of Audio Dynamic Range Compression and Expansion (arXiv:2411.04337v3) ([source](http://arxiv.org/abs/2411.04337v3))

### `AUDIO-046` — diffusion_audio_inpainting (`PRIMARY`)
- **DON'T:** DO NOT use conventional non-generative audio inpainting methods or pitch-agnostic spectral grids on audio dropouts exceeding 100 ms.
- **WHEN:** When reconstructing corrupted music or audio segments with gap lengths between 100 ms and 300 ms.
- **WHY:** Traditional audio inpainting methods degrade rapidly once missing gaps exceed roughly 100 ms because local signal continuity assumptions fail; reconstructing gaps up to 300 ms requires zero-shot conditioned unconditional diffusion combined with constant-Q transform (CQT) representations to exploit pitch-equivariant symmetries in audio.
- **PROOF:** Diffusion-Based Audio Inpainting (arXiv:2305.15266v3) ([source](http://arxiv.org/abs/2305.15266v3))

### `AUDIO-047` — lossy_codec_audio_restoration (`PRIMARY`)
- **DON'T:** DO NOT train neural audio restoration models with STFT reconstruction losses when enhancing heavily compressed lossy codecs.
- **WHEN:** When restoring or enhancing music and audio streams degraded by low-bitrate lossy coding such as 32 kbps MP3.
- **WHY:** STFT reconstruction losses penalize spectral bin deviations that psychoacoustic codecs deliberately discarded, leading to suboptimal perceptual restoration; replacing STFT losses with a differentiable Perceptual Audio Quality Measure (PAQM) loss aligns optimization with human auditory perception and achieves 52% higher listening-test quality ratings on 32 kbps MP3 audio.
- **PROOF:** Efficient Audio Enhancement with a Differentiable Psychoacoustic Loss (arXiv:2608.02918v1), comparing AEROMamba_PS vs AEROMamba_P on 32 kbps MP3 ([source](http://arxiv.org/abs/2608.02918v1))

### `AUDIO-048` — audio_bandwidth_extension (`PRIMARY`)
- **DON'T:** DO NOT keep attention and LSTM layers in neural audio super-resolution pipelines when upsampling music to 44.1 kHz under tight GPU budgets.
- **WHEN:** When performing audio bandwidth extension (e.g., upsampling 11.025 kHz piano or MUSDB18 stems to 44.1 kHz) in training or inference.
- **WHY:** Attention and LSTM sequence layers impose heavy memory and runtime bottlenecks relative to state-space models; replacing them with Mamba SSM layers (AEROMamba_P) paired with differentiable PAQM loss cuts training GPU memory by 2-4x, cuts inference GPU memory to one-fifth, speeds up inference 14x, and improves subjective quality scores by 15% over AERO.
- **PROOF:** Efficient Audio Enhancement with a Differentiable Psychoacoustic Loss (arXiv:2608.02918v1), 11.025 kHz to 44.1 kHz upsampling on piano and MUSDB18 ([source](http://arxiv.org/abs/2608.02918v1))

### `AUDIO-049` — objective_perceptual_quality_metrics (`PRIMARY`)
- **DON'T:** NEVER rely on standard static-feature PEAQ models to score audio codecs that use non-waveform-preserving parametric coding.
- **WHEN:** When benchmarking or developing audio codecs with unseen signal types, unseen distortions, or parametric coding schemes.
- **WHY:** Conventional objective quality metrics such as ITU-R BS.1387-1 (PEAQ) fail to generalize to unknown distortion types—especially non-waveform-preserving parametric codecs—unless distortion metrics are adaptively weighted via an interaction cost function that models cognitive relationships between distortion salience and perceived severity.
- **PROOF:** Towards Improved Objective Perceptual Audio Quality Assessment -- Part 1: A Novel Data-Driven Cognitive Model (arXiv:2411.18222v1) ([source](http://arxiv.org/abs/2411.18222v1))

### `AUDIO-051` — audio_language_model_alignment (`PRIMARY`)
- **DON'T:** NEVER fine-tune text LLMs into audio-aware LLMs using only positive captioning pairs without contrastive absent-sound negatives.
- **WHEN:** When adapting a text-based LLM backbone into an audio-aware large language model (ALLM) for audio understanding and reasoning.
- **WHY:** Standard audio-task adaptation causes catastrophic forgetting of core textual instruction-following skills and induces sound hallucinations where the model reports audio events not present in the clip; bootstrapping synthetic contrastive alignment data (present vs. absent sounds) and multi-audio training mitigates hallucinations while preserving instruction-following.
- **PROOF:** From Alignment to Advancement: Bootstrapping Audio-Language Alignment with Synthetic Data (arXiv:2505.20166v3), BALSa framework ([source](http://arxiv.org/abs/2505.20166v3))

### `AUDIO-052` — neural_acoustic_field_synthesis (`PRIMARY`)
- **DON'T:** DO NOT deploy neural acoustic field or novel-view impulse response models trained solely on synthetic rooms into real physical spaces.
- **WHEN:** When building spatial audio rendering or novel-view room impulse response (RIR) synthesis for real indoor environments.
- **WHY:** Models trained exclusively on simulated acoustics exhibit a severe sim2real gap when evaluated on densely captured physical rooms; pre-training on simulated acoustic data followed by few-shot fine-tuning on sparse real-world RIRs paired with 6DoF emitter/listener poses, multi-view images, and depth is required for accurate real-world RIR generation.
- **PROOF:** Real Acoustic Fields: An Audio-Visual Room Acoustics Dataset and Benchmark (arXiv:2403.18821v1) ([source](http://arxiv.org/abs/2403.18821v1))

### `AUDIO-053` — variable_length_audio_gan_synthesis (`PRIMARY`)
- **DON'T:** DO NOT copy fixed-size 2D spectrogram image GANs or vary the latent noise vector z over time when synthesizing variable-length musical audio.
- **WHEN:** When building adversarial generative models (GANs) for variable-duration musical audio synthesis.
- **WHY:** Computer-vision GAN conventions treat spectrograms as fixed-size 2D images, preventing arbitrary-duration musical output, while resampling noise z over time breaks global timbral and acoustic coherence; conditioning step-wise on discrete Vector-Quantized Contrastive Predictive Coding (VQCPC) tokens while holding input noise z fixed over time preserves global temporal consistency across variable durations.
- **PROOF:** VQCPC-GAN: Variable-Length Adversarial Audio Synthesis Using Vector-Quantized Contrastive Predictive Coding (arXiv:2105.01531v2) ([source](http://arxiv.org/abs/2105.01531v2))

### `AUDIO-054` — cross_modal_music_translation (`PRIMARY`)
- **DON'T:** DO NOT train isolated single-task models on small datasets for optical music recognition (OMR) or audio-to-MIDI transcription when multi-modal pairs exist.
- **WHEN:** When translating across score images, MusicXML, MIDI, and performance audio in music information retrieval or generation pipelines.
- **WHY:** Single-task models trained separately on scarce single-modality datasets fail to share cross-modal structural priors and suffer high symbol error rates (24.58% OMR SER); discretizing score images, audio, MIDI, and MusicXML into a unified token sequence for multitask encoder-decoder training over 1,300+ paired hours slashes OMR symbol error rate to 13.67% and enables score-image-conditioned audio generation.
- **PROOF:** Unified Cross-modal Translation of Score Images, Symbolic Music, and Performance Audio (arXiv:2505.12863v1) ([source](http://arxiv.org/abs/2505.12863v1))

### `AUDIO-055` — audio_tagging_training_pipeline (`PRIMARY`)
- **DON'T:** DO NOT scale up attention-heavy audio tagging architectures while skipping balanced sampling, pretraining, augmentation, and label enhancement.
- **WHEN:** When training multi-label audio classification or tagging models on imbalanced datasets such as AudioSet or FSD50K.
- **WHY:** Class imbalance and noisy labels bottleneck audio tagging far more than raw parameter count; an 81M-parameter attention system scored only 0.439 mAP on AudioSet, whereas a 13.6M-parameter EfficientNet trained with PSLA (ImageNet pretraining, balanced sampling, data augmentation, label enhancement, and model aggregation) reached 0.444 single-model and 0.474 ensemble mAP.
- **PROOF:** PSLA: Improving Audio Tagging with Pretraining, Sampling, Labeling, and Aggregation (arXiv:2102.01243v3) ([source](http://arxiv.org/abs/2102.01243v3))

### `AUDIO-022` — amplification_and_loudspeakers (`ENCYC`)
- **DON'T:** DO NOT rely solely on listening by ear to verify that an amplifier is operating free of waveform clipping.
- **WHEN:** Setting maximum output gain on an amplifier near its voltage or current limits where distortion has not yet become audibly obvious.
- **WHY:** Waveform clipping and excess power delivery can already be occurring and visible on an oscilloscope while still inaudible, silently exposing downstream tweeters and amplifier stages to overload stress.
- **PROOF:** Oscilloscope verification of overdriven audio amplifiers revealing waveform clipping before distortion becomes audible. ([source](https://en.wikipedia.org/wiki/Clipping_%28audio%29))

### `AUDIO-023` — audio_mastering (`ENCYC`)
- **DON'T:** NEVER quantize or master digital audio down to final CD bit depth without applying dither noise at the late quantization stage.
- **WHEN:** Final bit-depth reduction and quantization of processed digital audio when mastering to a fixed-resolution format such as Compact Disc.
- **WHY:** Without intentional low-level dither noise to randomize quantization error, truncation produces deterministic, signal-correlated large-scale error patterns instead of benign uncorrelated noise.
- **PROOF:** Standard late-stage CD mastering practice of adding dither noise to eliminate correlated quantization artifacts. ([source](https://en.wikipedia.org/wiki/Dither))

### `AUDIO-024` — audio_mastering (`ENCYC`)
- **DON'T:** NEVER apply extreme high-ratio dynamic range compression ("brickwalling") after hitting a CD's maximum peak amplitude solely to raise perceived loudness.
- **WHEN:** Mastering digital audio for Compact Disc once signal peaks already reach the format's fixed maximum peak amplitude ceiling.
- **WHY:** With zero remaining peak headroom, forcing loudness higher via high-ratio compression and equalization pins peaks repeatedly at full scale, inducing clipping and audible distortion while destroying audio fidelity.
- **PROOF:** Post-1990s digital "loudness war" CD releases suffering dynamic collapse, clipping, and audible distortion from brickwall mastering. ([source](https://en.wikipedia.org/wiki/Loudness_war))

### `AUDIO-025` — audio_mastering (`ENCYC`)
- **DON'T:** DO NOT master analog physical media—such as 7-inch singles, vinyl records, or cassettes—beyond the maximum peak-level specifications of consumer playback electronics.
- **WHEN:** Cutting or duplicating analog formats (7-inch singles, vinyl, cassette) played back through heterogeneous consumer electronics chains.
- **WHY:** Electronic equipment along the analog chain from source to listener imposes hard maximum peak-level limits; exceeding those limits causes overload and fidelity degradation on playback hardware.
- **PROOF:** 1940s-era 7-inch single and subsequent vinyl/cassette loudness race bounded by physical playback equipment limits. ([source](https://en.wikipedia.org/wiki/Loudness_war))

### `AUDIO-029` — music_copyright (`ENCYC`)
- **DON'T:** DO NOT assume owning, licensing, or transferring a master recording grants rights to the underlying musical composition.
- **WHEN:** Acquiring, licensing, sampling, or distributing a recorded audio performance and its post-recording mixes or edits.
- **WHY:** A master recording covers only the recorded performance (and derived analog/digital copies), whereas the underlying musical composition remains a separate copyright owned by the songwriter unless explicitly sold or transferred separately.
- **PROOF:** Dual-copyright structure in recorded music separating the sound-recording master from the songwriter's composition copyright. ([source](https://en.wikipedia.org/wiki/Master_recording))

### `AUDIO-030` — music_copyright_and_clearance (`ENCYC`)
- **DON'T:** DO NOT lock a sample-based production for commercial distribution before securing sample clearance for recognizable catalog recordings.
- **WHEN:** Producing tracks built around samples from well-known commercial recordings using samplers or DAWs.
- **WHY:** Clearance negotiations with rights holders of well-known sources are legally complex and can be prohibitively expensive, rendering an already completed mix unreleasable or financially unviable.
- **PROOF:** Commercial sample-clearance bottlenecks in hip-hop and electronic music (e.g., James Brown, Loleatta Holloway, and Led Zeppelin catalog clearances). ([source](https://en.wikipedia.org/wiki/Sampling_%28music%29))

### `AUDIO-031` — vinyl_playback_and_phono (`ENCYC`)
- **DON'T:** DO NOT use a turntable built with low-quality ball bearings and a lightweight platter for wide-bandwidth phono reproduction.
- **WHEN:** Mechanical vinyl playback on audio systems capable of reproducing deep low frequencies.
- **WHY:** Low-quality ball bearings and light platters fail to suppress vibration from the centre bearing, drive pulleys/belts, and disc irregularities—unlike slide bearings and heavier platters—injecting continuous deep resonant rumble into the signal path.
- **PROOF:** Turntable mechanical drive noise comparing ball-bearing rumble against slide bearings and heavy-platter damping. ([source](https://en.wikipedia.org/wiki/Rumble_%28noise%29))

## Tier B — Behavioral, Cognitive & Social Mechanics (5)

### `AUDIO-037` — loud_monitoring_ear_fatigue_bias (`PRIMARY`)
- **DON'T:** DO NOT judge final mix balances solely at loud studio monitor playback levels without checking at barely audible volume.
- **WHEN:** During extended studio monitor mixing or mastering sessions where playback SPL is kept high for detail.
- **WHY:** Loud playback artificially enhances perceived quality and emotional impact, causes rapid ear fatigue, and triggers auditory level adaptation that prompts repeated volume increases while masking overly loud channels.
- **PROOF:** Mixing-workshop monitoring practice on M-Audio BX8 monitors: dropping playback to barely audible exposes unintentionally loud channels masked at "lawsuit-inducing" SPLs. ([source](https://sound.stackexchange.com/questions/25900/what-is-the-best-volume-to-work-with-studio-monitors))

### `AUDIO-040` — attended_client_mix_microtweaks (`PRIMARY`)
- **DON'T:** DO NOT spend billable attended mix-session time dialing millisecond timing or tiny bass tweaks the client cannot perceive.
- **WHEN:** During live attended mix reviews with a client, producer, or director paying per hour or per minute.
- **WHY:** Messing with subtle adjustments the client cannot hear wastes expensive session time and triggers impatience, damaging the client relationship; dropping a marker to fix offline protects both craft and trust.
- **PROOF:** Attended mix-session practitioner protocol: logging markers for unperceived millisecond timing or slight excess-bass edits and executing them during client breaks or before final print. ([source](https://sound.stackexchange.com/questions/7795/mixing-with-the-client-how-to-deal-with-the-nitty-gritty))

### `AUDIO-032` — recording_contracts (`ENCYC`)
- **DON'T:** DO NOT sign a 360 deal expecting to retain traditional recording-contract control over non-recorded artist income streams.
- **WHEN:** Negotiating a recording agreement in which a music company offers larger upfront advances plus marketing and touring support in exchange for expanded participation.
- **WHY:** Unlike traditional recording contracts limited to recorded-music revenue, a 360 deal entitles the company to a percentage across live performances, merchandise sales, endorsement deals, and songwriting royalties, forfeiting what were previously exclusive artist revenue domains.
- **PROOF:** Early-2000s music industry 360-deal shift following the collapse of recorded-music profit margins, capturing artist touring, merch, and sponsorship shares. ([source](https://en.wikipedia.org/wiki/360_deal))

### `AUDIO-033` — vocal_processing (`ENCYC`)
- **DON'T:** DO NOT substitute AutoTune for a vocoder or talk box (or vice versa) expecting equivalent vocal synthesis behavior.
- **WHEN:** Choosing vocal signal processors for studio post-production mixing or real-time live performance.
- **WHY:** AutoTune measures and corrects pitch on the input vocal signal via a proprietary pitch-detection/correction algorithm, operating on fundamentally different principles from vocoders or talk boxes and yielding completely different sonic results.
- **PROOF:** Antares AutoTune (released September 19, 1997) proprietary pitch-correction mechanism versus vocoder and talk box synthesis. ([source](https://en.wikipedia.org/wiki/AutoTune))

### `AUDIO-034` — vocal_processing (`ENCYC`)
- **DON'T:** DO NOT engage aggressive 'Cher effect' AutoTune settings when the production requires transparent, naturalistic correction of off-key vocal pitch.
- **WHEN:** Correcting off-key vocal inaccuracies with Antares AutoTune in post-production or live vocal chains.
- **WHY:** Pushing AutoTune beyond subtle correction deliberately distorts the vocal contour into quantized pitch-step artifacts ('Cher effect') rather than transparently disguising off-key errors.
- **PROOF:** Cher's 1998 'Believe' ('Cher effect') deliberate AutoTune vocal distortion versus subtle pitch correction. ([source](https://en.wikipedia.org/wiki/AutoTune))
