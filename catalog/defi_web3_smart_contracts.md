# DeFi, Smart Contracts, Bridges & MEV — Negative-Space Constraints (`104` verified)

> Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridge hacks  
> **Compressed constraints:** `104` | **Back to:** [README.md](../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (86)

### `DEFI-001` — abi_and_interfaces
- **DON'T:** NEVER define a Solidity interface whose function parameter types differ from the target contract's implementation (such as `uint` vs `int` instead of matching canonical `uint256`/`int256` types).
- **WHEN (Context/Regime):** When a calling contract invokes an external contract via a Solidity interface or ABI definition.
- **WHY IT BREAKS:** Method IDs are derived from the canonical function signature string; any type mismatch between interface and implementation produces two different 4-byte selectors, causing the call to miss the target function and silently execute the contract's `fallback` function.
- **PROOF:** Alice.sol and Bob.sol (incorrect_interface): Bob declares `Alice.set(uint)` while Alice implements `set(int256)`, producing different method IDs so Bob invokes Alice's `fallback` instead of `set`. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/incorrect_interface/README.md))

### `DEFI-002` — access_control
- **DON'T:** NEVER leave privileged ownership or initialization functions like changeOwner or initWallet public without enforcing an access-control modifier such as onlyOwner.
- **WHEN (Context/Regime):** When writing Solidity contracts with ownership-changing or wallet-initialization entrypoints.
- **WHY IT BREAKS:** An omitted modifier or public visibility lets any external caller invoke the function and seize contract ownership.
- **PROOF:** Unprotected.sol defines an unused onlyOwner modifier on changeOwner; Rubixi (April 2016) and Parity Wallet's initWallet in WalletLibrary.sol (July 2017) allowed anyone to claim ownership. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/unprotected_function/README.md))

### `DEFI-003` — access_control
- **DON'T:** NEVER expose internal sequence-ID insertion functions such as tryInsertSequenceId as public instead of private in multisig wallets.
- **WHEN (Context/Regime):** When managing monotonic sequence-ID bounds in Solidity multisig contracts.
- **WHY IT BREAKS:** An unprivileged caller can insert a sequence ID near MAXINT, permanently blocking all subsequent wallet transactions.
- **PROOF:** BitGo Wallet v2 allowed anyone to call tryInsertSequenceId until patched to private (commit 8042188f). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/unprotected_function/README.md))

