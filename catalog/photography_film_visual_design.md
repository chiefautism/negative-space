# Cinematography, Photography, Color & Data Viz — Negative-Space Constraints (`40` verified)

> 180-degree rule, rolling shutter, moiré, metamerism, colorblind UI & misleading axes  
> **Compressed constraints:** `40` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (21)

### `VIS-001` — camera_optics
- **DON'T:** DO NOT image sharp dark-to-bright luminance boundaries through uncorrected dispersive refractive lens elements.
- **WHEN (Context/Regime):** Scenes containing high-contrast edges between dark and bright regions captured with transparent refractive optics.
- **WHY IT BREAKS:** Because lens refractive index decreases with increasing wavelength, different colors focus at different focal distances or magnifications, producing color or purple fringes along high-contrast boundaries.
- **PROOF:** Axial and lateral chromatic aberration (purple/color fringing) ([source](https://en.wikipedia.org/wiki/Chromatic_aberration))

### `VIS-002` — cinematography_anamorphic
- **DON'T:** DO NOT project or deliver horizontally squeezed anamorphic capture without the complementary expansion optics or desqueeze step.
- **WHEN (Context/Regime):** Projecting or displaying widescreen images captured onto narrower film gauges or digital sensors through cylindrical anamorphic taking lenses.
- **WHY IT BREAKS:** Because cylindrical lenses horizontally compress the image onto the full frame height during recording, omitting the complementary expansion step leaves the projected widescreen image horizontally squeezed.
- **PROOF:** Un-expanded cylindrical anamorphic horizontal squeeze distortion. ([source](https://en.wikipedia.org/wiki/Anamorphic_format))

### `VIS-003` — color_accessibility
- **DON'T:** DO NOT rely solely on red-versus-green color distinctions to encode critical information in charts or interfaces.
- **WHEN (Context/Regime):** Visual communications, charts, or UIs viewed by general male/female or aging populations.
- **WHY IT BREAKS:** X-linked congenital red-green deficiency (protan/deutan) affects up to 1 in 12 males (8%) and 1 in 200 females (0.5%), and age, optic-nerve damage, or medication toxicity further degrade cone discrimination, rendering red-green differences indistinguishable.
- **PROOF:** Congenital X-linked red-green CVD (protan/deutan 8% male prevalence) ([source](https://en.wikipedia.org/wiki/Color_blindness))

### `VIS-004` — color_accessibility
- **DON'T:** DO NOT treat color-blind corrective glasses as restoring normal trichromatic vision or qualifying CVD individuals for color-critical roles.
- **WHEN (Context/Regime):** Accommodating or screening personnel for safety-critical careers (aircraft pilots, train drivers, police, firefighters, armed forces).
- **WHY IT BREAKS:** Color-blind glasses only aid certain red-green tasks and never grant normal color vision or the ability to see new colors, leaving underlying cone deficiencies intact on diagnostic tests like Ishihara.
- **PROOF:** Ishihara screening / occupational CVD ineligibility ([source](https://en.wikipedia.org/wiki/Color_blindness))

### `VIS-005` — color_quantization
- **DON'T:** NEVER attempt to fix colour banding by blurring an image at the same or lower bits-per-pixel (BPP) bit depth.
- **WHEN (Context/Regime):** Post-processing an image showing posterised gradient steps without first increasing its bits per pixel (BPP) above the original image.
- **WHY IT BREAKS:** Colour banding arises from pixel values rounding to discrete presentation levels; blurring at the same BPP cannot introduce finer colour levels and can actually produce or worsen banding across large blurred gradients unless BPP is increased or dithering is applied.
- **PROOF:** Quantization-limited colour banding and Mach bands persistence under same-BPP blurring. ([source](https://en.wikipedia.org/wiki/Colour_banding))

### `VIS-006` — color_quantization
- **DON'T:** DO NOT render gradual tonal gradients (sunsets, dawns, clear blue skies) or heavy blurs in 8-bit-per-channel or 4–8 BPP modes without dithering or higher bit depth.
- **WHEN (Context/Regime):** Rendering smooth gradients or heavily blurred regions in 24-bit colour (8 bits per channel in Rec. 709 or sRGB) or 4–8 BPP (16–256 colour) formats.
- **WHY IT BREAKS:** Rounding pixels to the nearest discrete digital level creates sharp borders between large adjacent uniform colour bands, and the eye's Mach bands effect exaggerates the visible step contrast between those levels.
- **PROOF:** Digital colour banding exaggerated by the human visual Mach bands effect. ([source](https://en.wikipedia.org/wiki/Colour_banding))

### `VIS-007` — color_reproduction
- **DON'T:** NEVER display raw film or electronic sensor RGB captures without transforming them through color balance for the target display and viewing environment.
- **WHEN (Context/Regime):** Transferring acquired film or digital sensor image data to an electronic display or print under viewing conditions different from capture.
- **WHY IT BREAKS:** Camera acquisition sensors do not match human eye sensors, display media have distinct reproduction properties, and ambient display illumination differs from capture lighting—causing neutral greys/whites and colors to render inaccurately unless transformed.
- **PROOF:** Sensor-to-human-eye spectral mismatch and acquisition-vs-display ambient viewing white-balance distortion. ([source](https://en.wikipedia.org/wiki/Color_balance))

### `VIS-008` — color_science
- **DON'T:** DO NOT target colors outside an output device's convex trichromatic gamut triangle during grading or print preparation.
- **WHEN (Context/Regime):** Translating scenes or working color spaces onto a specific printer or display output device.
- **WHY IT BREAKS:** An output device can only accurately reproduce colors lying within its own convex gamut set; colors outside that device's representable triangle cannot be reproduced accurately.
- **PROOF:** Out-of-gamut color reproduction failure ([source](https://en.wikipedia.org/wiki/Gamut))

### `VIS-009` — color_science
- **DON'T:** DO NOT infer identical spectral power distributions from a perceptual human color match (equal tristimulus values).
- **WHEN (Context/Regime):** Matching samples, illuminants, or colorants where full wavelength composition matters beyond a single human visual comparison.
- **WHY IT BREAKS:** Most human eyes have only three cone types that integrate cumulative energy across broad wavelength bands into three tristimulus values, allowing completely different spectral power distributions (metamers) to produce identical receptor responses.
- **PROOF:** Trichromatic metamerism (non-unique spectral power distribution mapping) ([source](https://en.wikipedia.org/wiki/Metamerism_%28color%29))

### `VIS-010` — digital_imaging
- **DON'T:** DO NOT discard RAW sensor data in favor of camera-processed or color-space-converted files when highlights or shadows approach representable bounds.
- **WHEN (Context/Regime):** Digital capture or scanning of scenes whose intensities approach sensor or target color-space limits.
- **WHY IT BREAKS:** Internal camera processing and color-space conversions can clip intensities outside representable bounds into uniform min/max flat regions with zero detail; without RAW sensor data, that clipped detail cannot be recovered.
- **PROOF:** In-camera processing and color-space conversion clipping ([source](https://en.wikipedia.org/wiki/Clipping_%28photography%29))

### `VIS-011` — digital_imaging
- **DON'T:** DO NOT allow any individual color channel to exceed representable minimum or maximum intensity bounds during capture or editing.
- **WHEN (Context/Regime):** Capturing or post-processing saturated colored subjects near peak or floor intensity limits.
- **WHY IT BREAKS:** Color images can clip in individual color channels independently, flattening that channel into a uniform extreme while unclipped channels vary, corrupting overall color reproduction.
- **PROOF:** Single-channel color clipping distortion ([source](https://en.wikipedia.org/wiki/Clipping_%28photography%29))

### `VIS-012` — digital_imaging_optics
- **DON'T:** DO NOT photograph subjects with fine periodic or ruled patterns at a pitch or angle slightly mismatched to the camera sensor grid.
- **WHEN (Context/Regime):** Digital photography or television capture of objects bearing fine repeating patterns over a discrete array of light sensors.
- **WHY IT BREAKS:** When two similar periodic patterns are displaced, rotated, or differ slightly in pitch rather than being completely identical, spatial wave interference between the object pattern and light-sensor geometry generates unwanted large-scale moiré fringes.
- **PROOF:** Digital photography and television optical moiré interference pattern (wave-interference beat artifact). ([source](https://en.wikipedia.org/wiki/Moir%C3%A9_pattern))

### `VIS-013` — lighting_colorimetry
- **DON'T:** DO NOT rely on Kelvin color temperature or correlated color temperature to specify or match green or purple light sources.
- **WHEN (Context/Regime):** Measuring, specifying, or color-matching narrow-band or non-blackbody emitters such as green or purple lights.
- **WHY IT BREAKS:** Color temperature is defined by matching an idealized blackbody emitter (spanning red, orange, yellow, white, and bluish white); although correlated color temperature extends mathematically to any visible light, values for green or purple light carry practically no useful color information.
- **PROOF:** Blackbody emission range boundary of Kelvin color temperature and correlated color temperature (CCT). ([source](https://en.wikipedia.org/wiki/Color_temperature))

### `VIS-014` — lighting_colorimetry
- **DON'T:** DO NOT equate a light source's Kelvin color temperature with its physical operating temperature.
- **WHEN (Context/Regime):** Interpreting Kelvin (K) color ratings on lighting fixtures for thermal or physical emitter analysis.
- **WHY IT BREAKS:** The color temperature scale describes solely the chromatic appearance of emitted light compared to an idealized blackbody radiator; the actual physical source often operates at a very different and much lower temperature.
- **PROOF:** Chromaticity-only Kelvin scale vs. physical emitter temperature divergence. ([source](https://en.wikipedia.org/wiki/Color_temperature))

### `VIS-015` — print_reproduction
- **DON'T:** DO NOT overlay a halftone printing dot pattern onto an image containing a similar periodic pattern without matching or decoupling pitch and rotation.
- **WHEN (Context/Regime):** Printing screened dot matrices over images containing existing fine ruled or periodic structures.
- **WHY IT BREAKS:** Partial occlusion of the underlying pattern by the printed dot matrix at a displaced, rotated, or slightly different pitch creates large-scale wave interference fringes across the printed output.
- **PROOF:** Print halftone dot-grid moiré interference fringe artifact. ([source](https://en.wikipedia.org/wiki/Moir%C3%A9_pattern))

### `VIS-016` — sensor_shutter_physics
- **DON'T:** NEVER use an electronic or mechanical rolling-shutter CMOS sensor to capture fast-moving objects when instantaneous frame geometry is required.
- **WHEN (Context/Regime):** Still or video capture of fast-moving subjects on consumer CMOS cameras that scan vertically, horizontally, or rotationally across the frame.
- **WHY IT BREAKS:** Different regions of the frame are recorded at different instants during the scan, yet playback displays the entire frame simultaneously as a single instant, producing predictable geometric distortions of moving objects.
- **PROOF:** CMOS rolling shutter temporal-scan distortion (avoided by global-shutter CCD or global-shutter CMOS sensors). ([source](https://en.wikipedia.org/wiki/Rolling_shutter))

### `VIS-017` — sensor_shutter_physics
- **DON'T:** NEVER image rapid flashes of light or strobes using a rolling-shutter camera.
- **WHEN (Context/Regime):** Still or video imaging under fast-flashing illumination using an electronic or mechanical rolling shutter rather than a global shutter.
- **WHY IT BREAKS:** Because pixels across the sensor are scanned sequentially rather than exposed at a single relative instant, a rapid light flash illuminates only the scanlines active during the flash, distorting the frame.
- **PROOF:** Rolling shutter partial-frame flash artifact on sequential-scan sensors. ([source](https://en.wikipedia.org/wiki/Rolling_shutter))

### `VIS-018` — virtual_reality_ergonomics
- **DON'T:** NEVER deploy virtual reality environments with low frame rates or perceptible input lag.
- **WHEN (Context/Regime):** Interactive virtual environment exposure where rendering frame cadence drops or user input response lags behind motion.
- **WHY IT BREAKS:** Low frame rates and input lag disrupt visual-motion coherence in the virtual environment, inducing VR sickness symptoms including eye strain, headache, nausea, vomiting, sweating, pallor, postural instability, and disorientation.
- **PROOF:** Virtual reality sickness (VR sickness) triggered by low frame rate and input lag. ([source](https://en.wikipedia.org/wiki/Virtual_reality_sickness))

### `VIS-019` — virtual_reality_ergonomics
- **DON'T:** DO NOT ignore vergence-accommodation conflict in stereoscopic virtual reality displays.
- **WHEN (Context/Regime):** Viewing stereoscopic virtual environments at fixed display focal planes while simulated objects span varying depths.
- **WHY IT BREAKS:** Mismatched eye vergence and optical accommodation cues strain the visual system and trigger VR sickness symptoms such as eye strain, headache, nausea, and disorientation.
- **PROOF:** Vergence-accommodation conflict (VAC) driver of virtual reality sickness. ([source](https://en.wikipedia.org/wiki/Virtual_reality_sickness))

### `VIS-020` — virtual_reality_ergonomics
- **DON'T:** DO NOT induce visually perceived self-motion in a stationary VR user without mitigating disorientation.
- **WHEN (Context/Regime):** Exposing a physically stationary user to visually induced perception of self-motion inside a virtual environment.
- **WHY IT BREAKS:** VR does not require real self-motion to trigger motion-sickness physiology; visually induced self-motion provokes disorientation, stomach awareness, nausea, retching, and postural instability.
- **PROOF:** Visually induced self-motion VR sickness (characterized by disorientation, distinct from oculomotor-dominant non-VR simulator sickness). ([source](https://en.wikipedia.org/wiki/Virtual_reality_sickness))

### `VIS-021` — visual_psychophysics
- **DON'T:** DO NOT calibrate display or lighting flicker-fusion thresholds using a single fixed frequency across all intensities, wavelengths, and retinal positions.
- **WHEN (Context/Regime):** Evaluating time-variant light modulation across varying brightness, modulation depth, wavelength, peripheral vs. foveal viewing, adaptation state, or observer age/fatigue.
- **WHY IT BREAKS:** Flicker detectability shifts with seven distinct parameters (modulation frequency, modulation depth, mean/peak intensity, wavelength, retinal photoreceptor distribution, light/dark adaptation, and age/sex/fatigue), so a rate steady under one condition flickers under another.
- **PROOF:** Critical flicker frequency (CFF) 7-parameter dependence ([source](https://en.wikipedia.org/wiki/Flicker_fusion_threshold))

## Tier A — Repeated Empirical Failure Modes & Postmortems (16)

### `VIS-022` — camera_optics
- **DON'T:** DO NOT aim multi-element zoom lenses toward the Sun or bright light sources without a lens hood or shade.
- **WHEN (Context/Regime):** Outdoor or backlit photography/cinematography with the Sun or bright lights in or near the frame.
- **WHY IT BREAKS:** Lenses with many elements like zooms have more optical interfaces for internal reflection and forward scatter, producing iris-shaped artifacts and glare that adds light to dark areas and white to saturated areas, washing out contrast and saturation.
- **PROOF:** Veiling glare and multi-interface aperture-shaped flare artifacts ([source](https://en.wikipedia.org/wiki/Lens_flare))

### `VIS-023` — camera_optics
- **DON'T:** DO NOT assume an unshaded lens suffers zero flare degradation merely because no discrete aperture-shaped artifacts are visible.
- **WHEN (Context/Regime):** Evaluating image contrast in systems without a bright direct light source creating obvious geometric ghosts.
- **WHY IT BREAKS:** Even in good-quality optics without visible aperture reflections, secondary light scattering remains widely distributed across the image and silently reduces overall contrast.
- **PROOF:** Sub-visible widely distributed lens flare contrast loss ([source](https://en.wikipedia.org/wiki/Lens_flare))

### `VIS-024` — cinematography_anamorphic
- **DON'T:** DO NOT light or expose anamorphic cylindrical-lens cinematography using spherical-lens light budgets without compensating for light loss.
- **WHEN (Context/Regime):** Shooting low-light scenes with multi-element cylindrical anamorphic lenses on film or low-ISO sensors.
- **WHY IT BREAKS:** Anamorphic lenses contain more complex optics than standard spherical lenses and require more light, causing underexposure unless additional illumination or higher base-ISO digital sensors are used.
- **PROOF:** Cylindrical anamorphic lens light-requirement penalty versus spherical cinema lenses. ([source](https://en.wikipedia.org/wiki/Anamorphic_format))

### `VIS-025` — cinematography_anamorphic
- **DON'T:** DO NOT choose anamorphic lenses when optically clean rendering without oval bokeh or lens flares is required.
- **WHEN (Context/Regime):** Cinematography setups containing specular highlights or bright light sources where spherical optical fidelity is desired.
- **WHY IT BREAKS:** Complex cylindrical anamorphic optics inherently introduce distinctive optical distortions, including prominent lens flares and oval-shaped bokeh, unlike simpler spherical lenses.
- **PROOF:** Anamorphic optical signature (lens flares and oval-shaped bokeh) versus spherical lens neutrality. ([source](https://en.wikipedia.org/wiki/Anamorphic_format))

### `VIS-026` — cinematography_anamorphic
- **DON'T:** DO NOT conflate optical anamorphic format capture with anamorphic widescreen video encoding.
- **WHEN (Context/Regime):** Specifying camera optical capture pipelines alongside digital video encoding workflows.
- **WHY IT BREAKS:** Optical anamorphic format uses cylindrical lenses on film or sensors, whereas anamorphic widescreen is a distinct video encoding concept achieving widescreen through different means; treating them as identical breaks capture-to-delivery specifications.
- **PROOF:** Terminological and pipeline confusion between optical anamorphic format and anamorphic widescreen video encoding. ([source](https://en.wikipedia.org/wiki/Anamorphic_format))

### `VIS-027` — cinematography_blocking
- **DON'T:** DO NOT cross the imaginary axis between two characters ("jumping the line") when cutting between shots.
- **WHEN (Context/Regime):** Multi-angle coverage of two-character dialogue or battle scenes requiring continuous spatial orientation.
- **WHY IT BREAKS:** Crossing the line flips left-right screen placement (the first character no longer remains frame right of the second), severing the viewer's visual link to unseen movement happening around and behind the immediate subject.
- **PROOF:** 180-degree rule / jumping the line spatial disorientation ([source](https://en.wikipedia.org/wiki/180-degree_rule))

### `VIS-028` — color_reproduction
- **DON'T:** DO NOT assume RGB color-balance sliders in consumer image editors operate on a physical color-sensing or color-reproduction model.
- **WHEN (Context/Regime):** Adjusting color balance in popular image-editing software across non-neutral tones or mixed lighting.
- **WHY IT BREAKS:** Popular editors apply global arithmetic adjustments directly to red, green, and blue pixel values without modeling sensor spectral response or display reproduction, causing uncontrolled shifts relative to physical color perception.
- **PROOF:** Model-free direct RGB pixel manipulation limitation in standard image-editing color balance tools. ([source](https://en.wikipedia.org/wiki/Color_balance))

### `VIS-029` — data_visualization
- **DON'T:** DO NOT add 3-D simulations or depict items out of scale to one another in line and bar charts.
- **WHEN (Context/Regime):** Designing quantitative line or bar charts for accurate data comparison.
- **WHY IT BREAKS:** Unnecessary dimensions and out-of-scale visual elements skew the depiction and distort apparent magnitudes, making it difficult to understand the real underlying data.
- **PROOF:** Data-skewing chartjunk (3-D bar/line perspective distortion) ([source](https://en.wikipedia.org/wiki/Chartjunk))

### `VIS-030` — data_visualization
- **DON'T:** DO NOT embed heavy/dark grid lines, noisy backgrounds, gimmicky fonts, ornamental shading, or decorative pictures/icons inside data graphs.
- **WHEN (Context/Regime):** Constructing statistical charts where viewers must compare adjacent or series data elements.
- **WHY IT BREAKS:** Visuals beyond the minimum set needed for comprehension distract the viewer from the data, while noisy backgrounds directly impair element-to-element visual comparison.
- **PROOF:** Chartjunk perceptual interference and comparison degradation ([source](https://en.wikipedia.org/wiki/Chartjunk))

### `VIS-031` — digital_media_compression
- **DON'T:** DO NOT apply heavy lossy DCT compression (such as low-bitrate JPEG or MPEG) to master graphics or high-detail media.
- **WHEN (Context/Regime):** Storing or streaming digital images and video under tight disk-space or bandwidth limits.
- **WHY IT BREAKS:** Quantization in lossy transform coding discards data and forces reconstruction errors into the shape of DCT basis functions, producing visible DCT block distortions that lossless formats like PNG avoid.
- **PROOF:** DCT block quantization artifact (JPEG/MPEG) ([source](https://en.wikipedia.org/wiki/Compression_artifact))

### `VIS-032` — film_editing
- **DON'T:** DO NOT cut between consecutive shots of the same subject with less than a 30-degree change in camera position.
- **WHEN (Context/Regime):** Classical continuity editing intended to show continuous action from a shifted point of view.
- **WHY IT BREAKS:** A camera shift smaller than 30 degrees (especially without a framing change like medium shot to close-up) is too minor to read as a new POV, causing viewers to experience a jarring spatial jump in the subject's position.
- **PROOF:** 30-degree rule violation / unintended spatial jump cut ([source](https://en.wikipedia.org/wiki/Jump_cut))

### `VIS-033` — film_editing
- **DON'T:** DO NOT remove middle footage from a continuous shot without shifting camera position or using a dissolve when seamless temporal continuity is required.
- **WHEN (Context/Regime):** Narrative editing aimed at maintaining continuous story-world time and de-emphasizing the edit.
- **WHY IT BREAKS:** Keeping the camera's relationship to the subject nearly unchanged while excising duration creates a temporal jump cut that fractures time and draws viewer attention to the constructed nature of the film.
- **PROOF:** Temporal jump cut (Breathless discontinuity) ([source](https://en.wikipedia.org/wiki/Jump_cut))

### `VIS-034` — film_production
- **DON'T:** DO NOT shoot scenes out of chronological order across sets or months without a script supervisor logging scene details, camera positions, and equipment settings.
- **WHEN (Context/Regime):** Non-linear film or television production spanning multiple shooting days, sets, or locations.
- **WHY IT BREAKS:** Without photographic and written records (story bible, camera/equipment logs) tracking characters, props, and setups, mismatched shots cannot match across edits and are difficult to rectify after filming wraps.
- **PROOF:** Non-linear film/TV continuity error ([source](https://en.wikipedia.org/wiki/Continuity_%28fiction%29))

### `VIS-035` — lens_optics
- **DON'T:** DO NOT assume a zoom lens verified at longer focal lengths is free of severe edge darkening at its widest focal length.
- **WHEN (Context/Regime):** Operating zoom lenses at their widest end (shortest focal length) and specific apertures after checking exposure at longer focal lengths.
- **WHY IT BREAKS:** Zoom-lens vignetting varies with focal length and aperture and may stay hidden across much of the zoom range until the widest focal length, where peripheral brightness and saturation can drop by up to 3 EV relative to the center.
- **PROOF:** Wide-end zoom lens optical vignetting up to 3 EV peripheral exposure drop. ([source](https://en.wikipedia.org/wiki/Vignetting))

### `VIS-036` — lens_optics
- **DON'T:** DO NOT photograph or film a projected screen image directly without accounting for center-to-edge hotspot falloff.
- **WHEN (Context/Regime):** Capturing still photographs or video off a projection screen.
- **WHY IT BREAKS:** Imaging a projected display off a screen induces a vignetting-like "hotspot" effect in which brightness and saturation drop off toward the periphery compared to the center.
- **PROOF:** Projection-screen "hotspot" peripheral brightness and saturation vignetting effect. ([source](https://en.wikipedia.org/wiki/Vignetting))

### `VIS-037` — typography
- **DON'T:** DO NOT substitute uniform tracking across a range of characters to fix uneven spacing between specific glyph pairs.
- **WHEN (Context/Regime):** Typesetting proportional letterforms where adjacent character pairs exhibit uneven visual gaps.
- **WHY IT BREAKS:** Tracking alters spacing uniformly over all characters in a run rather than adjusting individual glyph pairs, failing to equalize the two-dimensional blank area between asymmetric character pairs.
- **PROOF:** Tracking-vs-kerning unequal pair-area spacing error ([source](https://en.wikipedia.org/wiki/Kerning))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (3)

### `VIS-038` — data_visualization
- **DON'T:** DO NOT assume an accurately plotted statistical graph prevents viewers from deriving false conclusions.
- **WHEN (Context/Regime):** Presenting data in charts or diagrams that are excessively complex or poorly constructed, even when plotted data characteristics are technically accurate.
- **WHY IT BREAKS:** Excessive visual complexity or poor chart construction causes viewers to form divergent interpretations and erroneously derive unintended relationships from accurate underlying data.
- **PROOF:** Misleading / distorted graph misinterpretation documented by Darrell Huff (How to Lie with Statistics, 1954). ([source](https://en.wikipedia.org/wiki/Misleading_graph))

### `VIS-039` — data_visualization
- **DON'T:** DO NOT evaluate quantitative claims in charts with less skepticism than identical claims written in prose.
- **WHEN (Context/Regime):** Consuming or reviewing statistical findings presented as graphics or diagrams in journalism, false advertising, or analytical reports.
- **WHY IT BREAKS:** Critical-thinking instruction focuses primarily on written text rather than diagrams, leaving visual literacy underdeveloped and causing audiences to accept flawed graphical claims more readily than equivalent text.
- **PROOF:** Visual-literacy critical-thinking gap identified by data journalist John Burn-Murdoch. ([source](https://en.wikipedia.org/wiki/Misleading_graph))

### `VIS-040` — data_visualization
- **DON'T:** DO NOT trust data visualizations backed by proprietary, closed datasets as independently verified.
- **WHEN (Context/Regime):** Assessing visualizations published by technology companies or institutions whose underlying datasets remain proprietary and closed.
- **WHY IT BREAKS:** Because the source data is closed and inaccessible, external reviewers cannot inspect data quality or construction choices, hampering evaluation of whether the visualization misrepresents reality.
- **PROOF:** Closed-data visualization evaluation barrier highlighted by data journalist John Burn-Murdoch. ([source](https://en.wikipedia.org/wiki/Misleading_graph))
