# DeFi, Smart Contracts & MEV (`336` constraints)

> Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridges  
> Pillar: [Computing, Math & Security](README.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (248)

### `DEFI-001` — abi_and_interfaces (`PRIMARY`)
- **DON'T:** NEVER define a Solidity interface whose function parameter types differ from the target contract's implementation (such as `uint` vs `int` instead of matching canonical `uint256`/`int256` types).
- **WHEN:** When a calling contract invokes an external contract via a Solidity interface or ABI definition.
- **WHY:** Method IDs are derived from the canonical function signature string; any type mismatch between interface and implementation produces two different 4-byte selectors, causing the call to miss the target function and silently execute the contract's `fallback` function.
- **PROOF:** Alice.sol and Bob.sol (incorrect_interface): Bob declares `Alice.set(uint)` while Alice implements `set(int256)`, producing different method IDs so Bob invokes Alice's `fallback` instead of `set`. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/incorrect_interface/README.md))

### `DEFI-002` — access_control (`PRIMARY`)
- **DON'T:** NEVER leave privileged ownership or initialization functions like changeOwner or initWallet public without enforcing an access-control modifier such as onlyOwner.
- **WHEN:** When writing Solidity contracts with ownership-changing or wallet-initialization entrypoints.
- **WHY:** An omitted modifier or public visibility lets any external caller invoke the function and seize contract ownership.
- **PROOF:** Unprotected.sol defines an unused onlyOwner modifier on changeOwner; Rubixi (April 2016) and Parity Wallet's initWallet in WalletLibrary.sol (July 2017) allowed anyone to claim ownership. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/unprotected_function/README.md))

### `DEFI-003` — access_control (`PRIMARY`)
- **DON'T:** NEVER expose internal sequence-ID insertion functions such as tryInsertSequenceId as public instead of private in multisig wallets.
- **WHEN:** When managing monotonic sequence-ID bounds in Solidity multisig contracts.
- **WHY:** An unprivileged caller can insert a sequence ID near MAXINT, permanently blocking all subsequent wallet transactions.
- **PROOF:** BitGo Wallet v2 allowed anyone to call tryInsertSequenceId until patched to private (commit 8042188f). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/unprotected_function/README.md))

### `DEFI-004` — amm_fee_accounting (`PRIMARY`)
- **DON'T:** NEVER average or weight swap fees over the pool's asset ratio instead of the actual token amount sold.
- **WHEN:** When calculating swap fees on a large single-sided token sale in a broker or AMM contract.
- **WHY:** Ratio-averaged fees fail to scale proportionally with sold volume, allowing a single large SPOT sale to be systematically overpaid.
- **PROOF:** BillBroker exploit (2026-12-30), losing ~19.4K USD (12,537.62 USDC and 109,781.73 SPOT). ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-007` — blockchain_privacy_protocols (`PRIMARY`)
- **DON'T:** Do NOT deploy basic single-mechanism blockchain Stealth Address (SA) protocols when key leakage or quantum adversaries are within the threat model.
- **WHEN:** Programmable blockchain transactions using basic Stealth Address (SA) schemes to unlink transaction outputs from recipient public addresses.
- **WHY:** Basic SA constructions leak keying material under key-leakage conditions and rely on assumptions vulnerable to quantum attacks, allowing adversaries to break transactional anonymity and link outputs back to recipient addresses.
- **PROOF:** "HE-DKSAP: Privacy-Preserving Stealth Address Protocol via Additively Homomorphic Encryption" documents that basic stealth address schemes suffer from vulnerabilities to key leakage and quantum computing attacks, motivating HE-DKSAP (and FHE-DKSAP) built on additively homomorphic encryption. ([source](http://arxiv.org/abs/2312.10698v1))

### `DEFI-012` — contract_initialization (`PRIMARY`)
- **DON'T:** NEVER rely on a legacy contract-named constructor function instead of the Solidity constructor keyword.
- **WHEN:** When writing or renaming Solidity contracts that initialize state variables at deployment.
- **WHY:** A mismatched constructor name compiles into runtime bytecode as a callable public function, letting anyone overwrite initialized state.
- **PROOF:** Rubixi.sol named its constructor DynamicPyramid instead of Rubixi (also shown in incorrect_constructor.sol), exposing initialization to any caller. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/wrong_constructor_name/README.md))

### `DEFI-013` — cross_contract_reentrancy (`PRIMARY`)
- **DON'T:** NEVER rely solely on local single-contract reentrancy guards (`nonReentrant`) to protect multi-contract DApps.
- **WHEN:** When protocol state transitions span multiple interacting contracts via EVM message passing.
- **WHY:** Per-contract mutex locks do not synchronize across separate contract addresses, allowing cross-contract reentrancy against shared protocol invariants.
- **PROOF:** Sentinel evaluation across 70 vulnerable contracts (arXiv:2605.25207v1), citing ~80M USD DApp reentrancy losses and >40% coverage gains from external lock registries. ([source](http://arxiv.org/abs/2605.25207v1))

### `DEFI-014` — decentralized_authority_design (`PRIMARY`)
- **DON'T:** Do not misattribute flash-loan governance exploits to flash loans themselves or rely on any DeFi control mechanism where authority can be rented for a single instant.
- **WHEN:** When auditing or designing on-chain governance and control primitives in DeFi protocols.
- **WHY:** Blaming flash loans obscures the architectural flaw—rentable instantaneous authority—and fails to enforce proposal-time snapshots or multi-block execution delays, leaving control vulnerable whenever temporary liquidity can be borrowed for one transaction.
- **PROOF:** Foundry breakdown "Flash-Loan Governance Takeover — Stealing $182M in ONE Transaction" concludes: "The root cause was never the flash loan, it was counting votes by a balance you can hold for a single instant... if control can be rented by the second, it was never really control." ([source](https://www.youtube.com/watch?v=BS1twmo7BKk))

### `DEFI-015` — decentralized_mechanism_design (`PRIMARY`)
- **DON'T:** Do not run resource-allocation mechanisms that depend on early or sequential private information disclosure on a centralized mechanism designer when designer trust cannot be assumed.
- **WHEN:** Allocating resources by eliciting private agent information in mechanisms whose outcomes are not immune to early information disclosure and where participants cannot unconditionally trust the operator.
- **WHY:** Sequential or early-sensitive information disclosure creates an asymmetry that an untrusted centralized designer can exploit or manipulate, while making post-hoc auditing hard or impossible compared to decentralized blockchain execution.
- **PROOF:** arXiv:2005.02390v2 ("Mechanism Design and Blockchains") shows that mechanisms sensitive to early/sequential information disclosure require trust in the mechanism designer, are hard or impossible to audit centrally, and are vulnerable to manipulation without decentralized blockchain implementation. ([source](http://arxiv.org/abs/2005.02390v2))

### `DEFI-016` — decentralized_randomness_auditing (`PRIMARY`)
- **DON'T:** Do not rely on a centralized mechanism designer to execute randomness in mechanisms that randomize for fairness and efficiency when participants cannot trust the designer.
- **WHEN:** Deploying economic or resource-allocation mechanisms that rely on randomization to guarantee fairness or efficiency in untrusted environments.
- **WHY:** Centralized randomness cannot be credibly audited by participants; an untrusted mechanism designer can bias or manipulate random draws without detection, breaking fairness and efficiency guarantees.
- **PROOF:** arXiv:2005.02390v2 ("Mechanism Design and Blockchains") identifies randomization for fairness and efficiency as a core mechanism property requiring designer trust, arguing that centralized randomized mechanisms are easily manipulated and practically impossible to audit compared to blockchain-based decentralized implementations. ([source](http://arxiv.org/abs/2005.02390v2))

### `DEFI-017` — erc20_abi_compatibility (`PRIMARY`)
- **DON'T:** NEVER call ERC-20 transfer, transferFrom, or approve through a standard IERC20 interface expecting a bool return value without handling empty return data.
- **WHEN:** When interacting in Solidity with arbitrary or legacy ERC-20 tokens—including tokens that return a bool on some methods but omit it on others.
- **WHY:** Tokens such as USDT, BNB, and OMG omit the bool return value on some or all ERC-20 methods; Solidity's ABI decoder reverts when trying to decode a 32-byte bool from a zero-length return buffer, causing every withdrawal or transfer call for that token to fail and permanently trapping funds.
- **PROOF:** BNB returns a bool for some ERC-20 methods while omitting it on others, which caused BNB tokens to become permanently stuck in Uniswap v1 (reproduced by MissingReturns.sol in d-xo/weird-erc20). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-018` — erc20_allowance_semantics (`PRIMARY`)
- **DON'T:** NEVER call transferFrom(address(this), dst, amt) (or transferFrom(src, dst, amt) where src == msg.sender) assuming it behaves identically to transfer(dst, amt) without requiring or preserving allowance.
- **WHEN:** Executing transferFrom where the sender address equals msg.sender across heterogeneous ERC-20 implementations.
- **WHY:** Implementations like OpenZeppelin and Uniswap-v2 still attempt to decrease the caller's allowance from src even when src == msg.sender, causing calls without prior self-approval to revert unlike DSToken where transferFrom degrades to transfer semantics.
- **PROOF:** DSToken skips allowance decrement on self-transferFrom (ERC20.sol), whereas OpenZeppelin and Uniswap-v2 always decrement allowance (TransferFromSelf.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-019` — erc20_approvals (`PRIMARY`)
- **DON'T:** NEVER call approve(spender, M) with M > 0 when an existing non-zero allowance N > 0 may already be set on approval-race-protected tokens.
- **WHEN:** Updating ERC-20 allowances for tokens with approval-race protection (such as USDT or KNC) from an existing allowance N > 0 to a new amount M > 0.
- **WHY:** Tokens implementing approval-race protection explicitly revert any approve(spender, M) call where M > 0 and current allowance N > 0, breaking callers that attempt to overwrite an active allowance directly without resetting to 0 first.
- **PROOF:** USDT and KNC reject non-zero-to-non-zero approvals, causing real-world failures documented in Uniswap/uniswap-v2-periphery PR #26 and Approval.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-020` — erc20_approvals (`PRIMARY`)
- **DON'T:** NEVER call approve(address(0), amt) unconditionally in generic ERC-20 integration code without special-casing the zero address.
- **WHEN:** Passing a dynamic spender address (which may equal address(0)) into IERC20.approve(spender, amt) across arbitrary ERC-20 tokens such as OpenZeppelin ERC-20s.
- **WHY:** Tokens following OpenZeppelin's zero-address guard revert whenever spender is address(0), causing any caller that treats approve(address(0), amt) as harmless to fail with a transaction revert.
- **PROOF:** OpenZeppelin ERC-20 implementations revert on approve(address(0), amt); documented in ApprovalToZeroAddress.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-021` — erc20_approvals (`PRIMARY`)
- **DON'T:** NEVER assume approve(spender, 0) is a universally safe no-op or allowance-reset operation across all ERC-20 tokens.
- **WHEN:** Clearing or resetting allowances with approve(spender, 0) across arbitrary ERC-20 tokens including BNB.
- **WHY:** Tokens like BNB explicitly revert on zero-value approvals, so calling approve(spender, 0) to clear an allowance or perform a zero-value approval aborts the transaction.
- **PROOF:** BNB reverts when approve(address, 0) is called with a zero value amount; documented in ApprovalWithZeroValue.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-022` — erc20_approvals (`PRIMARY`)
- **DON'T:** NEVER hardcode either a direct approve(spender, M) overwrite or an unconditional approve(spender, 0) reset as a one-size-fits-all approval flow for arbitrary ERC-20s.
- **WHEN:** Writing universal token-approval helpers intended to support arbitrary ERC-20 tokens (e.g., both USDT/KNC and BNB).
- **WHY:** A direct non-zero overwrite reverts on USDT/KNC when existing allowance > 0, while an unconditional approve(spender, 0) reset reverts on BNB, so any static strategy without conditional allowance handling breaks on one of the two token classes.
- **PROOF:** USDT/KNC revert on approve(spender, M) when current allowance N > 0 (Approval.sol, uniswap-v2-periphery PR #26), whereas BNB reverts on approve(spender, 0) (ApprovalWithZeroValue.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-023` — erc20_blocklists (`PRIMARY`)
- **DON'T:** NEVER assume ERC-20 balances held by a smart contract remain permanently transferable or immune to third-party freeze.
- **WHEN:** Custodying or pooling blocklistable ERC-20 tokens (such as USDC or USDT) inside a shared smart contract address.
- **WHY:** Token admins (malicious, compromised, or acting under regulatory/extortion pressure) can add the contract address to the blocklist, forbidding all transfers to and from the contract and permanently trapping all funds held there.
- **PROOF:** USDC and USDT enforce contract-level admin-controlled address blocklists; demonstrated in BlockList.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-024` — erc20_blocklists (`PRIMARY`)
- **DON'T:** NEVER assume a compliant smart contract is safe from blocklisting just because the protocol itself avoids sanctioned activity.
- **WHEN:** Operating permissionless pools (e.g., Uniswap LPs) or multi-user contracts holding blocklistable tokens like USDC or USDT.
- **WHY:** Regulatory action targeting a single participant (e.g., one Uniswap LP) or an extortion attempt against users can prompt the token owner to blocklist the entire pool contract address, freezing every honest user's funds simultaneously.
- **PROOF:** d-xo/weird-erc20 notes USDC/USDT blocklisting can be triggered by regulatory action against a single user (such as a Uniswap LP) or extortion against contract users (BlockList.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-025` — erc20_decimals_arithmetic (`PRIMARY`)
- **DON'T:** DO NOT assume ERC-20 tokens have at most 18 decimals or perform unguarded 10**decimals / 18-decimal normalization arithmetic.
- **WHEN:** Integrating arbitrary ERC-20 tokens and scaling balances, prices, or rates using token decimals().
- **WHY:** Tokens with more than 18 decimals (e.g., 24 decimals) exceed expected scaling ranges and trigger unexpected arithmetic overflows and reverts, causing contract liveness failures.
- **PROOF:** YAM-V2 uses 24 decimals (illustrated in weird-erc20's HighDecimals.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-026` — erc20_decimals_precision (`PRIMARY`)
- **DON'T:** NEVER assume ERC-20 tokens use 18 decimals or perform unscaled integer division without accounting for low decimals().
- **WHEN:** Computing ratios, exchange rates, fees, or share amounts in integer arithmetic with low-decimal ERC-20 tokens (e.g., USDC at 6 decimals or Gemini USD at 2 decimals).
- **WHY:** Low decimal granularity leaves tiny integer representations per unit of value, causing Solidity integer division and rounding truncation to produce much larger than expected precision loss.
- **PROOF:** USDC uses 6 decimals and Gemini USD (0x056Fd409E1d7A124BD7017459dFEa2F387b6d5Cd) uses only 2 decimals; documented in LowDecimals.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-027` — erc20_fee_on_transfer (`PRIMARY`)
- **DON'T:** NEVER credit a depositor or update pool invariants using the nominal amount argument passed to transferFrom or transfer without measuring actual pre- and post-transfer balanceOf deltas.
- **WHEN:** When accounting for incoming ERC-20 transfers in AMMs, vaults, or escrow contracts—even when integrating tokens that currently charge zero transfer fees.
- **WHY:** Fee-on-transfer tokens (e.g., STA, PAXG) deduct a fee during transfer so the recipient receives less than the requested amount, and major tokens like USDT and USDC can activate transfer fees in the future; trusting the nominal amount inflates internal balance accounting relative to real holdings and lets attackers drain pool reserves.
- **PROOF:** The STA token's transfer fee was exploited to drain $500k from multiple Balancer pools (modeled by TransferFee.sol in d-xo/weird-erc20), while USDT and USDC retain the ability to enable fees in the future. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-028` — erc20_flash_mint (`PRIMARY`)
- **DON'T:** NEVER assume ERC20.totalSupply() has a realistic upper bound below type(uint256).max during a single transaction.
- **WHEN:** Reading totalSupply() or performing supply-dependent calculations inside a transaction that can interact with flash-mintable tokens like DAI.
- **WHY:** A flash-mintable token allows anyone to mint up to type(uint256).max tokens for the duration of a single transaction as long as they are returned by transaction end, temporarily inflating totalSupply() to type(uint256).max.
- **PROOF:** DAI supports MakerDAO's flash-mint module, allowing flash mints up to max uint256 within one transaction. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-029` — erc20_flash_mint (`PRIMARY`)
- **DON'T:** NEVER assume tokens lent or present mid-transaction existed in circulating supply before the start of the transaction.
- **WHEN:** Designing protocols whose security or liquidity assumptions rely on flash loans being bounded by pre-existing token supply.
- **WHY:** Unlike standard flash loans, flash minting creates tokens out of thin air for the transaction's duration and only requires repayment by the end of the transaction, bypassing any cap imposed by pre-transaction circulating supply.
- **PROOF:** MakerDAO's DAI flash-mint module mints new tokens on demand for one transaction without requiring pre-existing tokens. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-030` — erc20_max_approval_capping (`PRIMARY`)
- **DON'T:** DO NOT assume calling approve(spender, type(uint256).max) stores type(uint256).max in the token's allowances mapping.
- **WHEN:** Granting max uint256 approval and subsequently asserting allowance(owner, spender) == type(uint256).max.
- **WHY:** Special-case logic converts uint256(-1) to type(uint96).max, so systems expecting the stored allowance to equal the uint256(-1) input fail allowance checks or invariant comparisons.
- **PROOF:** UNI and COMP special-case uint256(-1) in approve() to write type(uint96).max into the allowances mapping (Uint96.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-031` — erc20_max_uint_partial_transfer (`PRIMARY`)
- **DON'T:** NEVER credit a user in contract storage with the caller-supplied amount argument passed to transferFrom without measuring the actual balance received.
- **WHEN:** Depositing into vault-type contracts where a user can pass amount == type(uint256).max to a token transfer function.
- **WHY:** The token transfers only the user's balance while returning without revert, causing contracts that credit the nominal amount argument in storage to mint or credit up to type(uint256).max for a small balance.
- **PROOF:** cUSDCv3 special-cases amount == type(uint256).max in transfer functions to transfer only the sender's actual balance rather than type(uint256).max. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-032` — erc20_metadata_abi (`PRIMARY`)
- **DON'T:** DO NOT decode ERC-20 name() or symbol() metadata strictly as ABI string types.
- **WHEN:** Reading ERC-20 name() or symbol() metadata on-chain or off-chain via standard ERC-20 string ABI interfaces.
- **WHY:** Tokens encoding name or symbol as fixed-width bytes32 instead of dynamic string violate the ERC-20 string ABI expectation and cause ABI decoding failures when consumed as strings.
- **PROOF:** MakerDAO's MKR token (0x9f8f72aa9304c8b593d555f12ef6589cc3a579a2) returns bytes32 for name and symbol (Bytes32Metadata.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-033` — erc20_multi_address_proxies (`PRIMARY`)
- **DON'T:** NEVER guard pool reserves in rescueFunds or asset-exclusion logic with a single-address mapping check like require(!isPoolToken[token]).
- **WHEN:** Exposing a token-recovery function (e.g., rescueFunds) or asset-gating check on contracts holding proxied ERC-20 tokens that expose multiple contract addresses.
- **WHY:** A proxied token with multiple addresses shares the same underlying balances across aliases, so checking !isPoolToken[token] only blocks the registered address and allows an owner or caller to pass an unregistered alias address of the pool token and drain the entire pool.
- **PROOF:** Proxied.sol shows an owner calling rescueFunds with a secondary proxy address of a pool token to bypass require(!isPoolToken[token]) and steal all pool funds. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-034` — erc20_pausable (`PRIMARY`)
- **DON'T:** NEVER rely on ERC-20 transfers being unconditionally available without admin-halt risk in settlement or withdrawal paths.
- **WHEN:** Integrating pausable ERC-20 tokens (such as BNB or ZIL) into smart contracts that require guaranteed transfer liveness.
- **WHY:** A malicious or compromised token admin can invoke the contract's pause switch at any time, halting all token transfers and locking or disrupting downstream contract operations.
- **PROOF:** BNB and ZIL include admin-controlled pause functionality; documented in Pausable.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-035` — erc20_permit_interface (`PRIMARY`)
- **DON'T:** DO NOT assume any ERC-20 token exposing permit() implements the EIP-2612 signature and parameter layout.
- **WHEN:** Calling permit() directly on arbitrary ERC-20 tokens using EIP-2612 parameters (owner, spender, value, deadline, v, r, s).
- **WHY:** Tokens with DAI-style permit signatures use incompatible function signatures and semantics, causing EIP-2612 permit calls to fail or execute unintended behavior unless routed through an adapter like Permit2.
- **PROOF:** DAI, RAI, GLM, STAKE, CHAI, HAKKA, USDFL, and HNY implement a non-EIP-2612 DAI-like permit() function (DaiPermit.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-036` — erc20_phantom_permit_fallback (`PRIMARY`)
- **DON'T:** NEVER rely on token.permit() reverting when a token does not support permit() before executing subsequent approval-dependent logic.
- **WHEN:** Calling permit() on an untrusted or arbitrary ERC-20 address that may have a permissive fallback function and no native permit implementation.
- **WHY:** If the token does not revert on an unrecognized permit() selector, the call completes as a silent no-op and execution continues to subsequent contract logic without the expected signature verification or state change.
- **PROOF:** Tokens lacking permit() can accept the call without reverting (phantom function / no-op), allowing later lines of code to execute unexpectedly. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-037` — erc20_rebasing_and_external_balance_changes (`PRIMARY`)
- **DON'T:** NEVER rely on cached internal token reserve variables without atomic synchronization when holding rebasing, airdrop-accruing, or externally mintable/burnable ERC-20 tokens.
- **WHEN:** When building smart contract systems like Uniswap V2 or Balancer pools that store token balances in contract storage rather than reading balanceOf directly on every calculation.
- **WHY:** Tokens such as Ampleforth (rebasing), Compound-style governance airdrop tokens, and mintable/burnable tokens change a contract's underlying balance outside of transfer/transferFrom calls, causing cached reserves to go stale and misprice trades or misallocate liquidity unless atomically updated.
- **PROOF:** Ampleforth rebases modify pool token balances externally, requiring supported Uniswap and Balancer pools to be special-cased so their cached balances are atomically updated during the rebase procedure. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-038` — erc20_reentrancy (`PRIMARY`)
- **DON'T:** NEVER update protocol accounting state after calling ERC-20 transfer or transferFrom, nor assume token transfers cannot trigger reentrant callbacks.
- **WHEN:** When writing Solidity smart contracts (such as AMM pools or lending protocols) that accept arbitrary ERC-20-compatible tokens including ERC-777 tokens.
- **WHY:** Tokens implementing transfer hooks (such as ERC-777) invoke external callbacks on the sender or recipient during transfer execution, allowing an attacker to reenter the calling contract before state variables or balances are finalized and repeatedly borrow, swap, or withdraw against stale state.
- **PROOF:** Reentrant ERC-777 token transfers (demonstrated by Reentrant.sol in d-xo/weird-erc20) were exploited in the wild to drain both the imBTC Uniswap pool and lendf.me. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-039` — erc20_return_value_handling (`PRIMARY`)
- **DON'T:** NEVER invoke ERC-20 transfer, transferFrom, or approve without wrapping the call to check the boolean return value (e.g., via require or SafeERC20).
- **WHEN:** Calling ERC-20 transfer, transferFrom, or approve in Solidity contracts that assume failed calls revert.
- **WHY:** Tokens that return false rather than reverting leave execution continuing silently after a failed transfer, allowing callers that ignore the return bool to proceed as if balances moved.
- **PROOF:** ZRX (0xe41d2489571d322189246dafa5ebde1f4699f498) and EURS (0xdb25f211ab05b1c97d595516f45794528a807ad8) return false on failure instead of reverting (NoRevert.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-040` — erc20_return_values (`PRIMARY`)
- **DON'T:** DO NOT assume a Uniswap-V2-style safeTransfer wrapper makes a contract universally compatible with every deployed ERC-20 token's return-value behavior.
- **WHEN:** When designing permissionless smart contracts that rely on safe-transfer return-value checks (requiring empty return data or decoded true) to support pathological real-world ERC-20 tokens.
- **WHY:** Some pathological tokens declare a bool return type in their ABI and successfully execute the token transfer while explicitly returning false; any safe-transfer wrapper that reverts when a decoded bool equals false will reject valid transfers, making universal return-value handling impossible.
- **PROOF:** Tether Gold (0x4922a015c4407f87432b179bb209e125432e4a2a) declares a bool return value and returns false even when transfers succeed (modeled by ReturnsFalse.sol in d-xo/weird-erc20). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-041` — erc20_transfers (`PRIMARY`)
- **DON'T:** NEVER invoke transfer(to, 0) or transferFrom(from, to, 0) without guarding for amount > 0 when supporting arbitrary ERC-20 tokens.
- **WHEN:** Executing fee transfers, reward distributions, or settlement sweeps where the computed token amount can evaluate to 0 on tokens like LEND.
- **WHY:** Tokens such as LEND revert when transfer or transferFrom is called with amount == 0, turning what the caller expects to be a zero-value no-op into a full transaction revert.
- **PROOF:** LEND reverts on zero-value token transfers; documented in RevertZero.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-042` — erc20_uint96_bounds (`PRIMARY`)
- **DON'T:** DO NOT pass amounts larger than type(uint96).max to ERC-20 approve() or transfer() on arbitrary tokens.
- **WHEN:** Approving or transferring large uint256 values (between 2^96 and 2^256 - 2) on governance/compound-style ERC-20 tokens.
- **WHY:** Tokens storing balances or allowances in uint96 revert whenever an approve or transfer amount exceeds type(uint96).max, causing unexpected transaction failures.
- **PROOF:** UNI and COMP revert if the value passed to approve or transfer exceeds uint96 (Uint96.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-043` — erc20_upgradability (`PRIMARY`)
- **DON'T:** NEVER assume an ERC-20 token's implementation logic or transfer semantics are immutable once integrated.
- **WHEN:** Integrating upgradable ERC-20 tokens (such as USDC or USDT) into smart contracts that depend on fixed token invariants.
- **WHY:** Token owners can push arbitrary logic upgrades at any point in time, altering token semantics and silently breaking downstream contracts that depend on past behavior.
- **PROOF:** USDC and USDT are upgradable ERC-20 tokens whose owners can modify token logic at any time; documented in Upgradable.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-044` — erc20_upgradability (`PRIMARY`)
- **DON'T:** DO NOT integrate upgradable ERC-20 tokens into protocol adapters without upgrade-detection logic that freezes interactions upon an upgrade.
- **WHEN:** Building DeFi adapters, vaults, or join contracts that hold or process upgradable ERC-20 tokens (e.g., USDC, USDT, TUSD).
- **WHY:** Without automated upgrade detection and circuit-breaker freezing, the protocol continues executing against modified token rules immediately after an owner upgrade, exposing protocol accounting or funds to semantic mismatches.
- **PROOF:** MakerDAO's TUSD adapter in dss-deploy/src/join.sol#L321 implements upgrade-detection freeze logic, and Upgradable.sol demonstrates the risk. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-045` — erc20_zero_address_transfers (`PRIMARY`)
- **DON'T:** NEVER burn ERC-20 tokens by calling transfer(address(0), amount) or transferFrom(src, address(0), amount).
- **WHEN:** Attempting to permanently remove tokens from circulation by sending them to the zero address.
- **WHY:** Standard-derived tokens such as OpenZeppelin ERC-20 reject address(0) as a recipient and revert, breaking protocols that rely on zero-address transfers for token burning.
- **PROOF:** OpenZeppelin ERC-20 implementations explicitly revert on transfers to address(0) (RevertToZero.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-046` — erc_callback_reentrancy (`PRIMARY`)
- **DON'T:** NEVER assume rule-based reentrancy detectors cover reentrancy triggered via ERC token hooks or custom user-defined interfaces.
- **WHEN:** When protocols accept arbitrary ERC token transfers or invoke user-defined external interfaces.
- **WHY:** Rule-based scanners check narrow Ether-transfer idioms and miss 88%+ of real victim contracts exploited through token callbacks and custom interfaces.
- **PROOF:** BlockWatchdog bytecode scan of 421,889 Ethereum contracts (arXiv:2403.19112v1), uncovering 159 victim contracts (~908.6M USD stolen) where existing tools flagged only 18. ([source](http://arxiv.org/abs/2403.19112v1))

### `DEFI-047` — ether_accounting (`PRIMARY`)
- **DON'T:** NEVER assume a contract's Ether balance (`this.balance`) can only increase through its `payable` functions or rely on exact balance-equality invariants.
- **WHEN:** When contract logic, accounting, or migration checks depend on `this.balance` matching tracked deposits or assume Ether reception can be blocked.
- **WHY:** There is no EVM mechanism to block Ether reception: an attacker can fund a helper contract and call `suicide(target)` / `selfdestruct(target)`, forcibly transferring Ether to `target` without triggering its fallback or executing any code.
- **PROOF:** MyAdvancedToken in coin.sol#L145 (forced_ether_reception): forced Ether sent via `suicide(target)` breaks balance assumptions and prevents the owner from migrating the contract. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/forced_ether_reception/README.md))

### `DEFI-048` — evm_compiler_miscompilation (`PRIMARY`)
- **DON'T:** Do not rely solely on crash/robustness fuzzing or cross-configuration differential oracles to validate EVM smart-contract compilers (solc, solx, vyper) against miscompilations.
- **WHEN:** Testing or auditing EVM smart-contract compilers on contracts that manage high-value unpatchable assets and exercise storage, data locations, control flow, contract calls, or inline assembly.
- **WHY:** Miscompilations succeed compilation without crashing while altering bytecode semantics relative to source semantics, and differential oracles fail when compiler configurations cannot be cleanly matched or analyzers lack compiler-specific support.
- **PROOF:** In "Soliduzz: Finding Miscompilations in Smart-Contract Compilers with Assertion-Driven Equivalence Oracles", compiling self-checking product programs that lift equivalent expressions across EVM storage, data locations, control flow, contract interactions, and inline assembly exposed 24 compiler bugs across solc, solx, and vyper (6 silent miscompilations, 17 ICEs, 1 hang) plus 5 analysis-tool bugs. ([source](http://arxiv.org/abs/2610.18165v1))

### `DEFI-049` — evm_gas_optimization (`PRIMARY`)
- **DON'T:** Do NOT assume the Solidity compiler automatically constant-folds or optimizes out trivial constant arithmetic expressions in emitted EVM bytecode.
- **WHEN:** Auditing or gas-optimizing Solidity contracts containing constant expressions such as exponentiation with a zero exponent.
- **WHY:** Solc leaves unoptimized low-level opcodes in the compiled EVM bytecode instead of folding constants at compile time, directly increasing execution gas costs paid by users since gas scales with opcode count and type.
- **PROOF:** Ryan Stortz's EVM-to-IR bytecode lifter (presented in Trail of Bits "Anatomy of an Unsafe Smart Contract Programming Language") revealing compiled EVM bytecode executing exponentiation of two constants where the exponent is zero. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-050` — external_calls (`PRIMARY`)
- **DON'T:** NEVER call `address.send()` without checking its boolean return value (use `address.transfer()` or validate the return value explicitly).
- **WHEN:** When sending Ether to external user or contract addresses using Solidity's low-level `address.send()`.
- **WHY:** Unlike `transfer()`, `address.send()` does not throw an exception on failure (such as a recipient fallback intentionally running out of gas) and instead silently returns `false`, causing the calling contract to proceed as if the Ether transfer succeeded.
- **PROOF:** King of the Ether (`KingOfTheEtherThrone.sol#L100,L107,L120,L161`): unchecked `address.send()` calls silently failed when recipient contracts ran out of gas, causing permanent loss of refunds for users (unchecked_external_call). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/unchecked_external_call/README.md))

### `DEFI-051` — flash_swap_callbacks (`PRIMARY`)
- **DON'T:** NEVER execute repayments or spend contract balances inside a flash-swap callback (`pancakeCall`) without verifying both `msg.sender` and the swap initiator.
- **WHEN:** Whenever a contract implements `pancakeCall` or equivalent AMM flash-swap hooks while holding idle token balances.
- **WHY:** Any external actor can initiate a flash swap targeting the contract, causing the unguarded callback to spend its idle balances to settle the swap.
- **PROOF:** QubitLiquidation exploit (2026-12-29), losing ~2.6K USD via unauthenticated `pancakeCall` repayment. ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-053` — gas_and_dos (`PRIMARY`)
- **DON'T:** NEVER synchronously push an Ether refund to the previous leader/frontrunner inside a function that advances auction or game state (use pull-over-push instead).
- **WHEN:** When an auction or competitive contract must reimburse an outbid leader before recording a new bidder.
- **WHY:** A malicious contract can become the frontrunner and intentionally fail/revert whenever Ether is pushed to it, causing every higher bid's refund attempt to revert and permanently stalling the auction with the attacker as the de facto winner.
- **PROOF:** Insecure auction contract in auction.sol#L4 (denial_of_service): failing the refund call to the current frontrunner blocks all subsequent bids and locks them in as winner. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/denial_of_service/README.md))

### `DEFI-054` — gas_and_dos (`PRIMARY`)
- **DON'T:** NEVER execute bulk Ether `transfer` or external contract calls to multiple users inside a single `for` loop.
- **WHEN:** When distributing payouts, refunds, or state updates across an array of external addresses in one transaction.
- **WHY:** If a single `transfer` or external call to any recipient mid-loop reverts, the entire transaction reverts and all other users in the array are blocked from receiving their funds.
- **PROOF:** Bulk refund vulnerability in list_dos.sol#L3 and the Governmental 1100 ETH jackpot payout lockup (denial_of_service). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/denial_of_service/README.md))

### `DEFI-055` — gas_and_dos (`PRIMARY`)
- **DON'T:** DO NOT iterate over an unbounded, user-growable array in a single `for` loop without multi-block checkpointing (e.g., storing the iterator and breaking via a `while` loop below a gas threshold).
- **WHEN:** When external users can append elements to a dynamically sized storage array that a contract function must iterate through.
- **WHY:** An attacker can spam transactions to bloat the array until iterating over it exceeds the transaction/block gas limit, causing every execution of the loop to run out of gas and revert permanently.
- **PROOF:** Bulk refund DoS in list_dos.sol#L3 where spamming array entries causes the loop to run out of gas and revert (denial_of_service). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/denial_of_service/README.md))

### `DEFI-056` — governance_timelock_controls (`PRIMARY`)
- **DON'T:** Do not allow a governance proposal to be proposed, voted on, and executed within the same block (never omit at least a one-block delay before `execute`).
- **WHEN:** When designing the `propose`, `vote`, and `execute` state transitions of a smart-contract treasury governance module.
- **WHY:** Because a flash loan must be borrowed and repaid inside a single atomic transaction (and therefore within a single block), allowing `execute` in the creation block lets an attacker's callback chain `propose -> vote -> execute -> repay` atomically before the borrowed tokens must be returned.
- **PROOF:** Foundry breakdown "Flash-Loan Governance Takeover — Stealing $182M in ONE Transaction" proves that recording the proposal creation block and rejecting `execute` unless at least one block has elapsed completely defeats the identical `pwn()` flash-loan attack against the 100 ETH treasury. ([source](https://www.youtube.com/watch?v=BS1twmo7BKk))

### `DEFI-057` — honeypots (`PRIMARY`)
- **DON'T:** DO NOT assume an `onlyOwner` modifier protects funds you can claim after calling a public takeover function like `Stake()` without verifying both reference the exact same `owner` storage variable.
- **WHEN:** When interacting with or auditing King-of-the-Hill contracts on mainnet that appear to offer an easy `Stake()` ownership claim followed by `withdraw()`.
- **WHY:** Honeypot contracts exploit Solidity scope/storage tricks so that `Stake()` mutates a different variable than the `owner` variable qualifying the `onlyOwner` modifier on `withdraw()`, permanently locking the victim's deposited ETH.
- **PROOF:** Mainnet King of the Hill (KOTH/) honeypot contracts trap ~0.1 ETH across ~5 transactions on average because `Stake()` reassigns a different variable than the `owner` checked by `onlyOwner` on `withdraw()`. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/honeypots/README.md))

### `DEFI-058` — integer_arithmetic (`PRIMARY`)
- **DON'T:** NEVER perform unchecked `add` or `sub` integer arithmetic on token balances or counters in Solidity without SafeMath or explicit overflow/underflow validation.
- **WHEN:** When modifying balances or integer state variables in Solidity/EVM contexts where arithmetic is not checked by default.
- **WHY:** Unchecked EVM integer addition and subtraction wrap silently modulo 2^256 instead of reverting, allowing a subtraction larger than the current balance (e.g., 5 - 6) to underflow into ~2^256 tokens.
- **PROOF:** interger_overflow_1.sol and ERC-20 underflow attack where a user with 5 tokens spends 6 and wraps around to ~2^256 tokens (integer_overflow). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/integer_overflow/README.md))

### `DEFI-059` — integer_arithmetic (`PRIMARY`)
- **DON'T:** NEVER allow an unsafe `pop` or unchecked length decrement on a Solidity dynamic storage array.
- **WHEN:** When shrinking or popping elements from a dynamic storage array without guarding against length == 0.
- **WHY:** Decrementing the length of an empty dynamic array underflows its length to `2^256 - 1`, granting write access across the contract's entire storage layout so an attacker can corrupt other state variables.
- **PROOF:** 2017 Underhanded Solidity Coding Contest submission by `doughoyte` exploiting an unsafe dynamic array `pop` underflow to overwrite arbitrary contract storage variables (integer_overflow). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/integer_overflow/README.md))

### `DEFI-060` — mempool_frontrunning (`PRIMARY`)
- **DON'T:** NEVER change an existing non-zero ERC-20 allowance directly via `approve(spender, newAmount)` without resetting the allowance to `0` first.
- **WHEN:** When a token holder attempts to reduce or modify a previously granted non-zero ERC-20 `approve` allowance.
- **WHY:** Because pending transactions are visible in the mempool before block inclusion, the spender can frontrun the second `approve` with `transferFrom` for the old allowance (`100`) and then execute a second `transferFrom` for the new allowance (`50`), draining `150` tokens.
- **PROOF:** ERC-20 `approve`/`transferFrom` race condition: when Alice lowers Bob's allowance from 100 to 50, Bob frontruns with `transferFrom(100)` before `approve(50)` mines and then calls `transferFrom(50)` to spend 150 tokens total (race_condition). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/race_condition/README.md))

### `DEFI-061` — mempool_frontrunning (`PRIMARY`)
- **DON'T:** NEVER assume state parameters (such as token prices) observed when submitting a transaction will remain valid when the transaction is mined.
- **WHEN:** When calling state-dependent contract functions (like `buy`) while another party can submit competing transactions (like `changePrice`) before block inclusion.
- **WHY:** There is an execution gap between transaction creation and blockchain acceptance during which an adversary can inspect the pending transaction and submit a higher-priority transaction that alters the contract state before the victim's transaction executes.
- **PROOF:** RaceCondition.sol (`RaceCondition(100, token)`): Alice submits `buy(150)`, and Bob observes it and frontruns with `changePrice(300)` so Alice pays 300 tokens (race_condition). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/race_condition/README.md))

### `DEFI-064` — native_currency_erc20_aliasing (`PRIMARY`)
- **DON'T:** NEVER treat native currency handling (msg.value) and ERC-20 transfer accounting as independent assets on chains where the native currency has an ERC-20 representation.
- **WHEN:** Deploying protocols that interact with both native chain currency and ERC-20 tokens on networks with native-currency ERC-20 wrappers/precompiles.
- **WHY:** Because the ERC-20 contract directly manipulates the same underlying native currency balance, protocols accounting for native ETH/CELO/POL separately from the ERC-20 token suffer double-spending and pool-draining exploits.
- **PROOF:** Celo CELO (0x471EcE3750Da237f93B8E339c536989b8978a438), Polygon POL (0x0000000000000000000000000000000000001010), and zkSync Era ETH (0x000000000000000000000000000000000000800A); caused a critical native-pool draining vulnerability in Uniswap V4 on CELO. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-065` — on_chain_governance_security (`PRIMARY`)
- **DON'T:** Do not compute on-chain governance voting power using a voter's instantaneous ("now") token balance.
- **WHEN:** When implementing token-weighted voting in a smart-contract governance system exposed to uncollateralized flash loans.
- **WHY:** A flash loan lets an attacker borrow an arbitrary majority of tokens for zero collateral within a single transaction; reading current token balances at vote time allows rented one-transaction liquidity to push the vote tally over the majority threshold and authorize a treasury drain.
- **PROOF:** Foundry breakdown "Flash-Loan Governance Takeover — Stealing $182M in ONE Transaction" cites the April 2022 Beanstalk Farms ~$182M exploit and demonstrates in Foundry that counting instantaneous balances lets an attacker borrow a 600,000-token pool, pass a malicious proposal, drain the 100 ETH treasury, and repay with zero starting capital. ([source](https://www.youtube.com/watch?v=BS1twmo7BKk))

### `DEFI-066` — on_chain_randomness (`PRIMARY`)
- **DON'T:** NEVER use block hashes or block timestamps as a source of on-chain randomness in Solidity smart contracts.
- **WHEN:** When building lotteries, games, or any smart contract requiring unpredictable random number generation.
- **WHY:** A malicious miner can modify block headers, introduce additional transactions, and choose not to publish unfavorable blocks to manipulate the resulting block hashes and timestamps.
- **PROOF:** Trail of Bits Not-So-Smart-Contracts bad_randomness lottery example: a miner who bets on whether the current block hash is even can discard mined blocks whose hashes are odd. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/bad_randomness/README.md))

### `DEFI-067` — on_chain_randomness (`PRIMARY`)
- **DON'T:** NEVER generate or store a contract's random number on-chain before all participant entries have been finalized.
- **WHEN:** When a smart contract computes or stores PRNG state on-chain while users can still submit or time entries within the same or subsequent blocks.
- **WHY:** Everything stored in a smart contract is publicly visible and off-chain computers are faster than the blockchain, allowing attackers to inspect state and precalculate the generated number off-chain before the end of the block.
- **PROOF:** Trail of Bits Not-So-Smart-Contracts bad_randomness analysis: off-chain computers outpace block times and can read public contract state to compute the PRNG output before the block ends. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/bad_randomness/README.md))

### `DEFI-068` — on_chain_randomness (`PRIMARY`)
- **DON'T:** DO NOT use a strict all-participant commit-and-reveal hash-XOR scheme to generate on-chain randomness.
- **WHEN:** When collecting hashed secret commits from participants and requiring every participant to reveal their secret before XORing them into a random output.
- **WHY:** Once earlier participants reveal, the last person to reveal can compute how their secret affects the final XOR result and execute a permanent Denial of Service by never submitting their secret.
- **PROOF:** Trail of Bits Not-So-Smart-Contracts bad_randomness commit-and-reveal analysis: once all hashes are committed, the final participant knows the XOR outcome and can permanently halt generation by refusing to reveal. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/bad_randomness/README.md))

### `DEFI-069` — on_chain_randomness (`PRIMARY`)
- **DON'T:** DO NOT allow a commit-and-reveal PRNG contract to proceed without every participant's revealed secret as a workaround for reveal-withholding DoS.
- **WHEN:** When a commit-and-reveal randomness protocol permits advancing and computing the output even if some committed secrets are never revealed.
- **WHY:** An attacker with money riding on the outcome can submit many separate commits and selectively withhold or reveal individual secrets at the end to bias the final XOR result.
- **PROOF:** Trail of Bits Not-So-Smart-Contracts bad_randomness attack scenario: a staked participant submits a large number of commits and reveals only the subset that steers the XOR result in their favor. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/bad_randomness/README.md))