### `DEFI-004` — amm_fee_accounting
- **DON'T:** NEVER average or weight swap fees over the pool's asset ratio instead of the actual token amount sold.
- **WHEN (Context/Regime):** When calculating swap fees on a large single-sided token sale in a broker or AMM contract.
- **WHY IT BREAKS:** Ratio-averaged fees fail to scale proportionally with sold volume, allowing a single large SPOT sale to be systematically overpaid.
- **PROOF:** BillBroker exploit (2026-12-30), losing ~19.4K USD (12,537.62 USDC and 109,781.73 SPOT). ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-005` — arbitrage_and_execution
- **DON'T:** NEVER size or lever statistical arbitrage or convergence trades (such as merger arbitrage between similar assets) as risk-free academic arbitrage.
- **WHEN (Context/Regime):** When trading spreads between similar rather than identical cash-flow assets, across non-simultaneous legs, or where transaction costs and currency/derivative exposures exist.
- **WHY IT BREAKS:** True academic arbitrage requires zero negative cash flow in every probabilistic and temporal state after transaction costs; merely similar assets lack identical payoff states, so interim price fluctuations compress profit margins and currency or derivative devaluation turns expected convergence profits into realized losses.
- **PROOF:** Economic arbitrage definition vs. practical/statistical arbitrage risks in Arbitrage (Wikipedia): non-identical assets and execution gaps expose trades to price fluctuations and currency or derivative devaluation. ([source](https://en.wikipedia.org/wiki/Arbitrage))

### `DEFI-006` — arbitrage_and_execution
- **DON'T:** NEVER model, backtest, or size market executions under the assumption that algorithmic trading or software quotes eliminate slippage.
- **WHEN (Context/Regime):** Whenever executing trades against finite order-book or liquidity depth, non-trivial order sizes, and non-zero market friction.
- **WHY IT BREAKS:** Market impact, finite liquidity, and frictional costs strictly separate the execution price indicated by trading software from the actual realized fill price; assuming zero slippage systematically overstates strategy edge and causes live fills to underperform backtests.
- **PROOF:** Slippage mechanics in Slippage (finance) (Wikipedia): algorithmic trading reduces slippage and can be backtested, but eliminating slippage is impossible. ([source](https://en.wikipedia.org/wiki/Slippage_%28finance%29))

### `DEFI-007` — blockchain_privacy_protocols
- **DON'T:** Do NOT deploy basic single-mechanism blockchain Stealth Address (SA) protocols when key leakage or quantum adversaries are within the threat model.
- **WHEN (Context/Regime):** Programmable blockchain transactions using basic Stealth Address (SA) schemes to unlink transaction outputs from recipient public addresses.
- **WHY IT BREAKS:** Basic SA constructions leak keying material under key-leakage conditions and rely on assumptions vulnerable to quantum attacks, allowing adversaries to break transactional anonymity and link outputs back to recipient addresses.
- **PROOF:** "HE-DKSAP: Privacy-Preserving Stealth Address Protocol via Additively Homomorphic Encryption" documents that basic stealth address schemes suffer from vulnerabilities to key leakage and quantum computing attacks, motivating HE-DKSAP (and FHE-DKSAP) built on additively homomorphic encryption. ([source](http://arxiv.org/abs/2312.10698v1))

### `DEFI-008` — bridges_and_sidechains
- **DON'T:** DO NOT concentrate hundreds of millions in bridged assets on a custom, studio-operated sidechain without high-assurance independent bridge and validator security.
- **WHEN (Context/Regime):** When an application bridges high-value Ethereum L1 liquidity onto a dedicated, narrower-validator sidechain to avoid L1 fees or latency.
- **WHY IT BREAKS:** Moving custody onto a studio-built sidechain concentrates enormous TVL behind a much smaller security perimeter than Ethereum mainnet; state-sponsored attackers (such as Lazarus Group) targeting that sidechain compromise the bridge/network directly and drain hundreds of millions in a single breach.
- **PROOF:** March 2022 compromise of Sky Mavis's Ronin Network (Axie Infinity's Ethereum-linked sidechain), in which hackers linked to North Korea's Lazarus Group stole approximately US$620 million in cryptocurrency. ([source](https://en.wikipedia.org/wiki/Axie_Infinity))

### `DEFI-009` — consensus_and_cryptoeconomics
- **DON'T:** NEVER deploy a digital currency or offline payment scheme without either a centralized blind-signature authority, offline secret splitting, or decentralized consensus (proof-of-work or proof-of-stake).
- **WHEN (Context/Regime):** Whenever digital value units can be copied or concurrently submitted to multiple recipients without a globally enforced uniqueness or ordering check.
- **WHY IT BREAKS:** Without cryptographic exclusivity or consensus ordering over state transitions, the same currency unit can be spent multiple times, generating unbacked duplicate currency that causes supply inflation, devalues the currency, and destroys user trust.
- **PROOF:** Double-spending attack dynamics and cryptographic/consensus defenses (blind signatures, secret splitting, PoW, PoS) in Double-spending (Wikipedia). ([source](https://en.wikipedia.org/wiki/Double-spending))

### `DEFI-010` — consensus_and_cryptoeconomics
- **DON'T:** DO NOT weight governance, voting, or reputation systems one-per-identity in a permissionless or pseudonymous network.
- **WHEN (Context/Regime):** When creating new pseudonymous identities has near-zero marginal cost relative to the influence, voting power, or rewards gained per identity.
- **WHY IT BREAKS:** An attacker can cheaply manufacture a large fleet of pseudonymous identities and aggregate their weight to gain disproportionate influence over the network, subverting reputation, governance, or allocation rules.
- **PROOF:** Sybil attack ("pseudospoofing") mechanism named by Brian Zill (Microsoft Research, 2002) and earlier analyzed by L. Detweiler on the Cypherpunks mailing list. ([source](https://en.wikipedia.org/wiki/Sybil_attack))

### `DEFI-011` — consensus_and_cryptoeconomics
- **DON'T:** DO NOT execute an irregular state-change hard fork on a live public blockchain assuming the unaltered ledger history will disappear cleanly.
- **WHEN (Context/Regime):** When an irregular state rollback divides miners, node operators, and users over ledger immutability.
- **WHY IT BREAKS:** Because the pre-fork software and ledger history are open source and locally verifiable, dissenting miners and nodes continue validating transactions on the unaltered chain, producing a permanent network split and two competing native assets (ETH and ETC).
- **PROOF:** Permanent Ethereum (ETH) vs. Ethereum Classic (ETC) chain split following the July 20, 2016 DAO hard fork, with ETC remaining a live proof-of-work smart-contract chain even after Ethereum's 2022 proof-of-stake transition. ([source](https://en.wikipedia.org/wiki/Ethereum_Classic))

### `DEFI-012` — contract_initialization
- **DON'T:** NEVER rely on a legacy contract-named constructor function instead of the Solidity constructor keyword.
- **WHEN (Context/Regime):** When writing or renaming Solidity contracts that initialize state variables at deployment.
- **WHY IT BREAKS:** A mismatched constructor name compiles into runtime bytecode as a callable public function, letting anyone overwrite initialized state.
- **PROOF:** Rubixi.sol named its constructor DynamicPyramid instead of Rubixi (also shown in incorrect_constructor.sol), exposing initialization to any caller. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/wrong_constructor_name/README.md))

### `DEFI-013` — cross_contract_reentrancy
- **DON'T:** NEVER rely solely on local single-contract reentrancy guards (`nonReentrant`) to protect multi-contract DApps.
- **WHEN (Context/Regime):** When protocol state transitions span multiple interacting contracts via EVM message passing.
- **WHY IT BREAKS:** Per-contract mutex locks do not synchronize across separate contract addresses, allowing cross-contract reentrancy against shared protocol invariants.
- **PROOF:** Sentinel evaluation across 70 vulnerable contracts (arXiv:2605.25207v1), citing ~80M USD DApp reentrancy losses and >40% coverage gains from external lock registries. ([source](http://arxiv.org/abs/2605.25207v1))

### `DEFI-014` — decentralized_authority_design
- **DON'T:** Do not misattribute flash-loan governance exploits to flash loans themselves or rely on any DeFi control mechanism where authority can be rented for a single instant.
- **WHEN (Context/Regime):** When auditing or designing on-chain governance and control primitives in DeFi protocols.
- **WHY IT BREAKS:** Blaming flash loans obscures the architectural flaw—rentable instantaneous authority—and fails to enforce proposal-time snapshots or multi-block execution delays, leaving control vulnerable whenever temporary liquidity can be borrowed for one transaction.
- **PROOF:** Foundry breakdown "Flash-Loan Governance Takeover — Stealing $182M in ONE Transaction" concludes: "The root cause was never the flash loan, it was counting votes by a balance you can hold for a single instant... if control can be rented by the second, it was never really control." ([source](https://www.youtube.com/watch?v=BS1twmo7BKk))

### `DEFI-015` — decentralized_mechanism_design
- **DON'T:** Do not run resource-allocation mechanisms that depend on early or sequential private information disclosure on a centralized mechanism designer when designer trust cannot be assumed.
- **WHEN (Context/Regime):** Allocating resources by eliciting private agent information in mechanisms whose outcomes are not immune to early information disclosure and where participants cannot unconditionally trust the operator.
- **WHY IT BREAKS:** Sequential or early-sensitive information disclosure creates an asymmetry that an untrusted centralized designer can exploit or manipulate, while making post-hoc auditing hard or impossible compared to decentralized blockchain execution.
- **PROOF:** arXiv:2005.02390v2 ("Mechanism Design and Blockchains") shows that mechanisms sensitive to early/sequential information disclosure require trust in the mechanism designer, are hard or impossible to audit centrally, and are vulnerable to manipulation without decentralized blockchain implementation. ([source](http://arxiv.org/abs/2005.02390v2))

### `DEFI-016` — decentralized_randomness_auditing
- **DON'T:** Do not rely on a centralized mechanism designer to execute randomness in mechanisms that randomize for fairness and efficiency when participants cannot trust the designer.
- **WHEN (Context/Regime):** Deploying economic or resource-allocation mechanisms that rely on randomization to guarantee fairness or efficiency in untrusted environments.
- **WHY IT BREAKS:** Centralized randomness cannot be credibly audited by participants; an untrusted mechanism designer can bias or manipulate random draws without detection, breaking fairness and efficiency guarantees.
- **PROOF:** arXiv:2005.02390v2 ("Mechanism Design and Blockchains") identifies randomization for fairness and efficiency as a core mechanism property requiring designer trust, arguing that centralized randomized mechanisms are easily manipulated and practically impossible to audit compared to blockchain-based decentralized implementations. ([source](http://arxiv.org/abs/2005.02390v2))

### `DEFI-017` — erc20_abi_compatibility
- **DON'T:** NEVER call ERC-20 transfer, transferFrom, or approve through a standard IERC20 interface expecting a bool return value without handling empty return data.
- **WHEN (Context/Regime):** When interacting in Solidity with arbitrary or legacy ERC-20 tokens—including tokens that return a bool on some methods but omit it on others.
- **WHY IT BREAKS:** Tokens such as USDT, BNB, and OMG omit the bool return value on some or all ERC-20 methods; Solidity's ABI decoder reverts when trying to decode a 32-byte bool from a zero-length return buffer, causing every withdrawal or transfer call for that token to fail and permanently trapping funds.
- **PROOF:** BNB returns a bool for some ERC-20 methods while omitting it on others, which caused BNB tokens to become permanently stuck in Uniswap v1 (reproduced by MissingReturns.sol in d-xo/weird-erc20). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-018` — erc20_allowance_semantics
- **DON'T:** NEVER call transferFrom(address(this), dst, amt) (or transferFrom(src, dst, amt) where src == msg.sender) assuming it behaves identically to transfer(dst, amt) without requiring or preserving allowance.
- **WHEN (Context/Regime):** Executing transferFrom where the sender address equals msg.sender across heterogeneous ERC-20 implementations.
- **WHY IT BREAKS:** Implementations like OpenZeppelin and Uniswap-v2 still attempt to decrease the caller's allowance from src even when src == msg.sender, causing calls without prior self-approval to revert unlike DSToken where transferFrom degrades to transfer semantics.
- **PROOF:** DSToken skips allowance decrement on self-transferFrom (ERC20.sol), whereas OpenZeppelin and Uniswap-v2 always decrement allowance (TransferFromSelf.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-019` — erc20_approvals
- **DON'T:** NEVER call approve(spender, M) with M > 0 when an existing non-zero allowance N > 0 may already be set on approval-race-protected tokens.
- **WHEN (Context/Regime):** Updating ERC-20 allowances for tokens with approval-race protection (such as USDT or KNC) from an existing allowance N > 0 to a new amount M > 0.
- **WHY IT BREAKS:** Tokens implementing approval-race protection explicitly revert any approve(spender, M) call where M > 0 and current allowance N > 0, breaking callers that attempt to overwrite an active allowance directly without resetting to 0 first.
- **PROOF:** USDT and KNC reject non-zero-to-non-zero approvals, causing real-world failures documented in Uniswap/uniswap-v2-periphery PR #26 and Approval.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-020` — erc20_approvals
- **DON'T:** NEVER call approve(address(0), amt) unconditionally in generic ERC-20 integration code without special-casing the zero address.
- **WHEN (Context/Regime):** Passing a dynamic spender address (which may equal address(0)) into IERC20.approve(spender, amt) across arbitrary ERC-20 tokens such as OpenZeppelin ERC-20s.
- **WHY IT BREAKS:** Tokens following OpenZeppelin's zero-address guard revert whenever spender is address(0), causing any caller that treats approve(address(0), amt) as harmless to fail with a transaction revert.
- **PROOF:** OpenZeppelin ERC-20 implementations revert on approve(address(0), amt); documented in ApprovalToZeroAddress.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-021` — erc20_approvals
- **DON'T:** NEVER assume approve(spender, 0) is a universally safe no-op or allowance-reset operation across all ERC-20 tokens.
- **WHEN (Context/Regime):** Clearing or resetting allowances with approve(spender, 0) across arbitrary ERC-20 tokens including BNB.
- **WHY IT BREAKS:** Tokens like BNB explicitly revert on zero-value approvals, so calling approve(spender, 0) to clear an allowance or perform a zero-value approval aborts the transaction.
- **PROOF:** BNB reverts when approve(address, 0) is called with a zero value amount; documented in ApprovalWithZeroValue.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-022` — erc20_approvals
- **DON'T:** NEVER hardcode either a direct approve(spender, M) overwrite or an unconditional approve(spender, 0) reset as a one-size-fits-all approval flow for arbitrary ERC-20s.
- **WHEN (Context/Regime):** Writing universal token-approval helpers intended to support arbitrary ERC-20 tokens (e.g., both USDT/KNC and BNB).
- **WHY IT BREAKS:** A direct non-zero overwrite reverts on USDT/KNC when existing allowance > 0, while an unconditional approve(spender, 0) reset reverts on BNB, so any static strategy without conditional allowance handling breaks on one of the two token classes.
- **PROOF:** USDT/KNC revert on approve(spender, M) when current allowance N > 0 (Approval.sol, uniswap-v2-periphery PR #26), whereas BNB reverts on approve(spender, 0) (ApprovalWithZeroValue.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-023` — erc20_blocklists
- **DON'T:** NEVER assume ERC-20 balances held by a smart contract remain permanently transferable or immune to third-party freeze.
- **WHEN (Context/Regime):** Custodying or pooling blocklistable ERC-20 tokens (such as USDC or USDT) inside a shared smart contract address.
- **WHY IT BREAKS:** Token admins (malicious, compromised, or acting under regulatory/extortion pressure) can add the contract address to the blocklist, forbidding all transfers to and from the contract and permanently trapping all funds held there.
- **PROOF:** USDC and USDT enforce contract-level admin-controlled address blocklists; demonstrated in BlockList.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-024` — erc20_blocklists
- **DON'T:** NEVER assume a compliant smart contract is safe from blocklisting just because the protocol itself avoids sanctioned activity.
- **WHEN (Context/Regime):** Operating permissionless pools (e.g., Uniswap LPs) or multi-user contracts holding blocklistable tokens like USDC or USDT.
- **WHY IT BREAKS:** Regulatory action targeting a single participant (e.g., one Uniswap LP) or an extortion attempt against users can prompt the token owner to blocklist the entire pool contract address, freezing every honest user's funds simultaneously.
- **PROOF:** d-xo/weird-erc20 notes USDC/USDT blocklisting can be triggered by regulatory action against a single user (such as a Uniswap LP) or extortion against contract users (BlockList.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-025` — erc20_decimals_arithmetic
- **DON'T:** DO NOT assume ERC-20 tokens have at most 18 decimals or perform unguarded 10**decimals / 18-decimal normalization arithmetic.
- **WHEN (Context/Regime):** Integrating arbitrary ERC-20 tokens and scaling balances, prices, or rates using token decimals().
- **WHY IT BREAKS:** Tokens with more than 18 decimals (e.g., 24 decimals) exceed expected scaling ranges and trigger unexpected arithmetic overflows and reverts, causing contract liveness failures.
- **PROOF:** YAM-V2 uses 24 decimals (illustrated in weird-erc20's HighDecimals.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-026` — erc20_decimals_precision
- **DON'T:** NEVER assume ERC-20 tokens use 18 decimals or perform unscaled integer division without accounting for low decimals().
- **WHEN (Context/Regime):** Computing ratios, exchange rates, fees, or share amounts in integer arithmetic with low-decimal ERC-20 tokens (e.g., USDC at 6 decimals or Gemini USD at 2 decimals).
- **WHY IT BREAKS:** Low decimal granularity leaves tiny integer representations per unit of value, causing Solidity integer division and rounding truncation to produce much larger than expected precision loss.
- **PROOF:** USDC uses 6 decimals and Gemini USD (0x056Fd409E1d7A124BD7017459dFEa2F387b6d5Cd) uses only 2 decimals; documented in LowDecimals.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-027` — erc20_fee_on_transfer
- **DON'T:** NEVER credit a depositor or update pool invariants using the nominal amount argument passed to transferFrom or transfer without measuring actual pre- and post-transfer balanceOf deltas.
- **WHEN (Context/Regime):** When accounting for incoming ERC-20 transfers in AMMs, vaults, or escrow contracts—even when integrating tokens that currently charge zero transfer fees.
- **WHY IT BREAKS:** Fee-on-transfer tokens (e.g., STA, PAXG) deduct a fee during transfer so the recipient receives less than the requested amount, and major tokens like USDT and USDC can activate transfer fees in the future; trusting the nominal amount inflates internal balance accounting relative to real holdings and lets attackers drain pool reserves.
- **PROOF:** The STA token's transfer fee was exploited to drain $500k from multiple Balancer pools (modeled by TransferFee.sol in d-xo/weird-erc20), while USDT and USDC retain the ability to enable fees in the future. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-028` — erc20_flash_mint
- **DON'T:** NEVER assume ERC20.totalSupply() has a realistic upper bound below type(uint256).max during a single transaction.
- **WHEN (Context/Regime):** Reading totalSupply() or performing supply-dependent calculations inside a transaction that can interact with flash-mintable tokens like DAI.
- **WHY IT BREAKS:** A flash-mintable token allows anyone to mint up to type(uint256).max tokens for the duration of a single transaction as long as they are returned by transaction end, temporarily inflating totalSupply() to type(uint256).max.
- **PROOF:** DAI supports MakerDAO's flash-mint module, allowing flash mints up to max uint256 within one transaction. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-029` — erc20_flash_mint
- **DON'T:** NEVER assume tokens lent or present mid-transaction existed in circulating supply before the start of the transaction.
- **WHEN (Context/Regime):** Designing protocols whose security or liquidity assumptions rely on flash loans being bounded by pre-existing token supply.
- **WHY IT BREAKS:** Unlike standard flash loans, flash minting creates tokens out of thin air for the transaction's duration and only requires repayment by the end of the transaction, bypassing any cap imposed by pre-transaction circulating supply.
- **PROOF:** MakerDAO's DAI flash-mint module mints new tokens on demand for one transaction without requiring pre-existing tokens. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-030` — erc20_max_approval_capping
- **DON'T:** DO NOT assume calling approve(spender, type(uint256).max) stores type(uint256).max in the token's allowances mapping.
- **WHEN (Context/Regime):** Granting max uint256 approval and subsequently asserting allowance(owner, spender) == type(uint256).max.
- **WHY IT BREAKS:** Special-case logic converts uint256(-1) to type(uint96).max, so systems expecting the stored allowance to equal the uint256(-1) input fail allowance checks or invariant comparisons.
- **PROOF:** UNI and COMP special-case uint256(-1) in approve() to write type(uint96).max into the allowances mapping (Uint96.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-031` — erc20_max_uint_partial_transfer
- **DON'T:** NEVER credit a user in contract storage with the caller-supplied amount argument passed to transferFrom without measuring the actual balance received.
- **WHEN (Context/Regime):** Depositing into vault-type contracts where a user can pass amount == type(uint256).max to a token transfer function.
- **WHY IT BREAKS:** The token transfers only the user's balance while returning without revert, causing contracts that credit the nominal amount argument in storage to mint or credit up to type(uint256).max for a small balance.
- **PROOF:** cUSDCv3 special-cases amount == type(uint256).max in transfer functions to transfer only the sender's actual balance rather than type(uint256).max. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-032` — erc20_metadata_abi
- **DON'T:** DO NOT decode ERC-20 name() or symbol() metadata strictly as ABI string types.
- **WHEN (Context/Regime):** Reading ERC-20 name() or symbol() metadata on-chain or off-chain via standard ERC-20 string ABI interfaces.
- **WHY IT BREAKS:** Tokens encoding name or symbol as fixed-width bytes32 instead of dynamic string violate the ERC-20 string ABI expectation and cause ABI decoding failures when consumed as strings.
- **PROOF:** MakerDAO's MKR token (0x9f8f72aa9304c8b593d555f12ef6589cc3a579a2) returns bytes32 for name and symbol (Bytes32Metadata.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-033` — erc20_multi_address_proxies
- **DON'T:** NEVER guard pool reserves in rescueFunds or asset-exclusion logic with a single-address mapping check like require(!isPoolToken[token]).
- **WHEN (Context/Regime):** Exposing a token-recovery function (e.g., rescueFunds) or asset-gating check on contracts holding proxied ERC-20 tokens that expose multiple contract addresses.
- **WHY IT BREAKS:** A proxied token with multiple addresses shares the same underlying balances across aliases, so checking !isPoolToken[token] only blocks the registered address and allows an owner or caller to pass an unregistered alias address of the pool token and drain the entire pool.
- **PROOF:** Proxied.sol shows an owner calling rescueFunds with a secondary proxy address of a pool token to bypass require(!isPoolToken[token]) and steal all pool funds. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-034` — erc20_pausable
- **DON'T:** NEVER rely on ERC-20 transfers being unconditionally available without admin-halt risk in settlement or withdrawal paths.
- **WHEN (Context/Regime):** Integrating pausable ERC-20 tokens (such as BNB or ZIL) into smart contracts that require guaranteed transfer liveness.
- **WHY IT BREAKS:** A malicious or compromised token admin can invoke the contract's pause switch at any time, halting all token transfers and locking or disrupting downstream contract operations.
- **PROOF:** BNB and ZIL include admin-controlled pause functionality; documented in Pausable.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-035` — erc20_permit_interface
- **DON'T:** DO NOT assume any ERC-20 token exposing permit() implements the EIP-2612 signature and parameter layout.
- **WHEN (Context/Regime):** Calling permit() directly on arbitrary ERC-20 tokens using EIP-2612 parameters (owner, spender, value, deadline, v, r, s).
- **WHY IT BREAKS:** Tokens with DAI-style permit signatures use incompatible function signatures and semantics, causing EIP-2612 permit calls to fail or execute unintended behavior unless routed through an adapter like Permit2.
- **PROOF:** DAI, RAI, GLM, STAKE, CHAI, HAKKA, USDFL, and HNY implement a non-EIP-2612 DAI-like permit() function (DaiPermit.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-036` — erc20_phantom_permit_fallback
- **DON'T:** NEVER rely on token.permit() reverting when a token does not support permit() before executing subsequent approval-dependent logic.
- **WHEN (Context/Regime):** Calling permit() on an untrusted or arbitrary ERC-20 address that may have a permissive fallback function and no native permit implementation.
- **WHY IT BREAKS:** If the token does not revert on an unrecognized permit() selector, the call completes as a silent no-op and execution continues to subsequent contract logic without the expected signature verification or state change.
- **PROOF:** Tokens lacking permit() can accept the call without reverting (phantom function / no-op), allowing later lines of code to execute unexpectedly. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-037` — erc20_rebasing_and_external_balance_changes
- **DON'T:** NEVER rely on cached internal token reserve variables without atomic synchronization when holding rebasing, airdrop-accruing, or externally mintable/burnable ERC-20 tokens.
- **WHEN (Context/Regime):** When building smart contract systems like Uniswap V2 or Balancer pools that store token balances in contract storage rather than reading balanceOf directly on every calculation.
- **WHY IT BREAKS:** Tokens such as Ampleforth (rebasing), Compound-style governance airdrop tokens, and mintable/burnable tokens change a contract's underlying balance outside of transfer/transferFrom calls, causing cached reserves to go stale and misprice trades or misallocate liquidity unless atomically updated.
- **PROOF:** Ampleforth rebases modify pool token balances externally, requiring supported Uniswap and Balancer pools to be special-cased so their cached balances are atomically updated during the rebase procedure. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-038` — erc20_reentrancy
- **DON'T:** NEVER update protocol accounting state after calling ERC-20 transfer or transferFrom, nor assume token transfers cannot trigger reentrant callbacks.
- **WHEN (Context/Regime):** When writing Solidity smart contracts (such as AMM pools or lending protocols) that accept arbitrary ERC-20-compatible tokens including ERC-777 tokens.
- **WHY IT BREAKS:** Tokens implementing transfer hooks (such as ERC-777) invoke external callbacks on the sender or recipient during transfer execution, allowing an attacker to reenter the calling contract before state variables or balances are finalized and repeatedly borrow, swap, or withdraw against stale state.
- **PROOF:** Reentrant ERC-777 token transfers (demonstrated by Reentrant.sol in d-xo/weird-erc20) were exploited in the wild to drain both the imBTC Uniswap pool and lendf.me. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-039` — erc20_return_value_handling
- **DON'T:** NEVER invoke ERC-20 transfer, transferFrom, or approve without wrapping the call to check the boolean return value (e.g., via require or SafeERC20).
- **WHEN (Context/Regime):** Calling ERC-20 transfer, transferFrom, or approve in Solidity contracts that assume failed calls revert.
- **WHY IT BREAKS:** Tokens that return false rather than reverting leave execution continuing silently after a failed transfer, allowing callers that ignore the return bool to proceed as if balances moved.
- **PROOF:** ZRX (0xe41d2489571d322189246dafa5ebde1f4699f498) and EURS (0xdb25f211ab05b1c97d595516f45794528a807ad8) return false on failure instead of reverting (NoRevert.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-040` — erc20_return_values
- **DON'T:** DO NOT assume a Uniswap-V2-style safeTransfer wrapper makes a contract universally compatible with every deployed ERC-20 token's return-value behavior.
- **WHEN (Context/Regime):** When designing permissionless smart contracts that rely on safe-transfer return-value checks (requiring empty return data or decoded true) to support pathological real-world ERC-20 tokens.
- **WHY IT BREAKS:** Some pathological tokens declare a bool return type in their ABI and successfully execute the token transfer while explicitly returning false; any safe-transfer wrapper that reverts when a decoded bool equals false will reject valid transfers, making universal return-value handling impossible.
- **PROOF:** Tether Gold (0x4922a015c4407f87432b179bb209e125432e4a2a) declares a bool return value and returns false even when transfers succeed (modeled by ReturnsFalse.sol in d-xo/weird-erc20). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-041` — erc20_transfers
- **DON'T:** NEVER invoke transfer(to, 0) or transferFrom(from, to, 0) without guarding for amount > 0 when supporting arbitrary ERC-20 tokens.
- **WHEN (Context/Regime):** Executing fee transfers, reward distributions, or settlement sweeps where the computed token amount can evaluate to 0 on tokens like LEND.
- **WHY IT BREAKS:** Tokens such as LEND revert when transfer or transferFrom is called with amount == 0, turning what the caller expects to be a zero-value no-op into a full transaction revert.
- **PROOF:** LEND reverts on zero-value token transfers; documented in RevertZero.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-042` — erc20_uint96_bounds
- **DON'T:** DO NOT pass amounts larger than type(uint96).max to ERC-20 approve() or transfer() on arbitrary tokens.
- **WHEN (Context/Regime):** Approving or transferring large uint256 values (between 2^96 and 2^256 - 2) on governance/compound-style ERC-20 tokens.
- **WHY IT BREAKS:** Tokens storing balances or allowances in uint96 revert whenever an approve or transfer amount exceeds type(uint96).max, causing unexpected transaction failures.
- **PROOF:** UNI and COMP revert if the value passed to approve or transfer exceeds uint96 (Uint96.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-043` — erc20_upgradability
- **DON'T:** NEVER assume an ERC-20 token's implementation logic or transfer semantics are immutable once integrated.
- **WHEN (Context/Regime):** Integrating upgradable ERC-20 tokens (such as USDC or USDT) into smart contracts that depend on fixed token invariants.
- **WHY IT BREAKS:** Token owners can push arbitrary logic upgrades at any point in time, altering token semantics and silently breaking downstream contracts that depend on past behavior.
- **PROOF:** USDC and USDT are upgradable ERC-20 tokens whose owners can modify token logic at any time; documented in Upgradable.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-044` — erc20_upgradability
- **DON'T:** DO NOT integrate upgradable ERC-20 tokens into protocol adapters without upgrade-detection logic that freezes interactions upon an upgrade.
- **WHEN (Context/Regime):** Building DeFi adapters, vaults, or join contracts that hold or process upgradable ERC-20 tokens (e.g., USDC, USDT, TUSD).
- **WHY IT BREAKS:** Without automated upgrade detection and circuit-breaker freezing, the protocol continues executing against modified token rules immediately after an owner upgrade, exposing protocol accounting or funds to semantic mismatches.
- **PROOF:** MakerDAO's TUSD adapter in dss-deploy/src/join.sol#L321 implements upgrade-detection freeze logic, and Upgradable.sol demonstrates the risk. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-045` — erc20_zero_address_transfers
- **DON'T:** NEVER burn ERC-20 tokens by calling transfer(address(0), amount) or transferFrom(src, address(0), amount).
- **WHEN (Context/Regime):** Attempting to permanently remove tokens from circulation by sending them to the zero address.
- **WHY IT BREAKS:** Standard-derived tokens such as OpenZeppelin ERC-20 reject address(0) as a recipient and revert, breaking protocols that rely on zero-address transfers for token burning.
- **PROOF:** OpenZeppelin ERC-20 implementations explicitly revert on transfers to address(0) (RevertToZero.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-046` — erc_callback_reentrancy
- **DON'T:** NEVER assume rule-based reentrancy detectors cover reentrancy triggered via ERC token hooks or custom user-defined interfaces.
- **WHEN (Context/Regime):** When protocols accept arbitrary ERC token transfers or invoke user-defined external interfaces.
- **WHY IT BREAKS:** Rule-based scanners check narrow Ether-transfer idioms and miss 88%+ of real victim contracts exploited through token callbacks and custom interfaces.
- **PROOF:** BlockWatchdog bytecode scan of 421,889 Ethereum contracts (arXiv:2403.19112v1), uncovering 159 victim contracts (~908.6M USD stolen) where existing tools flagged only 18. ([source](http://arxiv.org/abs/2403.19112v1))

### `DEFI-047` — ether_accounting
- **DON'T:** NEVER assume a contract's Ether balance (`this.balance`) can only increase through its `payable` functions or rely on exact balance-equality invariants.
- **WHEN (Context/Regime):** When contract logic, accounting, or migration checks depend on `this.balance` matching tracked deposits or assume Ether reception can be blocked.
- **WHY IT BREAKS:** There is no EVM mechanism to block Ether reception: an attacker can fund a helper contract and call `suicide(target)` / `selfdestruct(target)`, forcibly transferring Ether to `target` without triggering its fallback or executing any code.
- **PROOF:** MyAdvancedToken in coin.sol#L145 (forced_ether_reception): forced Ether sent via `suicide(target)` breaks balance assumptions and prevents the owner from migrating the contract. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/forced_ether_reception/README.md))

### `DEFI-048` — evm_compiler_miscompilation
- **DON'T:** Do not rely solely on crash/robustness fuzzing or cross-configuration differential oracles to validate EVM smart-contract compilers (solc, solx, vyper) against miscompilations.
- **WHEN (Context/Regime):** Testing or auditing EVM smart-contract compilers on contracts that manage high-value unpatchable assets and exercise storage, data locations, control flow, contract calls, or inline assembly.
- **WHY IT BREAKS:** Miscompilations succeed compilation without crashing while altering bytecode semantics relative to source semantics, and differential oracles fail when compiler configurations cannot be cleanly matched or analyzers lack compiler-specific support.
- **PROOF:** In "Soliduzz: Finding Miscompilations in Smart-Contract Compilers with Assertion-Driven Equivalence Oracles", compiling self-checking product programs that lift equivalent expressions across EVM storage, data locations, control flow, contract interactions, and inline assembly exposed 24 compiler bugs across solc, solx, and vyper (6 silent miscompilations, 17 ICEs, 1 hang) plus 5 analysis-tool bugs. ([source](http://arxiv.org/abs/2610.18165v1))

### `DEFI-049` — evm_gas_optimization
- **DON'T:** Do NOT assume the Solidity compiler automatically constant-folds or optimizes out trivial constant arithmetic expressions in emitted EVM bytecode.
- **WHEN (Context/Regime):** Auditing or gas-optimizing Solidity contracts containing constant expressions such as exponentiation with a zero exponent.
- **WHY IT BREAKS:** Solc leaves unoptimized low-level opcodes in the compiled EVM bytecode instead of folding constants at compile time, directly increasing execution gas costs paid by users since gas scales with opcode count and type.
- **PROOF:** Ryan Stortz's EVM-to-IR bytecode lifter (presented in Trail of Bits "Anatomy of an Unsafe Smart Contract Programming Language") revealing compiled EVM bytecode executing exponentiation of two constants where the exponent is zero. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-050` — external_calls
- **DON'T:** NEVER call `address.send()` without checking its boolean return value (use `address.transfer()` or validate the return value explicitly).
- **WHEN (Context/Regime):** When sending Ether to external user or contract addresses using Solidity's low-level `address.send()`.
- **WHY IT BREAKS:** Unlike `transfer()`, `address.send()` does not throw an exception on failure (such as a recipient fallback intentionally running out of gas) and instead silently returns `false`, causing the calling contract to proceed as if the Ether transfer succeeded.
- **PROOF:** King of the Ether (`KingOfTheEtherThrone.sol#L100,L107,L120,L161`): unchecked `address.send()` calls silently failed when recipient contracts ran out of gas, causing permanent loss of refunds for users (unchecked_external_call). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/unchecked_external_call/README.md))

### `DEFI-051` — flash_swap_callbacks
- **DON'T:** NEVER execute repayments or spend contract balances inside a flash-swap callback (`pancakeCall`) without verifying both `msg.sender` and the swap initiator.
- **WHEN (Context/Regime):** Whenever a contract implements `pancakeCall` or equivalent AMM flash-swap hooks while holding idle token balances.
- **WHY IT BREAKS:** Any external actor can initiate a flash swap targeting the contract, causing the unguarded callback to spend its idle balances to settle the swap.
- **PROOF:** QubitLiquidation exploit (2026-12-29), losing ~2.6K USD via unauthenticated `pancakeCall` repayment. ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-052` — fraud_and_custody
- **DON'T:** DO NOT send irreversible cryptocurrency prepayments (such as Bitcoin or Monero) to counterparties whose real identity and physical location are unknown when fulfillment is delayed.
- **WHEN (Context/Regime):** When orders settle asynchronously after upfront cryptocurrency payment to pseudonymous or unlocated sellers.
- **WHY IT BREAKS:** Crypto payments lack chargeback or reversal mechanisms, and delayed shipping creates a time lag before buyers realize orders have stopped fulfilling; a scammer collects payments across many unshipped orders and vanishes with zero technical or legal recovery path.
- **PROOF:** Exit scam / rug pull prepayment failure mode documented in Exit scam (Wikipedia) for Bitcoin and Monero darknet/unregulated transactions. ([source](https://en.wikipedia.org/wiki/Exit_scam))

### `DEFI-053` — gas_and_dos
- **DON'T:** NEVER synchronously push an Ether refund to the previous leader/frontrunner inside a function that advances auction or game state (use pull-over-push instead).
- **WHEN (Context/Regime):** When an auction or competitive contract must reimburse an outbid leader before recording a new bidder.
- **WHY IT BREAKS:** A malicious contract can become the frontrunner and intentionally fail/revert whenever Ether is pushed to it, causing every higher bid's refund attempt to revert and permanently stalling the auction with the attacker as the de facto winner.
- **PROOF:** Insecure auction contract in auction.sol#L4 (denial_of_service): failing the refund call to the current frontrunner blocks all subsequent bids and locks them in as winner. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/denial_of_service/README.md))

### `DEFI-054` — gas_and_dos
- **DON'T:** NEVER execute bulk Ether `transfer` or external contract calls to multiple users inside a single `for` loop.
- **WHEN (Context/Regime):** When distributing payouts, refunds, or state updates across an array of external addresses in one transaction.
- **WHY IT BREAKS:** If a single `transfer` or external call to any recipient mid-loop reverts, the entire transaction reverts and all other users in the array are blocked from receiving their funds.
- **PROOF:** Bulk refund vulnerability in list_dos.sol#L3 and the Governmental 1100 ETH jackpot payout lockup (denial_of_service). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/denial_of_service/README.md))

### `DEFI-055` — gas_and_dos
- **DON'T:** DO NOT iterate over an unbounded, user-growable array in a single `for` loop without multi-block checkpointing (e.g., storing the iterator and breaking via a `while` loop below a gas threshold).
- **WHEN (Context/Regime):** When external users can append elements to a dynamically sized storage array that a contract function must iterate through.
- **WHY IT BREAKS:** An attacker can spam transactions to bloat the array until iterating over it exceeds the transaction/block gas limit, causing every execution of the loop to run out of gas and revert permanently.
- **PROOF:** Bulk refund DoS in list_dos.sol#L3 where spamming array entries causes the loop to run out of gas and revert (denial_of_service). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/denial_of_service/README.md))

### `DEFI-056` — governance_timelock_controls
- **DON'T:** Do not allow a governance proposal to be proposed, voted on, and executed within the same block (never omit at least a one-block delay before `execute`).
- **WHEN (Context/Regime):** When designing the `propose`, `vote`, and `execute` state transitions of a smart-contract treasury governance module.
- **WHY IT BREAKS:** Because a flash loan must be borrowed and repaid inside a single atomic transaction (and therefore within a single block), allowing `execute` in the creation block lets an attacker's callback chain `propose -> vote -> execute -> repay` atomically before the borrowed tokens must be returned.
- **PROOF:** Foundry breakdown "Flash-Loan Governance Takeover — Stealing $182M in ONE Transaction" proves that recording the proposal creation block and rejecting `execute` unless at least one block has elapsed completely defeats the identical `pwn()` flash-loan attack against the 100 ETH treasury. ([source](https://www.youtube.com/watch?v=BS1twmo7BKk))

### `DEFI-057` — honeypots
- **DON'T:** DO NOT assume an `onlyOwner` modifier protects funds you can claim after calling a public takeover function like `Stake()` without verifying both reference the exact same `owner` storage variable.
- **WHEN (Context/Regime):** When interacting with or auditing King-of-the-Hill contracts on mainnet that appear to offer an easy `Stake()` ownership claim followed by `withdraw()`.
- **WHY IT BREAKS:** Honeypot contracts exploit Solidity scope/storage tricks so that `Stake()` mutates a different variable than the `owner` variable qualifying the `onlyOwner` modifier on `withdraw()`, permanently locking the victim's deposited ETH.
- **PROOF:** Mainnet King of the Hill (KOTH/) honeypot contracts trap ~0.1 ETH across ~5 transactions on average because `Stake()` reassigns a different variable than the `owner` checked by `onlyOwner` on `withdraw()`. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/honeypots/README.md))

### `DEFI-058` — integer_arithmetic
- **DON'T:** NEVER perform unchecked `add` or `sub` integer arithmetic on token balances or counters in Solidity without SafeMath or explicit overflow/underflow validation.
- **WHEN (Context/Regime):** When modifying balances or integer state variables in Solidity/EVM contexts where arithmetic is not checked by default.
- **WHY IT BREAKS:** Unchecked EVM integer addition and subtraction wrap silently modulo 2^256 instead of reverting, allowing a subtraction larger than the current balance (e.g., 5 - 6) to underflow into ~2^256 tokens.
- **PROOF:** interger_overflow_1.sol and ERC-20 underflow attack where a user with 5 tokens spends 6 and wraps around to ~2^256 tokens (integer_overflow). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/integer_overflow/README.md))

### `DEFI-059` — integer_arithmetic
- **DON'T:** NEVER allow an unsafe `pop` or unchecked length decrement on a Solidity dynamic storage array.
- **WHEN (Context/Regime):** When shrinking or popping elements from a dynamic storage array without guarding against length == 0.
- **WHY IT BREAKS:** Decrementing the length of an empty dynamic array underflows its length to `2^256 - 1`, granting write access across the contract's entire storage layout so an attacker can corrupt other state variables.
- **PROOF:** 2017 Underhanded Solidity Coding Contest submission by `doughoyte` exploiting an unsafe dynamic array `pop` underflow to overwrite arbitrary contract storage variables (integer_overflow). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/integer_overflow/README.md))

### `DEFI-060` — mempool_frontrunning
- **DON'T:** NEVER change an existing non-zero ERC-20 allowance directly via `approve(spender, newAmount)` without resetting the allowance to `0` first.
- **WHEN (Context/Regime):** When a token holder attempts to reduce or modify a previously granted non-zero ERC-20 `approve` allowance.
- **WHY IT BREAKS:** Because pending transactions are visible in the mempool before block inclusion, the spender can frontrun the second `approve` with `transferFrom` for the old allowance (`100`) and then execute a second `transferFrom` for the new allowance (`50`), draining `150` tokens.
- **PROOF:** ERC-20 `approve`/`transferFrom` race condition: when Alice lowers Bob's allowance from 100 to 50, Bob frontruns with `transferFrom(100)` before `approve(50)` mines and then calls `transferFrom(50)` to spend 150 tokens total (race_condition). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/race_condition/README.md))

### `DEFI-061` — mempool_frontrunning
- **DON'T:** NEVER assume state parameters (such as token prices) observed when submitting a transaction will remain valid when the transaction is mined.
- **WHEN (Context/Regime):** When calling state-dependent contract functions (like `buy`) while another party can submit competing transactions (like `changePrice`) before block inclusion.
- **WHY IT BREAKS:** There is an execution gap between transaction creation and blockchain acceptance during which an adversary can inspect the pending transaction and submit a higher-priority transaction that alters the contract state before the victim's transaction executes.
- **PROOF:** RaceCondition.sol (`RaceCondition(100, token)`): Alice submits `buy(150)`, and Bob observes it and frontruns with `changePrice(300)` so Alice pays 300 tokens (race_condition). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/race_condition/README.md))

### `DEFI-062` — mev_and_front_running
- **DON'T:** DO NOT route or expose large pending block orders through unmonitored order management systems or intermediaries prior to execution.
- **WHEN (Context/Regime):** When a pending transaction is large enough to move the underlying asset's price and advance nonpublic knowledge of the order leaks before execution.
- **WHY IT BREAKS:** Informed front-runners buy ahead of pending buy orders (or sell ahead of sell orders); in large schemes their front-running volume approaches or exceeds the victim's own order, consuming liquidity and pushing the market price away from the victim's target price before its first order is even placed.
- **PROOF:** Block-order tailgating/front-running mechanics in Front running (Wikipedia), where leaked order flow enables third parties to place pre-emptive orders matching or exceeding the victim's size. ([source](https://en.wikipedia.org/wiki/Front_running))

### `DEFI-063` — mev_and_front_running
- **DON'T:** NEVER trade ahead of nonpublic customer or institutional order flow by disguising execution through undisclosed accounts of relatives, confederates, or third-party brokers.
- **WHEN (Context/Regime):** When insiders or employees with access to an order management system observe consistent price moves following large client trades and feed advance order data to external accounts.
- **WHY IT BREAKS:** Profiting from nonpublic order information at the expense of customers or public markets constitutes illegal market manipulation; repeated pre-trade fills ahead of large institutional flow create detectable execution correlations across external brokers that trigger regulatory enforcement.
- **PROOF:** 2003 US mutual fund late-trading and front-running scandal triggered by NY Attorney General Eliot Spitzer's complaint against Bank of America and an SEC investigation implicating Edward D. Jones & Co., Goldman Sachs, Morgan Stanley, and Strong Mutual Funds. ([source](https://en.wikipedia.org/wiki/Front_running))

### `DEFI-064` — native_currency_erc20_aliasing
- **DON'T:** NEVER treat native currency handling (msg.value) and ERC-20 transfer accounting as independent assets on chains where the native currency has an ERC-20 representation.
- **WHEN (Context/Regime):** Deploying protocols that interact with both native chain currency and ERC-20 tokens on networks with native-currency ERC-20 wrappers/precompiles.
- **WHY IT BREAKS:** Because the ERC-20 contract directly manipulates the same underlying native currency balance, protocols accounting for native ETH/CELO/POL separately from the ERC-20 token suffer double-spending and pool-draining exploits.
- **PROOF:** Celo CELO (0x471EcE3750Da237f93B8E339c536989b8978a438), Polygon POL (0x0000000000000000000000000000000000001010), and zkSync Era ETH (0x000000000000000000000000000000000000800A); caused a critical native-pool draining vulnerability in Uniswap V4 on CELO. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-065` — on_chain_governance_security
- **DON'T:** Do not compute on-chain governance voting power using a voter's instantaneous ("now") token balance.
- **WHEN (Context/Regime):** When implementing token-weighted voting in a smart-contract governance system exposed to uncollateralized flash loans.
- **WHY IT BREAKS:** A flash loan lets an attacker borrow an arbitrary majority of tokens for zero collateral within a single transaction; reading current token balances at vote time allows rented one-transaction liquidity to push the vote tally over the majority threshold and authorize a treasury drain.
- **PROOF:** Foundry breakdown "Flash-Loan Governance Takeover — Stealing $182M in ONE Transaction" cites the April 2022 Beanstalk Farms ~$182M exploit and demonstrates in Foundry that counting instantaneous balances lets an attacker borrow a 600,000-token pool, pass a malicious proposal, drain the 100 ETH treasury, and repay with zero starting capital. ([source](https://www.youtube.com/watch?v=BS1twmo7BKk))

### `DEFI-066` — on_chain_randomness
- **DON'T:** NEVER use block hashes or block timestamps as a source of on-chain randomness in Solidity smart contracts.
- **WHEN (Context/Regime):** When building lotteries, games, or any smart contract requiring unpredictable random number generation.
- **WHY IT BREAKS:** A malicious miner can modify block headers, introduce additional transactions, and choose not to publish unfavorable blocks to manipulate the resulting block hashes and timestamps.
- **PROOF:** Trail of Bits Not-So-Smart-Contracts bad_randomness lottery example: a miner who bets on whether the current block hash is even can discard mined blocks whose hashes are odd. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/bad_randomness/README.md))

### `DEFI-067` — on_chain_randomness
- **DON'T:** NEVER generate or store a contract's random number on-chain before all participant entries have been finalized.
- **WHEN (Context/Regime):** When a smart contract computes or stores PRNG state on-chain while users can still submit or time entries within the same or subsequent blocks.
- **WHY IT BREAKS:** Everything stored in a smart contract is publicly visible and off-chain computers are faster than the blockchain, allowing attackers to inspect state and precalculate the generated number off-chain before the end of the block.
- **PROOF:** Trail of Bits Not-So-Smart-Contracts bad_randomness analysis: off-chain computers outpace block times and can read public contract state to compute the PRNG output before the block ends. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/bad_randomness/README.md))

### `DEFI-068` — on_chain_randomness
- **DON'T:** DO NOT use a strict all-participant commit-and-reveal hash-XOR scheme to generate on-chain randomness.
- **WHEN (Context/Regime):** When collecting hashed secret commits from participants and requiring every participant to reveal their secret before XORing them into a random output.
- **WHY IT BREAKS:** Once earlier participants reveal, the last person to reveal can compute how their secret affects the final XOR result and execute a permanent Denial of Service by never submitting their secret.
- **PROOF:** Trail of Bits Not-So-Smart-Contracts bad_randomness commit-and-reveal analysis: once all hashes are committed, the final participant knows the XOR outcome and can permanently halt generation by refusing to reveal. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/bad_randomness/README.md))

### `DEFI-069` — on_chain_randomness
- **DON'T:** DO NOT allow a commit-and-reveal PRNG contract to proceed without every participant's revealed secret as a workaround for reveal-withholding DoS.
- **WHEN (Context/Regime):** When a commit-and-reveal randomness protocol permits advancing and computing the output even if some committed secrets are never revealed.
- **WHY IT BREAKS:** An attacker with money riding on the outcome can submit many separate commits and selectively withhold or reveal individual secrets at the end to bias the final XOR result.
- **PROOF:** Trail of Bits Not-So-Smart-Contracts bad_randomness attack scenario: a staked participant submits a large number of commits and reveals only the subset that steers the XOR result in their favor. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/bad_randomness/README.md))

