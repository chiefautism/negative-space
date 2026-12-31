# E-Commerce, Marketplaces & Platform Liquidity — Negative-Space Constraints (`45` verified)

> Disintermediation, cold-start failure, chargeback/return fraud, FBA commingling & review bombs  
> **Compressed constraints:** `45` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (6)

### `MKTPL-001` — ad_tech_auctions
- **DON'T:** Do not use a standard VCG auction when selling complementary goods or hybrid ad slots if competitive revenue is required.
- **WHEN (Context/Regime):** Allocating bundled or complementary goods (such as an ad slot accepting either 1 image ad or k text ads) among high-value bidders.
- **WHY IT BREAKS:** Under complementarities, VCG prices collapse to low or zero revenue even when a competitive (core) outcome could capture substantial revenue without blocking coalitions defecting.
- **PROOF:** arXiv:1505.07911v2 ("Core-competitive Auctions") documents that VCG produces low or even zero revenue under complementarities despite high agent valuations, motivating core-competitive auctions for the Text-and-Image ad-slot setting. ([source](http://arxiv.org/abs/1505.07911v2))

### `MKTPL-002` — ad_tech_auctions
- **DON'T:** Do not deploy a deterministic incentive-compatible auction in a Text-and-Image ad slot when O(ln ln k) core-competitive revenue scaling is needed as text-ad slot capacity k grows.
- **WHEN (Context/Regime):** Selling an ad slot configurable as either 1 image ad or k text ads via an incentive-compatible mechanism.
- **WHY IT BREAKS:** Deterministic incentive-compatible mechanisms hit a tight Theta(sqrt(ln k)) core-competitiveness lower bound, suffering exponentially worse worst-case revenue loss relative to the minimum core than an O(ln ln k) randomized auction.
- **PROOF:** arXiv:1505.07911v2 ("Core-competitive Auctions") proves tight bounds for the Text-and-Image ad slot: a randomized auction achieves O(ln ln k) core-competitiveness, whereas any deterministic incentive-compatible auction cannot beat Theta(sqrt(ln k)). ([source](http://arxiv.org/abs/1505.07911v2))

### `MKTPL-003` — network_connectivity
- **DON'T:** NEVER connect a critical platform host or edge network to only a single upstream network when continuous availability is required.
- **WHEN (Context/Regime):** Production hosts or end-user networks requiring resilience against single-upstream connection outages.
- **WHY IT BREAKS:** A single-homed host has zero alternate routing paths, so any single connection failure severs packet delivery completely instead of failing over onto remaining networks.
- **PROOF:** Computer network multihoming failover invariance: packets route across remaining connections when one upstream link fails. ([source](https://en.wikipedia.org/wiki/Multihoming))

### `MKTPL-004` — network_connectivity
- **DON'T:** DO NOT restrict bandwidth-intensive or latency-sensitive hosts to a single network link when multiple connections are available for simultaneous use.
- **WHEN (Context/Regime):** Networked hosts transferring high-volume traffic or serving diverse destinations where link capacity or route efficiency matters.
- **WHY IT BREAKS:** Single-network connectivity caps bandwidth at one link and eliminates outbound route choice, forfeiting simultaneous transmit/receive throughput multiplication and optimal destination-specific routing.
- **PROOF:** Network multihoming throughput multiplication and destination-based outbound route selection. ([source](https://en.wikipedia.org/wiki/Multihoming))

### `MKTPL-005` — platform_economics
- **DON'T:** NEVER conflate demand-side network effects with supply-side economies of scale when modeling platform unit economics or competitive moats.
- **WHEN (Context/Regime):** Strategic modeling and pricing analysis of information and communication technology platforms versus traditional manufacturing businesses.
- **WHY IT BREAKS:** Economies of scale cut the supplier's average production cost with volume, whereas network effects raise customer utility and willingness to pay as compatible user count grows; confusing the two misallocates capital between cost reduction and user-network expansion.
- **PROOF:** Economic distinction between network externalities (demand-side willingness-to-pay growth) and economies of scale (supply-side average production cost decline in manufacturing). ([source](https://en.wikipedia.org/wiki/Network_effect))

### `MKTPL-006` — recommender_systems
- **DON'T:** NEVER rely exclusively on automated historical-interaction inference to rank or match newly onboarded users or newly listed items.
- **WHEN (Context/Regime):** Automated recommender or matching pipelines evaluating new users or new catalog items with insufficient interaction history.
- **WHY IT BREAKS:** An automated data-modeling engine cannot logically or statistically draw any valid inferences about entities for which it has not yet gathered sufficient historical information.
- **PROOF:** Cold start failure in automated data-modeling and recommender systems lacking prior user or item interaction records. ([source](https://en.wikipedia.org/wiki/Cold_start_%28recommender_systems%29))

## Tier A — Repeated Empirical Failure Modes & Postmortems (32)

### `MKTPL-007` — b2b_distribution_pricing
- **DON'T:** NEVER invoice a wholesale distributor above the supplier-set end-user price without an automated price-protection credit or rebate mechanism.
- **WHEN (Context/Regime):** Multi-tier distribution supply chains where the supplier sets an end-user price lower than the price billed to the distributor.
- **WHY IT BREAKS:** Selling to the distributor above the contracted end-user price creates an immediate per-unit loss on resale, prompting the distributor to submit a chargeback against the supplier to recover the difference.
- **PROOF:** B2B distribution-industry chargeback mechanism where distributors file chargebacks against suppliers to recover margin lost on end-user price gaps. ([source](https://en.wikipedia.org/wiki/Chargeback))

### `MKTPL-008` — chargeback_fraud
- **DON'T:** NEVER fulfill goods or services on credit card payments without delivery verification and payment-method liability controls against cardholder-initiated reversals.
- **WHEN (Context/Regime):** Online and card-present sales where the legitimate cardholder uses their own credit card, receives the purchased goods or services, and files a post-delivery chargeback.
- **WHY IT BREAKS:** Once the issuing bank approves the cardholder's chargeback, the underlying financial transaction is canceled and refunded, leaving the merchant financially accountable depending on the payment method used.
- **PROOF:** Friendly fraud (chargeback fraud) where genuine cardholders obtain goods/services and subsequently extract an issuer-approved refund via chargeback. ([source](https://en.wikipedia.org/wiki/Friendly_fraud))

### `MKTPL-009` — checkout_and_conversion_ux
- **DON'T:** NEVER use deceptive UI flows (dark patterns) to trick shoppers into buying overpriced add-on insurance or enrolling in recurring bills.
- **WHEN (Context/Regime):** E-commerce checkouts and digital subscription sign-up flows where consent for add-ons or recurring billing is obscured.
- **WHY IT BREAKS:** Manipulative interface design provokes systematic user documentation, public naming-and-shaming registries (deceptive.design), and consumer-advocacy enforcement tracking (EFF and Consumer Reports).
- **PROOF:** Harry Brignull's darkpatterns.org / deceptive.design public naming-and-shaming registry (2010–2023) and the 2021 Electronic Frontier Foundation & Consumer Reports dark-pattern reporting database. ([source](https://en.wikipedia.org/wiki/Dark_pattern))

### `MKTPL-010` — checkout_conversion
- **DON'T:** NEVER conceal or defer transaction and delivery costs until late in a virtual shopping cart checkout flow.
- **WHEN (Context/Regime):** Virtual e-commerce checkouts serving comparison shoppers evaluating multiple competing webshops.
- **WHY IT BREAKS:** Unlike physical stores where carrying a cart creates sunk effort, online shoppers cross-checking ~5 websites and ~10 sources abandon initiated virtual carts immediately upon encountering opaque or surprise transaction and delivery fees.
- **PROOF:** Online shopping cart abandonment vs. brick-and-mortar cart commitment: shoppers compare >=5 websites across ~10 sources, and unclear transaction/delivery costs rank among the top conversion-killing triggers. ([source](https://en.wikipedia.org/wiki/Abandonment_rate))

### `MKTPL-011` — checkout_conversion
- **DON'T:** DO NOT deploy poor website functionality or complicated multi-step checkout flows assuming researched buyers will tolerate friction.
- **WHEN (Context/Regime):** High-consideration e-commerce funnels where buyers invest up to 20 hours researching before initiating a transaction.
- **WHY IT BREAKS:** Complicated processes and malfunctioning UI at the cart stage break conversion right after extensive pre-purchase research, inflating the ratio of abandoned carts to completed sales.
- **PROOF:** Virtual shopping cart abandonment mechanics documented across multi-hour online buyer research journeys (up to 20 hours across ~10 sources). ([source](https://en.wikipedia.org/wiki/Abandonment_rate))

### `MKTPL-012` — checkout_fulfillment_attribution
- **DON'T:** In e-commerce fulfillment, do not force every order through a single delivery courier just to maximize carrier volume rebates instead of offering customers a courier choice.
- **WHEN (Context/Regime):** When configuring shipping options at e-commerce checkout where carriers periodically lose or delay parcels.
- **WHY IT BREAKS:** Removing carrier choice makes the merchant 100% causally responsible in the customer's eyes for any transit failure; letting the customer pick the courier transfers blame attribution for delivery errors onto the chosen courier or the customer's own selection, insulating merchant trust.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Sutherland calls single-carrier lock-in (to chase volume rebates) a "grotesque mistake," explaining that if a merchant mandates UPS/DPD and a parcel goes missing, the customer blames the merchant, whereas if the customer chose Royal Mail, they blame Royal Mail. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKTPL-013` — consumer growth benchmarks & virality
- **DON'T:** Do NOT rely on paid advertising before building organic virality or network effects, and do NOT treat <=5% month-over-month user growth as breakout-viable for a consumer startup.
- **WHEN (Context/Regime):** Operating an early-stage consumer app or marketplace from launch toward initial scale (e.g., first 1M users).
- **WHY IT BREAKS:** At <=5% MoM, growth fails to compound to breakout scale, and omitting viral loops (e.g., Facebook photo-tagging prompts, Wordle social grids) or Metcalfe's-law network effects forces continuous paid spend whose acquisition stops as soon as ad budgets turn off.
- **PROOF:** Former Monzo & Grouper operator, YC Startup School 'Consumer Startup Metrics (Part 1)'—Monzo reached 1M customers before spending on direct ads; benchmarks 15% MoM (5x/yr) as good, 10% MoM (~3x/yr) as okay, and <=5% MoM as unlikely to break out. ([source](https://www.youtube.com/watch?v=fdD4y4Civp4))

### `MKTPL-014` — dropship_fulfillment
- **DON'T:** DO NOT run a pure drop-shipping model for high-velocity core SKUs or strict SLA guarantees when relying on external manufacturers, wholesalers, or fulfillment houses.
- **WHEN (Context/Regime):** Online retail operations deciding which SKUs to warehouse in-house versus forward directly to manufacturers, wholesalers, or fulfillment houses.
- **WHY IT BREAKS:** Keeping zero inventory strips the seller of control over product quality, storage, inventory accuracy, and shipping, compressing profit margins and elevating shipping delays and supply chain failures on core volume.
- **PROOF:** Drop-shipping operational trade-off exemplified by early Amazon holding ~2,000 popular books in stock while drop-shipping the >1M long-tail catalog. ([source](https://en.wikipedia.org/wiki/Drop_shipping))

### `MKTPL-015` — dropship_fulfillment
- **DON'T:** NEVER allow drop-ship publishers or wholesalers to ship forwarded orders with inconsistent third-party branding when operating a unified retail storefront.
- **WHEN (Context/Regime):** E-commerce storefronts scaling long-tail catalog breadth via forwarded drop-ship orders to external publishers or wholesalers.
- **WHY IT BREAKS:** Because the seller delegates physical handling and shipping to external parties, failing to enforce storefront packaging standards exposes fulfillment fragmentation and weakens customer trust in the seller's brand.
- **PROOF:** Early Amazon hybrid book-fulfillment constraint: forwarding long-tail orders to publishers and wholesalers while mandating Amazon-branded packaging. ([source](https://en.wikipedia.org/wiki/Drop_shipping))

### `MKTPL-016` — dynamic_pricing
- **DON'T:** DO NOT apply flat uniform pricing across peak and off-peak demand periods in capacity-constrained markets.
- **WHEN (Context/Regime):** Supply-constrained sectors experiencing sharp temporal swings between peak rushes and off-peak troughs (e.g., rush meals, peak electricity, event tickets).
- **WHY IT BREAKS:** Uniform pricing fails to incentivize buyers to shift demand into low-demand windows or disincentivize consumption during peak scarcity, causing inefficient allocation of limited capacity and lower total welfare.
- **PROOF:** Economic welfare and resource-allocation comparison of dynamic/surge pricing versus uniform pricing across hospitality, tourism, entertainment, retail, electricity, and public transport. ([source](https://en.wikipedia.org/wiki/Dynamic_pricing))

### `MKTPL-017` — flash_sale_unit_economics
- **DON'T:** NEVER build a standalone e-commerce business or small-business acquisition model exclusively around 24-to-36-hour single-product flash-sale ("deal-of-the-day") sites.
- **WHEN (Context/Regime):** Standalone e-commerce operators or small businesses relying on 24–36 hour single-SKU daily-deal blasts via email and social networks as a primary business model.
- **WHY IT BREAKS:** One-day flash-deal economics proved financially unviable for small businesses and lacked standalone longevity, causing most deal-of-the-day operators to shut down or be absorbed by larger companies by 2026.
- **PROOF:** 2011–2026 deal-of-the-day sector trajectory showing small-business unviability concerns followed by mass buyouts or business closures of most standalone daily-deal sites by 2026. ([source](https://en.wikipedia.org/wiki/Deal-of-the-day))

### `MKTPL-018` — last_mile_logistics
- **DON'T:** DO NOT optimize B2C e-commerce freight or ride-sharing logistics purely around central hubs while leaving last-mile cost, transparency, efficiency, or local infrastructure unresolved.
- **WHEN (Context/Regime):** The final leg moving goods or passengers from a transportation hub to their final end destination in B2C e-commerce or mobility networks.
- **WHY IT BREAKS:** Friction, opaque tracking, high unit cost, and poor local infrastructure in the final leg stall overall delivery performance and drive users to abandon the journey or switch transport modes.
- **PROOF:** Last-mile bottleneck syndrome in telecommunications home hookups, B2C e-commerce freight, and ride-sharing passenger transport. ([source](https://en.wikipedia.org/wiki/Last_mile_%28transportation%29))

### `MKTPL-019` — market_arbitrage_and_liquidity
- **DON'T:** NEVER treat statistical arbitrage, merger arbitrage, or relative-value convergence trades on merely similar assets as risk-free academic arbitrage.
- **WHEN (Context/Regime):** Trades exploiting price spreads between similar (non-identical) assets or across non-instantaneous settlement windows.
- **WHY IT BREAKS:** Unlike true academic arbitrage on identical assets, convergence trades remain exposed to adverse price fluctuations, currency devaluation, and derivative devaluation that can produce net losses.
- **PROOF:** Failure modes of statistical arbitrage and merger arbitrage relative-value trades versus pure academic arbitrage (zero negative cash flow across all states on identical cash flows). ([source](https://en.wikipedia.org/wiki/Arbitrage))

### `MKTPL-020` — market_arbitrage_and_liquidity
- **DON'T:** DO NOT execute cross-market arbitrage trades without deducting full transaction costs and accounting for execution-lag price fluctuations.
- **WHEN (Context/Regime):** Multi-market spread trades where buy and sell legs incur friction fees or are not strictly instantaneous.
- **WHY IT BREAKS:** Transaction costs and interim price convergence or drift compress thin gross spreads below zero before both matching deals settle.
- **PROOF:** Academic arbitrage risk-free profit boundary ("positive cash flow after transaction costs") vs. practical margin erosion from price fluctuations during multi-market execution. ([source](https://en.wikipedia.org/wiki/Arbitrage))

### `MKTPL-021` — marketplace_authentication
- **DON'T:** DO NOT rely solely on checking for spelling or obvious material defects to screen out counterfeit consumer goods.
- **WHEN (Context/Regime):** Marketplace anti-counterfeit moderation or buyer inspection of discounted branded handbags, watches, shoes, jerseys, or consumer goods.
- **WHY IT BREAKS:** Counterfeit networks distribute goods both with and without noticeable spelling or material errors, allowing visually passable fakes to evade naive surface inspection.
- **PROOF:** Global counterfeit market analysis (OECD 2019 / 2030 projections) showing branded fashion, watches, shoes, and unlicensed sports jerseys circulating both with and without noticeable spelling or material errors. ([source](https://en.wikipedia.org/wiki/Counterfeit_consumer_good))

### `MKTPL-022` — marketplace_governance_and_trust
- **DON'T:** NEVER operate a physical or commodity marketplace without standardized, enforced weights-and-measures verification.
- **WHEN (Context/Regime):** Multi-vendor trading venues where goods are priced and exchanged by weight or measure across independent merchants.
- **WHY IT BREAKS:** Absence of enforced measurement standards erodes consumer confidence in both product quality and price fairness, forcing unregulated informal trading to collapse or transition into chartered oversight.
- **PROOF:** Medieval European transition from informal unregulated markets to 12th-century CE formal chartered markets enforcing standardized weights and measures. ([source](https://en.wikipedia.org/wiki/Marketplace))

### `MKTPL-023` — marketplace_reputation_systems
- **DON'T:** NEVER allow unverified non-owners to submit user ratings on digital media or software review aggregators.
- **WHEN (Context/Regime):** Online review aggregators hosting video games, films, TV series, or apps exposed to external cultural, political, or franchise controversies.
- **WHY IT BREAKS:** Online message boards organize mass-movement vote brigading over short windows to flood products with negative reviews unrelated to product quality, destroying established aggregate scores.
- **PROOF:** Review bombing campaigns across Steam, Metacritic, IMDb, Rotten Tomatoes, and app stores, prompting Steam to restrict game reviews strictly to legitimate owners and other aggregators to restrict reviews to official publications. ([source](https://en.wikipedia.org/wiki/Review_bomb))

### `MKTPL-024` — marketplace_supply_chain_safety
- **DON'T:** NEVER procure or ingest deeply discounted electronics, pharmaceuticals, or cosmetics from street markets or unverified online retailers.
- **WHEN (Context/Regime):** Purchasing or sourcing branded electronics, pharmaceuticals, or cosmetics offered at a fraction of normal retail price via street markets or online retailers.
- **WHY IT BREAKS:** Unauthorized counterfeit substitutes are typically built at lower quality without brand oversight, introducing direct physical health, toxicity, and safety hazards in regulated or powered goods.
- **PROOF:** OECD 2019 counterfeit trade data ($464 billion, ~2.5% of global trade, projected to €1.67 trillion / $1.89 trillion by 2030) documenting health and safety hazards in lower-quality counterfeit goods. ([source](https://en.wikipedia.org/wiki/Counterfeit_consumer_good))

### `MKTPL-025` — marketplace_trust_and_fraud
- **DON'T:** NEVER deploy undisclosed paid or affiliated accomplices (shills) to pose as independent enthusiastic customers or discredit critics where onlookers face financial loss.
- **WHEN (Context/Regime):** Commercial marketing campaigns, sales pitches, confidence games, or cryptocurrency promotions where uninformed onlookers ("marks") risk monetary damage.
- **WHY IT BREAKS:** Secretly affiliated accomplices exploit crowd psychology to fabricate independent social proof or smear critics; once uninformed buyers face risk of loss, the practice crosses from legal claque theater into illegal fraud.
- **PROOF:** Statutory fraud liability for commercial, sales, confidence-game, and cryptocurrency shilling across jurisdictions, contrasted with legal harmless audience claques. ([source](https://en.wikipedia.org/wiki/Shill))

### `MKTPL-026` — online_auctions
- **DON'T:** NEVER run a fixed hard-close timed online auction without anti-sniping protections when true competitive bidding is required.
- **WHEN (Context/Regime):** Timed online auctions with a deterministic end-second deadline and visible or hidden current highest bids.
- **WHY IT BREAKS:** Snipers withhold bids exceeding the current high bid until the final seconds before close, leaving competing bidders zero time to react and outbid before the clock expires.
- **PROOF:** Auction sniping (bid sniping) via manual last-second entry, local sniping software, or online sniping services in timed auctions. ([source](https://en.wikipedia.org/wiki/Auction_sniping))

### `MKTPL-027` — online_auctions
- **DON'T:** DO NOT bid incrementally early in a fixed-close timed online auction expecting early lead status to hold or provide a counter-bid window.
- **WHEN (Context/Regime):** Bidding in a timed online auction against participants using sniping software or online sniping services.
- **WHY IT BREAKS:** Because snipers execute their higher bid only seconds before auction expiration, early bidders are locked out by the closing clock with no remaining time to place a counter-bid.
- **PROOF:** Timed online auction bid sniping exploit where automated snipers overtake early bids seconds before closing. ([source](https://en.wikipedia.org/wiki/Auction_sniping))

### `MKTPL-028` — payment_disputes
- **DON'T:** NEVER treat initial credit card capture or settlement as irreversible revenue before card-issuer dispute windows close.
- **WHEN (Context/Regime):** Consumer transactions settled via credit card or line of credit subject to card-issuing bank dispute resolution.
- **WHY IT BREAKS:** Upon a consumer dispute, the card-issuing bank can unilaterally order a chargeback that forcibly reverses the money transfer from the merchant back to the consumer's bank account, credit line, or card.
- **PROOF:** Card-issuer credit card chargeback mechanism reversing funds from merchant back to consumer account, line of credit, or credit card. ([source](https://en.wikipedia.org/wiki/Chargeback))

### `MKTPL-029` — platform dependency & acquisition mix
- **DON'T:** Do NOT allow paid growth to exceed 50% of total user acquisition (below a 50/50 organic-to-paid split) for any sustained period in a consumer company.
- **WHEN (Context/Regime):** Scaling user acquisition across organic channels and paid ad networks in a consumer startup.
- **WHY IT BREAKS:** Sustaining under 50% organic share makes growth structurally dependent on external ad duopolies (Google and Meta), leaving customer acquisition vulnerable to ad-auction price inflation and platform policy shifts.
- **PROOF:** Former Monzo & Grouper operator, YC Startup School 'Consumer Startup Metrics (Part 3)'—contrasts >80% organic (up to 100% early at Facebook/WhatsApp) against <50% organic, warning that heavy paid reliance hands growth control to Google and Meta. ([source](https://www.youtube.com/watch?v=fdD4y4Civp4))

### `MKTPL-030` — platform_economics
- **DON'T:** DO NOT manage an indirect (cross-group) two-sided platform using single-sided direct network growth playbooks.
- **WHEN (Context/Regime):** Platforms with at least two interdependent customer groups where one group's utility scales only as complementary group(s) grow.
- **WHY IT BREAKS:** Unlike direct networks where same-side users add complementary value to peers, an indirect network yields stagnant utility if one side scales without matching growth in the interdependent complementary group.
- **PROOF:** Direct network effects (Twitter, Facebook, Airbnb, Uber, LinkedIn, telephone, MSN/AIM/QQ, Wikipedia) versus indirect cross-group network effects (hardware plus compatible software). ([source](https://en.wikipedia.org/wiki/Network_effect))

### `MKTPL-031` — platform_economics
- **DON'T:** NEVER project self-sustaining bandwagon growth or scale back acquisition before the network crosses critical mass.
- **WHEN (Context/Regime):** Early-stage network products operating below the critical-mass adoption threshold where positive feedback has not yet stabilized.
- **WHY IT BREAKS:** Until user count reaches critical mass, both the total value delivered to existing users and the marginal motivation for non-users remain too weak to trigger the self-reinforcing bandwagon effect.
- **PROOF:** Network effect positive-feedback dynamics decomposing adoption into total effect (existing user value) and marginal effect (non-user motivation) gated by critical mass. ([source](https://en.wikipedia.org/wiki/Network_effect))

### `MKTPL-032` — post_purchase_customer_support
- **DON'T:** In e-commerce, do not hide your customer service phone number or measure phone support by keeping calls as brief as possible and minimizing call volume.
- **WHEN (Context/Regime):** When operating an online retail or e-commerce storefront where buyers may have non-standard questions, delivery failures, or cancellation requests outside the automated funnel.
- **WHY IT BREAKS:** A slick checkout funnel only works for standard happy-path buyers; blocking or rushing human phone resolution the moment a customer deviates from the narrow purchase script turns solvable friction into acute frustration and permanent defection.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Sutherland warns that e-commerce sites make the pre-purchase funnel slick while hiding phone numbers and optimizing support to prevent calls or rush them; any customer with an unusual question, delivery issue, or cancellation then enters "a world of pain." ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKTPL-033` — post_purchase_operations
- **DON'T:** Do not hand post-purchase customer responsibility over to operations teams incentivized purely by cost reduction rather than customer satisfaction.
- **WHEN (Context/Regime):** At the post-checkout handoff in e-commerce organizations when responsibility moves from marketing/acquisition to fulfillment and customer service.
- **WHY IT BREAKS:** Cost-center metrics (minimizing fulfillment spend, contact volume, and handle time) directly conflict with resolving delivery or cancellation issues, eroding repeat purchase and neutralizing the goodwill created by pre-purchase marketing.
- **PROOF:** Rory Sutherland ('Ad Expert Reveals The Worst Mistakes In Marketing'): Sutherland explains that once a customer clicks "buy," ownership shifts from marketing to teams whose KPIs are reducing delivery costs and suppressing/shortening support calls rather than customer satisfaction, undermining the entire brand investment. ([source](https://www.youtube.com/watch?v=-g4mTQuaBrI))

### `MKTPL-034` — retail_reverse_logistics
- **DON'T:** NEVER issue cash refunds on unreceipted returns or leave blank receipt tape and discarded receipts accessible at retail return counters.
- **WHEN (Context/Regime):** Brick-and-mortar retail return desks processing cash refunds alongside open merchandise shelves or unguarded POS receipt supplies.
- **WHY IT BREAKS:** Offenders return stolen merchandise for cash or steal receipt tape to fabricate returns, draining 9–15% of return volume and forcing retailers to raise prices on legitimate shoppers.
- **PROOF:** US retail return fraud losses estimated at $103 billion (~15% of projected 2024 returns) by Deloitte/Appriss Retail and 9% fraudulent return share in the 2025 NRF/Happy Returns report, mitigated via "no receipt, no return" policies. ([source](https://en.wikipedia.org/wiki/Return_fraud))

### `MKTPL-035` — retail_reverse_logistics
- **DON'T:** NEVER validate a physical retail return solely by matching a presented receipt to an identical SKU without return time-window restrictions or item-provenance checks.
- **WHEN (Context/Regime):** In-store return counters where identical merchandise remains accessible on public sales-floor shelves and time restrictions are absent.
- **WHY IT BREAKS:** An offender uses another shopper's discarded or stolen receipt to pick an unpaid matching item directly off the store shelf and return it at the desk for an instant fraudulent refund.
- **PROOF:** Shelf-pick third-party receipt return fraud documented in retail loss-prevention reports (Deloitte/Appriss Retail 2024; NRF/Happy Returns 2025), countered by strict receipt-matching and return-time limits. ([source](https://en.wikipedia.org/wiki/Return_fraud))

### `MKTPL-036` — social_feed_ranking
- **DON'T:** NEVER optimize a social or content platform's ranking feed purely for user engagement without filtering information disorder and clickbait.
- **WHEN (Context/Regime):** Algorithmic social feeds (such as Facebook News Feed) operating amid political polarization, motivated reasoning, and confirmation bias.
- **WHY IT BREAKS:** Sensationalist clickbait, misread satire, and coordinated disinformation exploit confirmation bias to generate higher engagement than credible journalism, causing the algorithm to amplify fake news and displace real news.
- **PROOF:** BuzzFeed News 2016 U.S. presidential election analysis showing top fake news stories outperforming top major-media stories in Facebook News Feed engagement. ([source](https://en.wikipedia.org/wiki/Fake_news))

### `MKTPL-037` — two_sided_platform_economics
- **DON'T:** NEVER charge symmetric access fees to the subsidy-side user group during a two-sided platform launch or standards battle.
- **WHEN (Context/Regime):** Early-stage two-sided platforms facing a chicken-and-egg cold-start problem where one side's participation drives the other side's willingness to join.
- **WHY IT BREAKS:** Because benefits to each group require cross-side economies of scale (e.g., cardholders need merchants and merchants need cardholders), failing to subsidize one group with free or freemium access prevents either side from reaching critical mass.
- **PROOF:** Rochet-Tirole and Parker-Van Alstyne two-sided market asymmetry underlying free/freemium pricing in payment cards (American Express), marketplaces (eBay, Taobao), OS/consoles (Sony), and recruitment/dating platforms (Monster.com, Match.com). ([source](https://en.wikipedia.org/wiki/Two-sided_market))

### `MKTPL-038` — two_sided_platform_economics
- **DON'T:** DO NOT rely on standalone product superiority to win a two-sided standards battle when cross-side installed-base scale lags.
- **WHEN (Context/Regime):** Platform standards competitions where end-users and complementors/merchants generate mutual network benefits.
- **WHY IT BREAKS:** Users gravitate to the standard supported by more complementors/merchants and vice versa, locking in a self-reinforcing liquidity loop that defeats rival standards lacking two-sided scale.
- **PROOF:** VHS vs. Beta standards battle and Rochet-Tirole / Parker-Van Alstyne two-sided network externality dynamics across consoles, operating systems, and payment networks. ([source](https://en.wikipedia.org/wiki/Two-sided_market))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (7)

### `MKTPL-039` — dynamic_pricing
- **DON'T:** NEVER unleash unconstrained algorithmic surge pricing during peak demand spikes without buffering against consumer price-gouging perception.
- **WHEN (Context/Regime):** Algorithmic pricing engines adjusting prices dynamically upward in response to acute demand surges, competitor moves, and external shocks.
- **WHY IT BREAKS:** Even when surge pricing efficiently allocates scarce capacity, consumers frequently interpret steep peak-demand price hikes as unfair price gouging, igniting public controversy and reputational damage.
- **PROOF:** Public price-gouging controversy triggered by algorithmic surge/demand pricing in transport, hospitality, electricity, and retail. ([source](https://en.wikipedia.org/wiki/Dynamic_pricing))

### `MKTPL-040` — marketplace_reputation_systems
- **DON'T:** DO NOT leave users without an accessible direct feedback channel during controversial product, franchise, or policy changes.
- **WHEN (Context/Regime):** Release of unpopular franchise changes or political/cultural controversies when creators or vendors appear unresponsive or inaccessible.
- **WHY IT BREAKS:** Blocked from direct engagement, frustrated users convert public rating aggregators into a mass-movement coercion tool, weaponizing coordinated negative scores to force vendor attention.
- **PROOF:** Coercive review-bombing episodes on Steam, Metacritic, IMDb, Rotten Tomatoes, and app stores triggered when vendors appear unresponsive or inaccessible to direct user feedback. ([source](https://en.wikipedia.org/wiki/Review_bomb))

### `MKTPL-041` — marketplace_reputation_systems
- **DON'T:** NEVER interpret a short-window surge of extreme negative ratings on an aggregator (Steam, Metacritic, IMDb, Rotten Tomatoes) as a direct measure of intrinsic product quality.
- **WHEN (Context/Regime):** Rapid, short-period downward rating spikes occurring on media or software aggregators during creator or distributor controversies.
- **WHY IT BREAKS:** Coordinated protests and trolling inject scores driven by external grievances rather than product attributes, invalidating raw average ratings as a quality signal.
- **PROOF:** Temporal review-bombing bursts organized via online message boards targeting Steam, Metacritic, IMDb, Rotten Tomatoes, and app stores over developer or owner actions external to the work. ([source](https://en.wikipedia.org/wiki/Review_bomb))

### `MKTPL-042` — marketplace_trust
- **DON'T:** NEVER omit verifiable seller credibility signals on a digital storefront while relying on brick-and-mortar impulse commitment.
- **WHEN (Context/Regime):** Online retail checkouts where shoppers vet sellers across external review websites and social networks prior to paying.
- **WHY IT BREAKS:** Any perceived lack of trust in the online seller causes buyers who have already populated a virtual cart to abort checkout and shift to one of the >=5 competing sites they compared.
- **PROOF:** E-commerce cart abandonment research identifying lack of trust in the online seller alongside ~10-source pre-purchase verification (review sites, social networks, competing webshops). ([source](https://en.wikipedia.org/wiki/Abandonment_rate))

### `MKTPL-043` — physical_marketplace_operations
- **DON'T:** DO NOT design physical marketplace architecture or trading schedules without matching local solar/climate exposure and product perishability cycles.
- **WHEN (Context/Regime):** Physical retail markets operating in high-insolation arid regions or handling mixed fresh-produce and non-perishable inventory.
- **WHY IT BREAKS:** Uncovered layouts under fierce sun expose traders and buyers to solar heat stress, while failing to separate morning fresh-produce hours from night non-perishable hours mismatches ambient heat and perishability windows.
- **PROOF:** Covered long-strip Middle Eastern bazaars/souks protecting against fierce sun versus mild-climate open-air markets and Asian morning (fresh produce) / night (non-perishables) market schedules. ([source](https://en.wikipedia.org/wiki/Marketplace))

### `MKTPL-044` — platform_moderation
- **DON'T:** DO NOT conflate deliberate hostile disinformation, misread satire, and unfavorable credible reporting under an uncalibrated catch-all "fake news" label.
- **WHEN (Context/Regime):** Content moderation, media literacy, or public political discourse where high-profile actors label negative press coverage as "fake news."
- **WHY IT BREAKS:** Because "fake news" lacks a fixed definition, collapsing distinct failure modes into one label lets actors cast doubt on credible reporting, systematically undermining public trust in serious media coverage.
- **PROOF:** Information disorder taxonomy breakdown and weaponized "fake news" rhetoric documented around mainstream media trust erosion. ([source](https://en.wikipedia.org/wiki/Fake_news))

### `MKTPL-045` — subscription_economics
- **DON'T:** NEVER equate continued recurring digital-subscription billing with active customer valuation or satisfaction.
- **WHEN (Context/Regime):** Recurring-interval digital subscription models relying on automatic periodic billing without explicit re-affirmation.
- **WHY IT BREAKS:** Consumer inertia causes customers to continue paying for services they no longer value simply because they do not realize they are still subscribed, masking latent churn and zero-utility accounts.
- **PROOF:** Subscription-inertia phenomenon in recurring digital products where subscribers inadvertently continue paying for unvalued services they do not realize are still active. ([source](https://en.wikipedia.org/wiki/Subscription_business_model))