### `DEFI-070` — oracle_and_spot_reserves (`PRIMARY`)
- **DON'T:** NEVER compute token claim, mint, or reward payouts directly from instantaneous AMM pair spot reserves.
- **WHEN:** Inside any single-transaction claim flow exposed to flash-loaned liquidity (e.g., WBNB).
- **WHY:** Flash-loaned capital temporarily skews spot reserves within the same transaction, inflating calculated claim amounts before loan repayment.
- **PROOF:** RUIFinance exploit (2026-12-29), draining ~152K USD (331.4 WBNB from the RUI/WBNB PancakeSwap pair). ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-071` — oracle_callbacks (`PRIMARY`)
- **DON'T:** NEVER leave oracle callback functions (such as Oraclize callbacks) unprotected without authenticating the oracle caller.
- **WHEN:** When an off-chain oracle callback triggers automated on-chain state transitions or DEX rebalances.
- **WHY:** Anyone can invoke the unprotected callback directly, forcing unauthorized rebalances or state updates.
- **PROOF:** Nexus Mutual's Oraclize callback (February 2020) lacked caller verification, letting any external actor trigger a Uniswap rebalance. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/unprotected_function/README.md))

### `DEFI-073` — read_only_reentrancy (`PRIMARY`)
- **DON'T:** NEVER leave `view` or `staticcall`-accessible functions unprotected against dirty intermediate state during mutating calls.
- **WHEN:** When external integrations query `view` functions during an ongoing state transition prior to state finalization.
- **WHY:** Because `staticcall` forbids storage writes, standard state-mutating reentrancy guards skip `view` calls, exposing stale state via Read-Only Reentrancy.
- **PROOF:** Sentinel proxy Read-Only Reentrancy (ROR) analysis across 70 vulnerable contracts (arXiv:2605.25207v1). ([source](http://arxiv.org/abs/2605.25207v1))

### `DEFI-074` — reentrancy (`PRIMARY`)
- **DON'T:** NEVER update user balance mappings or bookkeeping state variables after transferring Ether or execution control via `call.value` / external calls.
- **WHEN:** When implementing `withdraw` or any contract function that transfers Ether to an external address and updates internal balance state.
- **WHY:** Transferring Ether invokes the recipient contract's fallback function, handing execution control back to the attacker who can recursively call `withdraw` while their stored balance remains unreduced, draining funds repeatedly before the state update runs.
- **PROOF:** The DAO hack, SpankChain hack, and `ReentrancyExploit.sol#L26-L33`, where a malicious fallback function re-enters `withdraw` before the caller's balance is decremented (reentrancy). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/reentrancy/README.md))

### `DEFI-075` — reentrancy_and_accounting (`PRIMARY`)
- **DON'T:** NEVER perform external transfers in a staking `withdraw` function before updating user reward/stake state, or derive payouts from raw contract token balances.
- **WHEN:** When staking rewards scale with live contract WBNB balance and `withdraw` invokes external callbacks before state finalization.
- **WHY:** Sending WBNB inflates the payout basis while reentering `withdraw` before balance deduction lets an attacker claim the inflated reward multiple times.
- **PROOF:** RootNFTStaking exploit (2026-12-14), repeating inflated reward withdrawals by sending in WBNB and reentering `withdraw`. ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-079` — smart_contract_static_analysis (`PRIMARY`)
- **DON'T:** Do NOT rely on the official Solidity grammar, documentation, or source-level AST alone when building smart-contract security or static-analysis tools.
- **WHEN:** Developing static analyzers, linters, or security verification tools targeting Solidity smart contracts.
- **WHY:** The Solidity compiler (solc) accepts language constructs explicitly forbidden by the official grammar and documentation and emits EVM bytecode for them, making the compiler—not the spec or source syntax—the sole canonical definition of on-chain execution.
- **PROOF:** Trail of Bits talk "Anatomy of an Unsafe Smart Contract Programming Language" demonstrating a struct containing a function pointer that violates the official Solidity grammar and documentation yet compiles cleanly to EVM bytecode. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-080` — solidity_inheritance_scoping (`PRIMARY`)
- **DON'T:** NEVER shadow an outer-scope or inherited state variable name (such as owner) inside a derived contract, method, or inner block in Solidity.
- **WHEN:** When declaring variables in inherited Solidity contracts or inner scopes that match parent state variable names.
- **WHY:** Inner declarations shadow the parent storage variable, breaking privileged checks like selfdestruct while compiler warnings fail on known patterns.
- **PROOF:** In inherited_state.sol, variable shadowing blocks the owner of contract C from executing selfdestruct; Solidity compiler issues #973 and #2563 document warning gaps. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/variable%20shadowing/README.md))