### `DEFI-070` — oracle_and_spot_reserves
- **DON'T:** NEVER compute token claim, mint, or reward payouts directly from instantaneous AMM pair spot reserves.
- **WHEN (Context/Regime):** Inside any single-transaction claim flow exposed to flash-loaned liquidity (e.g., WBNB).
- **WHY IT BREAKS:** Flash-loaned capital temporarily skews spot reserves within the same transaction, inflating calculated claim amounts before loan repayment.
- **PROOF:** RUIFinance exploit (2026-12-29), draining ~152K USD (331.4 WBNB from the RUI/WBNB PancakeSwap pair). ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-071` — oracle_callbacks
- **DON'T:** NEVER leave oracle callback functions (such as Oraclize callbacks) unprotected without authenticating the oracle caller.
- **WHEN (Context/Regime):** When an off-chain oracle callback triggers automated on-chain state transitions or DEX rebalances.
- **WHY IT BREAKS:** Anyone can invoke the unprotected callback directly, forcing unauthorized rebalances or state updates.
- **PROOF:** Nexus Mutual's Oraclize callback (February 2020) lacked caller verification, letting any external actor trigger a Uniswap rebalance. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/unprotected_function/README.md))

### `DEFI-072` — privacy_and_aml
- **DON'T:** DO NOT treat pseudonymous addresses on public blockchains such as Bitcoin as private or untraceable without multi-input pooling and randomized timing.
- **WHEN (Context/Regime):** When sending funds directly between addresses on a public-ledger cryptocurrency where every transaction is permanently visible.
- **WHY IT BREAKS:** Because public blockchains publish the complete ledger of all transactions, observers can trace coin flows from destination addresses back to the original funding source unless inputs from multiple users are pooled together over a large, randomized time window.
- **PROOF:** Public-ledger transaction-graph traceability motivating mixing services in Cryptocurrency tumbler (Wikipedia). ([source](https://en.wikipedia.org/wiki/Cryptocurrency_tumbler))

### `DEFI-073` — read_only_reentrancy
- **DON'T:** NEVER leave `view` or `staticcall`-accessible functions unprotected against dirty intermediate state during mutating calls.
- **WHEN (Context/Regime):** When external integrations query `view` functions during an ongoing state transition prior to state finalization.
- **WHY IT BREAKS:** Because `staticcall` forbids storage writes, standard state-mutating reentrancy guards skip `view` calls, exposing stale state via Read-Only Reentrancy.
- **PROOF:** Sentinel proxy Read-Only Reentrancy (ROR) analysis across 70 vulnerable contracts (arXiv:2605.25207v1). ([source](http://arxiv.org/abs/2605.25207v1))

### `DEFI-074` — reentrancy
- **DON'T:** NEVER update user balance mappings or bookkeeping state variables after transferring Ether or execution control via `call.value` / external calls.
- **WHEN (Context/Regime):** When implementing `withdraw` or any contract function that transfers Ether to an external address and updates internal balance state.
- **WHY IT BREAKS:** Transferring Ether invokes the recipient contract's fallback function, handing execution control back to the attacker who can recursively call `withdraw` while their stored balance remains unreduced, draining funds repeatedly before the state update runs.
- **PROOF:** The DAO hack, SpankChain hack, and `ReentrancyExploit.sol#L26-L33`, where a malicious fallback function re-enters `withdraw` before the caller's balance is decremented (reentrancy). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/reentrancy/README.md))

