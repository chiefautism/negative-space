# Networking, BGP, DNS, TCP & RF (`105` walls · `59` code-provable [56.2%] · `46` informal-only · `32` Diamond S3)

> BGP hijacks, route leaks, bufferbloat, congestion collapse & multipath fading  
> Pillar: [Computing, Math & Security](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (61)

### `NET-006` — bgp_hijack_bounty_verification (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** Do not let the victim prefix owner adjudicate BGP-filtering bounty payouts or omit commit-before-reveal between filterers and route monitors.
- **WHEN:** Designing or operating an escrow/bounty mechanism that pays Autonomous Systems to filter BGP prefix hijacks.
- **WHY:** Tying payouts to the victim's subjective judgment introduces settlement disputes, and omitting commit-before-reveal lets filterers or monitors condition disclosures on each other; proportional rewards on committed public collector routing tables discourage misbehavior.
- **PROOF:** "BGPay: An Incentive-Compatible Mechanism for BGP Hijack Filtering" (arXiv:2608.25165v1) shows across 1K real hijacks that ASes critical for containment are highly visible to public route collectors, enabling smart-contract payouts weighted by containment impact on committed collector evidence rather than victim judgment. ([source](http://arxiv.org/abs/2608.25165v1))

### `NET-009` — bgp_no_export_monitoring_evasion (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not assume global BGP route monitoring systems will observe all Internet-wide sub-prefix hijacks if peers and monitoring feeds honor the RFC NO_EXPORT community on hijacked routes.
- **WHEN:** Monitoring global BGP feeds to detect sub-prefix hijacks across Tier-1 transit networks without NO_EXPORT-evasion mitigations.
- **WHY:** Networks that install the sub-prefix hijack route honor the attached NO_EXPORT community and withhold re-announcing that route to BGP monitoring collectors, rendering the global hijack invisible to route monitors.
- **PROOF:** In "Global BGP Attacks that Evade Route Monitoring", launching a sub-prefix hijack tagged with the RFC-specified NO_EXPORT community hid the malicious route from all tested state-of-the-art BGP monitoring systems while remaining viable across all four studied Tier-1 networks. ([source](http://arxiv.org/abs/2408.09622v1))

### `NET-082` — challenge_response_reflection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** NEVER accept challenge-response nonces in an authentication protocol without binding directionality and session identity.
- **WHEN:** When implementing bidirectional or web challenge-response authentication over untrusted networks.
- **WHY:** Echoing or reusing server-issued nonces allows an attacker to reflect challenges back to the target or replay responses to impersonate a trusted peer.
- **PROOF:** CWE-301; CVE-2024-11022 (web server challenge/response nonce inclusion enabling replay), CVE-2005-3435. ([source](https://cwe.mitre.org/data/definitions/301.html))

### `NET-087` — x509_basic_constraints_check (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER omit X.509 Basic Constraints validation when verifying intermediate or leaf certificates in a TLS trust chain.
- **WHEN:** When implementing or customizing X.509 certificate chain verification for TLS or PKI clients.
- **WHY:** Skipping the CA flag check allows an end-entity leaf certificate signed by a trusted CA to sign arbitrary forged leaf certificates and impersonate any host.
- **PROOF:** CWE-358; CVE-2002-0862, CVE-2002-0970, CVE-2002-1407 (browsers omitting Basic Constraints check, enabling certificate spoofing). ([source](https://cwe.mitre.org/data/definitions/358.html))

### `NET-091` — crypto_padding_validation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT strip or ignore malformed cryptographic padding when verifying signatures under standardized PKCS specifications.
- **WHEN:** When implementing or invoking asymmetric signature verification routines in protocol stacks.
- **WHY:** Improperly removing padding bytes outside strict specification bounds weakens structural validation and allows attackers to craft forged signatures that still verify.
- **PROOF:** CWE-573; CVE-2006-7140 and CVE-2006-4339 (cryptographic signature verification improperly removing padding, allowing forged signatures). ([source](https://cwe.mitre.org/data/definitions/573.html))

### `NET-113` — rf_swr_feedline_measurement (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT trust an SWR reading measured at the radio end of a lossy coax feedline to represent true antenna SWR.
- **WHEN:** Evaluating antenna match or diagnosing an open/faulty load from the shack through a long or lossy coaxial cable run.
- **WHY:** Feedline attenuation reduces both the forward wave reaching the antenna and the reflected wave returning to the meter, artificially lowering the shack reading—for example, 3 dB of coax loss turns a true 2:1 load SWR into ~1.6:1 at the radio, and makes a 2:1 shack reading actually mask a 5:1 antenna SWR (4.8 dB total loss).
- **PROOF:** DXEngineering ('The Truth about SWR: Debunking the Myths and Misunderstandings') calculation showing 3 dB coax loss masks a 5:1 antenna SWR as 2:1 at the radio, and turns a 100 ft open-ended RG-8X line from near-infinite SWR on 160m into misleadingly low readings on higher bands. ([source](https://www.youtube.com/watch?v=L1_NLEpsW90))

### `NET-114` — antenna_resonance_impedance_matching (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER force every antenna to a 1:1 SWR or assume a resonant antenna must measure 1:1 on a 50-ohm meter.
- **WHEN:** Installing, tuning, or evaluating naturally resonant HF antennas like half-wave dipoles, quarter-wave verticals, or Yagis.
- **WHY:** A resonant antenna's natural feedpoint impedance is rarely 50 ohms—a resonant dipole sits around 72 ohms, a resonant vertical around 36 ohms, and a Yagi even lower—so chasing 1:1 needlessly wastes effort when a well-built system up to 2:1 SWR radiates almost all its power cleanly and modern transceivers handle 2:1 without damage.
- **PROOF:** DXEngineering ('The Truth about SWR: Debunking the Myths and Misunderstandings', 44-year ham veteran Michael) explaining that a 40m dipole tuned to 7.150 MHz hits 2:1 at the band edges yet radiates cleanly over low-loss coax like DXE-213 or DXE-400MAX. ([source](https://www.youtube.com/watch?v=L1_NLEpsW90))

### `NET-115` — antenna_system_diagnostics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER assume a flat, low SWR across a wide frequency span means your antenna system is radiating efficiently.
- **WHEN:** Sweeping an antenna analyzer across multiple bands or a wide frequency range and seeing uniformly low SWR.
- **WHY:** Real antennas have reactive components that vary with frequency, narrowing their resonant bandwidth; a flat, wideband low SWR is the signature of a purely resistive dummy load or severe feedline attenuation/cable failure dissipating RF power as heat rather than radiating it.
- **PROOF:** DXEngineering ('The Truth about SWR: Debunking the Myths and Misunderstandings') contrasting wideband resistive dummy loads against frequency-dependent antennas and warning that low SWR over a large frequency range signals something is very wrong. ([source](https://www.youtube.com/watch?v=L1_NLEpsW90))

### `NET-116` — rf_transmission_line_physics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT treat reflected power at a 1.5:1 to 2:1 SWR as permanently lost power or heat absorbed inside your transmitter.
- **WHEN:** Operating a modern transceiver into a low-loss coaxial feedline with a moderate mismatch up to 2:1 SWR.
- **WHY:** Power reflected from the antenna travels back to the source and is re-reflected toward the antenna again until it is radiated (minus feedline attenuation)—at 2:1 SWR only 11% reflects per pass (4% at 1.5:1), and the transmitter does not absorb that reflected energy.
- **PROOF:** DXEngineering ('The Truth about SWR: Debunking the Myths and Misunderstandings') tracing a 100 W forward wave over 3 dB coax into a 2:1 load (50 W reaches load, 5.5 W reflects back, 2.75 W reaches source and re-reflects) to debunk the myth that reflected power is lost or absorbed by the rig. ([source](https://www.youtube.com/watch?v=L1_NLEpsW90))

### `NET-146` — cni_bgp_label_selector_collapse (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER upgrade a Kubernetes control plane across minor versions without auditing every CNI BGP/route-reflector nodeSelector against deprecated node-role labels that silently evaluate to empty sets.
- **WHEN:** When upgrading clusters to Kubernetes 1.24+ while running Calico BGP route reflectors or network controllers selecting node-role.kubernetes.io/master.
- **WHY:** Kubernetes 1.24 drops the legacy master role label in favor of control-plane; because a declarative label selector matching zero nodes is syntactically valid and raises no admission or preflight error, Calico silently decommissions all BGP route reflectors and blackholes inter-node pod traffic.
- **PROOF:** Reddit "Pi-Day Outage" on March 14, 2023 (314 minutes / >5 hours global outage): upgrading the legacy production cluster from Kubernetes 1.23 to 1.24 removed node-role.kubernetes.io/master, causing Calico BGP route-reflector selectors to match zero nodes and collapse cluster-wide pod-to-pod routing. ([source](https://www.reddit.com/r/RedditEng/comments/11xx5o0/you_broke_reddit_the_piday_outage/))

### `NET-147` — netfilter_conntrack_udp_race (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER route parallel dual-stack UDP DNS lookups from glibc or musl pods through kube-proxy iptables or IPVS DNAT without NodeLocal DNSCache, single-request-reopen, or kernel conntrack clash patches.
- **WHEN:** When multi-threaded containers send parallel IPv4 (A) and IPv6 (AAAA) UDP DNS requests over the same socket through Netfilter DNAT/SNAT.
- **WHY:** Because UDP connect(2) sends no packet, both parallel queries enter nf_conntrack_in simultaneously unconfirmed, race in get_unique_tuple or pick different DNAT endpoints, and collide in __nf_conntrack_confirm; the kernel silently increments insert_failed and drops one packet without ICMP/RST, stalling glibc for its 5-second retry timeout.
- **PROOF:** Weaveworks weave#3287 & Kubernetes #56903 (analyzed in Lambda.lt kernel postmortem): parallel A and AAAA UDP queries collide in __nf_conntrack_confirm (visible via conntrack -S insert_failed), silently dropping packets and causing exact 5,000ms bimodal DNS lookup stalls under both iptables and IPVS round-robin. ([source](https://lambda.lt/blog/2018/racy_conntrack.html))

### `NET-149` — coredns_autoscaler_stale_conntrack (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER enable automatic horizontal downscaling on UDP CoreDNS pods during low-load periods without NodeLocal DNSCache TCP fallback.
- **WHEN:** When cluster-proportional-autoscaler or HPA terminates CoreDNS pods while kube-proxy relies on Netfilter conntrack for UDP ClusterIP routing.
- **WHY:** If kube-proxy encounters an error purging the UDP conntrack entry for a terminated CoreDNS pod IP, subsequent DNS queries continue matching the stale NAT tuple and route directly into a dead pod IP blackhole until unrelated node/pod churn forces a table rewrite.
- **PROOF:** Preply February 28, 2020 production DNS outage (26 minutes TTM, 15,000 events dropped across services A, B, and C): CoreDNS-autoscaler scaled CoreDNS pods from 3 to 2 during low load, and kube-proxy failed to delete UDP conntrack entry {100.64.0.10, 100.110.33.231}, blackholing lookups until a later deploy triggered conntrack rewrite. ([source](https://medium.com/preply-engineering/dns-postmortem-e169efd45afd))

### `NET-156` — gnss_firmware_window_drift (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume a GPS timing receiver that survived an official GPS Epoch rollover date is immune to 1,024-week rollover failures
- **WHEN:** When auditing embedded GPS/GNSS timing hardware whose vendor resolves 10-bit week ambiguity using a compile-time sliding pivot
- **WHY:** Firmware that anchors 10-bit week disambiguation to a build or release timestamp rather than the Jan 6, 1980 epoch passes the official rollover cleanly, then silently suffers an identical 19.7-year backward clock jump exactly 1,024 weeks after its firmware creation date.
- **PROOF:** DHS/CISA/NCCIC 2019 GPS Memorandum & GPS.gov: CISA documented receivers interpreting 10-bit WN relative to a firmware creation date failing 1,024 weeks post-firmware rather than April 6, 2019, matching GPS.gov reports of equipment failing "several months before or after" that date. ([source](https://www.gps.gov/news/gps-week-number-rollover))

### `NET-125` — cellular_sunset_truck_roll (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship cellular-tethered subscription hardware with soldered, non-field-swappable modems on multi-year deployments without pricing in carrier network sunset replacement liability.
- **WHEN:** When deployed connected hardware relies on legacy cellular radios (such as 3G or CDMA) across multi-year monitoring or fleet telematics contracts.
- **WHY:** When carriers retire legacy spectrum, un-upgraded devices lose connectivity simultaneously, forcing millions of physical truck rolls that consume years of subscription gross profit or trigger mass customer attrition if upgrade fees are passed on.
- **PROOF:** ADT's SEC Form 10-K and company disclosures showed 3.1M to 3.6M customer sites relied on 3G/CDMA networks ahead of the 2022 sunset, incurring $276M-$288M in net radio conversion costs ($211M in 2021) and requiring CellBounce plug-and-play bridges to curb full truck rolls. ([source](https://newsroom.adt.com/safe-stories/why-a-non-event-for-adt-customers-was-one-of-the-biggest-wins-in-our-150-year-history))

### `NET-126` — usf_bundled_revenue_allocation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bundle exempt broadband data with interconnected voice at a single flat price without documented traffic studies or compliant safe-harbor revenue unbundling.
- **WHEN:** Selling flat-rate MVNO mobile bundles or interconnected VoIP packages in the U.S. subject to Federal Universal Service Fund (USF) assessments.
- **WHY:** Because the shrinking interstate voice base pushed the quarterly USF contribution factor past 38% toward 50%, USAC auditors who reject undocumented data-versus-voice allocations can reclassify the entire flat bundle as taxable telecom revenue, creating retroactive liabilities that erase net margins.
- **PROOF:** FCC and USAC compliance disclosures document the quarterly USF contribution factor climbing past 38% and approaching nearly 50%, exposing MVNOs and VoIP providers lacking proper Call Detail Record traffic studies or contract itemization to retroactive assessment on the entire bundle. ([source](https://www.8x8.com/blog/usf-contribution-factor-nearly-50-percent))

### `NET-131` — coop_pole_attachment_exemption (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume FCC One-Touch Make-Ready (OTMR) timelines or Section 224 rate caps protect aerial fiber builds across rural utility corridors.
- **WHEN:** Routing aerial FTTH deployments (including federally funded BEAD builds) across rural territories owned by electric cooperatives or municipal utilities.
- **WHY:** Federal statute exempts electric cooperatives and municipal utilities from FCC pole-attachment oversight and 23 states plus D.C. reverse-preempt FCC rules; ISPs lose federal shot-clock and OTMR self-help rights, exposing schedules to unappealable local pricing and delays.
- **PROOF:** BroadbandExpanded and NRECA analyses document that ~40% of BEAD aerial fiber runs across electric cooperative territories exempt from FCC Section 224 rules, while 23 states plus D.C. operate under state reverse preemption. ([source](https://broadbandexpanded.com/posts/beadpoles))

### `NET-132` — bead_rdof_letter_of_credit_trap (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER bid in federal broadband reverse auctions or grant programs (RDOF/BEAD) without pre-committed accredited-bank Letter of Credit capacity sized for the full award.
- **WHEN:** Applying as a small or mid-sized regional ISP for multi-year federal broadband subsidies requiring bank-backed buildout guarantees.
- **WHY:** Auction awards disburse zero cash until long-form approval, which demands an irrevocable bank Letter of Credit tying up credit lines or cash collateral; when interest rates spike or lenders pull back, winners fail qualification and forfeit awards with default penalties.
- **PROOF:** FCC RDOF Auction 904 and BEAD financing reviews show stringent accredited-bank Letter of Credit mandates locked out small undercapitalized ISPs as credit tightened, contributing to major award denials led by LTD Broadband's rejected $1.3B RDOF bid. ([source](https://savelocalbroadband.com/deck-docs.php))

### `NET-136` — ipv4_transfer_lock_and_justification (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model IPv4 address blocks as liquid flip inventory or debt collateral without verifying ARIN NRPM 8.3/8.5 holding periods and utilization tests.
- **WHEN:** When buying, selling, leasing, or financing ARIN-region IPv4 prefixes for VPS expansion or address-broker arbitrage.
- **WHY:** ARIN NRPM Section 8.3 locks recently acquired IPv4 space from outbound transfer for 12 months, while Section 8.5 forces buyers to justify functional need (>=50% utilization within 24 months)—creating forced illiquidity and clawback/revocation exposure for false justification.
- **PROOF:** ARIN Number Resource Policy Manual (NRPM) Section 8.3 bars source entities from transferring IPv4 space for 12 months after receiving an allocation/transfer, while Section 8.5 requires recipients to show plans to utilize at least 50% of requested space within 24 months. ([source](https://www.arin.net/resources/registry/transfers/))

### `NET-154` — bgp_prefix_filtering_limits (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on emergency /25 prefix deaggregation to reclaim IPv4 traffic from a hijacked /24 BGP route globally
- **WHEN:** When defending or recovering hijacked IPv4 space by originating subnets more specific than /24 in global BGP
- **WHY:** Most internet transit and peering routers filter out IPv4 prefixes longer than /24 to constrain global DFZ table growth; even though /25 beats /24 under longest-prefix match where accepted, it propagates to only a small minority of peers.
- **PROOF:** RIPE NCC RIS telemetry on Feb 24, 2008 YouTube hijack: when YouTube (AS36561) announced 208.65.153.0/25 and 208.65.153.128/25 at 20:18 UTC, RIS collectors observed the /22 at 112 peers and /24 at 105 peers, but the /25 reached only 21 peers. ([source](https://www.ripe.net/about-us/news/youtube-hijacking-a-ripe-ncc-ris-case-study/))

### `NET-073` — cisco_ios_outbound_community_verification (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat 'show ip bgp neighbor ... advertised-routes' or 'debug ip bgp update out' on classic Cisco IOS as evidence of outbound community tagging.
- **WHEN:** Auditing or troubleshooting an outbound eBGP route-map that attaches BGP communities on a classic Cisco IOS router.
- **WHY:** Unlike Juniper gear, classic Cisco IOS does not display communities added by outbound route-maps in either 'show ip bgp neighbor <ip> advertised-routes' or 'debug ip bgp update out', creating a local verification blind spot that requires verifying from the remote peer or an upstream lab/looking glass.
- **PROOF:** Classic Cisco IOS outbound community blind spot in NetworkEngineering.SE 'Cisco BGP - see communities on advertised-routes?' ([source](https://networkengineering.stackexchange.com/questions/5433/cisco-bgp-see-communities-on-advertised-routes))

### `NET-139` — bgp_empty_match_local_pref_leak (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT delete a prefix-list condition inside a router policy term instead of deactivating the term, and NEVER set iBGP local-preference on leaked/export policies above local compute route preference.
- **WHEN:** When editing Junos/BGP policy-statement match blocks or assigning transitive iBGP local-preference values across backbone links.
- **WHY:** In router policy evaluation, a term with an empty 'from' clause defaults to matching every route in the RIB; combined with a higher transitive iBGP local-preference, a single router instantaneously overrides local compute routes across the entire backbone and collapses under global traffic.
- **PROOF:** Cloudflare July 17, 2020 backbone outage postmortem: removing 'prefix-list 6-SITE-LOCAL' inside Junos '6-BBONE-OUT term 6-SITE-LOCAL from' created an empty match clause that exported all BGP routes with transitive local-preference 200 (beating local edge compute local-preference 100), pulling all backbone traffic to Atlanta and dropping global network traffic by ~50% across 20 PoPs for 27 minutes (21:12-21:39 UTC). ([source](https://blog.cloudflare.com/cloudflare-outage-on-july-17-2020/))

### `NET-002` — 5g_protocol_security (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT decouple abstract protocol-level formal verification from implementation-level fuzzing when auditing 5G and beyond protocol stacks.
- **WHEN:** When testing softwarized and virtualized 5G infrastructure such as the 5G Non-Stand-Alone (NSA) Radio Resource Control (RRC) connection process.
- **WHY:** Formal methods only inspect abstract protocol specification models and miss implementation flaws, while unguided fuzzing hits scalability barriers; without bidirectional trace-to-fuzz and fuzz-to-assumption feedback, emergent cross-layer vulnerabilities remain hidden in huge state spaces.
- **PROOF:** In "Formal and Fuzzing Amplification: Targeting Vulnerability Detection in 5G and Beyond", using formal-verification attack traces on 5G NSA RRC user credentials to guide fuzz testing—and feeding fuzzer discoveries back to fortify protocol-level assumptions—established 1 attack model and detected 53 vulnerabilities. ([source](http://arxiv.org/abs/2307.05758v1))

### `NET-007` — bgp_measurement_telemetry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not estimate the Internet-wide impact of an active BGP prefix hijack from raw public measurement infrastructure counts without removing inter-measurement correlations.
- **WHEN:** Quantifying how many Internet networks are affected by an ongoing BGP prefix hijack before or after mitigation using public measurement infrastructure.
- **WHY:** Correlations across public measurement vantage points distort raw aggregate counts, biasing estimates of the fraction of the Internet hijacked unless those correlations are analytically removed.
- **PROOF:** "Estimating the Impact of BGP Prefix Hijacking" (arXiv:2105.02346v1) derives analytical estimation trade-offs and validates via real Internet hijacking experiments that eliminating correlations between public infrastructure measurements (or using a targeted ping-based estimator) is required for accurate affected-network counts. ([source](http://arxiv.org/abs/2105.02346v1))

### `NET-008` — bgp_ml_detector_poisoning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** Do not rely solely on unauthenticated public BGP monitor data to train or drive ML-based BGP hijack detection systems (such as DFOH and BEAM) against post-ROV forged-origin attacks.
- **WHEN:** Deploying ML-based anomaly detectors over globally distributed public BGP monitors to detect post-ROV forged-origin hijacks.
- **WHY:** ML detectors assume malicious hijacks stand out from historical public BGP patterns, allowing adversaries to poison the public monitor feeds and detector knowledge base with a few crafted announcements that distort anomaly metrics.
- **PROOF:** In "Is Crunching Public Data the Right Approach to Detect BGP Hijacks?", large-scale BGP simulations demonstrated that an attacker injecting just a handful of crafted bogus BGP announcements beyond the hijack suffices to corrupt DFOH and BEAM's knowledge bases and evade detection. ([source](http://arxiv.org/abs/2507.20434v1))

### `NET-019` — leo_satellite_network_routing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT run conventional shortest-path algorithms (e.g., Dijkstra) on demand to compute recovery routes after inter-satellite link (ISL) failures in large-scale LEO constellations when millisecond reroute latency is required.
- **WHEN:** Computing fast reroute recovery paths under ISL failures in large-scale LEO satellite networks with strict millisecond query budgets.
- **WHY:** Conventional graph shortest-path searches scale super-linearly per query and incur ~79.30x higher recovery latency than O(N) predecessor reconstruction from precomputed phase-based costs.
- **PROOF:** In "Aqua: A Linear-Time Fast Reroute Framework for Satellite Networks", experiments across seven LEO constellations show Aqua's O(N) Phase-Based Fast Rerouting (PB-FRR) keeps mean query times below 2.31 ms and reduces average query time by a factor of 79.30 compared with Dijkstra. ([source](http://arxiv.org/abs/2612.16756v1))

### `NET-020` — leo_satellite_network_routing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT rely on conventional backup-path methods for LEO satellite network fast rerouting when fast precomputation/initialization time is required.
- **WHEN:** Initializing recovery routing state for large-scale LEO constellations experiencing frequent ISL topology changes or failures.
- **WHY:** Backup-path schemes precompute and store explicit alternate paths across the constellation, imposing heavy initialization overhead instead of exploiting deterministic satellite phase geometry for O(N) cost precomputation.
- **PROOF:** In "Aqua: A Linear-Time Fast Reroute Framework for Satellite Networks", the authors note that conventional backup path methods require expensive initialization, whereas PB-FRR exploits satellite phase information to keep mean precomputation time below 15 ms across seven constellations. ([source](http://arxiv.org/abs/2612.16756v1))

### `NET-021` — leo_satellite_network_routing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do NOT assume linear-time Phase-Based Fast Rerouting (Aqua / PB-FRR) produces exact shortest-path costs identical to Dijkstra under ISL failures.
- **WHEN:** Deploying O(N) phase-based fast rerouting (PB-FRR) in LEO satellite constellations where path-cost suboptimality budgets are tight.
- **WHY:** Reconstructing recovery paths from stored predecessors and phase-precomputed routing costs trades exact global shortest-path optimality for O(N) query speed, introducing an average 4.89% cost error vs. Dijkstra.
- **PROOF:** In "Aqua: A Linear-Time Fast Reroute Framework for Satellite Networks", evaluation across seven constellations under varying failure ratios measured a mean relative error (MRE) averaging 4.89% relative to Dijkstra's shortest paths. ([source](http://arxiv.org/abs/2612.16756v1))

### `NET-063` — ibgp_multi_site_exit_selection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on edge-router eBGP-over-iBGP bestpath preference to make interior routers in a multi-site AS use their local site's uplink.
- **WHEN:** A single BGP AS spans two interconnected sites (A and B), each with an eBGP MPLS link to a remote AS and internal routers behind the edges.
- **WHY:** Although each site's edge router prefers its own eBGP route over iBGP, interior routers receive only iBGP paths from both edges and converge globally onto whichever single exit wins BGP tie-breaking; forcing site-local exits with failover requires tagging ingress routes with site communities at the edges and raising LOCAL_PREF per site on internal routers.
- **PROOF:** Multi-site AS 65000-to-AS 65001 MPLS egress topology in NetworkEngineering.SE 'Routing traffic out different links from the same BGP AS' ([source](https://networkengineering.stackexchange.com/questions/851/routing-traffic-out-different-links-from-the-same-bgp-as))

### `NET-071` — bgp_route_reflector_path_hiding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER deploy standard BGP Route Reflectors expecting clients to receive alternate exit paths or optimal routes from each client's IGP point of view.
- **WHEN:** Scaling an iBGP topology with RFC 4456 Route Reflectors across diverse client IGP locations where path optimality or diversity matters.
- **WHY:** To conserve RIB memory, RFC 4456 Route Reflectors summarize routing state and advertise only their own single best path, hiding secondary exits and forcing suboptimal client forwarding unless BGP Add-Path is deployed (while Optimal Route Reflection lacks major-vendor support).
- **PROOF:** RFC 4456 single-best-path reflection rule and Add-Path/ORR gap in NetworkEngineering.SE 'Why does BGP RR only reflect the best path?' ([source](https://networkengineering.stackexchange.com/questions/1134/why-does-bgp-rr-only-reflect-the-best-path))

### `NET-079` — http_proxy_header_parsing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT match HTTP framing headers via substring search or pass unneutralized CR/LF bytes into outgoing headers.
- **WHEN:** In HTTP proxies, gateways, or servers forwarding agent-supplied header names, values, URIs, or status reasons.
- **WHY:** Substring matching misparses framing headers and unescaped CRLF sequences terminate headers early, splitting requests/responses and poisoning downstream caches.
- **PROOF:** CWE-113; CVE-2020-15811 (proxy Transfer-Encoding substring search causing request splitting), CVE-2021-41084, CVE-2018-12116. ([source](https://cwe.mitre.org/data/definitions/113.html))

### `NET-080` — noc_fabric_isolation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER share unpartitioned Network-on-Chip fabric queues or internal bus resources across trusted and untrusted agents.
- **WHEN:** When designing on-chip interconnect topologies serving mixed-trust hardware cores or tenants.
- **WHY:** Contention on shared buffers and arbitration paths creates cross-domain timing side channels and allows untrusted traffic to starve trusted agents into denial of service.
- **PROOF:** CWE-1331; CVE-2021-33096 (improper isolation of shared NoC resource leading to denial of service). ([source](https://cwe.mitre.org/data/definitions/1331.html))

### `NET-085` — reverse_dns_trust_boundary (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER make access-control or authentication decisions from a single reverse DNS PTR lookup without forward verification.
- **WHEN:** When authorizing incoming network connections by resolved hostname instead of cryptographic identity.
- **WHY:** An attacker controlling their IP block's reverse DNS zone can return an arbitrary trusted PTR hostname unless a forward A/AAAA lookup confirms the IP matches.
- **PROOF:** CWE-350; CVE-2001-1488 (missing double-reverse lookup), CVE-2001-1500, CVE-2000-1221 (authentication bypass via spoofed reverse DNS). ([source](https://cwe.mitre.org/data/definitions/350.html))

### `NET-086` — mesh_protocol_integrity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT deploy encryption or packet framing in mesh or wireless protocols without end-to-end cryptographic integrity verification.
- **WHEN:** When transmitting control or payload messages across multi-hop mesh networks or untrusted links.
- **WHY:** Confidentiality primitives without message authentication codes or checksums let intermediate nodes or RF attackers silently alter ciphertext and corrupt delivered messages.
- **PROOF:** CWE-353; CVE-2025-32890 (mesh device using cryptography without integrity checking, enabling message modification). ([source](https://cwe.mitre.org/data/definitions/353.html))

### `NET-089` — unvalidated_proxy_forwarding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER forward client-supplied destination IP addresses or ports without binding them to the authenticated session origin.
- **WHEN:** When a protocol server or mapper opens outbound connections or relays requests on a peer's behalf.
- **WHY:** Unvalidated third-party targets let attackers bounce traffic or port-scan internal networks while masking the true origin behind the server's trusted IP.
- **PROOF:** CWE-441; CVE-1999-0017 (FTP bounce via PORT), CVE-1999-0168 (RPC portmapper), CVE-2005-0315 (FTP PORT IP mismatch). ([source](https://cwe.mitre.org/data/definitions/441.html))

### `NET-090` — http_proxy_desync_smuggling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT forward ambiguous HTTP messages containing duplicate framing headers, bare LF endings, or version mismatches.
- **WHEN:** When an HTTP proxy, WAF, or TLS terminator sits in front of downstream HTTP/1.0 or HTTP/1.1 servers.
- **WHY:** Parser discrepancies on duplicate Transfer-Encoding headers or non-standard line endings cause front-end and back-end boundaries to desynchronize, enabling request/response smuggling.
- **PROOF:** CWE-444; CVE-2022-24766 (TLS proxy with HTTP/1.0 smuggling), CVE-2021-37147 (bare LF smuggling), CVE-2020-8287. ([source](https://cwe.mitre.org/data/definitions/444.html))

### `NET-120` — high_swr_dielectric_loss (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT run high SWR (3:1 to 10:1) into an already-lossy coax line without accounting for extra voltage-driven dielectric loss.
- **WHEN:** Feeding mismatched antennas (such as multi-band non-resonant wire antennas) over coax with significant baseline attenuation.
- **WHY:** Standing wave voltage maxima create elevated RF voltages inside the cable dielectric, compounding baseline attenuation with extra dielectric heating loss—on a 3 dB coax run, a 3:1 SWR adds 1 dB extra loss, 5:1 adds 1.8 dB, and 10:1 adds 4 dB (7 dB total).
- **PROOF:** DXEngineering ('The Truth about SWR: Debunking the Myths and Misunderstandings') citing ARRL Handbook SWR loss data showing a 3 dB coax run suffers +1 dB additional dielectric loss at 3:1 SWR and +4 dB at 10:1 SWR. ([source](https://www.youtube.com/watch?v=L1_NLEpsW90))

### `NET-121` — antenna_tuner_power_budgeting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER assume an automatic antenna tuner fixes high antenna SWR or puts your radio's full rated wattage into the air.
- **WHEN:** Using an internal or external ATU (such as a 3:1 or 4:1 rig tuner) to match a compromised band on a wire antenna.
- **WHY:** A shack tuner only fools the transmitter into seeing a 50-ohm load so the finals do not fold back; it cannot change the antenna's physical length or remove coax and SWR losses, leaving only a fraction of the power radiated (e.g., 33.4 W out of 100 W on 15m at 2.57:1 SWR).
- **PROOF:** Oklahoma Ham Radio (David) in 'SWR and Feedline Losses' demonstrating on his 50 ft Bury-FLEX feedline spreadsheet that tuning a 100 W FlexRadio 6400 into 15m (2.57:1 SWR) still radiates only 33.4 W at the antenna. ([source](https://www.youtube.com/watch?v=eQKxbSWEyzM))

### `NET-141` — dns_presentation_format_unknown_rrtype (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT distribute DNS zones internally in text presentation format instead of DNS binary wire format when downstream parsers must survive new DNS Resource Record types.
- **WHEN:** When building internal DNS zone ingestion, validation, and redistribution pipelines for recursive or authoritative resolvers.
- **WHY:** Unlike DNS binary wire format where RDLENGTH lets any compliant parser treat unknown RRTYPEs as opaque bytes, text presentation format varies per record type and causes strict zone parsers to fail the entire zone load whenever upstream registries introduce a new RRTYPE.
- **PROOF:** Cloudflare October 4, 2023 1.1.1.1 postmortem: because the DNS root zone was distributed internally in text presentation format rather than binary wire format (which carries RDLENGTH for opaque RFC 3597 handling), the edge static_zone parser failed on the newly added ZONEMD record starting September 21, 2023. ([source](https://blog.cloudflare.com/1-1-1-1-lookup-failures-on-october-4th-2023/))

### `NET-144` — bgp_health_withdrawal_cascade (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER configure edge DNS servers to withdraw their public BGP route advertisements solely on loss of reachability to internal core data centers without a global quorum or maximum-withdrawal circuit breaker.
- **WHEN:** When deploying anycast or edge authoritative DNS servers whose BGP route announcements are gated by automated backend reachability probes.
- **WHY:** A local health-check rule intended to stop one isolated edge PoP from serving stale answers turns into a synchronized global kill switch when a backbone partition severs all PoPs at once—every healthy DNS server withdraws its BGP prefixes simultaneously, erasing the entire organization from internet routing tables.
- **PROOF:** Meta's Oct 4, 2021 outage postmortem ("More details about the October 4 outage", Oct 5, 2021): a backbone command disconnected all data centers globally, causing every operational edge DNS server to declare itself unhealthy and withdraw its BGP routes simultaneously, making Meta unreachable for ~6 hours while public DNS retry traffic surged ~30x (zof.ai analysis). ([source](https://engineering.fb.com/2021/10/05/networking-traffic/outage-details/))

### `NET-145` — dnssec_aggressive_nsec_rollback (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER un-sign an authoritative DNSSEC zone immediately after deleting the DS record from the parent TLD, and never skip DNSSEC validation on wildcard records for absent RR types such as AAAA.
- **WHEN:** When enabling or rolling back DNSSEC on domains containing wildcard DNS records under `.com` or other TLDs with fixed DS record TTLs.
- **WHY:** Omitting existing RR types from wildcard NSEC bitmaps causes RFC 8198 aggressive-NSEC resolvers to cache non-existence for A records upon AAAA lookups ("NODATA poisoning"); panic-unsigning the zone before the parent TLD's 24-hour DS TTL expires converts partial NODATA errors into global SERVFAIL validation failures.
- **PROOF:** Slack's Sep 30, 2021 DNSSEC outage postmortem ("The Case of the Recursive Resolvers", Nov 29, 2021): Route 53 omitted `A` in signed NSEC type bitmaps for AAAA queries on `*.slack.com`, poisoning RFC 8198 aggressive-NSEC resolvers (8.8.8.8) for `app.slack.com`; pulling the `.com` DS record and un-signing via Terraform triggered a 24-hour global SERVFAIL because `.com` caches DS records for a non-modifiable 24h TTL. ([source](https://slack.engineering/what-happened-during-slacks-dnssec-rollout/))

### `NET-148` — kube_proxy_conntrack_cleanup_churn (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER run kube-proxy in iptables mode across CoreDNS rollouts under high UDP DNS QPS (~10k QPS) on Kubernetes v1.32+ without NodeLocal DNSCache or migrating to nftables/eBPF.
- **WHEN:** When CoreDNS endpoints churn on high-DNS-QPS nodes using kube-proxy iptables mode on Kubernetes v1.32 or newer.
- **WHY:** Replacing batch conntrack -D deletion with individual netlink entry deletions in v1.32+ slows cleanup of ~140k UDP conntrack flows from ~0.7 seconds to over 7 minutes, locking kube-proxy's syncProxyRules loop and preventing fresh iptables endpoint programming if CoreDNS pods roll again within the cleanup window.
- **PROOF:** Kubernetes upstream issue #135323 (Nov 2025): at ~10,000 DNS QPS (~282,121 UDP conntrack entries), rolling CoreDNS pods on v1.33 blocked syncProxyRules for 7m27.8s deleting 133,750 conntrack entries individually via netlink versus 0.7s for 140,366 entries via batch conntrack -D on v1.31. ([source](https://github.com/kubernetes/kubernetes/issues/135323))

### `NET-155` — gnss_epoch_timing_rollover (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER ingest UTC from legacy GPS C/A LNAV 10-bit Week Number receivers into telecom sync, logging, or TLS stacks without epoch validation
- **WHEN:** When operating critical infrastructure timing, cellular networks, or certificate validation dependent on legacy IS-GPS-200 LNAV receivers
- **WHY:** The legacy 10-bit GPS Week Number spans only 0–1023 (1,024 weeks / 19.7 years) from Jan 6, 1980; defective GPS-to-UTC algorithms wrap reported UTC back 19.7 or 39.4 years at rollover, corrupting sync, ranging, logs, and cert checks.
- **PROOF:** DHS/CISA/NCCIC 2019 GPS Memorandum & GPS.gov: at 23:59:42 UTC on April 6, 2019 (after Aug 1999; next Nov 20, 2038), the 10-bit LNAV week counter wrapped from 1,023 to 0, breaking UTC conversion in non-compliant receivers (where 1 ns timing error ≈ 1 ft ranging error) until migrated to 13-bit CNAV. ([source](https://www.cisa.gov/sites/default/files/documents/Memorandum_on_GPS_2019.pdf))

### `NET-001` — 5g_fuzz_testing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT apply the same identifier-mutation strategy to both integrity-vulnerable and confidentiality-vulnerable protocol identifiers during 5G RRC fuzzing.
- **WHEN:** When fuzz-testing 5G NSA RRC connection implementations after identifying credential vulnerabilities in protocol models.
- **WHY:** Integrity-vulnerable identifiers require bit-level variation to test validation boundaries, whereas confidentiality-vulnerable identifiers require fixing the assumption identifier during command-level mutation so protocol commands exercise leakage paths without breaking state assumptions.
- **PROOF:** "Formal and Fuzzing Amplification: Targeting Vulnerability Detection in 5G and Beyond" specifically separated bit-level fuzzing for integrity-vulnerable identifier variation from command-level mutation-based fuzzing with a fixed assumption identifier for confidentiality-vulnerable identifiers on 5G NSA RRC, detecting 53 vulnerabilities. ([source](http://arxiv.org/abs/2307.05758v1))

### `NET-117` — coax_feedline_installation (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** NEVER cut coaxial feedline to a "magic" length or half-wavelength multiple expecting it to fix antenna performance or SWR.
- **WHEN:** Measuring and cutting coax cable runs between the transceiver/amplifier and the antenna feedpoint.
- **WHY:** Changing coax length only rotates impedance phase along the line or changes the meter's reading in the shack without altering the actual mismatch at the antenna or making the antenna radiate better; excess coax beyond the physical route only adds unnecessary attenuation loss.
- **PROOF:** DXEngineering ('The Truth about SWR: Debunking the Myths and Misunderstandings') explicitly refuting the half-wavelength coax myth and stating the best coax length is simply the shortest practical run from the back of the rig to the feedpoint. ([source](https://www.youtube.com/watch?v=L1_NLEpsW90))

### `NET-122` — multiband_harmonic_wire_tuning (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT trim or adjust a single element on a multi-band fan/harmonic wire antenna without checking all of its odd-harmonic bands.
- **WHEN:** Pruning wire lengths on a multi-element HF/VHF antenna that relies on odd harmonics (such as 40m operating on 15m, or 30m operating on 10m and 6m).
- **WHY:** Shortening or lengthening the fundamental element simultaneously shifts the resonant frequency of its third and fifth harmonic bands; optimizing 30m for one band edge pulls 10m and 6m out of alignment, and tuning 40m purely for 40m can ruin 15m usability.
- **PROOF:** Oklahoma Ham Radio (David) in 'SWR and Feedline Losses' showing how adding a 30m element simultaneously governs 10m and 6m, and how he had to detune 40m slightly (to ~60.26 W effective radiation) just to keep 15m workable below 3:1 SWR. ([source](https://www.youtube.com/watch?v=eQKxbSWEyzM))

### `NET-123` — vhf_band_edge_swr_bandwidth (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:spice_ee_sim`)
- **DON'T:** DO NOT rely on a single spot-frequency 1:1 SWR check to claim an antenna is matched across a wide band like 6 meters.
- **WHEN:** Sweeping and logging SWR across wide VHF/HF amateur bands (especially 6m) or multi-band wire/harmonic elements.
- **WHY:** A 1:1 SWR often occurs over a very narrow slice of spectrum while climbing steeply toward the opposite band edge—even rising from near 1:1 at one end of 6 meters to roughly 4:1 at the other—causing tuner faults or severe power drop-off outside the sweet spot.
- **PROOF:** Oklahoma Ham Radio (David) in 'SWR and Feedline Losses' plotting low/mid/high SWR across 6 meters and showing the curve climbing from near 1:1 at the low end up to ~4:1 at the high end. ([source](https://www.youtube.com/watch?v=eQKxbSWEyzM))

### `NET-003` — bgp_client_tls_witness_detection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not leave BGP prefix-hijack impersonation detection solely to network operators and control-plane monitors for critical endpoints such as Tor relays and Bitcoin pool gateways.
- **WHEN:** Clients connect to security-sensitive IP prefixes where operator-level BGP hijack response lags or fails to protect end hosts in real time.
- **WHY:** Operator-only BGP detection leaves end hosts exposed to traffic diversion for hours, whereas a prefix hijack diverts the entire IP prefix and forces the attacker into the infeasible task of simultaneously forging valid CA-signed certificates for every co-hosted TLS service in that prefix.
- **PROOF:** In "HOWLR: A Client-Driven Approach to BGP Hijack Detection", verifying co-hosted CA-authenticated TLS services as prefix witnesses enabled end-host detection of prefix impersonation protecting 89% of Tor relay prefixes and 75% of Bitcoin pool gateway prefixes. ([source](http://arxiv.org/abs/2606.21845v1))

### `NET-005` — bgp_hijack_alarm_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not treat raw BGP routing-anomaly alarms as confirmed malicious hijacks without cross-checking IRR business relationships, topology-based operational causes, and TLS/SSL host public-key continuity.
- **WHEN:** Triaging or acting on BGP prefix hijacking alerts generated by control-plane anomaly detectors.
- **WHY:** Raw routing-anomaly detectors lack business-relationship, operational-topology, and cryptographic host-identity context, causing high false-alarm rates on benign day-to-day routing changes.
- **PROOF:** In "HEAP: Reliable Assessment of BGP Hijacking Attacks", combining Internet Routing Registry (IRR) relationship inference, topology reasoning, and Internet-wide SSL/TLS key scans before and during events proved most day-to-day routing anomalies are harmless and filtered false positives in publicly reported hijack alarms. ([source](http://arxiv.org/abs/1607.00096v1))

### `NET-010` — bgp_operations_incident_response (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely on reactive third-party BGP hijack detection services or assume peer ASes have deployed cryptographic BGP protections for timely incident containment.
- **WHEN:** Operating an Autonomous System prefix defense posture that depends on peer-network BGP security adoption and third-party hijack alerting.
- **WHY:** Most operators have not deployed proposed BGP protections and remain reluctant to adopt them, while reactive third-party detection and mitigation workflows can take up to several hours to act on an active hijack.
- **PROOF:** "A Survey among Network Operators on BGP Prefix Hijacking" (arXiv:1801.02918v1) surveyed 75 network operators and found most have not deployed proposed BGP defense mechanisms, are reluctant to do so, and instead rely on basic proactive defenses or third-party reactive detection taking up to several hours. ([source](http://arxiv.org/abs/1801.02918v1))

### `NET-011` — bgp_rpki_filtering_economics (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not expect transit or peering networks to absorb RPKI/ROV hijack-filtering costs purely altruistically when no direct economic benefit accrues to the filterer.
- **WHEN:** Relying on third-party Autonomous Systems to deploy and enforce RPKI/ROV filtering against invalid prefix announcements.
- **WHY:** The ASes best positioned to filter malicious announcements bear all operational costs while the victim prefix owner captures all security value, creating persistent under-filtering.
- **PROOF:** "BGPay: An Incentive-Compatible Mechanism for BGP Hijack Filtering" (arXiv:2608.25165v1) identifies this structural incentive misalignment in RPKI/ROV deployment and evaluates 1K real hijack incidents to design a standing-bounty market alternative. ([source](http://arxiv.org/abs/2608.25165v1))

### `NET-066` — ipv6_bgp_router_id (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER derive a BGP Router ID from an IPv6 loopback or apply 16-bit-ASN RID encoding when running 32-bit ASNs in an IPv6-only network.
- **WHEN:** Deploying BGP speakers on IPv6-only infrastructure where no public IPv4 loopback exists and 32-bit AS numbers are in use.
- **WHY:** The BGP Router ID remains a strict 32-bit identifier that cannot fit a 128-bit IPv6 address, and the ASN-plus-local-suffix scheme in draft-dupont-durand-idr-ipv6-bgp-routerid-01 works only for 16-bit ASNs; furthermore, BGP uses colliding RIDs on a peering transport to detect duplicate sessions and tear down the existing session.
- **PROOF:** draft-dupont-durand-idr-ipv6-bgp-routerid-01 16-bit ASN limitation noted in NetworkEngineering.SE 'How to choose a BGP router ID when using IPv6 only?' ([source](https://networkengineering.stackexchange.com/questions/510/how-to-choose-a-bgp-router-id-when-using-ipv6-only))

### `NET-068` — bgp_multipath_relax (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enable bgp bestpath as-path multipath-relax expecting eBGP-plus-iBGP load-balancing or trivial per-flow path attribution in a transit AS.
- **WHEN:** Using Cisco's hidden 'bgp bestpath as-path multipath-relax' (CSCea19918) across multiple upstream providers with equal AS_PATH lengths.
- **WHY:** Even with multipath-relax, candidate routes must still match Weight, Local-Pref, Origin, MED, and AS_PATH length, and BGP will never load-balance between eBGP and iBGP paths; furthermore, spraying across different ASNs obscures which upstream path user traffic took, complicating performance troubleshooting and NetFlow attribution in transit SPs.
- **PROOF:** Cisco bug/feature CSCea19918 analysis in NetworkEngineering.SE 'BGP multipath with different ASNs feasible for production networks?' ([source](https://networkengineering.stackexchange.com/questions/2391/bgp-multipath-with-different-asns-feasible-for-production-networks))

### `NET-072` — bgp_keepalive_vs_tcp_keepalive (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on TCP SO_KEEPALIVE instead of BGP's native KEEPALIVE and Hold Timer mechanism to detect dead BGP peers.
- **WHEN:** Operating BGP sessions over TCP across heterogeneous router operating systems and intermediate firewalls.
- **WHY:** Per RFC 1122, TCP keepalives are optional, default to off, use zero-data duplicate ACK segments that TCP does not reliably transmit (forbidding dead-connection declaration on missed probes), and are often dropped by firewalls—making deterministic hold-timer expiry impossible without BGP's 19-byte KEEPALIVE.
- **PROOF:** RFC 1122 TCP keepalive unreliability requirement cited in NetworkEngineering.SE 'Why BGP implements its own keepalive instead of using tcp keepalive?' ([source](https://networkengineering.stackexchange.com/questions/7207/why-bgp-implements-its-own-keepalive-instead-of-using-tcp-keepalive))

### `NET-130` — pole_attachment_make_ready_costs (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT budget aerial fiber builds assuming simple strand-lashing costs without capital reserves for full pole replacements and sequential make-ready delays.
- **WHEN:** Stringing aerial FTTH cable on third-party utility poles in rural or aging corridors as a low-CapEx alternative to underground trenching.
- **WHY:** Pole owners routinely charge the new attacher thousands of dollars per pole for full replacements of pre-existing NESC structural deficits while sequential relocations across power, phone, and cable attachers stall builds 6-18 months, blowing past grant milestones and budgets.
- **PROOF:** FCC Section 224 records and Katapult Engineering audits show sequential multi-attacher delays stretching 6-18 months per application and pole owners issuing make-ready bills of thousands of dollars per pole to replace pre-existing deficient poles. ([source](https://www.katapultengineering.com/blog/three-reasons-why-make-ready-matters))

### `NET-133` — ngso_milestone_spectrum_priority (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat FCC 50% NGSO satellite deployment milestones as soft scheduling targets whose launch slippage incurs only minor administrative delays.
- **WHEN:** Deploying a Non-Geostationary Satellite Orbit (NGSO) broadband constellation under FCC spectrum-sharing and milestone regimes.
- **WHY:** FCC anti-warehousing rules require 50% constellation deployment by a hard statutory date; factory or rocket launch bottlenecks force conditional waivers that strip spectrum priority rights on late satellites, subordinating the fleet to interference from rival constellations.
- **PROOF:** On June 5, 2026, the FCC Space Bureau granted Amazon Project Kuiper a limited extension of its July 2026 50% milestone (~1,618 satellites) to July 30, 2027, under punitive conditions temporarily stripping spectrum priority rights for late-launched satellites. ([source](https://www.fcc.gov/document/sb-acts-kuipers-request-extend-or-waive-interim-milestone))

### `NET-137` — bgp_optimizer_more_specific_leak (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy internal BGP traffic-engineering optimizers that de-aggregate /20 or larger customer prefixes into /21+ more-specifics without NO_EXPORT tagging, RPKI maxLength validation, and transit prefix filtering.
- **WHEN:** When running automated BGP path optimizers or accepting customer/peer BGP announcements in multi-homed transit networks.
- **WHY:** Because Longest Prefix Matching strictly prefers more-specific /21 routes over legitimate /20 aggregates, any optimizer-synthesized sub-prefix that leaks past missing NO_EXPORT communities, IRR as-set filters, or RPKI maxLength checks hijacks global traffic into undersized edge networks.
- **PROOF:** Cloudflare June 24, 2019 deep-dive postmortem: DQE Communications (AS33154) used a Noction BGP optimizer that split Cloudflare's 104.26.0.0/20 (ROA maxLength=20) into /21s and leaked 101 prefixes via customer Allegheny Technologies (AS396531) and Verizon (AS701), attracting ~15% of Cloudflare's global traffic for 2+ hours (10:34-12:38 UTC). ([source](https://blog.cloudflare.com/the-deep-dive-into-how-verizon-and-a-bgp-optimizer-knocked-large-parts-of-the-internet-offline-monday/))

### `NET-138` — bgp_tier1_aspath_filtering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER accept a BGP route announcement from a customer or peer session when its AS-PATH already contains another Tier-1 transit ASN.
- **WHEN:** When writing ingress BGP AS-PATH import policies on Tier-1 transit and settlement-free peering routers.
- **WHY:** By definition Tier-1 networks are settlement-free full-mesh peers without upstream transit providers; seeing another Tier-1 ASN behind a customer or peer proves a valley-free routing violation (route leak) that diverts global traffic through non-transit paths.
- **PROOF:** Cloudflare June 24, 2019 BGP leak postmortem: Verizon (AS701) propagated leaked paths like 701_396531_33154_3356_13335 containing Tier-1 AS3356 (Level3) or AS174 (Cogent), whereas Telia (AS1299), NTT (AS2914), and AT&T (AS7018) rejected any peer route containing another Tier-1 ASN and suffered zero traffic disruption. ([source](https://blog.cloudflare.com/the-deep-dive-into-how-verizon-and-a-bgp-optimizer-knocked-large-parts-of-the-internet-offline-monday/))

### `NET-140` — bgp_policy_term_ordering_and_stagger (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT exclude high-criticality architectural tiers from early canary stages of a stepped network rollout, and NEVER approve sequential BGP policy diffs that reorder accept terms below explicit-reject terms.
- **WHEN:** When deploying sequential router policy changes across heterogeneous data-center topologies such as spine-leaf Multi-Colo PoPs.
- **WHY:** Because BGP policy terms execute top-to-bottom, subtle term reordering behind a catch-all reject silently withdraws critical internal prefixes; if the rollout schedule omits the new architectural tier until the final batch, the very first exposure hits all critical hubs simultaneously while breaking out-of-band management and internal load distribution.
- **PROOF:** Cloudflare June 21, 2022 outage postmortem: reordering terms in AGGREGATES-OUT placed 4-ADV-SITE-LOCALS and 6-ADV-SITE-LOCALS below REJECT-THE-REST, while the stagger plan skipped all 19 Multi-Colo PoP (MCP) spines until the final step—withdrawing site-local prefixes at 4% of PoPs carrying 50% of global requests for 75 minutes (06:27-07:42 UTC), breaking Multimog load balancing so small clusters overloaded and causing manual rollback collisions. ([source](https://blog.cloudflare.com/cloudflare-outage-on-june-21-2022/))

### `NET-142` — bgp_rtbh_hijack_and_rpki_valid_leak (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on RPKI Route Origin Validation alone to block BGP route leaks or accept third-party /32 Remote-Triggered Blackhole (RTBH) announcements under loose IRR AS-SET filters.
- **WHEN:** When designing BGP route-leak defenses, DFZ prefix-length policies, and DDoS Remote-Triggered Blackhole ingestion filters.
- **WHY:** RPKI ROAs only attest origin AS and maxLength—they cannot detect an RPKI-Valid path leak (requiring ASPA or OTC) and are routinely bypassed on RTBH sessions where permissive AS-SET filters let unauthorized networks inject /32 blackhole routes for anycast IPs.
- **PROOF:** Cloudflare June 27, 2024 1.1.1.1 incident postmortem: AS262504 leaked 1.1.1.0/24 upstream via AS1031 with valid origin AS13335 (making the Type-1 valley leak RPKI-Valid), while AS267613 originated an unauthorized 1.1.1.1/32 that a Tier-1 provider accepted as an RTBH blackhole route under loose AS-SET filtering, dropping 1.1.1.1 traffic across 300+ networks in 70 countries. ([source](https://blog.cloudflare.com/cloudflare-1111-incident-on-june-27-2024/))

### `NET-152` — igp_bgp_route_redistribution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER operate distribution-to-core routers without hard ingress prefix-count and LSA overload limits enforced in the core control plane
- **WHEN:** When modifying or cleaning up ACL route-policy filters on distribution routers bridging external BGP tables and the internal IP core
- **WHY:** Deleting a single route filter floods full external internet routing tables into core routers never dimensioned for that scale, exhausting control-plane CPU and memory within minutes and causing continuous BGP session flapping.
- **PROOF:** Rogers Communications (AS812) July 8, 2022 outage (Cloudflare Radar): after BGP update spikes at 08:15–08:45 UTC and prefix withdrawals, core sessions flapped for >17 hours until partial recovery around July 9, 01:00 UTC due to missing router overload protection. ([source](https://blog.cloudflare.com/cloudflares-view-of-the-rogers-communications-outage-in-canada/))

### `NET-074` — cisco_route_map_community_additive (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit the 'additive' keyword in a Cisco BGP route-map 'set community' statement when intending to append a community to routes.
- **WHEN:** Modifying outbound or inbound BGP route-maps on Cisco IOS to tag prefixes that may already carry existing BGP communities.
- **WHY:** Without the 'additive' keyword, Cisco's 'set community' action silently replaces and strips all pre-existing communities on the prefix instead of appending the new one, breaking downstream or upstream community-driven traffic engineering and policy signaling.
- **PROOF:** Cisco IOS route-map 'set community' overwrite pitfall in NetworkEngineering.SE 'Cisco BGP - see communities on advertised-routes?' ([source](https://networkengineering.stackexchange.com/questions/5433/cisco-bgp-see-communities-on-advertised-routes))

## Tier A — Empirical Failure Modes & Postmortems (44)

### `NET-048` — ca_issuance_bgp_hijack_lockdown (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** DO NOT leave critical domains open to automated 'spur of the moment' TLS certificate issuance across default trusted CAs when defending against BGP hijacking.
- **WHEN:** When protecting high-value domains or Anycast DNS services where a BGP hijacker can temporarily intercept validation traffic to some or all CA vantage points.
- **WHY:** Major browser/OS root stores (Chrome/Android, Safari/iOS, Firefox) trust dozens of CAs capable of issuing valid certificates upon observing network control; without DNSSEC-secured CAA records forbidding other CAs and contractual rules requiring explicit security-team approval at chosen CAs, a BGP hijacker can obtain a valid certificate during a route hijack.
- **PROOF:** Cloudflare 1.1.1.1 BGP hijack thread (tialaramex & Lennie analysis of Let's Encrypt HTTP validation, dozens of cross-browser root CAs, and contractual security approval + DNSSEC CAA lockdown). ([source](https://news.ycombinator.com/item?id=17178905))

### `NET-049` — dnssec_abort_ttl_blackout (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT abruptly disable DNSSEC signing or strip signatures mid-incident when newly deployed DNSSEC immediately causes resolution failures.
- **WHEN:** When DNSSEC has just been turned on and recursive resolvers across the Internet have already cached the zone's DNSSEC state and TTLs.
- **WHY:** Just like misconfigured HSTS headers or long-TTL DNS records, cached DNSSEC expectations persist in recursive resolvers until their TTLs expire; turning DNSSEC off abruptly leaves resolvers rejecting now-unsigned responses, taking the entire site offline with no recourse except waiting out the cached TTLs.
- **PROOF:** Slack DNSSEC outage discussed in HN 'Possible BGP hijack' thread (tptacek & teddyh: pulling the plug on DNSSEC after immediate failures 'blows your whole site off the Internet' until caches expire). ([source](https://news.ycombinator.com/item?id=30561518))

### `NET-050` — rpki_origin_validation_spoofing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT treat RPKI Origin Validation (ROA checking) alone as an effective defense against intentional malicious BGP hijacking.
- **WHEN:** When securing BGP peering or transit edges against deliberate route hijacks rather than accidental origin misconfigurations.
- **WHY:** RPKI Origin Validation only checks whether the origin ASN at the end of the AS_PATH matches a published ROA for the prefix; a malicious hijacker can simply spoof the legitimate owner's ASN as the origin in the announced AS_PATH, passing RPKI origin checks unless path policies such as Peer Lock are enforced.
- **PROOF:** China Telecom BGP hijacking analysis (lima explaining why RPKI origin validation fails against spoofed origins, contrasting it with NTT's Peer Lock mechanism). ([source](https://news.ycombinator.com/item?id=20978928))

### `NET-057` — doh_ip_cert_cabf_hijack (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** DO NOT assume HTTPS or DNS-over-HTTPS (DoH) certificate validation prevents traffic interception during a BGP hijack of the server's IP address.
- **WHEN:** When a BGP hijacker diverts routes to a target IP near a CA's validation vantage point and no CAA/DNSSEC restriction blocks HTTP-based IP validation.
- **WHY:** Under CA/B Forum Section 3.2.2.5.1 (Agreed-Upon Change to Website under '/.well-known/'), any unconstrained CA in the client's root store that observes the request token over the hijacked route will issue a valid, trusted TLS certificate covering that IP address directly to the BGP hijacker.
- **PROOF:** Taiwan Public DNS BGP hijack thread (toast0 citing CA/B Forum Section 3.2.2.5.1 '/.well-known/' HTTP validation enabling hijacked-IP certificate issuance). ([source](https://news.ycombinator.com/item?id=20049393))

### `NET-100` — upstream_connection_termination (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume enabling TCP keep-alives or tuning/disabling Envoy idle timeouts will resolve intermittent 503 UC connection_termination errors
- **WHEN:** When an xDS-configured Envoy edge proxy (v1.16/v1.17) emits sporadic 503 UC (upstream_reset_before_response_started{connection_termination}) under heavy continuous traffic
- **WHY:** On busy clusters receiving constant request volume, upstream connections are not sitting idle; disabling idle timeouts or enabling TCP keep-alives has zero effect when upstream resets occur mid-request before response headers start (~1-2 per 100,000 requests).
- **PROOF:** envoyproxy/envoy#14981: Production Envoy v1.16/v1.17 edge fleet hit 1-2 per 100,000 503 UC responses on high-traffic clusters despite TCP keep-alives and disabled idle timeouts. ([source](https://github.com/envoyproxy/envoy/issues/14981))

### `NET-112` — lua_http_filter_body_mutation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT configure an envoy.lua HTTP response filter expecting response_handle:body():set(...) to rewrite non-200 or upstream-failure response bodies.
- **WHEN:** When attempting to use inline Lua scripts inside envoy.http_connection_manager to substitute fallback JSON bodies on non-200 responses.
- **WHY:** Envoy's Lua HTTP filter lacks support for setting or overwriting response body contents via response_handle:body():set(...), leaving fallback error-body rewriting unimplemented in Lua and letting raw upstream error text pass through.
- **PROOF:** GitHub issue envoyproxy/envoy#5998 requesting response_handle:body():set('[]') capability in envoy.lua because setting response body contents in Lua was unsupported. ([source](https://github.com/envoyproxy/envoy/issues/5998))

### `NET-150` — conntrack_node_ram_coupling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER halve worker node RAM sizes while sharding downstream microservices behind high-RPS proxy pods without explicitly overriding kernel nf_conntrack_max.
- **WHEN:** When downsizing Kubernetes node machine types to lower-RAM SKUs or increasing downstream service shard fan-out behind proxy pods.
- **WHY:** Linux and GKE kernels size nf_conntrack_max proportionally to node RAM (~5 entries per MB on GKE); cutting node memory in half slices connection-tracking table capacity by 50% at the exact moment downstream sharding multiplies active NAT flows, silently filling conntrack and resetting TCP/HTTP connections.
- **PROOF:** Loveholidays 2020 conntrack postmortem (10,000+ RPS aggregation proxy spiking 4x): halving node pool RAM while sharding a 100+ instance downstream service doubled tracked flows while halving GKE's RAM-proportional nf_conntrack_max (~5 entries/MB), exhausting node_nf_conntrack_entries and causing org.apache.http.NoHttpResponseException and HAProxy connection resets. ([source](https://deploy.live/blog/kubernetes-networking-problems-due-to-the-conntrack/))

### `NET-061` — enterprise_bgp_multihoming (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enforce per-ISP traffic symmetry in a dual-provider BGP design using PBR and HSRP with isolated edge routers.
- **WHEN:** Dual-router, dual-ISP enterprise multihoming where each provider supplies a /24 and only advertises a default route.
- **WHY:** Internet packet routing is inherently asymmetric across independently routed paths; forcing symmetry via PBR and HSRP with no inter-router routing adds fragile protocol moving parts and breaks optimal destination-based forwarding, which instead requires full BGP routes on connected border routers plus an OSPF-originated default inward.
- **PROOF:** NetworkEngineering.SE 'Better Enterprise Multihoming' analysis of dual-router PBR/HSRP symmetry failure ([source](https://networkengineering.stackexchange.com/questions/76/better-enterprise-multihoming))

### `NET-134` — burstable_transit_ddos_exposure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER buy unmitigated 95th-percentile burstable IP transit without upstream scrubbing or automated BGP FlowSpec/RTBH cutoff within 30 minutes.
- **WHEN:** When operating colocation cages or VPS racks billed on 5-minute 95th-percentile port polling across a 30-day billing cycle.
- **WHY:** The discarded top 5% of 5-minute samples covers only ~36 cumulative hours per month; once rolling or multi-day volumetric DDoS attacks exhaust that 36-hour grace window, un-scrubbed flood traffic entering your port redefines your 95th-percentile billing rate to the attack peak.
- **PROOF:** Colocation 95th-percentile transit polls ports every 5 minutes and discards the top 5% (~36 hours per 30-day month); multi-day DDoS floods exceeding 36 cumulative hours reset the billable rate near the flood peak, turning a 50 Mbps baseline under a 1 Gbps flood into thousands of dollars in overages. ([source](https://guardx.to/learning/95th-percentile-billing))

### `NET-070` — ixp_ipv6_junos_prefix_filtering (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER apply published Juniper IPv6 BGP filter snippets verbatim or reject 2001::/32 and 2002::/16 with 'orlonger' on an IXP eBGP policy.
- **WHEN:** Writing Junos IPv6 eBGP ingress route-filters for IXP peers where Teredo (2001::/32) and 6to4 (2002::/16) aggregates are allowed.
- **WHY:** Commonly referenced online IPv6 filter guides contain a buggy Juniper syntax example, and using 'orlonger' on 2001::/32 or 2002::/16 blocks legitimate /32 and /16 transition blocks whereas matching 'exact next policy' and explicitly rejecting 'longer'—followed by /49-/128 on 2000::/3 and catch-all 0::/0 orlonger—is required.
- **PROOF:** Buggy online Juniper IPv6 filter warning and corrected Junos term ebgp-relaxed in NetworkEngineering.SE 'How to filter non-bogon prefixes received via BGP from an Internet Exchange(IXP)?' ([source](https://networkengineering.stackexchange.com/questions/363/how-to-filter-non-bogon-prefixes-received-via-bgp-from-an-internet-exchangeixp))

### `NET-119` — coax_preventive_maintenance (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT skip baseline coax logging or dismiss a sudden drop in measured SWR as an improvement in your antenna.
- **WHEN:** Maintaining outdoor tower or mast coax runs exposed to UV, moisture, mechanical stress, foot traffic, or animals.
- **WHY:** UV cracking, water ingress, crushing, and animal chews progressively raise cable attenuation over its lifespan; higher attenuation absorbs more reflected wave on the round trip, causing the shack SWR reading to drop artificially even as the feedline fails.
- **PROOF:** DXEngineering ('The Truth about SWR: Debunking the Myths and Misunderstandings') showing severely degraded 10-year-old tower coax and advising annual physical inspections plus baseline logging because a sudden SWR drop signals cable damage. ([source](https://www.youtube.com/watch?v=L1_NLEpsW90))

### `NET-054` — bgp_direct_peer_only_filtering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on direct-session BGP prefix filters against a high-risk network while accepting unfiltered routes from lateral Tier-1 or transit peers.
- **WHEN:** When a major transit network blocks hijacked prefixes on a direct peer link but maintains permissive route acceptance from other transit providers.
- **WHY:** The blocked origin AS (e.g., Rostelecom AS12389) simply announces the hijacked routes to a permissive neighbor (Rascom AS20764), which propagates them through a major transit peer (Cogent AS174) back to the filtering Tier-1 (Level3 AS3356), bypassing the direct filter and still diverting traffic albeit with a longer AS_PATH.
- **PROOF:** April 2020 Rostelecom AS12389 BGP hijack (jlgaddis path trace: Level3 AS3356 filtered AS12389 directly, yet accepted the hijacked prefixes via Rascom AS20764 -> Cogent AS174 -> Level3 AS3356). ([source](https://news.ycombinator.com/item?id=22789754))

### `NET-058` — caa_http_validation_method_gap (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:proverif_tamarin`)
- **DON'T:** DO NOT publish a CAA record permitting an automated CA (such as Let's Encrypt) without restricting validation to DNS-only methods and signing the zone with DNSSEC.
- **WHEN:** When configuring CAA policies to prevent unauthorized TLS certificate issuance during an active BGP prefix hijack.
- **WHY:** Allowing a CA in CAA without forbidding HTTP-based validation lets a BGP hijacker pass HTTP challenge checks on the hijacked prefix; only combining DNSSEC-signed CAA records with CA policies/OIDs that require DNS validation closes the HTTP-hijack issuance path.
- **PROOF:** Taiwan Public DNS BGP hijack thread (tialaramex explanation of using DNSSEC-protected CAA with Ten Blessed Methods OIDs to enforce DNS-only Let's Encrypt validation). ([source](https://news.ycombinator.com/item?id=20049393))

### `NET-060` — bgp_as_path_forensic_spoofing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT treat an observed AS_PATH in BGP monitoring logs (such as BGPMon) as proof that the trailing AS actually originated the hijacked announcement.
- **WHEN:** When performing post-incident attribution of a multi-hop BGP hijack using public route-collector path traces.
- **WHY:** BGP lacks cryptographic path validation, so any intermediate AS along the propagation chain—or the collector peer itself—can fabricate or spoof trailing ASNs in the AS_PATH attribute, falsely attributing a hijack to a downstream network (e.g., China Telecom) when an upstream peer (e.g., GWU or Lightower) forged the path.
- **PROOF:** US Dept of Energy AS32982 BGP hijack thread (CKN23-ARIN analysis of GWU AS11039 -> Lightower AS46887 -> HE AS6939 -> China Telecom AS4134/4812 path warning it could be spoofed by GWU, Lightower, or BGPMon). ([source](https://news.ycombinator.com/item?id=18776051))

### `NET-093` — edge_error_response_formatting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT expose Envoy directly as a public-facing JSON API edge proxy without configuring custom HTTP error-response generation
- **WHEN:** When deploying Envoy as an external edge proxy in front of public-facing JSON or structured-schema APIs that generate 503s
- **WHY:** Envoy emits plain-text generic bodies such as 'Service Unavailable' on proxy-generated 503 responses instead of structured JSON error payloads, breaking downstream API client parsers unless custom error-response handling is added or another proxy like HAProxy is placed in front.
- **PROOF:** envoyproxy/envoy#1178: Operator had to front Envoy with HAProxy (errorfile 503 /etc/haproxy/503.json) because Envoy returned generic 'Service Unavailable' bodies instead of API-formatted JSON errors. ([source](https://github.com/envoyproxy/envoy/issues/1178))

### `NET-099` — udp_session_affinity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT forward UDP datagrams with source port 0 or break symmetric 4-tuple mapping across upstream endpoints
- **WHEN:** When routing UDP packets through a stateful proxy session manager serving bidirectional or flow-affine upstream hosts
- **WHY:** Source port 0 is invalid for reply/session state and should be dropped, while failing to pin packets sharing the same (src_ip, src_port) to the same (dst_ip, dst_port) breaks UDP session affinity and corrupts multi-packet flows.
- **PROOF:** envoyproxy/envoy#492: UDP proxy spec mandates dropping source port 0 packets and maintaining session affinity from same (src ip, src port) to same (dst ip, dst port). ([source](https://github.com/envoyproxy/envoy/issues/492))

### `NET-101` — database_connection_pooling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely solely on per-client-instance connection pooling directly against PostgreSQL without an intermediate L7 PostgreSQL-aware proxy/pooler
- **WHEN:** When scaling distributed application clients that each maintain direct connection pools to a shared PostgreSQL primary
- **WHY:** Independent client-side pools multiply open backend sessions across instances, exhausting PostgreSQL's connection slots and triggering 'FATAL: remaining connection slots are reserved for non-replication superuser connections' unless fronted by a pooler like PgBouncer or pgpool.
- **PROOF:** envoyproxy/envoy#2861: Direct client-side pooling triggers PostgreSQL 'FATAL: remaining connection slots are reserved for non-replication superuser connections', motivating PgBouncer/pgpool-style proxy pooling. ([source](https://github.com/envoyproxy/envoy/issues/2861))

### `NET-102` — consistent_hash_traffic_splitting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT combine weighted cluster traffic splitting with endpoint-only HashPolicy if session affinity must hold across weighted splits
- **WHEN:** When routing with route.RouteAction.HashPolicy across multiple weighted upstream clusters using Ring Hash or Maglev load balancing
- **WHY:** Consistent hashing only at the endpoint tier cannot preserve affinity if cluster selection itself is non-deterministic; Ring Hash or Maglev must be applied twice—first to deterministically pick the weighted cluster by weight, then to pick the endpoint.
- **PROOF:** envoyproxy/envoy#8167: Preserving session affinity during weighted traffic splitting with route.RouteAction.HashPolicy requires applying Ring Hash/Maglev twice (weighted cluster selection, then endpoint selection). ([source](https://github.com/envoyproxy/envoy/issues/8167))

### `NET-103` — http_connect_tunneling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT keep the HTTP/1.1 codec active or use origin-form URI parsing after accepting a downstream HTTP CONNECT request
- **WHEN:** When an L7 HTTP proxy listener terminates a client CONNECT request to tunnel TCP/TLS traffic to an upstream host
- **WHY:** HTTP CONNECT uses an authority-form request target rather than a standard path and becomes an opaque byte stream once established; the codec must parse the CONNECT authority and downgrade the connection to raw L4 passthrough immediately after sending 200.
- **PROOF:** envoyproxy/envoy#1451: Downstream CONNECT requires updating the codec to parse CONNECT authority and downgrading to L4 after issuing 200 (analogous to WsHandlerImpl). ([source](https://github.com/envoyproxy/envoy/issues/1451))

### `NET-106` — egress_proxy_routing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER configure an Envoy cluster with type ORIGINAL_DST and lb_policy ORIGINAL_DST_LB expecting http_connection_manager to route outbound HTTP traffic by the :authority header.
- **WHEN:** When deploying Envoy as a generic outbound HTTP egress proxy where destination selection is expected from the request's :authority header.
- **WHY:** ORIGINAL_DST operates at the IP/iptables level to forward to the original socket destination rather than reading HTTP :authority headers, so http_connection_manager routes cannot dynamically route arbitrary hostnames through ORIGINAL_DST_LB.
- **PROOF:** GitHub issue envoyproxy/envoy#1606 ("Support generic outbound proxy") documenting that ORIGINAL_DST operates at the IP/iptables level and cannot select cluster destinations from :authority. ([source](https://github.com/envoyproxy/envoy/issues/1606))

### `NET-108` — dynamic_cluster_routing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on RouteAction::cluster_header to route generic outbound proxy traffic to arbitrary hostnames without dynamically provisioning a cluster per host.
- **WHEN:** When configuring http_connection_manager to route egress requests based on a request header across arbitrary external destinations.
- **WHY:** RouteAction::cluster_header only selects among existing named Envoy clusters and cannot plumb an arbitrary hostname down to cluster endpoint selection unless each hostname dynamically generates its own Envoy cluster.
- **PROOF:** GitHub issue envoyproxy/envoy#1606 analyzing RouteAction::cluster_header limitations for generic outbound proxying. ([source](https://github.com/envoyproxy/envoy/issues/1606))

### `NET-109` — latency_aware_load_balancing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume Envoy's least-request or least-loaded load balancing accounts for upstream response latency or cross-zone round-trip time differences.
- **WHEN:** When routing across distributed multi-zone upstreams where some paths traverse intermediate load balancers and endpoint latencies vary significantly.
- **WHY:** Envoy lacks Peak EWMA latency-aware load balancing, so least-request selection ignores heterogeneous network RTT and target processing latencies, failing to automatically prefer closer targets and degrading p99 latency.
- **PROOF:** GitHub issue envoyproxy/envoy#20907 ("Peak EWMA load balancing") documenting that Envoy's least-request LB ignores target latency across multi-zone topologies. ([source](https://github.com/envoyproxy/envoy/issues/20907))

### `NET-110` — http_protocol_versioning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER place Envoy directly in front of legacy HTTP/1.0-only clients expecting default HTTP/1.0 request acceptance without protocol upgrade handling.
- **WHEN:** When ancient or non-upgradable HTTP clients send raw HTTP/1.0 requests (such as GET / HTTP/1.0) to an Envoy HTTP listener.
- **WHY:** Envoy rejects the HTTP/1.0 request by responding with HTTP/1.1 426 Upgrade Required (x-envoy-protocol-version: HTTP/1.1, content-length: 0), causing legacy clients that cannot upgrade to HTTP/1.1 to fail.
- **PROOF:** GitHub issue envoyproxy/envoy#170 ("Support for HTTP/1.0") showing Envoy returning HTTP/1.1 426 Upgrade Required with x-envoy-protocol-version: HTTP/1.1 and content-length: 0 to GET / HTTP/1.0. ([source](https://github.com/envoyproxy/envoy/issues/170))

### `NET-111` — upstream_error_serialization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT expose raw Envoy upstream connection-failure or circuit-breaker error responses directly to API clients that strictly parse JSON payloads.
- **WHEN:** When an upstream service trips a circuit breaker or suffers a connection failure or reset before response headers arrive.
- **WHY:** Envoy emits a plain-text error string ("upstream connect error or disconnect/reset before headers. reset reason: connection failure") instead of valid JSON (such as []), causing strict client JSON parsers to fail.
- **PROOF:** GitHub issue envoyproxy/envoy#5998 documenting JSON client breakage from Envoy's plain-text body "upstream connect error or disconnect/reset before headers. reset reason: connection failure". ([source](https://github.com/envoyproxy/envoy/issues/5998))

### `NET-151` — ingress_endpoint_termination_race (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER close listening sockets immediately on SIGTERM in pods behind Kubernetes Ingress or cloud load balancers without a preStop sleep longer than endpoint reprogramming lag.
- **WHEN:** When pods terminate during rolling updates, HPA scale-downs, or node drains behind asynchronous external Ingress controllers (GCE/ALB/NGINX).
- **WHY:** Kubernetes issues SIGTERM/preStop concurrently with EndpointSlice removal rather than waiting for load-balancer convergence; slow cloud Ingress controllers continue routing new requests to the terminating pod IP for seconds after SIGTERM, converting immediate graceful listener shutdown into client-facing 502 errors.
- **PROOF:** Ravelin July 2019 GKE Ingress postmortem ("Kubernetes' dirty endpoint secret and Ingress"): rolling deployments and integration tests produced intermittent 502 Bad Gateway errors because GCE Ingress removed endpoints slower than parallel SIGTERM delivery, resolved only by sleeping in preStop while continuing to serve requests. ([source](https://philpearl.github.io/post/k8s_ingress/))

### `NET-051` — rir_geography_route_filtering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build Tier-1 or transit BGP route filters by assuming Regional Internet Registry (RIR) prefix allocations are bound to geographic countries or regional ASNs.
- **WHEN:** When designing automated inbound BGP prefix filters across international Tier-1 or large transit peering boundaries.
- **WHY:** RIR assignments (such as RIPE or APNIC) are regional only with respect to the requesting organization, not where the IP space is routed; a European company can legitimately announce RIPE-allocated prefixes anywhere in the world without re-delegation, so geo-RIR blocklists break legitimate global transit instead of replacing recursive IRR AS-SET resolution and Peer Lock.
- **PROOF:** China Telecom BGP hijacking thread (lima refuting abalashov's proposal to block non-PRC prefixes announced by China Telecom using APNIC delegation lists). ([source](https://news.ycombinator.com/item?id=20978928))

### `NET-052` — cross_rir_prefix_announcement_blacklisting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT announce IP blocks registered in one RIR (such as RIPE) out of an ASN located in a different RIR (such as a US/ARIN ASN) without matching provenance.
- **WHEN:** When originating multiple /20 or similar customer IP blocks across mismatched RIR jurisdictions from a single autonomous system.
- **WHY:** Reputation and anti-abuse monitors such as Spamhaus continuously scan global BGP tables for suspicious cross-RIR announcements; originating 15-20 RIPE-registered /20 prefixes from a US ASN triggers automated hijack/abuse heuristics and causes mass IP blocklisting (~20,000 IPs flagged at once).
- **PROOF:** Hacking Team BGP hijack thread (spamlord postmortem of announcing 15-20 RIPE /20 blocks from a US ASN, resulting in Spamhaus automatically flagging ~20,000 IPs). ([source](https://news.ycombinator.com/item?id=9864152))

### `NET-055` — irr_database_blind_trust_scaling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT trust non-RIR Internet Routing Registry (IRR) databases like AltDB as clean ground truth or compile full IRR prefix lists into router inbound filters without scale benchmarking.
- **WHEN:** When automating inbound BGP prefix-filter generation across carrier routers using third-party IRR records outside cleaned RIR registries.
- **WHY:** Non-RIR IRRs contain extensive stale objects and unverified proxy registrations that poison automated filters, and router control/data planes suffer major performance hits when ingesting huge vendor-expanded prefix lists at scale compared to deploying RPKI Origin Validation.
- **PROOF:** Large-Scale BGP Hijack thread (kitteh analysis of AltDB proxy registrations/junk objects vs RIPE cleanup, and NANOG presentations on router performance hits from large IRR filter imports). ([source](https://news.ycombinator.com/item?id=22789754))

### `NET-056` — bgp_loa_vs_rpki_upstream_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume RPKI ROAs and IRR objects eliminate paper Letters of Authorization (LOAs) across US transit providers—or that paper LOAs work in Europe.
- **WHEN:** When turning up newly allocated IP prefixes across multi-regional transit upstreams in both ARIN (US) and RIPE (EU) markets.
- **WHY:** Operational acceptance practices diverge sharply by region: US upstreams frequently disregard RPKI/ROA/IRR records and block prefix announcement without a signed paper LOA, whereas European upstreams rely on registry records and discard paper LOAs, stalling turn-ups if region-specific authorization isn't prepared.
- **PROOF:** Large-Scale BGP Hijack thread (dylz operational report: US upstream ignores RPKI/ROA/IRR and demands dead-tree LOAs, while EU upstreams reject dead-tree LOAs). ([source](https://news.ycombinator.com/item?id=22789754))

### `NET-065` — bgp_community_propagation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT tag outbound routes with third-party carrier LOCAL_PREF communities expecting them to steer traffic at non-adjacent remote ASes.
- **WHEN:** Configuring active/passive Internet multihoming by attaching other providers' customer LOCAL_PREF communities to backup-path announcements.
- **WHY:** Upstream providers normally strip BGP communities before readvertising routes upstream or downstream—and customer LOCAL_PREF communities are intended strictly for direct customers—so remote ASes never receive the community signal; steering multiple remote ASes onto a backup path requires 2-3x AS_PATH prepending instead.
- **PROOF:** Attempted multi-carrier LOCAL_PREF community tagging (3356:70, 1299:50) in NetworkEngineering.SE 'Is it possible to remotely influence BGP localpref?' ([source](https://networkengineering.stackexchange.com/questions/1518/is-it-possible-to-remotely-influence-bgp-localpref))

### `NET-067` — bgp_rtbh_ddos_mitigation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on destination RTBH to keep a targeted host online or local border Source-Based RTBH to prevent link saturation during a DDoS.
- **WHEN:** Single-homed enterprise network experiencing a volumetric multi-source DDoS attack from a remote AS against local web servers.
- **WHY:** Destination-based RTBH sacrifices the attacked IP by blackholing all traffic to it (leaving it unreachable to save the rest of the network), while Source-Based RTBH enforced only at your border router still lets attack packets hit and saturate your WAN circuit—and fails against thousands of DDoS source IPs—unless pushed upstream to an RTBH-capable ISP.
- **PROOF:** Single-homed enterprise DDoS RTBH mechanics in NetworkEngineering.SE 'Use BGP to defend against a DDoS attack originating from remote AS' ([source](https://networkengineering.stackexchange.com/questions/10857/use-bgp-to-defend-against-a-ddos-attack-originating-from-remote-as))

### `NET-076` — ipv6_bgp_legacy_32_filtering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume /33 through /48 IPv6 announcements guarantee deterministic path selection across every DFZ transit AS.
- **WHEN:** When announcing /48 or other /33-/48 IPv6 prefixes over eBGP for multihoming or traffic engineering across heterogeneous transit networks.
- **WHY:** Some autonomous systems still filter IPv6 BGP updates longer than /32; even when those ASes maintain reachability via a default route, more-specific /48 announcements are discarded by their ingress filters, breaking granular path selection and traffic engineering across them.
- **PROOF:** StackExchange Network Engineering topic 'What is the maximum prefix size routed in the IPv6 Internet?' noting ASes still filtering longer than /32 (citing Verizon as a historical hold-out) while relying on a default route. ([source](https://networkengineering.stackexchange.com/questions/571/what-is-the-maximum-prefix-size-routed-in-the-ipv6-internet))

### `NET-077` — ipv6_rir_allocation_filtering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deaggregate an RIR-assigned /32 IPv6 block into smaller prefixes without advertising the /32 allocation itself.
- **WHEN:** When an operator holds a /32 IPv6 allocation under RIR allocation policies and advertises IPv6 prefixes over eBGP to upstream or peer ASes.
- **WHY:** Certain ASes enforce strict prefix-length filters derived from documented RIR allocation policies, requiring a /32 assignment to be announced as a /32 and rejecting disaggregated sub-prefixes that violate the expected allocation boundary.
- **PROOF:** StackExchange Network Engineering topic 'What is the maximum prefix size routed in the IPv6 Internet?' detailing ASes that filter on RIR allocation lengths and require a /32 allocation to be advertised as /32. ([source](https://networkengineering.stackexchange.com/questions/571/what-is-the-maximum-prefix-size-routed-in-the-ipv6-internet))

### `NET-094` — proxy_extension_runtimes (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT choose Envoy WASM L7 filters when you need low-overhead request-path throughput or direct reuse of existing GoLang SDKs
- **WHEN:** When extending Envoy HTTP/2 or gRPC L7 filters in a service mesh while integrating Go-based components such as Dapr SDKs
- **WHY:** Envoy's WASM extension runtime incurs large performance loss due to experimental-stage execution and memory-copy overhead, cannot directly reuse existing GoLang SDKs, and forces developers to rewrite and transform network I/O against the WASM ABI.
- **PROOF:** envoyproxy/envoy#15152: L7 extension benchmark comparison notes WASM suffers large performance loss, cannot reuse existing GoLang SDKs, and requires transforming network I/O. ([source](https://github.com/envoyproxy/envoy/issues/15152))

### `NET-095` — proxy_extension_runtimes (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy CGO-bridged GoLang L7 extensions inside Envoy when strict sandbox isolation or predictable C++-level tail latency is mandatory
- **WHEN:** When running untrusted third-party filter logic or latency-sensitive C++ Envoy data-plane workers with embedded GoLang HTTP filters
- **WHY:** Unlike WASM sandboxes, an embedded CGO GoLang filter shares process isolation boundaries less strictly with the Envoy C++ host and embeds the Go runtime inside the worker path, introducing Go runtime overhead and memory/execution coupling.
- **PROOF:** envoyproxy/envoy#15152: Architecture trade-off table documents that GoLang CGO extensions have weaker isolation than WASM and introduce Go runtime performance overhead. ([source](https://github.com/envoyproxy/envoy/issues/15152))

### `NET-107` — egress_dns_resolution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER design an Envoy egress proxy topology that depends on Envoy synchronously resolving DNS in the HTTP request forwarding path.
- **WHEN:** When backend processes behind Envoy lack direct network/DNS access and rely on Envoy to resolve arbitrary outbound hostnames per request.
- **WHY:** Envoy enforces the invariant that it never synchronously resolves DNS in the forwarding path, leaving un-resolved dynamic hostnames unroutable unless handled via IP-level ORIGINAL_DST forwarding or pre-configured clusters.
- **PROOF:** GitHub issue envoyproxy/envoy#1606 citing Envoy's documented behavior: "Envoy never synchronously resolves DNS in the forwarding path". ([source](https://github.com/envoyproxy/envoy/issues/1606))

### `NET-124` — station_amplifier_vs_antenna_roi (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER buy a 1500-watt legal-limit amplifier before fixing coax attenuation and antenna SWR losses on your primary bands.
- **WHEN:** Budgeting major station upgrades ($7,000+ amplifier range) to boost on-air signal strength.
- **WHY:** Feedline loss scales sharply with frequency (e.g., 9% loss on 40m vs 18.33% on 6m in just 50 ft of coax before SWR loss), and combined with high SWR can eat two-thirds of your amplifier's output; investing first in low-loss coax (e.g., LMR-400) or a resonant/gain antenna yields far more ERP per dollar and avoids feeding high power into mismatched lines.
- **PROOF:** Oklahoma Ham Radio (David) in 'SWR and Feedline Losses' calculating that feedline + SWR loss cuts 15m output to ~33% and explaining why investing in a motorized resonant/gain antenna (like a SteppIR) beats buying a $7,000 amplifier first. ([source](https://www.youtube.com/watch?v=eQKxbSWEyzM))

### `NET-127` — mvno_qci_deprioritization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER market an MVNO plan as comparable to native postpaid service while buying only the host MNO's lowest wholesale QCI priority tier.
- **WHEN:** Operating a consumer or enterprise wireless MVNO reliant on capacity-constrained urban or event-heavy Tier-1 MNO cell sites.
- **WHY:** Host MNOs map standard wholesale MVNO traffic to lower QoS Class Identifier lanes (such as QCI 9) than native postpaid users; on congested towers, MVNO packets are pushed to the back of the queue, causing unusable stalls that spike subscriber churn before CAC is recovered.
- **PROOF:** Carrier QCI tier benchmarks show Verizon base Visible and budget AT&T/Verizon MVNOs run permanently at QCI 9 (deprioritized behind QCI 8/7 postpaid), forcing brands like Visible+ and US Mobile to buy QCI 8 priority lanes to curb congestion-driven churn. ([source](https://coveragecritic.com/mobile-phone-service/verizons-data-prioritization-and-deprioritization/))

### `NET-128` — ftth_trenching_drop_cost_overrun (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT budget underground FTTH builds on blended average cost-per-passing estimates without isolating asphalt restoration and final-drop activation CapEx.
- **WHEN:** Deploying underground last-mile fiber across rocky soil, municipal asphalt cuts, or low-density suburban/rural street grids.
- **WHY:** Excavation, conduit, and asphalt restoration costs scale steeply with ground hardness, while the final 10-20 meter premises drop adds $300-$500 per connected customer; combined overruns push payback past 8-12 years and destroy target 12-18% IRRs.
- **PROOF:** FTTH unit-cost benchmarks place civil trenching and surface restoration at $20 to >$80 per linear meter plus $300-$500 per home for final 10-20 meter drops and ONT installation, driving gross construction above $800-$1,100 baseline CPP targets. ([source](https://fiber-products.com/fibre-civil-works-costs-per-metre-2026/))

### `NET-129` — mdu_right_of_entry_stranding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER count Multi-Dwelling Unit (MDU) addresses in "homes passed" underwriting or CapEx release gates until executed Right-of-Entry (ROE) agreements are signed.
- **WHEN:** Deploying urban or suburban fiber or fixed wireless footprints where apartment and condo complexes form a core share of projected passings.
- **WHY:** Trenching fiber past an MDU counts as a home passed on investor decks but yields 0% serviceable households if landlords block interior access or enforce legacy exclusive-wiring deals, locking up street CapEx with zero revenue conversion.
- **PROOF:** ISE Magazine and Adtran MDU deployment analyses document how unexecuted Right-of-Entry agreements and interior wiring hurdles strand street-passed MDU complexes in an unmonetizable availability gap, forcing staged common-pathway builds before drop CapEx. ([source](https://www.isemag.com/fttx-optical-networks/article/55408527/mdu-fiber-has-reached-its-later-moment))

### `NET-143` — bgp_max_prefix_session_teardown (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT push routing-table updates to DDoS scrubbing centers without validating advertised prefix counts against peer BGP maximum-prefix session limits.
- **WHEN:** When generating or modifying BGP route announcements for anycasted DDoS scrubbing centers or customer transit sessions.
- **WHY:** BGP peers enforce hard maximum-prefix thresholds that automatically tear down the entire peering session when exceeded, converting an unintended prefix-table growth into a complete loss of reachability to scrubbing centers.
- **PROOF:** ThousandEyes analysis of Akamai's June 17, 2021 Prolexic Routed outage: inadvertently exceeding a routing table / maximum-prefix limit caused peering service providers to drop BGP connections to Akamai Prolexic scrubbing centers, producing widespread packet loss and loss of reachability across customer networks. ([source](https://www.thousandeyes.com/blog/akamai-prolexic-routed-outage-analysis))

### `NET-153` — carrier_core_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER place cellular mobile, fixed wireline, emergency 911, and payment networks behind a single shared IP routing core
- **WHEN:** When consolidating national Tier-1 telecom transport across mobile, broadband, and critical public-safety services for cost efficiency
- **WHY:** Shared IP core convergence eliminates cross-medium failure isolation: a single control-plane crash simultaneously knocks out wireless voice/data, wired broadband, emergency 911 calling, and payment clearing nationwide.
- **PROOF:** Rogers Communications July 8, 2022 outage (CRTC/Xona Partners review, CBC 2024): wireless and wireline sharing a common IP core caused a 26-hour outage cutting 12 million Canadians off from mobile, home internet, and 911, prompting Rogers to build a separate wireless core. ([source](https://www.cbc.ca/news/politics/rogers-outage-human-error-system-deficiencies-1.7255641))

### `NET-096` — proxy_cross_compilation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on Envoy's default Bazel build pipeline out-of-the-box to compile Envoy binaries on ARM edge or embedded targets
- **WHEN:** When building Envoy binaries or container images for ARM architectures (such as Raspberry Pi) where official ARM images are absent
- **WHY:** Repeated attempts to build Envoy on ARM using the standard Bazel workflow fail without architecture-specific build fixes, requiring a custom CMake build configuration paired with an ARM cross-compiler toolchain instead.
- **PROOF:** envoyproxy/envoy#1861 (referencing #1781 and PR #1795): Team failed repeatedly with Bazel on ARM; working ARM build required custom CMake and a Pi cross-compiler. ([source](https://github.com/envoyproxy/envoy/issues/1861))

### `NET-135` — ip_reputation_subnet_contagion (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER leave outbound TCP port 25 unblocked by default or place unvetted shared-subnet VPS tenants on the same /24 as production mail customers.
- **WHEN:** When provisioning multi-tenant VPS, reseller hosting, or shared IPv4 allocations without automated egress quarantine and KYC.
- **WHY:** When compromised tenants or snowshoe spammers generate unresolved abuse complaints, Spamhaus escalates from single-IP listings to entire /24 subnets, instantly breaking outbound SMTP for every clean customer on the block and exposing the hoster to rack termination.
- **PROOF:** Spamhaus Blocklist (SBL) escalates persistent or structurally negligent host abuse to entire CIDR blocks/subnets (such as a /24 block of 256 IPs), causing Google, Microsoft, and Yahoo to reject mail for every clean tenant and prompting upstream carriers to threaten BGP disconnection. ([source](https://www.spamhaus.org/resource-hub/bulletproof-hosting/bulletproof-hosting-cutting-off-the-facilitators/))
