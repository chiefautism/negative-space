# Social Engineering, BEC, SIM Swaps & Fraud — Negative-Space Constraints (`44` verified)

> BEC/CEO fraud, Wirecard/Madoff, SIM swaps, homograph attacks, wash trading & affinity scams  
> **Compressed constraints:** `44` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (5)

### `FRAUD-001` — clickjacking
- **DON'T:** NEVER expose privileged authenticated UI actions inside pages or frames vulnerable to visual UI redressing.
- **WHEN (Context/Regime):** Rendering sensitive web controls where an attacker can overlay or misrepresent clickable page elements.
- **WHY IT BREAKS:** UI redressing triggers a confused deputy failure where a user's click on a benign element invokes the browser's authority on a hidden target, leaking data or granting unauthorized control.
- **PROOF:** Clickjacking UI-redressing confused-deputy web attacks. ([source](https://en.wikipedia.org/wiki/Clickjacking))

### `FRAUD-002` — email_authentication
- **DON'T:** NEVER treat the displayed sender address in an email as authenticated proof of identity for sensitive requests or attachments.
- **WHEN (Context/Regime):** When receiving mail over protocols built without native sender authentication or where anti-spoofing countermeasures are incomplete.
- **WHY IT BREAKS:** Attackers forge the sender field so phishing or malware appears to come from a trusted party while replies bounce or route to the impersonated victim.
- **PROOF:** Email spoofing exploiting legacy unauthenticated mail transmission protocols. ([source](https://en.wikipedia.org/wiki/Email_spoofing))

### `FRAUD-003` — idn_homograph
- **DON'T:** NEVER rely on visual character inspection to verify domain authenticity when URLs or hyperlinks can mix Unicode scripts.
- **WHEN (Context/Regime):** Evaluating hyperlinks containing Latin-lookalike characters from Cyrillic or Greek scripts or ambiguous pairs (l/I, i/j, 0/O).
- **WHY IT BREAKS:** Identically shaped glyphs across Unicode scripts resolve to distinct code points and unrelated domains, routing users who trust visual parity to attacker-controlled infrastructure.
- **PROOF:** IDN homograph (script spoofing) attacks substituting Cyrillic or Greek glyphs such as exаmple.com and bаnk. ([source](https://en.wikipedia.org/wiki/IDN_homograph_attack))

### `FRAUD-004` — ransomware_defense
- **DON'T:** DO NOT assume ransomware infection requires a user to open a malicious email attachment.
- **WHEN (Context/Regime):** On networked hosts exposed to wormable vulnerabilities without user-level interaction gates.
- **WHY IT BREAKS:** Self-propagating ransomware worms travel directly across machines, bypassing email attachment filtering and user security training.
- **PROOF:** WannaCry ransomware worm propagation. ([source](https://en.wikipedia.org/wiki/Ransomware))

### `FRAUD-005` — ransomware_defense
- **DON'T:** DO NOT pay a ransomware extortion demand before analyzing the malware's encryption implementation and key handling.
- **WHEN (Context/Regime):** Immediately after systems report locked files and attackers demand untraceable cryptocurrency or stored-value cards.
- **WHY IT BREAKS:** Flawed cryptography, leaked keys, or fake encryption often permit full data recovery without transferring irreversible funds to extortionists.
- **PROOF:** Ransomware decryption recoveries achieved via implementation mistakes, leaked cryptographic keys, or non-encrypting binaries. ([source](https://en.wikipedia.org/wiki/Ransomware))

## Tier A — Repeated Empirical Failure Modes & Postmortems (27)

### `FRAUD-006` — audit_obstruction
- **DON'T:** NEVER destroy, alter, or shred audit records once an SEC or regulatory inquiry is underway or foreseeable.
- **WHEN (Context/Regime):** When an accounting firm holds workpapers relevant to an SEC investigation into a client's financial reporting.
- **WHY IT BREAKS:** Illegal document destruction voids the firm's license to audit public companies, destroying the practice permanently even if the verdict is later overturned.
- **PROOF:** Dissolution of Arthur Andersen LLC following its Enron-related document destruction conviction. ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `FRAUD-007` — boiler_room_fraud
- **DON'T:** DO NOT treat verified company disclosures cited during a high-pressure outbound stock call as validation of the overall pitch.
- **WHEN (Context/Regime):** Receiving unsolicited telephone sales pitches for penny stocks or private placements.
- **WHY IT BREAKS:** Boiler rooms interleave falsified and bolstered claims with verified company-released information, using true disclosures as credibility anchors to sell fraudulent securities under artificial urgency.
- **PROOF:** Boiler room outbound call-center penny-stock and private-placement fraud tactics. ([source](https://en.wikipedia.org/wiki/Boiler_room_%28business%29))

### `FRAUD-008` — check_kiting
- **DON'T:** NEVER permit funds to be drawn or credited as settled liquidity against uncollected interbank check float.
- **WHEN (Context/Regime):** Honoring check deposits across checking accounts prior to final clearing and settlement.
- **WHY IT BREAKS:** Kiting exploits clearing-window float to manufacture unauthorized, unsecured credit from non-existent funds, leaving the bank exposed when the unbacked cycle fails to settle.
- **PROOF:** Check kiting (cheque kiting) float-timing bank fraud. ([source](https://en.wikipedia.org/wiki/Check_kiting))

### `FRAUD-009` — corporate_accounting_fraud
- **DON'T:** DO NOT treat blue-chip index membership, a subsidiary banking license, or clean sign-offs from a long-tenured auditor as proof of solvency.
- **WHEN (Context/Regime):** When evaluating a payment processor or financial firm with multi-year allegations of accounting irregularities.
- **WHY IT BREAKS:** Long-standing external auditors and national regulators can fail to detect fabricated reporting over years, letting missing cash compound until sudden insolvency.
- **PROOF:** Wirecard scandal (June 2020 insolvency over €1.9 billion missing despite DAX membership, Wirecard Bank AG license, and Ernst & Young audits). ([source](https://en.wikipedia.org/wiki/Wirecard_scandal))

### `FRAUD-010` — corporate_accounting_fraud
- **DON'T:** DO NOT dismiss documentary whistleblower complaints and investigative reporting solely because a financial regulator has not intervened.
- **WHEN (Context/Regime):** When journalists or internal whistleblowers present documentary evidence of balance-sheet fraud at a regulated financial services provider.
- **WHY IT BREAKS:** Supervisory watchdogs may fail to act for years while executives maintain fraudulent accounts until cash shortfalls force bankruptcy.
- **PROOF:** Wirecard scandal (2019 Financial Times investigations and whistleblower documents preceding BaFin scrutiny and Markus Braun's 2020 arrest). ([source](https://en.wikipedia.org/wiki/Wirecard_scandal))

### `FRAUD-011` — corporate_accounting_fraud
- **DON'T:** DO NOT allow off-balance-sheet special purpose entities (SPEs) or mark-to-market revaluations to obscure project losses from board audit oversight.
- **WHEN (Context/Regime):** When executives structure SPEs and mark-to-market accounting around failing deals while pressuring external auditors to ignore warnings.
- **WHY IT BREAKS:** Concealed debt and inflated earnings mask insolvency until disclosure collapses equity value and triggers bankruptcy and investor losses.
- **PROOF:** Enron scandal (December 2001 Chapter 11 bankruptcy on $63.4 billion in assets; stock collapse from $90.75 to under $1). ([source](https://en.wikipedia.org/wiki/Enron_scandal))

### `FRAUD-012` — credential_security
- **DON'T:** NEVER reuse a username-and-password pair across two or more online services.
- **WHEN (Context/Regime):** Across any web application reachable by automated login tools once third-party data breaches leak credential lists.
- **WHY IT BREAKS:** With 81% of users reusing passwords across sites, automated scripts replay leaked pairs at up to a 2% hit rate, yielding 20,000 takeovers per million leaked credentials.
- **PROOF:** Credential stuffing attacks (FTC 2017 advisory and Shuman Ghosemajumder's 2% login success benchmark). ([source](https://en.wikipedia.org/wiki/Credential_stuffing))

### `FRAUD-013` — credential_security
- **DON'T:** DO NOT rely solely on per-account failed-attempt lockouts to stop automated login attacks.
- **WHEN (Context/Regime):** When defending public authentication endpoints against scripts testing one breached password per username across thousands of accounts.
- **WHY IT BREAKS:** Unlike brute force, credential stuffing avoids repeated wrong guesses on a single account, slipping past naive lockout thresholds.
- **PROOF:** Distributed credential stuffing using Selenium, cURL, Sentry MBA, SNIPR, and Openbullet. ([source](https://en.wikipedia.org/wiki/Credential_stuffing))

### `FRAUD-014` — email_authentication
- **DON'T:** DO NOT exempt internal network mail traffic from sender verification and anti-spoofing controls.
- **WHEN (Context/Regime):** When an attacker compromises an insider's workstation inside the corporate network and sends forged mail laterally.
- **WHY IT BREAKS:** Perimeter email filters provide no protection when internal networks lack defenses against spoofed messages originating from a peer machine.
- **PROOF:** Internal network email spoofing from a compromised colleague's computer. ([source](https://en.wikipedia.org/wiki/Email_spoofing))

### `FRAUD-015` — endpoint_cryptojacking
- **DON'T:** DO NOT assume client endpoints are free of malware merely because no data exfiltration or ransom note occurs.
- **WHEN (Context/Regime):** When workstations or browsers suffer unexplained CPU strain, slowdowns, or crashes during normal web browsing.
- **WHY IT BREAKS:** Hidden miners silently hijack compute to generate untraceable privacy coins such as Monero or Zcash until resource exhaustion degrades or crashes the host.
- **PROOF:** Coinhive browser cryptojacking (over two-thirds of cryptojacking activity before its March 2019 shutdown). ([source](https://en.wikipedia.org/wiki/Cryptojacking))

### `FRAUD-016` — executive_governance
- **DON'T:** DO NOT let an executive's informal outsider image or rapid top-line growth reduce audit scrutiny, nor expect blaming subordinates to shield executives from fraud liability.
- **WHEN (Context/Regime):** When a fast-growing company exhibits accounting irregularities while its CEO projects anti-corporate informality and delegates blame downward.
- **WHY IT BREAKS:** Folksy cultural signaling masks systemic accounting manipulation until collapse, and claiming ignorance of subordinates' actions fails to prevent criminal fraud and conspiracy convictions.
- **PROOF:** Bernard Ebbers / WorldCom accounting collapse (2002; 25-year fraud and conspiracy sentence despite "Telecom Cowboy" image and blaming subordinates). ([source](https://en.wikipedia.org/wiki/Bernard_Ebbers))

### `FRAUD-017` — idn_homograph
- **DON'T:** DO NOT assume defenses targeting manual typing errors protect against clickable lookalike domains.
- **WHEN (Context/Regime):** Assessing domain-spoofing exposure in clickable hyperlinks rather than manually typed URLs.
- **WHY IT BREAKS:** Users rarely mistype cross-script characters (e.g., Cyrillic а inside an English word), whereas clickable homograph links bypass keyboard-proximity assumptions and exploit font-indistinguishable glyphs.
- **PROOF:** Combined IDN homograph spoofing and font-ambiguous character abuse (l/I, i/j, 0/O). ([source](https://en.wikipedia.org/wiki/IDN_homograph_attack))

### `FRAUD-018` — investment_governance
- **DON'T:** NEVER staff chief compliance and legal oversight roles with close family members of an investment firm's founder.
- **WHEN (Context/Regime):** Inside an asset-management business operating alongside a founder-controlled brokerage or trading operation.
- **WHY IT BREAKS:** Familial control over compliance eliminates independent internal challenge, enabling sustained fabrication of client account statements and fictional profits.
- **PROOF:** Madoff investment scandal ($64.8 billion Ponzi scheme while brother Peter and niece Shana Madoff ran compliance). ([source](https://en.wikipedia.org/wiki/Madoff_investment_scandal))

### `FRAUD-019` — investment_governance
- **DON'T:** DO NOT allow an executive's regulatory pedigree or a legitimate market-making arm to waive forensic audits of reported investment returns.
- **WHEN (Context/Regime):** When whistleblowers flag implausible returns at a firm led by a prominent industry figure or operating a top-ranked legitimate trading desk.
- **WHY IT BREAKS:** Institutional halo effects cause regulators to overlook mathematical red flags for years, allowing Ponzi liabilities to grow to tens of billions of dollars.
- **PROOF:** Madoff investment scandal (SEC failure to act on Harry Markopolos's warnings from 1999 until the 2008 collapse). ([source](https://en.wikipedia.org/wiki/Madoff_investment_scandal))

### `FRAUD-020` — market_spoofing
- **DON'T:** NEVER interpret large one-sided limit-order book imbalances as durable supply or demand without checking for cancellation spoofing.
- **WHEN (Context/Regime):** Pricing or executing trades in order-driven futures or equity markets during sudden one-sided order-book depth.
- **WHY IT BREAKS:** Spoofers and layering algorithms post large limit orders intended to cancel before execution, fabricating directional pressure that moves market prices so the spoofer profits on the opposite side.
- **PROOF:** Navinder Singh Sarao spoofing case tied to the 2010 Flash Crash and 2010 Dodd-Frank Act enforcement. ([source](https://en.wikipedia.org/wiki/Spoofing_%28finance%29))

### `FRAUD-021` — market_spoofing
- **DON'T:** DO NOT assume exchange self-regulators will promptly stop high-frequency order-book manipulation when exchange profits depend on HFT volume.
- **WHEN (Context/Regime):** Relying on self-regulatory exchange oversight to curb persistent algorithmic spoofing in futures markets.
- **WHY IT BREAKS:** Revenue conflicts from high-frequency trading fees can delay regulatory intervention for years, leaving participants exposed to market distortion and flash-crash amplification.
- **PROOF:** Five-year arrest delay of Navinder Singh Sarao and CME Group HFT conflict of interest in the 2010 Flash Crash. ([source](https://en.wikipedia.org/wiki/Spoofing_%28finance%29))

### `FRAUD-022` — phishing
- **DON'T:** NEVER treat password and MFA submission on a linked login flow as proof of direct session integrity against relay proxies.
- **WHEN (Context/Regime):** Authenticating through links delivered via email, smishing, vishing, or QR codes.
- **WHY IT BREAKS:** Adversary-in-the-middle proxies transparently relay credentials and authentication responses to the real site, capturing both raw secrets and the resulting authenticated session for hijacking or command execution.
- **PROOF:** Adversary-in-the-middle phishing attacks capturing credentials and authenticated sessions via email, SMS, voice, or QR lures. ([source](https://en.wikipedia.org/wiki/Phishing))

### `FRAUD-023` — pii_breach_triage
- **DON'T:** DO NOT wait for individual victims to detect or report unauthorized use before treating leaked PII as compromised.
- **WHEN (Context/Regime):** After exposure of static identifiers such as SSNs, birth dates, driver's license numbers, card data, or biometrics.
- **WHY IT BREAKS:** Victims frequently cannot detect identity theft or identify how their PII was obtained, allowing fraudsters to open credit and abuse accounts unchallenged.
- **PROOF:** FTC identity theft reporting on undetectable PII compromise. ([source](https://en.wikipedia.org/wiki/Identity_theft))

### `FRAUD-024` — pii_breach_triage
- **DON'T:** DO NOT equate a low immediate ratio of detected fraud claims after a breach with low long-term compromise risk for stolen PII.
- **WHEN (Context/Regime):** When assessing residual exposure after a multi-million-record data breach shows relatively few initial fraud reports.
- **WHY IT BREAKS:** Most breaches do not produce immediately attributed identity theft, creating false confidence while stolen records remain exploitable for delayed financial or security harm.
- **PROOF:** U.S. Government Accountability Office (GAO) study on the 4-million-record payment card breach yielding ~1,800 detected identity theft cases. ([source](https://en.wikipedia.org/wiki/Identity_theft))

### `FRAUD-025` — pretexting
- **DON'T:** DO NOT rely on technical access controls alone when human workflows release sensitive records under authority or urgency pretexts.
- **WHEN (Context/Regime):** Disclosing PII, telecom records, or banking data in response to requests leveraging authority, fear, or excitement.
- **WHY IT BREAKS:** Pretexting (blagging) bypasses technological defenses by exploiting human trust and authority compliance, extracting protected identifiers outside authorized channels.
- **PROOF:** Hewlett Packard pretexting scandal involving social security numbers, phones, and banks. ([source](https://en.wikipedia.org/wiki/Pretexting))

### `FRAUD-026` — pump_and_dump
- **DON'T:** DO NOT buy thinly valued stocks on sudden promotional surges across spam, social media, or unsolicited investment sites.
- **WHEN (Context/Regime):** Observing aggressive positive claims and rapid price appreciation in a low-value equity.
- **WHY IT BREAKS:** Fraudsters pre-accumulate cheap shares and dump their holdings once misleading hype drives up demand, triggering panic selling and rapid price collapse onto late buyers.
- **PROOF:** Pump-and-dump securities fraud via cold calls, spam email, investment websites, and social media. ([source](https://en.wikipedia.org/wiki/Pump_and_dump))

### `FRAUD-027` — ransomware_defense
- **DON'T:** DO NOT scope ransomware financial exposure or incident budgets solely around direct ransom payments.
- **WHEN (Context/Regime):** When modeling organizational risk, cyber insurance coverage, or post-incident costs from ransomware and data-leak extortion.
- **WHY IT BREAKS:** Reported ransom figures omit business downtime, remediation expenses, and damage from exfiltrated records threatened with public release.
- **PROOF:** FBI Internet Crime Complaint Center (IC3) 2025 ransomware loss reporting ($32 million+ direct losses excluding remediation and lost business). ([source](https://en.wikipedia.org/wiki/Ransomware))

### `FRAUD-028` — targeted_malware_delivery
- **DON'T:** NEVER rely on domain blacklisting or signature-based antivirus alone to stop malware from external sites frequented by employees.
- **WHEN (Context/Regime):** When employees routinely visit legitimate external websites and attackers selectively serve payloads only to the organization's IP addresses.
- **WHY IT BREAKS:** Legitimate sites cannot be blacklisted without breaking operations, IP-gated delivery hides payloads from researchers, and custom scripts evade antivirus signatures.
- **PROOF:** Watering hole attack strategy (named in The RSA Blog, 2012) targeting legitimate websites. ([source](https://en.wikipedia.org/wiki/Watering_hole_attack))

### `FRAUD-029` — telecom_authentication
- **DON'T:** NEVER use SMS text messages or mobile voice calls as the sole second factor for high-value account verification.
- **WHEN (Context/Regime):** When protecting accounts whose mobile carriers allow number porting or SIM reassignment outside the user's device.
- **WHY IT BREAKS:** Attackers hijack the target phone number via a fraudulent SIM swap or port-out, intercepting SMS codes and calls to bypass two-factor authentication.
- **PROOF:** SIM swap, port-out, and simjacking account takeover fraud. ([source](https://en.wikipedia.org/wiki/SIM_swap_attack))

### `FRAUD-030` — typosquatting
- **DON'T:** DO NOT trust visual site parity on a navigated URL without verifying exact spelling, dot placement, and top-level domain (.com vs .org/.cm/.co/.om).
- **WHEN (Context/Regime):** Entering URLs manually or clicking spam links where misspellings, pluralization, appended words, omitted/extra periods, or swapped TLDs may occur.
- **WHY IT BREAKS:** Typosquatters clone legitimate site layouts on lookalike domains so users who overlook a single character, period, or TLD mistake the fraudulent clone for the authentic service.
- **PROOF:** Typosquatting, combosquatting, doppelganger domain, and ccTLD (.cm, .co, .om) hijacking attacks. ([source](https://en.wikipedia.org/wiki/Typosquatting))

### `FRAUD-031` — wash_trading
- **DON'T:** NEVER treat raw trading volume or rising trade prints in unregulated or illiquid markets (crypto, NFTs) as evidence of organic demand.
- **WHEN (Context/Regime):** Evaluating asset liquidity, price history, or venue popularity in unregulated or low-liquidity markets.
- **WHY IT BREAKS:** Wash traders simultaneously buy and sell the same instrument without market risk to fabricate volume and upward price trails, inducing genuine traders into illiquid positions before real activity collapses.
- **PROOF:** Gotbit market-maker wire fraud prosecution (Aleksei Andriunin, 2025) and Advait Jayant NFT study (>70% wash-trade volume). ([source](https://en.wikipedia.org/wiki/Wash_trade))

### `FRAUD-032` — wash_trading
- **DON'T:** NEVER deploy or trust an electronic order book without technical self-trade prevention blocking an entity from filling its own orders.
- **WHEN (Context/Regime):** Operating or trading on exchanges where a single entity or coordinated accounts can cross their own bid and ask orders.
- **WHY IT BREAKS:** Absent controls such as ICE STPF, actors execute riskless self-trades to inflate volume, manipulate illiquid prices, or disguise illicit broker compensation as demonstrated in the Libor scandal and Gotbit case.
- **PROOF:** Commodity Exchange Act (1936) wash-trade ban, ICE Self-Trade Prevention Functionality (STPF), Libor scandal fee-masking, and Gotbit prosecution. ([source](https://en.wikipedia.org/wiki/Wash_trade))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (12)

### `FRAUD-033` — affinity_fraud
- **DON'T:** NEVER treat endorsements from trusted community, religious, or professional group leaders as independent investment due diligence.
- **WHEN (Context/Regime):** Evaluating investment opportunities promoted inside tight-knit religious, ethnic, linguistic, elderly, or professional groups.
- **WHY IT BREAKS:** Fraudsters co-opt respected insiders—often as unwitting victims—to replace external verification with group trust, sustaining Ponzi/pyramid payouts from new recruits until inflows stop and the scheme collapses.
- **PROOF:** Affinity fraud Ponzi and pyramid schemes exploiting tight-knit religious, ethnic, and professional communities. ([source](https://en.wikipedia.org/wiki/Affinity_fraud))

### `FRAUD-034` — affinity_fraud
- **DON'T:** DO NOT restrict suspected group-promoted investment disputes to internal community mediation instead of notifying authorities.
- **WHEN (Context/Regime):** Experiencing payout stalls or irregularities in an affinity-marketed investment scheme.
- **WHY IT BREAKS:** Internal resolution shields operators from regulatory detection and legal remedies, buying time to siphon remaining investor funds before recruitment dries up.
- **PROOF:** Affinity fraud cases where tight-knit victims attempt internal resolution rather than contacting regulators or law enforcement. ([source](https://en.wikipedia.org/wiki/Affinity_fraud))

### `FRAUD-035` — credential_vetting
- **DON'T:** DO NOT accept autobiographical claims of past exploits or credentials without verifying primary court, prison, and public records.
- **WHEN (Context/Regime):** When hiring or granting authority to consultants, speakers, or experts whose reputation rests on unverified self-published memoirs.
- **WHY IT BREAKS:** Fabricated timelines and inflated fraud stories gain institutional credibility through media repetition even when prison and court archives contradict them.
- **PROOF:** Frank Abagnale Jr. (Alan C. Logan's 2020 archival investigation vs. Catch Me If You Can; documented federal Pan Am case totaled under $1,500). ([source](https://en.wikipedia.org/wiki/Frank_Abagnale))

### `FRAUD-036` — financial_workflow_verification
- **DON'T:** DO NOT process vendor invoice payments or remittance changes received by email without independent out-of-band confirmation.
- **WHEN (Context/Regime):** When accounts payable receives emailed invoices or payment instructions under deadline pressure.
- **WHY IT BREAKS:** Forged emails exploit routine billing trust and urgency biases, routing large corporate disbursements directly to attacker-controlled accounts.
- **PROOF:** Corporate financial losses to fraudulent emails and invoices documented in social engineering security records. ([source](https://en.wikipedia.org/wiki/Social_engineering_%28security%29))

### `FRAUD-037` — phishing
- **DON'T:** DO NOT use linguistic fluency or personalization as a signal that an inbound communication is not automated phishing.
- **WHEN (Context/Regime):** Triaging targeted email, voice, or SMS lures for social-engineering indicators.
- **WHY IT BREAKS:** Large language models automate context-tailored phishing at low cost, eliminating grammar defects and generic templates as reliable separators of benign vs. malicious messages.
- **PROOF:** LLM-automated personalized phishing, spear phishing, and whaling campaigns. ([source](https://en.wikipedia.org/wiki/Phishing))

### `FRAUD-038` — physical_and_human_access
- **DON'T:** NEVER insert found, unsolicited, or unvetted USB flash drives into corporate or personal systems.
- **WHEN (Context/Regime):** Whenever removable media is left in offices, parking areas, or mailrooms to exploit employee curiosity.
- **WHY IT BREAKS:** Attackers pre-load baited drives with malware that executes upon connection, establishing an internal foothold inside restricted networks.
- **PROOF:** USB flash drive baiting documented in social engineering security incidents. ([source](https://en.wikipedia.org/wiki/Social_engineering_%28security%29))

### `FRAUD-039` — physical_and_human_access
- **DON'T:** DO NOT verify requests for banking, telecom, or confidential records based on a plausible or urgent spoken backstory.
- **WHEN (Context/Regime):** During inbound calls, messages, or helpdesk interactions claiming urgent authority or internal affiliation.
- **WHY IT BREAKS:** Pretexting leverages fabricated scenarios and psychological pressure to exploit human cognitive biases, bypassing authentication as the first stage of a larger breach.
- **PROOF:** Pretexting attacks addressed by the Gramm-Leach-Bliley Act and Telephone Records and Privacy Protection Act of 2006, and breaches at RSA Security (2011) and Sony Pictures (2014). ([source](https://en.wikipedia.org/wiki/Social_engineering_%28security%29))

### `FRAUD-040` — physical_and_human_access
- **DON'T:** DO NOT allow unbadged individuals to follow authorized staff through badge-controlled physical doors.
- **WHEN (Context/Regime):** At badge-gated entrances, turnstiles, or restricted workspace doors during normal foot traffic.
- **WHY IT BREAKS:** Tailgating exploits social politeness to bypass physical access controls, giving intruders direct hands-on access to restricted hardware and documents.
- **PROOF:** Tailgating into restricted areas documented in social engineering security practice. ([source](https://en.wikipedia.org/wiki/Social_engineering_%28security%29))

### `FRAUD-041` — pretexting
- **DON'T:** NEVER treat victim-initiated inbound contact as proof of an interaction's legitimacy.
- **WHEN (Context/Regime):** Handling support or verification calls triggered after a user acts on a prior notice or pretext.
- **WHY IT BREAKS:** Reverse social engineering constructs a scenario that induces the victim to contact the attacker first, lowering threat perception so the victim discloses restricted information voluntarily.
- **PROOF:** Reverse social engineering and telephone pretexting attacks. ([source](https://en.wikipedia.org/wiki/Pretexting))

### `FRAUD-042` — romance_scam
- **DON'T:** NEVER grant online romantic contacts access to bank accounts, identity documents, digital wallets, or high-yield investment schemes.
- **WHEN (Context/Regime):** An online romantic acquaintance requests money, passports, national IDs, account access, or HYIP deposits.
- **WHY IT BREAKS:** Fraud factories weaponize cultivated affection to drain funds, compromise identity and financial credentials, coerce victims into committing fraud, or trap deposits in pig-butchering HYIP scams.
- **PROOF:** Organized fraud-factory romance scams and pig butchering (HYIP) scams. ([source](https://en.wikipedia.org/wiki/Romance_scam))

### `FRAUD-043` — tech_support_scam
- **DON'T:** NEVER call numbers from browser error pop-ups or grant remote-control access to unsolicited tech-support callers.
- **WHEN (Context/Regime):** Seeing urgent infection pop-ups, fake helplines, or cold calls claiming a connected device has malware or system errors.
- **WHY IT BREAKS:** Attackers invent fictitious device defects to gain full remote-control software access, then leverage machine control to extract fees or coerce victims into online banking transfers.
- **PROOF:** Technical support scams ranked by Norton (2021) as top phishing threat with 60% consumer exposure in Microsoft surveys. ([source](https://en.wikipedia.org/wiki/Technical_support_scam))

### `FRAUD-044` — tech_support_scam
- **DON'T:** NEVER transfer funds to a caller-designated "safe account" or pay remote support fees with gift cards or cryptocurrency.
- **WHEN (Context/Regime):** A remote-support agent claims hackers are accessing online banking or demands non-traditional payment to remediate device issues.
- **WHY IT BREAKS:** Moving balances to a purported "safe account" or paying via gift cards or cryptocurrency eliminates consumer protections and reversibility, converting fabricated alerts into permanent financial loss.
- **PROOF:** Technical support scam safe-account banking theft and untraceable gift-card/crypto payment extortion. ([source](https://en.wikipedia.org/wiki/Technical_support_scam))