### `DEFI-081` — solidity_operator_precedence (`PRIMARY`)
- **DON'T:** Do not assume Solidity operator precedence matches JavaScript, C, or other mainstream programming languages.
- **WHEN:** Writing or auditing compound expressions and conditionals in Solidity without explicit parenthesization.
- **WHY:** Despite borrowing JavaScript-style syntax, Solidity defines non-standard operator precedence rules that silently invert evaluation order compared to mainstream languages, routing contract execution into unintended code paths.
- **PROOF:** Trail of Bits ("Anatomy of an Unsafe Smart Contract Programming Language") demonstrates a multi-operator branching expression where nearly all major languages enter case 1 while Solidity evaluates into case 2 due to divergent operator precedence. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-082` — solidity_type_inference_overflow (`PRIMARY`)
- **DON'T:** Do not declare a Solidity loop counter using JavaScript-style `var` initialized to `0` (`for (var i = 0; i < arr.length; i++)`) when iterating over arrays or bounds that can exceed 255 elements.
- **WHEN:** Iterating in Solidity with `var i = 0` against a `uint256` array length or bound >= 256 (e.g., targeting element 1337).
- **WHY:** Because Solidity lacks lookahead type inference across the `uint256` loop condition, the compiler assigns `i` the smallest type that fits literal `0` (`uint8`, max 255), causing `i` to silently overflow back to `0` at 256 and trap the contract in an infinite loop.
- **PROOF:** Trail of Bits ("Anatomy of an Unsafe Smart Contract Programming Language") traces `for (var i = 0; ...)` reading `foo[1337]`, showing the Solidity compiler types `i` as `uint8` from literal `0`, causing silent wrap-around to 0 every 256 iterations. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-083` — solidity_type_safety (`PRIMARY`)
- **DON'T:** Do NOT assume smart-contract code that compiles cleanly under Solidity is type-safe or free of compile-time-detectable errors.
- **WHEN:** Deploying or interacting with Solidity smart contracts on an EVM blockchain without independent bytecode/IR verification.
- **WHY:** The Solidity compiler omits compile-time type checks on defective code and deploys it on-chain anyway, forcing users who interact with the contract to pay real gas fees to miners to execute flawed logic.
- **PROOF:** Master's thesis by Matteo de Pierre (cited in Trail of Bits "Anatomy of an Unsafe Smart Contract Programming Language") evaluating Solidity type safety and showing the compiler frequently emits bytecode containing errors that should have failed at compile time. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-084` — spot_oracle_manipulation (`PRIMARY`)
- **DON'T:** NEVER use an Algebra DEX spot price as an on-chain valuation oracle without manipulation resistance.
- **WHEN:** When protocol pricing or collateral valuation reads instantaneous Algebra pool spot state within a single transaction.
- **WHY:** Single-block DEX spot prices can be shifted atomically with temporary capital, corrupting downstream protocol accounting.
- **PROOF:** WhalebitOracleManipulation incident (2026-03-31) exploiting an Algebra spot-price oracle. ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-086` — zkvm_rollups_verification (`PRIMARY`)
- **DON'T:** Do NOT treat manual security audits alone as sufficient assurance against soundness or completeness bugs in production Rust zkVMs powering rollups or dApps.
- **WHEN:** General-purpose zkVMs executing Rust programs to generate succinct cryptographic proofs for decentralized applications and blockchain rollups.
- **WHY:** Complex constraint systems and execution semantics create subtle edge cases where invalid executions pass verification (soundness failure) or valid executions fail (completeness failure) that human auditors miss without automated systematic testing.
- **PROOF:** "Arguzz: Testing zkVMs for Soundness and Completeness Bugs" evaluated six production zkVMs (RISC Zero, Nexus, Jolt, SP1, OpenVM, and Pico) and discovered 11 bugs across three of them—including a $50,000 bounty bug in RISC Zero—despite prior audits. ([source](http://arxiv.org/abs/2509.10819v1))

### `DEFI-105` — solidity_external_call_before_state_update (`PRIMARY`)
- **DON'T:** NEVER execute an ETH transfer or external contract call before updating internal user balance and accounting state.
- **WHEN:** When implementing withdrawal, reward-splitting, or redemption functions in Solidity/EVM smart contracts that send ETH or invoke external recipients.
- **WHY:** An external recipient contract's fallback or receive hook executes synchronously in the same call frame and can recursively re-enter the calling function before balances are decremented, draining funds repeatedly against the stale balance.
- **PROOF:** The DAO Hack (2016-06-17): attacker intermediary contract 0xc0ee9db1... recursively called splitDAO() in tx 0x0ec3f248... (10 repeated Transfer events of ~258 ETH each in a single tx) before parent balance updates, draining ~3.6M ETH (~$55.7M). ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20160617-TheDAO.json))

### `DEFI-106` — delegatecall_proxy_unprotected_initializer (`PRIMARY`)
- **DON'T:** NEVER leave an extracted constructor/initializer function unguarded or publicly callable on a delegatecall library used by proxy wallets.
- **WHEN:** When thin proxy contracts forward unmatched calls via delegatecall to a shared logic/library contract that exposes initialization functions.
- **WHY:** Because delegatecall executes library bytecode inside the proxy's own storage context, any caller can invoke the unprotected initializer through the proxy and overwrite critical storage slots such as owner arrays (m_owners) and signature thresholds (m_required).
- **PROOF:** Parity Multisig Wallet Hack (2017-07-19): shared WalletLibrary (0x863df6bf...) exposed initWallet() with no access control, allowing an attacker to overwrite m_owners and m_required via delegatecall and drain 153,037 ETH (~$30M) from Edgeless Casino, Swarm City, and aeternity. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20170719-ParityMultisig.json))

### `DEFI-107` — delegatecall_library_uninitialized_selfdestruct (`PRIMARY`)
- **DON'T:** NEVER deploy a shared delegatecall implementation/library contract with an uninitialized owner or reachable selfdestruct path.
- **WHEN:** When multiple proxy contracts depend on a single shared library contract (EIP-897 / delegatecall pattern) for their execution logic.
- **WHY:** Anyone can call the uninitialized initializer directly on the library contract itself to become its owner and then invoke selfdestruct, erasing the library's runtime bytecode on-chain and permanently bricking every proxy that delegates to it.
- **PROOF:** Parity Multisig Wallet Library Self-Destruct (2017-11-06): user devops199 called initWallet() directly on the uninitialized library (block 4501736) and then kill() (block 4501969), permanently freezing 513,774.16 ETH (~$152.5M) across 587 dependent wallets. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20171106-Parity.json))

### `DEFI-108` — vault_share_spot_amm_oracle_pricing (`PRIMARY`)
- **DON'T:** NEVER price vault deposits, withdrawals, or share mint/burn ratios directly from manipulable spot AMM pool reserves or single-source spot prices.
- **WHEN:** When a yield vault or lending protocol computes share values on-chain during deposit/withdraw transactions that can be bundled with flash loans.
- **WHY:** An attacker can borrow massive liquidity via flash loan in the same transaction to skew AMM pool ratios, deposit or withdraw at the distorted vault share price, reverse the AMM swap, and extract the price discrepancy.
- **PROOF:** Harvest Finance Flash Loan Attack (2020-10-26): attacker flash-loaned 50M USDT from Uniswap V2 per cycle across 15 txs to skew Curve Y pool stablecoin ratios and exploit fUSDC/fUSDT vault share pricing, draining $24M gross ($21.7M net). ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20201026-HarvestFinance.json))

### `DEFI-109` — erc777_transfer_hook_cross_reentrancy (`PRIMARY`)
- **DON'T:** NEVER omit cross-function reentrancy guards on lending borrow/lend/liquidate paths when supporting ERC-777 or ERC-1820 hook-enabled tokens.
- **WHEN:** When a lending market lists or transfers any token implementing pre-transfer or post-transfer callbacks (such as ERC-777/ERC-1820 _callPreTransferHooks).
- **WHY:** During token transfer inside a borrow() call, the ERC-777/ERC-1820 hook hands execution control to the attacker before the market updates debt accounting, allowing the attacker to re-enter borrow() with stale state and borrow twice against the same collateral.
- **PROOF:** Cream Finance Reentrancy Attack (2021-08-30): attacker used 500 WETH dYdX flash loans and AMP token (0xff208177...) _callPreTransferHooks to re-enter Cream's unprotected borrow() across 17 txs, stealing ~6,000 ETH (~$18.8M) and 418,311,571 AMP. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20210830-CreamFinance.json))

### `DEFI-110` — permissionless_fake_market_sy_registration (`PRIMARY`)
- **DON'T:** NEVER allow permissionless or unverified external market/yield-wrapper contracts as inputs to shared staking and reward-harvesting accounting.
- **WHEN:** When a yield optimizer wraps third-party markets (such as Pendle Standardized Yield tokens) and credits pool LP/reward tokens based on market contract calls.
- **WHY:** An attacker can deploy a counterfeit market and malicious SY contract mimicking legitimate yield-bearing tokens, deposit it to mint protocol LPT/PRT, and inject arbitrary callback code into reward-harvesting execution paths.
- **PROOF:** Penpie Reentrancy Exploit (2024-09-03): attacker created fake Pendle markets using malicious Standardized Yield (SY) contracts, minted LPT/PRT, and passed the fake market into PendleStaking.batchHarvestMarketRewards(), enabling ~$27M theft across Ethereum and Arbitrum. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20240903-Penpie.json))

### `DEFI-111` — reward_harvest_deposit_reentrancy_guard (`PRIMARY`)
- **DON'T:** NEVER leave reward-harvesting functions unguarded against re-entry into deposit or balance-accounting flows when invoking external reward-redemption callbacks.
- **WHEN:** When batchHarvest or reward-claiming functions make external calls to underlying markets/tokens while reading or mutating pool balances used by deposit().
- **WHY:** During the external reward-redemption callback inside batchHarvest, the attacker re-enters deposit() while internal accounting is mid-harvest, temporarily inflating the protocol's tracked balance and extracting excess assets.
- **PROOF:** Penpie Reentrancy Exploit (2024-09-03): PendleStaking.batchHarvestMarketRewards() lacked a reentrancy guard, letting the attacker re-enter the deposit flow during the reward redemption callback to inflate Penpie's balance and drain ~$27M. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20240903-Penpie.json))

### `DEFI-112` — low_threshold_multisig_untimelocked_proxy_upgrade (`PRIMARY`)
- **DON'T:** NEVER allow a low-threshold multisig (such as 3-of-11) to execute immediate, untimelocked proxy implementation upgrades or Pool Provider ownership transfers.
- **WHEN:** When a multi-chain lending protocol governs upgradeable pool proxies and admin ownership across chains via a single multisig configuration.
- **WHY:** Compromising just the minimum quorum of signers (3 of 11) grants instantaneous administrative control to swap pool implementations to pre-deployed malicious contracts across every chain simultaneously before monitoring or users can exit.
- **PROOF:** Radiant Capital - Rekt II (2024-10-16): attackers compromised at least 3 of 11 multisig signers, transferred Pool Provider ownership to malicious contracts, upgraded lending pool proxies simultaneously on Arbitrum and BSC, and drained over $53M. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20241016-RadiantCapital.json))

### `DEFI-113` — unbacked_bridge_mint_collateral_isolation (`PRIMARY`)
- **DON'T:** NEVER allow a bridge/mint role (such as BRIDGE_ROLE mintUnbacked) to mint unbacked receipt/collateral tokens without hard per-asset mint caps and collateral isolation.
- **WHEN:** When an Aave-forked or pooled lending protocol exposes mintUnbacked() to mint pTokens/aTokens that serve as valid borrow collateral against shared real reserves.
- **WHY:** Once an attacker gains BRIDGE_ROLE (or compromises the key holding it), they can mint millions of unbacked pTokens out of thin air and immediately borrow out every real asset in the lending pools, turning an isolated mint privilege into total TVL insolvency.
- **PROOF:** Purrlend Exploit (2026-04-25): attacker granted themselves BRIDGE_ROLE, minted ~2,000,000 pUSDm and ~4,850,000 pUSDC via mintUnbacked, and borrowed real assets against the unbacked pToken collateral to drain ~$1.52M across HyperEVM and MegaETH. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260425-Purrlend.json))

### `DEFI-114` — multichain_safe_acl_role_escalation (`PRIMARY`)
- **DON'T:** NEVER reuse the same low-threshold (2/3) multisig wallet with instant, untimelocked ACLManager role-granting power across multiple chain deployments.
- **WHEN:** When deploying an EVM lending protocol across multiple chains (e.g., HyperEVM and MegaETH) controlled by Gnosis Safe multisigs and an ACLManager.
- **WHY:** A single 2-of-3 Safe compromise lets the attacker replay Safe execTransaction calls on every chain within minutes, granting arbitrary admin and minting roles to an attacker EOA without any timelock delay for defenders to pause or revoke.
- **PROOF:** Purrlend Exploit (2026-04-25): compromise of the team's 2/3 Gnosis Safe (0x4c2444d8...) allowed Safe execTransaction RoleGranted escalations on ACLManager on both HyperEVM (01:20 UTC) and MegaETH (01:39 UTC), draining $1.2M and $325K respectively. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260425-Purrlend.json))

### `DEFI-115` — unsigned_integer_underflow_fee_credit (`PRIMARY`)
- **DON'T:** NEVER compute fees or rebates in unsigned integer arithmetic (such as Move u256) without clamping or rejecting negative intermediate values before crediting collateral.
- **WHEN:** When perpetuals or clearing-house fee accounting allows order parameters (e.g., integrator fees or rebates) to produce a negative net fee expression.
- **WHY:** An unchecked unsigned subtraction underflows to near the type maximum (~1.15×10^77 for u256), and if the collateral module treats that value as a positive fee credit, a tiny deposit inflates into astronomical withdrawable collateral.
- **PROOF:** AftermathFi Perpetuals Negative Fee Exploit (2026-04-29): negative integrator fee calculation underflowed unsigned u256 to ~1.15×10^77, inflating 100 USDC deposits per position across 14 Sui txs to drain 1,141,052.06 USDC. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260429-AftermathFi.json))

### `DEFI-116` — raw_calldata_trailing_bytes_approval_drain (`PRIMARY`)
- **DON'T:** NEVER parse custom packed calldata in low-level EVM routers (Huff/assembly) without enforcing exact calldata length bounds and preventing trailing bytes from aliasing settlement addresses.
- **WHEN:** When a gas-optimized DEX router holds ERC-20 user approvals and decodes dynamic swap routes and settlement transferFrom parameters from raw calldata.
- **WHY:** If the parser reads past the intended route payload or does not reject/isolate trailing bytes, an attacker can append arbitrary bytes that get reinterpreted as the transferFrom source address during settlement, draining any victim's ERC-20 allowance granted to the router.
- **PROOF:** Ekubo Protocol HuffRouter Exploit (2026-05-05): attacker appended trailing calldata bytes reinterpreted as transferFrom addresses during settlement across 85 iterations of 0.2 WBTC in a single block (tx 0x770bc9...), draining ~$1.42M across Ethereum and Arbitrum. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260505-EkuboProtocol.json))

### `DEFI-117` — synthetic_asset_unbounded_mint (`PRIMARY`)
- **DON'T:** NEVER deploy a synthetic or bridged asset contract whose admin role can invoke minting via a single-signature key without a timelock, hard supply cap, and per-window rate limit.
- **WHEN:** When operating an EVM synthetic or wrapped asset (e.g., eBTC) with privileged on-chain mint authority.
- **WHY:** Compromising the single admin key immediately grants unlimited unbacked minting capability with zero on-chain delay or cap, allowing the attacker to print tens of millions in synthetic supply before governance can detect the breach or revoke the key.
- **PROOF:** Echo Protocol Admin Key Compromise (EchoProtocol-20260518): a single-signature admin key with no timelock, supply cap, or rate limit enabled an attacker to mint 1,000 unauthorized eBTC (~$76.7M) on Monad. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260518-EchoProtocol.json))

### `DEFI-118` — synthetic_mint_lending_contagion (`PRIMARY`)
- **DON'T:** DO NOT rely on post-incident admin key recovery and burning unspent tokens as loss containment when the mintable synthetic asset is accepted as collateral in external money markets.
- **WHEN:** When a centrally mintable synthetic token is whitelisted as borrow collateral on third-party lending protocols with hard-asset liquidity.
- **WHY:** Even a small fraction of unauthorized minted supply deposited into a lending market before key revocation immediately extracts real borrowable assets (WBTC/ETH) and leaves the lending protocol with irreversible bad debt once the synthetic collateral is burned or depegs.
- **PROOF:** Echo Protocol Admin Key Compromise (EchoProtocol-20260518): although Echo regained admin control and burned 955 of the 1,000 minted eBTC, the attacker deposited 45 eBTC (~$3.45M) into Curvance to borrow ~11.29 WBTC (~$867K), bridged to Ethereum, and laundered ~384 ETH (~$823K) via Tornado Cash. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260518-EchoProtocol.json))

### `DEFI-119` — single_step_ownable_locker_custody (`PRIMARY`)
- **DON'T:** NEVER grant a single-step Ownable EOA administrative control capable of unlocking or withdrawing user-locked LP tokens from liquidity locker contracts without multisig and timelock guards.
- **WHEN:** When deploying or maintaining token and LP-locker contracts holding third-party project liquidity over multi-year lifespans.
- **WHY:** A compromised or rogue owner EOA can invoke transferOwnership in a single transaction to hand full unlock-and-withdraw authority over every locked pool to an attacker, bypassing all user lock durations simultaneously.
- **PROOF:** DxSale Legacy Locker Exploit (DxSale-20260528): original owner 0x47BAcf93 called transferOwnership on legacy 2021 locker 0xEb3a9C56 to attacker 0xC4574D, enabling the attacker to unlock and drain 1,400+ LP pools (~$7.3M: 2,958 BNB and $5.43M in LP tokens). ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260528-DxSale.json))

### `DEFI-120` — shared_admin_multi_locker_blast_radius (`PRIMARY`)
- **DON'T:** NEVER reuse the same unguarded Ownable admin EOA across multiple deployed locker or vault contract instances holding segregated user liquidity.
- **WHEN:** When deploying multiple versioned or parallel custody/locker contracts across a protocol's lifetime.
- **WHY:** Compromising the single shared admin key lets an attacker rotate ownership across every sibling vault in parallel, turning a single-contract breach into a protocol-wide multi-vault hostage and drain event before projects can execute emergency withdrawals.
- **PROOF:** DxSale Legacy Locker Exploit (DxSale-20260528): beyond the $7.3M drained from locker 0xEb3a9C56, ownership of three sibling locker contracts (0x81E0eF68, 0x2D045410, 0x5b5e9448) holding ~$15.5M in locked LP assets was simultaneously transferred to the attacker. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260528-DxSale.json))

### `DEFI-121` — unmonitored_ownership_transfer_dwell_window (`PRIMARY`)
- **DON'T:** DO NOT leave Ownable custody contracts without two-step ownership acceptance (Ownable2Step), timelocks, and real-time alerting on transferOwnership events.
- **WHEN:** When legacy or active custody contracts retain administrative ownership-transfer methods with power over locked assets.
- **WHY:** Absent automated ownership-change alerts and a timelock delay, an attacker silently acquires contract ownership and gets multi-day dwell time to fund gas wallets and stage drain contracts while affected projects remain completely unaware.
- **PROOF:** DxSale Legacy Locker Exploit (DxSale-20260528): Phase 1 transferOwnership on 0xEb3a9C56 occurred at 01:08 UTC on May 26, leaving a 51-hour window before the Phase 3 batch-drain transaction 0x16a932b7... executed at 03:45:50 UTC on May 28. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260528-DxSale.json))

### `DEFI-122` — eip7702_batch_drain_amplification (`PRIMARY`)
- **DON'T:** NEVER assume high per-pool gas overhead or transaction friction will slow down the draining of hundreds of fragmented LP locks once admin unlock privileges are breached.
- **WHEN:** When a custody contract holds >100 separate user or LP lock entries on an EVM network supporting EIP-7702 delegation.
- **WHY:** An attacker can attach EIP-7702 delegator code to their EOA to batch-loop unlock and withdrawal calls across 1,400+ pools in a single atomic transaction flow, leaving zero block-interval window for manual intervention.
- **PROOF:** DxSale Legacy Locker Exploit (DxSale-20260528): attacker deployed EIP-7702 delegator contracts and executed batch-drain tx 0x16a932b7... at 03:45:50 UTC on May 28, unlocking and draining 1,400+ LP pools in a single transaction flow. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260528-DxSale.json))

### `DEFI-123` — bridge_offchain_attested_mint_without_source_proof (`PRIMARY`)
- **DON'T:** NEVER allow a destination-chain bridge completeTransfer() entrypoint to mint wrapped tokens or release custodial pools solely from off-chain backend messages without source-chain lock verification.
- **WHEN:** When bridging non-EVM native assets onto EVM chains as minted wrapped tokens alongside custodial ERC-20/BEP-20 bridge pools.
- **WHY:** If the off-chain bridge backend is compromised, forged attestation messages accepted by completeTransfer() simultaneously mint millions of unbacked wrapped tokens from the zero address and empty custodial reserves on every connected EVM chain without any matching deposit on the source chain.
- **PROOF:** Alephium TokenBridge Off-Chain Backend Exploit (AlephiumBridge-20260530): off-chain backend compromise enabled forged messages to completeTransfer(), minting 13,757,076.37295 unbacked wALPH on Ethereum and draining USDT, USDC, WETH, WBTC, and WBNB across Ethereum and BNB Chain while Alephium-side locked ALPH was untouched. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260530-AlephiumBridge.json))

### `DEFI-124` — bridge_alternate_submit_entrypoint_bypass (`PRIMARY`)
- **DON'T:** NEVER expose multiple bridge batch-submission entrypoints (e.g., distinct selectors per token type or relayer path) without unified per-window outflow caps and identical quorum validation.
- **WHEN:** When a validator-relayed bridge supports multiple batch-submission function selectors across different relayer addresses and asset classes.
- **WHY:** Attackers who compromise multiple validator keys cycle across relayer identities and alternate batch selectors in parallel, bypassing single-entrypoint monitoring and extracting heterogeneous asset classes before defenders correlate the calls.
- **PROOF:** Gravity Bridge Validator Key Compromise (GravityBridge-20260530): attacker drained ~$5.4M using submitBatch() (selector 0xc35d5cb3) via relayer 0xf1d1... for USDC/PAXG/USDT and a separate method (selector 0x8690ff98) via relayer 0x97a958... for 274.35 WETH. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260530-GravityBridge.json))

### `DEFI-125` — bridge_zero_timelock_high_value_batch_exit (`PRIMARY`)
- **DON'T:** DO NOT allow validator-signed bridge batch withdrawals to settle multi-million-dollar custody exits immediately without a per-batch outflow cap or challenge timelock.
- **WHEN:** When a cross-chain bridge holds millions in custody governed solely by off-chain validator batch signatures.
- **WHY:** With zero per-batch ceiling or challenge delay, compromised validator keys convert fraudulent batch messages into finalized multi-million-dollar token transfers in ~3 minutes, giving defenders no reaction window before funds are swapped to ETH and routed to exchanges.
- **PROOF:** Gravity Bridge Validator Key Compromise (GravityBridge-20260530): four fraudulent batch submissions between 02:27:59 and 02:31:11 UTC (192 seconds) drained 4,349,701.31 USDC, 274.35 WETH, 434,072.40 USDT, and 14.16 PAXG (~$5.4M total). ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260530-GravityBridge.json))

### `DEFI-126` — sgx_enclave_single_trust_bridge_custody (`PRIMARY`)
- **DON'T:** NEVER use a single SGX enclave signing key as the sole root of trust authorizing withdrawals across L1 native-ETH bridge and ERC-20 vault contracts without multi-prover heterogeneity.
- **WHEN:** When securing rollup or cross-chain L1 bridge ETH and ERC20Vault custody with Trusted Execution Environment (SGX) proof attestations.
- **WHY:** Once an SGX enclave key is leaked or extracted, the attacker can forge valid enclave-signed authorizations to empty both the native ETH bridge and ERC20Vault transferOut paths simultaneously without tripping any independent cryptographic verifier.
- **PROOF:** Taiko Bridge SGX Enclave Key Leak Exploit (Taiko-20260622): an SGX enclave key leak allowed unauthorized drains of 295.97222 ETH from Taiko L1 Bridge (0xd60247c6...) and ~$1.18M+ across 9 tokens via ERC20Vault (0x996282cA...) transferOut calls. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260622-Taiko.json))

### `DEFI-127` — bridge_multi_hour_unthrottled_drain (`PRIMARY`)
- **DON'T:** NEVER omit rolling-window cumulative outflow circuit breakers shared across paired L1 native-ETH bridge and ERC20Vault custody contracts.
- **WHEN:** When bridge withdrawals are split across separate native-ETH bridge contracts and ERC20Vault transferOut paths holding multi-token reserves.
- **WHY:** Even when individual withdrawals are split into dozens of smaller transactions, lacking a shared rolling-window outflow cap across both vaults lets an attacker drip and drain 10 distinct assets over nearly four hours straight into CEX deposit addresses before manual halting.
- **PROOF:** Taiko Bridge SGX Enclave Key Leak Exploit (Taiko-20260622): attacker executed 26 internal ETH bridge drains and 10+ ERC20Vault transferOut txs across blocks 25368853–25370061 (22:18 to 02:10 UTC, ~3h52m), depositing 1.99M TAIKO directly to MEXC (0x5fbc60a12bc6...). ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260622-Taiko.json))

### `DEFI-129` — solodit_low_decimal_rounding_dos (`PRIMARY`)
- **DON'T:** DO NOT divide or scale token amounts without handling low-decimal tokens that round down to zero.
- **WHEN:** When a protocol supports arbitrary or low-decimal ERC-20 tokens in transfers, fees, or share math.
- **WHY:** Low-decimal token amounts truncate to zero under integer division, producing insufficient or zero calculated amounts that cause subsequent operations to revert or stall in a denial-of-service state.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-DOSA-5 (Denial-Of-Service Attack: low decimal tokens) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-131` — solodit_gas_limit_path_griefing (`PRIMARY`)
- **DON'T:** DO NOT allow external callers to pass arbitrary gas limits into execution paths without explicit gas checks.
- **WHEN:** When contract execution behavior or branching can vary depending on remaining or caller-supplied gas.
- **WHY:** A caller can supply a carefully calculated gas limit so specific sub-operations run out of gas while outer execution continues, forcing unintended execution paths and griefing state transitions.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-GA-2 (Griefing Attack: precise gas limit specifications) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-132` — solodit_balance_ratio_price_oracle (`PRIMARY`)
- **DON'T:** NEVER derive asset prices from the instantaneous ratio of token balances held in a contract or pool.
- **WHEN:** When any valuation, collateral check, or swap logic reads spot token balance ratios instead of an external oracle like Chainlink.
- **WHY:** Spot token balances can be distorted within a single transaction via flash loans or direct token donations, arbitrarily skewing the balance ratio and corrupting downstream price-dependent accounting.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-PMA-1 (Price Manipulation Attack: token balance ratio) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-133` — solodit_failed_tx_replay (`PRIMARY`)
- **DON'T:** DO NOT omit nonces or single-execution replay protections on signed or relayed actions that can fail.
- **WHEN:** When transactions or signed payloads can fail without invalidating their authorization or execution state.
- **WHY:** Without nonces or equivalent single-use invalidation, a failed transaction payload remains valid and can be replayed later under changed state conditions to execute unintended operations.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-ReplayAttack-1 (Replay Attack: failed transactions) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-136` — solodit_msg_value_in_loop (`PRIMARY`)
- **DON'T:** NEVER read or credit `msg.value` inside a `for` loop or repeated iteration within a single transaction.
- **WHEN:** When a payable function iterates over multiple items or batched calls within a single transaction.
- **WHY:** In the EVM, `msg.value` remains constant across the entire transaction and every loop iteration, so referencing `msg.value` inside a loop credits the same native payment multiple times and breaks accounting.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-AL-11 (Array / Loop: msg.value in a loop / multicall vulnerability) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-137` — solodit_unprotected_initializer_frontrun (`PRIMARY`)
- **DON'T:** NEVER expose an unprotected post-deployment initializer function that configures access control without caller restriction.
- **WHEN:** When a contract uses a separate `initialize` function instead of a constructor, especially for upgradeable or factory-deployed contracts.
- **WHY:** An attacker watching deployment transactions can front-run the deployer's initialization call immediately after deployment, invoking the initializer first to seize admin or access-control privileges.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-Initialization-3 (Initialization: separate initializer front-run) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-138` — solodit_time_literal_uint24_overflow (`PRIMARY`)
- **DON'T:** DO NOT multiply or combine Solidity time literals like `1 day` without explicit wider integer casting.
- **WHEN:** When performing arithmetic with Solidity time unit literals such as `1 day` inside literal expressions.
- **WHY:** Solidity infers the smallest type fitting `1 day` (86,400 seconds), which is `uint24`, so unintended implicit type conversion causes arithmetic on those expressions to overflow `uint24` bounds.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-Math-3 (Math: `1 day` implicitly typed as `uint24`) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-139` — solodit_solidity_08_bounds_revert_dos (`PRIMARY`)
- **DON'T:** DO NOT rely solely on Solidity `>=0.8.0` checked arithmetic without validating variable bounds against revert conditions.
- **WHEN:** When compiling with Solidity `>0.8.0` and operating on variables whose values can approach type min/max limits.
- **WHY:** Checked arithmetic in Solidity `>0.8.0` does not wrap silently—variables exceeding their type bounds trigger mandatory reverts, breaking contract execution paths unless inputs and bounds are explicitly checked.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-Math-7 (Math: >0.8.0 overflow/underflow reverts) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-140` — evm_inline_assembly_arithmetic (`PRIMARY`)
- **DON'T:** DO NOT perform unchecked arithmetic or division inside Solidity inline assembly blocks assuming compiler safety checks apply.
- **WHEN:** When implementing arithmetic, division, or bounds logic inside Yul assembly blocks in Solidity >=0.8.0.
- **WHY:** Inline assembly bypasses Solidity checked arithmetic, so overflow, underflow, and division by zero silently wrap or evaluate to zero instead of reverting.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-Math-11 (inline assembly division by zero and overflow/underflow non-reverting behavior). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-141` — evm_force_fed_ether_accounting (`PRIMARY`)
- **DON'T:** NEVER rely on strict address(this).balance equality checks or assume ETH can only enter via payable functions.
- **WHEN:** When contract accounting, invariants, or state transitions depend on native ETH balance via address(this).balance.
- **WHY:** ETH can be forcibly credited through selfdestruct, pre-funded deterministic addresses, or coinbase rewards without invoking receive or fallback hooks, breaking strict balance invariants.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-Payment-3 (force-feeding via selfdestruct, deterministic address funding, and coinbase transactions). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-143` — ecdsa_compact_signature_malleability (`PRIMARY`)
- **DON'T:** NEVER track signature bytes hashes for replay protection when calling single-bytes ECDSA.recover or ECDSA.tryRecover in OpenZeppelin <4.7.3.
- **WHEN:** When using OpenZeppelin <4.7.3 single-bytes ECDSA.recover or tryRecover with replay protection keyed on the raw signature.
- **WHY:** Because both 65-byte and EIP-2098 compact signature encodings are accepted, a valid signature can be re-encoded in the alternate form to bypass signature-based replay checks.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-OVI-3 (OpenZeppelin ECDSA.recover and ECDSA.tryRecover <4.7.3 EIP-2098 signature malleability). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-144` — transparent_proxy_selector_clash (`PRIMARY`)
- **DON'T:** DO NOT deploy OpenZeppelin TransparentUpgradeableProxy versions >=3.2.0 and <4.8.3 where non-decodable calldata can collide with admin selectors.
- **WHEN:** When using OpenZeppelin TransparentUpgradeableProxy versions >=3.2.0 and <4.8.3 with exposed implementation selectors.
- **WHY:** A function selector clash combined with non-decodable calldata disrupts the ifAdmin forwarding path, breaking proxy transparency for non-admin callers.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-OVI-7 (OpenZeppelin TransparentUpgradeableProxy >=3.2.0 <4.8.3 selector clash transparency break). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-145` — governor_uncheckpointed_quorum (`PRIMARY`)
- **DON'T:** NEVER use OpenZeppelin GovernorVotesQuorumFraction versions >=4.3.0 and <4.7.2 when governance quorum parameters can be lowered.
- **WHEN:** When deploying governance contracts inheriting OpenZeppelin GovernorVotesQuorumFraction >=4.3.0 <4.7.2 with mutable quorum.
- **WHY:** Because quorum values were not checkpointed per proposal snapshot, lowering quorum retroactively allows previously failed proposals to meet quorum and pass.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-OVI-11 (OpenZeppelin GovernorVotesQuorumFraction >=4.3.0 <4.7.2 missing quorum checkpointing). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-146` — reentrant_proxy_initializer (`PRIMARY`)
- **DON'T:** NEVER allow untrusted external calls inside initializer()-protected flows on OpenZeppelin Initializable versions >=3.2.0 and <4.4.1.
- **WHEN:** When using OpenZeppelin Initializable >=3.2.0 <4.4.1 for proxy initialization outside atomic construction.
- **WHY:** Nested subcalls or reentrancy within the same transaction can invoke initializer()-guarded functions multiple times, allowing state to be re-initialized.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-OVI-15 (OpenZeppelin Initializable >=3.2.0 <4.4.1 same-transaction double initialization). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-147` — abi_encoder_v2_storage_encoding (`PRIMARY`)
- **DON'T:** DO NOT directly ABI-encode storage structs or arrays containing sub-32-byte types using experimental ABIEncoderV2 in Solidity 0.5.0-0.5.6.
- **WHEN:** When compiling with Solidity 0.5.0 through 0.5.6 and experimental ABIEncoderV2 enabled on packed storage types.
- **WHY:** Direct encoding of storage structs or arrays with elements shorter than 32 bytes misreads packed storage slots and causes silent data corruption.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-SVI-1 (Solidity 0.5.0~0.5.6 experimental ABIEncoderV2 storage struct/array corruption). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-148` — solidity_full_inliner_eval_order (`PRIMARY`)
- **DON'T:** DO NOT enable Solidity optimizer sequences containing FullInliner on non-expression-split code in compiler versions 0.6.7-0.8.20.
- **WHEN:** When compiling Solidity 0.6.7 through 0.8.20 with custom Yul optimizer sequences using FullInliner without expression splitting.
- **WHY:** FullInliner fails to preserve argument evaluation order for inlined calls in non-expression-split IR, altering side-effect ordering and computed state.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-SVI-5 (Solidity 0.6.7~0.8.20 FullInliner argument evaluation order bug). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-149` — yul_optimizer_assembly_memory_removal (`PRIMARY`)
- **DON'T:** DO NOT place multiple inline assembly blocks in one function under Solidity 0.8.13-0.8.14 when assembly writes memory without Solidity variables.
- **WHEN:** When compiling functions with multiple inline assembly blocks using Solidity 0.8.13 or 0.8.14 with optimization enabled.
- **WHY:** The Yul optimizer can incorrectly treat memory writes in assembly blocks that do not reference Solidity variables as dead stores and remove them.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-SVI-9 (Solidity 0.8.13~0.8.14 Yul optimizer memory write removal across multiple assembly blocks). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-150` — signed_sub256_immutable_dirty_bits (`PRIMARY`)
- **DON'T:** NEVER read signed integer immutables narrower than 256 bits via inline assembly in Solidity versions 0.6.5-0.8.8.
- **WHEN:** When declaring immutable variables of signed types shorter than 256 bits in Solidity 0.6.5 through 0.8.8 alongside inline assembly.
- **WHY:** Signed sub-256-bit immutable values can retain uncleaned higher-order bits when accessed from inline assembly, yielding corrupted signed values.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-SVI-13 (Solidity 0.6.5~0.8.8 signed <256-bit immutable invalid higher-order bits). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-151` — dynamic_storage_array_dirty_shrink (`PRIMARY`)
- **DON'T:** DO NOT rely on storage-array shrinking assignments to clear packed slots for elements <=16 bytes in Solidity <=0.7.2.
- **WHEN:** When assigning a shorter dynamic storage array whose element size is at most 16 bytes in Solidity up to 0.7.2.
- **WHY:** Shrinking the dynamic storage array fails to zero out portions of deleted packed storage slots, leaving stale non-zero bytes that resurface on later growth.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-SVI-17 (Solidity ~0.7.2 dynamically-sized <=16-byte storage array incomplete slot zeroing). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-152` — dynamic_array_slice_corruption (`PRIMARY`)
- **DON'T:** NEVER index or slice dynamic arrays with dynamically encoded base types (such as multi-dimensional arrays) in Solidity 0.6.0-0.6.7.
- **WHEN:** When slicing calldata or dynamic arrays of dynamically encoded base types in Solidity 0.6.0 through 0.6.7.
- **WHY:** Array slice offset calculations for dynamically encoded base types resolve to wrong positions, causing the contract to read invalid data.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-SVI-21 (Solidity 0.6.0~0.6.7 dynamic array slice invalid data read). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-153` — private_method_override_leak (`PRIMARY`)
- **DON'T:** DO NOT rely on the private visibility modifier to prevent derived contracts from overriding methods in Solidity 0.3.0-0.5.16.
- **WHEN:** When defining security-critical private functions in base contracts compiled with Solidity 0.3.0 through 0.5.16.
- **WHY:** Inheriting contracts in these compiler versions can define and override private methods from parent contracts, altering internal execution behavior.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-SVI-25 (Solidity 0.3.0~0.5.16 private method override by inheriting contracts). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-154` — signed_array_cross_type_storage_assign (`PRIMARY`)
- **DON'T:** NEVER assign an array of signed integers to a differently typed storage array in Solidity versions 0.4.7-0.5.9.
- **WHEN:** When copying or assigning signed integer arrays into storage arrays of a different element type in Solidity 0.4.7 through 0.5.9.
- **WHY:** Sign-extension and slot-packing mismatches during cross-type storage array assignment corrupt the stored array elements.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-SVI-29 (Solidity 0.4.7~0.5.9 signed integer array cross-type storage assignment corruption). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-155` — solidity_uninitialized_function_pointer (`PRIMARY`)
- **DON'T:** NEVER invoke uninitialized internal function pointers created inside a Solidity contract constructor.
- **WHEN:** Compiling contracts with Solidity versions 0.4.5 through 0.4.25 where internal function pointers are declared in a constructor.
- **WHY:** In Solidity 0.4.5-0.4.25, calling an uninitialized internal function pointer created inside the constructor fails to reliably revert and instead produces unexpected execution behavior.
- **PROOF:** Solodit/Cyfrin SOL-Basics-VI-SVI-33: Solidity 0.4.5-0.4.25 compiler bug where calling uninitialized internal function pointers in constructors does not always revert. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-156` — solidity_double_bitwise_shift_overflow (`PRIMARY`)
- **DON'T:** NEVER combine double bitwise shifts whose constant shift amounts sum to 256 bits or more in Solidity.
- **WHEN:** Compiling contracts on Solidity 0.5.5 containing chained bitwise shifts with large constant operands.
- **WHY:** In Solidity 0.5.5, double bitwise shifts by large constants whose sum overflows 256 bits trigger a compiler bug that evaluates the shift expression to unexpected values.
- **PROOF:** Solodit/Cyfrin SOL-Basics-VI-SVI-37: Solidity 0.5.5 compiler bug on double bitwise shifts with large constants summing to >= 256 bits. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-157` — solidity_dual_constructor_silently_ignored (`PRIMARY`)
- **DON'T:** NEVER define both a constructor-keyword constructor and a contract-named constructor function in the same Solidity contract.
- **WHEN:** Compiling contracts with Solidity 0.4.22 where both legacy contract-named and new constructor syntax coexist.
- **WHY:** When a Solidity 0.4.22 contract contains both a new-style constructor using the constructor keyword and an old-style function sharing the contract's name, one of them is silently ignored, skipping initialization logic.
- **PROOF:** Solodit/Cyfrin SOL-Basics-VI-SVI-41: Solidity 0.4.22 dual-constructor bug where one constructor definition is ignored. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-158` — solidity_selector_complex_expression_codegen (`PRIMARY`)
- **DON'T:** DO NOT access the .selector member on a complex expression with side effects under Solidity legacy codegen.
- **WHEN:** Compiling with Solidity versions 0.6.2 through 0.8.20 using legacy (non-IR) code generation.
- **WHY:** Under legacy code generation in Solidity 0.6.2-0.8.20, accessing .selector on a complex expression leaves the expression unevaluated, silently dropping any side effects or checks inside it.
- **PROOF:** Solodit/Cyfrin SOL-Basics-VI-SVI-45: Solidity 0.6.2-0.8.20 legacy codegen bug leaving complex expressions unevaluated on .selector access. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-160` — amm_intermediate_slippage_bypass (`PRIMARY`)
- **DON'T:** NEVER enforce a user's minimum output slippage check only on intermediate swap hops instead of the final user transfer.
- **WHEN:** Executing multi-hop swaps or multi-step AMM routes prior to transferring output tokens to the user.
- **WHY:** Enforcing slippage limits only on intermediate swaps leaves the final conversion step unchecked, allowing the transaction to succeed while transferring fewer tokens to the user than their specified minimum.
- **PROOF:** Solodit/Cyfrin SOL-Defi-AS-14: AMM multi-step slippage bypass when minimum output is not enforced as the final check before user transfer. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-161` — eth2_deposit_withdrawal_credential_frontrun (`PRIMARY`)
- **DON'T:** NEVER call Ethereum's DepositContract::deposit from an LSD protocol without verifying DepositContract.get_deposit_root against an expected root.
- **WHEN:** Submitting validator deposits of 32 ETH from a liquid staking protocol to the Ethereum Beacon DepositContract.
- **WHY:** A malicious validator can front-run the protocol by calling DepositContract::deposit with 1 ETH and their own withdrawal credentials; because only the initial deposit sets withdrawal credentials and the protocol's subsequent 32 ETH call is treated as a top-up without overwriting them, the attacker gains control of all 33 ETH.
- **PROOF:** Solodit/Cyfrin SOL-Defi-LSD-1: Ethereum DepositContract 1 ETH front-running exploit capturing 32 ETH of LSD user funds via immutable initial withdrawal credentials. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-162` — lsd_division_before_multiplication_truncation (`PRIMARY`)
- **DON'T:** NEVER perform integer division before multiplication or allow unchecked rounding down to zero in LSD share and reward math.
- **WHEN:** Computing deposit shares, withdrawal amounts, or reward distributions in Liquid Staking Derivative contracts.
- **WHY:** Performing integer division before multiplication or unsafe casting in LSD accounting truncates fractional remainders prematurely and can round deposit, withdrawal, or reward outputs down to zero.
- **PROOF:** Solodit/Cyfrin SOL-Defi-LSD-9: LSD deposit, withdrawal, and reward precision-loss vulnerability from division-before-multiplication and zero-rounding. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-163` — l2_sequencer_uptime_check (`PRIMARY`)
- **DON'T:** DO NOT consume Layer 2 price oracle data without first verifying the rollup sequencer uptime feed is active.
- **WHEN:** When reading Chainlink or similar price feeds on an L2 rollup where sequencer downtime can occur.
- **WHY:** If the L2 sequencer goes offline, on-chain oracle updates stall and price feeds report stale values, exposing protocol valuations to mispricing.
- **PROOF:** Cyfrin Audit Checklist SOL-Defi-Oracle-4: rollup sequencer offline periods stall oracle updates and create stale-price risk. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-164` — oracle_decimal_normalization (`PRIMARY`)
- **DON'T:** NEVER aggregate or compare multiple price feeds without explicitly normalizing each feed's decimal precision.
- **WHEN:** When integrating multiple oracle feeds whose decimals() return values may differ across assets or providers.
- **WHY:** Unnormalized decimal differences across price feeds introduce orders-of-magnitude scaling errors into collateral, debt, and exchange-rate calculations.
- **PROOF:** Cyfrin Audit Checklist SOL-Defi-Oracle-8: varying decimal precision across different price feeds causes valuation inaccuracies. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-165` — pegged_asset_oracle_mismatch (`PRIMARY`)
- **DON'T:** DO NOT substitute a base asset price feed for a wrapped or staked derivative like WBTC or stETH.
- **WHEN:** When pricing pegged, wrapped, or liquid-staked tokens in lending, vault, or collateralized protocols.
- **WHY:** Using an ETH feed for stETH or a BTC feed for WBTC ignores asset-specific depeg events, leaving the protocol overvaluing depegged collateral.
- **PROOF:** Cyfrin Audit Checklist SOL-Defi-Oracle-12: using ETH feeds for stETH or BTC feeds for WBTC exposes protocols to unpriced depeg risk. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-166` — delegatecall_context_hijack (`PRIMARY`)
- **DON'T:** NEVER execute delegatecall against untrusted, unreviewed, or unauthorizedly modifiable target addresses.
- **WHEN:** When delegating execution via low-level delegatecall in proxies, routers, or modular smart contracts.
- **WHY:** Because delegatecall runs external bytecode within the caller's storage and execution context, an untrusted or mutable target can arbitrarily corrupt contract state.
- **PROOF:** Cyfrin Audit Checklist SOL-EC-3 and SOL-EC-11: delegatecall executes in the caller's context, risking unauthorized state alteration if the target is untrusted or mutable. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-168` — merkle_proof_frontrunning (`PRIMARY`)
- **DON'T:** DO NOT publish Merkle root updates or proof claims without accounting for the mempool front-running window.
- **WHEN:** When Merkle proofs are computed off-chain before the corresponding root or proof submission is confirmed on-chain.
- **WHY:** The delay between off-chain proof generation and on-chain publication allows front-running transactions to alter state or intercept proof-dependent operations.
- **PROOF:** Cyfrin Audit Checklist SOL-HMT-1: the time gap between Merkle proof generation and on-chain publication enables front-running of proof setting. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-169` — merkle_leaf_address_binding (`PRIMARY`)
- **DON'T:** NEVER construct claimable Merkle tree leaves without hashing the authorized claimer address into each leaf.
- **WHEN:** When verifying Merkle proofs for token airdrops, reward claims, or address-restricted entitlements.
- **WHY:** Omitting the recipient address from hashed Merkle leaves decouples proofs from ownership, allowing unauthorized callers to reuse valid proofs and claim funds.
- **PROOF:** Cyfrin Audit Checklist SOL-HMT-5: omitting claimable addresses from hashed Merkle leaves allows unauthorized parties to claim. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-170` — nonreentrant_modifier_ordering (`PRIMARY`)
- **DON'T:** DO NOT place other state-accessing or external-calling modifiers ahead of the NonReentrant modifier.
- **WHEN:** When stacking multiple Solidity function modifiers on externally callable state-mutating functions.
- **WHY:** Modifiers execute sequentially; running other modifiers before NonReentrant leaves their pre- and post-execution logic unprotected by the reentrancy lock.
- **PROOF:** Cyfrin Audit Checklist SOL-Heuristics-4: modifier ordering affects execution behavior, requiring NonReentrant before other modifiers. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-173` — balancer_twap_stale_updates (`PRIMARY`)
- **DON'T:** NEVER use Balancer's getTimeWeightedAverage oracle for asset pricing in DeFi smart contracts.
- **WHEN:** When pricing tokens via Balancer pool oracles for collateral checks, liquidations, or swaps.
- **WHY:** Balancer's TWAP only updates when transactions like swaps occur inside that pool, so inactive pools return stale prices that diverge from true market value.
- **PROOF:** Cyfrin Audit Checklist SOL-Integrations-Balancer-2: getTimeWeightedAverage updates only on pool transactions, yielding stale non-market prices. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-174` — ccip_destination_chain_allowlist (`PRIMARY`)
- **DON'T:** DO NOT invoke Chainlink CCIP ccipSend without validating destinationChainSelector against an allowlist.
- **WHEN:** When bridging tokens or sending cross-chain messages via Chainlink CCIP sender contracts.
- **WHY:** Unvalidated destinationChainSelector values let senders dispatch messages or tokens to unsupported or unintended chains where assets can be lost.
- **PROOF:** Cyfrin Audit Checklist SOL-Integrations-Chainlink-CCIP-2: unvalidated destinationChainSelector parameters route tokens and messages to unintended chains. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-175` — ccip_receive_router_verification (`PRIMARY`)
- **DON'T:** NEVER accept incoming Chainlink CCIP ccipReceive calls without verifying msg.sender equals the trusted router.
- **WHEN:** When implementing ccipReceive handlers in cross-chain receiver contracts.
- **WHY:** Without strict router address verification on msg.sender, any arbitrary caller can invoke ccipReceive directly and spoof cross-chain messages.
- **PROOF:** Cyfrin Audit Checklist SOL-Integrations-Chainlink-CCIP-6: missing msg.sender router checks in ccipReceive allow arbitrary message spoofing. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-176` — chainlink_vrf_pending_frontrun (`PRIMARY`)
- **DON'T:** NEVER allow Chainlink VRF randomness fulfillment flows to assume immediate execution when the operator LINK subscription balance can drop below the request fee.
- **WHEN:** When integrating Chainlink VRF subscriptions where operators fund LINK dynamically or protocol state depends on pending VRF requests.
- **WHY:** Insufficient LINK pushes the VRF request into a pending state until the subscription is refilled; once refilled, the pending fulfillment transaction can be frontrun, exposing state transitions to adversarial ordering.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Chainlink-VRF-2 (Chainlink VRF pending subscription frontrunning) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-177` — gnosis_safe_module_nonce (`PRIMARY`)
- **DON'T:** DO NOT implement or integrate a Gnosis Safe execTransactionFromModule() path that omits incrementing the Safe nonce when downstream logic uses that nonce.
- **WHEN:** When building Gnosis Safe modules or signature-gated workflows that rely on the Safe nonce for signature uniqueness or ordering.
- **WHY:** If execTransactionFromModule() executes a module transaction without incrementing the Safe nonce, signature validation logic relying on that nonce breaks or permits signature collisions and replay issues.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-GS-2 (Gnosis Safe execTransactionFromModule nonce increment check) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-179` — uniswap_onchain_slippage_manipulation (`PRIMARY`)
- **DON'T:** NEVER compute Uniswap swap minimum-output slippage thresholds on-chain from current pool state at transaction execution time.
- **WHEN:** When executing Uniswap swaps on behalf of users or protocol vaults where slippage tolerance protects against adverse execution.
- **WHY:** On-chain slippage calculations read manipulable pool state at execution time, allowing an attacker to move the price beforehand so the contract's computed slippage bound accepts a sandwiched or drained swap output instead of an off-chain user-supplied asset minimum.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Uniswap-1 (on-chain Uniswap slippage calculation manipulation) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-180` — amm_spot_reserve_flashloan (`PRIMARY`)
- **DON'T:** DO NOT rely on AMM liquidity pool token reserves as an unguarded source of truth for asset pricing, collateral value, or share accounting.
- **WHEN:** When a DeFi protocol integrates Uniswap or similar AMM pools for valuation, collateralization, or mint/redeem ratios.
- **WHY:** An attacker can use a flash loan within a single transaction to temporarily skew the AMM pool reserves before interacting with the protocol, distorting reserve-derived prices or ratios to extract value.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Uniswap-5 (flash-loan manipulation of Uniswap pool reserves) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-181` — uniswap_v3_slot0_manipulation (`PRIMARY`)
- **DON'T:** NEVER read Uniswap V3 pool.slot0 to compute sensitive prices, exchange rates, or collateral valuations instead of a TWAP or Chainlink oracle.
- **WHEN:** When integrating Uniswap V3 pools for sensitive price discovery, exchange rates, liquidations, or collateral valuations.
- **WHY:** pool.slot0 returns instantaneous spot state that can be cheaply manipulated with flash loans inside the same block, enabling attackers to sandwich-attack users or exploit mispriced protocol operations.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Uniswap-9 (Uniswap V3 pool.slot0 flash-loan sandwich manipulation) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-182` — evm_lowlevel_call_empty_code (`PRIMARY`)
- **DON'T:** DO NOT treat a true return boolean from a low-level call, staticcall, or delegatecall as proof of execution without verifying target code existence.
- **WHEN:** When executing low-level EVM calls (call, staticcall, or delegatecall) against user-supplied, unverified, or not-yet-deployed target addresses.
- **WHY:** In the EVM, calling an address with no deployed bytecode always returns success=true without running any logic, causing contracts that only check the boolean return flag to falsely assume an external action or validation succeeded.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-LL-3 (EVM low-level call to address without code returning success) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-183` — crosschain_erc20_decimals_mismatch (`PRIMARY`)
- **DON'T:** DO NOT hardcode or assume identical ERC20 token decimals across different blockchains when bridging or accounting for multi-chain assets.
- **WHEN:** When deploying cross-chain bridges, omnichain vaults, or multi-chain messaging protocols handling ERC20 tokens across distinct chains.
- **WHY:** The same logical ERC20 token can be deployed with different decimal precisions across chains, so forwarding unscaled token amounts without chain-specific decimal adjustment causes massive over-minting or under-crediting.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-McCc-6 (cross-chain ERC20 decimals inconsistency) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-184` — evm_signature_replay_missing_nonce_chainid (`PRIMARY`)
- **DON'T:** NEVER verify off-chain ECDSA signatures without binding them to a single-use nonce, block.chainid, and EIP-712 structured domain data.
- **WHEN:** When accepting off-chain signed approvals, meta-transactions, or authorizations on EVM smart contracts.
- **WHY:** Omitting a consumed nonce or block.chainid from the signed EIP-712 digest allows an attacker to replay the same valid signature repeatedly on the original chain or across other chains and forks.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Signature-1 (signature replay via missing nonce, block.chainid, and EIP-712) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-185` — evm_signature_missing_deadline_check (`PRIMARY`)
- **DON'T:** DO NOT accept a signed message that includes an expiration deadline without explicitly reverting when block.timestamp exceeds that deadline.
- **WHEN:** When verifying off-chain signatures, permits, or signed orders that carry a deadline or expiry timestamp field.
- **WHY:** If the verifier validates the signer without checking the signature's expiration date, an attacker can maliciously reuse expired signatures long after their intended validity window has closed.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Signature-5 (malicious reuse of expired signatures lacking deadline enforcement) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-186` — erc20_decimal_normalization_mismatch (`PRIMARY`)
- **DON'T:** NEVER perform arithmetic across multiple ERC20 tokens assuming uniform decimals without querying and normalizing each token's decimals().
- **WHEN:** When calculating exchange rates, collateral ratios, fees, or vault shares across arbitrary or mixed ERC20 tokens.
- **WHY:** ERC20 tokens can use differing decimal precisions, so combining unnormalized balances in shared formulas produces order-of-magnitude calculation errors and mispriced transfers or collateral checks.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-FE-3 (ERC20 decimal mismatch causing calculation errors) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-187` — erc777_transfer_hook_reentrancy (`PRIMARY`)
- **DON'T:** DO NOT perform token transfers before finalizing internal state or omit reentrancy guards when arbitrary ERC777-compatible tokens are allowed.
- **WHEN:** When a contract integrates arbitrary ERC20-compatible tokens that may implement the ERC777 standard.
- **WHY:** ERC777 tokens execute hooks before and after token transfers, handing control flow to external code mid-transfer that can reenter the calling contract before state updates complete.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-FE-7 (ERC777 pre/post-transfer hook reentrancy) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-188` — erc2612_missing_domain_separator (`PRIMARY`)
- **DON'T:** DO NOT deploy or integrate an ERC2612 permit-enabled token that omits or misimplements the standard DOMAIN_SEPARATOR() function.
- **WHEN:** When implementing EIP-2612 gasless permit approvals on ERC20 tokens or integrating external permit tokens.
- **WHY:** Missing DOMAIN_SEPARATOR() breaks standard EIP-2612 domain separation and permit digest verification, introducing vulnerabilities in gasless approval handling and breaking compliant integrators.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-FE-11 (ERC2612 missing DOMAIN_SEPARATOR() permit vulnerability) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-189` — solidity_default_function_visibility (`PRIMARY`)
- **DON'T:** DO NOT omit explicit visibility specifiers (external, internal, or private) on Solidity functions intended for restricted or internal execution.
- **WHEN:** When writing Solidity contracts (especially <0.5.0 where visibility modifiers are optional on function declarations).
- **WHY:** Solidity functions without an explicit visibility keyword default to public, automatically exposing internal helper or privileged state-mutating functions in the ABI so any external account can call them directly and execute unauthorized state changes.
- **PROOF:** SWC-100 / CWE-710 (HashForEther withdrawWinnings sample) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-100.md))

### `DEFI-190` — evm_integer_overflow_underflow (`PRIMARY`)
- **DON'T:** NEVER perform unchecked arithmetic on fixed-width integer types (such as uint8 or uint256) without SafeMath or built-in overflow checks.
- **WHEN:** When executing arithmetic in Solidity <0.8.0 or inside unchecked blocks on fixed-bit-width integer types (e.g., uint8 ranging 0 to 255).
- **WHY:** When an arithmetic result exceeds the bit-width maximum or drops below zero, two's-complement / modular EVM arithmetic wraps silently back into range instead of reverting, allowing attackers to underflow balances to near-2^256 or overflow multiplication checks to pay near-zero Ether.
- **PROOF:** SWC-101 / CWE-682 (Capture The Ether TokenSaleChallenge) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-101.md))

### `DEFI-191` — evm_unchecked_call_return (`PRIMARY`)
- **DON'T:** DO NOT ignore the boolean return value of low-level address.call() invocations without checking it via require() or explicit error handling.
- **WHEN:** Whenever using low-level EVM message calls (address.call, delegatecall, send) instead of high-level typed contract calls.
- **WHY:** Unlike high-level Solidity calls that bubble up exceptions, low-level call() catches callee reverts and merely returns false; if the caller omits checking that boolean, execution continues with stale or inconsistent state as if the external transfer or action succeeded.
- **PROOF:** SWC-104 / CWE-252 (unchecked_return_value.sol) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-104.md))

### `DEFI-192` — solidity_unprotected_initializer_withdrawal (`PRIMARY`)
- **DON'T:** NEVER name a Solidity <0.4.22 constructor independently of the exact contract name or leave an initialization function without access control.
- **WHEN:** When deploying pre-0.4.22 constructor-named functions or upgradeable/proxy contracts with separate init functions holding Ether.
- **WHY:** A misspelled constructor function is not recognized by the compiler as a one-time deployment routine; instead, its bytecode is emitted into the public runtime contract, allowing any attacker to call it post-deployment, overwrite the owner state, and drain the contract's Ether.
- **PROOF:** SWC-105 / CWE-284 (Rubixi smart contract exploit) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-105.md))

### `DEFI-193` — evm_unprotected_selfdestruct (`PRIMARY`)
- **DON'T:** DO NOT expose SELFDESTRUCT in any public or single-owner/unprotected function inside a deployed contract or shared library contract.
- **WHEN:** When a contract or shared delegatecall library contains a selfdestruct opcode reachable without strict multisig or immutable initialization guards.
- **WHY:** An unguarded or re-initializable SELFDESTRUCT lets an attacker take ownership and destroy the contract's code and storage; when that contract is a shared library referenced via delegatecall (as in Parity's WalletLibrary), every dependent proxy contract is permanently bricked and its funds frozen.
- **PROOF:** SWC-106 / CWE-284 (Parity Multi-Sig WalletLibrary self-destruct postmortem) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-106.md))

### `DEFI-194` — evm_reentrancy_state_order (`PRIMARY`)
- **DON'T:** NEVER perform an external message call or Ether transfer before updating all relevant internal accounting state or acquiring a reentrancy lock.
- **WHEN:** Whenever a contract transfers Ether or invokes an external contract address that may be an attacker-controlled contract.
- **WHY:** Calling an external contract transfers EVM execution control flow to the callee's fallback or function body while the caller's state variables (such as user balances) remain un-decremented, enabling the callee to recursively re-enter the caller and repeat withdrawals or mints before the first invocation completes.
- **PROOF:** SWC-107 / CWE-841 (modifier_reentrancy.sol / Checks-Effects-Interactions) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-107.md))

### `DEFI-195` — solidity_uninitialized_storage_pointer (`PRIMARY`)
- **DON'T:** DO NOT declare uninitialized local struct or array variables in Solidity <0.5.0 without explicitly specifying the memory data location.
- **WHEN:** When declaring local complex variables (structs, arrays, mappings) inside functions on Solidity compiler versions below 0.5.0.
- **WHY:** Uninitialized local complex variables default to storage pointers anchored at storage slot 0; writing fields into that local struct silently overwrites the contract's earliest state variables (such as slot 0 secrets or owner addresses), corrupting critical contract state.
- **PROOF:** SWC-109 / CWE-824 (CryptoRoulette honeypot contract) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-109.md))

### `DEFI-196` — evm_delegatecall_untrusted_target (`PRIMARY`)
- **DON'T:** NEVER invoke delegatecall on a target address supplied by user input or unvalidated external state without a strict trusted whitelist.
- **WHEN:** Whenever a proxy or modular contract uses delegatecall where the destination address is dynamic or caller-influenced.
- **WHY:** delegatecall executes the target contract's bytecode inside the caller's own storage layout, address, and Ether balance while preserving msg.sender and msg.value; an untrusted target therefore gains arbitrary write access to every storage slot and full control over the caller's funds.
- **PROOF:** SWC-112 / CWE-829 (Solidity delegatecall untrusted control sphere) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-112.md))

### `DEFI-197` — evm_push_payment_loop_dos (`PRIMARY`)
- **DON'T:** DO NOT push Ether payouts or external calls to multiple recipients inside a single transaction loop; use pull-based per-user withdrawals instead.
- **WHEN:** When distributing refunds, rewards, or payouts across an array of external addresses that may include smart contracts.
- **WHY:** If any single recipient is a contract whose fallback reverts or consumes excessive gas—or if the loop exceeds the block gas limit—the atomic transaction fails and rolls back entirely, allowing one malicious or broken recipient to permanently block payouts for all other participants.
- **PROOF:** SWC-113 / CWE-703 (Refunder send_loop.sol DoS with unexpected revert) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-113.md))

### `DEFI-198` — evm_mempool_transaction_order_dependence (`PRIMARY`)
- **DON'T:** NEVER award prizes, execute un-slippage-bounded trades, or accept plaintext secrets based on first-come-first-served transaction order in the public mempool.
- **WHEN:** When contract outcomes depend on transaction ordering and submitted inputs are visible prior to block inclusion.
- **WHY:** Unconfirmed transactions propagate openly across P2P nodes before mining/validation, letting an observer extract the plaintext solution or profitable call parameters and broadcast a competing transaction with a higher gas price so miners include the attacker's transaction first.
- **PROOF:** SWC-114 / CWE-362 (Ethereum mempool gas-price front-running race condition) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-114.md))

### `DEFI-199` — solidity_tx_origin_auth_bypass (`PRIMARY`)
- **DON'T:** DO NOT use tx.origin for access control or caller authentication; always authorize against msg.sender instead.
- **WHEN:** Whenever a contract checks caller identity to gate privileged actions, transfers, or ownership checks.
- **WHY:** tx.origin returns the original EOA that signed the transaction rather than the immediate caller; if an authorized user calls into a malicious intermediary contract, that contract can forward a call to the victim contract and pass tx.origin == owner checks to drain funds.
- **PROOF:** SWC-115 / CWE-477 (Solidity tx.origin phishing intermediary attack) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-115.md))

### `DEFI-200` — evm_block_timestamp_manipulation (`PRIMARY`)
- **DON'T:** NEVER rely on block.timestamp or block.number deltas as exact clocks or unmanipulable randomness/deadline triggers for high-value state transitions.
- **WHEN:** When contract logic depends on sub-minute timestamp precision, strict ordering near deadlines, or fixed-second assumptions per block.number.
- **WHY:** Block proposers can skew block.timestamp within consensus bounds (only constrained to exceed the parent timestamp and not drift too far into the future) whenever doing so yields financial advantage, and block.number rates fluctuate with network/protocol conditions rather than staying fixed.
- **PROOF:** SWC-116 / CWE-829 (Miner block.timestamp drift and variable block intervals) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-116.md))

### `DEFI-201` — evm_ecrecover_signature_malleability (`PRIMARY`)
- **DON'T:** DO NOT key signature replay protection on the signature bytes/hash (v, r, s); always track replay state using the signed message hash and nonce.
- **WHEN:** When verifying off-chain ECDSA signatures via ecrecover and storing used signatures in a mapping to prevent replay attacks.
- **WHY:** ECDSA signatures passed to ecrecover are mathematically non-unique: an attacker lacking the private key can transform (v, r, s) into an alternate valid tuple recovering the same signer address, bypassing signatureUsed[sigHash] checks and replaying the authorized action.
- **PROOF:** SWC-117 / CWE-347 (transaction_malleability.sol ecrecover signature replay) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-117.md))

### `DEFI-202` — solidity_legacy_constructor_naming (`PRIMARY`)
- **DON'T:** NEVER define constructors using contract-matching function names or reuse pre-0.4.22 contracts without using the constructor keyword
- **WHEN:** Compiling Solidity contracts prior to version 0.4.22 or reusing/renaming legacy contract templates
- **WHY:** If the initialization function name diverges even slightly from the renamed contract class, Solidity treats it as a normal public callable function rather than a one-time constructor, allowing any attacker to re-invoke it and overwrite privileged state like the contract owner.
- **PROOF:** SWC-118; CWE-665: Improper Initialization; SigmaPrime 'Constructors with Care' ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-118.md))

### `DEFI-203` — solidity_storage_variable_shadowing (`PRIMARY`)
- **DON'T:** NEVER declare a state variable in a derived contract with the same identifier as an inherited base contract state variable
- **WHEN:** Using contract inheritance in Solidity where a child contract re-declares a state variable name already defined in a parent contract
- **WHY:** Solidity allocates two independent storage slots for the identically named variables—base contract functions read and write the parent slot while derived functions access the child slot—causing silent state divergence and broken authorization or accounting checks.
- **PROOF:** SWC-119; CWE-710; Solidity GitHub Issues #973 and #2563 ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-119.md))

### `DEFI-204` — evm_onchain_prng_manipulation (`PRIMARY`)
- **DON'T:** NEVER use block.timestamp, blockhash, or block.difficulty as entropy sources for on-chain randomness or winner selection
- **WHEN:** Selecting lottery winners, mint outcomes, or any high-stakes probabilistic branch inside an EVM smart contract
- **WHY:** Block producers can shift block.timestamp by several seconds within consensus tolerances and, when stakes exceed block rewards, rent hashpower to grind blockhash/difficulty and selectively withhold losing blocks until a winning block is mined.
- **PROOF:** SWC-120; CWE-330: Use of Insufficiently Random Values ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-120.md))

### `DEFI-205` — ecdsa_signature_replay_malleability (`PRIMARY`)
- **DON'T:** NEVER include the ECDSA signature bytes in the replay-protection hash or omit contract address binding and processed-hash tracking
- **WHEN:** Verifying off-chain signed messages via ecrecover in meta-transactions, gasless relays, or transferProxy-style authorization flows
- **WHY:** Because ecrecover is susceptible to signature malleability, an attacker can derive an alternate valid signature for the same message; if the signature itself is hashed for deduplication or if processed message hashes and the verifying contract address are omitted, the same authorization can be replayed across calls or contracts.
- **PROOF:** SWC-121; CWE-347; SWC-117; 'Replay Attack Vulnerability in Ethereum Smart Contracts Introduced by transferProxy()' ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-121.md))

### `DEFI-206` — proxy_msg_sender_auth_bypass (`PRIMARY`)
- **DON'T:** NEVER infer authenticity of an off-chain signed payload from msg.sender instead of verifying the signature via ecrecover()
- **WHEN:** Implementing signature-verification fallbacks to accommodate smart-contract callers or proxy relayers that cannot produce EOAs' ECDSA signatures
- **WHY:** Assuming a message originated from its claimed signer whenever msg.sender matches allows intermediate proxy or relayer contracts to spoof or replay unverified payloads, bypassing cryptographic authenticity guarantees.
- **PROOF:** SWC-122; CWE-345: Insufficient Verification of Data Authenticity; Consensys Diligence 0x Audit Report (2018-07-23) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-122.md))

### `DEFI-207` — evm_arbitrary_storage_slot_overwrite (`PRIMARY`)
- **DON'T:** NEVER allow unbounded user-controlled writes or underflowed lengths on dynamic storage arrays sharing contract storage layout
- **WHEN:** Storing dynamic arrays alongside privileged state variables (such as owner) in the flat 2^256 EVM contract storage space
- **WHY:** Because all contract state variables share the same flat storage address space, an unchecked array index write or length manipulation allows writing to arbitrary keccak256-offset storage slots, directly overwriting adjacent sensitive variables like the contract owner address.
- **PROOF:** SWC-124; CWE-123: Write-what-where Condition; Underhanded Solidity Coding Contest 2017 (doughoyte) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-124.md))

### `DEFI-208` — solidity_c3_linearization_order (`PRIMARY`)
- **DON'T:** NEVER list more specific base contracts before more general base contracts in a Solidity multiple-inheritance declaration
- **WHEN:** Inheriting from multiple base contracts that define functions with identical signatures in Solidity
- **WHY:** Solidity resolves diamond-problem overrides using reverse C3 Linearization, assigning higher priority to base contracts listed later (rightmost); ordering specific contracts before general ones causes the general implementation to silently shadow and override the specialized behavior.
- **PROOF:** SWC-125; CWE-696: Incorrect Behavior Order; Solidity Multiple Inheritance and Linearization docs ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-125.md))

### `DEFI-209` — relayer_insufficient_gas_griefing (`PRIMARY`)
- **DON'T:** NEVER execute unverified external sub-calls in a relayer or forwarder without enforcing minimum gas or reverting on sub-call failure
- **WHEN:** Accepting arbitrary call data from untrusted forwarders or relayers to dispatch a sub-call whose failure does not revert the outer transaction
- **WHY:** A malicious forwarder can supply just enough gas for the outer relayer frame to complete while starving the inner sub-call of sufficient gas, causing the sub-call to fail out-of-gas and effectively censoring user transactions.
- **PROOF:** SWC-126; CWE-691: Insufficient Control Flow Management; Consensys Smart Contract Best Practices (Griefing) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-126.md))

### `DEFI-210` — evm_function_pointer_arbitrary_jump (`PRIMARY`)
- **DON'T:** NEVER manipulate or assign Solidity function-type variables via inline assembly such as mstore or unchecked pointer arithmetic
- **WHEN:** Using Solidity function-type variables in contracts that also contain inline assembly blocks writing to memory or storage
- **WHY:** While Solidity prevents pointer arithmetic on function types, inline assembly instructions like mstore can overwrite the underlying code jump offset of a function-type variable, enabling an attacker to jump to arbitrary EVM bytecode instructions and bypass state checks.
- **PROOF:** SWC-127; CWE-695: Use of Low-Level Functionality; Authio Solidity CTF Part 2 ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-127.md))

### `DEFI-211` — evm_block_gas_limit_dos (`PRIMARY`)
- **DON'T:** NEVER loop over an unbounded, dynamically growing array inside a single transaction whose completion is required for contract progress
- **WHEN:** Iterating over user-extensible arrays (such as participant lists, payouts, or queues) that grow unboundedly over the contract lifetime
- **WHY:** Each iteration consumes deterministic EVM gas, so once the array grows large enough that total loop execution exceeds the Ethereum block gas limit, the transaction can never fit into any block and the contract function is permanently bricked.
- **PROOF:** SWC-128; CWE-400: Uncontrolled Resource Consumption; Ethereum Yellow Paper ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-128.md))

### `DEFI-212` — solidity_unary_plus_assignment_typo (`PRIMARY`)
- **DON'T:** NEVER write compound arithmetic updates without verifying operator ordering against unary plus (=+ vs +=) in legacy Solidity
- **WHEN:** Accumulating values in Solidity versions where the unary + operator is valid syntax
- **WHY:** Writing =+ instead of += parses as assignment of a unary-positive expression rather than addition-assignment, compiling cleanly while silently resetting the target variable to the right-hand operand instead of adding to its previous value.
- **PROOF:** SWC-129; CWE-480: Use of Incorrect Operator; Zeppelin Solutions 'HackerGold Bug Analysis' ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-129.md))

### `DEFI-213` — solidity_unicode_rtlo_spoofing (`PRIMARY`)
- **DON'T:** NEVER permit the Unicode Right-To-Left-Override control character (U+202E) anywhere in smart contract source files
- **WHEN:** Publishing, auditing, or reviewing smart contract source code rendered in bidirectional-text-aware editors or block explorers
- **WHY:** U+202E reverses visual character order in the editor/UI without altering the underlying byte stream parsed by the Solidity compiler, making malicious logic or parameter order appear benign to human reviewers while executing the unreversed AST.
- **PROOF:** SWC-130; CWE-451: UI Misrepresentation of Critical Information; Shahar Zini 'Outsmarting Smart Contracts' ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-130.md))

### `DEFI-214` — evm_force_fed_ether_balance_dos (`PRIMARY`)
- **DON'T:** NEVER rely on strict equality checks against address(this).balance for contract invariants, state transitions, or unlock conditions
- **WHEN:** Guarding withdrawals, phase transitions, or invariant checks with exact Ether balance comparisons (e.g., balance == target)
- **WHY:** Attackers can forcibly credit Wei to any contract address via selfdestruct(target) or by setting it as a mining coinbase without triggering fallback or receive functions, permanently violating exact-balance equality and causing irreversible DoS.
- **PROOF:** SWC-132; CWE-667: Improper Locking; Edgeware Lockdrop.sol; 'Gridlock (a smart contract bug)' ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-132.md))

### `DEFI-215` — abi_encodepacked_hash_collision (`PRIMARY`)
- **DON'T:** NEVER pass multiple dynamic or variable-length arguments to abi.encodePacked() for hashing, authentication, or signature digests
- **WHEN:** Computing keccak256 hashes over two or more dynamic types (such as dynamic arrays or strings) via abi.encodePacked()
- **WHY:** abi.encodePacked() concatenates elements tightly without encoding array lengths or boundaries, allowing an attacker to shift elements across adjacent arguments while keeping total element order identical, producing a hash collision that reuses prior signatures to bypass authorization.
- **PROOF:** SWC-133; CWE-294: Authentication Bypass by Capture-replay; Solidity ABI Spec (Non-standard Packed Mode) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-133.md))

### `DEFI-216` — evm_hardcoded_gas_stipend_fork_breakage (`PRIMARY`)
- **DON'T:** NEVER use transfer(), send(), or hardcoded 2300-gas limits when dispatching Ether to external contracts
- **WHEN:** Sending Ether to arbitrary or contract addresses that may execute state reads or fallback logic across future EVM protocol upgrades
- **WHY:** EVM hardforks can increase opcode gas prices—such as EIP-1884 raising SLOAD gas cost—causing previously working receiver fallback paths to exceed the hardcoded 2300-gas stipend of transfer()/send() and permanently breaking fund transfers in immutable contracts.
- **PROOF:** SWC-134; EIP-1884; ChainSecurity 'Ethereum Istanbul Hardfork: The Security Perspective'; Steve Marx 'Stop Using Solidity's transfer() Now' ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-134.md))

### `DEFI-217` — solidity_uninvoked_call_no_effect (`PRIMARY`)
- **DON'T:** NEVER write low-level call expressions with value/gas options without trailing invocation parentheses () and return-value checks
- **WHEN:** Using Solidity's low-level call builder syntax (e.g., addr.call.value(amount)) without appending the calldata arguments ()
- **WHY:** Omitting the trailing () produces a valid, effect-free expression that Solidity compiles without warning, causing execution to proceed past the statement while silently skipping the Ether transfer altogether.
- **PROOF:** SWC-135; CWE-710; Solidity GitHub Issues #2707 and #7096 ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-135.md))

### `DEFI-218` — evm_private_visibility_public_storage (`PRIMARY`)
- **DON'T:** NEVER store unencrypted secrets, passwords, or sensitive commitments inside Solidity private state variables or constructor/transaction calldata
- **WHEN:** Holding game secrets, sealed bids, or confidential credentials in on-chain contract state marked with the private visibility modifier
- **WHY:** The private keyword only prevents other Solidity contracts from reading the getter directly; all EVM storage slots and historical transaction payloads remain publicly readable to any node or observer on the blockchain, even if contract source code is unverified.
- **PROOF:** SWC-136; CWE-767: Access to Critical Private Variable via Public Method; Atzei & Bartoletti 'A Survey of Attacks on Ethereum Smart Contracts (SoK)' ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-136.md))

### `DEFI-229` — evm_opcode_deprecation (`PRIMARY`)
- **DON'T:** NEVER rely on selfdestruct() for contract termination or forced ETH sweeps
- **WHEN:** Deploying or maintaining Solidity contracts targeting EVM chains adopting EIP-4758
- **WHY:** EIP-4758 renames and replaces SELFDESTRUCT opcode behavior, breaking contracts that depend on selfdestruct() for teardown or state removal.
- **PROOF:** Solodit SOL-Basics-VI-EAI-1 (EIP-4758 SELFDESTRUCT deprecation) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-230` — erc777_burn_reentrancy (`PRIMARY`)
- **DON'T:** NEVER override _beforeTokenTransfer for custom state on OpenZeppelin ERC777 <3.4.0-rc.0
- **WHEN:** Using OpenZeppelin ERC777 (<3.4.0-rc.0) with custom _beforeTokenTransfer hooks during burns
- **WHY:** During token burns, _beforeTokenTransfer runs before the external send hook on the sender, while actual balances and totalSupply update afterwards, letting reentrancy observe stale state.
- **PROOF:** Solodit SOL-Basics-VI-OVI-4 (OpenZeppelin ERC777 <3.4.0-rc.0 _beforeTokenTransfer reentrancy) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-231` — erc721_consecutive_accounting (`PRIMARY`)
- **DON'T:** NEVER mint size-1 batches using OpenZeppelin ERC721Consecutive >=4.8.0 and <4.8.2
- **WHEN:** Minting single-token batches (batch size 1) with OpenZeppelin ERC721Consecutive >=4.8.0 <4.8.2
- **WHY:** Single-token batches skip updating receiver balances in ERC721Consecutive, causing subsequent transfers from that receiver to overflow the balance reported by balanceOf.
- **PROOF:** Solodit SOL-Basics-VI-OVI-8 (OpenZeppelin ERC721Consecutive >=4.8.0 <4.8.2 batch size 1 balance bug) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-232` — eip1271_signature_verification (`PRIMARY`)
- **DON'T:** DO NOT assume SignatureChecker.isValidSignatureNow never reverts on OpenZeppelin >=4.1.0 <4.7.1
- **WHEN:** Verifying smart contract signatures via SignatureChecker in OpenZeppelin >=4.1.0 <4.7.1 on Solidity >=0.8.0
- **WHY:** Solidity 0.8 abi.decode reverts when raw return data overflows the target type, causing non-standard EIP-1271 contracts to revert inside isValidSignatureNow instead of returning false.
- **PROOF:** Solodit SOL-Basics-VI-OVI-12 (OpenZeppelin SignatureChecker >=4.1.0 <4.7.1 abi.decode revert) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-233` — erc1155_mint_supply_consistency (`PRIMARY`)
- **DON'T:** NEVER read totalSupply as synchronized inside onERC1155Received on OpenZeppelin >=4.2.0 <4.3.3
- **WHEN:** Minting ERC1155 tokens to a contract implementing onERC1155Received in OpenZeppelin >=4.2.0 <4.3.3
- **WHY:** The mint flow updates the receiver's balance and invokes the external onERC1155Received hook before updating totalSupply, exposing inconsistent supply state during the callback.
- **PROOF:** Solodit SOL-Basics-VI-OVI-16 (OpenZeppelin ERC1155 >=4.2.0 <4.3.3 mint totalSupply ordering) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-234` — solidity_abi_calldata_encoding (`PRIMARY`)
- **DON'T:** NEVER pass empty string literals directly as arguments in Solidity ~0.4.11 function calls
- **WHEN:** Compiling function calls with inline empty string arguments under Solidity ~0.4.11
- **WHY:** Passing an empty string literal directly to a function call misaligns argument encoding, causing all subsequent parameters to be passed incorrectly to the callee.
- **PROOF:** Solodit SOL-Basics-VI-SVI-2 (Solidity ~0.4.11 empty string argument encoding bug) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-235` — solidity_inline_assembly_optimizer (`PRIMARY`)
- **DON'T:** NEVER conditionally exit via assembly return() or stop() in Solidity 0.8.13~0.8.16
- **WHEN:** Compiling functions with conditional inline assembly return(...) or stop() under Solidity 0.8.13~0.8.16
- **WHY:** Conditional early EVM call termination via assembly return(...) or stop() misleads the Solidity optimizer into erroneously removing prior storage write operations.
- **PROOF:** Solodit SOL-Basics-VI-SVI-6 (Solidity 0.8.13~0.8.16 assembly return/stop storage write removal) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-236` — solidity_calldata_reencoding (`PRIMARY`)
- **DON'T:** NEVER ABI-encode or forward nested dynamic calldata arrays in Solidity 0.5.8~0.8.13
- **WHEN:** Passing or ABI-reencoding nested dynamic calldata arrays in external calls under Solidity 0.5.8~0.8.13
- **WHY:** ABI-reencoding of nested dynamic calldata arrays omits proper bounds checks against calldatasize(), allowing reads past the end of calldata.
- **PROOF:** Solodit SOL-Basics-VI-SVI-10 (Solidity 0.5.8~0.8.13 nested calldata array out-of-bounds read) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-237` — solidity_memory_abi_encoding (`PRIMARY`)
- **DON'T:** NEVER abi.encode memory structs or multi-dimensional arrays in Solidity 0.4.16~0.8.3
- **WHEN:** Using abi.encode on memory multi-dimensional arrays, structs, or byte arrays in Solidity 0.4.16~0.8.3
- **WHY:** When applied to memory byte arrays and nested structures, abi.decode results can depend on dirty memory contents outside the actual byte array bounds.
- **PROOF:** Solodit SOL-Basics-VI-SVI-14 (Solidity 0.4.16~0.8.3 memory abi.encode/abi.decode out-of-bounds memory read) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-238` — solidity_library_event_abi (`PRIMARY`)
- **DON'T:** NEVER declare contract types inside library event parameters in Solidity 0.5.0~0.5.7
- **WHEN:** Defining events with contract-typed parameters inside Solidity libraries on versions 0.5.0~0.5.7
- **WHY:** Using contract types in library events causes the compiler to generate an incorrect event signature topic hash, breaking off-chain event indexing and log parsing.
- **PROOF:** Solodit SOL-Basics-VI-SVI-18 (Solidity 0.5.0~0.5.7 library event contract-type signature hash bug) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-239` — solidity_payable_constructor_inheritance (`PRIMARY`)
- **DON'T:** NEVER omit an explicit constructor when inheriting a non-payable constructor in Solidity 0.4.5~0.6.7
- **WHEN:** Deploying a derived contract without its own constructor that inherits a base constructor under Solidity 0.4.5~0.6.7
- **WHY:** Generated creation code for derived contracts lacking an explicit constructor fails to revert on non-zero msg.value transfers during deployment.
- **PROOF:** Solodit SOL-Basics-VI-SVI-22 (Solidity 0.4.5~0.6.7 creation code non-zero value bypass) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-240` — yul_optimizer_loop_control_flow (`PRIMARY`)
- **DON'T:** NEVER use continue or break inside inline assembly for loops in Solidity 0.5.8~0.5.15
- **WHEN:** Writing Yul for loops with continue or break statements and loop-local variables in Solidity 0.5.8~0.5.15
- **WHY:** The Yul optimizer erroneously strips essential assignments to variables declared inside for loops whenever continue or break alters loop control flow.
- **PROOF:** Solodit SOL-Basics-VI-SVI-26 (Solidity 0.5.8~0.5.15 Yul optimizer loop assignment removal) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-241` — solidity_storage_array_encoding (`PRIMARY`)
- **DON'T:** NEVER directly ABI-encode storage arrays of structs or static arrays in Solidity 0.4.16~0.5.9
- **WHEN:** Passing storage arrays of structs or static arrays directly to external calls or abi.encode* in Solidity 0.4.16~0.5.9
- **WHY:** The compiler reads storage slots incorrectly when directly encoding storage arrays containing structs or fixed-size arrays, producing corrupted calldata or ABI payloads.
- **PROOF:** Solodit SOL-Basics-VI-SVI-30 (Solidity 0.4.16~0.5.9 storage struct/static-array encoding bug) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-267` — evm_precompiles (`PRIMARY`)
- **DON'T:** NEVER treat a true boolean return from a low-level call to an EVM precompile as proof that the precompile execution succeeded.
- **WHEN:** Invoking EVM precompiled contracts via low-level call or staticcall in Solidity or inline assembly
- **WHY:** EVM precompiled contracts still return success == true even when they encounter an error or fail; a failed precompile call signals failure by returning empty data (return data size of 0), so ignoring return data size treats silent precompile failures as valid execution.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-LL-4: low-level precompile calls return success with returndatasize == 0 on failure ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-268` — erc20_safe_transfer (`PRIMARY`)
- **DON'T:** DO NOT use Solmate ERC20.safeTransferLib for arbitrary or user-supplied token addresses without verifying contract code existence.
- **WHEN:** Integrating arbitrary ERC20 tokens in DeFi vaults, routers, or pools using Solmate transfer wrappers
- **WHY:** Unlike OpenZeppelin SafeERC20, Solmate ERC20.safeTransferLib omits contract existence checks on the target token address, allowing calls to EOAs or undeployed addresses to succeed silently without moving any tokens and opening a honeypot attack vector.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-FE-8: Solmate ERC20.safeTransferLib missing contract existence check enables honeypot attacks ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-269` — signature_verification (`PRIMARY`)
- **DON'T:** NEVER verify ECDSA signatures using raw ecrecover() or outdated signature libraries without malleability protection.
- **WHEN:** Authenticating off-chain permits, meta-transactions, or signed orders on-chain in Solidity
- **WHY:** Raw ecrecover() and outdated signature verification libraries are vulnerable to signature malleability, allowing an attacker to transform an existing signature into a second distinct valid signature without possessing the signer's private key, bypassing signature-hash replay checks; OpenZeppelin's latest ECDSA library prevents this.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Signature-2: raw ecrecover() signature malleability vs OpenZeppelin latest ECDSA ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-270` — layerzero_onft (`PRIMARY`)
- **DON'T:** NEVER omit both token ownership and sender transfer-permission checks inside a LayerZero ONFT _debitFrom implementation.
- **WHEN:** Implementing or overriding _debitFrom in a LayerZero ONFT cross-chain NFT bridge contract
- **WHY:** If _debitFrom fails to verify both that the specified owner actually owns the tokenId and that the caller/sender holds transfer approval or ownership permissions, an unauthorized caller can bridge or debit another user's NFT.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-LayerZero-1: ONFT _debitFrom missing tokenId owner and transfer permission validation ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-271` — layerzero_messaging (`PRIMARY`)
- **DON'T:** DO NOT deploy a LayerZero User Application without implementing ILayerZeroUserApplicationConfig and a functional forceResumeReceive.
- **WHEN:** Building cross-chain messaging contracts on LayerZero that receive sequential messages into a User Application
- **WHY:** Without implementing ILayerZeroUserApplicationConfig and exposing forceResumeReceive, an unexpected or reverting cross-chain payload cannot be cleared or bypassed, leaving the LayerZero message queue permanently blocked for subsequent messages.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-LayerZero-5: missing ILayerZeroUserApplicationConfig.forceResumeReceive blocks message queue ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-282` — erc20_token_integration (`PRIMARY`)
- **DON'T:** NEVER ignore the boolean return value of ERC20 transfer or transferFrom calls.
- **WHEN:** Integrating arbitrary or legacy ERC20 tokens such as BAT, HT, cUSDC, or ZRX.
- **WHY:** These tokens return false instead of reverting on insufficient funds, causing unchecked callers to treat failed transfers as completed.
- **PROOF:** Trail of Bits non-standard-tokens.md Missing Revert table listing BAT, HT, cUSDC, and ZRX. ([source](https://github.com/crytic/building-secure-contracts/blob/master/development-guidelines/non-standard-tokens.md))

### `DEFI-283` — reentrancy_and_hooks (`PRIMARY`)
- **DON'T:** DO NOT skip reentrancy protection on state-mutating or view functions handling token transfers.
- **WHEN:** Protocols accept tokens with ERC777-like transfer hooks such as AMP or imBTC.
- **WHY:** Transfer hooks hand execution control back to the caller during transfer, enabling state reentrancy and cross-protocol reentrant calls to view functions.
- **PROOF:** Trail of Bits non-standard-tokens.md Transfer Hooks table citing AMP and imBTC. ([source](https://github.com/crytic/building-secure-contracts/blob/master/development-guidelines/non-standard-tokens.md))

### `DEFI-284` — erc20_abi_decoding (`PRIMARY`)
- **DON'T:** NEVER call transfer using a strict bool-returning ERC20 interface without return-data checks.
- **WHEN:** Interacting with non-standard ERC20 tokens that return no data from transfer calls.
- **WHY:** Solidity enforces automatic return data size checks when ABI-decoding an expected bool, causing every transfer call to revert on empty return data.
- **PROOF:** Trail of Bits non-standard-tokens.md Missing Return Data / Transfer Success Status section. ([source](https://github.com/crytic/building-secure-contracts/blob/master/development-guidelines/non-standard-tokens.md))

### `DEFI-290` — algorand_access_control (`PRIMARY`)
- **DON'T:** NEVER approve Algorand application calls without checking OnComplete for UpdateApplication or DeleteApplication.
- **WHEN:** Building stateful Algorand smart contracts such as token liquidity pools or escrows.
- **WHY:** Unchecked UpdateApplication calls let an attacker replace approval and clear programs with malicious code to drain pool assets; DeleteApplication deletes parameters.
- **PROOF:** Trail of Bits Not So Smart Contracts Algorand Access Controls liquidity pool exploit scenario and Tealer check. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/access_controls/README.md))

### `DEFI-291` — algorand_transaction_validation (`PRIMARY`)
- **DON'T:** DO NOT omit account rekeying validation in Algorand smart signatures or smart contracts.
- **WHEN:** Validating transactions authorized by an Algorand smart signature or stateful application.
- **WHY:** Failing to block unauthorized rekeying allows an attacker to rekey the contract or smart signature account and seize full control over its assets.
- **PROOF:** Trail of Bits Not So Smart Contracts Algorand vulnerability table: Rekeying. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/README.md))

### `DEFI-292` — algorand_smart_signatures (`PRIMARY`)
- **DON'T:** NEVER leave transaction fees unconstrained in Algorand smart signature validation logic.
- **WHEN:** Authoring stateless Algorand smart signatures that approve outgoing transactions.
- **WHY:** Without explicit fee bounds, an attacker can set excessive transaction fees on approved smart signature transactions and drain the account balance.
- **PROOF:** Trail of Bits Not So Smart Contracts Algorand vulnerability table: Unchecked Transaction Fees. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/README.md))

### `DEFI-293` — algorand_smart_signatures (`PRIMARY`)
- **DON'T:** DO NOT allow unconstrained account-closing or asset-closing fields in Algorand smart signatures.
- **WHEN:** Signing payment or asset transfers from a stateless Algorand smart signature account.
- **WHY:** Unchecked close instructions permit an attacker to close the smart signature account or transfer its entire asset balance out in a single transaction.
- **PROOF:** Trail of Bits Not So Smart Contracts Algorand vulnerability table: Closing Account and Closing Asset. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/README.md))

### `DEFI-294` — algorand_atomic_groups (`PRIMARY`)
- **DON'T:** NEVER validate Algorand grouped transactions without verifying the exact transaction group size.
- **WHEN:** Writing Algorand smart signatures or smart contracts that enforce multi-transaction atomic logic.
- **WHY:** Omitting a transaction group size check lets an attacker append extra transactions into the group while still passing individual transaction checks.
- **PROOF:** Trail of Bits Not So Smart Contracts Algorand vulnerability table: Group Size Check. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/README.md))

### `DEFI-295` — algorand_smart_signatures (`PRIMARY`)
- **DON'T:** DO NOT implement periodic Algorand smart signature payments without enforcing a transaction lease.
- **WHEN:** Allowing recurring time-based payouts from stateless Algorand smart signatures.
- **WHY:** Because smart signatures are stateless, omitting a transaction lease lets an attacker replay the same periodic payment transaction multiple times.
- **PROOF:** Trail of Bits Not So Smart Contracts Algorand vulnerability table: Time-based Replay Attack. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/README.md))

### `DEFI-296` — algorand_asa_id_verification (`PRIMARY`)
- **DON'T:** NEVER accept or credit an Algorand Standard Asset transfer without asserting Txn.xfer_asset() equals the exact expected asset ID.
- **WHEN:** Algorand smart contracts or smart signatures authorizing or accounting for ASA deposits and swaps.
- **WHY:** Unchecked AssetTransfer transactions let an attacker supply a worthless ASA instead of the expected pool asset, minting LP shares or draining real value.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/asset_id_check: unchecked ASA ID lets attackers deposit a low-value asset twice into an LP pool and drain both reserves. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/asset_id_check/README.md))

### `DEFI-297` — algorand_oncomplete_clearstate_bypass (`PRIMARY`)
- **DON'T:** NEVER validate a paired Algorand ApplicationCall in an atomic group without asserting its OnComplete field equals the expected action (e.g., NoOp).
- **WHEN:** Algorand stateful applications verifying companion calls in an atomic transaction group (such as flash loan borrow/repay pairs).
- **WHY:** Setting OnComplete to ClearState routes execution to the clear-state program instead of the approval program, bypassing method-level validation checks.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/clear_state_transaction_check: flash-loan take_flash_loan checks app ID and selector on pay_flash_loan without checking OnComplete. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/clear_state_transaction_check/README.md))

### `DEFI-298` — algorand_close_remainder_to_guard (`PRIMARY`)
- **DON'T:** NEVER approve an Algorand Payment transaction in a smart signature without asserting CloseRemainderTo equals ZeroAddress or a designated target.
- **WHEN:** Algorand TEAL smart signatures or delegate signatures controlling recurring payments or contract account ALGO balances.
- **WHY:** Anyone can construct and submit transactions for a smart signature; an unconstrained CloseRemainderTo sweeps the entire remaining ALGO balance upon execution.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/closing_account: delegate withdrawal signature omits CloseRemainderTo check, letting any submitter drain the account. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/closing_account/README.md))

### `DEFI-299` — algorand_asset_close_to_guard (`PRIMARY`)
- **DON'T:** NEVER approve an Algorand AssetTransfer in a smart signature without asserting AssetCloseTo equals ZeroAddress or a designated recipient.
- **WHEN:** Algorand TEAL smart signatures or delegate signatures governing Algorand Standard Asset (ASA) transfers.
- **WHY:** Because any party can populate unverified fields of a smart-signature transaction, leaving AssetCloseTo unchecked lets an attacker drain the full ASA balance.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/closing_asset: recurring ASA withdrawal smart signature omits AssetCloseTo == ZeroAddress, enabling full token sweep. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/closing_asset/README.md))

### `DEFI-300` — algorand_asa_opt_in_dos (`PRIMARY`)
- **DON'T:** DO NOT push Algorand Standard Assets to multiple recipients in a single contract operation without a pull-based fallback.
- **WHEN:** Algorand contracts distributing ASAs across multiple user addresses in one atomic transaction or group.
- **WHY:** Algorand requires accounts to opt in to an ASA before receiving it; one opted-out recipient causes the entire multi-recipient transfer to revert and DoS others.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/denial_of_service: ASA opt-in requirement lets one un-opted recipient block group payouts for all other users. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/denial_of_service/README.md))

### `DEFI-301` — algorand_atomic_group_size_check (`PRIMARY`)
- **DON'T:** NEVER inspect fixed Gtxn indices in an Algorand contract without asserting Global.group_size() matches the exact expected transaction count.
- **WHEN:** Algorand applications or smart signatures enforcing logic across multi-transaction atomic groups (up to 16 transactions).
- **WHY:** Without a group_size check, attackers append duplicate ApplicationCall transactions after the validated indices, re-triggering payouts against the same checked slots.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/group_size_check: omitting Global.group_size() lets attackers pack extra app calls into a 16-txn group. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/group_size_check/README.md))

### `DEFI-302` — algorand_inner_txn_fee_drain (`PRIMARY`)
- **DON'T:** NEVER submit Algorand inner transactions without explicitly setting TxnField.fee to zero and relying on outer-transaction fee pooling.
- **WHEN:** Algorand smart contracts executing inner transactions whose application account acts as Sender and tracks internal collateral balances.
- **WHY:** Default inner transaction fees are deducted from the application's ALGO balance, creating unbooked fee losses that under-collateralize wrapped-asset reserves.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/inner_transaction_fee: wrapped-ALGO minting inner AssetTransfer omits zero-fee setting, draining ALGO backing. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/inner_transaction_fee/README.md))

### `DEFI-303` — algorand_rekey_to_guard (`PRIMARY`)
- **DON'T:** NEVER approve a transaction in an Algorand smart signature or TEAL v6+ inner transaction without asserting RekeyTo equals ZeroAddress.
- **WHEN:** Algorand TEAL smart signatures, contract accounts, delegate signatures, and TEAL v6+ applications executing inner transactions.
- **WHY:** Submitting an otherwise valid transaction with RekeyTo set transfers the account's signing authority to the attacker's key, bypassing all future TEAL checks.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/rekeying: unchecked RekeyTo in smart signatures or TEAL v6 inner txns permanently hands account control to an attacker. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/rekeying/README.md))

### `DEFI-304` — algorand_smart_sig_lease_replay (`PRIMARY`)
- **DON'T:** NEVER rely solely on FirstValid and LastValid bounds to enforce once-per-period execution in an Algorand smart signature without a fixed Lease check.
- **WHEN:** Algorand smart signatures or delegate signatures meant to permit only one execution per validity window (up to 1000 blocks).
- **WHY:** Because anyone can tweak unvalidated transaction fields to alter the transaction hash within the same validity window, identical-logic transactions replay repeatedly.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/time_based_replay_attack: FirstValid/LastValid checks without a non-zero Lease allow multiple withdrawals per period. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/time_based_replay_attack/README.md))

### `DEFI-305` — algorand_smart_sig_fee_cap (`PRIMARY`)
- **DON'T:** NEVER authorize an Algorand smart signature transaction without bounding Fee to zero (via fee pooling) or Global.min_txn_fee().
- **WHEN:** Algorand TEAL smart signatures or delegate signatures where third parties construct and submit transactions on the signer's behalf.
- **WHY:** Algorand only enforces a minimum fee floor; any submitter can set an arbitrarily large Fee field to burn and drain the contract or delegator's ALGO balance.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/unchecked_transaction_fee: unbounded Fee in a recurring-payment smart signature lets attackers drain funds via fees. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/unchecked_transaction_fee/README.md))

### `DEFI-306` — starknet_l1_l2_felt_address_bounds (`PRIMARY`)
- **DON'T:** NEVER pass an unchecked uint256 L2 recipient address from Ethereum L1 to a Starknet bridge without asserting 0 < to < STARKNET_FIELD_PRIME.
- **WHEN:** Ethereum L1 Solidity contracts encoding Starknet L2 recipient addresses as uint256 for L1-to-L2 cross-chain deposits.
- **WHY:** Cairo addresses are felt values bounded by P = 2^251 + 17 * 2^192 + 1; uint256 values >= P map to unexpected or zero addresses on L2, stranding bridged funds.
- **PROOF:** Trail of Bits not-so-smart-contracts/cairo/L1_to_L2_address_conversion: uint256 exceeds Cairo felt prime P = 2^251 + 17 * 2^192 + 1, causing L2 address mismatch. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cairo/L1_to_L2_address_conversion/README.md))

### `DEFI-307` — cairo_field_arithmetic (`PRIMARY`)
- **DON'T:** NEVER use Cairo felt252 for balance subtraction or >= 0 threshold checks.
- **WHEN:** Writing balance validation or arithmetic in Starknet Cairo smart contracts.
- **WHY:** felt252 operates modulo a 252-bit prime P without overflow or underflow reverts, so subtracting amt > balance wraps into a huge non-negative field element that passes >= 0 assertions.
- **PROOF:** Trail of Bits not-so-smart-contracts Cairo check_balance felt252 underflow vulnerability ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cairo/arithmetic_overflow/README.md))

### `DEFI-308` — starknet_l1_l2_bridging (`PRIMARY`)
- **DON'T:** NEVER escrow L1 tokens in a Starknet bridge without L1-to-L2 message cancellation.
- **WHEN:** Depositing L1 ERC20 assets into an L1-to-L2 bridge via sendMessageToL2.
- **WHY:** Starknet sequencers do not guarantee L1-to-L2 message execution during gas spikes; without startL1ToL2MessageCancellation and cancelL1ToL2Message, failed messages permanently lock escrowed L1 funds.
- **PROOF:** AAVE Starknet L1-to-L2 bridge audit finding on unprocessable sequencer messages ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cairo/l1_to_l2_message_failure/README.md))

### `DEFI-309` — starknet_l1_l2_bridging (`PRIMARY`)
- **DON'T:** NEVER enforce stricter recipient or payload checks on L1 than on the L2 bridge burn.
- **WHEN:** Designing two-way Starknet L2-to-L1 token withdrawal bridges using send_message_to_l1_syscall.
- **WHY:** Asymmetrical validation lets L2 burn tokens and emit an L1 message that L1 depositFromL2 subsequently rejects, permanently destroying user funds without L1 release.
- **PROOF:** Trail of Bits Cairo deposit_to_l1 and Solidity depositFromL2 BAD_ADDRESS asymmetric bridge burn ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cairo/overconstrained_l1_l2_interaction/README.md))

### `DEFI-310` — starknet_account_abstraction (`PRIMARY`)
- **DON'T:** NEVER validate Starknet signatures without a per-account nonce and chain domain separator.
- **WHEN:** Implementing custom EIP-712 style permit or ECDSA verification in Cairo account contracts.
- **WHY:** Omitting nonces lets attackers replay an authorized signature indefinitely on the same chain, while omitting chain and contract binding enables cross-chain replay from testnets to mainnet.
- **PROOF:** Trail of Bits Cairo bad_is_valid_signature Poseidon/ECDSA replay vulnerability ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cairo/replay_protection/README.md))

### `DEFI-311` — starknet_l1_l2_bridging (`PRIMARY`)
- **DON'T:** NEVER omit explicit from_address validation inside a Cairo #[l1_handler] entrypoint.
- **WHEN:** Exposing privileged L2 state transitions intended only for a specific L1 bridge or owner contract.
- **WHY:** Starknet delivers the L1 caller as from_address to #[l1_handler]; even if the legitimate L1 sender checks msg.sender, any untrusted L1 contract can invoke the L2 handler directly and seize ownership.
- **PROOF:** Trail of Bits Cairo set_owner_from_l1 unchecked from_address privilege escalation ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cairo/unchecked_from_address_in_l1_handler/README.md))

### `DEFI-312` — cosmos_abci_execution (`PRIMARY`)
- **DON'T:** NEVER iterate over unbounded user or loan arrays inside Cosmos BeginBlocker or EndBlocker.
- **WHEN:** Running automatic state updates, interest accrual, or slashing in Tendermint ABCI block hooks.
- **WHY:** ABCI BeginBlocker and EndBlocker execute without gas metering, so nested loops over unbounded positions let attackers spam tiny loans until block processing stalls and halts the chain.
- **PROOF:** althea-net/cosmos-gravity-bridge GitHub Issue #347 (expensive nested loop in EndBlocker slashing) ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/abci_fast/README.md))

### `DEFI-313` — cosmos_abci_execution (`PRIMARY`)
- **DON'T:** NEVER invoke panicking sdk.Coins.Add or unchecked sdk.Int.Mul inside Cosmos ABCI hooks.
- **WHEN:** Aggregating borrowed Coins or multiplying asset prices inside BeginBlocker or EndBlocker.
- **WHY:** Any panic inside an ABCI block hook halts the entire chain; unsorted coin denominations panic in Coins.Add and large oracle prices overflow sdk.Int.Mul or sdk.Dec operations.
- **PROOF:** althea-net/cosmos-gravity-bridge GitHub Issue #348 and Cosmos SDK x/distribution BeginBlocker panic ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/abci_panic/README.md))

### `DEFI-314` — cosmos_bank_accounting (`PRIMARY`)
- **DON'T:** NEVER assert strict equality between x/bank SpendableCoins and custom module deposit totals.
- **WHEN:** Implementing Cosmos SDK module invariants that verify module token custody.
- **WHY:** Any user can send dust directly to a module account via x/bank, bypassing custom deposit hooks so SpendableCoins exceeds internal accounting and triggers a chain-halting invariant failure.
- **PROOF:** Trail of Bits Cosmos x/hodl BalanceInvariant direct x/bank dust transfer DoS ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/broken_bookkeeping/README.md))

### `DEFI-315` — cosmos_bank_accounting (`PRIMARY`)
- **DON'T:** NEVER compute Cosmos lending token exchange rates from raw x/bank SpendableCoins balances.
- **WHEN:** Deriving cToken-style share prices using live module account balances in Cosmos SDK keepers.
- **WHY:** Because x/bank allows unsolicited transfers directly into module accounts, raw SpendableCoins includes unrecorded donations that arbitrarily skew the calculated exchange rate.
- **PROOF:** Trail of Bits Cosmos lending GetExchangeRate SpendableCoins inflation vector ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/broken_bookkeeping/README.md))

### `DEFI-316` — cosmos_tx_authentication (`PRIMARY`)
- **DON'T:** NEVER persist or authorize against a Cosmos message identity field different from GetSigners().
- **WHEN:** Handling multi-actor or delegated Cosmos SDK messages containing separate signer and target fields.
- **WHY:** Tendermint only verifies signatures against addresses returned by GetSigners(); reading an unchecked msg.Author field in the msgServer handler lets any valid signer impersonate arbitrary users.
- **PROOF:** Trail of Bits Cosmos MsgCreatePost GetSigners(Signer) vs CreatePost(Author) spoofing flaw ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/incorrect_getsigners/README.md))

### `DEFI-318` — solidity_integer_arithmetic (`PRIMARY`)
- **DON'T:** NEVER perform unchecked addition (+=) on uint8 or other uint state balances in Solidity versions prior to 0.8 without OpenZeppelin SafeMath.
- **WHEN:** Writing loan, balance, or accounting mutations in Solidity 0.7 or earlier where a user can repeatedly increment a stored uint balance.
- **WHY:** Solidity versions before 0.8 do not revert on integer overflow; adding 2 wei to a 255 wei uint8 loan wraps 257 modulo 256 down to 1, letting an attacker borrow 257 wei while recording only 1 wei of debt.
- **PROOF:** Alysia Tech live exploit in Solidity 0.7 ('The #1 Solidity Math Mistake You Must Avoid Now!'): attacker borrows 255 wei then 2 wei into a uint8 loan balance, wrapping 257 to 1 wei of recorded debt. ([source](https://www.youtube.com/watch?v=ErQ-TN3IivA))

### `DEFI-319` — solidity_integer_arithmetic (`PRIMARY`)
- **DON'T:** NEVER subtract a larger user-supplied repayment amount from a smaller uint loan balance (loan - amount) without SafeMath or Solidity 0.8+ checked arithmetic.
- **WHEN:** Computing excess repayment refunds when a borrower repays more wei than their current recorded uint loan balance in Solidity <0.8 or unchecked blocks.
- **WHY:** Unsigned integers cannot represent negative numbers, so evaluating 1 - 2 in uint8 underflows past 0 to 255 instead of -1, causing the contract to refund 255 wei to the attacker while clearing their loan to zero.
- **PROOF:** Alysia Tech live underflow exploit in Solidity 0.7: attacker borrows 1 wei, repays 2 wei, triggers uint8(1 - 2) == 255 in the remainder calculation, and drains 255 wei back on line 23. ([source](https://www.youtube.com/watch?v=ErQ-TN3IivA))

### `DEFI-320` — solidity_type_casting (`PRIMARY`)
- **DON'T:** NEVER downcast a SafeMath.add uint256 return value into a narrower unsigned integer like uint8 without asserting equality between the pre-cast and post-cast values.
- **WHEN:** Using OpenZeppelin SafeMath with narrow storage types (such as uint8) in Solidity <0.8 where SafeMath.add widens operands and returns uint256.
- **WHY:** SafeMath.add(255, 1) returns uint256(256) without reverting because 256 fits in 256 bits; casting uint8(256) then silently wraps to 0 unless guarded by require(result == uint8(result)).
- **PROOF:** Alysia Tech Survivor contract fix in Solidity 0.7: SafeMath.add returned uint256(256) without reverting, requiring an explicit require(result == resultCast) check to catch uint8 truncation. ([source](https://www.youtube.com/watch?v=ErQ-TN3IivA))

### `DEFI-321` — solidity_integer_arithmetic (`PRIMARY`)
- **DON'T:** DO NOT wrap balance, loan, or accounting arithmetic inside unchecked { ... } blocks in Solidity 0.8+ contracts.
- **WHEN:** Deploying financial smart contracts compiled with Solidity 0.8.19+ where compiler overflow/underflow checks are active by default.
- **WHY:** Adding an unchecked block explicitly tells the Solidity 0.8 compiler to skip overflow and underflow reverts, re-exposing the contract to uint wraparound attacks that drain contract Ether.
- **PROOF:** Alysia Tech Solidity 0.8.19 live demo: victim contract containing an unchecked block was drained via overflow/underflow attacks, whereas removing unchecked caused both attacks to revert automatically. ([source](https://www.youtube.com/watch?v=ErQ-TN3IivA))

### `DEFI-322` — multisig_access_control (`PRIMARY`)
- **DON'T:** NEVER leave multi-signature wallet owner-authorization or initialization functions callable without creator or existing-owner consent.
- **WHEN:** Building multi-signature wallet contracts where owner privileges gate Ether transfers and administrative state changes.
- **WHY:** An unguarded authorization path lets an arbitrary external caller register themselves as an authorized owner without the creator's consent, enabling total theft or permanent loss of all wallet funds.
- **PROOF:** Will it Scale ('Learning Solidity : Tutorial 26 Auditing, Security and Testing') citing the Parity Multi-Sig Wallet postmortem, where an unguarded self-authorization hole led to roughly $300M in lost ETH. ([source](https://www.youtube.com/watch?v=LGCMZ7S_ITE))

### `DEFI-323` — multisig_access_control (`PRIMARY`)
- **DON'T:** DO NOT allow a group-owned multi-signature wallet to remove an owner (including the creator) when doing so leaves zero valid owners.
- **WHEN:** Replacing a single-owner isOwner modifier with a shared group validOwner modifier where addOwner and transfers both require validOwner.
- **WHY:** If an owner removes the creator or sole remaining owner, the owner set drops to zero and every validOwner-gated function—including addOwner and fund transfers—becomes permanently uncallable, locking all ETH forever.
- **PROOF:** Will it Scale (Tutorial 26): accidentally left owner removal callable against the sole constructor-initialized owner after removing isOwner, creating a total ETH lockup bug in the multi-sig wallet. ([source](https://www.youtube.com/watch?v=LGCMZ7S_ITE))

### `DEFI-327` — solidity_mocha_revert_testing (`PRIMARY`)
- **DON'T:** NEVER place assert.fail() in a .then() chain followed by a bare .catch() block without asserting that error.message is not the assertion failure itself.
- **WHEN:** Writing JavaScript Promise-based tests (.then/.catch) to verify that an unauthorized Solidity transaction reverts.
- **WHY:** If the unauthorized contract call unexpectedly succeeds, assert.fail() throws an AssertionError that immediately triggers the very same .catch() block, swallowing the failure and producing a false-positive passing test.
- **PROOF:** Will it Scale (Learning Solidity : Tutorial 26 Auditing, Security and Testing, Part 4) demonstrating instance.addOwner() revert testing, explicitly adding assert.notEqual(error.message, ...) inside .catch() so assert.fail() cannot masquerade as an EVM revert. ([source](https://www.youtube.com/watch?v=LGCMZ7S_ITE))

### `DEFI-328` — smart_contract_access_control_testing (`PRIMARY`)
- **DON'T:** NEVER call a restricted Solidity function without explicitly specifying a non-privileged { from: externalAddress } parameter when testing access-control reverts.
- **WHEN:** Testing owner-only or role-gated contract methods (such as addOwner) in Web3 or Truffle test suites.
- **WHY:** Omitting the trailing transaction options object defaults the caller to the deployer/owner account, allowing the privileged execution path to succeed and masking missing or broken require() checks against external attackers.
- **PROOF:** Will it Scale (Learning Solidity : Tutorial 26 Auditing, Security and Testing, Part 4) passing { from: externalAddress } as the final options object to instance.addOwner(firstOwner, { from: externalAddress }) so a non-owner triggers require() and reverts. ([source](https://www.youtube.com/watch?v=LGCMZ7S_ITE))

### `DEFI-330` — solidity_access_control_modifiers (`PRIMARY`)
- **DON'T:** NEVER write a Solidity access-control modifier that compares msg.sender against owner without an explicit require() or revert() on mismatch.
- **WHEN:** Implementing custom ownership or role-gating modifiers (such as onlyOwner) protecting privileged functions like ERC20 mint().
- **WHY:** Evaluating a comparison without require() or revert() does not halt execution, so control flows past _; into the protected function body and lets any unprivileged attacker invoke mint() and seize the token supply.
- **PROOF:** zero dimension security (Access-Control-vulnerability - Practical | Smart Contract Hacking | episode 1) where the custom onlyOwner modifier checked msg.sender against owner without reverting, letting the attacker signer call mint() and seize all tokens. ([source](https://www.youtube.com/watch?v=cnpcD0RW42k))

### `DEFI-331` — hardhat_exploit_testing (`PRIMARY`)
- **DON'T:** DO NOT test privileged Solidity functions exclusively with the deployer signer; explicitly reconnect the contract via .connect(attacker) in Hardhat.
- **WHEN:** Writing TypeScript and Ethers exploit tests in Hardhat to verify that only the constructor's msg.sender owner can invoke mint or admin functions.
- **WHY:** Because the EVM constructor executes once at deploy time and assigns owner to the deployer, calling functions with the default factory signer automatically satisfies owner checks and hides missing revert enforcement from external callers.
- **PROOF:** zero dimension security (Access-Control-vulnerability - Practical | Smart Contract Hacking | episode 1) deploying ZeroDimensionToken with the owner signer and calling token.connect(attacker).mint(...) in Hardhat to prove an unprivileged address could mint the balance. ([source](https://www.youtube.com/watch?v=cnpcD0RW42k))

### `DEFI-005` — arbitrage_and_execution (`ENCYC`)
- **DON'T:** NEVER size or lever statistical arbitrage or convergence trades (such as merger arbitrage between similar assets) as risk-free academic arbitrage.
- **WHEN:** When trading spreads between similar rather than identical cash-flow assets, across non-simultaneous legs, or where transaction costs and currency/derivative exposures exist.
- **WHY:** True academic arbitrage requires zero negative cash flow in every probabilistic and temporal state after transaction costs; merely similar assets lack identical payoff states, so interim price fluctuations compress profit margins and currency or derivative devaluation turns expected convergence profits into realized losses.
- **PROOF:** Economic arbitrage definition vs. practical/statistical arbitrage risks in Arbitrage (Wikipedia): non-identical assets and execution gaps expose trades to price fluctuations and currency or derivative devaluation. ([source](https://en.wikipedia.org/wiki/Arbitrage))

### `DEFI-006` — arbitrage_and_execution (`ENCYC`)
- **DON'T:** NEVER model, backtest, or size market executions under the assumption that algorithmic trading or software quotes eliminate slippage.
- **WHEN:** Whenever executing trades against finite order-book or liquidity depth, non-trivial order sizes, and non-zero market friction.
- **WHY:** Market impact, finite liquidity, and frictional costs strictly separate the execution price indicated by trading software from the actual realized fill price; assuming zero slippage systematically overstates strategy edge and causes live fills to underperform backtests.
- **PROOF:** Slippage mechanics in Slippage (finance) (Wikipedia): algorithmic trading reduces slippage and can be backtested, but eliminating slippage is impossible. ([source](https://en.wikipedia.org/wiki/Slippage_%28finance%29))

### `DEFI-008` — bridges_and_sidechains (`ENCYC`)
- **DON'T:** DO NOT concentrate hundreds of millions in bridged assets on a custom, studio-operated sidechain without high-assurance independent bridge and validator security.
- **WHEN:** When an application bridges high-value Ethereum L1 liquidity onto a dedicated, narrower-validator sidechain to avoid L1 fees or latency.
- **WHY:** Moving custody onto a studio-built sidechain concentrates enormous TVL behind a much smaller security perimeter than Ethereum mainnet; state-sponsored attackers (such as Lazarus Group) targeting that sidechain compromise the bridge/network directly and drain hundreds of millions in a single breach.
- **PROOF:** March 2022 compromise of Sky Mavis's Ronin Network (Axie Infinity's Ethereum-linked sidechain), in which hackers linked to North Korea's Lazarus Group stole approximately US$620 million in cryptocurrency. ([source](https://en.wikipedia.org/wiki/Axie_Infinity))

### `DEFI-009` — consensus_and_cryptoeconomics (`ENCYC`)
- **DON'T:** NEVER deploy a digital currency or offline payment scheme without either a centralized blind-signature authority, offline secret splitting, or decentralized consensus (proof-of-work or proof-of-stake).
- **WHEN:** Whenever digital value units can be copied or concurrently submitted to multiple recipients without a globally enforced uniqueness or ordering check.
- **WHY:** Without cryptographic exclusivity or consensus ordering over state transitions, the same currency unit can be spent multiple times, generating unbacked duplicate currency that causes supply inflation, devalues the currency, and destroys user trust.
- **PROOF:** Double-spending attack dynamics and cryptographic/consensus defenses (blind signatures, secret splitting, PoW, PoS) in Double-spending (Wikipedia). ([source](https://en.wikipedia.org/wiki/Double-spending))

### `DEFI-010` — consensus_and_cryptoeconomics (`ENCYC`)
- **DON'T:** DO NOT weight governance, voting, or reputation systems one-per-identity in a permissionless or pseudonymous network.
- **WHEN:** When creating new pseudonymous identities has near-zero marginal cost relative to the influence, voting power, or rewards gained per identity.
- **WHY:** An attacker can cheaply manufacture a large fleet of pseudonymous identities and aggregate their weight to gain disproportionate influence over the network, subverting reputation, governance, or allocation rules.
- **PROOF:** Sybil attack ("pseudospoofing") mechanism named by Brian Zill (Microsoft Research, 2002) and earlier analyzed by L. Detweiler on the Cypherpunks mailing list. ([source](https://en.wikipedia.org/wiki/Sybil_attack))

### `DEFI-011` — consensus_and_cryptoeconomics (`ENCYC`)
- **DON'T:** DO NOT execute an irregular state-change hard fork on a live public blockchain assuming the unaltered ledger history will disappear cleanly.
- **WHEN:** When an irregular state rollback divides miners, node operators, and users over ledger immutability.
- **WHY:** Because the pre-fork software and ledger history are open source and locally verifiable, dissenting miners and nodes continue validating transactions on the unaltered chain, producing a permanent network split and two competing native assets (ETH and ETC).
- **PROOF:** Permanent Ethereum (ETH) vs. Ethereum Classic (ETC) chain split following the July 20, 2016 DAO hard fork, with ETC remaining a live proof-of-work smart-contract chain even after Ethereum's 2022 proof-of-stake transition. ([source](https://en.wikipedia.org/wiki/Ethereum_Classic))

### `DEFI-052` — fraud_and_custody (`ENCYC`)
- **DON'T:** DO NOT send irreversible cryptocurrency prepayments (such as Bitcoin or Monero) to counterparties whose real identity and physical location are unknown when fulfillment is delayed.
- **WHEN:** When orders settle asynchronously after upfront cryptocurrency payment to pseudonymous or unlocated sellers.
- **WHY:** Crypto payments lack chargeback or reversal mechanisms, and delayed shipping creates a time lag before buyers realize orders have stopped fulfilling; a scammer collects payments across many unshipped orders and vanishes with zero technical or legal recovery path.
- **PROOF:** Exit scam / rug pull prepayment failure mode documented in Exit scam (Wikipedia) for Bitcoin and Monero darknet/unregulated transactions. ([source](https://en.wikipedia.org/wiki/Exit_scam))

### `DEFI-062` — mev_and_front_running (`ENCYC`)
- **DON'T:** DO NOT route or expose large pending block orders through unmonitored order management systems or intermediaries prior to execution.
- **WHEN:** When a pending transaction is large enough to move the underlying asset's price and advance nonpublic knowledge of the order leaks before execution.
- **WHY:** Informed front-runners buy ahead of pending buy orders (or sell ahead of sell orders); in large schemes their front-running volume approaches or exceeds the victim's own order, consuming liquidity and pushing the market price away from the victim's target price before its first order is even placed.
- **PROOF:** Block-order tailgating/front-running mechanics in Front running (Wikipedia), where leaked order flow enables third parties to place pre-emptive orders matching or exceeding the victim's size. ([source](https://en.wikipedia.org/wiki/Front_running))

### `DEFI-063` — mev_and_front_running (`ENCYC`)
- **DON'T:** NEVER trade ahead of nonpublic customer or institutional order flow by disguising execution through undisclosed accounts of relatives, confederates, or third-party brokers.
- **WHEN:** When insiders or employees with access to an order management system observe consistent price moves following large client trades and feed advance order data to external accounts.
- **WHY:** Profiting from nonpublic order information at the expense of customers or public markets constitutes illegal market manipulation; repeated pre-trade fills ahead of large institutional flow create detectable execution correlations across external brokers that trigger regulatory enforcement.
- **PROOF:** 2003 US mutual fund late-trading and front-running scandal triggered by NY Attorney General Eliot Spitzer's complaint against Bank of America and an SEC investigation implicating Edward D. Jones & Co., Goldman Sachs, Morgan Stanley, and Strong Mutual Funds. ([source](https://en.wikipedia.org/wiki/Front_running))

### `DEFI-072` — privacy_and_aml (`ENCYC`)
- **DON'T:** DO NOT treat pseudonymous addresses on public blockchains such as Bitcoin as private or untraceable without multi-input pooling and randomized timing.
- **WHEN:** When sending funds directly between addresses on a public-ledger cryptocurrency where every transaction is permanently visible.
- **WHY:** Because public blockchains publish the complete ledger of all transactions, observers can trace coin flows from destination addresses back to the original funding source unless inputs from multiple users are pooled together over a large, randomized time window.
- **PROOF:** Public-ledger transaction-graph traceability motivating mixing services in Cryptocurrency tumbler (Wikipedia). ([source](https://en.wikipedia.org/wiki/Cryptocurrency_tumbler))

### `DEFI-076` — reentrancy_and_recursive_calls (`ENCYC`)
- **DON'T:** NEVER permit recursive or reentrant external calls inside a value-transferring smart contract function without guarding contract state against repeated invocation.
- **WHEN:** When writing or deploying smart contracts that hold and transfer Ether or tokens while making external calls that can trigger recursive callbacks.
- **WHY:** Recursive calls re-enter the transfer logic before the contract prevents repeated withdrawals, allowing an attacker to drain committed Ether across multiple recursive invocations.
- **PROOF:** The DAO bug (June 17, 2016): an attack exploiting vulnerabilities including recursive calls resulted in the transfer of 3.6 million Ether (~$50M, about a third of the 11.5 million Ether committed to The DAO). ([source](https://en.wikipedia.org/wiki/List_of_software_bugs))

### `DEFI-077` — smart_contract_security_and_legal (`ENCYC`)
- **DON'T:** DO NOT assume an on-chain Turing-complete smart contract is legally equivalent to or automatically enforces a binding "smart legal contract."
- **WHEN:** When commercial parties encode agreement mechanics in Solidity/on-chain code without a traditional natural-language legally binding contract backing those terms.
- **WHY:** A smart contract is strictly a machine transaction protocol that automates execution of coded rules; unlike a smart legal contract—which pairs machine-readable code with a traditional natural-language legally binding agreement—on-chain code alone provides no legal enforceability for uncoded terms or off-chain disputes.
- **PROOF:** Structural distinction between automated smart contracts (Nick Szabo; Vitalik Buterin 2014 Ethereum white paper on Solidity) and smart legal contracts in Smart contract (Wikipedia). ([source](https://en.wikipedia.org/wiki/Smart_contract))

### `DEFI-078` — smart_contract_security_and_legal (`ENCYC`)
- **DON'T:** DO NOT lock large crowdfunded capital pools inside open-source, management-free smart contracts lacking emergency containment or fail-safe governance.
- **WHEN:** When a smart contract aggregates massive investor-directed capital on-chain with publicly auditable code and zero conventional management or pause authority.
- **WHY:** Open-source visibility allows adversaries to locate and exploit subtle code vulnerabilities while the lack of a management structure or internal circuit breaker leaves the contract unable to halt ongoing drainage, enabling wholesale siphoning of funds and destroying token liquidity and exchange listings.
- **PROOF:** The DAO hack (June 2016), in which attackers exploited open-source contract code with no management structure or board to siphon one-third of The DAO's Ether into a subsidiary account, followed by Poloniex and Kraken delistings by September 2016. ([source](https://en.wikipedia.org/wiki/The_DAO))

### `DEFI-085` — stablecoins_and_pegs (`ENCYC`)
- **DON'T:** DO NOT architect or hold an algorithmic stablecoin whose peg stability depends on an endogenous, protocol-issued reserve cryptocurrency rather than exogenous hard reserves.
- **WHEN:** When market confidence breaks and both the algorithmic stablecoin and its endogenous reserve token must absorb depeg pressure simultaneously.
- **WHY:** Coupling an algorithmic supply-demand peg to an endogenous protocol reserve token means the reserve asset's solvency depends on confidence in the stablecoin itself; when confidence fails, both tokens collapse simultaneously, forcing chain halts and evaporating billions in market capitalization within days.
- **PROOF:** May 2022 collapse of Terra's algorithmic stablecoin TerraUSD (UST) and associated reserve asset LUNA, forcing a temporary halt of the Terra blockchain, wiping out nearly $45 billion in market capitalization within a week, and leading to Terraform Labs' January 21, 2024 bankruptcy. ([source](https://en.wikipedia.org/wiki/Terra_%28blockchain%29))

## Tier A — Empirical Failure Modes & Postmortems (86)

### `DEFI-089` — exploit_validation (`PRIMARY`)
- **DON'T:** NEVER treat a static vulnerability pattern match as a confirmed exploit without verifying execution triggerability and net financial loss.
- **WHEN:** When triaging automated vulnerability reports or evaluating LLM-generated PoCs without iterative execution feedback.
- **WHY:** Pattern matches frequently sit on unreachable code paths or produce zero extractable profit, inflating false positives during triage.
- **PROOF:** V2E exploit-validation evaluation on 264 manually labeled contracts (arXiv:2604.13611v2). ([source](http://arxiv.org/abs/2604.13611v2))

### `DEFI-091` — llm_vulnerability_detection (`PRIMARY`)
- **DON'T:** DO NOT train or deploy end-to-end LLMs directly on raw smart contract text without CFG/DFG-grounded atomic task decomposition.
- **WHEN:** When detecting reentrancy with LLMs under constrained labeled vulnerability data.
- **WHY:** Without decomposing into external-call identification, state updates, and CFG/DFG data-flow ordering, LLMs underperform traditional static analyzers.
- **PROOF:** Compositional generalization experiments in arXiv:2601.06914v1 reaching 98.2% accuracy and +20% recall on 31 real-world contracts via Slither CFG/DFG decomposition. ([source](http://arxiv.org/abs/2601.06914v1))

### `DEFI-094` — security_benchmarking (`PRIMARY`)
- **DON'T:** DO NOT benchmark Ethereum smart-contract analysis tools on mainnet contract datasets without accounting for zero-interaction 'failed honeypots'.
- **WHEN:** When academic researchers or engineers evaluate static analyzers or security tools against scraped Ethereum mainnet contracts.
- **WHY:** Honeypot authors deploy test contracts on mainnet containing intentional compiler/language traps that receive zero real user transactions, skewing false-positive/detection-rate benchmarks if treated as organic contracts.
- **PROOF:** Trail of Bits honeypot research found a large minority of mainnet honeypot contracts had zero interactions and likely served as developer testing environments that can skew academic tool effectiveness metrics. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/honeypots/README.md))

### `DEFI-095` — static_analysis_and_auditing (`PRIMARY`)
- **DON'T:** DO NOT rely on traditional single-contract bug detectors alone to verify composable DeFi protocols.
- **WHEN:** When auditing multi-contract DeFi protocols whose invariants span external integrations and economic state transitions.
- **WHY:** Traditional detectors analyze isolated syntactic patterns and miss multi-step cross-protocol business-logic exploits.
- **PROOF:** Empirical evaluation of 42 detection tools and 8 automated repair tools in arXiv:2309.02391v2. ([source](http://arxiv.org/abs/2309.02391v2))

### `DEFI-096` — static_analysis_and_auditing (`PRIMARY`)
- **DON'T:** DO NOT treat local intra-contract static warnings without inter-contract slicing and reachability verification as sufficient for complex smart contracts.
- **WHEN:** When scanning complex multi-contract Solidity systems where existing static tools drop below 10% F1.
- **WHY:** Without Inter-contract Program Dependency Graph slicing and symbolic reachability verification, tools miss cross-contract paths and emit excessive unreachable warnings.
- **PROOF:** SliSE evaluation against 8 SOTA tools (arXiv:2403.11254v1), where prior tools peaked at 9.26% F1 vs 78.65% F1 for SliSE. ([source](http://arxiv.org/abs/2403.11254v1))

### `DEFI-097` — static_analysis_and_auditing (`PRIMARY`)
- **DON'T:** DO NOT ship raw alerts from a single rule-based reentrancy scanner directly to developers or CI gates without secondary filtering.
- **WHEN:** When running off-the-shelf reentrancy detectors across diverse production contracts, where baseline average precision is 0.5%.
- **WHY:** Overwhelming false positives degrade triage trust while fixed rules fail to generalize to novel reentrancy patterns.
- **PROOF:** ReEP evaluation of 8 SOTA reentrancy tools (arXiv:2402.09094v2), showing 0.5% raw average precision rising to 73%–83.6% with cross-tool verification. ([source](http://arxiv.org/abs/2402.09094v2))

### `DEFI-098` — static_analysis_and_auditing (`PRIMARY`)
- **DON'T:** DO NOT assume developer adherence to academic security fixes in Reentrancy or Arithmetic extends to Denial of Service, Bad Randomness, or Time Manipulation.
- **WHEN:** When auditing patches for DoS, Bad Randomness, or Time Manipulation in open-source Solidity codebases.
- **WHY:** Lower guideline adherence and literature gaps push developers toward ad-hoc fixes with inconsistent long-term sustainability.
- **PROOF:** Empirical DASP Top 10 GitHub commit study in arXiv:2504.12443v2 identifying 27 undocumented practical fix patterns. ([source](http://arxiv.org/abs/2504.12443v2))

### `DEFI-100` — vulnerability_benchmarks (`PRIMARY`)
- **DON'T:** NEVER evaluate or train modern DeFi security detectors on outdated Solidity v0.4 vulnerability datasets.
- **WHEN:** When benchmarking LLM or static analyzers intended for contemporary DeFi protocols.
- **WHY:** Legacy v0.4 compiler semantics and bug patterns do not reflect modern Solidity architectures or real-world DeFi exploit classes.
- **PROOF:** Bastet dataset analysis (arXiv:2606.03387v1) contrasting v0.4 datasets against 394 modern Code4rena audits (1.49B USD lost in 2024). ([source](http://arxiv.org/abs/2606.03387v1))

### `DEFI-101` — vulnerability_benchmarks (`PRIMARY`)
- **DON'T:** NEVER accept unverified automated or LLM-generated vulnerability annotations as ground truth in security datasets.
- **WHEN:** When curating training or evaluation corpora for smart contract vulnerability detection.
- **WHY:** Automated and LLM labelers inject hallucination-driven label noise that corrupts detector evaluation and training signals.
- **PROOF:** Bastet expert consensus annotation methodology across 849 findings (arXiv:2606.03387v1). ([source](http://arxiv.org/abs/2606.03387v1))

### `DEFI-102` — vulnerability_benchmarks (`PRIMARY`)
- **DON'T:** NEVER use coarse single-layer labels to categorize real-world DeFi audit vulnerabilities.
- **WHEN:** When modeling DeFi business-logic flaws rather than isolated syntactic bugs.
- **WHY:** Single-layer tags collapse distinct root causes and business-logic semantics, obscuring why complex DeFi protocols actually fail.
- **PROOF:** Bastet two-layer taxonomy (46 Tags, 77 Subtags) over 4,402 Code4rena findings (arXiv:2606.03387v1). ([source](http://arxiv.org/abs/2606.03387v1))

### `DEFI-103` — vulnerability_benchmarks (`PRIMARY`)
- **DON'T:** NEVER select or benchmark smart contract vulnerability scanners using synthesized test suites alone.
- **WHEN:** When comparing Reentrancy (RE) and Unhandled Exceptions (UX) analyzers for production deployment.
- **WHY:** Synthesized benchmarks skew toward artificial idioms that invert tool rankings relative to real-world crowdsourced contracts.
- **PROOF:** SCRUBD benchmark across 6 tools (arXiv:2412.09935v1), where Sailfish led synthesized RE sets while Slither led real-world crowdsourced RE and UX sets. ([source](http://arxiv.org/abs/2412.09935v1))

### `DEFI-128` — solodit_push_withdrawal_dos (`PRIMARY`)
- **DON'T:** DO NOT push funds directly to recipients inside withdrawal or payout distribution flows instead of using a pull-based withdrawal pattern.
- **WHEN:** When a smart contract distributes or returns assets to users during withdrawal operations.
- **WHY:** Push-based withdrawals execute transfers within the protocol's control flow, allowing withdrawal execution to be disrupted and causing denial of service unless users independently claim funds via a pull pattern.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-DOSA-1 (Denial-Of-Service Attack: withdrawal pattern) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-130` — solodit_two_tx_frontrunning (`PRIMARY`)
- **DON'T:** NEVER split a state-sensitive action across two separate transactions without locking or validating against intervening calls.
- **WHEN:** When a user workflow requires submitting two sequential transactions to complete one logical action.
- **WHY:** Separating an action across two transactions exposes a public mempool window between the first and second call where an attacker can intervene and alter contract state before completion.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-FrA-2 (Front-running Attack: two-transaction actions) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-134` — solodit_sybil_user_count_quorum (`PRIMARY`)
- **DON'T:** NEVER base governance quorums or utilization rewards on the raw count of distinct participating addresses.
- **WHEN:** When a quorum threshold, eligibility gate, or reward distribution scales with the number of user addresses.
- **WHY:** Creating and funding many alternative addresses on-chain is trivial, allowing a single actor to simulate multiple users and game address-count quorums or utilization-based rewards.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-SybilAttack-1 (Sybil Attack: number of users) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-135` — solodit_single_step_privilege_transfer (`PRIMARY`)
- **DON'T:** DO NOT implement critical privilege or ownership transfers as a single-step immediate overwrite.
- **WHEN:** When transferring admin, owner, or critical privileged roles to a new address.
- **WHY:** A one-step transfer immediately reassigns privileges without confirmation from the recipient, leaving no safeguard against unintentional misconfiguration or malicious owner changes.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-AC-4 (Access Control: transfer of privileges) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-142` — payable_unrecovered_eth_lock (`PRIMARY`)
- **DON'T:** DO NOT retain partial msg.value in a payable function unless the contract provides a reachable ETH withdrawal path.
- **WHEN:** When a contract exposes payable functions that do not forward or refund the entire msg.value received.
- **WHY:** Any residual ETH left in the contract after execution becomes permanently locked and unrecoverable if no sweep or withdrawal mechanism exists.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-Payment-7 (untransferred msg.value locked when no withdraw method exists). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-159` — paused_protocol_debt_accrual_trap (`PRIMARY`)
- **DON'T:** NEVER allow user debt to continue accruing while simultaneously blocking debt repayment during a protocol pause.
- **WHEN:** Implementing emergency pause mechanisms on lending, borrowing, or debt protocols with active user positions.
- **WHY:** If a protocol blocks debt repayment during a paused state while continuing to accrue debt on existing positions, users cannot manage or close their positions and accumulate unpayable liabilities while paused.
- **PROOF:** Solodit/Cyfrin SOL-CR-1: Emergency pause accounting failure when users cannot repay debt while debt continues accruing. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-167` — external_call_gas_exhaustion (`PRIMARY`)
- **DON'T:** DO NOT perform state-critical post-call logic without reserving sufficient gas for tasks after an external call.
- **WHEN:** When making low-level external calls to arbitrary or external contracts followed by required cleanup or accounting.
- **WHY:** An external call that consumes all forwarded gas can starve post-call operations of gas, causing subsequent protocol actions to halt.
- **PROOF:** Cyfrin Audit Checklist SOL-EC-7: external calls consuming all available gas halt subsequent post-call actions unless gas is reserved. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-171` — paired_function_state_symmetry (`PRIMARY`)
- **DON'T:** NEVER implement inverse state-transition pairs without symmetrically reversing every field updated on entry.
- **WHEN:** When writing paired functions such as deposit/withdraw, add/delete, or whitelist enrollment and removal.
- **WHY:** Asymmetries such as leaving fields set, skipping counter decrements, or omitting a removal path leave orphaned or inconsistent state across protocol lifecycles.
- **PROOF:** Cyfrin Audit Checklist SOL-Heuristics-16: asymmetric deposit/withdraw or add/delete pairs fail to undo prior state changes and corrupt invariants. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-172` — aave_pause_dependency_freeze (`PRIMARY`)
- **DON'T:** DO NOT assume Aave protocol interactions always succeed without handling upstream Aave pause states.
- **WHEN:** When integrating lending, vault, or yield strategies that route user operations through Aave pools.
- **WHY:** When Aave is paused, external calls to its pools fail, freezing dependent contract workflows unless pause-resilient fallback behavior exists.
- **PROOF:** Cyfrin Audit Checklist SOL-Integrations-AC-3: pausing Aave blocks protocol interactions with Aave pools and requires explicit pause handling. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-178` — rocketpool_reth_burn_liquidity_dos (`PRIMARY`)
- **DON'T:** DO NOT invoke Rocket Pool rETH burn() unconditionally without checking RocketDepositPool ETH liquidity or handling reverts gracefully.
- **WHEN:** When integrating Rocket Pool rETH redemptions in withdrawal queues, vaults, or liquidation flows on Ethereum.
- **WHY:** When RocketDepositPool holds insufficient ETH for the redemption, rETH burn() reverts unconditionally, causing denial-of-service or stuck user funds in protocols that lack liquidity pre-checks or graceful revert handling.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-LSD-rETH-3 (RocketDepositPool insufficient ether burn() revert) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-219` — zero_dust_tx_dos (`PRIMARY`)
- **DON'T:** DO NOT accept zero-amount or sub-minimum dust transactions in state-mutating protocol entrypoints
- **WHEN:** When a contract stores per-transaction entries, queues, or iterates over user-initiated operations
- **WHY:** Without a minimum transaction amount threshold, attackers can submit zero-value or dust transactions at minimal capital cost to clog processing queues or exhaust protocol resources via dust spamming.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-DOSA-2 ("Is there a minimum transaction amount enforced?"): zero-amount and dust transactions enable resource-clogging DoS spamming when no minimum threshold is enforced. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-220` — dust_frontrunning_revert (`PRIMARY`)
- **DON'T:** NEVER allow negligible dust-amount calls from an arbitrary caller to mutate shared preconditions checked by subsequent user transactions
- **WHEN:** When user transactions depend on shared protocol state, balances, or thresholds observable in the public mempool
- **WHY:** An attacker observing a pending legitimate transaction can front-run it with a negligible dust amount that alters the checked state or execution flow, causing the victim's transaction to revert.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-FrA-3 ("Can users maliciously cause others' transactions to revert by preempting with dust?"): preempting legitimate calls with non-material dust amounts breaks state assumptions and triggers reverts. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-221` — block_timestamp_manipulation (`PRIMARY`)
- **DON'T:** DO NOT rely on block.timestamp for tight sub-minute time-sensitive deadlines, randomness, or state transitions
- **WHEN:** When contract execution gates, auctions, or time-sensitive logic depend on small timestamp windows
- **WHY:** Block producers can manipulate block.timestamp by several seconds within protocol consensus bounds, shifting time-dependent branch evaluations or expiration checks in their favor.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-MA-1 ("Is block.timestamp used for time-sensitive operations?"): block producers can skew block.timestamp by several seconds to game time-dependent contract logic. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-222` — dex_spot_price_flashloan (`PRIMARY`)
- **DON'T:** NEVER compute asset valuations or collateral prices directly from instantaneous DEX liquidity pool spot reserves
- **WHEN:** When a DeFi protocol prices collateral, liquidations, swaps, or shares on-chain using AMM pool data
- **WHY:** Spot prices read directly from DEX liquidity pool reserves can be distorted within a single transaction using flash loans that temporarily drain or skew one side of the pool, enabling undercollateralized borrows or favorable swaps.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-PMA-2 ("Is the price calculated from DEX liquidity pool spot prices?"): flash loans temporarily drain or skew DEX liquidity pools, corrupting instantaneous spot price readings. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-223` — cross_chain_signature_replay (`PRIMARY`)
- **DON'T:** NEVER verify off-chain user signatures without binding them to a chain-specific domain separator or chain ID
- **WHEN:** When a protocol deploys identical signature-verifying contracts across multiple EVM chains or forks
- **WHY:** A valid ECDSA/EIP-712 signature generated for execution on one chain remains cryptographically valid if replayed on another chain with the same contract address and state, enabling unauthorized execution.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-ReplayAttack-2 ("Is there protection against replaying signatures on different chains?"): signatures lacking chain-specific parameters or domain separators can be replayed across chains. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-224` — storage_array_delete_gaps (`PRIMARY`)
- **DON'T:** DO NOT use Solidity's delete keyword alone to remove an element from a dynamic storage array
- **WHEN:** When removing active entries from an indexed storage array that subsequent logic iterates over or counts by length
- **WHY:** Calling delete arr[i] only resets the slot at index i to its default zero value without shrinking array.length or shifting elements, leaving zeroed gaps that corrupt length-based accounting and iteration.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-AL-4 ("How does the protocol remove an item from an array?"): Solidity delete resets the element without rearranging or shrinking the array, requiring swap-and-pop instead. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-225` — batch_transfer_dust_residual (`PRIMARY`)
- **DON'T:** DO NOT distribute pooled funds across shareholders in a loop using proportional division without assigning residual dust to the final transfer
- **WHEN:** When a contract iterates over a list of recipients to pay out funds proportionally to their shares
- **WHY:** Integer truncation in per-recipient share calculations causes the sum of loop payouts to fall slightly below the total pool balance, leaving unallocated dust funds trapped or breaking exact-balance invariants.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-AL-12 ("Is there a loop to handle batch fund transfer?"): share-based batch payouts accumulate unallocated dust unless the last iteration transfers the remaining residual. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-226` — solidity_inheritance_order (`PRIMARY`)
- **DON'T:** DO NOT declare multiple-inheritance contracts in arbitrary order instead of most-base-like to most-derived
- **WHEN:** When a Solidity contract inherits from multiple base contracts that share state variables, constructors, or overridden functions
- **WHY:** Solidity C3 linearization resolves storage layout, variable initialization, and super dispatch based on the declared inheritance list; ordering derived contracts before base-like ones breaks expected initialization and override resolution.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-Inheritance-4 ("Does the inheritance order matter?"): misordered inheritance chains distort C3 linearization, storage allocation, and base contract initialization. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-227` — nested_struct_mapping_delete (`PRIMARY`)
- **DON'T:** NEVER rely on delete on a mapping value or struct containing nested mappings or dynamic inner structures to clear inner state
- **WHEN:** When deleting entries from a mapping whose value is a struct containing nested mappings or inner fields
- **WHY:** In Solidity, deleting an outer struct or mapping entry only zeroes its top-level primitive storage slots; nested mappings inside the struct retain their hashed storage keys and old values, causing stale data resurrection if the key is reused.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-Map-1 ("Is there need to delete the existing item from a map?"): deleting a nested structure only resets top-level fields to zero while leaving inner fields intact. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-228` — division_before_multiplication (`PRIMARY`)
- **DON'T:** DO NOT perform integer division before multiplication in Solidity fixed-point or proportional math
- **WHEN:** When computing pro-rata shares, fees, exchange rates, or rewards using integer arithmetic
- **WHY:** Solidity integer division truncates remainders toward zero immediately; dividing before multiplying discards fractional bits early and scales up the truncation error when multiplied afterward.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-Math-4 ("Is there any case where dividing is done before multiplication?"): integer division prior to multiplication permanently truncates precision that subsequent multiplication amplifies. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-242` — solidity_library_abi_events (`PRIMARY`)
- **DON'T:** NEVER use contract types as parameters in events declared inside Solidity libraries on compiler versions 0.3.0 through 0.4.25.
- **WHEN:** When compiling Solidity libraries targeting compiler versions between 0.3.0 and 0.4.25 inclusive that emit events.
- **WHY:** Compiler versions 0.3.0 through 0.4.25 compute an incorrect event signature hash when a library event uses a contract type, corrupting off-chain event topic filtering and indexer decoding.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-SVI-34: library events taking contract types in Solidity 0.3.0~0.4.25 produce an incorrect event signature hash. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-243` — solidity_exponentiation_arithmetic (`PRIMARY`)
- **DON'T:** NEVER pass an exponent type narrower than 256 bits to the Solidity ** exponentiation operator on compiler versions ~0.4.24 or earlier.
- **WHEN:** When writing exponentiation expressions with ** in legacy Solidity codebases compiled with ~0.4.24 or older.
- **WHY:** In Solidity ~0.4.24 and earlier, using the ** operator with an exponent type shorter than 256 bits produces unexpected arithmetic values, silently corrupting fixed-point scaling, interest rates, or token math.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-SVI-38: exponentiation (**) with an exponent type shorter than 256 bits in Solidity ~0.4.24 yields unexpected values. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-244` — solidity_inheritance_data_location (`PRIMARY`)
- **DON'T:** DO NOT change parameter or return data locations between calldata and memory when overriding internal or public functions in Solidity 0.6.9 through 0.8.13.
- **WHEN:** When overriding internal or public virtual functions across inheritance hierarchies under Solidity compiler versions 0.6.9 through 0.8.13.
- **WHY:** Solidity 0.6.9 through 0.8.13 permits calldata/memory mismatches in overridden internal and public signatures, causing the compiler to emit invalid bytecode when those functions are invoked internally via virtual dispatch.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-SVI-46: overriding internal or public functions with memory/calldata data-location mismatches in Solidity 0.6.9~0.8.13 generates invalid code on internal virtual calls. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-245` — emergency_pause_griefing (`PRIMARY`)
- **DON'T:** NEVER gate user withdraw or debt-repayment entrypoints behind a global protocol pause modifier.
- **WHEN:** When implementing an emergency pause mechanism across a DeFi lending, vault, or staking protocol.
- **WHY:** Blocking withdrawals or loan repayments during a global pause traps user collateral and prevents borrowers from deleveraging, enabling a malicious or compromised operator to force liquidations or permanently freeze exits.
- **PROOF:** Cyfrin Solodit checklist SOL-CR-2: global pause mechanisms that block withdraw or repay functions prevent users from exiting or servicing debt while paused. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-246` — amm_swap_slippage_oracle (`PRIMARY`)
- **DON'T:** DO NOT execute a protocol-initiated AMM token swap without first computing minAmountOut from a validated, manipulation-resistant rate source.
- **WHEN:** When a smart contract routes funds through an AMM swap on behalf of the protocol or pooled users.
- **WHY:** Executing a swap without a pre-calculated minAmountOut (or deriving it from an unvalidated or manipulable price source) lets MEV searchers sandwich the transaction, extracting value through unfavorable swap execution rates.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-AS-11: protocols integrating AMMs without pre-determining minAmountOut from trustworthy rates suffer unfavorable rates and sandwich attacks. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-247` — same_block_flashloan_defense (`PRIMARY`)
- **DON'T:** NEVER allow users to withdraw funds in the same block as a deposit, loan, or state-changing protocol interaction when flashloan vectors apply.
- **WHEN:** When designing DeFi pools, staking vaults, or reward distributors exposed to flash-borrowed capital within a single transaction or block.
- **WHY:** Permitting deposit and withdrawal within the same block lets an attacker deploy zero-capital flashloan liquidity to distort share prices, voting weights, or reward snapshots and exit with profit before the block closes.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-FlashLoan-1: allowing withdrawals in the same block as deposits or loan actions enables flashloan attacks. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-248` — balance_accounting_desync (`PRIMARY`)
- **DON'T:** DO NOT rely on token.balanceOf(address(this)) or address(this).balance as the source of truth for protocol internal accounting.
- **WHEN:** When tracking user deposits, pool reserves, or share exchange rates in contracts that hold ERC20 tokens or native ETH.
- **WHY:** Anyone can send ERC20 tokens via direct transfer (or force-send ETH via selfdestruct or coinbase) bypassing protocol deposit hooks, inflating raw balances and breaking share-price, reserve, or solvency accounting.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-General-3: direct asset transfers outside protocol logic break accounting whenever contracts rely on balanceOf or address.balance. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-249` — pool_dust_boundary_edge_case (`PRIMARY`)
- **DON'T:** DO NOT assume a pool or vault drains cleanly to zero without explicitly handling a 1-wei residual balance state.
- **WHEN:** When pool withdrawals, fee rounding, or share burns can leave a minimal 1-wei residual amount in the contract.
- **WHY:** Leaving 1 wei in a pool without explicit dust-handling logic causes rounding discrepancies, division-by-zero or underflow edge cases on subsequent interactions, or permanently locked residual funds.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-General-7: leaving a 1 wei residual amount in a pool creates accounting discrepancies or locked funds. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-250` — liquidation_frontrun_griefing (`PRIMARY`)
- **DON'T:** NEVER allow borrowers to block or invalidate pending liquidations by front-running with a tiny collateral top-up.
- **WHEN:** When a lending protocol permits permissionless collateral additions on underwater or near-threshold positions in the public mempool.
- **WHY:** A borrower monitoring the mempool can front-run a liquidator's transaction by adding a minimal amount of collateral to push health just above the threshold, causing liquidator transactions to revert and griefing protocol solvency.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-Lending-6: users can grief liquidators and prevent liquidation by front-running and slightly increasing collateral. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-251` — same_tx_self_collateral_manipulation (`PRIMARY`)
- **DON'T:** DO NOT allow the same token to be both lent (deposited as collateral) and borrowed within a single transaction.
- **WHEN:** When building lending markets that permit atomic multi-action execution or flash-assisted position management.
- **WHY:** Lending and borrowing the identical asset within one transaction lets an attacker combine flash loans or rapid price inflation to artificially loop leverage, manipulate utilization or accounting, and drain protocol liquidity atomically.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-Lending-10: permitting the same token to be lent and borrowed in a single transaction exposes lending protocols to rapid price inflation and flash-loan exploits. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-252` — lsd_repricing_sandwich_attack (`PRIMARY`)
- **DON'T:** NEVER pair public-mempool staking exchange-rate repricing updates with instant ETH withdrawals in a Liquid Staking protocol.
- **WHEN:** When a liquid staking ERC20 token accrues rewards via periodic on-chain exchange-rate updates and supports immediate redemption.
- **WHY:** Because staking rewards monotonically raise the ERC20-to-ETH exchange rate, an attacker can front-run the repricing transaction with a large ETH deposit and immediately back-run it with an instant withdrawal at the higher rate, draining ETH risk-free; repricing must go through private mempools alongside withdrawal queues.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-LSD-2: instant withdrawals allow a risk-free sandwich attack around exchange-rate repricing updates (front-run deposit, back-run withdraw) to drain ETH. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-253` — indexed_storage_pointer_corruption (`PRIMARY`)
- **DON'T:** NEVER update gas-optimized parallel or indexed storage structures for operators and validators without enforcing cross-structure index invariants.
- **WHEN:** When storing operator, validator, or delegation state across multiple inter-related mappings or arrays that reference each other by index to save gas.
- **WHY:** Update functions that overwrite records containing indexes into another storage location without updating or validating the reciprocal reference silently desynchronize the linked structures, corrupting validator and operator accounting.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-LSD-6: functions updating gas-optimized inter-related operator/validator storage structures can corrupt state by overwriting records that hold indexes into another storage location. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-254` — oracle_configuration (`PRIMARY`)
- **DON'T:** NEVER hardcode immutable price feed addresses without an upgrade or fallback mechanism.
- **WHEN:** Integrating external oracle price feeds into immutable smart contracts.
- **WHY:** Deprecated or inaccurate hardcoded feeds cannot be swapped, leaving pricing logic permanently broken.
- **PROOF:** Cyfrin audit-checklist SOL-Defi-Oracle-9 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-255` — amm_spot_price_oracles (`PRIMARY`)
- **DON'T:** DO NOT rely directly on AMM spot prices as an oracle without tamper-resistance checks.
- **WHEN:** Valuing collateral, minting, or liquidating positions using on-chain AMM pool ratios.
- **WHY:** Spot reserves on an AMM can be skewed within a single transaction via flashloans to misprice assets.
- **PROOF:** Cyfrin audit-checklist SOL-Defi-Oracle-13 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-256` — staking_reward_accounting (`PRIMARY`)
- **DON'T:** NEVER mutate staking balances or trigger claims without calling updateRewards first.
- **WHEN:** Executing deposits, withdrawals, transfers, or reward claims in staking contracts.
- **WHY:** Omitting the reward update checkpoint computes payouts against stale global or per-user reward indices.
- **PROOF:** Cyfrin audit-checklist SOL-Defi-Staking-3 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-257` — external_call_gas_griefing (`PRIMARY`)
- **DON'T:** DO NOT forward unbounded or large data payloads to untrusted external addresses.
- **WHEN:** Making external calls where callers or untrusted contracts control payload or return handling.
- **WHY:** Large calldata or return data processing enables gas-exhaustion griefing that stalls execution.
- **PROOF:** Cyfrin audit-checklist SOL-EC-8 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-258` — low_level_call_existence (`PRIMARY`)
- **DON'T:** NEVER perform low-level call, delegatecall, or staticcall without verifying target code exists.
- **WHEN:** Invoking dynamic or user-supplied target addresses using Solidity low-level calls.
- **WHY:** EVM low-level calls return success=true when targeting undeployed or self-destructed addresses.
- **PROOF:** Cyfrin audit-checklist SOL-EC-12 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-259` — merkle_claim_authorization (`PRIMARY`)
- **DON'T:** DO NOT process a Merkle tree claim without verifying msg.sender matches the leaf address.
- **WHEN:** Distributing tokens or permissions via user-submitted Merkle proof claims.
- **WHY:** Leaving msg.sender unbound to the verified leaf lets arbitrary callers hijack or replay valid proofs.
- **PROOF:** Cyfrin audit-checklist SOL-HMT-2 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-260` — try_catch_gas_forwarding (`PRIMARY`)
- **DON'T:** NEVER assume a try/catch block catches failures safely without reserving adequate gas.
- **WHEN:** Wrapping external contract calls in try/catch blocks inside state-transition paths.
- **WHY:** Insufficient forwarded gas triggers unexpected subcall failure and misrouted catch execution.
- **PROOF:** Cyfrin audit-checklist SOL-Heuristics-5 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-261` — protocol_self_actor_aliasing (`PRIMARY`)
- **DON'T:** DO NOT accept protocol-owned contract addresses as normal user or receiver inputs.
- **WHEN:** Validating caller-supplied recipient, spender, or actor addresses in protocol methods.
- **WHY:** Treating internal protocol contracts as external actors corrupts internal balances and invariants.
- **PROOF:** Cyfrin audit-checklist SOL-Heuristics-9 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-262` — memory_to_storage_sync (`PRIMARY`)
- **DON'T:** NEVER mutate a memory copy of state variables without explicitly writing changes back to storage.
- **WHEN:** Caching storage structs or arrays in memory for gas optimization during updates.
- **WHY:** Modifications made to memory variables stay local to execution and leave persistent global state stale.
- **PROOF:** Cyfrin audit-checklist SOL-Heuristics-13 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-263` — operation_associativity_rounding (`PRIMARY`)
- **DON'T:** DO NOT allow split smaller calls to yield a different state than one aggregate call.
- **WHEN:** Implementing deposits, withdrawals, fees, or swaps that accept arbitrary user-chosen amounts.
- **WHY:** Non-associative rounding or fee truncation lets callers split transactions to extract value or evade fees.
- **PROOF:** Cyfrin audit-checklist SOL-Heuristics-17 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-264` — aave_isolated_debt_ceiling (`PRIMARY`)
- **DON'T:** NEVER assume Aave isolated-asset borrows will succeed without handling debt-ceiling saturation.
- **WHEN:** Integrating Aave borrowing flows backed by assets configured in isolation mode.
- **WHY:** Hitting an isolated asset's maximum debt ceiling reverts subsequent borrows and locks dependent flows.
- **PROOF:** Cyfrin audit-checklist SOL-Integrations-AC-8 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-265` — balancer_boosted_pool_supply (`PRIMARY`)
- **DON'T:** DO NOT read totalSupply to measure circulating BPT on a Balancer Boosted Pool.
- **WHEN:** Computing share prices, collateral values, or pool weights for Balancer Boosted Pools.
- **WHY:** Boosted Pools pre-mint Phantom BPT held by the pool itself, so only virtualSupply reflects circulation.
- **PROOF:** Cyfrin audit-checklist SOL-Integrations-Balancer-3 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-266` — chainlink_ccip_extra_args (`PRIMARY`)
- **DON'T:** NEVER hardcode Chainlink CCIP extraArgs parameters directly inside immutable contract logic.
- **WHEN:** Sending cross-chain messages through Chainlink CCIP routers with gas or version configs.
- **WHY:** CCIP protocol upgrades or destination gas changes render rigid hardcoded extraArgs incompatible.
- **PROOF:** Cyfrin audit-checklist SOL-Integrations-Chainlink-CCIP-7 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-272` — rebasing_lst_integration (`PRIMARY`)
- **DON'T:** DO NOT integrate raw rebasing stETH into DeFi accounting logic expecting static balances when wstETH is available.
- **WHEN:** Accepting Lido staked ETH as collateral, vault deposits, or pool reserves in DeFi protocols
- **WHY:** Because stETH is a rebasing token whose token balances mutate externally over time, protocols that cache raw balances or assume non-rebasing ERC20 semantics suffer accounting drift and integration failures that wrapping via non-rebasing wstETH avoids.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-LSD-stETH-1: rebasing stETH accounting complexities vs non-rebasing wstETH ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-273` — uniswap_swap_execution (`PRIMARY`)
- **DON'T:** NEVER bypass the Uniswap Router contract by calling pool.swap() directly in standard protocol swap integrations.
- **WHEN:** Executing token swaps against Uniswap liquidity pools from smart contracts
- **WHY:** Calling pool.swap() directly bypasses the security checks and standardization provided by the Uniswap Router contract, exposing the integration to missing swap safety validations that the Router enforces.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Uniswap-6: direct pool.swap() bypasses Router security mechanisms ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-274` — uniswap_v3_fee_tier (`PRIMARY`)
- **DON'T:** DO NOT hard-code a single Uniswap V3 pool fee tier parameter inside protocol swap functions.
- **WHEN:** Routing or executing Uniswap V3 swaps on-chain across arbitrary token pairs
- **WHY:** Uniswap V3 liquidity for a token pair is fragmented across multiple fee tiers; hard-coding a single fee tier forces swaps through potentially illiquid or wrong pools instead of letting callers supply the active fee tier.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Uniswap-10: hard-coded Uniswap V3 fee tier ignores cross-tier liquidity spread ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-275` — chainlink_vrf_confirmations (`PRIMARY`)
- **DON'T:** DO NOT configure a low Chainlink VRF request confirmation count without evaluating the target chain's re-org depth.
- **WHEN:** Requesting verifiable randomness via Chainlink VRF on blockchains susceptible to chain reorganizations
- **WHY:** Choosing a request confirmation number smaller than the chain's realistic re-org depth exposes VRF randomness requests and fulfillments to chain reorganization risks, undermining randomness finality.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Chainlink-VRF-3: insufficient requestConfirmations under chain re-orgs ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-276` — multichain_token_upgradability (`PRIMARY`)
- **DON'T:** NEVER assume a canonical token or dependency shares identical upgradability properties across different EVM chains.
- **WHEN:** Deploying or integrating multi-chain protocols that rely on bridged or canonical tokens like USDT across networks
- **WHY:** The same asset can be immutable on one chain and upgradable on another—for example, USDT is non-upgradable on Ethereum but upgradable on Polygon—meaning an integration's immutability assumptions on L1 fail silently on other chains.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-McCc-7: USDT is upgradable on Polygon but not on Ethereum ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-277` — multichain_opcode_compatibility (`PRIMARY`)
- **DON'T:** DO NOT deploy contracts to L2s like Arbitrum or Optimism without verifying every EVM opcode and operation is supported.
- **WHEN:** Compiling and deploying Solidity or inline-assembly contracts across heterogeneous EVM chains and L2 rollups
- **WHY:** Target chains such as Arbitrum and Optimism do not uniformly support every EVM opcode or low-level operation available on Ethereum mainnet, causing deployment failures or broken runtime behavior on incompatible chains.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-McCc-3: EVM opcode incompatibilities on chains like Arbitrum and Optimism ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-278` — erc20_receiver_restrictions (`PRIMARY`)
- **DON'T:** NEVER assume an ERC20 token can be transferred to any arbitrary address without receiver-side restrictions.
- **WHEN:** Designing push-based payouts, sweeps, or protocol-controlled transfers for arbitrary ERC20 tokens
- **WHY:** Tokens such as LUSD block or restrict transfers to certain receiver addresses; if protocol flows push tokens directly to restricted recipients or fail to accommodate receiver blacklisting, core transfers and settlements revert.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-FE-12: LUSD and restricted-receiver tokens block transfers to certain addresses ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-279` — erc20_transferfrom_allowance (`PRIMARY`)
- **DON'T:** DO NOT decrement token allowance inside ERC20 transferFrom() when the sender address equals msg.sender.
- **WHEN:** Implementing or auditing ERC20 token contracts where the token owner invokes transferFrom(sender, recipient, amount) with sender == msg.sender.
- **WHY:** Decreasing allowance when the sender is already the caller corrupts allowance and balance accounting during self-initiated transferFrom() calls, causing unexpected failures or desynchronized approval tracking.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-FE-16 (Category: Token > Fungible : ERC20): allowance must not be decreased in transferFrom() when sender equals caller to avoid incorrect balance and allowance tracking. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-280` — erc721_approval_hijack (`PRIMARY`)
- **DON'T:** NEVER pass a caller-supplied from address into NFT transferFrom() without verifying msg.sender owns or is authorized for from.
- **WHEN:** Integrating ERC721 or ERC1155 transferFrom() in a protocol contract to which multiple users have granted token approvals.
- **WHY:** Because the contract holds approval over other users' NFTs, omitting a check that msg.sender is the owner or equals from lets an attacker supply a victim's address as from and steal that victim's approved NFT.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-NfE1-4 (Category: Token > Non-fungible : ERC721/1155): failing to enforce that from equals msg.sender (or that msg.sender is the owner) lets attackers exploit other users' approvals to steal NFTs. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-281` — cryptopunks_nonstandard_transfer (`PRIMARY`)
- **DON'T:** NEVER assume CryptoPunks supports ERC721 transferFrom() or call offerPunkForSaleToAddress() without front-running protection.
- **WHEN:** Integrating legacy CryptoPunks collections into escrow, marketplace, or vault contracts alongside standard ERC721 transfer and approval flows.
- **WHY:** CryptoPunks predates ERC721 and lacks transferFrom(); relying on offerPunkForSaleToAddress() without strict ownership and execution validation exposes a front-running vector where malicious actors can claim punk ownership.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-NfE1-8 (Category: Token > Non-fungible : ERC721/1155): CryptoPunks collections do not support transferFrom(), and offerPunkForSaleToAddress() is susceptible to front-running attacks that compromise token ownership. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-285` — token_accounting (`PRIMARY`)
- **DON'T:** DO NOT integrate tokens that expose multiple contract addresses for balance updates.
- **WHEN:** Onboarding third-party ERC20 tokens into protocol vaults, pools, or accounting ledgers.
- **WHY:** Tokens with multiple entry points for balance updates violate single-address balance assumptions and allow state tracking across addresses to diverge.
- **PROOF:** Trail of Bits token_integration.md checklist item requiring a single token address. ([source](https://github.com/crytic/building-secure-contracts/blob/master/development-guidelines/token_integration.md))

### `DEFI-286` — erc20_token_integration (`PRIMARY`)
- **DON'T:** NEVER integrate complex tokens containing non-token-related functions without deep manual audit.
- **WHEN:** Evaluating third-party ERC20 contracts for protocol integration using Slither summaries.
- **WHY:** Unnecessary complexity and non-token functions increase the likelihood of hidden vulnerabilities, unexpected side effects, and non-standard behavior.
- **PROOF:** Trail of Bits token_integration.md Contract Composition checks using Slither human-summary and contract-summary. ([source](https://github.com/crytic/building-secure-contracts/blob/master/development-guidelines/token_integration.md))

### `DEFI-287` — solidity_inheritance (`PRIMARY`)
- **DON'T:** DO NOT deploy multi-inheritance Solidity contracts without inspecting the inheritance graph.
- **WHEN:** Composing Solidity contracts across multiple inherited base contracts or mixins.
- **WHY:** Complex inheritance hierarchies trigger C3 linearization surprises and inadvertent shadowing, silently routing calls or state writes to unintended parents.
- **PROOF:** Trail of Bits workflow.md mandating Slither inheritance-graph inspection for C3 linearization and shadowing. ([source](https://github.com/crytic/building-secure-contracts/blob/master/development-guidelines/workflow.md))

### `DEFI-288` — upgradeability_architecture (`PRIMARY`)
- **DON'T:** DO NOT choose delegatecall proxy upgradeability when contract migration meets system requirements.
- **WHEN:** Architecting smart contract upgrade paths before writing implementation or storage code.
- **WHY:** Delegatecall proxy patterns introduce persistent upgradeability attack surface and storage risks that clean contract migration architectures avoid.
- **PROOF:** Trail of Bits guidelines.md Upgradeability section favoring contract migration over delegatecall proxies. ([source](https://github.com/crytic/building-secure-contracts/blob/master/development-guidelines/guidelines.md))

### `DEFI-289` — access_control_and_governance (`PRIMARY`)
- **DON'T:** NEVER assign all access controls to an EOA or combine fee and upgrade roles on one address.
- **WHEN:** Configuring privileged administrative permissions and operational keys for deployed contracts.
- **WHY:** Consolidating roles onto one address or single EOA lets compromise of a routine operational key escalate directly to malicious contract upgrades.
- **PROOF:** Trail of Bits incident_response.md Application Design fine-grained access control guidance. ([source](https://github.com/crytic/building-secure-contracts/blob/master/development-guidelines/incident_response.md))

### `DEFI-317` — cosmos_mempool_ordering (`PRIMARY`)
- **DON'T:** NEVER route emergency Pause or oracle price-update messages through Tendermint's default FIFO mempool.
- **WHEN:** Operating Cosmos DeFi protocols with on-chain price voting or emergency circuit breakers.
- **WHY:** Tendermint's default FIFO mempool lacks fee-based ordering, letting attackers stuff blocks with cheap spam to freeze stale oracle prices or front-run emergency Pause transactions during exploits.
- **PROOF:** Tendermint ADR-067 FIFO mempool behavior on Cosmos oracle and Pause message prioritization ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/messages_priority/README.md))

### `DEFI-324` — solidity_access_control_refactoring (`PRIMARY`)
- **DON'T:** NEVER deploy Solidity contracts after refactoring or commenting out access-control modifiers without running targeted negative tests on the edited functions.
- **WHEN:** Editing ownership modifiers (such as removing isOwner to switch to validOwner) in contracts that custody Ether.
- **WHY:** Commenting out a line or forgetting to apply a replacement modifier still compiles cleanly without warnings, silently leaving critical ownership or fund-transfer paths vulnerable to total lockup or unauthorized drain.
- **PROOF:** Will it Scale (Tutorial 26): author accidentally introduced a fatal multi-sig lockup vulnerability purely by commenting out an owner check line without substituting validOwner during a refactor. ([source](https://www.youtube.com/watch?v=LGCMZ7S_ITE))

### `DEFI-325` — truffle_smart_contract_testing (`PRIMARY`)
- **DON'T:** NEVER omit the return statement on asynchronous contract-call promise chains inside Truffle/Mocha it() test blocks.
- **WHEN:** Writing JavaScript access-control and revert tests against deployed contract artifacts (e.g. MultiSigWallet.deployed().then(...)) in Truffle.
- **WHY:** Without returning the promise chain, the test runner completes the it() block before the transaction or exception handler resolves, silently ignoring failed assertions and reporting broken access control as passing.
- **PROOF:** Will it Scale (Tutorial 26) on Truffle access-control testing: explicitly warns to always return the MultiSigWallet.deployed() promise chain so failed calls and revert errors are acknowledged. ([source](https://www.youtube.com/watch?v=LGCMZ7S_ITE))

### `DEFI-326` — solidity_access_control_testing (`PRIMARY`)
- **DON'T:** DO NOT verify privileged Solidity functions like addOwner using only authorized test accounts; explicitly test unauthorized callers and assert revert opcodes.
- **WHEN:** Testing role-gated or owner-gated contract methods in a local test environment with multiple funded test accounts (such as Truffle/TestRPC).
- **WHY:** Positive-path tests from the deployer account still pass when an access-control modifier is missing or misconfigured, leaving the contract exposed to arbitrary non-owners executing restricted calls on mainnet.
- **PROOF:** Will it Scale (Tutorial 26): demonstrates testing MultiSigWallet.addOwner specifically with invalid non-owner test accounts and asserting that revert opcodes terminate the transaction. ([source](https://www.youtube.com/watch?v=LGCMZ7S_ITE))

### `DEFI-329` — smart_contract_test_initialization (`PRIMARY`)
- **DON'T:** DO NOT write tests against a deployed smart contract without first checking the migration scripts for deployment arguments and initial state.
- **WHEN:** Writing initial unit tests or audit verification scripts against an existing Solidity codebase.
- **WHY:** Migration scripts set up initial owners, constructor parameters, and contract state at deployment time; assuming default values without checking them causes test setups to diverge from actual deployed behavior.
- **PROOF:** Will it Scale (Learning Solidity : Tutorial 26 Auditing, Security and Testing, Part 4) noting at the start of writing the addOwner test that checking what the migration scripts use is always a key point before running simple tests. ([source](https://www.youtube.com/watch?v=LGCMZ7S_ITE))

### `DEFI-332` — smart_contract_deployment_risk (`PRIMARY`)
- **DON'T:** NEVER deploy smart contracts handling user funds to mainnet without pre-deployment auditing under the assumption bugs can be patched like Web2 apps.
- **WHEN:** Preparing Solidity DeFi or Web3 protocols that hold or route financial assets for live blockchain deployment.
- **WHY:** Once deployed, smart contract bytecode is immutable and directly holds financial balances rather than mutable database records, meaning any exploitable vulnerability causes immediate, irreversible million-dollar drains.
- **PROOF:** JohnnyTime (Smart Contract Auditing Beginners' Roadmap: How To Audit in 2025, Part 1) contrasting Web2 database breaches with immutable smart contracts and citing the DeFiLlama hacks table ($50M to $1.4B Bybit exploits). ([source](https://www.youtube.com/watch?v=Uv16B0V0WMA))

### `DEFI-333` — smart_contract_auditing_fundamentals (`PRIMARY`)
- **DON'T:** DO NOT attempt to hunt smart contract vulnerabilities before mastering Ethereum, EVM execution, and Solidity language fundamentals.
- **WHEN:** Transitioning from general crypto interest or Web2 engineering into smart contract security auditing.
- **WHY:** You cannot reliably uncover subtle flaws like reentrancy, flash loan exploits, governance attacks, or unsafe external calls without understanding how the EVM and Solidity manage state, calls, and storage.
- **PROOF:** JohnnyTime (Smart Contract Auditing Beginners' Roadmap: How To Audit in 2025, Part 2) warning beginners "You cannot break, you cannot hack what you don't understand" before recommending EVM/Solidity fundamentals and Foundry/Hardhat. ([source](https://www.youtube.com/watch?v=Uv16B0V0WMA))

### `DEFI-334` — auditor_skill_acquisition (`PRIMARY`)
- **DON'T:** DO NOT spend study time on Web3 frontend or web-interface courses when training specifically to become a smart contract auditor.
- **WHEN:** Following multi-track blockchain curricula (such as Alchemy University) while preparing for smart contract security auditing.
- **WHY:** Smart contract auditing focuses entirely on reading, writing, and breaking on-chain Solidity code with Foundry or Hardhat test harnesses, so frontend UI coursework wastes preparation time without improving vulnerability discovery.
- **PROOF:** JohnnyTime (Smart Contract Auditing Beginners' Roadmap: How To Audit in 2025, Part 2) explicitly advising aspiring auditors using Alchemy University to "skip all the interface courses" and focus strictly on Solidity, Hardhat/JavaScript, and Foundry. ([source](https://www.youtube.com/watch?v=Uv16B0V0WMA))

### `DEFI-335` — exploit_poc_training (`PRIMARY`)
- **DON'T:** DO NOT rely solely on passive reading to learn smart contract auditing without writing exploits against CTFs and forked mainnet chains.
- **WHEN:** Building practical pattern recognition to find real DeFi vulnerabilities for bug bounties or audit contests.
- **WHY:** Passive reading fails to build execution intuition for real attack preconditions; auditors develop exploit skills by solving hands-on CTFs (Ethernaut, Damn Vulnerable DeFi) and reproducing historical hacks via DeFiHackLabs blockchain forks.
- **PROOF:** JohnnyTime (Smart Contract Auditing Beginners' Roadmap: How To Audit in 2025, Parts 3–4) recommending hands-on solving (33 Ethernaut challenges, 18 Damn Vulnerable DeFi v4 challenges, and DeFiHackLabs mainnet fork PoCs) rather than just reading. ([source](https://www.youtube.com/watch?v=Uv16B0V0WMA))

### `DEFI-087` — consensus_and_cryptoeconomics (`ENCYC`)
- **DON'T:** DO NOT assume "code is law" on-chain immutability guarantees settlement finality against social-layer intervention when a catastrophic exploit threatens ecosystem legitimacy.
- **WHEN:** When a single smart-contract exploit drains systemic capital (such as one-third of The DAO's funds) and core protocol stewards hold trademark and release authority.
- **WHY:** Core foundations and ecosystem majorities retain out-of-band power to coordinate an irregular state-change hard fork and reassign the canonical trademark, rewriting ledger history to reverse the exploit and invalidating the attacker's expected finality on the main chain.
- **PROOF:** Ethereum Foundation's July 20, 2016 mainnet hard fork implementing an irregular state change to erase The DAO theft and migrating the Ethereum trademark to the altered chain. ([source](https://en.wikipedia.org/wiki/Ethereum_Classic))

### `DEFI-088` — defi_architecture_and_governance (`ENCYC`)
- **DON'T:** DO NOT deploy or trust a DeFi protocol exhibiting "false decentralization" (hidden admin control or centralized chokepoints) under the assumption it acts as neutral, regulation-exempt infrastructure.
- **WHEN:** When a DApp markets permissionless access bypassing traditional KYC/AML and intermediaries while retaining centralized control surfaces.
- **WHY:** Unlike truly decentralized protocols that function as neutral infrastructure, falsely decentralized protocols leave concentrated control points that expose users to insider manipulation and fraud while giving regulators an identifiable operator to regulate as a financial intermediary.
- **PROOF:** True vs. false decentralization failure modes documented in Decentralized finance (Wikipedia). ([source](https://en.wikipedia.org/wiki/Decentralized_finance))

### `DEFI-090` — fraud_and_custody (`ENCYC`)
- **DON'T:** DO NOT leave buyer and seller funds pooled in a centralized market operator's custodial escrow without non-custodial or multi-party release controls.
- **WHEN:** When a marketplace holds aggregate buyer and seller balances in custodial escrow pending trade completion.
- **WHY:** Because the market administrator controls the pooled escrow balance unilaterally, the operator can shut down the entire platform at peak escrow balance and abscond with all buyer and seller funds simultaneously.
- **PROOF:** Market-administrator exit scam mechanism documented in Exit scam (Wikipedia), where operators shut down entire marketplaces to steal pooled buyer/seller escrow. ([source](https://en.wikipedia.org/wiki/Exit_scam))

### `DEFI-092` — market_microstructure (`ENCYC`)
- **DON'T:** NEVER rely on dark pool execution prices as a transparent market benchmark or fair retail venue when pre-trade order sizes and identities are concealed.
- **WHEN:** When institutional block trades clear off-exchange via crossing networks hidden from public order books prior to fill.
- **WHY:** Pre-trade opacity prevents uninformed participants from seeing resting liquidity, creating information asymmetry, reduced market efficiency, and welfare losses.
- **PROOF:** Dark pool market structure analysis and 2025 dark-trading welfare/efficiency study cited in Wikipedia "Dark pool". ([source](https://en.wikipedia.org/wiki/Dark_pool))

### `DEFI-093` — market_microstructure (`ENCYC`)
- **DON'T:** DO NOT grant high-frequency traders priority access or payment-for-order-flow privileges in a dark pool without cross-venue information isolation.
- **WHEN:** When an ATS/dark pool serves HFT participants who simultaneously trade across connected public exchanges and other dark pools.
- **WHY:** HFTs infer resting institutional liquidity by probing one dark pool and immediately exploit that information on external venues.
- **PROOF:** HFT dark pool conflict-of-interest and cross-exchange order-probing mechanism documented in Wikipedia "Dark pool". ([source](https://en.wikipedia.org/wiki/Dark_pool))

### `DEFI-099` — tokenomics_and_ponzinomics (`ENCYC`)
- **DON'T:** NEVER anchor a blockchain game or DeFi reward token's economy on continuous inflows of new participants or cheap-labor farming.
- **WHEN:** When secondary utility/reward tokens are continually minted by active players while demand depends on new-entrant capital and broader bull-market NFT/crypto inflows.
- **WHY:** Once new-user onboarding and wider crypto inflows stall, continuous reward-token emissions overwhelm organic demand, collapsing the secondary token's price by >99% and breaking the play-to-earn unit economics.
- **PROOF:** Axie Infinity's secondary token SLP crashing over 99% from its peak in February 2022 amid a broader NFT and cryptocurrency downturn, after relying on cheap labor inflows (e.g., from the Philippines) and a 4.25% marketplace trading fee model. ([source](https://en.wikipedia.org/wiki/Axie_Infinity))

## Tier B — Behavioral, Cognitive & Social Mechanics (2)

### `DEFI-336` — web3_security_hiring (`PRIMARY`)
- **DON'T:** NEVER apply to top Web3 security firms like OpenZeppelin or Nethermind empty-handed without public audit findings, GitHub PoCs, or writeups.
- **WHEN:** Applying for salaried security researcher roles or client auditing engagements in Web3.
- **WHY:** Top auditing firms pay $68K–$200K+ amid a severe talent shortage and reject applicants who lack verifiable proof of breaking real contracts—such as Code4rena, Sherlock, or Cantina contest issues, GitHub research repos, or Medium/X writeups.
- **PROOF:** JohnnyTime (Smart Contract Auditing Beginners' Roadmap: How To Audit in 2025, Part 4) stating explicitly not to apply to Nethermind or OpenZeppelin without completed courses, audit competition issues, GitHub research, and Medium/X writeups. ([source](https://www.youtube.com/watch?v=Uv16B0V0WMA))

### `DEFI-104` — fraud_and_custody (`ENCYC`)
- **DON'T:** DO NOT rely on law-enforcement deterrence against fraud or counterparty theft when participating in illegal or legally compromised markets.
- **WHEN:** When cheated buyers, sellers, or depositors are knowingly engaging in illegal transactions on an illicit platform.
- **WHY:** Reporting the theft to authorities would expose the victim's own illegal participation, making law enforcement practically unusable; knowing victims will not report, vendors, buyers, and platform operators face no legal deterrence against exit-scamming.
- **PROOF:** Victim-reporting paralysis in illicit darknet market exit scams documented in Exit scam (Wikipedia). ([source](https://en.wikipedia.org/wiki/Exit_scam))
