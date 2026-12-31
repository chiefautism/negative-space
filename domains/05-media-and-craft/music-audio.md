# Music Production & Audio Mastering (`143` constraints)

> Phase cancellation, comb filtering, loudness war, tinnitus & 360 deals  
> Pillar: [Media, Communication & Craft](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (55)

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

### `AUDIO-057` — compulsory_mechanical_licensing (`PRIMARY`)
- **DON'T:** DO NOT delay filing a Copyright Office 'notice of use' after granting an initial phonorecord license on a 1909-Act musical composition.
- **WHEN:** When a music publisher has copyrighted a composition under the 1909 Copyright Act (17 U.S.C. §§ 1(e), 101(e)) and licenses a first record label to manufacture and distribute phonograph records.
- **WHY:** Under 17 U.S.C. §§ 1(e) and 101(e), a publisher's delay in filing the statutory 'notice of use' in the Copyright Office after its initial license (such as Norbay's 13-month lag after licensing Mercury Records) led the district court to enter summary judgment barring all infringement relief—forfeiting both the two-cent statutory per-record royalty and treble damages against an unlicensed second label.
- **PROOF:** Norbay Music, Inc. v. King Records, Inc., 290 F.2d 617 (2d Cir. 1961) (citing district court summary judgment at 185 F. Supp. 253, 255, barring all statutory royalty and treble-damage relief for 'Slow Walk' due to delayed Copyright Office notice of use). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-058` — label_bankruptcy_royalty_risk (`PRIMARY`)
- **DON'T:** NEVER assign outright copyright ownership in your masters or compositions to a record label in exchange solely for an unsecured contractual promise of future royalties.
- **WHEN:** When a recording artist or producer signs a recording or publishing deal transferring copyright ownership to a record company that later enters Chapter 11 bankruptcy as a debtor-in-possession.
- **WHY:** In Chapter 11 reorganization, the bankrupt label as debtor-in-possession can use the Bankruptcy Code to reject its executory recording and royalty contracts with the artist while still transferring and selling the previously acquired copyrights to a rival record company—stripping the creator of both ongoing contract royalties and ownership.
- **PROOF:** Jeffrey J. Thompkins v. Lil' Joe Records, Inc., 476 F.3d 1294 (11th Cir. 2007) (bankruptcy court confirmed reorganization rejecting all artist royalty contracts while selling the transferred copyrights to Lil' Joe Records). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-059` — infringement_damages_accounting (`PRIMARY`)
- **DON'T:** DO NOT assume a music copyright infringement dispute ends financially once a trial court rules on liability for a composition's melody.
- **WHEN:** When a released song is adjudicated to infringe an earlier copyrighted composition and enters post-liability damages accounting across multiple entities and appeals.
- **WHY:** Determining and apportioning profits, cross-entity rights, and remands after an adverse liability verdict creates a multi-decade financial overhang that outlasts ordinary album cycles—leaving the songwriter and publishing companies locked in ongoing damages litigation more than 15 years after the initial liability judgment.
- **PROOF:** ABKCO Music, Inc. v. Harrisongs Music, Ltd. (2d Cir. Sept. 5, 1991) (1971 Bright Tunes suit over 'My Sweet Lord' vs. 'He's So Fine' yielded a 1976 liability ruling at 420 F. Supp. 177, with damages still litigated and remanded over 15 years later). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-060` — management_settlement_conflict (`PRIMARY`)
- **DON'T:** NEVER let your business manager or their in-house counsel manage your copyright infringement defense while simultaneously negotiating to acquire the plaintiff's catalog.
- **WHEN:** When an artist or music entity faces a composition infringement suit and delegates litigation control and settlement buyout talks to an external business manager.
- **WHY:** A business manager who learns your defense posture through their General Counsel while negotiating to purchase the claimant's company or copyright holds lethal leverage if your management relationship collapses—turning your former manager into the plaintiff prosecuting the infringement claim against you.
- **PROOF:** ABKCO Music, Inc. v. Harrisongs Music, Ltd., 722 F.2d 988 (2d Cir. 1983) (ABKCO/Allen Klein handled Harrison's defense in Bright Tunes' 'He's So Fine' suit and negotiated to buy Bright Tunes, then became opposing plaintiff after falling out with The Beatles). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-061` — publisher_registration_standing (`PRIMARY`)
- **DON'T:** DO NOT rely solely on a music publisher's copyright registration to preserve your own statutory standing to sue infringers after assigning composition rights for royalties.
- **WHEN:** When a songwriter assigns musical composition rights to a publisher in exchange for royalties, leaves copyright registration in the publisher's hands, and later attempts to sue third-party infringers directly.
- **WHY:** Assigning copyright ownership for a royalty stream while relying on the publisher's registration exposes the songwriter or their estate to a threshold Copyright Act statutory-standing barrier—forcing protracted federal appellate litigation over whether a royalty-holding author can even bring an infringement suit.
- **PROOF:** Ronald Louis Smith, Jr. v. Harry Wayne Casey, No. 13-12351 (11th Cir. Jan. 22, 2014) (appeal turning on whether an author who assigned rights for royalties may rely on his publisher's copyright registration for standing to sue over late-1970s recordings). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-062` — self_plagiarism_after_assignment (`PRIMARY`)
- **DON'T:** NEVER reuse the core melodic hook, groove, or musical arrangement from an earlier song with new lyrics after granting exclusive copyright rights in that earlier song to a publisher or label.
- **WHEN:** When a songwriter has granted exclusive copyright rights in an existing composition to a label or publisher for royalties and later writes and distributes a new track on another label.
- **WHY:** Granting exclusive rights divests the original creator of legal ownership of that musical expression; even though you wrote the original hit, the copyright assignee can sue both you and your new distributor for copyright infringement if the later song is substantially similar to the earlier music with new words.
- **PROOF:** Fantasy, Inc. v. Fogerty, 664 F. Supp. 1345 (N.D. Cal. 1987) (Fantasy sued composer John Fogerty and Warner Bros. Records alleging his 1984 song 'The Old Man Down the Road' infringed his 1970 'Run Through the Jungle,' whose exclusive rights he had granted to Fantasy's predecessors). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-063` — catalog_chain_of_title (`PRIMARY`)
- **DON'T:** DO NOT leave copyright assignments and corporate successor transfers undocumented across defunct or wholly owned label entities when shelving older catalog tracks.
- **WHEN:** When a producer or label owner reorganizes older music imprints into a new corporate entity and attempts 15 to 20 years later to enforce rights in a track that draws renewed commercial interest.
- **WHY:** Passing decades and informal transitions across multiple closely held imprints obscure corporate succession and ownership records, allowing an opposing publisher to win summary judgment dismissing both copyright infringement and accounting claims when a track suddenly becomes valuable.
- **PROOF:** Big East Entertainment, Inc. v. Zomba Enterprises, Inc., 453 F. Supp. 2d 788 (S.D.N.Y. 2006) (summary judgment dismissing infringement and accounting claims by 2002-incorporated successor to B-Boy Records, Rock Candy Records, and Rock Candy Music in a 15-year-old dispute over 20-year-old compositions). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-064` — retroactive_coauthor_clearance (`PRIMARY`)
- **DON'T:** NEVER rely on a retroactive copyright ownership transfer from one co-author after release to cure an unauthorized use or sample against another co-author.
- **WHEN:** When a track incorporating a co-authored song has already been commercially released without clearance from all co-authors and the label or producers seek a post-hoc fix from one collaborator.
- **WHY:** Obtaining a retroactive transfer from a single co-author after infringement has accrued does not automatically extinguish the non-consenting co-author's claim—exposing the performing artist, co-producers, and major publishing and distribution entities to federal appellate infringement litigation.
- **PROOF:** Davis v. Blige, 505 F.3d 90 (2d Cir. 2007) (appellate question of first impression whether one song co-author's infringement action against Mary J. Blige, producers, Universal, and Warner-Tamerlane can be defeated by a retroactive ownership transfer from another co-author). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-065` — physical_promotional_licensing (`PRIMARY`)
- **DON'T:** DO NOT rely on federal copyright infringement claims against downstream resellers to enforce bundling or promotional-channel restrictions on physical records.
- **WHEN:** When a music copyright holder licenses a commercial partner to press physical phonorecords solely for distribution as a bundled promotional premium with another retail product.
- **WHY:** Under the Copyright Act's first-sale principle (17 U.S.C. § 1), once the copyright owner authorizes the sale or disposition of physical records, copyright law gives zero further control over how purchasers unbundle or resell those individual copies; failing to sue the direct licensee for breach of contract leaves no viable copyright claim against downstream retailers.
- **PROOF:** Burke & Van Heusen, Inc. v. Arrow Drug, Inc., 233 F. Supp. 881 (E.D. Pa. 1964) (summary judgment for drug retailer that unbundled and resold LP records licensed to Beecham Products solely as a shampoo premium, because plaintiff pleaded copyright infringement rather than breach of contract). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-066` — royalty_assignment_renewal_scope (`PRIMARY`)
- **DON'T:** NEVER sign a sweeping assignment of 'all rights, title and interest' in a song's royalties assuming copyright renewal-term royalties remain yours unless 'renewal' is named.
- **WHEN:** When a songwriter has already transferred worldwide copyright and all renewal rights to a publisher for royalties and later executes a general assignment of interest in that song to a third party.
- **WHY:** Because the publisher already holds the statutory copyright and renewal rights, the songwriter retains only a contractual royalty right—so a subsequent broad assignment of 'all of my rights, title and interest' in the song transfers both domestic and foreign renewal-term royalties to the assignee and their heirs even without mentioning copyright renewal.
- **PROOF:** Yount v. Acuff Rose-Opryland (9th Cir. Dec. 24, 1996) (reversing domestic-royalty award to songwriter Yount and affirming foreign-royalty award to assignee's heirs for 'Release Me' despite his 1958 assignment omitting any mention of the copyright renewal term). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-067` — pro_blanket_direct_licensing (`PRIMARY`)
- **DON'T:** DO NOT model 100% direct-licensing deals with BMI songwriters or publishers as reducing your BMI adjustable-fee blanket license (AFBL) obligation to zero.
- **WHEN:** When a commercial music service or venue operator negotiates direct public-performance licenses from individual composers or publishers under a BMI Consent Decree Adjustable-Fee Blanket License.
- **WHY:** Under the AFBL fee structure, the Direct License Ratio discount applies only to the spread between the maximum Blanket Fee and the minimum Floor Fee (Blanket Fee minus Floor Fee); the non-reducible Floor Fee per location remains payable to BMI even if you directly license 100% of the BMI repertoire you perform.
- **PROOF:** Broadcast Music, Inc. v. DMX, Inc., 726 F. Supp. 2d 355 (S.D.N.Y. 2010) (BMI Consent Decree rate proceeding establishing that the AFBL Floor Fee is owed per location even if DMX directly licensed all BMI music it performed). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-068` — remaster_copyright_eligibility (`PRIMARY`)
- **DON'T:** NEVER treat remastered editions of pre-1972 sound recordings as categorically eligible for new copyright protection that defeats underlying state-law claims as a matter of law.
- **WHEN:** When distributing, broadcasting, or defending unlicensed exploitation of remastered pre-1972 master recordings against original rightsholders.
- **WHY:** In reversing summary judgment for CBS, the Ninth Circuit held that the district court erred in finding no genuine issue of material fact regarding the copyright eligibility of remastered sound recordings distributed by CBS, preserving potential liability under state-law copyrights for recordings originally fixed before 1972.
- **PROOF:** ABS Entm't, Inc. v. CBS Corp., 900 F.3d 1113 (9th Cir. 2018) (reversing Central District of California summary judgment on remastered pre-1972 sound recordings). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-069` — broadcast_monitoring_evidentiary_proof (`PRIMARY`)
- **DON'T:** DO NOT assume third-party broadcast airplay reports or audio-engineering expert testimony can be excluded to obtain summary judgment of non-infringement on sampled performances.
- **WHEN:** When litigating or defending state-law copyright infringement claims over radio or broadcast performances using airplay sample logs and expert audio analysis.
- **WHY:** The Ninth Circuit held that the district court abused its discretion by excluding ABS's expert Paul Geluso, excluding Triton Reports as evidence of CBS's California performances of pre-1972 recordings, and granting partial summary judgment of no infringement for the samples in those reports.
- **PROOF:** ABS Entm't, Inc. v. CBS Corp., 900 F.3d 1113 (9th Cir. 2018) (reversing exclusion of expert Paul Geluso and Triton Reports). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-070` — composition_renewal_jurisdiction (`PRIMARY`)
- **DON'T:** NEVER plead formal Copyright Act infringement or declaratory-judgment claims in federal court when no infringement occurred or is threatened and the real dispute is song-renewal title.
- **WHEN:** When contesting ownership of an undivided interest in musical composition renewal copyrights and accounting for exploitation royalties already pending in state court.
- **WHY:** Where undisputed facts show no acts committed or threatened that violate the copyrights and the hard core of the claim is title to an undivided one-third interest in renewal terms, formal Copyright Act allegations fail to state a federal claim and lack federal subject-matter jurisdiction.
- **PROOF:** T.B. Harms Co. v. Eliscu, 226 F. Supp. 337 (S.D.N.Y. 1964) (dismissing federal complaint filed seven weeks after New York Supreme Court title and accounting suit). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-071` — a_and_r_producer_royalty_contracts (`PRIMARY`)
- **DON'T:** NEVER rely on an in-house A&R or producer album-royalty letter when employment is at-will and royalties require initial release during employment plus dual signing-and-recording contact.
- **WHEN:** When negotiating or enforcing a label employment offer letter granting a percentage-of-retail royalty on albums embodying masters recorded for the label.
- **WHY:** Under Angel Records' June 3, 1993 agreement, the 1% retail royalty triggered only on albums initially released during employment for artists where the employee served as both (i) primary A&R signing contact and (ii) primary A&R contact during recording, while either party could terminate the at-will employment at any time for any reason.
- **PROOF:** McAnany v. Angel Records, Inc., 216 F. Supp. 2d 335 (S.D.N.Y. 2002) (June 3, 1993 Angel/EMI Classics Director of A&R letter agreement terms). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-072` — producer_royalty_summary_judgment (`PRIMARY`)
- **DON'T:** DO NOT submit a later affidavit contradicting your earlier sworn statement to defeat summary judgment on an unjust-enrichment claim for album producer royalties.
- **WHEN:** When opposing a Federal Rule of Civil Procedure 56 partial summary judgment motion in a dispute over unpaid producer royalties on a commercial album release.
- **WHY:** A plaintiff cannot manufacture a genuine issue of material fact precluding Rule 56 summary judgment by offering an affidavit that contradicts an earlier sworn statement, causing dismissal of the unjust-enrichment claim for producer royalties.
- **PROOF:** McAnany v. Angel Records, Inc., 216 F. Supp. 2d 335 (S.D.N.Y. 2002) (granting partial summary judgment on producer royalties for the album "Chant"). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `AUDIO-105` — mixing_lcr_mono_compatibility (`PRIMARY`)
- **DON'T:** NEVER hard-pan musically critical elements like a primary rhythm guitar in an LCR mix if mono playback balance matters.
- **WHEN:** Building an LCR (Left-Center-Right) mix with drums/bass centered and lead harmonic or rhythmic elements panned 100% left or right.
- **WHY:** Standard mono summing calculates (L + R) / 2, leaving center-panned drums and bass at full level while hard-panned tracks lose 6 dB ((2 + 0) / 2 = 1) and vanish behind the rhythm section.
- **PROOF:** Dan Worrall demonstrates in Reaper with center-panned Acid Pro drums/bass and hard-panned guitar/piano loops that toggling to mono drops the guitar and piano into the background. ([source](https://www.youtube.com/watch?v=-fofVE9Q3fI))

### `AUDIO-106` — mixing_pan_law_calibration (`PRIMARY`)
- **DON'T:** NEVER switch to a -6 dB center pan law expecting it to fix LCR mono compatibility or prevent hard-panned tracks from dropping in mono.
- **WHEN:** Attempting to cure stereo-to-mono balance shifts in an LCR mix by changing the DAW pan law from 0 dB to -6 dB center.
- **WHY:** A -6 dB center pan law attenuates centered signals in stereo, not in the mono sum math; hard-panned signals still drop 6 dB when summed via (L + R) / 2 while center signals retain 0 dB change.
- **PROOF:** Dan Worrall proves in Reaper using a -14 dB sine wave that switching from 0 dB to a -6 dB center pan law stabilizes stereo pan sweeps but still leaves a hard-left tone dropping 6 dB in mono while center stays unchanged. ([source](https://www.youtube.com/watch?v=-fofVE9Q3fI))

### `AUDIO-107` — mixing_dsp_mono_summing (`PRIMARY`)
- **DON'T:** DO NOT assume DAW mono summing computes simple L + R addition that makes center-panned elements jump by +6 dB.
- **WHEN:** Estimating how center-panned versus side-panned tracks will change in gain when a stereo mix bus is collapsed to mono.
- **WHY:** DAW and console mono summing averages channels via (L + R) / 2, so center signals stay unchanged ((2 + 2) / 2 = 2) while single-side hard-panned signals drop 6 dB ((2 + 0) / 2 = 1), inverting naive L + R predictions.
- **PROOF:** Dan Worrall tests a -14 dB center-panned sine wave in Reaper and shows that toggling mono produces zero level change, confirming (L + R) / 2 averaging rather than L + R (+6 dB). ([source](https://www.youtube.com/watch?v=-fofVE9Q3fI))

### `AUDIO-108` — mixing_pan_law_automation (`PRIMARY`)
- **DON'T:** DO NOT expect DAW pan-law settings to fix static mono compatibility—reserve -6 dB center pan law for stabilizing automated pan sweeps.
- **WHEN:** Selecting between 0 dB and -6 dB center pan laws in a DAW project with static LCR tracks versus automated panning moves.
- **WHY:** A -6 dB center pan law only prevents volume swells as a track sweeps through center during pan automation; on statically panned tracks it cannot alter the 6 dB mono drop between hard-panned and center elements.
- **PROOF:** Dan Worrall sweeps a -14 dB test tone left-to-center-to-right in Reaper under 0 dB and -6 dB center pan laws, demonstrating that pan law only flattens dynamic pan-automation level rides. ([source](https://www.youtube.com/watch?v=-fofVE9Q3fI))

### `AUDIO-112` — parallel_compression_plugin_selection (`PRIMARY`)
- **DON'T:** DO NOT trust a compressor or distortion plugin's dry/wet mix knob without verifying at 100% dry that the output/makeup gain no longer changes the dry level.
- **WHEN:** Using an inline wet/dry mix control on a compressor or saturation plugin under audible gain reduction.
- **WHY:** When a plugin wires its mix knob before makeup gain, gain reduction makes the wet path quieter than the dry path so every mix-knob adjustment shifts overall loudness and bunches all useful parallel blend settings into the extreme top end of the knob instead of around 12:00.
- **PROOF:** Dan Worrall ("The Correct Way To Do Parallel Compression", parts 1-2) testing Softube VCA Compressor vs. Tube-Tech CL 1B and finding roughly 50% of tested plugins miswire the mix control before makeup gain (with VCA Compressor's sidebar output gain merely duplicating the flawed panel gain). ([source](https://www.youtube.com/watch?v=NFxHKq_E3Ac))

### `AUDIO-113` — audio_plugin_dsp_architecture (`PRIMARY`)
- **DON'T:** NEVER place a dry/wet crossfade mix control before the makeup or output gain stage when implementing a compressor or distortion plugin.
- **WHEN:** Designing or refactoring the internal signal flow of a dynamics or saturation plugin that includes a dry/wet mix knob.
- **WHY:** Wiring the mix node upstream of makeup gain corrupts the dry path with makeup gain, forces users to re-compensate output loudness on every mix-knob move, destroys equal-loudness 12:00 calibration, and turns post-mix output trim controls into redundant gain duplicates.
- **PROOF:** Dan Worrall ("The Correct Way To Do Parallel Compression", parts 1-2) contrasting Softube VCA Compressor's pre-gain mix wiring against Tube-Tech CL 1B's unmodified dry path and independent sidebar output trim. ([source](https://www.youtube.com/watch?v=NFxHKq_E3Ac))

### `AUDIO-115` — parallel_eq_pass_filters (`PRIMARY`)
- **DON'T:** NEVER substitute minimum-phase high-pass or low-pass filters for shelving cuts on a parallel path or apply them carelessly across correlated multi-mic drum tracks.
- **WHEN:** Rolling off low- or high-frequency extremes on a parallel bus or on individual close, overhead, and room mics in a multi-mic drum kit.
- **WHY:** Unlike bells or shelves, a minimum-phase pass filter rotates phase rapidly near and past cutoff until it reaches 180 degrees of complete polarity reversal; summing that inverted region with the dry or correlated bleed signal at matching level causes destructive cancellation and creates a deep notch filter.
- **PROOF:** Dan Worrall ("F**k Tha Phase Police: Use Parallel EQ", parts 1 and 3) demonstrating in PluginDoctor that a Pro-Q 3 minimum-phase high-pass filter hits 180 degrees of phase wrap and carves a deep cancellation notch when summed with the dry signal. ([source](https://www.youtube.com/watch?v=RL4KDVFlkUg))

### `AUDIO-117` — parallel_eq_phase_myths (`PRIMARY`)
- **DON'T:** DO NOT switch multi-mic drum tracks or parallel compression buses to linear-phase EQ—or avoid EQing parallel compressors—solely out of fear of bell or shelf phase cancellation.
- **WHEN:** Tone-shaping with bell or shelf filters on an existing parallel compression return or across correlated multi-mic drum channels.
- **WHY:** Bell and shelf phase shifts depend on slope gradient, never approach 180 degrees at any gain, and bells have zero phase shift at their target frequency; forcing linear phase or refusing parallel-bus EQ adds latency-recalculation overhead and forfeits subtle dynamic EQ behavior on parallel compressors to avoid a cancellation notch that cannot occur.
- **PROOF:** Dan Worrall ("F**k Tha Phase Police: Use Parallel EQ", parts 1-2) proving in PluginDoctor that an +18 dB minimum-phase bell has 0 degrees of phase shift at its center frequency and shelves never reach 180 degrees, so summing them in parallel yields clean curves without notches. ([source](https://www.youtube.com/watch?v=RL4KDVFlkUg))

### `AUDIO-118` — parallel_eq_curve_calibration (`PRIMARY`)
- **DON'T:** DO NOT copy an inline or linear-phase bell Q or shelf cutoff frequency onto a minimum-phase parallel EQ path expecting identical summed bandwidth and corner placement.
- **WHEN:** Applying minimum-phase bell or shelf filters on a parallel-processed channel while targeting a specific Q width or shelf corner frequency.
- **WHY:** Summing minimum-phase phase shift against the dry signal narrows a bell's effective bandwidth compared to linear phase, shifts a high shelf slightly higher, shifts a low shelf slightly lower, and reduces overall dB change—requiring Q, corner frequency, and gain to be tuned by ear in the summed context.
- **PROOF:** Dan Worrall ("F**k Tha Phase Police: Use Parallel EQ", part 2) overlaying saved linear-phase vs. minimum-phase PluginDoctor plots for +6 dB 500 Hz bell, high-shelf, and low-shelf filters summed in parallel. ([source](https://www.youtube.com/watch?v=RL4KDVFlkUg))

### `AUDIO-119` — allpass_filter_parallel_summing (`PRIMARY`)
- **DON'T:** DO NOT sum or polarity-subtract an all-pass-filtered copy against the dry signal assuming its flat standalone frequency response stays flat in parallel.
- **WHEN:** Inserting all-pass filters on parallel buses or phase-rotation chains where the unprocessed dry signal remains summed at the output.
- **WHY:** An all-pass filter only measures flat in isolation; because it rotates phase toward 180 degrees past cutoff, summing it with the dry path yields a low-pass filter, subtracting it yields a high-pass filter, scaling it yields shelves, and cascading two all-pass stages (360-degree shift) creates bells, bandpasses, or notches.
- **PROOF:** Dan Worrall ("EQ Doesn't Cause Phase Shift...", part 1) building low-pass, high-pass, high/low shelf, and bell/notch filters in Reaktor and PluginDoctor purely by summing, subtracting, and scaling all-pass filter outputs with the dry input. ([source](https://www.youtube.com/watch?v=1ormfTMYfv0))

### `AUDIO-120` — digital_gain_staging_headroom (`PRIMARY`)
- **DON'T:** NEVER let any signal in a digital audio system reach or exceed 0 dBFS, and DO NOT run digital tracking or mixing levels as hot as analog gear; target -12 dBFS peaks and -18 dBFS average.
- **WHEN:** Setting input preamp gain or mixing tracks inside a digital console, interface, or DAW using full-scale (dBFS) meters.
- **WHY:** Unlike analog circuitry or tape that compresses or saturates gracefully when pushed, reaching 0 dBFS prevents proper quantization in a digital system, producing harsh digital clipping that permanently ruins the recording.
- **PROOF:** Audio University (Kyle), 'Gain Staging Secrets Every Great Audio Engineer Understands!' — warns that hitting 0 dBFS prevents proper quantization and ruins recordings with digital clipping, contrasting with forgiving analog saturation and recommending -12 dBFS peaks / -18 dBFS average. ([source](https://www.youtube.com/watch?v=TCBHysRV4vs))

### `AUDIO-121` — mix_bus_summing_headroom (`PRIMARY`)
- **DON'T:** DO NOT assume your mix will stay clean simply because no individual channel meter is clipping; leave sufficient headroom across tracks so the master bus does not clip.
- **WHEN:** Summing multiple tracks or inputs together into a mixer or DAW master bus during live sound or studio mixing.
- **WHY:** Even when every individual channel remains below clipping, the combined level of all active inputs accumulates on the master bus and drives the master meters solid red into distortion.
- **PROOF:** Audio University (Kyle), 'Gain Staging Secrets Every Great Audio Engineer Understands!' — cites the common failure where no individual channels are clipping yet the master bus meters go solid red from combined input levels. ([source](https://www.youtube.com/watch?v=TCBHysRV4vs))

### `AUDIO-122` — analog_snr_gain_staging (`PRIMARY`)
- **DON'T:** NEVER record or feed a very weak, quiet signal into an analog tape machine or multi-device analog signal chain instead of aiming for peaks around 0 dB VU (+4 dBu).
- **WHEN:** Tracking vocals or routing line-level signals through analog tape machines and cascaded hardware devices where analog noise floor is significant.
- **WHY:** Analog tape and each hardware device added to the chain contribute a fixed inherent noise floor regardless of input level; feeding a weak signal shrinks the signal-to-noise ratio, and boosting it afterward raises the stacked noise until quiet details disappear into hiss.
- **PROOF:** Audio University (Kyle), 'Gain Staging Secrets Every Great Audio Engineer Understands!' — explains that analog tape has a fixed inherent noise floor and every added analog device adds more noise, recommending 0 dB VU (+4 dBu) peaks on analog meters. ([source](https://www.youtube.com/watch?v=TCBHysRV4vs))

### `AUDIO-126` — live_stage_monitor_placement (`PRIMARY`)
- **DON'T:** DO NOT push stage monitor wedges farther away from a vocalist's microphone to stop feedback; place monitors as close to and on-axis with the performer as possible.
- **WHEN:** Positioning floor monitor wedges on a live stage for singers or musicians who need to hear themselves next to open microphones.
- **WHY:** Moving a monitor wedge away from the vocalist forces you to turn the speaker up much louder so the performer can hear it, which raises overall acoustic energy on stage and lowers maximum gain before feedback.
- **PROOF:** Audio University (Kyle), 'How To Eliminate Microphone Feedback | 5 Must-Know Tips' — calls moving stage monitors far from the microphone 'counterproductive' and recommends placing wedges as close and on-axis to the vocalist as possible (or using IEMs). ([source](https://www.youtube.com/watch?v=z2ceO8D_MUw))

### `AUDIO-127` — foh_speaker_mic_separation (`PRIMARY`)
- **DON'T:** DO NOT place open stage microphones in close proximity to the main front-of-house speakers pointing toward the audience; maximize distance between all stage mics and the main PA.
- **WHEN:** Setting up stage plots and positioning main PA loudspeakers relative to vocal and instrument microphones in a live venue.
- **WHY:** Sound from nearby main speakers reaches the microphone before attenuating sufficiently over distance, allowing speaker bleed at the capsule to exceed the direct vocal or instrument level and trigger a screeching feedback loop.
- **PROOF:** Audio University (Kyle), 'How To Eliminate Microphone Feedback | 5 Must-Know Tips' — identifies maximizing distance between stage microphones and main audience speakers as the most effective way to increase maximum gain before feedback. ([source](https://www.youtube.com/watch?v=z2ceO8D_MUw))

### `AUDIO-128` — microphone_polar_pattern_rejection (`PRIMARY`)
- **DON'T:** DO NOT place cardioid stage microphones without orienting their rear rejection null toward stage speakers, and DO NOT let performers grip the mic in ways that alter its polar pattern.
- **WHEN:** Placing directional live microphones near stage monitors or managing vocalists holding handheld mics during a live show.
- **WHY:** Cardioid mics achieve maximum rejection from the rear; misaiming the rear or gripping the mic in a way that alters its polar pattern destroys off-axis speaker rejection and collapses maximum gain before feedback.
- **PROOF:** Audio University (Kyle), 'How To Eliminate Microphone Feedback | 5 Must-Know Tips' — emphasizes that cardioid mics reject sound best from the rear and warns that how a performer holds a microphone changes its polar pattern and makes feedback control much harder. ([source](https://www.youtube.com/watch?v=z2ceO8D_MUw))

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

## Tier A — Empirical Failure Modes & Postmortems (77)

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

### `AUDIO-073` — subtractive_eq_and_masking (`PRIMARY`)
- **DON'T:** NEVER leave unfiltered low-end below 60–80 Hz on non-bass instruments or overlap identical frequency bands across competing tracks in a mix.
- **WHEN:** When mixing multi-track arrangements (such as hip-hop beats) that sound muffled and soft despite pushing the master meter into the red.
- **WHY:** Colliding waveforms across overlapping frequency bands cause destructive phase interference that dulls the sound, while unfiltered sub-60–80 Hz rumble on non-bass tracks consumes master-bus headroom without adding audible loudness.
- **PROOF:** Reason Mixer 14:2 hip-hop beat postmortem where tracks hitting the red still sounded dull and soft until sub-bass highs above 80–120 Hz and non-sub lows below 60–80 Hz were EQ'd out and crowded bands panned apart. ([source](https://sound.stackexchange.com/questions/26162/reason-why-do-my-songs-sound-dull-and-soft))

### `AUDIO-075` — peak_normalization_export (`PRIMARY`)
- **DON'T:** DO NOT enable DAW peak normalization on export expecting it to tame loud transients or increase perceived loudness like compression or limiting.
- **WHEN:** When exporting a track (e.g., an .aiff bounce in Ableton Live) that contains wide dynamic range or sharp transient peaks.
- **WHY:** Peak normalization raises the gain of the entire track uniformly until the single loudest peak hits full scale without clipping; unlike compression or limiting, it leaves relative dynamics completely unchanged and cannot boost average loudness beyond that single peak's headroom.
- **PROOF:** Ableton Live .aiff export misconception where users expect the Normalize toggle to act as a compressor/limiter on peaks rather than applying destructive uniform linear gain to the bounced file. ([source](https://sound.stackexchange.com/questions/25915/what-exactly-does-it-mean-to-normalize-a-track-how-it-is-done))

### `AUDIO-076` — podcast_vocal_filtering (`PRIMARY`)
- **DON'T:** NEVER apply a low-pass filter at 11 kHz or invert high-pass and low-pass filter cutoffs when cleaning up spoken-word podcast vocal tracks.
- **WHEN:** When setting up EQ cleanup filters for spoken-word podcast voice tracks (e.g., alongside an 80 Hz / 60 Hz rumble cut in Audacity).
- **WHY:** A low-pass filter passes low frequencies and attenuates everything above the cutoff; rolling off above 11 kHz strips upper-harmonic vocal air and presence, making voices sound like an old-timey telephone conversation instead of leaving highs intact unless specifically harsh.
- **PROOF:** Audacity multi-voice podcast workflow critique where cutting everything above 11 kHz turns dialogue into a telephone recording, whereas proper cleanup only high-passes mic boom and rumble below 60 Hz. ([source](https://sound.stackexchange.com/questions/27088/editing-mastering-workflow-for-a-podcast))

### `AUDIO-077` — podcast_dialogue_spatialization (`PRIMARY`)
- **DON'T:** DO NOT add artificial reverb or stereo panning to spoken-word voice tracks when editing and mixing a podcast.
- **WHEN:** When mixing a spoken-word podcast with multiple voice tracks and intro/outro music for conversational intelligibility.
- **WHY:** Reverb simulates a physical acoustic space that makes spoken dialogue sound artificial compared to dry radio/TV broadcast voices, while stereo panning splits speakers off-center instead of keeping a consistent mono voice image.
- **PROOF:** Radio, television, and multi-podcast production standard: broadcast dialogue uses dry mono voice tracks with no reverb or stereo panning. ([source](https://sound.stackexchange.com/questions/27088/editing-mastering-workflow-for-a-podcast))

### `AUDIO-078` — stereo_phase_vectorscope (`PRIMARY`)
- **DON'T:** NEVER judge stereo phase cancellation by inspecting a full-spectrum broadband Lissajous vectorscope plot of a complete complex mix.
- **WHEN:** When diagnosing stereo phase correlation and cancellation on a multi-instrument mix or master using a 45-degree-rotated vectorscope.
- **WHY:** Phase relationships are strictly wavelength-dependent, so in broadband audio some frequency bands are in phase while others are 90 or 180 degrees out of phase simultaneously, turning a full-mix Lissajous display into an unreadable blur that hides horizontal L=-R cancellation.
- **PROOF:** iZotope Ozone 4 vectorscope analysis showing that complex broadband content produces a messy plot because wavelength-dependent phase varies by frequency, requiring narrow-band or single-frequency inspection for horizontal (L=-R) cancellation. ([source](https://sound.stackexchange.com/questions/25725/how-to-read-and-use-a-phase-vectorscope))

### `AUDIO-079` — dynamics_expansion_vs_gating (`PRIMARY`)
- **DON'T:** NEVER deploy an outright hard noise gate to silence idle vocal breaths on tracks recorded in an ideal or characterful acoustic room.
- **WHEN:** When reducing distracting idle vocalist breaths or inter-phrase noise on tracks captured with valuable natural room ambiance.
- **WHY:** A hard gate completely mutes the signal below threshold, sucking out the attendant ambient room tone during silences and creating jarring, unnatural drop-outs that destroy track coherence compared to a downward expander.
- **PROOF:** Vocal breath-taming practice using Ableton Live's multiband expander instead of a gate so the recorded room tone/silence bed remains coherent between phrases. ([source](https://sound.stackexchange.com/questions/25270/in-which-situations-is-audio-expansion-applied-opposite-of-compressors))

### `AUDIO-080` — mastering_multiband_compression (`PRIMARY`)
- **DON'T:** NEVER rely on multiband compression in a DAW mastering chain as a substitute for fixing poor balance inside the multi-track mix.
- **WHEN:** When building a DAW mastering signal path with pre/post dynamics EQ, multiband compression, and a final limiter.
- **WHY:** Multiband compression on a summed 2-track master acts only as a coarse band-aid for localized tonal flaws (like smoothing one problematic frequency band prior to heavy EQ); using it to compensate for unbalanced mix stems compromises dynamic integrity.
- **PROOF:** DAW mastering chain breakdown (Sonitus multiband / ReaXComp before limiter) noting that multiband usage shrinks as incoming mix quality rises and is reserved mostly for smoothing a single band before heavy corrective EQ. ([source](https://sound.stackexchange.com/questions/25968/what-is-a-good-mastering-chain-to-use-in-a-daw))

### `AUDIO-081` — bass_harmonic_translation (`PRIMARY`)
- **DON'T:** NEVER limit an electronic bassline strictly to pure sine-wave sub frequencies without layering or harmonic distortion.
- **WHEN:** When designing or mixing sub-bass lines (e.g., house/EDM) that must remain audible on small consumer speakers such as laptops and phones.
- **WHY:** Small drivers like MacBook Pro laptop speakers physically roll off sub-bass fundamental frequencies; without upper harmonics created via saturation, distortion, or mid-range oscillator layering, listeners hear no bassline at all and the track sounds flat.
- **PROOF:** EDM/house bass translation failure on MacBook Pro laptop speakers where pure sine-wave sub-bass sounded punchy on monitors and headphones but vanished completely on laptop speakers until upper harmonics/saw layers were added. ([source](https://sound.stackexchange.com/questions/22219/bassline-not-audible-on-laptop-speakers))

### `AUDIO-082` — metal_kick_drum_separation (`PRIMARY`)
- **DON'T:** DO NOT let heavy rhythm guitars duplicate the kick drum's key low and click frequency pockets without carving them out and high-passing non-sub tracks.
- **WHEN:** When mixing dense rock or metal bands where the kick drum gets buried despite fader adjustments.
- **WHY:** Guitars occupying the kick's resonant body ('woof') and beater attack ('click') frequencies mask the drum in the mix, while un-high-passed low end below 30–60 Hz across all tracks muddies the sub region and steals master-out headroom.
- **PROOF:** Metal mixing diagnosis (contrasting Slipknot 'click' and Dimmu Borgir 'woof' vs Meshuggah) showing kick drums disappear until non-sub tracks are lo-cut at 30–60 Hz, guitar overlap is notched (e.g., Logic Match EQ), and a dissimilar kick sample is layered. ([source](https://sound.stackexchange.com/questions/23053/getting-the-kick-drum-to-really-come-out-in-the-mix))

### `AUDIO-083` — clipping_waveform_forensics (`PRIMARY`)
- **DON'T:** NEVER assume 'diagonal clipping' (sloped flat-tops) on a finished master waveform is a master-bus limiter bug or lossy platform encoding artifact.
- **WHEN:** When inspecting mastered commercial or self-produced waveforms exhibiting tilted flat-top peaks across CD rips and YouTube streams.
- **WHY:** Linearly summing an already clipped or hard-limited high-frequency instrument onto an unclipped low-frequency bass waveform forces the clipped flat-tops to follow the slope of the bass curve, proving the clipping occurred upstream on an individual stem rather than at the master output or transcoder.
- **PROOF:** Waveform forensic check comparing a 2002 pop CD rip against its YouTube Vevo stream: identical diagonal flat-tops occurred because a clipped high-frequency brass waveform was summed onto an unclipped triangular low-frequency bass waveform during mixing. ([source](https://sound.stackexchange.com/questions/39465/diagonal-clipping-in-recent-pop-music-productions))

### `AUDIO-084` — subsonic_vinyl_and_headroom_limits (`PRIMARY`)
- **DON'T:** NEVER leave un-attenuated sub-30 Hz or uncentered/out-of-phase extreme bass energy in a final mix bound for vinyl lacquer cutting or tight digital peak ceilings.
- **WHEN:** When finalizing a mix/master destined for vinyl pressing or maximizing headroom inside a fixed digital 0 dBFS ceiling.
- **WHY:** Extreme low frequencies carry far more energy than treble and generate large groove excursions—especially when uncentered or out of phase—throwing the playback stylus out of the vinyl groove, shrinking lacquer cut volume and side playback duration, and burning digital headroom on inaudible sub-30 Hz energy.
- **PROOF:** Vinyl cutting and digital ceiling physics: extreme/out-of-phase sub-bass throws turntable needles out of the groove, cuts lacquer volume and record-side length, and wastes digital 0 dBFS headroom below ~30 Hz. ([source](https://sound.stackexchange.com/questions/34710/why-some-people-high-pass-and-low-pass-in-final-mixing-and-why-some-dont))

### `AUDIO-085` — broadcast_master_bus_restraint (`PRIMARY`)
- **DON'T:** DO NOT apply broad corrective EQ or compression to the main output bus in a film or television mix to compensate for track-level imbalances.
- **WHEN:** When mixing dialogue, ADR, VO, and stems for television or film under strict network level and dynamic-range regulations (e.g., -10 dBFS ceiling).
- **WHY:** Piling EQ and compression onto the summed 5.1 or stereo output bus forces all mix elements to modulate each other and muddies the final program instead of isolating fixes cleanly to individual tracks and reserving the master bus for a protective peak limiter.
- **PROOF:** Broadcast television final-mix practice restricting EQ and compression to individual tracks/stems and using only a -10 dBFS peak limiter on the master bus, noting that needing more bus processing signals a broken mix and muddies the output. ([source](https://sound.stackexchange.com/questions/1984/do-you-do-any-mastering-to-your-film-mixes))

### `AUDIO-086` — red_book_cd_master_verification (`PRIMARY`)
- **DON'T:** NEVER archive or ship your sole audio master on a physical Red Book Audio CD, nor verify a burned CD against source WAVs without compensating for the 2-second Red Book pause.
- **WHEN:** When backing up final audio masters or performing bit-for-bit verification of a burned master CD prior to pressing-plant replication.
- **WHY:** Cross-interleaved Reed-Solomon code (CIRC) firmware silently corrects or interpolates low-level disc errors until damage exceeds recovery, drive mechanics themselves introduce read errors, and Red Book's mandatory 2-second pause offsets ripped sample boundaries against original WAVs unless manually aligned to exact start and end samples.
- **PROOF:** Red Book Audio CD error-checking mechanics: CIRC firmware masks low-level bit errors until read failure, CD drives/scratches corrupt bits, and Red Book's mandatory 2-second pause shifts sample alignment—making checksummed zipped CD images on redundant HDD/flash/online storage mandatory. ([source](https://sound.stackexchange.com/questions/27058/how-to-check-a-master-audio-cd-for-errors))

### `AUDIO-087` — parallel_compression (`PRIMARY`)
- **DON'T:** DO NOT judge an aux-send parallel compressor by pushing up its fader or muting/unmuting the return without loudness matching.
- **WHEN:** When blending a downward-compressed parallel aux return with an uncompressed dry track in a console or DAW.
- **WHY:** Adding the dry and compressed signals boosts sub-threshold levels by 6 dB and tapers above threshold without ever reaching 0 dB gain, creating pure upward level boost. Because louder audio sounds subjectively better, pushing or muting the aux makes it impossible to distinguish true tonal improvement from loudness bias.
- **PROOF:** Dan Worrall's PluginDoctor transfer-graph demonstration in "The Correct Way To Do Parallel Compression" showing +6 dB sub-threshold summation that never returns to zero boost. ([source](https://www.youtube.com/watch?v=NFxHKq_E3Ac))

### `AUDIO-088` — parallel_compression (`PRIMARY`)
- **DON'T:** DO NOT attempt to loudness-compensate an aux-send parallel compressor by manually feathering the dry channel fader down as you push the aux fader up.
- **WHEN:** When routing multiple source channels into a shared parallel compression aux bus or mixing in-the-box with a mouse and keyboard.
- **WHY:** Manual counter-riding of two faders cannot deliver accurate or repeatable level matching across varying gain reduction, becomes unworkable when multiple channels feed one shared parallel compressor, and is physically impossible to perform simultaneously with a mouse and keyboard.
- **PROOF:** Dan Worrall's mixing-surface analysis in "The Correct Way To Do Parallel Compression" detailing why manual dual-fader feathering fails in multi-send and mouse-and-keyboard workflows. ([source](https://www.youtube.com/watch?v=NFxHKq_E3Ac))

### `AUDIO-089` — parallel_compression (`PRIMARY`)
- **DON'T:** DO NOT dial in an inline compressor's dry/wet Mix knob before calibrating the 100%-wet makeup gain to match the dry bypass loudness.
- **WHEN:** When using a parallel-capable compressor plugin whose output/makeup gain sits prior to the dry/wet Mix control (such as the Tube-Tech CL 1B).
- **WHY:** Gain reduction makes the wet branch quieter than the dry signal; without pre-mix makeup calibration, a 12 o'clock (50%) Mix setting mostly outputs dry audio and every audible parallel ratio gets compressed into the top sliver of the Mix knob.
- **PROOF:** Dan Worrall's Tube-Tech CL 1B calibration walkthrough in "The Correct Way To Do Parallel Compression" showing uncalibrated heavy gain reduction bunching all useful Mix settings at the top of the knob. ([source](https://www.youtube.com/watch?v=NFxHKq_E3Ac))

### `AUDIO-090` — gain_staging (`PRIMARY`)
- **DON'T:** NEVER use a compressor's makeup gain as a creative mix-balance fader or rely on an output gain placed after the dry/wet Mix blend for wet calibration.
- **WHEN:** When configuring a parallel compressor plugin where you need to sweep dry/wet ratios freely while keeping bypass comparisons level-matched.
- **WHY:** If the output knob still changes volume at 100% dry, you cannot calibrate the wet branch independently to equalize 12 o'clock Mix loudness, and repurposing makeup gain for creative track balance destroys bypass level matching and forces manual re-compensation on every Mix change.
- **PROOF:** Dan Worrall's comparison of the Tube-Tech CL 1B (pre-mix output gain silent at 100% dry plus sidebar auto-level matching) against Softube's VCA compressor in "The Correct Way To Do Parallel Compression". ([source](https://www.youtube.com/watch?v=NFxHKq_E3Ac))

### `AUDIO-091` — equalization_masking (`PRIMARY`)
- **DON'T:** DO NOT try to achieve mix separation solely by boosting key frequencies on a target instrument without cutting those frequencies from competing tracks.
- **WHEN:** When multiple instruments in a summed stereo mix share overlapping spectral regions and obscure each other's parts.
- **WHY:** Because all instruments collapse into one combined stereo waveform where separation exists only as a listener's psychoacoustic parsing cue, boosting a buried part without carving overlapping frequencies out of competing instruments leaves partial ownership ambiguous and degrades clarity.
- **PROOF:** Dan Worrall's psychoacoustic clarity breakdown in "The Magic Separation Trick All The Pros Use" explaining summed-waveform partial ambiguity and subtractive frequency carving. ([source](https://www.youtube.com/watch?v=KKAzSsTmdMY))

### `AUDIO-093` — live_monitor_engineering (`PRIMARY`)
- **DON'T:** DO NOT wait for a live stage monitor wedge or fill to break into audible feedback ringing before identifying and attenuating the resonant frequency.
- **WHEN:** When dialing in monitor wedges, drum fills, or side fills on a live stage with open microphones.
- **WHY:** Waiting until a room or wedge resonance actually rings out lets destructive acoustic feedback erupt during performance; effective monitor engineering requires identifying the exact threatening frequency band before oscillation begins.
- **PROOF:** Dan Worrall's live monitor engineering account in "The Magic Separation Trick All The Pros Use" stressing pre-ring frequency identification before feedback actually breaks out. ([source](https://www.youtube.com/watch?v=KKAzSsTmdMY))

### `AUDIO-094` — live_monitor_engineering (`PRIMARY`)
- **DON'T:** DO NOT mix live monitors without first pumping pink noise through every wedge, drum fill, and side fill to verify speaker health and cabinet resonances.
- **WHEN:** When ringing out and verifying multiple monitor enclosures (wedges, drum fills, side fills) prior to a live performance.
- **WHY:** Without running pink noise against an internalized flat pink-noise reference, failed high-frequency drivers or severe box resonances (such as a wild 800 Hz drum-fill honk) remain hidden until live instruments trigger harsh tonal imbalances.
- **PROOF:** Dan Worrall's live monitor check workflow in "The Magic Separation Trick All The Pros Use" catching missing high frequencies and an 800 Hz drum-fill honk via pink noise. ([source](https://www.youtube.com/watch?v=KKAzSsTmdMY))

### `AUDIO-096` — mix_bus_processing (`PRIMARY`)
- **DON'T:** DO NOT withhold punch, energy, or bus compression from your mix bus assuming the mastering engineer can add the same energy without compromising mix balance.
- **WHEN:** When shaping macro punch and density while you still have live fader access to individual stems and tracks inside the mix session.
- **WHY:** Applying energy-boosting dynamics to a stereo master shifts relative instrument balances and forces the mastering engineer into a compromise, whereas applying those identical settings on the mix bus lets you keep all the punch while adjusting bass or snare faders to preserve balance.
- **PROOF:** Dan Worrall's demonstration in "How to (Maybe) Master Your Own Mixes" revealing his "mastering chain" was actually his mix-bus chain, allowing bass/snare fader compensation impossible on a stereo print. ([source](https://www.youtube.com/watch?v=vgtB1lYMbTU))

### `AUDIO-098` — mastering_workflow (`PRIMARY`)
- **DON'T:** DO NOT patch subtle or multi-element mix flaws using stereo mastering EQ or multiband compression tricks when you can recall the original DAW mix project.
- **WHEN:** When next-day fresh-ears listening during self-mastering uncovers complex balance or frequency issues beyond a simple global tonal tilt.
- **WHY:** Processing a summed stereo bounce affects all instruments simultaneously and forces collateral tonal compromises, wasting time on stereo workarounds when modern DAW full recall lets you fix the exact offending tracks cleanly at the source.
- **PROOF:** Dan Worrall's DAW-recall workflow in "How to (Maybe) Master Your Own Mixes" rejecting stereo mastering patches for complex flaws and reducing his actual mastering chain to just a limiter (plus occasional high shelf). ([source](https://www.youtube.com/watch?v=vgtB1lYMbTU))

### `AUDIO-099` — mixing_dynamics_high_pass_filtering (`PRIMARY`)
- **DON'T:** NEVER compress an electric guitar without placing a high-pass filter before the compressor to cut sub-100 Hz rumble.
- **WHEN:** Compressing electric guitar or mid-range tracks while mixing on 6- to 8-inch speakers without a subwoofer.
- **WHY:** Barely audible sub-100 Hz continuous hum still carries substantial signal energy into the compressor detector, triggering 3–5 dB of false gain reduction that chokes clarity and focus.
- **PROOF:** Warren Huart (Produce Like A Pro) placed a ~100 Hz high-pass filter before a compressor on electric guitar, which immediately stopped 3–5 dB of unwanted gain reduction and restored focus. ([source](https://www.youtube.com/watch?v=cJ7jfhcwkec))

### `AUDIO-100` — mixing_monitoring_low_end (`PRIMARY`)
- **DON'T:** DO NOT assume low-frequency rumble is absent from an instrument or mix just because you cannot hear it on small studio monitors.
- **WHEN:** Mixing in a small room on 6- to 8-inch (or smaller) nearfield monitors without a dedicated subwoofer.
- **WHY:** Small nearfield speakers cannot reproduce ultra-low frequencies accurately, leaving hidden sub-bass energy to accumulate across tracks, eat mix headroom, and overload downstream compression.
- **PROOF:** Warren Huart (Produce Like A Pro) notes that most home/project engineers mix in small rooms on 6–8 inch speakers without a subwoofer, hiding sub-bass hum that still adds volume to tracks like guitar. ([source](https://www.youtube.com/watch?v=cJ7jfhcwkec))

### `AUDIO-101` — mixing_master_bus_headroom (`PRIMARY`)
- **DON'T:** NEVER send unfiltered sub-20 Hz ultra-low frequencies from dance drums into a mix feeding a master bus compressor.
- **WHEN:** Mixing dance drums or low-end-heavy electronic tracks into a master bus compressor.
- **WHY:** Ultra-low sub-20 Hz energy creates low-end mud, drains headroom and energy from the mix, and drives the master bus compressor 2–3 dB harder than necessary.
- **PROOF:** Richard Furch (mix engineer for Usher and Prince), cited by Warren Huart on Produce Like A Pro, cuts everything below 20 Hz on dance drums, reducing master bus compression by 2–3 dB. ([source](https://www.youtube.com/watch?v=cJ7jfhcwkec))

### `AUDIO-102` — mixing_eq_filtering (`PRIMARY`)
- **DON'T:** DO NOT high-pass individual non-bass instruments up to 200–300 Hz or with harsh slopes when clearing sub-bass mud.
- **WHEN:** Using high-pass filters on individual instruments like electric guitar to eliminate continuous low-end hum.
- **WHY:** Cutting at 200–300 Hz removes core musical body and weight, whereas a gentle ~6 dB/octave slope rolling off toward 100 Hz removes continuous rumble cleanly without thinning the instrument.
- **PROOF:** Warren Huart (Produce Like A Pro) explicitly rejects 200–300 Hz cutoffs on individual tracks, instead applying a gentle 6 dB/octave high-pass slope approaching 100 Hz on electric guitar. ([source](https://www.youtube.com/watch?v=cJ7jfhcwkec))

### `AUDIO-103` — mixing_low_end_arrangement (`PRIMARY`)
- **DON'T:** DO NOT leave low-end frequencies unchecked on competing instruments when building a dense mix around a fat bass guitar or bass synth.
- **WHEN:** Mixing dense multi-track arrangements that feature multiple low-frequency instruments alongside a primary bass guitar or synth.
- **WHY:** Accumulated low-frequency hum and dirt from secondary tracks masks the bass fundamental, preventing the low end from locking together with clarity and perceived density.
- **PROOF:** Warren Huart (Produce Like A Pro) explains that cleaning low frequencies off individual tracks eliminates mud and gives much greater density and clarity around a fat bass guitar or bass synth. ([source](https://www.youtube.com/watch?v=cJ7jfhcwkec))

### `AUDIO-104` — studio_operations_scheduling (`PRIMARY`)
- **DON'T:** DO NOT rely on memory, verbal briefings, or assistant reminders to track client deadlines, session notes, or shoot details across projects.
- **WHEN:** Running a commercial mixing, production, lesson, and video schedule across multiple clients and deadlines, whether solo or with assistants.
- **WHY:** Production details and schedule constraints discussed verbally or left outside a single calendar are forgotten mid-session or mid-shoot, causing missing preparation and missed deliverables across concurrent projects.
- **PROOF:** Warren Huart (Produce Like A Pro) recounts missing extra video-shoot details earlier that morning and establishing the rule that every detail must go into the shared iCal/Google Calendar for both teams and solo engineers. ([source](https://www.youtube.com/watch?v=zE5Tg1Ufpzs))

### `AUDIO-109` — parallel_compression_loudness_matching (`PRIMARY`)
- **DON'T:** DO NOT evaluate parallel compression by pushing up an uncompensated aux-send fader or toggling mute on the parallel channel.
- **WHEN:** Mixing or mastering with a parallel compressor fed from an aux send before loudness-matching the wet and dry paths.
- **WHY:** Summing an uncompensated parallel copy boosts signals below the compressor threshold by +6 dB and still adds level to peaks while lifting quieter detail, creating an all-boost bias where your ears mistake raw loudness for better compression when unmuted and mistake the loudness drop for worse tone when muted.
- **PROOF:** Dan Worrall ("The Correct Way To Do Parallel Compression", part 1) demonstrating in PluginDoctor that summing dry and downwards-compressed signals yields a +6 dB low-level boost that tapers toward but never reaches 0 dB even when heavily smashed. ([source](https://www.youtube.com/watch?v=NFxHKq_E3Ac))

### `AUDIO-110` — parallel_compression_fader_routing (`PRIMARY`)
- **DON'T:** DO NOT rely on manually feathering the dry channel fader down as you push the parallel compression aux fader up to keep loudness constant.
- **WHEN:** Trying to level-match a parallel compression aux send on a console, control surface, or mouse-and-keyboard DAW session.
- **WHY:** Opposing dual-fader feathering cannot be executed accurately or repeatably by hand, becomes completely impractical once multiple source channels feed the same parallel compressor bus, and is physically impossible when mixing with a mouse and keyboard.
- **PROOF:** Dan Worrall ("The Correct Way To Do Parallel Compression", part 1) explaining why console fader feathering fails for multi-channel parallel sends and in-the-box mouse/keyboard workflows. ([source](https://www.youtube.com/watch?v=NFxHKq_E3Ac))

### `AUDIO-111` — parallel_compression_aux_calibration (`PRIMARY`)
- **DON'T:** NEVER blend a parallel compression aux bus into a mix without first soloing the parallel channel, toggling bypass, and matching wet-to-dry loudness with makeup gain.
- **WHEN:** Setting up an aux-send parallel compression channel in a DAW before balancing the parallel return fader into the mix.
- **WHY:** Skipping the solo-and-bypass loudness match leaves the compressed return at an arbitrary gain relative to the dry signal, ruining repeatable blend calibration and invalidating subsequent bypass checks because level jumps mask real dynamic changes.
- **PROOF:** Dan Worrall ("The Correct Way To Do Parallel Compression", part 2) detailing his workflow of soloing the aux compression channel, bypassing the compressor, and setting makeup gain to loudness-match dry and wet signals first. ([source](https://www.youtube.com/watch?v=NFxHKq_E3Ac))

### `AUDIO-114` — parallel_compression_gain_staging (`PRIMARY`)
- **DON'T:** NEVER treat a compressor's makeup gain knob as a creative balance control or adjust it to set the wet/dry ratio after dialing in parallel compression.
- **WHEN:** Calibrating a properly wired compressor plugin's makeup gain alongside its dry/wet mix control.
- **WHY:** Makeup gain has a single objective function—compensating loudness lost to compression at 100% wet; using it to balance wet vs. dry uncalibrates the equal-loudness 12:00 midpoint on the mix knob and forces constant level chasing instead of letting faders or the mix knob set balance.
- **PROOF:** Dan Worrall ("The Correct Way To Do Parallel Compression", part 2) showing that setting Tube-Tech CL 1B makeup gain at 100% wet automatically calibrates the 12:00 mix setting to equal dry/wet loudness across extreme or gentle blends. ([source](https://www.youtube.com/watch?v=NFxHKq_E3Ac))

### `AUDIO-116` — parallel_eq_routing (`PRIMARY`)
- **DON'T:** DO NOT bus a track to a standalone parallel EQ channel with no dynamics processing expecting unique tone-shaping behavior unavailable from an inline channel EQ.
- **WHEN:** Deciding whether to insert an EQ directly on a channel or split dry and EQ-only paths in parallel during mixing.
- **WHY:** Unlike parallel compression, parallel EQ does not fundamentally alter dynamic transfer behavior—it only scales down boost/cut magnitude while slightly narrowing bell Q or nudging shelf corners, adding -6 dB gain compensation and routing clutter for zero sonic benefit over inline EQ.
- **PROOF:** Dan Worrall ("F**k Tha Phase Police: Use Parallel EQ", part 2) comparing parallel summed bell and shelf curves (-6 dB compensated) against inline channel EQ and advising against standalone parallel-only EQ buses. ([source](https://www.youtube.com/watch?v=RL4KDVFlkUg))

### `AUDIO-123` — playback_source_gain_staging (`PRIMARY`)
- **DON'T:** DO NOT leave consumer or playback devices such as smartphones, laptops, or DJ turntables at low output volume when patching into a sound system; start source outputs around 80%.
- **WHEN:** Connecting external playback sources like phones, laptops, or DJ decks as the first gain stage into a mixer or audio interface.
- **WHY:** Starting with a starved output level from the playback source forces you to apply excessive makeup gain at downstream preamps and faders, needlessly amplifying noise along the rest of the signal chain.
- **PROOF:** Audio University (Kyle), 'Gain Staging Secrets Every Great Audio Engineer Understands!' — notes that setting smartphones, laptops, and DJ turntables to about 80% output at the first stage prevents having to over-boost gain down the line. ([source](https://www.youtube.com/watch?v=TCBHysRV4vs))

### `AUDIO-124` — daw_session_gain_staging (`PRIMARY`)
- **DON'T:** DO NOT begin a new DAW mix by pushing or pulling channel faders off unity to fix hot or quiet recordings; trim each track via region gain or a Trim plugin to roughly -12 dBFS with faders at unity first.
- **WHEN:** Setting up initial gain structure in a new DAW mixing session with imported tracks recorded at inconsistent or overly hot levels.
- **WHY:** Skipping initial clip or trim staging forces channel faders away from unity and leaves insufficient headroom once tracks sum together, causing mixes to run out of headroom and clip the master bus.
- **PROOF:** Audio University (Kyle), 'Gain Staging Secrets Every Great Audio Engineer Understands!' — states this setup step is where '90% of mixes go wrong' and demonstrates normalizing track inputs to -12 dBFS via region gain or a Trim plugin while keeping all track faders at unity. ([source](https://www.youtube.com/watch?v=TCBHysRV4vs))

### `AUDIO-125` — master_fader_monitoring_control (`PRIMARY`)
- **DON'T:** DO NOT use the console or DAW master fader as your room or PA volume control; leave the master fader at unity (0 dB) and adjust loudness with the interface monitor knob or power amplifier.
- **WHEN:** Adjusting speaker playback loudness in a studio control room or live venue while keeping internal mix gain structure intact.
- **WHY:** Pulling down or pushing up the master fader alters the internal gain structure of the mix bus relative to channel and bus faders rather than cleanly attenuating the final monitoring or amplifier stage.
- **PROOF:** Audio University (Kyle), 'Gain Staging Secrets Every Great Audio Engineer Understands!' — explicitly warns against using the master fader as system output volume, recommending keeping it at unity and using the monitor knob or amplifier level control instead. ([source](https://www.youtube.com/watch?v=TCBHysRV4vs))

### `AUDIO-129` — monitor_eq_ringing_out (`PRIMARY`)
- **DON'T:** DO NOT cut seven, eight, or more frequencies on a graphic EQ when ringing out stage monitors; stop after roughly six cuts (first five at -6 dB, next couple at -3 dB) and reduce preamp gain by 6 dB.
- **WHEN:** Ringing out stage monitor wedges with a graphic equalizer prior to a live performance to increase gain before feedback.
- **WHY:** Carving out seven or more resonant frequencies turns the EQ into an overall level cut that hollows out and degrades the tone and frequency balance of the wedge instead of leaving a clean, usable monitor mix.
- **PROOF:** Audio University (Kyle), 'How To Eliminate Microphone Feedback | 5 Must-Know Tips' — details the 6-cut ring-out limit (five cuts at -6 dB, next few at -3 dB, then -6 dB preamp) and warns that removing 7-8+ frequencies just turns everything down and ruins frequency balance. ([source](https://www.youtube.com/watch?v=z2ceO8D_MUw))

### `AUDIO-130` — monitor_ringout_gain_sequence (`PRIMARY`)
- **DON'T:** DO NOT begin ringing out a stage monitor wedge with the microphone preamp gain already turned up; start with the vocal preamp at minimum, set the nearest monitor aux send to 0 dB unity, and bring the preamp up slowly.
- **WHEN:** Performing pre-show monitor ring-out on a live console before vocalists take the stage.
- **WHY:** Starting with high preamp gain risks immediate, uncontrolled howling as soon as the monitor send is opened, whereas starting at minimum preamp with the aux send at 0 dB lets you catch and attenuate the first six feedback frequencies cleanly.
- **PROOF:** Audio University (Kyle), 'How To Eliminate Microphone Feedback | 5 Must-Know Tips' — walks through starting ring-out with the vocal preamp as low as possible and the aux send at 0 dB unity before slowly raising preamp gain to catch the first feedback frequencies. ([source](https://www.youtube.com/watch?v=z2ceO8D_MUw))

### `AUDIO-131` — live_monitor_preamp_staging (`PRIMARY`)
- **DON'T:** DO NOT set live sound microphone preamp gains high upfront like a studio session; set aux master faders and each performer's own aux send to 0 dB unity first, then set preamp gain solely for what that player needs.
- **WHEN:** Dialing in preamp gains and wedge monitor mixes on a live mixing console with multiple musicians sharing stage wedges.
- **WHY:** Cranking preamp gain high only to send a tiny sliver on the aux knob creates unnecessary amplification in the monitor chain and burns headroom before feedback, whereas matching preamp gain to the player's own 0 dB unity send minimizes wasted gain.
- **PROOF:** Audio University (Kyle), 'How To Eliminate Microphone Feedback | 5 Must-Know Tips' — contrasts studio vs live monitor gain staging, advising setting aux masters and each player's own kick/guitar aux send to 0 dB unity first so preamp gain isn't wasted only to be turned down on the aux knob. ([source](https://www.youtube.com/watch?v=z2ceO8D_MUw))

### `AUDIO-133` — alibaba_supplier_vetting (`PRIMARY`)
- **DON'T:** NEVER search for Alibaba suppliers without first enabling both the Verified Suppliers and Trade Assurance filters (or Verified Suppliers Pro for 5+ years operating history).
- **WHEN:** When running initial product-sourcing searches in the Alibaba supplier directory.
- **WHY:** Alibaba is an uncurated directory rather than a direct retailer; leaving Verified Suppliers unchecked exposes you to random middlemen operating out of a garage without verified factory floors, legal business documents, or real export capabilities.
- **PROOF:** MyWifeQuitHerJob Ecommerce Channel (Steve Chou) Alibaba sourcing walkthrough warning that unverified search results can be a random person selling out of a garage, whereas Verified Suppliers provide third-party on-site checks, factory floor photos, and legal business document verification. ([source](https://www.youtube.com/watch?v=iUZlwfdwKmY))

### `AUDIO-134` — alibaba_quality_inspection (`PRIMARY`)
- **DON'T:** DO NOT rely on Alibaba Trade Assurance to refund a defective bulk shipment; ALWAYS hire a third-party inspector in China (~$300) before releasing final payment.
- **WHEN:** When placing a bulk production order—especially a first run or rush holiday order—with a new Alibaba supplier after approving a sample.
- **WHY:** Trade Assurance only covers outright fraud or non-delivery, not quality mismatches against your approved sample; Alibaba will mediate the dispute but refuse a refund once substandard goods ship, costing you thousands while a ~$300 pre-shipment inspection stops payment before dispatch.
- **PROOF:** MyWifeQuitHerJob Ecommerce Channel (Steve Chou) case of a student rushing a holiday order with a new supplier after approving a great sample: the bulk shipment arrived completely different, Trade Assurance refused a refund, whereas a ~$300 inspector catches defects before the supplier is paid. ([source](https://www.youtube.com/watch?v=iUZlwfdwKmY))

### `AUDIO-135` — alibaba_counterfeit_compliance (`PRIMARY`)
- **DON'T:** NEVER buy third-party branded merchandise (such as Disney-licensed products) from an Alibaba supplier, even if the seller carries Verified Supplier status.
- **WHEN:** When browsing Alibaba supplier catalogs offering recognizable trademarked or licensed brand goods at factory-direct prices.
- **WHY:** Alibaba verification checks factory existence rather than IP licensing rights; unscrupulous suppliers routinely list unauthorized counterfeit stock that customs authorities seize at the border, wiping out your entire shipment and capital.
- **PROOF:** MyWifeQuitHerJob Ecommerce Channel (Steve Chou) report of a student who bought Disney-branded products from an Alibaba supplier assuming they were legitimate, only to have the entire shipment seized at the border as counterfeit goods. ([source](https://www.youtube.com/watch?v=iUZlwfdwKmY))

### `AUDIO-136` — alibaba_payment_escrow (`PRIMARY`)
- **DON'T:** NEVER pay an Alibaba supplier via Western Union, and DO NOT use direct wire transfer when Trade Assurance, PayPal, or credit card protection is available.
- **WHEN:** When funding initial production deposits (typically 30% down) or completion balances (70% upon finish) with a new overseas factory.
- **WHY:** Western Union and direct wire transfers provide zero chargeback or escrow recourse once money leaves your account, leaving you helpless if the factory ghosts or ships garbage, whereas Trade Assurance, PayPal, and credit cards preserve dispute leverage.
- **PROOF:** MyWifeQuitHerJob Ecommerce Channel (Steve Chou) ranking of Alibaba payment methods from Trade Assurance (safest) and PayPal/credit card (disputable despite passed-on fees) down to wire transfer and Western Union (least safe). ([source](https://www.youtube.com/watch?v=iUZlwfdwKmY))

### `AUDIO-138` — alibaba_sample_verification (`PRIMARY`)
- **DON'T:** NEVER place a bulk manufacturing order on Alibaba without first purchasing and approving a physical sample from that factory.
- **WHEN:** When moving forward with an Alibaba supplier after receiving acceptable 500/1,000/5,000-unit quotes, lead times, and MOQs.
- **WHY:** Skipping a physical sample leaves you blind to actual production quality and deprives your China-based inspector of a concrete golden-sample reference to verify bulk units against before they leave the factory.
- **PROOF:** MyWifeQuitHerJob Ecommerce Channel (Steve Chou) sourcing workflow emphasizing buying a sample first both to verify real product quality and to give your China-based inspector a concrete reference standard. ([source](https://www.youtube.com/watch?v=iUZlwfdwKmY))

### `AUDIO-139` — ecommerce_freight_forwarding (`PRIMARY`)
- **DON'T:** DO NOT rely on your Chinese supplier's shipping agent for international ocean freight instead of hiring your own independent freight forwarder.
- **WHEN:** When arranging shipping from a Chinese factory to your warehouse or home address during bulk production.
- **WHY:** Factory-arranged shipping only feels seamless when transit goes smoothly; when a vessel accident, container damage, or port disruption occurs, language barriers and poor communication leave you blind without timely tracking or recovery updates.
- **PROOF:** MyWifeQuitHerJob Ecommerce Channel (Steve Chou) sea-freight incident where their cargo ship had an accident at sea damaging multiple containers, and their own freight forwarder kept them updated throughout whereas a factory shipping agent would have failed behind a language barrier. ([source](https://www.youtube.com/watch?v=iUZlwfdwKmY))

### `AUDIO-140` — china_manufacturing_ip_protection (`PRIMARY`)
- **DON'T:** DO NOT depend on an overseas NNN (non-disclosure, non-use, non-circumvention) agreement to stop Chinese factory IP theft; register domestic copyrights in your selling market instead.
- **WHEN:** When sharing custom product designs with Alibaba manufacturers and defending against copycat listings on Amazon or eBay.
- **WHY:** NNN contracts are practically impossible to enforce inside China, creating a false sense of security; real IP protection requires registering copyrights in your destination country so marketplaces like Amazon will execute listing takedowns against copycats.
- **PROOF:** MyWifeQuitHerJob Ecommerce Channel (Steve Chou) IP protection breakdown explaining that NNN contracts are nearly impossible to enforce in China, recommending written email commitments plus domestic copyright registration for Amazon and eBay listing takedowns. ([source](https://www.youtube.com/watch?v=iUZlwfdwKmY))

### `AUDIO-141` — alibaba_price_vs_quality_spec (`PRIMARY`)
- **DON'T:** NEVER negotiate a unit-price discount on a repeat bulk order without explicitly documenting and locking every material and quality specification in writing.
- **WHEN:** When scaling order volume (e.g., 20x your initial run) with an existing Alibaba supplier and negotiating down the unit price.
- **WHY:** Factories commonly absorb a negotiated price cut by quietly substituting thinner materials or cutting corners while assuming you accept lower specs—turning an entire large bulk order into unsellable defective merchandise.
- **PROOF:** MyWifeQuitHerJob Ecommerce Channel (Steve Chou) own handkerchief sourcing failure where orders grew 20x, they negotiated a lower price assuming identical quality, and the supplier shipped fabric so thin the handkerchiefs were unsellable. ([source](https://www.youtube.com/watch?v=iUZlwfdwKmY))

### `AUDIO-142` — alibaba_compliance_auditing (`PRIMARY`)
- **DON'T:** DO NOT trust self-reported Alibaba factory profiles for ethical or quality compliance; verify third-party audit certifications (ISO 14001, SA8000, BSCI) or visit physically.
- **WHEN:** When vetting Alibaba Verified Suppliers for manufacturing quality standards and labor/safety compliance (child labor, forced labor, health and safety).
- **WHY:** Without verified third-party audit certifications or an in-person factory visit, online profiles cannot confirm actual factory-floor working conditions or environmental/safety compliance, leaving your brand exposed to unethical or unsafe supply chains.
- **PROOF:** MyWifeQuitHerJob Ecommerce Channel (Steve Chou) supplier compliance guide noting that outside checking for certifications (transcribed as bcsi, ISO 14001, sa8000) or visiting the factory physically, buyers cannot verify working conditions or quality standards. ([source](https://www.youtube.com/watch?v=iUZlwfdwKmY))

### `AUDIO-143` — alibaba_moq_tier_matching (`PRIMARY`)
- **DON'T:** DO NOT pursue Alibaba suppliers whose baseline MOQ is orders of magnitude above your order size (e.g., 100,000-unit Walmart-tier factories for a 200-unit launch).
- **WHEN:** When qualifying Alibaba manufacturers and comparing quoted minimum order quantities against your actual initial purchase budget.
- **WHY:** Although MOQs can be negotiated moderately downward, factories are sized for specific buyer tiers; an enterprise supplier built around 100,000-unit runs is structurally out of a small seller's league and will not economically service small batches.
- **PROOF:** MyWifeQuitHerJob Ecommerce Channel (Steve Chou) experience accidentally contacting a Walmart supplier requiring a 100,000-unit minimum order quantity compared to his first supplier who worked with a 200-piece MOQ. ([source](https://www.youtube.com/watch?v=iUZlwfdwKmY))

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

## Tier B — Behavioral, Cognitive & Social Mechanics (11)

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

### `AUDIO-074` — monitor_spl_and_ear_fatigue (`PRIMARY`)
- **DON'T:** NEVER mix or master continuously at high studio monitor SPL without dropping the control-room volume to barely audible levels for balance checks.
- **WHEN:** During extended mixing or mastering sessions on nearfield studio monitors targeting general consumer playback levels.
- **WHY:** Normal hearing rapidly adapts to high ambient SPL and fatigues faster, creating an illusory emotional impact at loud volumes that tricks you into repeatedly turning up the knob while hiding level imbalances that fail at moderate listening levels.
- **PROOF:** Studio monitor mixing practice on M-Audio BX8 monitors showing that cranking volume induces rapid ear fatigue and auditory adaptation while barely audible playback exposes unintentionally loud channels. ([source](https://sound.stackexchange.com/questions/25900/what-is-the-best-volume-to-work-with-studio-monitors))

### `AUDIO-092` — ear_training_monitoring (`PRIMARY`)
- **DON'T:** NEVER leave an EQ boost or cut static while judging whether a frequency band sounds excessive or deficient in an instrument or mix.
- **WHEN:** When auditioning narrow or broad frequency bands (such as 100 Hz, 500 Hz, or 1 kHz) to decide on corrective EQ moves.
- **WHY:** Auditory adaptation rapidly acclimates your ears to a static tonal shift, causing the boost or cut to sound normal and masking whether the frequency is actually over- or under-represented unless you alternate between boosting and cutting.
- **PROOF:** Dan Worrall's ear-training protocol in "The Magic Separation Trick All The Pros Use" requiring alternation between cuts and boosts so ears do not adapt and stop hearing changes. ([source](https://www.youtube.com/watch?v=KKAzSsTmdMY))

### `AUDIO-095` — mastering_workflow (`PRIMARY`)
- **DON'T:** DO NOT treat heavy mix-bus limiting, clipping, or OTT chains dialed in during your mixdown session as mastering simply because they hit release LUFS.
- **WHEN:** When working digitally where mix bounces and final distributor masters share identical WAV sample rates and bit depths.
- **WHY:** Because physical-format conversion barriers no longer enforce a separate mastering stage, calling an in-session -2 LUFS mix-bus chain "mastered" eliminates the fresh-ears temporal separation needed to verify whether the track is genuinely ready for release.
- **PROOF:** Dan Worrall's mix-vs-master distinction in "How to (Maybe) Master Your Own Mixes" showing a mix bounced through three OTTs and two Pro-Ls at -2 LUFS integrated remains a mix until next-day fresh-ears review. ([source](https://www.youtube.com/watch?v=vgtB1lYMbTU))

### `AUDIO-097` — mastering_workflow (`PRIMARY`)
- **DON'T:** DO NOT bounce your own mix and attempt to master it on the same day in the same studio without stepping away until at least the next day.
- **WHEN:** When self-mastering your own mix using the same monitors, room acoustics, and auditory system used during mixdown.
- **WHY:** Monitoring through identical speakers and room acoustics with the same fatigued ears and brain supplies zero fresh perspective, leaving you deaf to balance and tonal errors that only become obvious on another day with fresh ears.
- **PROOF:** Dan Worrall's self-mastering rule in "How to (Maybe) Master Your Own Mixes" stating that same-room/same-monitor self-mastering yields new perspective only on another day with fresh ears. ([source](https://www.youtube.com/watch?v=vgtB1lYMbTU))

### `AUDIO-132` — performer_mic_technique_feedback (`PRIMARY`)
- **DON'T:** DO NOT try to solve low vocal level from a singer standing far off-mic by simply cranking channel gain; require close microphone proximity to the sound source.
- **WHEN:** Live vocal reinforcement on stage when a performer pulls back or sings at a distance from a directional microphone.
- **WHY:** Every step the vocalist takes away from the capsule forces you to add more gain to achieve usable volume, narrowing the margin between the singer's voice and monitor or PA bleed at the mic until feedback occurs.
- **PROOF:** Audio University (Kyle), 'How To Eliminate Microphone Feedback | 5 Must-Know Tips' — explains that the further a vocalist is from their microphone, the more gain is needed to get adequate level, directly raising feedback risk compared to close mic technique. ([source](https://www.youtube.com/watch?v=z2ceO8D_MUw))

### `AUDIO-137` — alibaba_supplier_negotiation (`PRIMARY`)
- **DON'T:** NEVER admit to an Alibaba supplier that it is your first time importing or that you need handholding during initial outreach.
- **WHEN:** When sending initial RFQ emails to Alibaba factories asking for unit pricing across 500, 1,000, and 5,000 quantities, lead times, and MOQs.
- **WHY:** Factories evaluate buyer credibility from tone and specificity; signaling inexperience or needing handholding erodes buyer respect, leading suppliers to deprioritize your quotes, ignore inquiries, or quote unfavorable terms.
- **PROOF:** MyWifeQuitHerJob Ecommerce Channel (Steve Chou) supplier-communication rule and RFQ script requesting 500, 1,000, and 5,000-unit pricing, catalogs, lead times, and MOQs to project confidence and earn buyer respect. ([source](https://www.youtube.com/watch?v=iUZlwfdwKmY))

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