### `DEFI-075` — reentrancy_and_accounting
- **DON'T:** NEVER perform external transfers in a staking `withdraw` function before updating user reward/stake state, or derive payouts from raw contract token balances.
- **WHEN (Context/Regime):** When staking rewards scale with live contract WBNB balance and `withdraw` invokes external callbacks before state finalization.
- **WHY IT BREAKS:** Sending WBNB inflates the payout basis while reentering `withdraw` before balance deduction lets an attacker claim the inflated reward multiple times.
- **PROOF:** RootNFTStaking exploit (2026-12-14), repeating inflated reward withdrawals by sending in WBNB and reentering `withdraw`. ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-076` — reentrancy_and_recursive_calls
- **DON'T:** NEVER permit recursive or reentrant external calls inside a value-transferring smart contract function without guarding contract state against repeated invocation.
- **WHEN (Context/Regime):** When writing or deploying smart contracts that hold and transfer Ether or tokens while making external calls that can trigger recursive callbacks.
- **WHY IT BREAKS:** Recursive calls re-enter the transfer logic before the contract prevents repeated withdrawals, allowing an attacker to drain committed Ether across multiple recursive invocations.
- **PROOF:** The DAO bug (June 17, 2016): an attack exploiting vulnerabilities including recursive calls resulted in the transfer of 3.6 million Ether (~$50M, about a third of the 11.5 million Ether committed to The DAO). ([source](https://en.wikipedia.org/wiki/List_of_software_bugs))

### `DEFI-077` — smart_contract_security_and_legal
- **DON'T:** DO NOT assume an on-chain Turing-complete smart contract is legally equivalent to or automatically enforces a binding "smart legal contract."
- **WHEN (Context/Regime):** When commercial parties encode agreement mechanics in Solidity/on-chain code without a traditional natural-language legally binding contract backing those terms.
- **WHY IT BREAKS:** A smart contract is strictly a machine transaction protocol that automates execution of coded rules; unlike a smart legal contract—which pairs machine-readable code with a traditional natural-language legally binding agreement—on-chain code alone provides no legal enforceability for uncoded terms or off-chain disputes.
- **PROOF:** Structural distinction between automated smart contracts (Nick Szabo; Vitalik Buterin 2014 Ethereum white paper on Solidity) and smart legal contracts in Smart contract (Wikipedia). ([source](https://en.wikipedia.org/wiki/Smart_contract))

### `DEFI-078` — smart_contract_security_and_legal
- **DON'T:** DO NOT lock large crowdfunded capital pools inside open-source, management-free smart contracts lacking emergency containment or fail-safe governance.
- **WHEN (Context/Regime):** When a smart contract aggregates massive investor-directed capital on-chain with publicly auditable code and zero conventional management or pause authority.
- **WHY IT BREAKS:** Open-source visibility allows adversaries to locate and exploit subtle code vulnerabilities while the lack of a management structure or internal circuit breaker leaves the contract unable to halt ongoing drainage, enabling wholesale siphoning of funds and destroying token liquidity and exchange listings.
- **PROOF:** The DAO hack (June 2016), in which attackers exploited open-source contract code with no management structure or board to siphon one-third of The DAO's Ether into a subsidiary account, followed by Poloniex and Kraken delistings by September 2016. ([source](https://en.wikipedia.org/wiki/The_DAO))

### `DEFI-079` — smart_contract_static_analysis
- **DON'T:** Do NOT rely on the official Solidity grammar, documentation, or source-level AST alone when building smart-contract security or static-analysis tools.
- **WHEN (Context/Regime):** Developing static analyzers, linters, or security verification tools targeting Solidity smart contracts.
- **WHY IT BREAKS:** The Solidity compiler (solc) accepts language constructs explicitly forbidden by the official grammar and documentation and emits EVM bytecode for them, making the compiler—not the spec or source syntax—the sole canonical definition of on-chain execution.
- **PROOF:** Trail of Bits talk "Anatomy of an Unsafe Smart Contract Programming Language" demonstrating a struct containing a function pointer that violates the official Solidity grammar and documentation yet compiles cleanly to EVM bytecode. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-080` — solidity_inheritance_scoping
- **DON'T:** NEVER shadow an outer-scope or inherited state variable name (such as owner) inside a derived contract, method, or inner block in Solidity.
- **WHEN (Context/Regime):** When declaring variables in inherited Solidity contracts or inner scopes that match parent state variable names.
- **WHY IT BREAKS:** Inner declarations shadow the parent storage variable, breaking privileged checks like selfdestruct while compiler warnings fail on known patterns.
- **PROOF:** In inherited_state.sol, variable shadowing blocks the owner of contract C from executing selfdestruct; Solidity compiler issues #973 and #2563 document warning gaps. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/variable%20shadowing/README.md))

