# PR Crises & Reputation Warfare (`82` walls · `2` code-provable [2.4%] · `80` informal-only · `15` Diamond S3)

> Streisand traps, non-apologies, SLAPP backfires & fabrication scandals  
> Pillar: [Media, Communication & Craft](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (56)

### `PR-041` — federal_antislapp_jurisdiction (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on the District of Columbia anti-SLAPP statute to obtain dismissal or attorney's fees when defending a defamation suit in D.C. federal court.
- **WHEN:** Defending a defamation claim removed to or filed in the U.S. District Court for the District of Columbia while planning an early anti-SLAPP fee-shifting strategy.
- **WHY:** The D.C. federal district court holds that the District of Columbia's anti-SLAPP statute does not apply in federal court, causing both an anti-SLAPP motion to dismiss and any accompanying request for statutory attorney's fees to be denied outright even when the underlying claim fails under the Federal Rules of Civil Procedure.
- **PROOF:** Fairbanks v. Roller (D.D.C., June 6, 2018): court granted defendant journalist Emma Roller's FRCP motion to dismiss for failure to plead actual malice, but denied her D.C. anti-SLAPP motion to dismiss and request for attorney's fees because D.C.'s anti-SLAPP statute does not apply in federal court. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-050` — actual_malice_appellate_reversal (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a trial judge's denial of defense summary judgment on "actual malice" as a durable trial ticket or settlement leverage against a newspaper and reporter.
- **WHEN:** Litigating a public-figure libel claim where the trial court found a genuine issue of material fact on actual malice and the media defendants cross-appeal.
- **WHY:** Because appellate courts independently review whether the record creates a jury question on actual malice, a cross-appeal by the publisher and reporter can reverse the trial court's denial of summary judgment and eliminate the libel claim as a matter of law after discovery is complete.
- **PROOF:** Jones v. Albany Herald Pub. Co., Inc. (Ga. Ct. App., Mar. 7, 2008): although the trial court denied summary judgment in part after finding a genuine issue of material fact on actual malice, the Georgia Court of Appeals reversed on the defendants' cross-appeal, holding no jury question existed as to malice. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-053` — defamation_damages_electoral_loss (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER claim lost future salary or financial benefits of an elected office as special damages in a defamation suit.
- **WHEN:** When a defeated candidate or incumbent sues political opponents or newspapers for defamation following a contested election loss.
- **WHY:** Courts hold that the causes determining why a candidate failed to prevail in an election are too uncertain to establish legal causation for special damages reflecting lost future position benefits, barring recovery of those damages.
- **PROOF:** Fisher v. Larsen, 138 Cal.App.3d 627 (Cal. Ct. App. 1982) (holding causes of Julie Fisher's school board election defeat were too uncertain to allow special damages for lost future and financial benefits of the office). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-086` — fair_report_privilege_discovery (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER concede discovery of internal newsroom investigative files to test "actual malice" when moving to dismiss under the fair report privilege.
- **WHEN:** When a public figure sues an investigative journalist or media outlet over stories summarizing pleadings and documents filed in existing lawsuits, and seeks discovery before dismissal.
- **WHY:** Actual malice is not an element of the fair report privilege; the privilege turns on whether the broadcast is a fair and accurate report of official court filings rather than the reporter's subjective state of mind, so compelling or surrendering investigative files to hunt for actual malice is legal error.
- **PROOF:** Glenn R. Funk v. Scripps Media, Inc., No. M2017-00256-COA-R3-CV (Tenn. Ct. App. Nov. 30, 2017): Tennessee Court of Appeals reversed an order compelling production of the defendants' investigative files, holding that actual malice is not an element of the Tennessee fair report privilege and compelling discovery on that theory was error. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-144` — trademark_namespace_disputes (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER escalate a package-namespace trademark threat through a registry operator without auditing your own build tree's transitive dependence on that author's unrelated packages.
- **WHEN:** When corporate legal or patent agents demand an open-source registry transfer a volunteer's package name under threat of legal action.
- **WHY:** Registry rulings that strip a maintainer's namespace can provoke retaliatory mass-unpublishing of all their unrelated utilities—including micro-dependencies deeply embedded inside the claimant's own linters and CI toolchains.
- **PROOF:** Kik vs. Azer Koculu / npm incident (March 2016): Kik's patent agent threatened trademark lawyers over package "kik" (which Kik later admitted it decided not to use); after npm CEO Isaac Schlueter ruled for Kik on March 18, Koculu deleted all 273 modules on March 22, breaking Kik's own JSCS builds via transitive left-pad@0.0.3. ([source](https://dev.to/axrisi/left-pad-incident-explained-how-11-lines-of-javascript-broke-npm-54ol))

### `PR-145` — normative_messaging (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER cite the scale or frequency of unwanted behavior in public deterrence campaigns to emphasize urgency
- **WHEN:** Drafting public compliance notices, anti-fraud warnings, policy reminders, or internal conduct memos where non-compliance is common enough to seem alarming
- **WHY:** Highlighting prevalence establishes a descriptive norm ('everyone steals/cheats'), triggering social-proof herding that lowers moral inhibition and normalizes the exact violation the campaign tries to suppress.
- **PROOF:** Cialdini, Martin, & Goldstein (2003/2006) Petrified Forest National Park field experiment: warning signs stating 'Many past visitors have removed petrified wood...' raised theft to 7.92% vs. 2.9% no-sign baseline, whereas an injunctive sign ('Please don't remove...') dropped theft to 1.7%. ([source](https://www.theresearchagency.com/insights/when-social-norms-backfire))

### `PR-147` — fact_checking_debunking (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER withhold direct factual corrections out of blanket fear of an ideological 'backfire effect', nor issue complex ambiguous debunks against elite pushback
- **WHEN:** Deciding whether and how to rebut viral misinformation or false claims in polarized public controversies
- **WHY:** Over-generalizing early backfire findings leads communicators to cede false claims unchallenged; in reality, direct simple corrections reliably improve belief accuracy, while complex/ambiguous refutations or unaddressed elite counter-cues erode correction gains.
- **PROOF:** Wood & Porter (2018, N > 10,000) and Swire, Berinsky, Lewandowsky & Ecker (N = 1,800 MTurk + 1,000 national sample) found no general backfire effect—fact-checks improved accuracy across parties—whereas Nyhan & Reifler (2012, N = 900) found backfire only among high-knowledge partisans on Palin's claim, and Nyhan et al. (N = 4,200 + 1,500) showed staffer criticism blunted debunks. ([source](https://www.rcmediafreedom.eu/Resources/Reports-and-papers/The-backfire-effect))

### `PR-152` — corporate_apology_framing (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT withhold a corporate apology or substitute a no-responsibility denial solely because legal counsel warns an apology increases perceived culpability.
- **WHEN:** A company faces credible allegations of supply-chain, compliance, or operational wrongdoing and weighs silence or denial against a formal apology.
- **WHY:** Standard liability-minimizing advice assumes culpability admissions linearly destroy brand equity; in practice, apologies transmit simultaneous culpability and future-reform signals, and consumers weight reform signals substantially more heavily than blame admissions when deciding trust and support.
- **PROOF:** Hornsey, Chapman, La Macchia & Loakes (2024), Journal of Business Research, vol. 177 (two pre-registered experiments, N = 1,410): full apologies raised perceived culpability vs denials, but reform signals carried greater weight on consumer trust and intentions, producing a positive net effect over both denial and no-information controls. ([source](https://ideas.repec.org/a/eee/jbrese/v177y2024ics0148296324001243.html))

### `PR-150` — crisis_emotion_calibration (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy emotional sadness or vulnerability from a spokesperson reactively after a third party has already broken the crisis story
- **WHEN:** Coaching executives on emotional tone for press conferences or apology videos after investigative media or regulators expose a scandal
- **WHY:** Timing gates sincerity attribution: once an organization missed its chance to self-disclose, public skepticism reinterprets expressed sorrow as strategic PR theater rather than genuine remorse.
- **PROOF:** Claeys et al. (2013) and De Waele et al. (2020) cited in Claeys (UGent monograph): expressing sadness significantly minimized reputational damage via perceived sincerity only when the organization stole thunder, failing completely when responding to third-party revelations. ([source](https://backoffice.biblio.ugent.be/download/01GT1G2XM7A8HVQSPQ10587ZXM/01H3C384A3XYXPBYBN8NXKQ03M))

### `PR-042` — social_media_actual_malice_pleading (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sue a journalist for defamation over a retweeted caption characterizing an ambiguous viral hand gesture unless your complaint pleads concrete facts showing actual malice.
- **WHEN:** You are a political activist, grassroots journalist, or social-media public figure challenging political commentary on a photo you released online (such as the "okay" hand symbol).
- **WHY:** Under New York Times v. Sullivan, a self-described activist and grassroots journalist using social media to reach the public is a public figure, which obligates the complaint to allege specific facts supporting actual malice; without those pleaded facts, First Amendment protection for political speech requires dismissal under the Federal Rules of Civil Procedure.
- **PROOF:** Fairbanks v. Roller (D.D.C., June 6, 2018): Cassandra Fairbanks posted a White House press room photo making the "okay" gesture (also speculated to be a "white power" symbol); Emma Roller retweeted it with "just two people doing a white power hand gesture in the White House," and the court dismissed the complaint under FRCP because Fairbanks, as a public figure, failed to plead facts supporting actual malice. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-043` — antislapp_timeliness_discretion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a federal court in the Ninth Circuit will reject a business competitor's Washington anti-SLAPP motion merely because it was filed untimely.
- **WHEN:** Litigating a commercial or B2B defamation dispute in federal district court under Washington's anti-SLAPP statute where the defense files an anti-SLAPP motion past the statutory deadline.
- **WHY:** The Ninth Circuit held that a district court does not abuse its discretion by entertaining an untimely Washington anti-SLAPP motion, and once entertained, failing to demonstrate a likelihood of success as to any of the alleged defamatory statements results in the entire complaint being stricken and dismissed.
- **PROOF:** Phoenix Trading, Inc. v. Loops LLC (9th Cir., Oct. 4, 2013): in a defamation dispute between companies supplying hygiene products for prisoners, the Ninth Circuit affirmed dismissal under Washington's anti-SLAPP statute, holding the district court did not abuse its discretion by hearing an untimely anti-SLAPP motion when plaintiff showed no likelihood of success on any statement. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-044` — defamation_summary_judgment_discovery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER refuse all discovery and immediately move for summary judgment plus a discovery stay against a public-official libel plaintiff expecting an unappealable early dismissal.
- **WHEN:** Defending a newsroom, writer, or editor against a libel suit where the plaintiff has served discovery requests and has not yet had the opportunity to conduct discovery.
- **WHY:** Even when a trial court classifies the plaintiff as a public official and ignores the discovery dispute to grant summary judgment, an appellate court can hold that granting summary judgment without affording the plaintiff the benefit of discovery is reversible error, vacating the win and remanding the newsroom into full discovery.
- **PROOF:** Griffin v. Delta Democrat Times Pub. Co. (Miss. Ct. App., Apr. 23, 2002): defendants refused to answer Willie Griffin's discovery and filed motions for summary judgment and to stay discovery; although the appellate court affirmed Griffin's public-official status, it reversed summary judgment and remanded for discovery. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-045` — opinion_and_fair_report_privilege (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pad a defamation complaint against investigative journalism with passages expressing opinion, non-defamatory implications, or fair reports of judicial proceedings.
- **WHEN:** Challenging a long-form magazine profile under New York defamation law by pleading dozens of excerpts together to establish reputational harm.
- **WHY:** At the threshold pleading stage under New York law, courts dissect each challenged passage individually and strip out statements that are not susceptible of a defamatory implication, constitute non-actionable expressions of opinion, or are privileged as fair and true reports of judicial proceedings, collapsing multi-dozen-claim complaints down to a handful of surviving lines.
- **PROOF:** Biro v. Condé Nast (S.D.N.Y., Aug. 1, 2013, citing Aug. 9, 2012 order): out of roughly two dozen challenged passages in David Grann's New Yorker profile of Peter Paul Biro, only four stated a claim under New York law while the rest were dismissed as non-defamatory, opinion, or privileged fair-and-true reports of a judicial proceeding. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-046` — niche_expert_public_figure_status (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER sue a magazine and downstream republishers for defamation after cultivating public prominence via niche scientific claims and documentary appearances unless you can survive public-figure pleading scrutiny.
- **WHEN:** A specialized practitioner or expert (such as an art authenticator featured in a documentary) sues both the primary publisher and secondary media outlets, blogs, or academic presses.
- **WHY:** Publicizing specialized methods and appearing in a documentary supports classifying the plaintiff as a public figure, triggering judgment on the pleadings for the originating publisher and motions to dismiss for downstream republishers across books, blogs, and digital news outlets.
- **PROOF:** Biro v. Condé Nast (S.D.N.Y., Aug. 1, 2013): after finding art authenticator Peter Paul Biro—known for fingerprint authentication and featured in a documentary—to be a public figure, the court granted judgment on the pleadings to The New Yorker/Condé Nast and granted motions to dismiss by Yale University Press, Paddy Johnson, Gawker Media, and Business Insider. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-048` — federal_antislapp_motion_priority (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume filing a defamation complaint in federal court insulates the suit from an anti-SLAPP special motion to strike that disposes of the case before Rule 12(b)(6) is reached.
- **WHEN:** Bringing a defamation action in federal court (such as C.D. Cal. following an S.D.N.Y. filing) arising out of public controversy where an anti-SLAPP statute applies.
- **WHY:** Unlike federal districts that bar state anti-SLAPP rules, a federal court applying an anti-SLAPP statute can grant a defendant's special motion to dismiss or strike at the outset, rendering an alternative FRCP 12(b)(6) motion moot and terminating the defamation complaint outright.
- **PROOF:** Clifford v. Trump (C.D. Cal., Oct. 15, 2018): after Stephanie Clifford filed her complaint in S.D.N.Y., the C.D. Cal. district court granted Donald J. Trump's Special Motion to Dismiss/Strike under the anti-SLAPP statute and denied his alternative FRCP 12(b)(6) motion as moot. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-049` — involuntary_public_figure_employees (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume an unelected municipal employee—such as a city clerk, treasurer, or acting administrator—is a private figure shielded from the actual-malice burden in a libel suit.
- **WHEN:** An appointed local government staffer in even a small municipality (under 6,000 residents) manages budgets, checks, payroll, purchasing, or public relations and sues local press.
- **WHY:** Courts classify long-tenured appointed officials who handle municipal bank accounts, budgets, council agendas, PR, and intermittent acting-administrator duties as involuntary limited-purpose public figures, imposing the constitutional actual-malice standard even though they were never elected.
- **PROOF:** Jones v. Albany Herald Pub. Co., Inc. (Ga. Ct. App., Mar. 7, 2008): Sterling P. Jones, an appointed city clerk and treasurer in Blakely, Georgia (population 5,880) who managed finances, PR, and occasionally acted as city administrator, was affirmed as an involuntary limited-purpose public figure. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-051` — corporate_libel_summary_judgment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch a multi-million-dollar corporate libel suit against financial press expecting exhaustive, trial-scale discovery to overcome the Second Circuit's actual-malice barrier.
- **WHEN:** A corporation claims massive compensatory, general, special, and punitive damages against financial media or analysts and compiles voluminous pre-trial discovery.
- **WHY:** Under Second Circuit precedent applied at Rule 56 summary judgment, the requirement of clear and convincing proof of actual malice is "almost insuperable," allowing financial publishers to obtain complete summary judgment even after a mound of discovery exceeding a plenary trial.
- **PROOF:** Reliance Insurance Co. v. Barron's (S.D.N.Y., Nov. 18, 1977): Reliance sought $37.5 million in total damages from Barron's/Dow Jones and Abraham Briloff and produced trial-volume pre-trial discovery, yet the court granted Rule 56 summary judgment because the clear-and-convincing actual-malice standard is "almost insuperable." ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-052` — publisher_reporter_trial_consolidation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT file a separate libel suit against an individual reporter expecting an independent jury trial or substantial separate damages after already suing the newspaper publisher.
- **WHEN:** A libel plaintiff has a pending or remanded action against a publishing company and initiates a separate lawsuit against the article's reporter on the same publication issues.
- **WHY:** Courts have broad discretion to consolidate separate actions brought by one plaintiff against different defendants over the same issues to avoid delay and expense—resulting in a single jury hearing both claims together and potentially awarding substantive damages against the publisher while awarding only one cent against the reporter.
- **PROOF:** Reid v. Nichols (Ky. Ct. App., Oct. 27, 1915): after suing Sun Publishing Co. over a murder-accusation article, John Randolph Reid sued reporter Bell Nichols separately; over Reid's objection, the trial court consolidated both suits before one jury (affirmed as proper discretion), which awarded $400 against the publisher and only one cent and costs against the reporter. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-054` — campaign_defamation_summary_judgment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume heated election-cycle claims or local press coverage automatically shield challengers, campaign staff, or reporters on summary judgment.
- **WHEN:** When political challengers, campaign workers, and local newspapers publish contested accusations amid an intense campaign and seek pretrial summary judgment.
- **WHY:** Even in bitter campaigns marked by public controversies such as illegal strikes and court-injunction amnesty disputes, remaining triable issues of fact force appellate reversal of defense summary judgments and send claims against campaign workers and press defendants back toward trial.
- **PROOF:** Fisher v. Larsen, 138 Cal.App.3d 627 (Cal. Ct. App. 1982) (reversing summary judgments favoring successor Yvonne Larsen, campaign workers, and one summary judgment for Copley Press Inc. and reporter Michael Scott-Blair because triable issues of fact remained). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-055` — court_reporting_judgment_grounds (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER summarize a divorce or civil judgment as granted on sensational grounds such as adultery unless the decree itself contains that express finding.
- **WHEN:** When condensing lengthy or salacious court proceedings into brief news columns, milestones, or public-record summaries where infidelity testimony occurred at trial.
- **WHY:** Publishing that a divorce was granted on grounds of adultery when the judgment rested on other grounds and made no express finding of marital infidelity creates a provable factual falsity, exposing the publisher to a plaintiff's libel judgment.
- **PROOF:** Firestone v. Time, Inc., 271 So.2d 745 (Fla. 1972) (Time's "Milestones" item falsely stated Russell A. Firestone Jr. divorced Mary Alice Firestone on grounds of extreme cruelty and adultery despite no express finding of marital infidelity in the judgment). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-057` — limited_purpose_public_figure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER grant voluntary media interviews about your own role in a failed crisis operation if you intend to retain private-figure defamation protections.
- **WHEN:** When a journalist, witness, or crisis participant who covered or took part in a high-profile law-enforcement raid gives interviews afterward about their personal role.
- **WHY:** Willingly giving numerous interviews about your role in the failed operation legally establishes that you thrust yourself to the forefront of the public controversy, converting you into a limited-purpose public figure and causing summary judgment dismissal of subsequent defamation suits.
- **PROOF:** WFAA-TV, Inc. v. McLemore, 978 S.W.2d 568 (Tex. 1998) (reporter John McLemore willingly gave numerous interviews about his role in the failed 1993 ATF Mount Carmel raid, contributing to his classification as a limited-purpose public figure). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-058` — media_plaintiff_public_figure_status (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume an on-scene working journalist remains a private figure in defamation suits after entering an active raid site for globally rebroadcast live coverage.
- **WHEN:** When a media plaintiff is one of the sole journalists accompanying agents onto a contested compound during a deadly firefight whose live reports air worldwide.
- **WHY:** Serving as one of only two media representatives to follow law enforcement onto the compound during a lethal gunfight with worldwide rebroadcasts places the reporter at the center of the controversy over the failed assault, stripping private-figure standing when rival outlets criticize their conduct.
- **PROOF:** WFAA-TV, Inc. v. McLemore, 978 S.W.2d 568 (Tex. 1998) (KWTX-TV reporter John McLemore followed ATF agents onto the Branch Davidian Mount Carmel compound, reported live with worldwide rebroadcasts, and was held a limited-purpose public figure who must take nothing against WFAA-TV). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-059` — public_figure_appellate_reversal (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a trial court's denial of summary judgment and an intermediate appellate affirmance as secure insulation for private-figure defamation standing.
- **WHEN:** When a plaintiff whose conduct was criticized by another newsroom relies on lower-court refusals to grant defense summary judgment on public-figure status.
- **WHY:** A state supreme court can unanimously reverse both the trial court and the court of appeals on limited-purpose public-figure status and immediately render a take-nothing judgment, wiping out the entire defamation claim without a remand for trial.
- **PROOF:** WFAA-TV, Inc. v. McLemore, 978 S.W.2d 568 (Tex. 1998) (unanimous Texas Supreme Court reversed both the trial court's summary judgment denial and the court of appeals' affirmance at 979 S.W.2d 337, rendering judgment that McLemore take nothing). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-061` — headline_cure_failure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on a trailing subheadline or an interior article on a back page to neutralize a defamatory false insinuation in the main front-page headline.
- **WHEN:** When a bold front-cover headline makes an explosive accusation while a smaller ellipsis subheadline ("...he fears they want him for perjury") and full story sit below or pages later.
- **WHY:** Under Ninth Circuit defamation doctrine, a false insinuation created by a front-page headline is not necessarily cured by a qualifying subheadline or an inside-page article (such as at page 17), leaving the adequacy of the cure to a jury.
- **PROOF:** Kaelin v. Globe Communications Corp., 162 F.3d 1036 (9th Cir. 1998) (holding the false murder insinuation in "COPS THINK KATO DID IT!" was not necessarily cured by the subheadline "...he fears they want him for perjury, say pals" or the article inside at page 17). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-080` — workplace_termination_defamation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat internal employee-to-manager written misconduct reports and HR termination labels as categorically immune from compensatory and punitive defamation damages.
- **WHEN:** When documenting coworker allegations (such as selling company incentive items) or activity-report falsification charges inside an organization to justify discharging an employee.
- **WHY:** Even when statements originate as internal written reports from coworkers to a division manager and form the basis of a corporate discharge reason, they remain actionable as defamation when proved at trial, exposing both the corporate employer and individual managers/reporters to compensatory and punitive damages.
- **PROOF:** Gibson v. Philip Morris, Inc., 685 N.E.2d 638 (Ill. App. Ct. 1997): Appellate Court affirmed bench-trial compensatory and punitive defamation damages against Philip Morris and three employees/managers after discharging Gibson for "falsification and selling incentive items" based on written coworker statements about Marlboro belt buckles at a yard sale. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-081` — private_figure_actual_malice_shield (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a news story's "public or general concern" importance forces a private-figure defamation plaintiff to prove New York Times actual malice.
- **WHEN:** When publishing defamatory reporting about a private individual who happens to be connected to a newsworthy event of public or general concern.
- **WHY:** Under Gertz v. Robert Welch, Inc., newsworthiness or public concern alone does not elevate a private individual into a public figure; the publisher cannot demand clear-and-convincing proof of knowledge of falsity to defeat liability on summary judgment or directed verdict, leaving the publisher exposed to an adverse defamation verdict.
- **PROOF:** Phillips v. Evening Star Newspaper Co., 424 A.2d 78 (D.C. 1980): D.C. Court of Appeals held the trial court correctly applied Gertz v. Robert Welch, Inc., 418 U.S. 323, in rejecting the Washington Evening Star's argument that public-concern coverage required actual malice, upholding denial of summary judgment and directed verdict (with a $1 jury verdict). ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-082` — official_pronouncement_privilege_limits (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on an "accurate report of an official pronouncement" defense to win pretrial dismissal when reporting governmental responses triggered by a private individual's conduct.
- **WHEN:** When a media defendant seeks summary judgment or a directed verdict claiming its story merely reported an official governmental pronouncement about a private citizen.
- **WHY:** Merely framing a story as an accurate report of an official pronouncement concerning governmental activity does not automatically establish a dispositive privilege as a matter of law; if the privilege does not cover the statement as published, pretrial summary judgment and directed verdict motions fail and the claim reaches a jury.
- **PROOF:** Phillips v. Evening Star Newspaper Co., 424 A.2d 78 (D.C. 1980): D.C. Court of Appeals affirmed the denial of the newspaper's summary judgment and directed verdict motions despite its alternative defense that it accurately reported an official pronouncement concerning governmental activity taken in response to Phillips's action. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-083` — libel_litigation_publication_proof (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER call defense witnesses who testify to facts establishing publication after the plaintiff has failed to prove publication in their case-in-chief.
- **WHEN:** When defending a publisher in a libel jury trial where the plaintiff's own evidence has left publication by the defendant unproved or weakly supported.
- **WHY:** Appellate review evaluates the entire trial record rather than isolating the plaintiff's case-in-chief; testimony elicited from the defense's own witnesses that confirms publication supplies the missing element of the plaintiff's prima facie case and cures the defect, allowing an adverse libel verdict to be affirmed.
- **PROOF:** Stahl v. Press Publishing Co. (Pa. Jan. 2, 1915): Supreme Court of Pennsylvania affirmed the libel judgment, holding that even if the plaintiff failed to prove publication of the libel, "such proof was found in the testimony of the witnesses called by the defendant." ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-084` — libel_trial_subpoena_waiver (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER acquiesce in or suggest a trial judge's sua sponte subpoena duces tecum compelling a corporate officer to prove publication and expect to challenge it on appeal.
- **WHEN:** During a defamation trial against a corporate publisher where the court proposes compelling an officer to verify publication of the disputed issue.
- **WHY:** Defense acquiescence or suggestion recorded at trial forfeits any appellate complaint against the subpoena, and trial judges independently hold authority to direct a subpoena duces tecum sua sponte whenever necessary to establish a material fact such as publication.
- **PROOF:** Stahl v. Press Publishing Co. (Pa. Jan. 2, 1915): Supreme Court of Pennsylvania rejected the publisher's challenge to the trial judge's sua sponte subpoena duces tecum of a company officer to prove publication because defense counsel had not objected and had actually suggested it, and the judge acted within proper discretion. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-087` — defamation_pleading_waiver (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on qualified privilege as your defense theory or demand a qualified-privilege jury instruction after pleading only a general denial or negative pregnant.
- **WHEN:** When drafting the responsive pleading (answer or amended answer) for a corporate defendant facing a slander claim arising out of an internal workplace investigation.
- **WHY:** Qualified privilege is an affirmative defense that must be specifically pleaded; framing an answer as a general denial using negative pregnants or vague confession-and-avoidance language fails to put privilege in issue, forfeiting any right to challenge the omission of qualified privilege from the jury charge on appeal.
- **PROOF:** Cleveland Railway Co. v. Kilbane (Ohio Ct. App. May 25, 1925): Ohio Court of Appeals rejected the railway's qualified-privilege appeal following $2,500 slander and $1,250 false-imprisonment verdicts because its amended answer used a general denial with negative pregnants and did not assert qualified privilege specifically. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-089` — judicial_proceedings_reporting_privilege (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat the judicial-proceedings reporting privilege as a blanket shield against compensatory damages when trade articles negligently mischaracterize civil litigation.
- **WHEN:** When business or trade publications publish articles recounting a former executive's stock or settlement litigation and corporate asset-sale disputes.
- **WHY:** Reports of judicial proceedings lose protection when they depart from privileged accuracy and reflect publisher negligence; failing to sustain the judicial-proceedings privilege leaves the publisher liable for full actual damages even in commercial or corporate dispute coverage.
- **PROOF:** Levine v. CMP Publications, Inc., 738 F.2d 660 (5th Cir. 1984): Rejecting CMP's defense that two articles about Levine's Diecomp/MTI litigation were privileged reports of judicial proceedings, the Fifth Circuit affirmed the jury's $267,501 award of actual damages. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-090` — multi_article_malice_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume the absence of actual malice in a first article either eliminates compensatory liability or shields a follow-up second article from punitive damages.
- **WHEN:** When a publisher faces a multi-article defamation suit where negligence is shown and a second follow-up article repeats or escalates the disputed claims.
- **WHY:** Actual malice is unnecessary to sustain actual damages where negligence suffices, and each publication is evaluated separately for malice; proving no actual malice in the first article reverses punitive damages only in part while leaving actual damages intact and exposing the second article to independent punitive liability.
- **PROOF:** Levine v. CMP Publications, Inc., 738 F.2d 660 (5th Cir. 1984): Fifth Circuit reversed punitive damages ($125,000 award) only in part—solely as to the first of two articles for lack of actual malice—while affirming the full $267,501 actual damages judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-091` — indirect_imputation_libel (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume phrasing a news item to avoid a "direct and open charge" protects a publisher from libel when the article's general tenor conveys dishonesty.
- **WHEN:** When editing sensitive news reports about legal proceedings or personal conduct by using oblique, suggestive, or indirect wording rather than explicit accusations.
- **WHY:** Courts determine libelous meaning from a publication's general tenor rather than isolated literal clauses; if readers taking the terms in their ordinary acceptation receive a degrading imputation—or perceive the subject as dishonest or dishonorable—however indirectly conveyed, the writing is actionable as libel.
- **PROOF:** Todd v. Every Evening Printing Co. (Del. Super. Ct. Mar. 20, 1907): Charging the jury (citing Rice v. Simmons, 2 Harr. 429), Judge Pennewill instructed that a writing need not contain a "direct and open charge" and is libelous if its general tenor in ordinary acceptation conveys a degrading imputation or represents the person as dishonest or dishonorable. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-092` — defamatory_medical_implication (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pair an unverified toxicology finding like methadone detection with editorial gloss calling it a drug used in heroin-addict withdrawal in an internal report.
- **WHEN:** When corporate agents write, publish, or deliver a workplace medical or rule-violation report after a drug test.
- **WHY:** Joining a methadone test report with a statement that it is a synthetic drug commonly used to treat heroin addicts brands the subject a narcotics user, supporting jury findings of falsity, proximate reputational injury, malice, and $150,000 in compensatory damages.
- **PROOF:** Houston Belt & Terminal Railway Co. v. Wherry, 548 S.W.2d 743 (Tex. Civ. App. 1976): jury found the Railroad falsely stated in writing that Wherry was a narcotics user violating Rule G and acted with malice, awarding $150,000 compensatory damages. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-093` — corporate_vicarious_libel_liability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume a corporate publisher escapes libel liability because the plaintiff dismisses the originating physician or individual author before verdict.
- **WHEN:** When agents and employees write, publish, and circulate a defamatory disciplinary report in the course and scope of their employment.
- **WHY:** Dismissing an individual employee-author at the close of evidence leaves the employer exposed under respondeat superior for the written statement published and delivered by its remaining agents within their scope of employment.
- **PROOF:** Houston Belt & Terminal Railway Co. v. Wherry, 548 S.W.2d 743 (Tex. Civ. App. 1976): Wherry dismissed his claim against Dr. Robins at close of evidence, yet the Railroad remained liable for $150,000 based on reports written and delivered by its agents in the scope of employment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-094` — late_tribunal_privilege_pleading (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER rely on a late trial amendment claiming absolute quasi-judicial board privilege to immunize pre-hearing workplace accusations circulated internally.
- **WHEN:** When an organization distributes false narcotics-use accusations outside or prior to a formal Public Law Board hearing, brief, appeal, or award.
- **WHY:** Qualified privilege collapses once a jury finds malice, and a trial amendment invoking absolute privilege for formal tribunal filings does not retroactively shield extra-procedural written reports that injured reputation beforehand.
- **PROOF:** Houston Belt & Terminal Railway Co. v. Wherry, 548 S.W.2d 743 (Tex. Civ. App. 1976): despite qualified-privilege defenses and a trial amendment asserting absolute privilege for Public Law Board proceedings, the jury found malice and $150,000 in compensatory damages. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-095` — public_figure_actual_malice_threshold (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER litigate a defamation claim for a prominent former legislator or noted scholar solely on proof that the published statements are false and defamatory.
- **WHEN:** When the defamation plaintiff is a person of state, national, or international prominence, former legislator, or established public-importance professor.
- **WHY:** Constitutional limits imposed by the U.S. Supreme Court on state libel law bar recovery for untruthful and defamatory statements unless the public plaintiff proves defendants acted with knowledge of falsity or reckless disregard of truth or falsity.
- **PROOF:** Rose v. Koch, 154 N.W.2d 409 (Minn. 1967): Minnesota Supreme Court held former state representative and prominent University of Minnesota sociology professor Arnold Rose could not recover without proof of knowing falsity or reckless disregard. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-096` — unconstitutional_malice_jury_instruction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow a civil libel jury to award general or punitive damages to a public figure under instructions that misstate the constitutional burden of proof.
- **WHEN:** When charging a jury in a libel action brought by a public official or prominent public figure against organizational and individual publishers.
- **WHY:** Even after a jury returns both general and punitive damages against multiple defendants, any defect in instructing the jury on the plaintiff's constitutional burden to prove knowing falsity or reckless disregard invalidates the verdict on appeal.
- **PROOF:** Rose v. Koch, 154 N.W.2d 409 (Minn. 1967): general and punitive damages awarded against Christian Research, Inc. and Gerda Koch failed appellate review because the trial court's jury instructions on the actual-malice burden of proof were not constitutionally correct. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-097` — police_incident_report_conflation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER report that a private citizen was arrested, charged with assault, or booked on a sworn warrant based solely on reading a police incident report.
- **WHEN:** When a newsroom reporter reviews weekend police incident report forms with an officer and writes a crime-blotter article naming a private citizen.
- **WHY:** An incident report records only a complaint, not a warrant, arrest, or criminal charge; publishing a fabricated arrest and warrant as fact withstands appellate challenges on actual malice and clear-and-convincing standards, affirming both actual and punitive damages.
- **PROOF:** Deloach v. the Beaufort Gazette, 281 S.C. 474, 316 S.E.2d 139 (1984): reporter reviewed a weekend incident report from a scuffle where no warrant was sworn and no arrest occurred, yet published Deloach was arrested on a warrant; actual and punitive damages were affirmed. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-098` — police_attributed_false_arrest_shield (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume attributing a false arrest and sworn warrant to "police reported" insulates a newsroom from actual and punitive libel damages.
- **WHEN:** When a publication prints a private citizen's full name, age, and residential address alongside an unverified arrest claim credited to police sources.
- **WHY:** Adding "police reported" after reviewing raw incident reports with a lieutenant does not cure publishing a nonexistent arrest and warrant, leaving the outlet exposed to affirmed general verdicts for both actual and punitive damages.
- **PROOF:** Deloach v. the Beaufort Gazette, 281 S.C. 474, 316 S.E.2d 139 (1984): article stating "Keith Deloach, 21, of Jones' Trailer Park was arrested on a warrant signed by Kim Mickel... police reported" lost on appeal, affirming actual and punitive damages. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-099` — companion_privacy_claim_exposure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat a companion invasion-of-privacy count as harmless boilerplate when defending a false-arrest crime report about a private citizen.
- **WHEN:** When a private citizen sues a newspaper for both libel and invasion of privacy arising out of the same inaccurate crime-blotter publication.
- **WHY:** When an invasion-of-privacy claim rests on the same false-arrest factual publication as libel, both causes of action feed a single general verdict for actual and punitive damages that survives appellate challenge to fault standards.
- **PROOF:** Deloach v. the Beaufort Gazette, 281 S.C. 474, 316 S.E.2d 139 (1984): plaintiff pleaded libel and invasion of privacy bottomed on the false arrest article and won a general verdict for actual and punitive damages affirmed by the Supreme Court of South Carolina. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-101` — constitutional_issue_preservation_for_appeal (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER fail to raise and secure trial-court rulings on constitutional governmental-reporting privilege and substantial-truth defenses in press libel trials.
- **WHEN:** When defending a media organization at trial against a commercial plaintiff seeking compensatory and punitive damages for regulatory-inspection coverage.
- **WHY:** Having the trial court rule on First/Fourteenth Amendment and state constitutional privilege and substantial-truth defenses preserves direct state supreme court appellate jurisdiction to reverse adverse compensatory and punitive verdicts.
- **PROOF:** Lulay v. Peoria Journal-Star, Inc., 34 Ill. 2d 112, 214 N.E.2d 746 (1966): trial court's rejection of governmental-affairs privilege and substantial truth under Illinois and U.S. Constitutions vested direct Illinois Supreme Court jurisdiction, reversing the $150,000 judgment. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-102` — ambiguous_innocent_construction_gamble (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER publish ambiguous phrasing in a sensitive letter relying on an innocent alternative reading to defeat a defamation claim as a matter of law.
- **WHEN:** When written correspondence or public statements are uncertain in meaning and capable of both an innocent interpretation and a defamatory construction.
- **WHY:** Courts direct juries to construe words in the natural and obvious sense recipients would most likely understand; whenever an actionable construction is possible alongside an innocent one, the jury decides whether the words applied to and defamed the plaintiff.
- **PROOF:** Miller v. Donovan (N.Y. Sup. Ct. Mar. 15, 1896): Justice Giegerich instructed the jury that if words are ambiguous and capable of an actionable construction alongside an innocent sense, the jury decides upon all circumstances what sense was used. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-103` — private_letter_copy_republication_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume distributing or procuring publication of merely a copy of a damaging letter avoids written-libel liability for business or occupational harm.
- **WHEN:** When an individual or entity publishes or procures the publication of a copy of a letter criticizing a person, corporation, or business occupation.
- **WHY:** Unlike mere spoken remarks, any unprivileged writing, printing, or procured copy of a letter that tends to injure a living person or corporation in business or occupation—or expose them to hatred, contempt, or ridicule—constitutes actionable libel.
- **PROOF:** Miller v. Donovan (N.Y. Sup. Ct. Mar. 15, 1896): suit targeted publishing and procuring publication of a letter copy; court defined libel to cover any unprivileged writing tending to injure a person, corporation, or association in business or occupation. ([source](https://huggingface.co/datasets/harvard-lil/cold-cases))

### `PR-136` — platform_metric_inflation_pivot_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER dismantle profitable text/web editorial teams to fund capital-intensive native social video solely on unverified platform engagement metrics.
- **WHEN:** Reallocating newsroom or studio fixed headcount toward a single walled-garden social platform's native content format.
- **WHY:** Platform monopolies control both metric reporting and feed distribution without fiduciary duty to publishers; pivoting fixed costs into native video destroys direct website habits on illusory view metrics, leaving zero fallback when the platform re-weights its feed.
- **PROOF:** A class-action lawsuit revealed Facebook knowingly inflated average video view-time metrics by 150%-900%+ for over a year; when Facebook changed its 2018 algorithm, LittleThings lost 75% of organic traffic and shut down while CollegeHumor and peers collapsed (Quartz; Business Insider). ([source](https://qz.com/1427406/advertisers-say-facebook-inflated-video-metrics-even-further))

### `PR-137` — asymmetric_privacy_litigation_bankruptcy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT publish invasive third-party private media or rely on routine libel E&O coverage limits against asymmetrically funded privacy litigation.
- **WHEN:** Operating an investigative, gossip, or commentary digital publication with thin balance-sheet liquidity and high-variance editorial risk.
- **WHY:** Third-party litigation funding eliminates plaintiff cost sensitivity and can sustain multi-year state-court privacy trials whose punitive damages dwarf media E&O insurance caps, forcing immediate Chapter 11 liquidation regardless of editorial traffic.
- **PROOF:** In 2016, Terry Bollea (Hulk Hogan) won a $140M Florida state-court invasion-of-privacy judgment against Gawker Media in litigation secretly financed by billionaire Peter Thiel, forcing Gawker into Chapter 11 bankruptcy and asset liquidation (First Amendment Watch). ([source](https://firstamendmentwatch.org/deep-dive/hulk-hogan-v-gawker-invasion-of-privacy-free-speech-in-a-digital-world/))

### `PR-139` — crisis_governance_structure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT subordinate Corporate Communications under Human Resources without a direct reporting line to the Chief Executive Officer.
- **WHEN:** When designing executive reporting lines for a consumer-facing enterprise with geographically dispersed frontline staff.
- **WHY:** Burying communications under HR frames external stakeholder disasters as internal employee-relations issues, delaying executive situational awareness and sidelining the chief communicator during the first 48 hours of brand collapse.
- **PROOF:** The 2017 United Airlines Flight 3411 case study (Page Society) documented that prior to June 2017, SVP of Corporate Communications Jim Olson reported to HR rather than CEO Oscar Munoz and remained silent during the April meltdown; United restructured on June 15, 2017, creating a direct CEO communications reporting line under EVP and General Counsel Brett Hart. ([source](https://page.org/wp-content/uploads/2023/11/RESPONDING_WHILE_.case_.pdf))

### `PR-140` — regulatory_capture_trust (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow authorized manufacturer designees or management to withhold adverse human-factors test data to preserve no-retraining sales promises.
- **WHEN:** When certifying safety-critical automation whose failure modes could require expensive customer retraining or simulator hours.
- **WHY:** Suppressing adverse pilot-response evidence inside conflicted self-certification structures invalidates the safety assumptions of the product and provokes statutory reform that permanently strips industry self-auditing privileges.
- **PROOF:** The September 16, 2020 House Transportation Committee 238-page final report on the Boeing 737 MAX (346 deaths) documented that Boeing withheld internal simulator data showing a test pilot took >10 seconds to diagnose uncommanded MCAS activation (termed "catastrophic") against federal assumptions, and authorized Boeing representatives failed to alert the FAA, triggering legislative overhaul of FAA certification oversight. ([source](https://democrats-transportation.house.gov/committee-activity/boeing-737-max-investigation))

### `PR-148` — crisis_self_disclosure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER delay crisis self-disclosure waiting for complete investigation facts or run a passive 'standby statement' strategy hoping leaks stay silent
- **WHEN:** Discovering an internal defect, misconduct, or breach before regulators, whistleblowers, or journalists publish it
- **WHY:** Per commodity theory (Brock 1968), withheld crisis details become scarce and high-value to reporters and stakeholders, fueling cover-up inferences and amplified publicity; late standby releases lose spontaneity and fail to steal thunder.
- **PROOF:** Claeys (UGent monograph) synthesizing Arpan & Roskos-Ewoldsen (2005), Wigley (2011), Claeys et al. (2016), and Zhou & Shin (2017): proactive stealing thunder despite early uncertainty raised credibility, cut critical article attention, and yielded less coverage and more positive headlines than third-party or late standby disclosures. ([source](https://backoffice.biblio.ugent.be/download/01GT1G2XM7A8HVQSPQ10587ZXM/01H3C384A3XYXPBYBN8NXKQ03M))

### `PR-149` — crisis_self_disclosure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on proactive self-disclosure to make a severe crisis look less serious or to substitute for an apology when culpable
- **WHEN:** Planning post-disclosure remediation after breaking bad news first on a high-responsibility organizational failure
- **WHY:** Self-disclosure raises credibility and lowers news value, not perceived severity; once initial goodwill fades, stakeholders still judge culpability by the adequacy of compensation and apology under Situational Crisis Communication Theory.
- **PROOF:** Claeys & Cauberghe (2012), Arpan & Pompper (2003), and Lee (2016) reviewed in Claeys (UGent monograph): stealing thunder failed to lower perceived crisis severity (refuting the change-of-meaning hypothesis) and only temporarily buffered the lack of an accommodative response strategy. ([source](https://backoffice.biblio.ugent.be/download/01GT1G2XM7A8HVQSPQ10587ZXM/01H3C384A3XYXPBYBN8NXKQ03M))

### `PR-151` — crisis_self_disclosure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat neutral- or weak-reputation organizations as able to absorb passive crisis silence the way high-halo brands can, nor escalate passive silence into cover-up
- **WHEN:** Advising startups, challenger brands, or previously criticized institutions on whether to self-report an emerging incident or stay quiet
- **WHY:** Without a favorable pre-crisis halo to buffer blame attribution, third-party exposure hits neutral/weak brands disproportionately hard, and any active effort to suppress reporting turns a manageable incident into a cover-up scandal.
- **PROOF:** Fennis & Stroebe (2014) and Jansen & Martin (2015) synthesized in Claeys (UGent monograph): organizations with neutral or unfavorable pre-crisis reputations gained significantly greater post-crisis evaluation protection from stealing thunder than high-reputation firms, while active concealment amplified Streisand-effect damage. ([source](https://backoffice.biblio.ugent.be/download/01GT1G2XM7A8HVQSPQ10587ZXM/01H3C384A3XYXPBYBN8NXKQ03M))

### `PR-155` — crisis_self_disclosure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT conceal a discoverable violation to 'let sleeping dogs lie' under the belief that self-disclosure draws greater press volume than external leaks.
- **WHEN:** Management uncovers employee misconduct or regulatory violations known to insiders or third parties in an exciting/non-sincere brand or high-leak environment.
- **WHY:** Practitioners fear volunteering bad news invites media piling-on, but third-party exposure introduces a secondary 'cover-up' scoop frame that sustains multi-day reporting; conversely, self-disclosure eliminates investigative novelty and signals via conversational norms that the problem is bounded and manageable.
- **PROOF:** Claeys / Manifold synthesis citing Wigley (2011) (four-crisis media comparison), Arpan & Roskos-Ewoldsen (2005), Claeys, Cauberghe, Pandelaere & Leysen (2013), Fennis & Stroebe (2014), and Claeys & Opgenhaffen (2015) (25 PR practitioner interviews): self-disclosers received less news coverage, more favorable framing, lower audience interest in negative publicity, and higher purchase intent. ([source](https://manifold.eu/insights/crisis-communication-response-steal-thunder/))

### `PR-138` — internal_comms_leaks (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT issue defensive employee-only rally memos blaming a harmed customer as belligerent while an external viral crisis is unfolding.
- **WHEN:** When briefing frontline employees internally within 24 hours of a smartphone-recorded customer incident.
- **WHY:** In large dispersed enterprises, internal memos leak to journalists within hours; backing staff by disparaging the victim destroys the credibility of simultaneous public apologies and converts an operational error into proof of institutional callousness.
- **PROOF:** In the April 2017 United Express Flight 3411 postmortem (Arthur W. Page Society), CEO Oscar Munoz issued a public apology on April 10, but hours later a leaked internal staff memo calling dragged passenger Dr. David Dao "disruptive and belligerent" drove online negativity up 22% (only 6% positive across >2 million April 10 posts), wiped ~$1 billion from United Continental Holdings' market value, and triggered #BoycottUnitedAirlines in China ($2 billion market). ([source](https://page.org/wp-content/uploads/2023/11/RESPONDING_WHILE_.case_.pdf))

### `PR-142` — reputation_warfare_litigation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT file invasion-of-privacy lawsuits to suppress obscure archival images embedded in public-interest documentation.
- **WHEN:** When high-profile clients demand aggressive takedown litigation against non-defamatory imagery in niche public archives.
- **WHY:** Suing to remove an unindexed image manufactures front-page public curiosity while triggering anti-SLAPP statutes that dismiss the claim early, issue a permanent judicial rebuke, and shift the defendant's legal fees onto the plaintiff.
- **PROOF:** In Streisand v. Adelman (May–Dec 2003, RCFP), Barbra Streisand sued retired software engineer Kenneth Adelman for $10 million over one of 12,000 coastal-erosion helicopter photos (taken 2,700 feet offshore) on californiacoastline.org; LA Superior Court Judge Allan J. Goodman dismissed the suit on Dec 3–4, 2003 under California's anti-SLAPP statute and ordered Streisand to pay Adelman's legal fees, turning an obscure coastal file into global news. ([source](https://www.rcfp.org/court-throws-out-streisands-invasion-privacy-lawsuit/))

### `PR-143` — reputation_warfare_litigation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER invoke anti-paparazzi or seclusion-privacy statutes over distant public-space photography if the subject previously invited media into the property.
- **WHEN:** When litigation counsel evaluates privacy or anti-paparazzi claims to force removal of aerial or exterior photographs.
- **WHY:** Courts weigh disputed imagery against prior voluntary publicity; past interviews and home photo spreads destroy any reasonable expectation of seclusion and create a devastating judicial record of hypocrisy.
- **PROOF:** In Judge Allan J. Goodman's December 2003 46-page anti-SLAPP ruling in Streisand v. Adelman (RCFP), the court held that helicopter overflights 2,700 feet offshore with no people visible were ordinary incidents of community life and explicitly noted that Streisand had opened her Malibu home to reporters and photographers in the past, defeating her invasion-of-privacy and Anti-Paparazzi Act counts. ([source](https://www.rcfp.org/court-throws-out-streisands-invasion-privacy-lawsuit/))

### `PR-156` — facework_escalation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER escalate public blame into a high-severity reproach expecting it to compel an executive or counterparty into a fuller apology.
- **WHEN:** Stakeholders, regulators, or executives enter a public confrontation where severe personal blame threatens the decision-maker's social face.
- **WHY:** Intuition expects maximum pressure to extract maximum contrition, but severe face threat crosses a defensive threshold (especially in male perpetrators) where self-preservation overrides victim facework, causing aggravating counterattacks that lock in harsher third-party punishment in a cross-phase escalation spiral.
- **PROOF:** Hodgins & Liebeskind (2003), Journal of Experimental Social Psychology, 39, 297–316 (Studies 1 and 2): severe reproach caused male perpetrators to shift toward defensive, aggravating accounts (and high blameworthiness prioritized own-face repair over victim repair), triggering harsher victim censure and lower relationship expectations across phases. ([source](https://selfdeterminationtheory.org/SDT/documents/2003_HodginsLeibeskind_JESP.pdf))

## Tier A — Empirical Failure Modes & Postmortems (24)

### `PR-066` — fact_checking_misinformation (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER attach a free, error-prone automated fact-checking label to articles of intermediate reliability when manual verification is costly and truthful articles are weakly informative.
- **WHEN:** Operating a sequential social-learning feed where users observe predecessors' likes/dislikes and decide whether to pay the cost of accurate manual fact-checking.
- **WHY:** Errors from the automated tool mislead agents who would otherwise have paid for perfectly accurate manual verification; the paper formally proves that adding the imperfect tool strictly lowers social welfare (correct cascade probability) for intermediate-reliability articles when truthful articles are not sufficiently informative and manual checking is costly.
- **PROOF:** When Imperfect Automated Fact-Checking Backfires: Social Learning in the Presence of Misinformation (arXiv:2611.08053v1) ([source](http://arxiv.org/abs/2611.08053v1))

### `PR-063` — counter_messaging_persuasion (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER pair affiliative engagement ("contact", such as liking a user's posts) with exclusively opposing counter-messaging ("arguing") when engaging entrenched online critics.
- **WHEN:** Running automated or outreach persuasion campaigns targeting polarized social-media echo chambers (e.g., anti-immigration Twitter users).
- **WHY:** In a longitudinal Twitter field experiment, accounts that liked subjects' posts while posting only opposing ("arguing") content performed worst of all treatments and consistently triggered a backfire effect relative to the control group, increasing extreme-language usage rather than moderating views.
- **PROOF:** Mitigating the Backfire Effect Using Pacing and Leading (arXiv:2008.00049v1, longitudinal Twitter field experiment) ([source](http://arxiv.org/abs/2008.00049v1))

### `PR-073` — corrective_news_backfire_risk (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER withhold authoritative news denials of viral misinformation solely on the assumption that debunking triggers diffusion-level backfire
- **WHEN:** When false claims (such as COVID-19 vaccine shedding) circulate inside a polarized two-pole social-media repost network prior to mainstream media rebuttal
- **WHY:** Empirical repost-network analysis across 109,170 posts and 478,089 reposts found no diffusion-level backfire in anti-vaccine repost activity after news coverage denied shedding; instead, overall topic volume declined and anti-vaccine repost participation fell more sharply than pro-vaccine participation
- **PROOF:** Asymmetric Decline Rather Than Backfire: A Repost-Network Analysis of Japanese Vaccine-Shedding Misinformation on X (arXiv:2610.40677v1, 2024 X dataset of 109,170 posts and 478,089 reposts) ([source](http://arxiv.org/abs/2610.40677v1))

### `PR-146` — normative_messaging (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT broadcast undifferentiated peer-average benchmarks to stakeholders who are already outperforming the target norm
- **WHEN:** Sending company-wide utilization, compliance, or sustainability scorecards that compare individuals or teams against an overall average
- **WHY:** Descriptive peer feedback pulls outliers toward the mean from both sides: compliant actors discover they have slack relative to peers and relax their effort, producing a net boomerang degradation unless paired with injunctive approval.
- **PROOF:** Household energy social-comparison study cited in The Research Agency behavioral synthesis: above-average energy consumers reduced usage after normative feedback, whereas households informed they used less than average rebounded upward toward the worse norm. ([source](https://www.theresearchagency.com/insights/when-social-norms-backfire))

### `PR-153` — crisis_self_disclosure (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy an unframed proactive 'stealing thunder' self-disclosure for a high-sincerity brand during a preventable internal crisis.
- **WHEN:** A brand positioned around honesty, family values, and trustworthiness uncovers a preventable systematic failure before third parties break the story.
- **WHY:** Stealing thunder is treated as a universal PR axiom, yet for sincere brands an unframed early confession jars against baseline moral expectations, leading audiences to infer the flaw must be severe; that elevated perceived-crisis judgment fully mediates spikes in blame, anger, and negative word-of-mouth.
- **PROOF:** Xu (2021), Syracuse University 2x2 experiment (N = 224): brand-personality x response-timing interaction significantly drove perceived crisis (F(1,217) = 15.528, p < .001) and NWOM (F(1,217) = 12.087, p < .001); for sincere brands, stealing thunder scored worse than reactive disclosure on perceived crisis (5.199 vs 4.303), anger (4.580 vs 3.710), and NWOM (4.403 vs 3.358), opposite to exciting brands (NWOM 3.880 vs 4.317). ([source](https://surface.syr.edu/record/20332/files/XU_DONGQING.pdf))

### `PR-065` — crisis_response_counterspeech (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy LLM-generated contextualized counterspeech that directly quotes or references the specific content of an offender's hateful post in public replies.
- **WHEN:** Running automated or AI-assisted public counterspeech interventions on X/Twitter against users who posted hateful or abusive content.
- **WHY:** Directly referencing the content of a user's hostile post triggers psychological reactance; in a pre-registered Twitter/X field experiment (N=2,664), LLM-generated contextualized counterspeech failed to improve effectiveness over generic messages and risked backfiring, whereas non-contextualized warning-of-consequences replies significantly reduced hate speech.
- **PROOF:** Contextualized counterspeech generated by Generative AI may backfire (arXiv:2411.14986v3, N=2,664 pre-registered Twitter/X field experiment) ([source](http://arxiv.org/abs/2411.14986v3))

### `PR-067` — automated_content_moderation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT ship an automated fact-checking classifier into a social-learning feed without verifying its accuracy exceeds the threshold needed to outperform manual-only checking on average.
- **WHEN:** Deploying cheap, imperfect automated verification signals alongside costly manual fact-checking in feeds driven by sequential user like/dislike cascades.
- **WHY:** Although wider fact-checking helps some users escape wrong cascades, automated misclassifications simultaneously divert cautious users away from accurate manual checks; simulations show adding the automated tool outperforms manual-only checking on average only above a strict accuracy threshold.
- **PROOF:** When Imperfect Automated Fact-Checking Backfires: Social Learning in the Presence of Misinformation (arXiv:2611.08053v1) ([source](http://arxiv.org/abs/2611.08053v1))

### `PR-064` — narrative_repositioning (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT confront echo-chamber audiences solely with opposing viewpoints from the outset without first pacing their existing stance before gradually leading toward the target message.
- **WHEN:** Executing multi-touch narrative-shift or counter-polarization outreach on microblogging networks where users rarely encounter opposing opinions.
- **WHY:** Direct exposure to opposing views in echo chambers yields minimal persuasion and induces a backfire effect that entrenches original beliefs; persuasion was most effective only when bots first posted stance-aligned ("pacing") content before gradually introducing opposing ("leading") messages paired with contact.
- **PROOF:** Mitigating the Backfire Effect Using Pacing and Leading (arXiv:2008.00049v1, longitudinal Twitter field experiment) ([source](http://arxiv.org/abs/2008.00049v1))

### `PR-068` — crisis_monitoring_detection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely solely on post text, static network structure, or raw interaction counts to detect emerging media controversies without measuring ascending gradients of likes.
- **WHEN:** Running automated controversy or PR-backlash detection pipelines across Chinese or English online news and social-media comment threads.
- **WHY:** Ideological backfire conflicts produce an "ascending gradient of likes" (replies receiving more likes than their parent comments) and reply-count gradients between neighboring tiers; multi-algorithm evaluations across Chinese and English media show these gradient features significantly outperform textual, structural, and standard interactive features.
- **PROOF:** Backfire Effect Reveals Early Controversy in Online Media (arXiv:2403.02708v2, cross-platform Chinese and English media evaluation) ([source](http://arxiv.org/abs/2403.02708v2))

### `PR-069` — journalism_comment_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT wait for high top-level post volume before triaging an incipient media backlash when reply-to-parent like inversion already appears in early comment tiers.
- **WHEN:** Monitoring nascent online news discussions or brand threads where only sparse early reactions or a small number of hot items exist.
- **WHY:** Because the backfire effect drives counter-engagement in lower reply tiers, ascending like and reply gradients between adjacent tiers emerge immediately and sustain strong controversy-detection performance even when only minimal early thread data is available.
- **PROOF:** Backfire Effect Reveals Early Controversy in Online Media (arXiv:2403.02708v2) ([source](http://arxiv.org/abs/2403.02708v2))

### `PR-071` — misinformation_correction (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER broadcast uniform social-correction replies to misinformation posts without first scoring replier user attributes and reply linguistic/engagement features for backfire risk.
- **WHEN:** Deploying or moderating counter-misinformation reply campaigns on X (formerly Twitter) where targeted posters or users respond publicly to corrective messages.
- **WHY:** Across 55,549 triples of misinformation posts, counter-misinformation replies, and subsequent user responses on X, replies bifurcate into corrective, neutral, or backfire outcomes determined significantly by reply linguistic/engagement features and replier user attributes (predictable at 0.816 F1), so unscreened corrections risk triggering backfire.
- **PROOF:** Corrective or Backfire: Characterizing and Predicting User Response to Social Correction (arXiv:2403.04852v1, 55,549 X/Twitter triples, 0.816 F1 prediction model) ([source](http://arxiv.org/abs/2403.04852v1))

### `PR-072` — polarization_and_echo_chambers (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume that exposing networked audiences to opposing viewpoints in ungrounded social feeds will automatically moderate opinions toward consensus.
- **WHEN:** Modeling public-opinion shifts or designing cross-cutting media exposure interventions in social networks lacking an external ground-truth reality anchor.
- **WHY:** When biased assimilation (adopting opinions similar to one's own) operates alongside the backfire effect (further entrenching in one's stance when exposed to opposite opinions) without grounding in a known reality, cross-cutting exposure can drive opinions into extreme polarization rather than moderation.
- **PROOF:** Opinion Dynamics with Backfire Effect and Biased Assimilation (arXiv:1903.11535v1) ([source](http://arxiv.org/abs/1903.11535v1))

### `PR-075` — post_rebuttal_silence_attribution (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a sharp drop in hostile cluster repost participation after corrective news as proof that core opponents changed their minds
- **WHEN:** Interpreting social-listening metrics after news denials when anti-claim repost activity contracts faster than pro-claim activity
- **WHY:** Transition tracking of Japanese vaccine-shedding discourse showed that anti-vaccine supporters withdrew from repost activity rather than converting to pro-vaccine diffusion, meaning visible repost decay reflects silent disengagement while core opponents remain unconverted
- **PROOF:** Asymmetric Decline Rather Than Backfire: A Repost-Network Analysis of Japanese Vaccine-Shedding Misinformation on X (arXiv:2610.40677v1) ([source](http://arxiv.org/abs/2610.40677v1))

### `PR-078` — asymmetric_polarization_decay (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT forecast symmetric disengagement across opposing ideological poles as overall controversy volume declines after media denials
- **WHEN:** Modeling post-rebuttal share of voice in a two-pole repost network following authoritative news coverage denying a viral health claim
- **WHY:** After news coverage denying shedding, overall topic activity declined asymmetrically: repost participation in the anti-vaccine cluster dropped more sharply than in the pro-vaccine cluster due to simultaneous anti-claim withdrawal and non-expressive user entry
- **PROOF:** Asymmetric Decline Rather Than Backfire: A Repost-Network Analysis of Japanese Vaccine-Shedding Misinformation on X (arXiv:2610.40677v1) ([source](http://arxiv.org/abs/2610.40677v1))

### `PR-114` — derivative_certification_overreach (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leverage expedited or legacy-derivative regulatory approval pathways for hardware whose physical geometry changed aerodynamic behavior
- **WHEN:** When re-engining or modifying a legacy platform alters mounting geometry and flight dynamics relative to the baseline certified model
- **WHY:** Treating a physically altered platform as a minor derivative to avoid full recertification leaves critical failure modes under-examined and exposes both the manufacturer and the regulator to catastrophic liability and credibility collapse once operational failures occur.
- **PROOF:** Boeing mounting larger engines higher on the 737 MAX 8 wing due to low ground clearance and the FAA facing scrutiny over rushing certification before Lion Air 610 and Ethiopian Airlines 302 crashed ([source](https://www.youtube.com/watch?v=H2tuKiiznsY))

### `PR-116` — crisis_vs_publicity_role_separation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hire or rely on a traditional publicity publicist to manage an active reputation crisis.
- **WHEN:** When a breaking scandal, public backlash, or hostile media narrative threatens a public figure or business owner.
- **WHY:** Publicists maximize visibility by pitching and planting stories, which expands the attack surface and drives more coverage—the exact opposite of crisis management, which shrinks surface area, kills stories, and optimizes for damage avoided.
- **PROOF:** Molly McPherson ('The Blake Lively PR Disaster No One Is Talking About [part 1]') analyzing how Blake Lively's team confused publicity with crisis management during the August 2024 'It Ends With Us' backlash. ([source](https://www.youtube.com/watch?v=nbC7FsEcaRo))

### `PR-117` — trade_press_narrative_planting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT plant conflicting or visibly orchestrated spin stories simultaneously across competing trade and entertainment outlets like People, Deadline, and Variety.
- **WHEN:** When attempting to counter negative press or shift blame across entertainment or industry media during an ongoing public feud.
- **WHY:** Divergent leaks across competing publications expose the underlying PR machinery ('all the strings showing'), signaling calculated manipulation rather than truth and turning the PR tactics themselves into the story.
- **PROOF:** Molly McPherson ('The Blake Lively PR Disaster No One Is Talking About [part 1]') noting how People, Deadline, and Variety published divergent angles during the Lively-Baldoni fallout, making all the PR strings show. ([source](https://www.youtube.com/watch?v=nbC7FsEcaRo))

### `PR-122` — litigation_pr_alignment (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat a public reputation meltdown solely as a legal dispute managed by lawyers parsing filings, settlements, and depositions.
- **WHEN:** When a high-profile dispute enters litigation while simultaneously playing out across mainstream press and social media.
- **WHY:** Court filings lag public sentiment and omit reputational dynamics; focusing exclusively on legal strategy leaves the court of public opinion unguarded, where lasting brand and career damage occurs.
- **PROOF:** Molly McPherson ('The Blake Lively PR Disaster No One Is Talking About [part 1]') warning that lawyers and commentators dissecting filings and depositions miss that the real Lively-Baldoni story is the PR failure. ([source](https://www.youtube.com/watch?v=nbC7FsEcaRo))

### `PR-154` — crisis_self_disclosure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT pitch external journalists to 'steal thunder' on a contained operational incident that reporters are not yet investigating.
- **WHEN:** An internal breach or operational error affects a bounded customer or employee cohort with no active press inquiry or viral social-referral momentum.
- **WHY:** With shrunken newsrooms and collapsing social-referral traffic, journalists rarely discover localized issues on their own; issuing a proactive press release supplies packaged details and quotes that create a national press cycle where none would have occurred, whereas direct owned-channel disclosure preserves framing without external amplification.
- **PROOF:** Mitchell (2024), PRSA Strategies & Tactics (citing Similarweb data showing a 53% three-year drop in organic social referrals to top-100 news sites and Challenger, Gray & Christmas tracking 21,400 media job cuts in 2023): proactive press pitches can manufacture or extend news cycles, whereas owned-channel disclosure confines the narrative to impacted stakeholders. ([source](https://prsay.prsa.org/2024/05/15/why-the-stealing-thunder-theory-of-crisis-comms-requires-focus-and-intent/))

### `PR-126` — investigative_interview_confrontation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let a pardoned or acquitted interview subject blame a verdict on jury bias without confronting them with their own contemporaneously recorded messages.
- **WHEN:** When interviewing a formerly convicted subject who claims their trial jury pool was prejudiced or corrupt.
- **WHY:** Leaving procedural bias claims unchallenged lets the subject rewrite the evidentiary record for viewers; citing their own verbatim posts ("don't effing leave. Make no mistake, we did this") forces them to defend their actual words rather than attacking the venue.
- **PROOF:** Laura Coates (CNN interview with Enrique Tarrio, part 1): when Tarrio claimed the DC jury pool was unfair because jurors called Proud Boys white supremacists and Nazis, Coates immediately read back his own messages ("proud of my boys and my country, don't effing leave. Make no mistake, we did this"). ([source](https://www.youtube.com/watch?v=m86JdXK7JLU))

### `PR-128` — investigative_apology_forensics (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT cite a subject's prior courtroom apology as proof of remorse without quoting its exact sentencing-hearing phrasing and forcing them to clarify personal fault.
- **WHEN:** When an interview subject pivots from a prior sentencing-hearing allocution to post-release claims of total innocence.
- **WHY:** Subjects routinely issue hedged non-apologies ("sorry it happened" rather than "sorry for what I did"); quoting the exact sentencing language exposes the contradiction and forces them to state explicitly on the record whether they accept personal responsibility.
- **PROOF:** Laura Coates (CNN interview with Enrique Tarrio, parts 1-2): Coates quoted Tarrio's sentencing statement ("national embarrassment", "extremely ashamed and disappointed") after he denied wrongdoing, forcing him to admit on-air that "it wasn't because of my actions that that occurred. It's just me being sorry for what happened that day." ([source](https://www.youtube.com/watch?v=m86JdXK7JLU))

### `PR-130` — investigative_rhetoric_unpacking (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let a public figure redefine an incendiary threat term like "retribution" as benign "investigations" without forcing them to name exact targets and address vigilante risk.
- **WHEN:** When a high-clout guest walks back prior inflammatory rhetoric during a post-crisis rehabilitation interview.
- **WHY:** Allowing a vague euphemism ("the process needs to be investigated") lets the subject sound reasonable while signaling targets to followers; pressing for specific names and asking about non-official vigilantes surfaces the real-world intimidation risk.
- **PROOF:** Laura Coates (CNN interview with Enrique Tarrio, part 3): after Tarrio claimed "retribution" meant "investigations," Coates asked "who would you be investigating?"—getting him to name Merrick Garland and Matthew Graves—and pressed him on whether his clout invites followers to take a "vigilante approach, even if nonviolent." ([source](https://www.youtube.com/watch?v=m86JdXK7JLU))

### `PR-131` — investigative_pivot_discipline (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT chase a subject's procedural deflection onto a co-defendant's indictment history at the expense of returning to the core factual question about the subject's own actions.
- **WHEN:** When a guest answers a direct accountability question by attacking prosecutorial charging strategy or superseding indictments.
- **WHY:** Debating charging mechanics derails the interview into legalistic weeds where the host loses narrative control; briefly acknowledging the procedural posture and immediately locking back onto the central contradiction keeps the factual record in focus.
- **PROOF:** Laura Coates (CNN interview with Enrique Tarrio, part 2): when Tarrio argued the DOJ "paraded" a co-defendant across superseding indictments to "muddy the waters," Coates acknowledged the pardon and conviction posture and redirected: "but I want to stay on this point. You really didn't know that there was an extent of the violence..." ([source](https://www.youtube.com/watch?v=m86JdXK7JLU))

### `PR-141` — blame_shifting_litigation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT file a multi-million-dollar scapegoat lawsuit against outside production vendors while a separate in-house campaign fuels the same scandal.
- **WHEN:** When concurrent advertising controversies erupt on social media and crisis counsel proposes suing third-party agencies.
- **WHY:** Consumers hold the contracting brand accountable for final sign-off; suing external set designers while a parallel in-house campaign depicts the same taboo looks dishonest, alienates celebrity ambassadors, and forces an eventual full retreat.
- **PROOF:** In November 2022, Balenciaga filed a $25 million Manhattan state court suit against production company North Six and set designer Nicholas Des Jardins over a Spring/Summer 2023 shoot featuring a background excerpt from United States v. Williams (2008), while a separate Balenciaga-directed Gift campaign showed children holding bondage-style teddy bear bags (CBS News, Nov 28, 2022); after Kim Kardashian publicly re-evaluated ties, Balenciaga apologized for both. ([source](https://www.cbsnews.com/news/balenciaga-lawsuit-north-six-nicholas-des-jardins-bdsm-teddy-bears/))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `PR-110` — coupled_brand_contagion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT market two partners, executives, or co-founders as an inseparable "dream team" without crisis-isolation boundaries
- **WHEN:** When two public figures intertwine their social media personas, cross-promote ventures, and share crisis representation
- **WHY:** Tightly coupled co-branding guarantees symmetric reputational contagion: an on-set dispute, budget overreach, or legal retaliation targeting one partner immediately drags the other—and their publicist—into the same blast radius, compounding public backlash across both fanbases.
- **PROOF:** Justin Baldoni's $400 million lawsuit naming Blake Lively, Ryan Reynolds, and publicist Leslie Sloane together after years of joint "power couple" social media branding ([source](https://www.youtube.com/watch?v=zkjn-FaOEzs))

### `PR-135` — crisis_pr_retroactive_rebranding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT expect media outlets to drop an established leadership label ("ex-leader") merely because you issue a statement demanding they stop using it while refusing to disclose group structure.
- **WHEN:** When a former group figurehead tries to distance themselves from an organization's conduct during ongoing legal or media scrutiny.
- **WHY:** Withholding organizational facts while dictating terminology signals evasion rather than separation; journalists will simply quote your refusal on-air and continue holding you to the leadership standard implied by your public record and subgroups.
- **PROOF:** Laura Coates (CNN interview with Enrique Tarrio, part 2): Coates explicitly noted Tarrio's statement telling media not to call him "ex-leader" and declining to provide structure details, then immediately asked: "assuming you are viewed as the leader of the Proud Boys, do you take any responsibility..." ([source](https://www.youtube.com/watch?v=m86JdXK7JLU))
