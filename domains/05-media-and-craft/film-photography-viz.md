# Film, Photography & Data Viz (`58` constraints)

> 180-degree rule, rolling shutter, moiré, metamerism & colorblind charts  
> Pillar: [Media, Communication & Craft](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (21)

### `VIS-001` — camera_optics (`ENCYC`)
- **DON'T:** DO NOT image sharp dark-to-bright luminance boundaries through uncorrected dispersive refractive lens elements.
- **WHEN:** Scenes containing high-contrast edges between dark and bright regions captured with transparent refractive optics.
- **WHY:** Because lens refractive index decreases with increasing wavelength, different colors focus at different focal distances or magnifications, producing color or purple fringes along high-contrast boundaries.
- **PROOF:** Axial and lateral chromatic aberration (purple/color fringing) ([source](https://en.wikipedia.org/wiki/Chromatic_aberration))

### `VIS-002` — cinematography_anamorphic (`ENCYC`)
- **DON'T:** DO NOT project or deliver horizontally squeezed anamorphic capture without the complementary expansion optics or desqueeze step.
- **WHEN:** Projecting or displaying widescreen images captured onto narrower film gauges or digital sensors through cylindrical anamorphic taking lenses.
- **WHY:** Because cylindrical lenses horizontally compress the image onto the full frame height during recording, omitting the complementary expansion step leaves the projected widescreen image horizontally squeezed.
- **PROOF:** Un-expanded cylindrical anamorphic horizontal squeeze distortion. ([source](https://en.wikipedia.org/wiki/Anamorphic_format))

### `VIS-003` — color_accessibility (`ENCYC`)
- **DON'T:** DO NOT rely solely on red-versus-green color distinctions to encode critical information in charts or interfaces.
- **WHEN:** Visual communications, charts, or UIs viewed by general male/female or aging populations.
- **WHY:** X-linked congenital red-green deficiency (protan/deutan) affects up to 1 in 12 males (8%) and 1 in 200 females (0.5%), and age, optic-nerve damage, or medication toxicity further degrade cone discrimination, rendering red-green differences indistinguishable.
- **PROOF:** Congenital X-linked red-green CVD (protan/deutan 8% male prevalence) ([source](https://en.wikipedia.org/wiki/Color_blindness))

### `VIS-004` — color_accessibility (`ENCYC`)
- **DON'T:** DO NOT treat color-blind corrective glasses as restoring normal trichromatic vision or qualifying CVD individuals for color-critical roles.
- **WHEN:** Accommodating or screening personnel for safety-critical careers (aircraft pilots, train drivers, police, firefighters, armed forces).
- **WHY:** Color-blind glasses only aid certain red-green tasks and never grant normal color vision or the ability to see new colors, leaving underlying cone deficiencies intact on diagnostic tests like Ishihara.
- **PROOF:** Ishihara screening / occupational CVD ineligibility ([source](https://en.wikipedia.org/wiki/Color_blindness))

### `VIS-005` — color_quantization (`ENCYC`)
- **DON'T:** NEVER attempt to fix colour banding by blurring an image at the same or lower bits-per-pixel (BPP) bit depth.
- **WHEN:** Post-processing an image showing posterised gradient steps without first increasing its bits per pixel (BPP) above the original image.
- **WHY:** Colour banding arises from pixel values rounding to discrete presentation levels; blurring at the same BPP cannot introduce finer colour levels and can actually produce or worsen banding across large blurred gradients unless BPP is increased or dithering is applied.
- **PROOF:** Quantization-limited colour banding and Mach bands persistence under same-BPP blurring. ([source](https://en.wikipedia.org/wiki/Colour_banding))

### `VIS-006` — color_quantization (`ENCYC`)
- **DON'T:** DO NOT render gradual tonal gradients (sunsets, dawns, clear blue skies) or heavy blurs in 8-bit-per-channel or 4–8 BPP modes without dithering or higher bit depth.
- **WHEN:** Rendering smooth gradients or heavily blurred regions in 24-bit colour (8 bits per channel in Rec. 709 or sRGB) or 4–8 BPP (16–256 colour) formats.
- **WHY:** Rounding pixels to the nearest discrete digital level creates sharp borders between large adjacent uniform colour bands, and the eye's Mach bands effect exaggerates the visible step contrast between those levels.
- **PROOF:** Digital colour banding exaggerated by the human visual Mach bands effect. ([source](https://en.wikipedia.org/wiki/Colour_banding))

### `VIS-007` — color_reproduction (`ENCYC`)
- **DON'T:** NEVER display raw film or electronic sensor RGB captures without transforming them through color balance for the target display and viewing environment.
- **WHEN:** Transferring acquired film or digital sensor image data to an electronic display or print under viewing conditions different from capture.
- **WHY:** Camera acquisition sensors do not match human eye sensors, display media have distinct reproduction properties, and ambient display illumination differs from capture lighting—causing neutral greys/whites and colors to render inaccurately unless transformed.
- **PROOF:** Sensor-to-human-eye spectral mismatch and acquisition-vs-display ambient viewing white-balance distortion. ([source](https://en.wikipedia.org/wiki/Color_balance))

### `VIS-008` — color_science (`ENCYC`)
- **DON'T:** DO NOT target colors outside an output device's convex trichromatic gamut triangle during grading or print preparation.
- **WHEN:** Translating scenes or working color spaces onto a specific printer or display output device.
- **WHY:** An output device can only accurately reproduce colors lying within its own convex gamut set; colors outside that device's representable triangle cannot be reproduced accurately.
- **PROOF:** Out-of-gamut color reproduction failure ([source](https://en.wikipedia.org/wiki/Gamut))

### `VIS-009` — color_science (`ENCYC`)
- **DON'T:** DO NOT infer identical spectral power distributions from a perceptual human color match (equal tristimulus values).
- **WHEN:** Matching samples, illuminants, or colorants where full wavelength composition matters beyond a single human visual comparison.
- **WHY:** Most human eyes have only three cone types that integrate cumulative energy across broad wavelength bands into three tristimulus values, allowing completely different spectral power distributions (metamers) to produce identical receptor responses.
- **PROOF:** Trichromatic metamerism (non-unique spectral power distribution mapping) ([source](https://en.wikipedia.org/wiki/Metamerism_%28color%29))

### `VIS-010` — digital_imaging (`ENCYC`)
- **DON'T:** DO NOT discard RAW sensor data in favor of camera-processed or color-space-converted files when highlights or shadows approach representable bounds.
- **WHEN:** Digital capture or scanning of scenes whose intensities approach sensor or target color-space limits.
- **WHY:** Internal camera processing and color-space conversions can clip intensities outside representable bounds into uniform min/max flat regions with zero detail; without RAW sensor data, that clipped detail cannot be recovered.
- **PROOF:** In-camera processing and color-space conversion clipping ([source](https://en.wikipedia.org/wiki/Clipping_%28photography%29))

### `VIS-011` — digital_imaging (`ENCYC`)
- **DON'T:** DO NOT allow any individual color channel to exceed representable minimum or maximum intensity bounds during capture or editing.
- **WHEN:** Capturing or post-processing saturated colored subjects near peak or floor intensity limits.
- **WHY:** Color images can clip in individual color channels independently, flattening that channel into a uniform extreme while unclipped channels vary, corrupting overall color reproduction.
- **PROOF:** Single-channel color clipping distortion ([source](https://en.wikipedia.org/wiki/Clipping_%28photography%29))

### `VIS-012` — digital_imaging_optics (`ENCYC`)
- **DON'T:** DO NOT photograph subjects with fine periodic or ruled patterns at a pitch or angle slightly mismatched to the camera sensor grid.
- **WHEN:** Digital photography or television capture of objects bearing fine repeating patterns over a discrete array of light sensors.
- **WHY:** When two similar periodic patterns are displaced, rotated, or differ slightly in pitch rather than being completely identical, spatial wave interference between the object pattern and light-sensor geometry generates unwanted large-scale moiré fringes.
- **PROOF:** Digital photography and television optical moiré interference pattern (wave-interference beat artifact). ([source](https://en.wikipedia.org/wiki/Moir%C3%A9_pattern))

### `VIS-013` — lighting_colorimetry (`ENCYC`)
- **DON'T:** DO NOT rely on Kelvin color temperature or correlated color temperature to specify or match green or purple light sources.
- **WHEN:** Measuring, specifying, or color-matching narrow-band or non-blackbody emitters such as green or purple lights.
- **WHY:** Color temperature is defined by matching an idealized blackbody emitter (spanning red, orange, yellow, white, and bluish white); although correlated color temperature extends mathematically to any visible light, values for green or purple light carry practically no useful color information.
- **PROOF:** Blackbody emission range boundary of Kelvin color temperature and correlated color temperature (CCT). ([source](https://en.wikipedia.org/wiki/Color_temperature))

### `VIS-014` — lighting_colorimetry (`ENCYC`)
- **DON'T:** DO NOT equate a light source's Kelvin color temperature with its physical operating temperature.
- **WHEN:** Interpreting Kelvin (K) color ratings on lighting fixtures for thermal or physical emitter analysis.
- **WHY:** The color temperature scale describes solely the chromatic appearance of emitted light compared to an idealized blackbody radiator; the actual physical source often operates at a very different and much lower temperature.
- **PROOF:** Chromaticity-only Kelvin scale vs. physical emitter temperature divergence. ([source](https://en.wikipedia.org/wiki/Color_temperature))

### `VIS-015` — print_reproduction (`ENCYC`)
- **DON'T:** DO NOT overlay a halftone printing dot pattern onto an image containing a similar periodic pattern without matching or decoupling pitch and rotation.
- **WHEN:** Printing screened dot matrices over images containing existing fine ruled or periodic structures.
- **WHY:** Partial occlusion of the underlying pattern by the printed dot matrix at a displaced, rotated, or slightly different pitch creates large-scale wave interference fringes across the printed output.
- **PROOF:** Print halftone dot-grid moiré interference fringe artifact. ([source](https://en.wikipedia.org/wiki/Moir%C3%A9_pattern))

### `VIS-016` — sensor_shutter_physics (`ENCYC`)
- **DON'T:** NEVER use an electronic or mechanical rolling-shutter CMOS sensor to capture fast-moving objects when instantaneous frame geometry is required.
- **WHEN:** Still or video capture of fast-moving subjects on consumer CMOS cameras that scan vertically, horizontally, or rotationally across the frame.
- **WHY:** Different regions of the frame are recorded at different instants during the scan, yet playback displays the entire frame simultaneously as a single instant, producing predictable geometric distortions of moving objects.
- **PROOF:** CMOS rolling shutter temporal-scan distortion (avoided by global-shutter CCD or global-shutter CMOS sensors). ([source](https://en.wikipedia.org/wiki/Rolling_shutter))

### `VIS-017` — sensor_shutter_physics (`ENCYC`)
- **DON'T:** NEVER image rapid flashes of light or strobes using a rolling-shutter camera.
- **WHEN:** Still or video imaging under fast-flashing illumination using an electronic or mechanical rolling shutter rather than a global shutter.
- **WHY:** Because pixels across the sensor are scanned sequentially rather than exposed at a single relative instant, a rapid light flash illuminates only the scanlines active during the flash, distorting the frame.
- **PROOF:** Rolling shutter partial-frame flash artifact on sequential-scan sensors. ([source](https://en.wikipedia.org/wiki/Rolling_shutter))

### `VIS-018` — virtual_reality_ergonomics (`ENCYC`)
- **DON'T:** NEVER deploy virtual reality environments with low frame rates or perceptible input lag.
- **WHEN:** Interactive virtual environment exposure where rendering frame cadence drops or user input response lags behind motion.
- **WHY:** Low frame rates and input lag disrupt visual-motion coherence in the virtual environment, inducing VR sickness symptoms including eye strain, headache, nausea, vomiting, sweating, pallor, postural instability, and disorientation.
- **PROOF:** Virtual reality sickness (VR sickness) triggered by low frame rate and input lag. ([source](https://en.wikipedia.org/wiki/Virtual_reality_sickness))

### `VIS-019` — virtual_reality_ergonomics (`ENCYC`)
- **DON'T:** DO NOT ignore vergence-accommodation conflict in stereoscopic virtual reality displays.
- **WHEN:** Viewing stereoscopic virtual environments at fixed display focal planes while simulated objects span varying depths.
- **WHY:** Mismatched eye vergence and optical accommodation cues strain the visual system and trigger VR sickness symptoms such as eye strain, headache, nausea, and disorientation.
- **PROOF:** Vergence-accommodation conflict (VAC) driver of virtual reality sickness. ([source](https://en.wikipedia.org/wiki/Virtual_reality_sickness))

### `VIS-020` — virtual_reality_ergonomics (`ENCYC`)
- **DON'T:** DO NOT induce visually perceived self-motion in a stationary VR user without mitigating disorientation.
- **WHEN:** Exposing a physically stationary user to visually induced perception of self-motion inside a virtual environment.
- **WHY:** VR does not require real self-motion to trigger motion-sickness physiology; visually induced self-motion provokes disorientation, stomach awareness, nausea, retching, and postural instability.
- **PROOF:** Visually induced self-motion VR sickness (characterized by disorientation, distinct from oculomotor-dominant non-VR simulator sickness). ([source](https://en.wikipedia.org/wiki/Virtual_reality_sickness))

### `VIS-021` — visual_psychophysics (`ENCYC`)
- **DON'T:** DO NOT calibrate display or lighting flicker-fusion thresholds using a single fixed frequency across all intensities, wavelengths, and retinal positions.
- **WHEN:** Evaluating time-variant light modulation across varying brightness, modulation depth, wavelength, peripheral vs. foveal viewing, adaptation state, or observer age/fatigue.
- **WHY:** Flicker detectability shifts with seven distinct parameters (modulation frequency, modulation depth, mean/peak intensity, wavelength, retinal photoreceptor distribution, light/dark adaptation, and age/sex/fatigue), so a rate steady under one condition flickers under another.
- **PROOF:** Critical flicker frequency (CFF) 7-parameter dependence ([source](https://en.wikipedia.org/wiki/Flicker_fusion_threshold))

## Tier A — Empirical Failure Modes & Postmortems (34)

### `VIS-041` — snow_flash_background_contrast (`PRIMARY`)
- **DON'T:** DO NOT use on-axis camera flash to photograph falling snow when aiming downward at the ground or shooting against a close background.
- **WHEN:** When lighting falling snow with an on-camera flash while pointing toward the ground or in front of a nearby background.
- **WHY:** On-axis flash makes falling snowflakes visible by lighting nearby flakes strongly while keeping background elements dark; when the ground or a close background lies within flash reach, the background lights up alongside the snow and destroys flake-to-background contrast.
- **PROOF:** photo.SE #5273 ("How should I photograph falling snow?") on-axis flash distance falloff and Matt Grum dark-background contrast demonstration. ([source](https://photo.stackexchange.com/questions/5273/how-should-i-photograph-falling-snow))

### `VIS-042` — lunar_telephoto_exposure_blur (`PRIMARY`)
- **DON'T:** NEVER use long night-landscape exposures (>= 0.8-1 second at 400mm) or dark-sky metering to photograph the moon.
- **WHEN:** When photographing the moon at telephoto focal lengths (e.g., 400mm) or balancing lunar exposure with clouds and earthshine.
- **WHY:** The moon is vastly brighter than the surrounding night sky, so dark-sky long exposures blow it into an overexposed white disc; meanwhile its sky motion is magnified by telephoto lenses so exposures past 0.8-1 second at 400mm visibly blur lunar surface detail (and even 1/2s at ISO 800 f/7.1 clipped a crescent).
- **PROOF:** photo.SE #459 ("How do I set the proper exposure for nighttime moon photos?") Canon EOS 450D + EF 100-400mm @ 400mm f/7.1 ISO 800 1/2s crescent overexposure and 0.8-1s motion-blur limit. ([source](https://photo.stackexchange.com/questions/459/how-do-i-set-the-proper-exposure-for-nighttime-moon-photos))

### `VIS-043` — reflective_meter_middle_gray_bias (`PRIMARY`)
- **DON'T:** DO NOT use uncompensated reflective light-meter readings when shooting predominantly black or predominantly white subjects.
- **WHEN:** When metering scenes dominated by dark blacks or bright whites without applying +/-2 stops of Zone System exposure compensation.
- **WHY:** Photometers calibrate every exposure reading to 18% middle gray; trusting the raw meter reading renders a black dress on a black background as gray (requiring -2 stops) and a white dress on a white background as gray (requiring +2 stops).
- **PROOF:** photo.SE #6769 ("What is Ansel Adams' 'Zone System'?") black-dress-on-black (-2 stops) and white-dress-on-white (+2 stops) metering breakdown. ([source](https://photo.stackexchange.com/questions/6769/what-is-ansel-adams-zone-system))

### `VIS-044` — zone_system_split_lighting_clipping (`PRIMARY`)
- **DON'T:** DO NOT meter and compensate (-2 stops) for a shadowed black subject when an equally important black subject sits in a spotlight in the same frame.
- **WHEN:** When identical dark tones appear simultaneously in shadow and under a spotlight within a high-contrast scene.
- **WHY:** Because the shadowed and spotlighted subjects receive dramatically different light levels, placing the shadowed black tone into its proper dark zone (-2 stops from its reading) pushes the spotlighted black subject into overexposure and washes out its detail.
- **PROOF:** photo.SE #6769 ("What is Ansel Adams' 'Zone System'?") two-women-in-black-dresses (spotlight vs shadow) Zone System failure case. ([source](https://photo.stackexchange.com/questions/6769/what-is-ansel-adams-zone-system))

### `VIS-045` — iso_read_noise_post_push_penalty (`PRIMARY`)
- **DON'T:** NEVER intentionally underexpose at low ISO (e.g., ISO 100) with fixed shutter and aperture planning to brighten the file in post instead of raising hardware ISO.
- **WHEN:** When aperture and shutter speed are already fixed and the scene demands higher gain (e.g., metered ISO 1600 vs underexposed ISO 100).
- **WHY:** Hardware ISO amplifies the analog sensor signal before ADC readout to overcome camera read noise; shooting at ISO 100 with identical light and applying digital gain in Photoshop amplifies the post-readout read noise along with the image, producing noticeably worse noise than shooting directly at ISO 1600.
- **PROOF:** photo.SE #21653 ("What are the advantages and disadvantages of using auto ISO on a DSLR?") empirical ISO 1600 vs ISO 100-pushed-in-Photoshop side-by-side noise comparison. ([source](https://photo.stackexchange.com/questions/21653/what-are-the-advantages-and-disadvantages-of-using-auto-iso-on-a-dslr))

### `VIS-046` — auto_iso_missing_ec_lockout (`PRIMARY`)
- **DON'T:** DO NOT rely on Auto-ISO in Manual mode on camera bodies that block exposure compensation under Auto-ISO when lighting or tonality fools the meter.
- **WHEN:** When shooting Manual mode with Auto-ISO enabled in deceptive-tonality scenes on cameras lacking Auto-ISO exposure compensation.
- **WHY:** Auto-ISO hands gain selection back to the camera's light meter; if scene content confuses the meter, you suffer unintended overexposure or suboptimal noise-floor ISO without any exposure-compensation dial override to correct the systematic bias.
- **PROOF:** photo.SE #21653 ("What are the advantages and disadvantages of using auto ISO on a DSLR?") Manual + Auto-ISO overexposure and missing exposure-compensation limitation. ([source](https://photo.stackexchange.com/questions/21653/what-are-the-advantages-and-disadvantages-of-using-auto-iso-on-a-dslr))

### `VIS-047` — digital_underexposure_shadow_noise (`PRIMARY`)
- **DON'T:** DO NOT systematically underexpose digital photos across shoots under the belief that post-production shadow lifting preserves dynamic range.
- **WHEN:** When exposing digital captures with the strategy of deliberately darkening the frame to protect highlights and lifting shadows later.
- **WHY:** On most digital sensors, the darkest tonal regions are by far the noisiest part of the frame; brightening underexposed images in post amplifies shadow noise severely, and pixels crushed to pure black contain zero recoverable detail.
- **PROOF:** photo.SE #10898 ("Should I shoot underexposed photos?") digital sensor dark-region noise floor and pure-black unrecoverability critique. ([source](https://photo.stackexchange.com/questions/10898/should-i-shoot-underexposed-photos))

### `VIS-048` — spot_metering_priority_ec_ceiling (`PRIMARY`)
- **DON'T:** DO NOT pair Spot metering with Aperture or Shutter Priority mode when placing scene zones more than 2 stops away from middle gray.
- **WHEN:** When using Spot metering for Zone System placement requiring exposure offsets beyond +-2 stops on standard DSLRs.
- **WHY:** Most cameras restrict Exposure Compensation in semi-automatic priority modes to a +-2 stop range (blocking darker or brighter zone placement) and continuously alter exposure settings when framing or background lighting changes instead of holding the prevailing-light reading.
- **PROOF:** photo.SE #7326 ("How do I use spot metering?") +-2 stop exposure compensation hardware ceiling in priority modes vs manual spot metering. ([source](https://photo.stackexchange.com/questions/7326/how-do-i-use-spot-metering))

### `VIS-049` — small_aperture_sensor_dust_artifacts (`PRIMARY`)
- **DON'T:** DO NOT shoot small-aperture daytime long exposures without first cleaning dust off the camera sensor.
- **WHEN:** When stopping down to very small apertures (with or without ND filters) to achieve multi-second exposures in bright light.
- **WHY:** Small apertures collimate incoming light rays more tightly over the sensor filter, casting crisp, high-contrast shadows from sensor dust particles that remain invisible at wide apertures.
- **PROOF:** photo.SE #1402 ("What is the best technique for long-exposure photography in good light?") small-aperture sensor dust sharpness warning. ([source](https://photo.stackexchange.com/questions/1402/what-is-the-best-technique-for-long-exposure-photography-in-good-light))

### `VIS-050` — ultra_long_exposure_amp_glow_lenr (`PRIMARY`)
- **DON'T:** DO NOT attempt ultra-long (~30 minute+) digital exposures on a low battery or leave Long Exposure Noise Reduction enabled when schedule-constrained.
- **WHEN:** When shooting digital Bulb exposures past 30 seconds and especially approaching or exceeding 30 minutes.
- **WHY:** In-camera meters cap at 30 seconds; near 30+ minutes, sensor heat and amplifier noise create a purple glow across parts of the frame (requiring a fresh battery), and Long Exposure Noise Reduction shoots an equal-duration dark frame that doubles total capture time.
- **PROOF:** photo.SE #1402 ("What is the best technique for long-exposure photography in good light?") 30s meter limit, 30-min purple amplifier glow, and LENR dark-frame time doubling. ([source](https://photo.stackexchange.com/questions/1402/what-is-the-best-technique-for-long-exposure-photography-in-good-light))

### `VIS-051` — expanded_low_iso_bit_truncation (`PRIMARY`)
- **DON'T:** DO NOT select expanded "Low" ISO settings below a sensor's native silicon ISO expecting cleaner tonal gradation or extra detail.
- **WHEN:** When using simulated low ISO modes (e.g., ISO 100 / "Low 100 Expansion" on a sensor with native ISO 200 sensitivity).
- **WHY:** Sensor silicon has a fixed native sensitivity (typically ISO 100-200); to simulate a lower ISO, the camera reads the native 12-bit photosite values (0-4095) and digitally divides by 2 (0-2047), throwing away 1 full bit of tonal gradation and highlight nuance.
- **PROOF:** photo.SE #93280 ("Is it true that the best images from all digital cameras can be obtained at ISO 200?") 12-bit 0-4095 readout division and Olympus "Low 100 Expansion" analysis. ([source](https://photo.stackexchange.com/questions/93280/is-it-true-that-the-best-images-from-all-digital-cameras-can-be-obtained-at-iso))

### `VIS-052` — cinema_fstop_vs_tstop_mismatch (`PRIMARY`)
- **DON'T:** NEVER match exposure across different lenses in cinematography or rapid-cut sequences using geometrical f-stop numbers instead of T-stops.
- **WHEN:** When cutting sequentially between shots captured with different lenses at nominally identical apertures (e.g., multiple f/2.8 lenses).
- **WHY:** F-stops measure only the geometric aperture-to-focal-length ratio and ignore light absorbed by glass elements; two f/2.8 lenses can transmit T/3.2 vs T/3.4 (losing ~1/4 stop or more differently), producing noticeable brightness jumps between consecutive frames.
- **PROOF:** photo.SE #21940 ("What is T-number / T-stop?") f/2.8 lens glass absorption producing T/3.2 vs T/3.4 transmission discrepancies. ([source](https://photo.stackexchange.com/questions/21940/what-is-t-number-t-stop))

### `VIS-053` — film_reciprocity_failure_shadow_crush (`PRIMARY`)
- **DON'T:** DO NOT apply linear meter exposure times to film in long low-light exposures without manufacturer reciprocity-failure compensation.
- **WHEN:** When exposing photographic film at low photon-flux rates during long exposures where emulsion response becomes nonlinear.
- **WHY:** At low photons-per-second, film requires disproportionately more photons to react; because reciprocity failure acts locally, low-light shadows underexpose faster than highlights, artificially boosting contrast and crushing shadow density unless exposure is extended and development pulled.
- **PROOF:** photo.SE #6900 ("What is 'reciprocity failure'?") Kodak film reciprocity correction charts, localized shadow contrast boost, and pull-development guidance. ([source](https://photo.stackexchange.com/questions/6900/what-is-reciprocity-failure))

### `VIS-054` — color_film_reciprocity_color_shift (`PRIMARY`)
- **DON'T:** DO NOT treat color-film reciprocity failure as a pure exposure-time multiplier without adding color-compensating filtration.
- **WHEN:** When shooting long exposures on multi-layer color film inside the reciprocity-failure regime.
- **WHY:** Unlike black-and-white film where extending exposure time suffices, separate color-sensitive layers in color film lose reciprocity at different rates, introducing severe color shifts unless corrected with color filters.
- **PROOF:** photo.SE #6900 ("What is 'reciprocity failure'?") differential color-layer reciprocity loss requiring color filter correction. ([source](https://photo.stackexchange.com/questions/6900/what-is-reciprocity-failure))

### `VIS-055` — fill_flash_sync_and_distance_limit (`PRIMARY`)
- **DON'T:** DO NOT rely on standard-sync fill flash to tame bright midday backgrounds for distant subjects or without High-Speed Sync / ND filtration.
- **WHEN:** When balancing fill flash against bright daylight backgrounds without High-Speed Sync (HSS) or when subjects are not close to the flash.
- **WHY:** Without HSS, flash sync caps shutter speed and prevents fast-shutter ambient darkening (forcing small apertures or ND filters), flash light falls off too quickly for distant subjects, and ungelled flash introduces color-balance mismatches against ambient daylight.
- **PROOF:** photo.SE #7667 ("How to cope with high contrast?") fill-flash bright-background sync limit, close-subject falloff, and flash-ambient color mismatch. ([source](https://photo.stackexchange.com/questions/7667/how-to-cope-with-high-contrast))

### `VIS-056` — hdr_shade_secondary_reflection_cast (`PRIMARY`)
- **DON'T:** DO NOT assume multi-exposure HDR blending in high-contrast daylight shade will yield neutral, natural shadow colors.
- **WHEN:** When merging bracketed HDR exposures in harsh daylight where deep shadows are lifted into midtones.
- **WHY:** Daylight shadows are illuminated not by direct neutral sun, but by blue light refracted by upper-atmosphere particles and colored bounces off clouds or surroundings; lifting those shadows via HDR exaggerates weird secondary color casts alongside edge halos and unnatural contrast.
- **PROOF:** photo.SE #7667 ("How to cope with high contrast?") midday sky/tree multi-exposure HDR shadow secondary-reflection color cast and halo analysis. ([source](https://photo.stackexchange.com/questions/7667/how-to-cope-with-high-contrast))

### `VIS-057` — exposure_priority_mode_motion_blur (`PRIMARY`)
- **DON'T:** NEVER rely on Aperture Priority at maximum aperture alone to prevent low-light blur when freezing time matters
- **WHEN:** Shooting in low light where freezing motion in time is required while locking max aperture in A/Av mode
- **WHY:** Aperture Priority locks spatial depth of field and leaves shutter speed as a free variable adjusted by the camera to maintain exposure. In low light, even at maximum aperture, the camera can still select slow shutter speeds that fail to register the subject cleanly in time, producing blurry shots.
- **PROOF:** Photo.SE "When to use shutter priority instead of aperture priority?" — practitioner favoring max aperture in A/Av for low-light shots got "almost all my shots being blurry" until prioritizing faster shutter speeds ([source](https://photo.stackexchange.com/questions/6161/when-to-use-shutter-priority-instead-of-aperture-priority))

### `VIS-058` — batch_auto_white_balance_drift (`PRIMARY`)
- **DON'T:** DO NOT use Auto White Balance (AWB) when shooting large batches of pictures that must be color-corrected together
- **WHEN:** Shooting and color-correcting large batches of pictures that require consistent white balance across the whole set
- **WHY:** Using Auto White Balance lets the camera vary the color temperature rendered as neutral gray from shot to shot, breaking consistency across the set. Without a single fixed non-auto white balance setting on every frame (even if slightly inaccurate), you cannot apply one uniform correction to the whole batch.
- **PROOF:** Photo.SE "What is the meaning of \"white balance\"?" — top answer notes that batch correction requires using the same non-auto white balance setting across all shots (even if slightly off) instead of AWB ([source](https://photo.stackexchange.com/questions/3037/what-is-the-meaning-of-white-balance))

### `VIS-022` — camera_optics (`ENCYC`)
- **DON'T:** DO NOT aim multi-element zoom lenses toward the Sun or bright light sources without a lens hood or shade.
- **WHEN:** Outdoor or backlit photography/cinematography with the Sun or bright lights in or near the frame.
- **WHY:** Lenses with many elements like zooms have more optical interfaces for internal reflection and forward scatter, producing iris-shaped artifacts and glare that adds light to dark areas and white to saturated areas, washing out contrast and saturation.
- **PROOF:** Veiling glare and multi-interface aperture-shaped flare artifacts ([source](https://en.wikipedia.org/wiki/Lens_flare))

### `VIS-023` — camera_optics (`ENCYC`)
- **DON'T:** DO NOT assume an unshaded lens suffers zero flare degradation merely because no discrete aperture-shaped artifacts are visible.
- **WHEN:** Evaluating image contrast in systems without a bright direct light source creating obvious geometric ghosts.
- **WHY:** Even in good-quality optics without visible aperture reflections, secondary light scattering remains widely distributed across the image and silently reduces overall contrast.
- **PROOF:** Sub-visible widely distributed lens flare contrast loss ([source](https://en.wikipedia.org/wiki/Lens_flare))

### `VIS-024` — cinematography_anamorphic (`ENCYC`)
- **DON'T:** DO NOT light or expose anamorphic cylindrical-lens cinematography using spherical-lens light budgets without compensating for light loss.
- **WHEN:** Shooting low-light scenes with multi-element cylindrical anamorphic lenses on film or low-ISO sensors.
- **WHY:** Anamorphic lenses contain more complex optics than standard spherical lenses and require more light, causing underexposure unless additional illumination or higher base-ISO digital sensors are used.
- **PROOF:** Cylindrical anamorphic lens light-requirement penalty versus spherical cinema lenses. ([source](https://en.wikipedia.org/wiki/Anamorphic_format))

### `VIS-025` — cinematography_anamorphic (`ENCYC`)
- **DON'T:** DO NOT choose anamorphic lenses when optically clean rendering without oval bokeh or lens flares is required.
- **WHEN:** Cinematography setups containing specular highlights or bright light sources where spherical optical fidelity is desired.
- **WHY:** Complex cylindrical anamorphic optics inherently introduce distinctive optical distortions, including prominent lens flares and oval-shaped bokeh, unlike simpler spherical lenses.
- **PROOF:** Anamorphic optical signature (lens flares and oval-shaped bokeh) versus spherical lens neutrality. ([source](https://en.wikipedia.org/wiki/Anamorphic_format))

### `VIS-026` — cinematography_anamorphic (`ENCYC`)
- **DON'T:** DO NOT conflate optical anamorphic format capture with anamorphic widescreen video encoding.
- **WHEN:** Specifying camera optical capture pipelines alongside digital video encoding workflows.
- **WHY:** Optical anamorphic format uses cylindrical lenses on film or sensors, whereas anamorphic widescreen is a distinct video encoding concept achieving widescreen through different means; treating them as identical breaks capture-to-delivery specifications.
- **PROOF:** Terminological and pipeline confusion between optical anamorphic format and anamorphic widescreen video encoding. ([source](https://en.wikipedia.org/wiki/Anamorphic_format))

### `VIS-027` — cinematography_blocking (`ENCYC`)
- **DON'T:** DO NOT cross the imaginary axis between two characters ("jumping the line") when cutting between shots.
- **WHEN:** Multi-angle coverage of two-character dialogue or battle scenes requiring continuous spatial orientation.
- **WHY:** Crossing the line flips left-right screen placement (the first character no longer remains frame right of the second), severing the viewer's visual link to unseen movement happening around and behind the immediate subject.
- **PROOF:** 180-degree rule / jumping the line spatial disorientation ([source](https://en.wikipedia.org/wiki/180-degree_rule))

### `VIS-028` — color_reproduction (`ENCYC`)
- **DON'T:** DO NOT assume RGB color-balance sliders in consumer image editors operate on a physical color-sensing or color-reproduction model.
- **WHEN:** Adjusting color balance in popular image-editing software across non-neutral tones or mixed lighting.
- **WHY:** Popular editors apply global arithmetic adjustments directly to red, green, and blue pixel values without modeling sensor spectral response or display reproduction, causing uncontrolled shifts relative to physical color perception.
- **PROOF:** Model-free direct RGB pixel manipulation limitation in standard image-editing color balance tools. ([source](https://en.wikipedia.org/wiki/Color_balance))

### `VIS-029` — data_visualization (`ENCYC`)
- **DON'T:** DO NOT add 3-D simulations or depict items out of scale to one another in line and bar charts.
- **WHEN:** Designing quantitative line or bar charts for accurate data comparison.
- **WHY:** Unnecessary dimensions and out-of-scale visual elements skew the depiction and distort apparent magnitudes, making it difficult to understand the real underlying data.
- **PROOF:** Data-skewing chartjunk (3-D bar/line perspective distortion) ([source](https://en.wikipedia.org/wiki/Chartjunk))

### `VIS-030` — data_visualization (`ENCYC`)
- **DON'T:** DO NOT embed heavy/dark grid lines, noisy backgrounds, gimmicky fonts, ornamental shading, or decorative pictures/icons inside data graphs.
- **WHEN:** Constructing statistical charts where viewers must compare adjacent or series data elements.
- **WHY:** Visuals beyond the minimum set needed for comprehension distract the viewer from the data, while noisy backgrounds directly impair element-to-element visual comparison.
- **PROOF:** Chartjunk perceptual interference and comparison degradation ([source](https://en.wikipedia.org/wiki/Chartjunk))

### `VIS-031` — digital_media_compression (`ENCYC`)
- **DON'T:** DO NOT apply heavy lossy DCT compression (such as low-bitrate JPEG or MPEG) to master graphics or high-detail media.
- **WHEN:** Storing or streaming digital images and video under tight disk-space or bandwidth limits.
- **WHY:** Quantization in lossy transform coding discards data and forces reconstruction errors into the shape of DCT basis functions, producing visible DCT block distortions that lossless formats like PNG avoid.
- **PROOF:** DCT block quantization artifact (JPEG/MPEG) ([source](https://en.wikipedia.org/wiki/Compression_artifact))

### `VIS-032` — film_editing (`ENCYC`)
- **DON'T:** DO NOT cut between consecutive shots of the same subject with less than a 30-degree change in camera position.
- **WHEN:** Classical continuity editing intended to show continuous action from a shifted point of view.
- **WHY:** A camera shift smaller than 30 degrees (especially without a framing change like medium shot to close-up) is too minor to read as a new POV, causing viewers to experience a jarring spatial jump in the subject's position.
- **PROOF:** 30-degree rule violation / unintended spatial jump cut ([source](https://en.wikipedia.org/wiki/Jump_cut))

### `VIS-033` — film_editing (`ENCYC`)
- **DON'T:** DO NOT remove middle footage from a continuous shot without shifting camera position or using a dissolve when seamless temporal continuity is required.
- **WHEN:** Narrative editing aimed at maintaining continuous story-world time and de-emphasizing the edit.
- **WHY:** Keeping the camera's relationship to the subject nearly unchanged while excising duration creates a temporal jump cut that fractures time and draws viewer attention to the constructed nature of the film.
- **PROOF:** Temporal jump cut (Breathless discontinuity) ([source](https://en.wikipedia.org/wiki/Jump_cut))

### `VIS-034` — film_production (`ENCYC`)
- **DON'T:** DO NOT shoot scenes out of chronological order across sets or months without a script supervisor logging scene details, camera positions, and equipment settings.
- **WHEN:** Non-linear film or television production spanning multiple shooting days, sets, or locations.
- **WHY:** Without photographic and written records (story bible, camera/equipment logs) tracking characters, props, and setups, mismatched shots cannot match across edits and are difficult to rectify after filming wraps.
- **PROOF:** Non-linear film/TV continuity error ([source](https://en.wikipedia.org/wiki/Continuity_%28fiction%29))

### `VIS-035` — lens_optics (`ENCYC`)
- **DON'T:** DO NOT assume a zoom lens verified at longer focal lengths is free of severe edge darkening at its widest focal length.
- **WHEN:** Operating zoom lenses at their widest end (shortest focal length) and specific apertures after checking exposure at longer focal lengths.
- **WHY:** Zoom-lens vignetting varies with focal length and aperture and may stay hidden across much of the zoom range until the widest focal length, where peripheral brightness and saturation can drop by up to 3 EV relative to the center.
- **PROOF:** Wide-end zoom lens optical vignetting up to 3 EV peripheral exposure drop. ([source](https://en.wikipedia.org/wiki/Vignetting))

### `VIS-036` — lens_optics (`ENCYC`)
- **DON'T:** DO NOT photograph or film a projected screen image directly without accounting for center-to-edge hotspot falloff.
- **WHEN:** Capturing still photographs or video off a projection screen.
- **WHY:** Imaging a projected display off a screen induces a vignetting-like "hotspot" effect in which brightness and saturation drop off toward the periphery compared to the center.
- **PROOF:** Projection-screen "hotspot" peripheral brightness and saturation vignetting effect. ([source](https://en.wikipedia.org/wiki/Vignetting))

### `VIS-037` — typography (`ENCYC`)
- **DON'T:** DO NOT substitute uniform tracking across a range of characters to fix uneven spacing between specific glyph pairs.
- **WHEN:** Typesetting proportional letterforms where adjacent character pairs exhibit uneven visual gaps.
- **WHY:** Tracking alters spacing uniformly over all characters in a run rather than adjusting individual glyph pairs, failing to equalize the two-dimensional blank area between asymmetric character pairs.
- **PROOF:** Tracking-vs-kerning unequal pair-area spacing error ([source](https://en.wikipedia.org/wiki/Kerning))

## Tier B — Behavioral, Cognitive & Social Mechanics (3)

### `VIS-038` — data_visualization (`ENCYC`)
- **DON'T:** DO NOT assume an accurately plotted statistical graph prevents viewers from deriving false conclusions.
- **WHEN:** Presenting data in charts or diagrams that are excessively complex or poorly constructed, even when plotted data characteristics are technically accurate.
- **WHY:** Excessive visual complexity or poor chart construction causes viewers to form divergent interpretations and erroneously derive unintended relationships from accurate underlying data.
- **PROOF:** Misleading / distorted graph misinterpretation documented by Darrell Huff (How to Lie with Statistics, 1954). ([source](https://en.wikipedia.org/wiki/Misleading_graph))

### `VIS-039` — data_visualization (`ENCYC`)
- **DON'T:** DO NOT evaluate quantitative claims in charts with less skepticism than identical claims written in prose.
- **WHEN:** Consuming or reviewing statistical findings presented as graphics or diagrams in journalism, false advertising, or analytical reports.
- **WHY:** Critical-thinking instruction focuses primarily on written text rather than diagrams, leaving visual literacy underdeveloped and causing audiences to accept flawed graphical claims more readily than equivalent text.
- **PROOF:** Visual-literacy critical-thinking gap identified by data journalist John Burn-Murdoch. ([source](https://en.wikipedia.org/wiki/Misleading_graph))

### `VIS-040` — data_visualization (`ENCYC`)
- **DON'T:** DO NOT trust data visualizations backed by proprietary, closed datasets as independently verified.
- **WHEN:** Assessing visualizations published by technology companies or institutions whose underlying datasets remain proprietary and closed.
- **WHY:** Because the source data is closed and inaccessible, external reviewers cannot inspect data quality or construction choices, hampering evaluation of whether the visualization misrepresents reality.
- **PROOF:** Closed-data visualization evaluation barrier highlighted by data journalist John Burn-Murdoch. ([source](https://en.wikipedia.org/wiki/Misleading_graph))