### `DEFI-081` — solidity_operator_precedence
- **DON'T:** Do not assume Solidity operator precedence matches JavaScript, C, or other mainstream programming languages.
- **WHEN (Context/Regime):** Writing or auditing compound expressions and conditionals in Solidity without explicit parenthesization.
- **WHY IT BREAKS:** Despite borrowing JavaScript-style syntax, Solidity defines non-standard operator precedence rules that silently invert evaluation order compared to mainstream languages, routing contract execution into unintended code paths.
- **PROOF:** Trail of Bits ("Anatomy of an Unsafe Smart Contract Programming Language") demonstrates a multi-operator branching expression where nearly all major languages enter case 1 while Solidity evaluates into case 2 due to divergent operator precedence. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-082` — solidity_type_inference_overflow
- **DON'T:** Do not declare a Solidity loop counter using JavaScript-style `var` initialized to `0` (`for (var i = 0; i < arr.length; i++)`) when iterating over arrays or bounds that can exceed 255 elements.
- **WHEN (Context/Regime):** Iterating in Solidity with `var i = 0` against a `uint256` array length or bound >= 256 (e.g., targeting element 1337).
- **WHY IT BREAKS:** Because Solidity lacks lookahead type inference across the `uint256` loop condition, the compiler assigns `i` the smallest type that fits literal `0` (`uint8`, max 255), causing `i` to silently overflow back to `0` at 256 and trap the contract in an infinite loop.
- **PROOF:** Trail of Bits ("Anatomy of an Unsafe Smart Contract Programming Language") traces `for (var i = 0; ...)` reading `foo[1337]`, showing the Solidity compiler types `i` as `uint8` from literal `0`, causing silent wrap-around to 0 every 256 iterations. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-083` — solidity_type_safety
- **DON'T:** Do NOT assume smart-contract code that compiles cleanly under Solidity is type-safe or free of compile-time-detectable errors.
- **WHEN (Context/Regime):** Deploying or interacting with Solidity smart contracts on an EVM blockchain without independent bytecode/IR verification.
- **WHY IT BREAKS:** The Solidity compiler omits compile-time type checks on defective code and deploys it on-chain anyway, forcing users who interact with the contract to pay real gas fees to miners to execute flawed logic.
- **PROOF:** Master's thesis by Matteo de Pierre (cited in Trail of Bits "Anatomy of an Unsafe Smart Contract Programming Language") evaluating Solidity type safety and showing the compiler frequently emits bytecode containing errors that should have failed at compile time. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-084` — spot_oracle_manipulation
- **DON'T:** NEVER use an Algebra DEX spot price as an on-chain valuation oracle without manipulation resistance.
- **WHEN (Context/Regime):** When protocol pricing or collateral valuation reads instantaneous Algebra pool spot state within a single transaction.
- **WHY IT BREAKS:** Single-block DEX spot prices can be shifted atomically with temporary capital, corrupting downstream protocol accounting.
- **PROOF:** WhalebitOracleManipulation incident (2026-03-31) exploiting an Algebra spot-price oracle. ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-085` — stablecoins_and_pegs
- **DON'T:** DO NOT architect or hold an algorithmic stablecoin whose peg stability depends on an endogenous, protocol-issued reserve cryptocurrency rather than exogenous hard reserves.
- **WHEN (Context/Regime):** When market confidence breaks and both the algorithmic stablecoin and its endogenous reserve token must absorb depeg pressure simultaneously.
- **WHY IT BREAKS:** Coupling an algorithmic supply-demand peg to an endogenous protocol reserve token means the reserve asset's solvency depends on confidence in the stablecoin itself; when confidence fails, both tokens collapse simultaneously, forcing chain halts and evaporating billions in market capitalization within days.
- **PROOF:** May 2022 collapse of Terra's algorithmic stablecoin TerraUSD (UST) and associated reserve asset LUNA, forcing a temporary halt of the Terra blockchain, wiping out nearly $45 billion in market capitalization within a week, and leading to Terraform Labs' January 21, 2024 bankruptcy. ([source](https://en.wikipedia.org/wiki/Terra_%28blockchain%29))

### `DEFI-086` — zkvm_rollups_verification
- **DON'T:** Do NOT treat manual security audits alone as sufficient assurance against soundness or completeness bugs in production Rust zkVMs powering rollups or dApps.
- **WHEN (Context/Regime):** General-purpose zkVMs executing Rust programs to generate succinct cryptographic proofs for decentralized applications and blockchain rollups.
- **WHY IT BREAKS:** Complex constraint systems and execution semantics create subtle edge cases where invalid executions pass verification (soundness failure) or valid executions fail (completeness failure) that human auditors miss without automated systematic testing.
- **PROOF:** "Arguzz: Testing zkVMs for Soundness and Completeness Bugs" evaluated six production zkVMs (RISC Zero, Nexus, Jolt, SP1, OpenVM, and Pico) and discovered 11 bugs across three of them—including a $50,000 bounty bug in RISC Zero—despite prior audits. ([source](http://arxiv.org/abs/2509.10819v1))

## Tier A — Repeated Empirical Failure Modes & Postmortems (17)

### `DEFI-087` — consensus_and_cryptoeconomics
- **DON'T:** DO NOT assume "code is law" on-chain immutability guarantees settlement finality against social-layer intervention when a catastrophic exploit threatens ecosystem legitimacy.
- **WHEN (Context/Regime):** When a single smart-contract exploit drains systemic capital (such as one-third of The DAO's funds) and core protocol stewards hold trademark and release authority.
- **WHY IT BREAKS:** Core foundations and ecosystem majorities retain out-of-band power to coordinate an irregular state-change hard fork and reassign the canonical trademark, rewriting ledger history to reverse the exploit and invalidating the attacker's expected finality on the main chain.
- **PROOF:** Ethereum Foundation's July 20, 2016 mainnet hard fork implementing an irregular state change to erase The DAO theft and migrating the Ethereum trademark to the altered chain. ([source](https://en.wikipedia.org/wiki/Ethereum_Classic))

### `DEFI-088` — defi_architecture_and_governance
- **DON'T:** DO NOT deploy or trust a DeFi protocol exhibiting "false decentralization" (hidden admin control or centralized chokepoints) under the assumption it acts as neutral, regulation-exempt infrastructure.
- **WHEN (Context/Regime):** When a DApp markets permissionless access bypassing traditional KYC/AML and intermediaries while retaining centralized control surfaces.
- **WHY IT BREAKS:** Unlike truly decentralized protocols that function as neutral infrastructure, falsely decentralized protocols leave concentrated control points that expose users to insider manipulation and fraud while giving regulators an identifiable operator to regulate as a financial intermediary.
- **PROOF:** True vs. false decentralization failure modes documented in Decentralized finance (Wikipedia). ([source](https://en.wikipedia.org/wiki/Decentralized_finance))

### `DEFI-089` — exploit_validation
- **DON'T:** NEVER treat a static vulnerability pattern match as a confirmed exploit without verifying execution triggerability and net financial loss.
- **WHEN (Context/Regime):** When triaging automated vulnerability reports or evaluating LLM-generated PoCs without iterative execution feedback.
- **WHY IT BREAKS:** Pattern matches frequently sit on unreachable code paths or produce zero extractable profit, inflating false positives during triage.
- **PROOF:** V2E exploit-validation evaluation on 264 manually labeled contracts (arXiv:2604.13611v2). ([source](http://arxiv.org/abs/2604.13611v2))

### `DEFI-090` — fraud_and_custody
- **DON'T:** DO NOT leave buyer and seller funds pooled in a centralized market operator's custodial escrow without non-custodial or multi-party release controls.
- **WHEN (Context/Regime):** When a marketplace holds aggregate buyer and seller balances in custodial escrow pending trade completion.
- **WHY IT BREAKS:** Because the market administrator controls the pooled escrow balance unilaterally, the operator can shut down the entire platform at peak escrow balance and abscond with all buyer and seller funds simultaneously.
- **PROOF:** Market-administrator exit scam mechanism documented in Exit scam (Wikipedia), where operators shut down entire marketplaces to steal pooled buyer/seller escrow. ([source](https://en.wikipedia.org/wiki/Exit_scam))

### `DEFI-091` — llm_vulnerability_detection
- **DON'T:** DO NOT train or deploy end-to-end LLMs directly on raw smart contract text without CFG/DFG-grounded atomic task decomposition.
- **WHEN (Context/Regime):** When detecting reentrancy with LLMs under constrained labeled vulnerability data.
- **WHY IT BREAKS:** Without decomposing into external-call identification, state updates, and CFG/DFG data-flow ordering, LLMs underperform traditional static analyzers.
- **PROOF:** Compositional generalization experiments in arXiv:2601.06914v1 reaching 98.2% accuracy and +20% recall on 31 real-world contracts via Slither CFG/DFG decomposition. ([source](http://arxiv.org/abs/2601.06914v1))

### `DEFI-092` — market_microstructure
- **DON'T:** NEVER rely on dark pool execution prices as a transparent market benchmark or fair retail venue when pre-trade order sizes and identities are concealed.
- **WHEN (Context/Regime):** When institutional block trades clear off-exchange via crossing networks hidden from public order books prior to fill.
- **WHY IT BREAKS:** Pre-trade opacity prevents uninformed participants from seeing resting liquidity, creating information asymmetry, reduced market efficiency, and welfare losses.
- **PROOF:** Dark pool market structure analysis and 2025 dark-trading welfare/efficiency study cited in Wikipedia "Dark pool". ([source](https://en.wikipedia.org/wiki/Dark_pool))

### `DEFI-093` — market_microstructure
- **DON'T:** DO NOT grant high-frequency traders priority access or payment-for-order-flow privileges in a dark pool without cross-venue information isolation.
- **WHEN (Context/Regime):** When an ATS/dark pool serves HFT participants who simultaneously trade across connected public exchanges and other dark pools.
- **WHY IT BREAKS:** HFTs infer resting institutional liquidity by probing one dark pool and immediately exploit that information on external venues.
- **PROOF:** HFT dark pool conflict-of-interest and cross-exchange order-probing mechanism documented in Wikipedia "Dark pool". ([source](https://en.wikipedia.org/wiki/Dark_pool))

### `DEFI-094` — security_benchmarking
- **DON'T:** DO NOT benchmark Ethereum smart-contract analysis tools on mainnet contract datasets without accounting for zero-interaction 'failed honeypots'.
- **WHEN (Context/Regime):** When academic researchers or engineers evaluate static analyzers or security tools against scraped Ethereum mainnet contracts.
- **WHY IT BREAKS:** Honeypot authors deploy test contracts on mainnet containing intentional compiler/language traps that receive zero real user transactions, skewing false-positive/detection-rate benchmarks if treated as organic contracts.
- **PROOF:** Trail of Bits honeypot research found a large minority of mainnet honeypot contracts had zero interactions and likely served as developer testing environments that can skew academic tool effectiveness metrics. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/honeypots/README.md))

### `DEFI-095` — static_analysis_and_auditing
- **DON'T:** DO NOT rely on traditional single-contract bug detectors alone to verify composable DeFi protocols.
- **WHEN (Context/Regime):** When auditing multi-contract DeFi protocols whose invariants span external integrations and economic state transitions.
- **WHY IT BREAKS:** Traditional detectors analyze isolated syntactic patterns and miss multi-step cross-protocol business-logic exploits.
- **PROOF:** Empirical evaluation of 42 detection tools and 8 automated repair tools in arXiv:2309.02391v2. ([source](http://arxiv.org/abs/2309.02391v2))

### `DEFI-096` — static_analysis_and_auditing
- **DON'T:** DO NOT treat local intra-contract static warnings without inter-contract slicing and reachability verification as sufficient for complex smart contracts.
- **WHEN (Context/Regime):** When scanning complex multi-contract Solidity systems where existing static tools drop below 10% F1.
- **WHY IT BREAKS:** Without Inter-contract Program Dependency Graph slicing and symbolic reachability verification, tools miss cross-contract paths and emit excessive unreachable warnings.
- **PROOF:** SliSE evaluation against 8 SOTA tools (arXiv:2403.11254v1), where prior tools peaked at 9.26% F1 vs 78.65% F1 for SliSE. ([source](http://arxiv.org/abs/2403.11254v1))

### `DEFI-097` — static_analysis_and_auditing
- **DON'T:** DO NOT ship raw alerts from a single rule-based reentrancy scanner directly to developers or CI gates without secondary filtering.
- **WHEN (Context/Regime):** When running off-the-shelf reentrancy detectors across diverse production contracts, where baseline average precision is 0.5%.
- **WHY IT BREAKS:** Overwhelming false positives degrade triage trust while fixed rules fail to generalize to novel reentrancy patterns.
- **PROOF:** ReEP evaluation of 8 SOTA reentrancy tools (arXiv:2402.09094v2), showing 0.5% raw average precision rising to 73%–83.6% with cross-tool verification. ([source](http://arxiv.org/abs/2402.09094v2))

### `DEFI-098` — static_analysis_and_auditing
- **DON'T:** DO NOT assume developer adherence to academic security fixes in Reentrancy or Arithmetic extends to Denial of Service, Bad Randomness, or Time Manipulation.
- **WHEN (Context/Regime):** When auditing patches for DoS, Bad Randomness, or Time Manipulation in open-source Solidity codebases.
- **WHY IT BREAKS:** Lower guideline adherence and literature gaps push developers toward ad-hoc fixes with inconsistent long-term sustainability.
- **PROOF:** Empirical DASP Top 10 GitHub commit study in arXiv:2504.12443v2 identifying 27 undocumented practical fix patterns. ([source](http://arxiv.org/abs/2504.12443v2))

### `DEFI-099` — tokenomics_and_ponzinomics
- **DON'T:** NEVER anchor a blockchain game or DeFi reward token's economy on continuous inflows of new participants or cheap-labor farming.
- **WHEN (Context/Regime):** When secondary utility/reward tokens are continually minted by active players while demand depends on new-entrant capital and broader bull-market NFT/crypto inflows.
- **WHY IT BREAKS:** Once new-user onboarding and wider crypto inflows stall, continuous reward-token emissions overwhelm organic demand, collapsing the secondary token's price by >99% and breaking the play-to-earn unit economics.
- **PROOF:** Axie Infinity's secondary token SLP crashing over 99% from its peak in February 2022 amid a broader NFT and cryptocurrency downturn, after relying on cheap labor inflows (e.g., from the Philippines) and a 4.25% marketplace trading fee model. ([source](https://en.wikipedia.org/wiki/Axie_Infinity))

### `DEFI-100` — vulnerability_benchmarks
- **DON'T:** NEVER evaluate or train modern DeFi security detectors on outdated Solidity v0.4 vulnerability datasets.
- **WHEN (Context/Regime):** When benchmarking LLM or static analyzers intended for contemporary DeFi protocols.
- **WHY IT BREAKS:** Legacy v0.4 compiler semantics and bug patterns do not reflect modern Solidity architectures or real-world DeFi exploit classes.
- **PROOF:** Bastet dataset analysis (arXiv:2606.03387v1) contrasting v0.4 datasets against 394 modern Code4rena audits (1.49B USD lost in 2024). ([source](http://arxiv.org/abs/2606.03387v1))

### `DEFI-101` — vulnerability_benchmarks
- **DON'T:** NEVER accept unverified automated or LLM-generated vulnerability annotations as ground truth in security datasets.
- **WHEN (Context/Regime):** When curating training or evaluation corpora for smart contract vulnerability detection.
- **WHY IT BREAKS:** Automated and LLM labelers inject hallucination-driven label noise that corrupts detector evaluation and training signals.
- **PROOF:** Bastet expert consensus annotation methodology across 849 findings (arXiv:2606.03387v1). ([source](http://arxiv.org/abs/2606.03387v1))

### `DEFI-102` — vulnerability_benchmarks
- **DON'T:** NEVER use coarse single-layer labels to categorize real-world DeFi audit vulnerabilities.
- **WHEN (Context/Regime):** When modeling DeFi business-logic flaws rather than isolated syntactic bugs.
- **WHY IT BREAKS:** Single-layer tags collapse distinct root causes and business-logic semantics, obscuring why complex DeFi protocols actually fail.
- **PROOF:** Bastet two-layer taxonomy (46 Tags, 77 Subtags) over 4,402 Code4rena findings (arXiv:2606.03387v1). ([source](http://arxiv.org/abs/2606.03387v1))

### `DEFI-103` — vulnerability_benchmarks
- **DON'T:** NEVER select or benchmark smart contract vulnerability scanners using synthesized test suites alone.
- **WHEN (Context/Regime):** When comparing Reentrancy (RE) and Unhandled Exceptions (UX) analyzers for production deployment.
- **WHY IT BREAKS:** Synthesized benchmarks skew toward artificial idioms that invert tool rankings relative to real-world crowdsourced contracts.
- **PROOF:** SCRUBD benchmark across 6 tools (arXiv:2412.09935v1), where Sailfish led synthesized RE sets while Slither led real-world crowdsourced RE and UX sets. ([source](http://arxiv.org/abs/2412.09935v1))

## Tier B — Behavioral, Cognitive & Social Failure Mechanics (1)

### `DEFI-104` — fraud_and_custody
- **DON'T:** DO NOT rely on law-enforcement deterrence against fraud or counterparty theft when participating in illegal or legally compromised markets.
- **WHEN (Context/Regime):** When cheated buyers, sellers, or depositors are knowingly engaging in illegal transactions on an illicit platform.
- **WHY IT BREAKS:** Reporting the theft to authorities would expose the victim's own illegal participation, making law enforcement practically unusable; knowing victims will not report, vendors, buyers, and platform operators face no legal deterrence against exit-scamming.
- **PROOF:** Victim-reporting paralysis in illicit darknet market exit scams documented in Exit scam (Wikipedia). ([source](https://en.wikipedia.org/wiki/Exit_scam))
