# DeFi, Smart Contracts & MEV (`225` walls · `195` code-provable [86.7%] · `30` informal-only · `66` Diamond S3)

> Reentrancy, oracle manipulation, flash-loan exploits, weird ERC-20s & bridges  
> Pillar: [Computing, Math & Security](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (159)

### `DEFI-004` — amm_fee_accounting (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER average or weight swap fees over the pool's asset ratio instead of the actual token amount sold.
- **WHEN:** When calculating swap fees on a large single-sided token sale in a broker or AMM contract.
- **WHY:** Ratio-averaged fees fail to scale proportionally with sold volume, allowing a single large SPOT sale to be systematically overpaid.
- **PROOF:** BillBroker exploit (2026-12-30), losing ~19.4K USD (12,537.62 USDC and 109,781.73 SPOT). ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-013` — cross_contract_reentrancy (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely solely on local single-contract reentrancy guards (`nonReentrant`) to protect multi-contract DApps.
- **WHEN:** When protocol state transitions span multiple interacting contracts via EVM message passing.
- **WHY:** Per-contract mutex locks do not synchronize across separate contract addresses, allowing cross-contract reentrancy against shared protocol invariants.
- **PROOF:** Sentinel evaluation across 70 vulnerable contracts (arXiv:2605.25207v1), citing ~80M USD DApp reentrancy losses and >40% coverage gains from external lock registries. ([source](http://arxiv.org/abs/2605.25207v1))

### `DEFI-017` — erc20_abi_compatibility (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER call ERC-20 transfer, transferFrom, or approve through a standard IERC20 interface expecting a bool return value without handling empty return data.
- **WHEN:** When interacting in Solidity with arbitrary or legacy ERC-20 tokens—including tokens that return a bool on some methods but omit it on others.
- **WHY:** Tokens such as USDT, BNB, and OMG omit the bool return value on some or all ERC-20 methods; Solidity's ABI decoder reverts when trying to decode a 32-byte bool from a zero-length return buffer, causing every withdrawal or transfer call for that token to fail and permanently trapping funds.
- **PROOF:** BNB returns a bool for some ERC-20 methods while omitting it on others, which caused BNB tokens to become permanently stuck in Uniswap v1 (reproduced by MissingReturns.sol in d-xo/weird-erc20). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-018` — erc20_allowance_semantics (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER call transferFrom(address(this), dst, amt) (or transferFrom(src, dst, amt) where src == msg.sender) assuming it behaves identically to transfer(dst, amt) without requiring or preserving allowance.
- **WHEN:** Executing transferFrom where the sender address equals msg.sender across heterogeneous ERC-20 implementations.
- **WHY:** Implementations like OpenZeppelin and Uniswap-v2 still attempt to decrease the caller's allowance from src even when src == msg.sender, causing calls without prior self-approval to revert unlike DSToken where transferFrom degrades to transfer semantics.
- **PROOF:** DSToken skips allowance decrement on self-transferFrom (ERC20.sol), whereas OpenZeppelin and Uniswap-v2 always decrement allowance (TransferFromSelf.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-021` — erc20_approvals (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume approve(spender, 0) is a universally safe no-op or allowance-reset operation across all ERC-20 tokens.
- **WHEN:** Clearing or resetting allowances with approve(spender, 0) across arbitrary ERC-20 tokens including BNB.
- **WHY:** Tokens like BNB explicitly revert on zero-value approvals, so calling approve(spender, 0) to clear an allowance or perform a zero-value approval aborts the transaction.
- **PROOF:** BNB reverts when approve(address, 0) is called with a zero value amount; documented in ApprovalWithZeroValue.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-022` — erc20_approvals (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER hardcode either a direct approve(spender, M) overwrite or an unconditional approve(spender, 0) reset as a one-size-fits-all approval flow for arbitrary ERC-20s.
- **WHEN:** Writing universal token-approval helpers intended to support arbitrary ERC-20 tokens (e.g., both USDT/KNC and BNB).
- **WHY:** A direct non-zero overwrite reverts on USDT/KNC when existing allowance > 0, while an unconditional approve(spender, 0) reset reverts on BNB, so any static strategy without conditional allowance handling breaks on one of the two token classes.
- **PROOF:** USDT/KNC revert on approve(spender, M) when current allowance N > 0 (Approval.sol, uniswap-v2-periphery PR #26), whereas BNB reverts on approve(spender, 0) (ApprovalWithZeroValue.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-025` — erc20_decimals_arithmetic (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume ERC-20 tokens have at most 18 decimals or perform unguarded 10**decimals / 18-decimal normalization arithmetic.
- **WHEN:** Integrating arbitrary ERC-20 tokens and scaling balances, prices, or rates using token decimals().
- **WHY:** Tokens with more than 18 decimals (e.g., 24 decimals) exceed expected scaling ranges and trigger unexpected arithmetic overflows and reverts, causing contract liveness failures.
- **PROOF:** YAM-V2 uses 24 decimals (illustrated in weird-erc20's HighDecimals.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-028` — erc20_flash_mint (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume ERC20.totalSupply() has a realistic upper bound below type(uint256).max during a single transaction.
- **WHEN:** Reading totalSupply() or performing supply-dependent calculations inside a transaction that can interact with flash-mintable tokens like DAI.
- **WHY:** A flash-mintable token allows anyone to mint up to type(uint256).max tokens for the duration of a single transaction as long as they are returned by transaction end, temporarily inflating totalSupply() to type(uint256).max.
- **PROOF:** DAI supports MakerDAO's flash-mint module, allowing flash mints up to max uint256 within one transaction. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-029` — erc20_flash_mint (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume tokens lent or present mid-transaction existed in circulating supply before the start of the transaction.
- **WHEN:** Designing protocols whose security or liquidity assumptions rely on flash loans being bounded by pre-existing token supply.
- **WHY:** Unlike standard flash loans, flash minting creates tokens out of thin air for the transaction's duration and only requires repayment by the end of the transaction, bypassing any cap imposed by pre-transaction circulating supply.
- **PROOF:** MakerDAO's DAI flash-mint module mints new tokens on demand for one transaction without requiring pre-existing tokens. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-030` — erc20_max_approval_capping (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume calling approve(spender, type(uint256).max) stores type(uint256).max in the token's allowances mapping.
- **WHEN:** Granting max uint256 approval and subsequently asserting allowance(owner, spender) == type(uint256).max.
- **WHY:** Special-case logic converts uint256(-1) to type(uint96).max, so systems expecting the stored allowance to equal the uint256(-1) input fail allowance checks or invariant comparisons.
- **PROOF:** UNI and COMP special-case uint256(-1) in approve() to write type(uint96).max into the allowances mapping (Uint96.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-031` — erc20_max_uint_partial_transfer (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER credit a user in contract storage with the caller-supplied amount argument passed to transferFrom without measuring the actual balance received.
- **WHEN:** Depositing into vault-type contracts where a user can pass amount == type(uint256).max to a token transfer function.
- **WHY:** The token transfers only the user's balance while returning without revert, causing contracts that credit the nominal amount argument in storage to mint or credit up to type(uint256).max for a small balance.
- **PROOF:** cUSDCv3 special-cases amount == type(uint256).max in transfer functions to transfer only the sender's actual balance rather than type(uint256).max. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-032` — erc20_metadata_abi (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT decode ERC-20 name() or symbol() metadata strictly as ABI string types.
- **WHEN:** Reading ERC-20 name() or symbol() metadata on-chain or off-chain via standard ERC-20 string ABI interfaces.
- **WHY:** Tokens encoding name or symbol as fixed-width bytes32 instead of dynamic string violate the ERC-20 string ABI expectation and cause ABI decoding failures when consumed as strings.
- **PROOF:** MakerDAO's MKR token (0x9f8f72aa9304c8b593d555f12ef6589cc3a579a2) returns bytes32 for name and symbol (Bytes32Metadata.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-033` — erc20_multi_address_proxies (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER guard pool reserves in rescueFunds or asset-exclusion logic with a single-address mapping check like require(!isPoolToken[token]).
- **WHEN:** Exposing a token-recovery function (e.g., rescueFunds) or asset-gating check on contracts holding proxied ERC-20 tokens that expose multiple contract addresses.
- **WHY:** A proxied token with multiple addresses shares the same underlying balances across aliases, so checking !isPoolToken[token] only blocks the registered address and allows an owner or caller to pass an unregistered alias address of the pool token and drain the entire pool.
- **PROOF:** Proxied.sol shows an owner calling rescueFunds with a secondary proxy address of a pool token to bypass require(!isPoolToken[token]) and steal all pool funds. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-035` — erc20_permit_interface (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume any ERC-20 token exposing permit() implements the EIP-2612 signature and parameter layout.
- **WHEN:** Calling permit() directly on arbitrary ERC-20 tokens using EIP-2612 parameters (owner, spender, value, deadline, v, r, s).
- **WHY:** Tokens with DAI-style permit signatures use incompatible function signatures and semantics, causing EIP-2612 permit calls to fail or execute unintended behavior unless routed through an adapter like Permit2.
- **PROOF:** DAI, RAI, GLM, STAKE, CHAI, HAKKA, USDFL, and HNY implement a non-EIP-2612 DAI-like permit() function (DaiPermit.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-036` — erc20_phantom_permit_fallback (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on token.permit() reverting when a token does not support permit() before executing subsequent approval-dependent logic.
- **WHEN:** Calling permit() on an untrusted or arbitrary ERC-20 address that may have a permissive fallback function and no native permit implementation.
- **WHY:** If the token does not revert on an unrecognized permit() selector, the call completes as a silent no-op and execution continues to subsequent contract logic without the expected signature verification or state change.
- **PROOF:** Tokens lacking permit() can accept the call without reverting (phantom function / no-op), allowing later lines of code to execute unexpectedly. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-037` — erc20_rebasing_and_external_balance_changes (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on cached internal token reserve variables without atomic synchronization when holding rebasing, airdrop-accruing, or externally mintable/burnable ERC-20 tokens.
- **WHEN:** When building smart contract systems like Uniswap V2 or Balancer pools that store token balances in contract storage rather than reading balanceOf directly on every calculation.
- **WHY:** Tokens such as Ampleforth (rebasing), Compound-style governance airdrop tokens, and mintable/burnable tokens change a contract's underlying balance outside of transfer/transferFrom calls, causing cached reserves to go stale and misprice trades or misallocate liquidity unless atomically updated.
- **PROOF:** Ampleforth rebases modify pool token balances externally, requiring supported Uniswap and Balancer pools to be special-cased so their cached balances are atomically updated during the rebase procedure. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-040` — erc20_return_values (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume a Uniswap-V2-style safeTransfer wrapper makes a contract universally compatible with every deployed ERC-20 token's return-value behavior.
- **WHEN:** When designing permissionless smart contracts that rely on safe-transfer return-value checks (requiring empty return data or decoded true) to support pathological real-world ERC-20 tokens.
- **WHY:** Some pathological tokens declare a bool return type in their ABI and successfully execute the token transfer while explicitly returning false; any safe-transfer wrapper that reverts when a decoded bool equals false will reject valid transfers, making universal return-value handling impossible.
- **PROOF:** Tether Gold (0x4922a015c4407f87432b179bb209e125432e4a2a) declares a bool return value and returns false even when transfers succeed (modeled by ReturnsFalse.sol in d-xo/weird-erc20). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-041` — erc20_transfers (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER invoke transfer(to, 0) or transferFrom(from, to, 0) without guarding for amount > 0 when supporting arbitrary ERC-20 tokens.
- **WHEN:** Executing fee transfers, reward distributions, or settlement sweeps where the computed token amount can evaluate to 0 on tokens like LEND.
- **WHY:** Tokens such as LEND revert when transfer or transferFrom is called with amount == 0, turning what the caller expects to be a zero-value no-op into a full transaction revert.
- **PROOF:** LEND reverts on zero-value token transfers; documented in RevertZero.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-042` — erc20_uint96_bounds (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT pass amounts larger than type(uint96).max to ERC-20 approve() or transfer() on arbitrary tokens.
- **WHEN:** Approving or transferring large uint256 values (between 2^96 and 2^256 - 2) on governance/compound-style ERC-20 tokens.
- **WHY:** Tokens storing balances or allowances in uint96 revert whenever an approve or transfer amount exceeds type(uint96).max, causing unexpected transaction failures.
- **PROOF:** UNI and COMP revert if the value passed to approve or transfer exceeds uint96 (Uint96.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-044` — erc20_upgradability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT integrate upgradable ERC-20 tokens into protocol adapters without upgrade-detection logic that freezes interactions upon an upgrade.
- **WHEN:** Building DeFi adapters, vaults, or join contracts that hold or process upgradable ERC-20 tokens (e.g., USDC, USDT, TUSD).
- **WHY:** Without automated upgrade detection and circuit-breaker freezing, the protocol continues executing against modified token rules immediately after an owner upgrade, exposing protocol accounting or funds to semantic mismatches.
- **PROOF:** MakerDAO's TUSD adapter in dss-deploy/src/join.sol#L321 implements upgrade-detection freeze logic, and Upgradable.sol demonstrates the risk. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-064` — native_currency_erc20_aliasing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER treat native currency handling (msg.value) and ERC-20 transfer accounting as independent assets on chains where the native currency has an ERC-20 representation.
- **WHEN:** Deploying protocols that interact with both native chain currency and ERC-20 tokens on networks with native-currency ERC-20 wrappers/precompiles.
- **WHY:** Because the ERC-20 contract directly manipulates the same underlying native currency balance, protocols accounting for native ETH/CELO/POL separately from the ERC-20 token suffer double-spending and pool-draining exploits.
- **PROOF:** Celo CELO (0x471EcE3750Da237f93B8E339c536989b8978a438), Polygon POL (0x0000000000000000000000000000000000001010), and zkSync Era ETH (0x000000000000000000000000000000000000800A); caused a critical native-pool draining vulnerability in Uniswap V4 on CELO. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-069` — on_chain_randomness (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allow a commit-and-reveal PRNG contract to proceed without every participant's revealed secret as a workaround for reveal-withholding DoS.
- **WHEN:** When a commit-and-reveal randomness protocol permits advancing and computing the output even if some committed secrets are never revealed.
- **WHY:** An attacker with money riding on the outcome can submit many separate commits and selectively withhold or reveal individual secrets at the end to bias the final XOR result.
- **PROOF:** Trail of Bits Not-So-Smart-Contracts bad_randomness attack scenario: a staked participant submits a large number of commits and reveals only the subset that steers the XOR result in their favor. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/bad_randomness/README.md))

### `DEFI-073` — read_only_reentrancy (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER leave `view` or `staticcall`-accessible functions unprotected against dirty intermediate state during mutating calls.
- **WHEN:** When external integrations query `view` functions during an ongoing state transition prior to state finalization.
- **WHY:** Because `staticcall` forbids storage writes, standard state-mutating reentrancy guards skip `view` calls, exposing stale state via Read-Only Reentrancy.
- **PROOF:** Sentinel proxy Read-Only Reentrancy (ROR) analysis across 70 vulnerable contracts (arXiv:2605.25207v1). ([source](http://arxiv.org/abs/2605.25207v1))

### `DEFI-110` — permissionless_fake_market_sy_registration (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow permissionless or unverified external market/yield-wrapper contracts as inputs to shared staking and reward-harvesting accounting.
- **WHEN:** When a yield optimizer wraps third-party markets (such as Pendle Standardized Yield tokens) and credits pool LP/reward tokens based on market contract calls.
- **WHY:** An attacker can deploy a counterfeit market and malicious SY contract mimicking legitimate yield-bearing tokens, deposit it to mint protocol LPT/PRT, and inject arbitrary callback code into reward-harvesting execution paths.
- **PROOF:** Penpie Reentrancy Exploit (2024-09-03): attacker created fake Pendle markets using malicious Standardized Yield (SY) contracts, minted LPT/PRT, and passed the fake market into PendleStaking.batchHarvestMarketRewards(), enabling ~$27M theft across Ethereum and Arbitrum. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20240903-Penpie.json))

### `DEFI-115` — unsigned_integer_underflow_fee_credit (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER compute fees or rebates in unsigned integer arithmetic (such as Move u256) without clamping or rejecting negative intermediate values before crediting collateral.
- **WHEN:** When perpetuals or clearing-house fee accounting allows order parameters (e.g., integrator fees or rebates) to produce a negative net fee expression.
- **WHY:** An unchecked unsigned subtraction underflows to near the type maximum (~1.15×10^77 for u256), and if the collateral module treats that value as a positive fee credit, a tiny deposit inflates into astronomical withdrawable collateral.
- **PROOF:** AftermathFi Perpetuals Negative Fee Exploit (2026-04-29): negative integrator fee calculation underflowed unsigned u256 to ~1.15×10^77, inflating 100 USDC deposits per position across 14 Sui txs to drain 1,141,052.06 USDC. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260429-AftermathFi.json))

### `DEFI-116` — raw_calldata_trailing_bytes_approval_drain (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER parse custom packed calldata in low-level EVM routers (Huff/assembly) without enforcing exact calldata length bounds and preventing trailing bytes from aliasing settlement addresses.
- **WHEN:** When a gas-optimized DEX router holds ERC-20 user approvals and decodes dynamic swap routes and settlement transferFrom parameters from raw calldata.
- **WHY:** If the parser reads past the intended route payload or does not reject/isolate trailing bytes, an attacker can append arbitrary bytes that get reinterpreted as the transferFrom source address during settlement, draining any victim's ERC-20 allowance granted to the router.
- **PROOF:** Ekubo Protocol HuffRouter Exploit (2026-05-05): attacker appended trailing calldata bytes reinterpreted as transferFrom addresses during settlement across 85 iterations of 0.2 WBTC in a single block (tx 0x770bc9...), draining ~$1.42M across Ethereum and Arbitrum. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260505-EkuboProtocol.json))

### `DEFI-131` — solodit_gas_limit_path_griefing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allow external callers to pass arbitrary gas limits into execution paths without explicit gas checks.
- **WHEN:** When contract execution behavior or branching can vary depending on remaining or caller-supplied gas.
- **WHY:** A caller can supply a carefully calculated gas limit so specific sub-operations run out of gas while outer execution continues, forcing unintended execution paths and griefing state transitions.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-GA-2 (Griefing Attack: precise gas limit specifications) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-144` — transparent_proxy_selector_clash (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT deploy OpenZeppelin TransparentUpgradeableProxy versions >=3.2.0 and <4.8.3 where non-decodable calldata can collide with admin selectors.
- **WHEN:** When using OpenZeppelin TransparentUpgradeableProxy versions >=3.2.0 and <4.8.3 with exposed implementation selectors.
- **WHY:** A function selector clash combined with non-decodable calldata disrupts the ifAdmin forwarding path, breaking proxy transparency for non-admin callers.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-OVI-7 (OpenZeppelin TransparentUpgradeableProxy >=3.2.0 <4.8.3 selector clash transparency break). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-145` — governor_uncheckpointed_quorum (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER use OpenZeppelin GovernorVotesQuorumFraction versions >=4.3.0 and <4.7.2 when governance quorum parameters can be lowered.
- **WHEN:** When deploying governance contracts inheriting OpenZeppelin GovernorVotesQuorumFraction >=4.3.0 <4.7.2 with mutable quorum.
- **WHY:** Because quorum values were not checkpointed per proposal snapshot, lowering quorum retroactively allows previously failed proposals to meet quorum and pass.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-OVI-11 (OpenZeppelin GovernorVotesQuorumFraction >=4.3.0 <4.7.2 missing quorum checkpointing). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-146` — reentrant_proxy_initializer (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow untrusted external calls inside initializer()-protected flows on OpenZeppelin Initializable versions >=3.2.0 and <4.4.1.
- **WHEN:** When using OpenZeppelin Initializable >=3.2.0 <4.4.1 for proxy initialization outside atomic construction.
- **WHY:** Nested subcalls or reentrancy within the same transaction can invoke initializer()-guarded functions multiple times, allowing state to be re-initialized.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-OVI-15 (OpenZeppelin Initializable >=3.2.0 <4.4.1 same-transaction double initialization). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-161` — eth2_deposit_withdrawal_credential_frontrun (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER call Ethereum's DepositContract::deposit from an LSD protocol without verifying DepositContract.get_deposit_root against an expected root.
- **WHEN:** Submitting validator deposits of 32 ETH from a liquid staking protocol to the Ethereum Beacon DepositContract.
- **WHY:** A malicious validator can front-run the protocol by calling DepositContract::deposit with 1 ETH and their own withdrawal credentials; because only the initial deposit sets withdrawal credentials and the protocol's subsequent 32 ETH call is treated as a top-up without overwriting them, the attacker gains control of all 33 ETH.
- **PROOF:** Solodit/Cyfrin SOL-Defi-LSD-1: Ethereum DepositContract 1 ETH front-running exploit capturing 32 ETH of LSD user funds via immutable initial withdrawal credentials. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-173` — balancer_twap_stale_updates (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER use Balancer's getTimeWeightedAverage oracle for asset pricing in DeFi smart contracts.
- **WHEN:** When pricing tokens via Balancer pool oracles for collateral checks, liquidations, or swaps.
- **WHY:** Balancer's TWAP only updates when transactions like swaps occur inside that pool, so inactive pools return stale prices that diverge from true market value.
- **PROOF:** Cyfrin Audit Checklist SOL-Integrations-Balancer-2: getTimeWeightedAverage updates only on pool transactions, yielding stale non-market prices. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-177` — gnosis_safe_module_nonce (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT implement or integrate a Gnosis Safe execTransactionFromModule() path that omits incrementing the Safe nonce when downstream logic uses that nonce.
- **WHEN:** When building Gnosis Safe modules or signature-gated workflows that rely on the Safe nonce for signature uniqueness or ordering.
- **WHY:** If execTransactionFromModule() executes a module transaction without incrementing the Safe nonce, signature validation logic relying on that nonce breaks or permits signature collisions and replay issues.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-GS-2 (Gnosis Safe execTransactionFromModule nonce increment check) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-182` — evm_lowlevel_call_empty_code (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT treat a true return boolean from a low-level call, staticcall, or delegatecall as proof of execution without verifying target code existence.
- **WHEN:** When executing low-level EVM calls (call, staticcall, or delegatecall) against user-supplied, unverified, or not-yet-deployed target addresses.
- **WHY:** In the EVM, calling an address with no deployed bytecode always returns success=true without running any logic, causing contracts that only check the boolean return flag to falsely assume an external action or validation succeeded.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-LL-3 (EVM low-level call to address without code returning success) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-210` — evm_function_pointer_arbitrary_jump (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER manipulate or assign Solidity function-type variables via inline assembly such as mstore or unchecked pointer arithmetic
- **WHEN:** Using Solidity function-type variables in contracts that also contain inline assembly blocks writing to memory or storage
- **WHY:** While Solidity prevents pointer arithmetic on function types, inline assembly instructions like mstore can overwrite the underlying code jump offset of a function-type variable, enabling an attacker to jump to arbitrary EVM bytecode instructions and bypass state checks.
- **PROOF:** SWC-127; CWE-695: Use of Low-Level Functionality; Authio Solidity CTF Part 2 ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-127.md))

### `DEFI-267` — evm_precompiles (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER treat a true boolean return from a low-level call to an EVM precompile as proof that the precompile execution succeeded.
- **WHEN:** Invoking EVM precompiled contracts via low-level call or staticcall in Solidity or inline assembly
- **WHY:** EVM precompiled contracts still return success == true even when they encounter an error or fail; a failed precompile call signals failure by returning empty data (return data size of 0), so ignoring return data size treats silent precompile failures as valid execution.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-LL-4: low-level precompile calls return success with returndatasize == 0 on failure ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-268` — erc20_safe_transfer (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT use Solmate ERC20.safeTransferLib for arbitrary or user-supplied token addresses without verifying contract code existence.
- **WHEN:** Integrating arbitrary ERC20 tokens in DeFi vaults, routers, or pools using Solmate transfer wrappers
- **WHY:** Unlike OpenZeppelin SafeERC20, Solmate ERC20.safeTransferLib omits contract existence checks on the target token address, allowing calls to EOAs or undeployed addresses to succeed silently without moving any tokens and opening a honeypot attack vector.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-FE-8: Solmate ERC20.safeTransferLib missing contract existence check enables honeypot attacks ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-295` — algorand_smart_signatures (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT implement periodic Algorand smart signature payments without enforcing a transaction lease.
- **WHEN:** Allowing recurring time-based payouts from stateless Algorand smart signatures.
- **WHY:** Because smart signatures are stateless, omitting a transaction lease lets an attacker replay the same periodic payment transaction multiple times.
- **PROOF:** Trail of Bits Not So Smart Contracts Algorand vulnerability table: Time-based Replay Attack. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/README.md))

### `DEFI-300` — algorand_asa_opt_in_dos (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT push Algorand Standard Assets to multiple recipients in a single contract operation without a pull-based fallback.
- **WHEN:** Algorand contracts distributing ASAs across multiple user addresses in one atomic transaction or group.
- **WHY:** Algorand requires accounts to opt in to an ASA before receiving it; one opted-out recipient causes the entire multi-recipient transfer to revert and DoS others.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/denial_of_service: ASA opt-in requirement lets one un-opted recipient block group payouts for all other users. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/denial_of_service/README.md))

### `DEFI-302` — algorand_inner_txn_fee_drain (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER submit Algorand inner transactions without explicitly setting TxnField.fee to zero and relying on outer-transaction fee pooling.
- **WHEN:** Algorand smart contracts executing inner transactions whose application account acts as Sender and tracks internal collateral balances.
- **WHY:** Default inner transaction fees are deducted from the application's ALGO balance, creating unbooked fee losses that under-collateralize wrapped-asset reserves.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/inner_transaction_fee: wrapped-ALGO minting inner AssetTransfer omits zero-fee setting, draining ALGO backing. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/inner_transaction_fee/README.md))

### `DEFI-304` — algorand_smart_sig_lease_replay (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely solely on FirstValid and LastValid bounds to enforce once-per-period execution in an Algorand smart signature without a fixed Lease check.
- **WHEN:** Algorand smart signatures or delegate signatures meant to permit only one execution per validity window (up to 1000 blocks).
- **WHY:** Because anyone can tweak unvalidated transaction fields to alter the transaction hash within the same validity window, identical-logic transactions replay repeatedly.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/time_based_replay_attack: FirstValid/LastValid checks without a non-zero Lease allow multiple withdrawals per period. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/time_based_replay_attack/README.md))

### `DEFI-306` — starknet_l1_l2_felt_address_bounds (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER pass an unchecked uint256 L2 recipient address from Ethereum L1 to a Starknet bridge without asserting 0 < to < STARKNET_FIELD_PRIME.
- **WHEN:** Ethereum L1 Solidity contracts encoding Starknet L2 recipient addresses as uint256 for L1-to-L2 cross-chain deposits.
- **WHY:** Cairo addresses are felt values bounded by P = 2^251 + 17 * 2^192 + 1; uint256 values >= P map to unexpected or zero addresses on L2, stranding bridged funds.
- **PROOF:** Trail of Bits not-so-smart-contracts/cairo/L1_to_L2_address_conversion: uint256 exceeds Cairo felt prime P = 2^251 + 17 * 2^192 + 1, causing L2 address mismatch. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cairo/L1_to_L2_address_conversion/README.md))

### `DEFI-309` — starknet_l1_l2_bridging (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER enforce stricter recipient or payload checks on L1 than on the L2 bridge burn.
- **WHEN:** Designing two-way Starknet L2-to-L1 token withdrawal bridges using send_message_to_l1_syscall.
- **WHY:** Asymmetrical validation lets L2 burn tokens and emit an L1 message that L1 depositFromL2 subsequently rejects, permanently destroying user funds without L1 release.
- **PROOF:** Trail of Bits Cairo deposit_to_l1 and Solidity depositFromL2 BAD_ADDRESS asymmetric bridge burn ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cairo/overconstrained_l1_l2_interaction/README.md))

### `DEFI-313` — cosmos_abci_execution (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER invoke panicking sdk.Coins.Add or unchecked sdk.Int.Mul inside Cosmos ABCI hooks.
- **WHEN:** Aggregating borrowed Coins or multiplying asset prices inside BeginBlocker or EndBlocker.
- **WHY:** Any panic inside an ABCI block hook halts the entire chain; unsorted coin denominations panic in Coins.Add and large oracle prices overflow sdk.Int.Mul or sdk.Dec operations.
- **PROOF:** althea-net/cosmos-gravity-bridge GitHub Issue #348 and Cosmos SDK x/distribution BeginBlocker panic ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/abci_panic/README.md))

### `DEFI-314` — cosmos_bank_accounting (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assert strict equality between x/bank SpendableCoins and custom module deposit totals.
- **WHEN:** Implementing Cosmos SDK module invariants that verify module token custody.
- **WHY:** Any user can send dust directly to a module account via x/bank, bypassing custom deposit hooks so SpendableCoins exceeds internal accounting and triggers a chain-halting invariant failure.
- **PROOF:** Trail of Bits Cosmos x/hodl BalanceInvariant direct x/bank dust transfer DoS ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/broken_bookkeeping/README.md))

### `DEFI-335` — groth16_proof_rerandomization_malleability (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** DO NOT use raw Groth16 proof bytes or proof hashes as on-chain replay/nullifier keys in smart contract verifiers
- **WHEN:** Deploying Groth16 verifiers on-chain (e.g., snarkjs Solidity verifiers) for mixers, airdrops, bridges, or anonymous voting
- **WHY:** Groth16 proofs (pi_A, pi_B, pi_C) are algebraically re-randomizable by scaling curve points with arbitrary field scalars without knowing the witness; any observer in the mempool can mutate an already-mined proof into a brand-new valid proof for the exact same statement and double-spend.
- **PROOF:** Groth16 algebraic malleability and snarkJS verifier audits documenting re-randomization of (pi_A, pi_B, pi_C) without witness knowledge, requiring circuit-bound nullifiers. ([source](https://github.com/iden3/snarkjs/issues/383))

### `DEFI-341` — lmd_ghost_balancing_attack (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT rely on unmodified LMD-GHOST fork choice without equivocation discounting and timely-attestation weights under partially synchronous networks.
- **WHEN:** When pairing latest-message-driven fork choice with supermajority finality gadgets (such as Gasper / Casper FFG) in PoS consensus.
- **WHY:** Because LMD-GHOST counts only each validator's latest vote, an adversary can release timed split attestations to equalize competing forks and stall 2/3 finality.
- **PROOF:** "Three Attacks on Proof-of-Stake Ethereum" (Schwarz-Schilling et al., FC 2022 / arXiv:2110.10086) demonstrating low-stake balancing and bouncing finality stalls. ([source](https://arxiv.org/abs/2110.10086))

### `DEFI-342` — ex_ante_reorg_proposer_boost (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER omit temporary fork-choice Proposer Boost or miscalibrate boost weight below adversarial withheld-attestation capacity in slot-based PoS.
- **WHEN:** When tuning LMD-GHOST fork-choice weights for scheduled slot proposers against delayed or withheld adversarial blocks.
- **WHY:** An adversary with minimal stake can withhold a block and self-attestations ex-ante, releasing them later to reorg out subsequent honest blocks.
- **PROOF:** "Three Attacks on Proof-of-Stake Ethereum" (arXiv:2110.10086) proving short-range ex-ante reorgs with vanishingly small stake, motivating Ethereum Proposer Boost. ([source](https://ethereum.org/developers/docs/consensus-mechanisms/pos/attack-and-defense/))

### `DEFI-353` — solana_anchor_account_lifecycle (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER close a Solana account solely by draining its lamports to zero without zeroing data and overwriting the Anchor discriminator.
- **WHEN:** Implementing manual account closure or rent reclamation in Solana programs outside Anchor's #[account(close = ...)] macro.
- **WHY:** The Solana runtime only garbage-collects zero-lamport accounts after the transaction finishes, so an attacker can refund lamports in a subsequent instruction within the same atomic transaction to revive stale account state and bypass initialization guards.
- **PROOF:** Anchor mitigates this via #[account(close = destination)] which zeroes data and writes CLOSED_ACCOUNT_DISCRIMINATOR; manual closures missing these steps fail revival checks (fuzzinglabs.com, vaultcheck.ai). ([source](https://vaultcheck.ai/downloads/solana-technical-guide.pdf))

### `DEFI-367` — memory_gas_accounting (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER make external calls—even with a tiny gas stipend and discarded return data—to untrusted targets in critical user flows without bounding RETURNDATACOPY
- **WHEN:** Calling untrusted external addresses via `(bool success, ) = target.call{gas: stipend}(...)` in withdrawals, unstaking, or callback hooks
- **WHY:** Solidity (up to at least 0.8.26) automatically issues `RETURNDATACOPY` for the entire return or revert buffer in the caller's frame even when return bytes are omitted, allowing a capped callee to force quadratic memory-expansion OOG in the caller.
- **PROOF:** kadenzipfel/smart-contract-vulnerabilities:vulnerabilities/unbounded-return-data.md (Victim.callAttacker with gas: 2500 and omitted return bytes vs Attacker.returnExcessData under Solidity 0.8.26) ([source](https://github.com/kadenzipfel/smart-contract-vulnerabilities/blob/master/vulnerabilities/unbounded-return-data.md))

### `DEFI-370` — meta_tx_gas_griefing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER mark a meta-transaction payload as executed in a relayer before enforcing a minimum gasleft() requirement inside the sub-call
- **WHEN:** Building relayers or multisig forwarders that record replay protection (`executed[hash] = true`) and swallow failed sub-calls or continue execution
- **WHY:** A malicious forwarder can supply just enough gas for the outer relayer to set `executed[_data] = true` while starving the inner `call` of gas, permanently burning the signed payload and censoring the user's transaction.
- **PROOF:** kadenzipfel/smart-contract-vulnerabilities:vulnerabilities/insufficient-gas-griefing.md (Relayer.relay setting executed[_data] = true before innerContract.call without Executor gasleft() check) ([source](https://github.com/kadenzipfel/smart-contract-vulnerabilities/blob/master/vulnerabilities/insufficient-gas-griefing.md))

### `DEFI-307` — cairo_field_arithmetic (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER use Cairo felt252 for balance subtraction or >= 0 threshold checks.
- **WHEN:** Writing balance validation or arithmetic in Starknet Cairo smart contracts.
- **WHY:** felt252 operates modulo a 252-bit prime P without overflow or underflow reverts, so subtracting amt > balance wraps into a huge non-negative field element that passes >= 0 assertions.
- **PROOF:** Trail of Bits not-so-smart-contracts Cairo check_balance felt252 underflow vulnerability ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cairo/arithmetic_overflow/README.md))

### `DEFI-327` — solidity_mocha_revert_testing (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER place assert.fail() in a .then() chain followed by a bare .catch() block without asserting that error.message is not the assertion failure itself.
- **WHEN:** Writing JavaScript Promise-based tests (.then/.catch) to verify that an unauthorized Solidity transaction reverts.
- **WHY:** If the unauthorized contract call unexpectedly succeeds, assert.fail() throws an AssertionError that immediately triggers the very same .catch() block, swallowing the failure and producing a false-positive passing test.
- **PROOF:** Will it Scale (Learning Solidity : Tutorial 26 Auditing, Security and Testing, Part 4) demonstrating instance.addOwner() revert testing, explicitly adding assert.notEqual(error.message, ...) inside .catch() so assert.fail() cannot masquerade as an EVM revert. ([source](https://www.youtube.com/watch?v=LGCMZ7S_ITE))

### `DEFI-024` — erc20_blocklists (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a compliant smart contract is safe from blocklisting just because the protocol itself avoids sanctioned activity.
- **WHEN:** Operating permissionless pools (e.g., Uniswap LPs) or multi-user contracts holding blocklistable tokens like USDC or USDT.
- **WHY:** Regulatory action targeting a single participant (e.g., one Uniswap LP) or an extortion attempt against users can prompt the token owner to blocklist the entire pool contract address, freezing every honest user's funds simultaneously.
- **PROOF:** d-xo/weird-erc20 notes USDC/USDT blocklisting can be triggered by regulatory action against a single user (such as a Uniswap LP) or extortion against contract users (BlockList.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-113` — unbacked_bridge_mint_collateral_isolation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow a bridge/mint role (such as BRIDGE_ROLE mintUnbacked) to mint unbacked receipt/collateral tokens without hard per-asset mint caps and collateral isolation.
- **WHEN:** When an Aave-forked or pooled lending protocol exposes mintUnbacked() to mint pTokens/aTokens that serve as valid borrow collateral against shared real reserves.
- **WHY:** Once an attacker gains BRIDGE_ROLE (or compromises the key holding it), they can mint millions of unbacked pTokens out of thin air and immediately borrow out every real asset in the lending pools, turning an isolated mint privilege into total TVL insolvency.
- **PROOF:** Purrlend Exploit (2026-04-25): attacker granted themselves BRIDGE_ROLE, minted ~2,000,000 pUSDm and ~4,850,000 pUSDC via mintUnbacked, and borrowed real assets against the unbacked pToken collateral to drain ~$1.52M across HyperEVM and MegaETH. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260425-Purrlend.json))

### `DEFI-118` — synthetic_mint_lending_contagion (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on post-incident admin key recovery and burning unspent tokens as loss containment when the mintable synthetic asset is accepted as collateral in external money markets.
- **WHEN:** When a centrally mintable synthetic token is whitelisted as borrow collateral on third-party lending protocols with hard-asset liquidity.
- **WHY:** Even a small fraction of unauthorized minted supply deposited into a lending market before key revocation immediately extracts real borrowable assets (WBTC/ETH) and leaves the lending protocol with irreversible bad debt once the synthetic collateral is burned or depegs.
- **PROOF:** Echo Protocol Admin Key Compromise (EchoProtocol-20260518): although Echo regained admin control and burned 955 of the 1,000 minted eBTC, the attacker deposited 45 eBTC (~$3.45M) into Curvance to borrow ~11.29 WBTC (~$867K), bridged to Ethereum, and laundered ~384 ETH (~$823K) via Tornado Cash. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260518-EchoProtocol.json))

### `DEFI-122` — eip7702_batch_drain_amplification (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume high per-pool gas overhead or transaction friction will slow down the draining of hundreds of fragmented LP locks once admin unlock privileges are breached.
- **WHEN:** When a custody contract holds >100 separate user or LP lock entries on an EVM network supporting EIP-7702 delegation.
- **WHY:** An attacker can attach EIP-7702 delegator code to their EOA to batch-loop unlock and withdrawal calls across 1,400+ pools in a single atomic transaction flow, leaving zero block-interval window for manual intervention.
- **PROOF:** DxSale Legacy Locker Exploit (DxSale-20260528): attacker deployed EIP-7702 delegator contracts and executed batch-drain tx 0x16a932b7... at 03:45:50 UTC on May 28, unlocking and draining 1,400+ LP pools in a single transaction flow. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260528-DxSale.json))

### `DEFI-001` — abi_and_interfaces (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER define a Solidity interface whose function parameter types differ from the target contract's implementation (such as `uint` vs `int` instead of matching canonical `uint256`/`int256` types).
- **WHEN:** When a calling contract invokes an external contract via a Solidity interface or ABI definition.
- **WHY:** Method IDs are derived from the canonical function signature string; any type mismatch between interface and implementation produces two different 4-byte selectors, causing the call to miss the target function and silently execute the contract's `fallback` function.
- **PROOF:** Alice.sol and Bob.sol (incorrect_interface): Bob declares `Alice.set(uint)` while Alice implements `set(int256)`, producing different method IDs so Bob invokes Alice's `fallback` instead of `set`. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/incorrect_interface/README.md))

### `DEFI-003` — access_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER expose internal sequence-ID insertion functions such as tryInsertSequenceId as public instead of private in multisig wallets.
- **WHEN:** When managing monotonic sequence-ID bounds in Solidity multisig contracts.
- **WHY:** An unprivileged caller can insert a sequence ID near MAXINT, permanently blocking all subsequent wallet transactions.
- **PROOF:** BitGo Wallet v2 allowed anyone to call tryInsertSequenceId until patched to private (commit 8042188f). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/unprotected_function/README.md))

### `DEFI-007` — blockchain_privacy_protocols (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** Do NOT deploy basic single-mechanism blockchain Stealth Address (SA) protocols when key leakage or quantum adversaries are within the threat model.
- **WHEN:** Programmable blockchain transactions using basic Stealth Address (SA) schemes to unlink transaction outputs from recipient public addresses.
- **WHY:** Basic SA constructions leak keying material under key-leakage conditions and rely on assumptions vulnerable to quantum attacks, allowing adversaries to break transactional anonymity and link outputs back to recipient addresses.
- **PROOF:** "HE-DKSAP: Privacy-Preserving Stealth Address Protocol via Additively Homomorphic Encryption" documents that basic stealth address schemes suffer from vulnerabilities to key leakage and quantum computing attacks, motivating HE-DKSAP (and FHE-DKSAP) built on additively homomorphic encryption. ([source](http://arxiv.org/abs/2312.10698v1))

### `DEFI-014` — decentralized_authority_design (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not misattribute flash-loan governance exploits to flash loans themselves or rely on any DeFi control mechanism where authority can be rented for a single instant.
- **WHEN:** When auditing or designing on-chain governance and control primitives in DeFi protocols.
- **WHY:** Blaming flash loans obscures the architectural flaw—rentable instantaneous authority—and fails to enforce proposal-time snapshots or multi-block execution delays, leaving control vulnerable whenever temporary liquidity can be borrowed for one transaction.
- **PROOF:** Foundry breakdown "Flash-Loan Governance Takeover — Stealing $182M in ONE Transaction" concludes: "The root cause was never the flash loan, it was counting votes by a balance you can hold for a single instant... if control can be rented by the second, it was never really control." ([source](https://www.youtube.com/watch?v=BS1twmo7BKk))

### `DEFI-015` — decentralized_mechanism_design (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** Do not run resource-allocation mechanisms that depend on early or sequential private information disclosure on a centralized mechanism designer when designer trust cannot be assumed.
- **WHEN:** Allocating resources by eliciting private agent information in mechanisms whose outcomes are not immune to early information disclosure and where participants cannot unconditionally trust the operator.
- **WHY:** Sequential or early-sensitive information disclosure creates an asymmetry that an untrusted centralized designer can exploit or manipulate, while making post-hoc auditing hard or impossible compared to decentralized blockchain execution.
- **PROOF:** arXiv:2005.02390v2 ("Mechanism Design and Blockchains") shows that mechanisms sensitive to early/sequential information disclosure require trust in the mechanism designer, are hard or impossible to audit centrally, and are vulnerable to manipulation without decentralized blockchain implementation. ([source](http://arxiv.org/abs/2005.02390v2))

### `DEFI-019` — erc20_approvals (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER call approve(spender, M) with M > 0 when an existing non-zero allowance N > 0 may already be set on approval-race-protected tokens.
- **WHEN:** Updating ERC-20 allowances for tokens with approval-race protection (such as USDT or KNC) from an existing allowance N > 0 to a new amount M > 0.
- **WHY:** Tokens implementing approval-race protection explicitly revert any approve(spender, M) call where M > 0 and current allowance N > 0, breaking callers that attempt to overwrite an active allowance directly without resetting to 0 first.
- **PROOF:** USDT and KNC reject non-zero-to-non-zero approvals, causing real-world failures documented in Uniswap/uniswap-v2-periphery PR #26 and Approval.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-020` — erc20_approvals (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER call approve(address(0), amt) unconditionally in generic ERC-20 integration code without special-casing the zero address.
- **WHEN:** Passing a dynamic spender address (which may equal address(0)) into IERC20.approve(spender, amt) across arbitrary ERC-20 tokens such as OpenZeppelin ERC-20s.
- **WHY:** Tokens following OpenZeppelin's zero-address guard revert whenever spender is address(0), causing any caller that treats approve(address(0), amt) as harmless to fail with a transaction revert.
- **PROOF:** OpenZeppelin ERC-20 implementations revert on approve(address(0), amt); documented in ApprovalToZeroAddress.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-023` — erc20_blocklists (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume ERC-20 balances held by a smart contract remain permanently transferable or immune to third-party freeze.
- **WHEN:** Custodying or pooling blocklistable ERC-20 tokens (such as USDC or USDT) inside a shared smart contract address.
- **WHY:** Token admins (malicious, compromised, or acting under regulatory/extortion pressure) can add the contract address to the blocklist, forbidding all transfers to and from the contract and permanently trapping all funds held there.
- **PROOF:** USDC and USDT enforce contract-level admin-controlled address blocklists; demonstrated in BlockList.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-026` — erc20_decimals_precision (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume ERC-20 tokens use 18 decimals or perform unscaled integer division without accounting for low decimals().
- **WHEN:** Computing ratios, exchange rates, fees, or share amounts in integer arithmetic with low-decimal ERC-20 tokens (e.g., USDC at 6 decimals or Gemini USD at 2 decimals).
- **WHY:** Low decimal granularity leaves tiny integer representations per unit of value, causing Solidity integer division and rounding truncation to produce much larger than expected precision loss.
- **PROOF:** USDC uses 6 decimals and Gemini USD (0x056Fd409E1d7A124BD7017459dFEa2F387b6d5Cd) uses only 2 decimals; documented in LowDecimals.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-027` — erc20_fee_on_transfer (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER credit a depositor or update pool invariants using the nominal amount argument passed to transferFrom or transfer without measuring actual pre- and post-transfer balanceOf deltas.
- **WHEN:** When accounting for incoming ERC-20 transfers in AMMs, vaults, or escrow contracts—even when integrating tokens that currently charge zero transfer fees.
- **WHY:** Fee-on-transfer tokens (e.g., STA, PAXG) deduct a fee during transfer so the recipient receives less than the requested amount, and major tokens like USDT and USDC can activate transfer fees in the future; trusting the nominal amount inflates internal balance accounting relative to real holdings and lets attackers drain pool reserves.
- **PROOF:** The STA token's transfer fee was exploited to drain $500k from multiple Balancer pools (modeled by TransferFee.sol in d-xo/weird-erc20), while USDT and USDC retain the ability to enable fees in the future. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-034` — erc20_pausable (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on ERC-20 transfers being unconditionally available without admin-halt risk in settlement or withdrawal paths.
- **WHEN:** Integrating pausable ERC-20 tokens (such as BNB or ZIL) into smart contracts that require guaranteed transfer liveness.
- **WHY:** A malicious or compromised token admin can invoke the contract's pause switch at any time, halting all token transfers and locking or disrupting downstream contract operations.
- **PROOF:** BNB and ZIL include admin-controlled pause functionality; documented in Pausable.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-043` — erc20_upgradability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume an ERC-20 token's implementation logic or transfer semantics are immutable once integrated.
- **WHEN:** Integrating upgradable ERC-20 tokens (such as USDC or USDT) into smart contracts that depend on fixed token invariants.
- **WHY:** Token owners can push arbitrary logic upgrades at any point in time, altering token semantics and silently breaking downstream contracts that depend on past behavior.
- **PROOF:** USDC and USDT are upgradable ERC-20 tokens whose owners can modify token logic at any time; documented in Upgradable.sol. ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-045` — erc20_zero_address_transfers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER burn ERC-20 tokens by calling transfer(address(0), amount) or transferFrom(src, address(0), amount).
- **WHEN:** Attempting to permanently remove tokens from circulation by sending them to the zero address.
- **WHY:** Standard-derived tokens such as OpenZeppelin ERC-20 reject address(0) as a recipient and revert, breaking protocols that rely on zero-address transfers for token burning.
- **PROOF:** OpenZeppelin ERC-20 implementations explicitly revert on transfers to address(0) (RevertToZero.sol). ([source](https://github.com/d-xo/weird-erc20))

### `DEFI-046` — erc_callback_reentrancy (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume rule-based reentrancy detectors cover reentrancy triggered via ERC token hooks or custom user-defined interfaces.
- **WHEN:** When protocols accept arbitrary ERC token transfers or invoke user-defined external interfaces.
- **WHY:** Rule-based scanners check narrow Ether-transfer idioms and miss 88%+ of real victim contracts exploited through token callbacks and custom interfaces.
- **PROOF:** BlockWatchdog bytecode scan of 421,889 Ethereum contracts (arXiv:2403.19112v1), uncovering 159 victim contracts (~908.6M USD stolen) where existing tools flagged only 18. ([source](http://arxiv.org/abs/2403.19112v1))

### `DEFI-048` — evm_compiler_miscompilation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not rely solely on crash/robustness fuzzing or cross-configuration differential oracles to validate EVM smart-contract compilers (solc, solx, vyper) against miscompilations.
- **WHEN:** Testing or auditing EVM smart-contract compilers on contracts that manage high-value unpatchable assets and exercise storage, data locations, control flow, contract calls, or inline assembly.
- **WHY:** Miscompilations succeed compilation without crashing while altering bytecode semantics relative to source semantics, and differential oracles fail when compiler configurations cannot be cleanly matched or analyzers lack compiler-specific support.
- **PROOF:** In "Soliduzz: Finding Miscompilations in Smart-Contract Compilers with Assertion-Driven Equivalence Oracles", compiling self-checking product programs that lift equivalent expressions across EVM storage, data locations, control flow, contract interactions, and inline assembly exposed 24 compiler bugs across solc, solx, and vyper (6 silent miscompilations, 17 ICEs, 1 hang) plus 5 analysis-tool bugs. ([source](http://arxiv.org/abs/2610.18165v1))

### `DEFI-049` — evm_gas_optimization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT assume the Solidity compiler automatically constant-folds or optimizes out trivial constant arithmetic expressions in emitted EVM bytecode.
- **WHEN:** Auditing or gas-optimizing Solidity contracts containing constant expressions such as exponentiation with a zero exponent.
- **WHY:** Solc leaves unoptimized low-level opcodes in the compiled EVM bytecode instead of folding constants at compile time, directly increasing execution gas costs paid by users since gas scales with opcode count and type.
- **PROOF:** Ryan Stortz's EVM-to-IR bytecode lifter (presented in Trail of Bits "Anatomy of an Unsafe Smart Contract Programming Language") revealing compiled EVM bytecode executing exponentiation of two constants where the exponent is zero. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-051` — flash_swap_callbacks (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER execute repayments or spend contract balances inside a flash-swap callback (`pancakeCall`) without verifying both `msg.sender` and the swap initiator.
- **WHEN:** Whenever a contract implements `pancakeCall` or equivalent AMM flash-swap hooks while holding idle token balances.
- **WHY:** Any external actor can initiate a flash swap targeting the contract, causing the unguarded callback to spend its idle balances to settle the swap.
- **PROOF:** QubitLiquidation exploit (2026-12-29), losing ~2.6K USD via unauthenticated `pancakeCall` repayment. ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-053` — gas_and_dos (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER synchronously push an Ether refund to the previous leader/frontrunner inside a function that advances auction or game state (use pull-over-push instead).
- **WHEN:** When an auction or competitive contract must reimburse an outbid leader before recording a new bidder.
- **WHY:** A malicious contract can become the frontrunner and intentionally fail/revert whenever Ether is pushed to it, causing every higher bid's refund attempt to revert and permanently stalling the auction with the attacker as the de facto winner.
- **PROOF:** Insecure auction contract in auction.sol#L4 (denial_of_service): failing the refund call to the current frontrunner blocks all subsequent bids and locks them in as winner. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/denial_of_service/README.md))

### `DEFI-055` — gas_and_dos (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT iterate over an unbounded, user-growable array in a single `for` loop without multi-block checkpointing (e.g., storing the iterator and breaking via a `while` loop below a gas threshold).
- **WHEN:** When external users can append elements to a dynamically sized storage array that a contract function must iterate through.
- **WHY:** An attacker can spam transactions to bloat the array until iterating over it exceeds the transaction/block gas limit, causing every execution of the loop to run out of gas and revert permanently.
- **PROOF:** Bulk refund DoS in list_dos.sol#L3 where spamming array entries causes the loop to run out of gas and revert (denial_of_service). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/denial_of_service/README.md))

### `DEFI-056` — governance_timelock_controls (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not allow a governance proposal to be proposed, voted on, and executed within the same block (never omit at least a one-block delay before `execute`).
- **WHEN:** When designing the `propose`, `vote`, and `execute` state transitions of a smart-contract treasury governance module.
- **WHY:** Because a flash loan must be borrowed and repaid inside a single atomic transaction (and therefore within a single block), allowing `execute` in the creation block lets an attacker's callback chain `propose -> vote -> execute -> repay` atomically before the borrowed tokens must be returned.
- **PROOF:** Foundry breakdown "Flash-Loan Governance Takeover — Stealing $182M in ONE Transaction" proves that recording the proposal creation block and rejecting `execute` unless at least one block has elapsed completely defeats the identical `pwn()` flash-loan attack against the 100 ETH treasury. ([source](https://www.youtube.com/watch?v=BS1twmo7BKk))

### `DEFI-057` — honeypots (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume an `onlyOwner` modifier protects funds you can claim after calling a public takeover function like `Stake()` without verifying both reference the exact same `owner` storage variable.
- **WHEN:** When interacting with or auditing King-of-the-Hill contracts on mainnet that appear to offer an easy `Stake()` ownership claim followed by `withdraw()`.
- **WHY:** Honeypot contracts exploit Solidity scope/storage tricks so that `Stake()` mutates a different variable than the `owner` variable qualifying the `onlyOwner` modifier on `withdraw()`, permanently locking the victim's deposited ETH.
- **PROOF:** Mainnet King of the Hill (KOTH/) honeypot contracts trap ~0.1 ETH across ~5 transactions on average because `Stake()` reassigns a different variable than the `owner` checked by `onlyOwner` on `withdraw()`. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/honeypots/README.md))

### `DEFI-060` — mempool_frontrunning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER change an existing non-zero ERC-20 allowance directly via `approve(spender, newAmount)` without resetting the allowance to `0` first.
- **WHEN:** When a token holder attempts to reduce or modify a previously granted non-zero ERC-20 `approve` allowance.
- **WHY:** Because pending transactions are visible in the mempool before block inclusion, the spender can frontrun the second `approve` with `transferFrom` for the old allowance (`100`) and then execute a second `transferFrom` for the new allowance (`50`), draining `150` tokens.
- **PROOF:** ERC-20 `approve`/`transferFrom` race condition: when Alice lowers Bob's allowance from 100 to 50, Bob frontruns with `transferFrom(100)` before `approve(50)` mines and then calls `transferFrom(50)` to spend 150 tokens total (race_condition). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/race_condition/README.md))

### `DEFI-061` — mempool_frontrunning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume state parameters (such as token prices) observed when submitting a transaction will remain valid when the transaction is mined.
- **WHEN:** When calling state-dependent contract functions (like `buy`) while another party can submit competing transactions (like `changePrice`) before block inclusion.
- **WHY:** There is an execution gap between transaction creation and blockchain acceptance during which an adversary can inspect the pending transaction and submit a higher-priority transaction that alters the contract state before the victim's transaction executes.
- **PROOF:** RaceCondition.sol (`RaceCondition(100, token)`): Alice submits `buy(150)`, and Bob observes it and frontruns with `changePrice(300)` so Alice pays 300 tokens (race_condition). ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/race_condition/README.md))

### `DEFI-065` — on_chain_governance_security (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not compute on-chain governance voting power using a voter's instantaneous ("now") token balance.
- **WHEN:** When implementing token-weighted voting in a smart-contract governance system exposed to uncollateralized flash loans.
- **WHY:** A flash loan lets an attacker borrow an arbitrary majority of tokens for zero collateral within a single transaction; reading current token balances at vote time allows rented one-transaction liquidity to push the vote tally over the majority threshold and authorize a treasury drain.
- **PROOF:** Foundry breakdown "Flash-Loan Governance Takeover — Stealing $182M in ONE Transaction" cites the April 2022 Beanstalk Farms ~$182M exploit and demonstrates in Foundry that counting instantaneous balances lets an attacker borrow a 600,000-token pool, pass a malicious proposal, drain the 100 ETH treasury, and repay with zero starting capital. ([source](https://www.youtube.com/watch?v=BS1twmo7BKk))

### `DEFI-067` — on_chain_randomness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER generate or store a contract's random number on-chain before all participant entries have been finalized.
- **WHEN:** When a smart contract computes or stores PRNG state on-chain while users can still submit or time entries within the same or subsequent blocks.
- **WHY:** Everything stored in a smart contract is publicly visible and off-chain computers are faster than the blockchain, allowing attackers to inspect state and precalculate the generated number off-chain before the end of the block.
- **PROOF:** Trail of Bits Not-So-Smart-Contracts bad_randomness analysis: off-chain computers outpace block times and can read public contract state to compute the PRNG output before the block ends. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/bad_randomness/README.md))

### `DEFI-068` — on_chain_randomness (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT use a strict all-participant commit-and-reveal hash-XOR scheme to generate on-chain randomness.
- **WHEN:** When collecting hashed secret commits from participants and requiring every participant to reveal their secret before XORing them into a random output.
- **WHY:** Once earlier participants reveal, the last person to reveal can compute how their secret affects the final XOR result and execute a permanent Denial of Service by never submitting their secret.
- **PROOF:** Trail of Bits Not-So-Smart-Contracts bad_randomness commit-and-reveal analysis: once all hashes are committed, the final participant knows the XOR outcome and can permanently halt generation by refusing to reveal. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/bad_randomness/README.md))

### `DEFI-070` — oracle_and_spot_reserves (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER compute token claim, mint, or reward payouts directly from instantaneous AMM pair spot reserves.
- **WHEN:** Inside any single-transaction claim flow exposed to flash-loaned liquidity (e.g., WBNB).
- **WHY:** Flash-loaned capital temporarily skews spot reserves within the same transaction, inflating calculated claim amounts before loan repayment.
- **PROOF:** RUIFinance exploit (2026-12-29), draining ~152K USD (331.4 WBNB from the RUI/WBNB PancakeSwap pair). ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-079` — smart_contract_static_analysis (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT rely on the official Solidity grammar, documentation, or source-level AST alone when building smart-contract security or static-analysis tools.
- **WHEN:** Developing static analyzers, linters, or security verification tools targeting Solidity smart contracts.
- **WHY:** The Solidity compiler (solc) accepts language constructs explicitly forbidden by the official grammar and documentation and emits EVM bytecode for them, making the compiler—not the spec or source syntax—the sole canonical definition of on-chain execution.
- **PROOF:** Trail of Bits talk "Anatomy of an Unsafe Smart Contract Programming Language" demonstrating a struct containing a function pointer that violates the official Solidity grammar and documentation yet compiles cleanly to EVM bytecode. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-083` — solidity_type_safety (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT assume smart-contract code that compiles cleanly under Solidity is type-safe or free of compile-time-detectable errors.
- **WHEN:** Deploying or interacting with Solidity smart contracts on an EVM blockchain without independent bytecode/IR verification.
- **WHY:** The Solidity compiler omits compile-time type checks on defective code and deploys it on-chain anyway, forcing users who interact with the contract to pay real gas fees to miners to execute flawed logic.
- **PROOF:** Master's thesis by Matteo de Pierre (cited in Trail of Bits "Anatomy of an Unsafe Smart Contract Programming Language") evaluating Solidity type safety and showing the compiler frequently emits bytecode containing errors that should have failed at compile time. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-084` — spot_oracle_manipulation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER use an Algebra DEX spot price as an on-chain valuation oracle without manipulation resistance.
- **WHEN:** When protocol pricing or collateral valuation reads instantaneous Algebra pool spot state within a single transaction.
- **WHY:** Single-block DEX spot prices can be shifted atomically with temporary capital, corrupting downstream protocol accounting.
- **PROOF:** WhalebitOracleManipulation incident (2026-03-31) exploiting an Algebra spot-price oracle. ([source](https://github.com/SunWeb3Sec/DeFiHackLabs))

### `DEFI-108` — vault_share_spot_amm_oracle_pricing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER price vault deposits, withdrawals, or share mint/burn ratios directly from manipulable spot AMM pool reserves or single-source spot prices.
- **WHEN:** When a yield vault or lending protocol computes share values on-chain during deposit/withdraw transactions that can be bundled with flash loans.
- **WHY:** An attacker can borrow massive liquidity via flash loan in the same transaction to skew AMM pool ratios, deposit or withdraw at the distorted vault share price, reverse the AMM swap, and extract the price discrepancy.
- **PROOF:** Harvest Finance Flash Loan Attack (2020-10-26): attacker flash-loaned 50M USDT from Uniswap V2 per cycle across 15 txs to skew Curve Y pool stablecoin ratios and exploit fUSDC/fUSDT vault share pricing, draining $24M gross ($21.7M net). ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20201026-HarvestFinance.json))

### `DEFI-129` — solodit_low_decimal_rounding_dos (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT divide or scale token amounts without handling low-decimal tokens that round down to zero.
- **WHEN:** When a protocol supports arbitrary or low-decimal ERC-20 tokens in transfers, fees, or share math.
- **WHY:** Low-decimal token amounts truncate to zero under integer division, producing insufficient or zero calculated amounts that cause subsequent operations to revert or stall in a denial-of-service state.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-DOSA-5 (Denial-Of-Service Attack: low decimal tokens) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-133` — solodit_failed_tx_replay (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT omit nonces or single-execution replay protections on signed or relayed actions that can fail.
- **WHEN:** When transactions or signed payloads can fail without invalidating their authorization or execution state.
- **WHY:** Without nonces or equivalent single-use invalidation, a failed transaction payload remains valid and can be replayed later under changed state conditions to execute unintended operations.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-ReplayAttack-1 (Replay Attack: failed transactions) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-139` — solodit_solidity_08_bounds_revert_dos (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely solely on Solidity `>=0.8.0` checked arithmetic without validating variable bounds against revert conditions.
- **WHEN:** When compiling with Solidity `>0.8.0` and operating on variables whose values can approach type min/max limits.
- **WHY:** Checked arithmetic in Solidity `>0.8.0` does not wrap silently—variables exceeding their type bounds trigger mandatory reverts, breaking contract execution paths unless inputs and bounds are explicitly checked.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-Math-7 (Math: >0.8.0 overflow/underflow reverts) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-140` — evm_inline_assembly_arithmetic (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT perform unchecked arithmetic or division inside Solidity inline assembly blocks assuming compiler safety checks apply.
- **WHEN:** When implementing arithmetic, division, or bounds logic inside Yul assembly blocks in Solidity >=0.8.0.
- **WHY:** Inline assembly bypasses Solidity checked arithmetic, so overflow, underflow, and division by zero silently wrap or evaluate to zero instead of reverting.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-Math-11 (inline assembly division by zero and overflow/underflow non-reverting behavior). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-143` — ecdsa_compact_signature_malleability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER track signature bytes hashes for replay protection when calling single-bytes ECDSA.recover or ECDSA.tryRecover in OpenZeppelin <4.7.3.
- **WHEN:** When using OpenZeppelin <4.7.3 single-bytes ECDSA.recover or tryRecover with replay protection keyed on the raw signature.
- **WHY:** Because both 65-byte and EIP-2098 compact signature encodings are accepted, a valid signature can be re-encoded in the alternate form to bypass signature-based replay checks.
- **PROOF:** Cyfrin Solodit checklist SOL-Basics-VI-OVI-3 (OpenZeppelin ECDSA.recover and ECDSA.tryRecover <4.7.3 EIP-2098 signature malleability). ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-160` — amm_intermediate_slippage_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER enforce a user's minimum output slippage check only on intermediate swap hops instead of the final user transfer.
- **WHEN:** Executing multi-hop swaps or multi-step AMM routes prior to transferring output tokens to the user.
- **WHY:** Enforcing slippage limits only on intermediate swaps leaves the final conversion step unchecked, allowing the transaction to succeed while transferring fewer tokens to the user than their specified minimum.
- **PROOF:** Solodit/Cyfrin SOL-Defi-AS-14: AMM multi-step slippage bypass when minimum output is not enforced as the final check before user transfer. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-163` — l2_sequencer_uptime_check (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT consume Layer 2 price oracle data without first verifying the rollup sequencer uptime feed is active.
- **WHEN:** When reading Chainlink or similar price feeds on an L2 rollup where sequencer downtime can occur.
- **WHY:** If the L2 sequencer goes offline, on-chain oracle updates stall and price feeds report stale values, exposing protocol valuations to mispricing.
- **PROOF:** Cyfrin Audit Checklist SOL-Defi-Oracle-4: rollup sequencer offline periods stall oracle updates and create stale-price risk. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-164` — oracle_decimal_normalization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER aggregate or compare multiple price feeds without explicitly normalizing each feed's decimal precision.
- **WHEN:** When integrating multiple oracle feeds whose decimals() return values may differ across assets or providers.
- **WHY:** Unnormalized decimal differences across price feeds introduce orders-of-magnitude scaling errors into collateral, debt, and exchange-rate calculations.
- **PROOF:** Cyfrin Audit Checklist SOL-Defi-Oracle-8: varying decimal precision across different price feeds causes valuation inaccuracies. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-165` — pegged_asset_oracle_mismatch (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT substitute a base asset price feed for a wrapped or staked derivative like WBTC or stETH.
- **WHEN:** When pricing pegged, wrapped, or liquid-staked tokens in lending, vault, or collateralized protocols.
- **WHY:** Using an ETH feed for stETH or a BTC feed for WBTC ignores asset-specific depeg events, leaving the protocol overvaluing depegged collateral.
- **PROOF:** Cyfrin Audit Checklist SOL-Defi-Oracle-12: using ETH feeds for stETH or BTC feeds for WBTC exposes protocols to unpriced depeg risk. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-168` — merkle_proof_frontrunning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT publish Merkle root updates or proof claims without accounting for the mempool front-running window.
- **WHEN:** When Merkle proofs are computed off-chain before the corresponding root or proof submission is confirmed on-chain.
- **WHY:** The delay between off-chain proof generation and on-chain publication allows front-running transactions to alter state or intercept proof-dependent operations.
- **PROOF:** Cyfrin Audit Checklist SOL-HMT-1: the time gap between Merkle proof generation and on-chain publication enables front-running of proof setting. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-169` — merkle_leaf_address_binding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER construct claimable Merkle tree leaves without hashing the authorized claimer address into each leaf.
- **WHEN:** When verifying Merkle proofs for token airdrops, reward claims, or address-restricted entitlements.
- **WHY:** Omitting the recipient address from hashed Merkle leaves decouples proofs from ownership, allowing unauthorized callers to reuse valid proofs and claim funds.
- **PROOF:** Cyfrin Audit Checklist SOL-HMT-5: omitting claimable addresses from hashed Merkle leaves allows unauthorized parties to claim. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-170` — nonreentrant_modifier_ordering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT place other state-accessing or external-calling modifiers ahead of the NonReentrant modifier.
- **WHEN:** When stacking multiple Solidity function modifiers on externally callable state-mutating functions.
- **WHY:** Modifiers execute sequentially; running other modifiers before NonReentrant leaves their pre- and post-execution logic unprotected by the reentrancy lock.
- **PROOF:** Cyfrin Audit Checklist SOL-Heuristics-4: modifier ordering affects execution behavior, requiring NonReentrant before other modifiers. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-174` — ccip_destination_chain_allowlist (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT invoke Chainlink CCIP ccipSend without validating destinationChainSelector against an allowlist.
- **WHEN:** When bridging tokens or sending cross-chain messages via Chainlink CCIP sender contracts.
- **WHY:** Unvalidated destinationChainSelector values let senders dispatch messages or tokens to unsupported or unintended chains where assets can be lost.
- **PROOF:** Cyfrin Audit Checklist SOL-Integrations-Chainlink-CCIP-2: unvalidated destinationChainSelector parameters route tokens and messages to unintended chains. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-176` — chainlink_vrf_pending_frontrun (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow Chainlink VRF randomness fulfillment flows to assume immediate execution when the operator LINK subscription balance can drop below the request fee.
- **WHEN:** When integrating Chainlink VRF subscriptions where operators fund LINK dynamically or protocol state depends on pending VRF requests.
- **WHY:** Insufficient LINK pushes the VRF request into a pending state until the subscription is refilled; once refilled, the pending fulfillment transaction can be frontrun, exposing state transitions to adversarial ordering.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Chainlink-VRF-2 (Chainlink VRF pending subscription frontrunning) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-179` — uniswap_onchain_slippage_manipulation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER compute Uniswap swap minimum-output slippage thresholds on-chain from current pool state at transaction execution time.
- **WHEN:** When executing Uniswap swaps on behalf of users or protocol vaults where slippage tolerance protects against adverse execution.
- **WHY:** On-chain slippage calculations read manipulable pool state at execution time, allowing an attacker to move the price beforehand so the contract's computed slippage bound accepts a sandwiched or drained swap output instead of an off-chain user-supplied asset minimum.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Uniswap-1 (on-chain Uniswap slippage calculation manipulation) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-180` — amm_spot_reserve_flashloan (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on AMM liquidity pool token reserves as an unguarded source of truth for asset pricing, collateral value, or share accounting.
- **WHEN:** When a DeFi protocol integrates Uniswap or similar AMM pools for valuation, collateralization, or mint/redeem ratios.
- **WHY:** An attacker can use a flash loan within a single transaction to temporarily skew the AMM pool reserves before interacting with the protocol, distorting reserve-derived prices or ratios to extract value.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Uniswap-5 (flash-loan manipulation of Uniswap pool reserves) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-181` — uniswap_v3_slot0_manipulation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER read Uniswap V3 pool.slot0 to compute sensitive prices, exchange rates, or collateral valuations instead of a TWAP or Chainlink oracle.
- **WHEN:** When integrating Uniswap V3 pools for sensitive price discovery, exchange rates, liquidations, or collateral valuations.
- **WHY:** pool.slot0 returns instantaneous spot state that can be cheaply manipulated with flash loans inside the same block, enabling attackers to sandwich-attack users or exploit mispriced protocol operations.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Uniswap-9 (Uniswap V3 pool.slot0 flash-loan sandwich manipulation) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-183` — crosschain_erc20_decimals_mismatch (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT hardcode or assume identical ERC20 token decimals across different blockchains when bridging or accounting for multi-chain assets.
- **WHEN:** When deploying cross-chain bridges, omnichain vaults, or multi-chain messaging protocols handling ERC20 tokens across distinct chains.
- **WHY:** The same logical ERC20 token can be deployed with different decimal precisions across chains, so forwarding unscaled token amounts without chain-specific decimal adjustment causes massive over-minting or under-crediting.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-McCc-6 (cross-chain ERC20 decimals inconsistency) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-184` — evm_signature_replay_missing_nonce_chainid (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER verify off-chain ECDSA signatures without binding them to a single-use nonce, block.chainid, and EIP-712 structured domain data.
- **WHEN:** When accepting off-chain signed approvals, meta-transactions, or authorizations on EVM smart contracts.
- **WHY:** Omitting a consumed nonce or block.chainid from the signed EIP-712 digest allows an attacker to replay the same valid signature repeatedly on the original chain or across other chains and forks.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Signature-1 (signature replay via missing nonce, block.chainid, and EIP-712) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-186` — erc20_decimal_normalization_mismatch (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER perform arithmetic across multiple ERC20 tokens assuming uniform decimals without querying and normalizing each token's decimals().
- **WHEN:** When calculating exchange rates, collateral ratios, fees, or vault shares across arbitrary or mixed ERC20 tokens.
- **WHY:** ERC20 tokens can use differing decimal precisions, so combining unnormalized balances in shared formulas produces order-of-magnitude calculation errors and mispriced transfers or collateral checks.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-FE-3 (ERC20 decimal mismatch causing calculation errors) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-188` — erc2612_missing_domain_separator (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT deploy or integrate an ERC2612 permit-enabled token that omits or misimplements the standard DOMAIN_SEPARATOR() function.
- **WHEN:** When implementing EIP-2612 gasless permit approvals on ERC20 tokens or integrating external permit tokens.
- **WHY:** Missing DOMAIN_SEPARATOR() breaks standard EIP-2612 domain separation and permit digest verification, introducing vulnerabilities in gasless approval handling and breaking compliant integrators.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-FE-11 (ERC2612 missing DOMAIN_SEPARATOR() permit vulnerability) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-198` — evm_mempool_transaction_order_dependence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER award prizes, execute un-slippage-bounded trades, or accept plaintext secrets based on first-come-first-served transaction order in the public mempool.
- **WHEN:** When contract outcomes depend on transaction ordering and submitted inputs are visible prior to block inclusion.
- **WHY:** Unconfirmed transactions propagate openly across P2P nodes before mining/validation, letting an observer extract the plaintext solution or profitable call parameters and broadcast a competing transaction with a higher gas price so miners include the attacker's transaction first.
- **PROOF:** SWC-114 / CWE-362 (Ethereum mempool gas-price front-running race condition) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-114.md))

### `DEFI-201` — evm_ecrecover_signature_malleability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT key signature replay protection on the signature bytes/hash (v, r, s); always track replay state using the signed message hash and nonce.
- **WHEN:** When verifying off-chain ECDSA signatures via ecrecover and storing used signatures in a mapping to prevent replay attacks.
- **WHY:** ECDSA signatures passed to ecrecover are mathematically non-unique: an attacker lacking the private key can transform (v, r, s) into an alternate valid tuple recovering the same signer address, bypassing signatureUsed[sigHash] checks and replaying the authorized action.
- **PROOF:** SWC-117 / CWE-347 (transaction_malleability.sol ecrecover signature replay) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-117.md))

### `DEFI-205` — ecdsa_signature_replay_malleability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER include the ECDSA signature bytes in the replay-protection hash or omit contract address binding and processed-hash tracking
- **WHEN:** Verifying off-chain signed messages via ecrecover in meta-transactions, gasless relays, or transferProxy-style authorization flows
- **WHY:** Because ecrecover is susceptible to signature malleability, an attacker can derive an alternate valid signature for the same message; if the signature itself is hashed for deduplication or if processed message hashes and the verifying contract address are omitted, the same authorization can be replayed across calls or contracts.
- **PROOF:** SWC-121; CWE-347; SWC-117; 'Replay Attack Vulnerability in Ethereum Smart Contracts Introduced by transferProxy()' ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-121.md))

### `DEFI-206` — proxy_msg_sender_auth_bypass (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER infer authenticity of an off-chain signed payload from msg.sender instead of verifying the signature via ecrecover()
- **WHEN:** Implementing signature-verification fallbacks to accommodate smart-contract callers or proxy relayers that cannot produce EOAs' ECDSA signatures
- **WHY:** Assuming a message originated from its claimed signer whenever msg.sender matches allows intermediate proxy or relayer contracts to spoof or replay unverified payloads, bypassing cryptographic authenticity guarantees.
- **PROOF:** SWC-122; CWE-345: Insufficient Verification of Data Authenticity; Consensys Diligence 0x Audit Report (2018-07-23) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-122.md))

### `DEFI-209` — relayer_insufficient_gas_griefing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER execute unverified external sub-calls in a relayer or forwarder without enforcing minimum gas or reverting on sub-call failure
- **WHEN:** Accepting arbitrary call data from untrusted forwarders or relayers to dispatch a sub-call whose failure does not revert the outer transaction
- **WHY:** A malicious forwarder can supply just enough gas for the outer relayer frame to complete while starving the inner sub-call of sufficient gas, causing the sub-call to fail out-of-gas and effectively censoring user transactions.
- **PROOF:** SWC-126; CWE-691: Insufficient Control Flow Management; Consensys Smart Contract Best Practices (Griefing) ([source](https://github.com/SmartContractSecurity/SWC-registry/blob/master/entries/docs/SWC-126.md))

### `DEFI-230` — erc777_burn_reentrancy (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER override _beforeTokenTransfer for custom state on OpenZeppelin ERC777 <3.4.0-rc.0
- **WHEN:** Using OpenZeppelin ERC777 (<3.4.0-rc.0) with custom _beforeTokenTransfer hooks during burns
- **WHY:** During token burns, _beforeTokenTransfer runs before the external send hook on the sender, while actual balances and totalSupply update afterwards, letting reentrancy observe stale state.
- **PROOF:** Solodit SOL-Basics-VI-OVI-4 (OpenZeppelin ERC777 <3.4.0-rc.0 _beforeTokenTransfer reentrancy) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-231` — erc721_consecutive_accounting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER mint size-1 batches using OpenZeppelin ERC721Consecutive >=4.8.0 and <4.8.2
- **WHEN:** Minting single-token batches (batch size 1) with OpenZeppelin ERC721Consecutive >=4.8.0 <4.8.2
- **WHY:** Single-token batches skip updating receiver balances in ERC721Consecutive, causing subsequent transfers from that receiver to overflow the balance reported by balanceOf.
- **PROOF:** Solodit SOL-Basics-VI-OVI-8 (OpenZeppelin ERC721Consecutive >=4.8.0 <4.8.2 batch size 1 balance bug) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-232` — eip1271_signature_verification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume SignatureChecker.isValidSignatureNow never reverts on OpenZeppelin >=4.1.0 <4.7.1
- **WHEN:** Verifying smart contract signatures via SignatureChecker in OpenZeppelin >=4.1.0 <4.7.1 on Solidity >=0.8.0
- **WHY:** Solidity 0.8 abi.decode reverts when raw return data overflows the target type, causing non-standard EIP-1271 contracts to revert inside isValidSignatureNow instead of returning false.
- **PROOF:** Solodit SOL-Basics-VI-OVI-12 (OpenZeppelin SignatureChecker >=4.1.0 <4.7.1 abi.decode revert) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-233` — erc1155_mint_supply_consistency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER read totalSupply as synchronized inside onERC1155Received on OpenZeppelin >=4.2.0 <4.3.3
- **WHEN:** Minting ERC1155 tokens to a contract implementing onERC1155Received in OpenZeppelin >=4.2.0 <4.3.3
- **WHY:** The mint flow updates the receiver's balance and invokes the external onERC1155Received hook before updating totalSupply, exposing inconsistent supply state during the callback.
- **PROOF:** Solodit SOL-Basics-VI-OVI-16 (OpenZeppelin ERC1155 >=4.2.0 <4.3.3 mint totalSupply ordering) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-270` — layerzero_onft (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER omit both token ownership and sender transfer-permission checks inside a LayerZero ONFT _debitFrom implementation.
- **WHEN:** Implementing or overriding _debitFrom in a LayerZero ONFT cross-chain NFT bridge contract
- **WHY:** If _debitFrom fails to verify both that the specified owner actually owns the tokenId and that the caller/sender holds transfer approval or ownership permissions, an unauthorized caller can bridge or debit another user's NFT.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-LayerZero-1: ONFT _debitFrom missing tokenId owner and transfer permission validation ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-271` — layerzero_messaging (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT deploy a LayerZero User Application without implementing ILayerZeroUserApplicationConfig and a functional forceResumeReceive.
- **WHEN:** Building cross-chain messaging contracts on LayerZero that receive sequential messages into a User Application
- **WHY:** Without implementing ILayerZeroUserApplicationConfig and exposing forceResumeReceive, an unexpected or reverting cross-chain payload cannot be cleared or bypassed, leaving the LayerZero message queue permanently blocked for subsequent messages.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-LayerZero-5: missing ILayerZeroUserApplicationConfig.forceResumeReceive blocks message queue ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-308` — starknet_l1_l2_bridging (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER escrow L1 tokens in a Starknet bridge without L1-to-L2 message cancellation.
- **WHEN:** Depositing L1 ERC20 assets into an L1-to-L2 bridge via sendMessageToL2.
- **WHY:** Starknet sequencers do not guarantee L1-to-L2 message execution during gas spikes; without startL1ToL2MessageCancellation and cancelL1ToL2Message, failed messages permanently lock escrowed L1 funds.
- **PROOF:** AAVE Starknet L1-to-L2 bridge audit finding on unprocessable sequencer messages ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cairo/l1_to_l2_message_failure/README.md))

### `DEFI-312` — cosmos_abci_execution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER iterate over unbounded user or loan arrays inside Cosmos BeginBlocker or EndBlocker.
- **WHEN:** Running automatic state updates, interest accrual, or slashing in Tendermint ABCI block hooks.
- **WHY:** ABCI BeginBlocker and EndBlocker execute without gas metering, so nested loops over unbounded positions let attackers spam tiny loans until block processing stalls and halts the chain.
- **PROOF:** althea-net/cosmos-gravity-bridge GitHub Issue #347 (expensive nested loop in EndBlocker slashing) ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/abci_fast/README.md))

### `DEFI-315` — cosmos_bank_accounting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER compute Cosmos lending token exchange rates from raw x/bank SpendableCoins balances.
- **WHEN:** Deriving cToken-style share prices using live module account balances in Cosmos SDK keepers.
- **WHY:** Because x/bank allows unsolicited transfers directly into module accounts, raw SpendableCoins includes unrecorded donations that arbitrarily skew the calculated exchange rate.
- **PROOF:** Trail of Bits Cosmos lending GetExchangeRate SpendableCoins inflation vector ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/broken_bookkeeping/README.md))

### `DEFI-316` — cosmos_tx_authentication (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER persist or authorize against a Cosmos message identity field different from GetSigners().
- **WHEN:** Handling multi-actor or delegated Cosmos SDK messages containing separate signer and target fields.
- **WHY:** Tendermint only verifies signatures against addresses returned by GetSigners(); reading an unchecked msg.Author field in the msgServer handler lets any valid signer impersonate arbitrary users.
- **PROOF:** Trail of Bits Cosmos MsgCreatePost GetSigners(Signer) vs CreatePost(Author) spoofing flaw ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/incorrect_getsigners/README.md))

### `DEFI-323` — multisig_access_control (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allow a group-owned multi-signature wallet to remove an owner (including the creator) when doing so leaves zero valid owners.
- **WHEN:** Replacing a single-owner isOwner modifier with a shared group validOwner modifier where addOwner and transfers both require validOwner.
- **WHY:** If an owner removes the creator or sole remaining owner, the owner set drops to zero and every validOwner-gated function—including addOwner and fund transfers—becomes permanently uncallable, locking all ETH forever.
- **PROOF:** Will it Scale (Tutorial 26): accidentally left owner removal callable against the sole constructor-initialized owner after removing isOwner, creating a total ETH lockup bug in the multi-sig wallet. ([source](https://www.youtube.com/watch?v=LGCMZ7S_ITE))

### `DEFI-336` — bridge_root_initialization (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER map an uninitialized zero-hash (0x00) sentinel to a valid or acceptable root in Merkle message verification.
- **WHEN:** When upgrading, initializing, or indexing cross-chain message-root mappings in optimistic or light-client bridges.
- **WHY:** Storage lookups for unproven messages return 0x00 by default; marking 0x00 as acceptable collapses proof verification and allows unbacked minting.
- **PROOF:** Nomad Bridge August 2022 ($190M+ drain): Replica.sol upgrade marked 0x00 as acceptableRoot(), letting unproven messages match confirmAt[0x00]. ([source](https://sm4rty.medium.com/nomad-bridges-200-million-exploit-postmortem-9d1cd83db1f7))

### `DEFI-337` — solana_sysvar_introspection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT read cross-instruction signature precompile results via load_instruction_at or unvalidated sysvar account parameters.
- **WHEN:** When verifying Secp256k1 or Ed25519 guardian or validator signatures in Solana bridge or settlement programs.
- **WHY:** Deprecated introspection helpers parse caller-supplied account bytes without checking the Sysvar111... address, allowing spoofed precompile verification records.
- **PROOF:** Wormhole Bridge February 2022 ($325M / 120,000 wETH): verify_signatures called load_instruction_at instead of load_instruction_at_checked, accepting a fake sysvar. ([source](https://secure-contracts.com/not-so-smart-contracts/solana/sysvar_account_check/index.html))

### `DEFI-338` — bridge_authority_key_substitution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allow cross-chain message execution relays to invoke arbitrary target contracts and selectors with the bridge manager's own authority.
- **WHEN:** When designing cross-chain execution dispatchers that verify keeper quorums and forward payloads on the destination chain.
- **WHY:** If the manager contract holds administrative privilege over its key-storage contract, a cross-chain call can route directly into keeper key-rotation routines.
- **PROOF:** Poly Network August 2021 ($610M): cross-chain payload targeted EthCrossChainData key-update routine using EthCrossChainManager privileges. ([source](https://www.elliptic.co/insights/over-1-billion-stolen-from-bridges-so-far-in-2022-as-harmony-s-horizon-bridge-becomes-latest-victim-in-100-million-hack/))

### `DEFI-339` — randao_last_revealer_withholding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume sequential commit-reveal randomness accumulators resist bias when an actor can observe and withhold trailing epoch reveals.
- **WHEN:** When designing PoS proposer-selection beacons using per-slot signature mixing (such as RANDAO) without VDFs or threshold randomness.
- **WHY:** A proposer controlling trailing epoch slots computes resulting seeds in advance and selectively skips blocks to bias next-epoch leadership odds.
- **PROOF:** arXiv Markov Decision Process analyses of Ethereum RANDAO showing proposer-share amplification via strategic tail-slot block withholding. ([source](https://arxiv.org/pdf/2409.19883))

### `DEFI-340` — pos_weak_subjectivity_long_range (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER sync a PoS full node or on-chain light client from genesis without enforcing a fresh out-of-band Weak Subjectivity Checkpoint.
- **WHEN:** When bootstrapping cold-start nodes, recovering long-offline clients, or verifying historical PoS validator transitions in bridges.
- **WHY:** Unbonded validators who already withdrew stake can rewrite an alternative history from past epochs at zero computational cost and zero slashable risk.
- **PROOF:** Ethereum Weak Subjectivity specification (phase0/weak-subjectivity.md) and arXiv PoS posterior-corruption proofs bounding validator churn windows. ([source](https://ethereum.github.io/consensus-specs/specs/phase0/weak-subjectivity/))

### `DEFI-344` — zk_onchain_verifiers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER accept uint256 public inputs, nullifiers, or Merkle zero-leaves in an EVM smart contract without requiring value < SNARK_SCALAR_FIELD on-chain.
- **WHEN:** Bridging 256-bit Solidity uint256 values into a SNARK verifier whose scalar field prime p (e.g., BN254 or zokratesPrime) is smaller than 2^256.
- **WHY:** Values x and x + p are distinct uint256 values on-chain (bypassing nullifier-spent mappings or corrupting zero leaves) yet reduce to the exact same scalar field element inside the circuit, enabling double-spends or Merkle proof overflows.
- **PROOF:** 0xPARC/zk-bug-tracker README.md bugs '5. Zk-Kit: Missing Smart Contract Range Check' (IncrementalBinaryTree.sol) and '18. EY Nightfall: Missing Nullifier Range Check'. ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `DEFI-345` — solana_program_concurrency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER key a multi-instruction Solana state lock on the initiator's signer pubkey instead of the per-execution temporary storage PDA.
- **WHEN:** Splitting a single logical Merkle tree insertion across multiple Solana instructions that hold a lock on shared tree state across slots.
- **WHY:** Binding the lock to signer.key lets the same signer interleave two concurrent multi-instruction transactions, overwriting filled_subtrees[] with the second transaction's data while finalizing payment for the first to insert an unpaid UTXO.
- **PROOF:** 0xPARC/zk-bug-tracker README.md Light Protocol Solana Poseidon Merkle tree concurrency bug (HashCloak audit, _tmp_storage_pda fix). ([source](https://github.com/0xPARC/zk-bug-tracker/blob/main/README.md))

### `DEFI-346` — solidity_integer_semantics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER cast an unbounded uint256 input to signed int256 in Solidity >=0.8.0 supply-cap or accounting checks without bounding value <= uint256(type(int256).max), because explicit signed casts do not revert on overflow.
- **WHEN:** Writing Solidity >=0.8.0 minting, vesting, or delta accounting functions that accept uint256 amounts and compare or accumulate them against int256 state variables.
- **WHY:** Even in Solidity >=0.8.0 where arithmetic overflows revert, explicit integer sign conversions like int256(value) silently reinterpret any uint256 >= 2^255 as a negative int256. The cap check int256(value) + totalMinted < totalMintable trivially passes, totalMinted becomes deeply negative, and balances[msg.sender] += value credits >= 2^255 tokens.
- **PROOF:** Exercise-3 MintableToken.mint(uint256 value) under pragma solidity ^0.8.0 checks int256(value) + totalMinted < totalMintable, allowing large uint256 values to wrap negative and bypass totalMintable. ([source](https://github.com/crytic/building-secure-contracts/blob/master/program-analysis/echidna/exercises/Exercise-3.md))

### `DEFI-347` — flash_loan_accounting_invariants (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER enforce flash-loan repayment solely by checking the pool contract's raw ETH balance (such as balanceBefore) when the pool also exposes internal balance accounting.
- **WHEN:** Implementing ETH flash-loan pools that hold user balances alongside flash-loan liquidity and verify post-callback solvency via aggregate contract balance checks.
- **WHY:** Checking only raw contract ETH balance before and after the flash-loan callback cannot distinguish genuine loan repayment from returning borrowed funds through another internal accounting path, leaving the aggregate balance intact during the loan while inflating claimable liabilities that drain the pool afterward.
- **PROOF:** Exercise-7 (SideEntranceLenderPool) documents misconfigured ETH balance accounting where balanceBefore tracks the contract's raw balance across a flash loan, violating the invariant that the pool balance cannot change. ([source](https://github.com/crytic/building-secure-contracts/blob/master/program-analysis/echidna/exercises/Exercise-7.md))

### `DEFI-348` — fixed_point_rounding_exploitation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate token-purchase payments with truncating integer division that allows a strictly positive token amount to compute a required wei payment of zero.
- **WHEN:** Implementing token sale, minting, or swap validation functions (such as is_valid_buy) that relate wei_amount to tokens_amount using EVM integer arithmetic.
- **WHY:** Because integer division truncates fractional remainders toward zero, small positive token quantities or unscaled denominators produce a required payment of wei_amount == 0 while tokens_amount >= 1, letting attackers repeatedly acquire free tokens on non-reverting execution paths.
- **PROOF:** Manticore Exercise 1 (Arithmetic rounding in token.sol / is_valid_buy) catches alive ready_states satisfying wei_amount == 0 and tokens_amount >= 1. ([source](https://github.com/crytic/building-secure-contracts/blob/master/program-analysis/manticore/exercises/exercise1.md))

### `DEFI-349` — multi_transaction_state_overflow (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER treat single-transaction symbolic checks or per-call input bounds as sufficient proof against integer overflow on cumulative state variables such as sellerBalance.
- **WHEN:** Auditing or symbolically verifying contracts that accumulate user-supplied values across multiple calls into persistent storage variables.
- **WHY:** Two individually non-overflowing calls to a state-mutating function like add(x) can sum past the unsigned integer maximum on the second transaction, wrapping sellerBalance below the first deposit even though every single-transaction trace appears safe.
- **PROOF:** Manticore Exercise 2 (Arithmetic overflow through multiple transactions in Overflow.add) requires two sequential symbolic add calls before sellerBalance() drops below the first input. ([source](https://github.com/crytic/building-secure-contracts/blob/master/program-analysis/manticore/exercises/exercise2.md))

### `DEFI-354` — solana_pda_canonical_bump (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pass a caller-supplied bump seed to Pubkey::create_program_address without verifying it matches Pubkey::find_program_address.
- **WHEN:** Deriving Program Derived Addresses (PDAs) in Solana Rust or Anchor instructions to enforce unique per-seed state accounts.
- **WHY:** Multiple valid off-curve bump values (<255) exist for the same logical seed set, allowing an attacker to supply a non-canonical bump to spawn shadow PDAs that bypass uniqueness checks or double-claim per-user allocations.
- **PROOF:** Pubkey::find_program_address iterates downward from bump 255 to enforce the unique canonical bump; accepting unvalidated bumps in create_program_address enables duplicate PDA state (zealynx.io, neodyme.io). ([source](https://www.zealynx.io/glossary/bump-seed-canonicalization))

### `DEFI-355` — solana_arbitrary_cpi (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER execute invoke_signed with PDA signer seeds against an UncheckedAccount or unvalidated caller-supplied program ID.
- **WHEN:** Performing Cross-Program Invocations (CPIs) to token, swap, or external callback programs using program-owned PDA authority.
- **WHY:** Solana CPI forwards the caller's PDA signer privileges directly to the invoked program account; substituting a malicious program ID inherits the PDA signature inside that CPI frame to drain vaults or reassign account ownership.
- **PROOF:** Anchor enforces target program identity via Program<'info, T>; unvalidated UncheckedAccount targets in invoke_signed expose PDA signer authority to arbitrary CPIs (sentinelone.com, solana.com). ([source](https://www.sentinelone.com/vulnerability-database/cve-2026-45137/))

### `DEFI-356` — solana_collateral_root_of_trust (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER trust an SPL token account or mint field as valid collateral without checking the root bank, mint authority, and pool provenance.
- **WHEN:** Accepting external LP tokens or wrapped pool shares as collateral in Solana lending, stablecoin, or vault programs.
- **WHY:** SPL token accounts only prove balance under an arbitrary mint; if the program fails to verify the mint matches a trusted, program-derived pool or bank account, an attacker can mint worthless custom LP tokens to back unlimited protocol debt.
- **PROOF:** Cashio Protocol exploit (March 2022, ~$52M loss): missing validation on Saber LP collateral accounts allowed minting billions of unbacked CASH stablecoins (certik.com, medium.com). ([source](https://medium.com/@rohitrohitgjpr/history-of-solana-security-incidents-a-deep-dive-into-outages-exploits-and-evolution-a2b9c4d5e4c3))

### `DEFI-357` — solana_owner_pda_validation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER deserialize fee-accumulator, tick, or oracle accounts without verifying both AccountInfo::owner and canonical PDA seed derivation.
- **WHEN:** Reading auxiliary state accounts (e.g., CLMM tick arrays or reward accumulators) passed by the caller during fee claims or swaps.
- **WHY:** In Solana's stateless-program architecture, any caller can create an arbitrary account with identical byte layout and inflated fee-growth fields; without checking program ownership and PDA derivation, the instruction pays out phantom fees from real pools.
- **PROOF:** Crema Finance exploit (July 2022, ~$8.8M loss): missing owner and PDA validation on CLMM tick accounts allowed injecting forged tick fee accumulators with flash loans (zerodaydev.dev, medium.com). ([source](https://zerodaydev.dev/exploit-data.html))

### `DEFI-358` — move_generics_type_confusion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER accept an unconstrained generic type parameter T or unauthenticated phantom type in Move pool, vault, or capability accounting.
- **WHEN:** Writing generic Move modules on Aptos or Sui that index balances, collateral, or permissions by type parameter <T>.
- **WHY:** While Move's linear type system prevents duplicating Coin<T> instances, any external module can define a worthless struct and pass it as T unless gated by a registered pool witness or type registry, spoofing collateral or reward accounting.
- **PROOF:** OtterSec and Zellic Move audits (including Cetus and Scallop ecosystem patterns) flag unconstrained generics and missing witness validation as primary type-confusion vectors (safeedges.in, github.com). ([source](https://github.com/Monethic/awesome-move-security))

### `DEFI-361` — cosmos_ibc_timeout_escrow_lock (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume IBC packet timeouts will cleanly refund escrowed tokens without verifying channel-close and light-client expiry edge cases.
- **WHEN:** Writing custom ibc-go modules or ICS-20 transfer middleware that escrow coins in module accounts across chains.
- **WHY:** If a counterparty channel closes abruptly or its IBC light client expires before a MsgTimeout is relayed, missing fallback or recovery paths leave original user tokens permanently stranded inside the source module escrow account.
- **PROOF:** IBC audit checklists and Immunefi/ibc-go security advisories highlight channel-closure and expired-client timeout edges in OnTimeoutPacket as permanent escrow fund-lock vectors (immunefi.com, mintlify.app). ([source](https://immunefi.com/bug-bounty/cosmos/scope/))

### `DEFI-362` — cosmos_ibc_double_refund (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER allow both OnTimeoutPacket and OnAcknowledgementPacket error handlers to refund escrow without atomic packet commitment deletion.
- **WHEN:** Implementing custom IBC packet callbacks or middleware wrapping ICS-20 token transfer escrow and mint logic.
- **WHY:** If a packet commitment is not strictly consumed and verified once per sequence number across both timeout and acknowledgement paths, a relayer or edge-case race can trigger duplicate refunds from the module escrow, inflating supply or draining reserves.
- **PROOF:** Cosmos IBC auditing standards require strict single-use packet commitment consumption across MsgTimeout and MsgAcknowledgement handlers to prevent double-refund exploits (hackerbane.com, github.com). ([source](https://github.com/cosmos/interchain-security/issues/283))

### `DEFI-364` — l2_evm_equivalence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER deploy contracts using runtime-supplied bytecode in assembly create/create2 on zkSync Era without compile-time bytecode visibility
- **WHEN:** Writing factory contracts that deploy arbitrary runtime `bytes memory bytecode` via Yul `create` or `create2` for zkSync Era or multi-chain EVM deployments
- **WHY:** zkSync Era deploys via bytecode hashes in EIP-712 `factoryDeps` and rewrites Yul `datasize`/`dataoffset` at compile time; dynamic runtime bytecode cannot be pre-hashed by the compiler and silently fails despite working on Ethereum Mainnet.
- **PROOF:** kadenzipfel/smart-contract-vulnerabilities:vulnerabilities/unsupported-opcodes.md (myFactory dynamic bytecode create example vs zkSync ContractDeployer and factoryDeps) ([source](https://github.com/kadenzipfel/smart-contract-vulnerabilities/blob/master/vulnerabilities/unsupported-opcodes.md))

### `DEFI-366` — evm_call_semantics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER omit an extcodesize check or contract-existence verification before treating a low-level call's boolean success as proof of execution
- **WHEN:** Performing low-level `address.call`, `delegatecall`, or `staticcall` on an arbitrary or unverified target address
- **WHY:** Unlike high-level contract calls where Solidity inserts `extcodesize` or ABI-decoding checks, the EVM returns `success == true` for low-level calls to EOAs or non-existent/destructed contracts, letting state transitions proceed as if the callee ran.
- **PROOF:** kadenzipfel/smart-contract-vulnerabilities:vulnerabilities/unsafe-low-level-call.md (Successful call to non-existent contract section citing Solidity v0.8.15 control-structures docs) ([source](https://github.com/kadenzipfel/smart-contract-vulnerabilities/blob/master/vulnerabilities/unsafe-low-level-call.md))

### `DEFI-368` — ecdsa_signature_verification (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER track signature replay protection by mapping raw signature bytes instead of the hashed message payload or explicit nonce
- **WHEN:** Implementing replay protection for ECDSA-signed meta-transactions, claims, or permits on secp256k1
- **WHY:** Due to elliptic curve x-axis symmetry on secp256k1, anyone can compute `(r, -s mod n)` from a valid `(r, s)` without the private key, producing a distinct valid signature byte string that bypasses `signatureUsed[signature]` checks.
- **PROOF:** kadenzipfel/smart-contract-vulnerabilities:vulnerabilities/signature-malleability.md (signatureUsed[signature] mapping exploited via secp256k1 (r, -s mod n) complementary signature) ([source](https://github.com/kadenzipfel/smart-contract-vulnerabilities/blob/master/vulnerabilities/signature-malleability.md))

### `DEFI-081` — solidity_operator_precedence (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do not assume Solidity operator precedence matches JavaScript, C, or other mainstream programming languages.
- **WHEN:** Writing or auditing compound expressions and conditionals in Solidity without explicit parenthesization.
- **WHY:** Despite borrowing JavaScript-style syntax, Solidity defines non-standard operator precedence rules that silently invert evaluation order compared to mainstream languages, routing contract execution into unintended code paths.
- **PROOF:** Trail of Bits ("Anatomy of an Unsafe Smart Contract Programming Language") demonstrates a multi-operator branching expression where nearly all major languages enter case 1 while Solidity evaluates into case 2 due to divergent operator precedence. ([source](https://www.youtube.com/watch?v=JaUIxMJAOsA))

### `DEFI-284` — erc20_abi_decoding (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER call transfer using a strict bool-returning ERC20 interface without return-data checks.
- **WHEN:** Interacting with non-standard ERC20 tokens that return no data from transfer calls.
- **WHY:** Solidity enforces automatic return data size checks when ABI-decoding an expected bool, causing every transfer call to revert on empty return data.
- **PROOF:** Trail of Bits non-standard-tokens.md Missing Return Data / Transfer Success Status section. ([source](https://github.com/crytic/building-secure-contracts/blob/master/development-guidelines/non-standard-tokens.md))

### `DEFI-296` — algorand_asa_id_verification (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER accept or credit an Algorand Standard Asset transfer without asserting Txn.xfer_asset() equals the exact expected asset ID.
- **WHEN:** Algorand smart contracts or smart signatures authorizing or accounting for ASA deposits and swaps.
- **WHY:** Unchecked AssetTransfer transactions let an attacker supply a worthless ASA instead of the expected pool asset, minting LP shares or draining real value.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/asset_id_check: unchecked ASA ID lets attackers deposit a low-value asset twice into an LP pool and drain both reserves. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/asset_id_check/README.md))

### `DEFI-297` — algorand_oncomplete_clearstate_bypass (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate a paired Algorand ApplicationCall in an atomic group without asserting its OnComplete field equals the expected action (e.g., NoOp).
- **WHEN:** Algorand stateful applications verifying companion calls in an atomic transaction group (such as flash loan borrow/repay pairs).
- **WHY:** Setting OnComplete to ClearState routes execution to the clear-state program instead of the approval program, bypassing method-level validation checks.
- **PROOF:** Trail of Bits not-so-smart-contracts/algorand/clear_state_transaction_check: flash-loan take_flash_loan checks app ID and selector on pay_flash_loan without checking OnComplete. ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/algorand/clear_state_transaction_check/README.md))

### `DEFI-086` — zkvm_rollups_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT treat manual security audits alone as sufficient assurance against soundness or completeness bugs in production Rust zkVMs powering rollups or dApps.
- **WHEN:** General-purpose zkVMs executing Rust programs to generate succinct cryptographic proofs for decentralized applications and blockchain rollups.
- **WHY:** Complex constraint systems and execution semantics create subtle edge cases where invalid executions pass verification (soundness failure) or valid executions fail (completeness failure) that human auditors miss without automated systematic testing.
- **PROOF:** "Arguzz: Testing zkVMs for Soundness and Completeness Bugs" evaluated six production zkVMs (RISC Zero, Nexus, Jolt, SP1, OpenVM, and Pico) and discovered 11 bugs across three of them—including a $50,000 bounty bug in RISC Zero—despite prior audits. ([source](http://arxiv.org/abs/2509.10819v1))

### `DEFI-112` — low_threshold_multisig_untimelocked_proxy_upgrade (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow a low-threshold multisig (such as 3-of-11) to execute immediate, untimelocked proxy implementation upgrades or Pool Provider ownership transfers.
- **WHEN:** When a multi-chain lending protocol governs upgradeable pool proxies and admin ownership across chains via a single multisig configuration.
- **WHY:** Compromising just the minimum quorum of signers (3 of 11) grants instantaneous administrative control to swap pool implementations to pre-deployed malicious contracts across every chain simultaneously before monitoring or users can exit.
- **PROOF:** Radiant Capital - Rekt II (2024-10-16): attackers compromised at least 3 of 11 multisig signers, transferred Pool Provider ownership to malicious contracts, upgraded lending pool proxies simultaneously on Arbitrum and BSC, and drained over $53M. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20241016-RadiantCapital.json))

### `DEFI-114` — multichain_safe_acl_role_escalation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER reuse the same low-threshold (2/3) multisig wallet with instant, untimelocked ACLManager role-granting power across multiple chain deployments.
- **WHEN:** When deploying an EVM lending protocol across multiple chains (e.g., HyperEVM and MegaETH) controlled by Gnosis Safe multisigs and an ACLManager.
- **WHY:** A single 2-of-3 Safe compromise lets the attacker replay Safe execTransaction calls on every chain within minutes, granting arbitrary admin and minting roles to an attacker EOA without any timelock delay for defenders to pause or revoke.
- **PROOF:** Purrlend Exploit (2026-04-25): compromise of the team's 2/3 Gnosis Safe (0x4c2444d8...) allowed Safe execTransaction RoleGranted escalations on ACLManager on both HyperEVM (01:20 UTC) and MegaETH (01:39 UTC), draining $1.2M and $325K respectively. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260425-Purrlend.json))

### `DEFI-121` — unmonitored_ownership_transfer_dwell_window (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT leave Ownable custody contracts without two-step ownership acceptance (Ownable2Step), timelocks, and real-time alerting on transferOwnership events.
- **WHEN:** When legacy or active custody contracts retain administrative ownership-transfer methods with power over locked assets.
- **WHY:** Absent automated ownership-change alerts and a timelock delay, an attacker silently acquires contract ownership and gets multi-day dwell time to fund gas wallets and stage drain contracts while affected projects remain completely unaware.
- **PROOF:** DxSale Legacy Locker Exploit (DxSale-20260528): Phase 1 transferOwnership on 0xEb3a9C56 occurred at 01:08 UTC on May 26, leaving a 51-hour window before the Phase 3 batch-drain transaction 0x16a932b7... executed at 03:45:50 UTC on May 28. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260528-DxSale.json))

### `DEFI-124` — bridge_alternate_submit_entrypoint_bypass (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expose multiple bridge batch-submission entrypoints (e.g., distinct selectors per token type or relayer path) without unified per-window outflow caps and identical quorum validation.
- **WHEN:** When a validator-relayed bridge supports multiple batch-submission function selectors across different relayer addresses and asset classes.
- **WHY:** Attackers who compromise multiple validator keys cycle across relayer identities and alternate batch selectors in parallel, bypassing single-entrypoint monitoring and extracting heterogeneous asset classes before defenders correlate the calls.
- **PROOF:** Gravity Bridge Validator Key Compromise (GravityBridge-20260530): attacker drained ~$5.4M using submitBatch() (selector 0xc35d5cb3) via relayer 0xf1d1... for USDC/PAXG/USDT and a separate method (selector 0x8690ff98) via relayer 0x97a958... for 274.35 WETH. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260530-GravityBridge.json))

### `DEFI-125` — bridge_zero_timelock_high_value_batch_exit (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT allow validator-signed bridge batch withdrawals to settle multi-million-dollar custody exits immediately without a per-batch outflow cap or challenge timelock.
- **WHEN:** When a cross-chain bridge holds millions in custody governed solely by off-chain validator batch signatures.
- **WHY:** With zero per-batch ceiling or challenge delay, compromised validator keys convert fraudulent batch messages into finalized multi-million-dollar token transfers in ~3 minutes, giving defenders no reaction window before funds are swapped to ETH and routed to exchanges.
- **PROOF:** Gravity Bridge Validator Key Compromise (GravityBridge-20260530): four fraudulent batch submissions between 02:27:59 and 02:31:11 UTC (192 seconds) drained 4,349,701.31 USDC, 274.35 WETH, 434,072.40 USDT, and 14.16 PAXG (~$5.4M total). ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260530-GravityBridge.json))

### `DEFI-126` — sgx_enclave_single_trust_bridge_custody (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use a single SGX enclave signing key as the sole root of trust authorizing withdrawals across L1 native-ETH bridge and ERC-20 vault contracts without multi-prover heterogeneity.
- **WHEN:** When securing rollup or cross-chain L1 bridge ETH and ERC20Vault custody with Trusted Execution Environment (SGX) proof attestations.
- **WHY:** Once an SGX enclave key is leaked or extracted, the attacker can forge valid enclave-signed authorizations to empty both the native ETH bridge and ERC20Vault transferOut paths simultaneously without tripping any independent cryptographic verifier.
- **PROOF:** Taiko Bridge SGX Enclave Key Leak Exploit (Taiko-20260622): an SGX enclave key leak allowed unauthorized drains of 295.97222 ETH from Taiko L1 Bridge (0xd60247c6...) and ~$1.18M+ across 9 tokens via ERC20Vault (0x996282cA...) transferOut calls. ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260622-Taiko.json))

### `DEFI-127` — bridge_multi_hour_unthrottled_drain (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit rolling-window cumulative outflow circuit breakers shared across paired L1 native-ETH bridge and ERC20Vault custody contracts.
- **WHEN:** When bridge withdrawals are split across separate native-ETH bridge contracts and ERC20Vault transferOut paths holding multi-token reserves.
- **WHY:** Even when individual withdrawals are split into dozens of smaller transactions, lacking a shared rolling-window outflow cap across both vaults lets an attacker drip and drain 10 distinct assets over nearly four hours straight into CEX deposit addresses before manual halting.
- **PROOF:** Taiko Bridge SGX Enclave Key Leak Exploit (Taiko-20260622): attacker executed 26 internal ETH bridge drains and 10+ ERC20Vault transferOut txs across blocks 25368853–25370061 (22:18 to 02:10 UTC, ~3h52m), depositing 1.99M TAIKO directly to MEXC (0x5fbc60a12bc6...). ([source](https://github.com/DeFiHackLabs/DeFi-Hack-Chronicle/blob/main/public/data/hacks/20260622-Taiko.json))

### `DEFI-343` — light_client_sync_committee_trust (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat unbonded or small-committee light-client header signatures as equivalent to full economic finality across cross-chain bridges.
- **WHEN:** When building light-client bridges that verify rotating validator subsets or headers without validating state transitions or weak-subjectivity bounds.
- **WHY:** Small or expired committees lack full slashable stake guarantees; compromised or stale committee keys can sign arbitrary state roots to a trusting light client.
- **PROOF:** arXiv "Unconditionally Safe Light Client" and Ethereum weak-subjectivity analyses detailing sync-committee and stale-checkpoint corruption risks. ([source](https://arxiv.org/html/2405.01459v1))

## Tier A — Empirical Failure Modes & Postmortems (65)

### `DEFI-250` — liquidation_frontrun_griefing (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow borrowers to block or invalidate pending liquidations by front-running with a tiny collateral top-up.
- **WHEN:** When a lending protocol permits permissionless collateral additions on underwater or near-threshold positions in the public mempool.
- **WHY:** A borrower monitoring the mempool can front-run a liquidator's transaction by adding a minimal amount of collateral to push health just above the threshold, causing liquidator transactions to revert and griefing protocol solvency.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-Lending-6: users can grief liquidators and prevent liquidation by front-running and slightly increasing collateral. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-252` — lsd_repricing_sandwich_attack (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pair public-mempool staking exchange-rate repricing updates with instant ETH withdrawals in a Liquid Staking protocol.
- **WHEN:** When a liquid staking ERC20 token accrues rewards via periodic on-chain exchange-rate updates and supports immediate redemption.
- **WHY:** Because staking rewards monotonically raise the ERC20-to-ETH exchange rate, an attacker can front-run the repricing transaction with a large ETH deposit and immediately back-run it with an instant withdrawal at the higher rate, draining ETH risk-free; repricing must go through private mempools alongside withdrawal queues.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-LSD-2: instant withdrawals allow a risk-free sandwich attack around exchange-rate repricing updates (front-run deposit, back-run withdraw) to drain ETH. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-260` — try_catch_gas_forwarding (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume a try/catch block catches failures safely without reserving adequate gas.
- **WHEN:** Wrapping external contract calls in try/catch blocks inside state-transition paths.
- **WHY:** Insufficient forwarded gas triggers unexpected subcall failure and misrouted catch execution.
- **PROOF:** Cyfrin audit-checklist SOL-Heuristics-5 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-265` — balancer_boosted_pool_supply (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT read totalSupply to measure circulating BPT on a Balancer Boosted Pool.
- **WHEN:** Computing share prices, collateral values, or pool weights for Balancer Boosted Pools.
- **WHY:** Boosted Pools pre-mint Phantom BPT held by the pool itself, so only virtualSupply reflects circulation.
- **PROOF:** Cyfrin audit-checklist SOL-Integrations-Balancer-3 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-285` — token_accounting (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT integrate tokens that expose multiple contract addresses for balance updates.
- **WHEN:** Onboarding third-party ERC20 tokens into protocol vaults, pools, or accounting ledgers.
- **WHY:** Tokens with multiple entry points for balance updates violate single-address balance assumptions and allow state tracking across addresses to diverge.
- **PROOF:** Trail of Bits token_integration.md checklist item requiring a single token address. ([source](https://github.com/crytic/building-secure-contracts/blob/master/development-guidelines/token_integration.md))

### `DEFI-331` — twap_oracle_redemption_arbitrage (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER price volatile redemption collateral using a lagging TWAP oracle in an open mint-redeem stablecoin contract
- **WHEN:** When a fractional-algorithmic stablecoin relies on a multi-minute Time-Weighted Average Price to resist flash loans while allowing instant redemptions
- **WHY:** During a rapid market drop, the TWAP reports a historical average price well above the falling real-time spot price. Arbitrageurs buy discounted stablecoins, redeem them at the inflated TWAP rate for hard collateral plus excess newly minted tokens, and dump those tokens into spot—converting a market dip into a risk-free extraction loop.
- **PROOF:** On June 16, 2021, Iron Finance's 10-minute TWAP oracle lagged TITAN's vertical spot crash from over $60 toward $0, enabling risk-free IRON redemption arbitrage that flooded TITAN supply and pushed IRON well below $0.70. ([source](https://thedefiant.io/news/defi/iron-finance-implodes-after-bank-run))

### `DEFI-332` — peg_stability_module_bank_contagion (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER give a decentralized stablecoin uncapped 1:1 Peg Stability Module exposure to a single fiat-backed stablecoin
- **WHEN:** When a decentralized CDP stablecoin accepts a centralized fiat-backed stablecoin at a fixed 1:1 swap ratio to tighten its peg
- **WHY:** Arbitrageurs flood the module with whichever centralized stablecoin carries the highest risk or lowest yield, turning the decentralized stablecoin into a wrapped proxy for commercial bank deposits. When a partner bank fails and halts weekend redemptions, the centralized token depegs and transmits TradFi banking contagion directly into DeFi.
- **PROOF:** During the March 2023 Silicon Valley Bank collapse, $3.3B (~8%) of Circle's USDC reserves were trapped at SVB, driving USDC to ~$0.87 and pulling MakerDAO's DAI below $0.90 due to heavy USDC backing inside Maker's Peg Stability Module. ([source](https://www.binance.com/en/square/post/22382541651570))

### `DEFI-333` — congestion_zero_bid_collateral_auctions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER deploy on-chain English collateral liquidation auctions without minimum price floors and congestion-resilient keeper windows
- **WHEN:** When a DeFi lending protocol liquidates underwater vaults via short-duration English auctions on a gas-constrained blockchain
- **WHY:** Severe market crashes trigger simultaneous L1 gas spikes that block oracle updates and price out competing liquidator bots. Without reserve floors, uncontested auctions clear at zero bids, converting temporary price volatility into permanent protocol bad debt that forces emergency governance-token dilution.
- **PROOF:** During MakerDAO's March 12–13, 2020 "Black Thursday" >35% ETH crash, Ethereum gas spikes delayed oracles and crowded out competing keeper bids, letting bots win ~$8.32M in ETH for 0-DAI bids and leaving ~5.67M DAI in bad debt covered by dilutive MKR auctions. ([source](https://medium.com/@whiterabbit_hq/black-thursday-for-makerdao-8-32-million-was-liquidated-for-0-dai-36b83cac56b6))

### `DEFI-094` — security_benchmarking (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT benchmark Ethereum smart-contract analysis tools on mainnet contract datasets without accounting for zero-interaction 'failed honeypots'.
- **WHEN:** When academic researchers or engineers evaluate static analyzers or security tools against scraped Ethereum mainnet contracts.
- **WHY:** Honeypot authors deploy test contracts on mainnet containing intentional compiler/language traps that receive zero real user transactions, skewing false-positive/detection-rate benchmarks if treated as organic contracts.
- **PROOF:** Trail of Bits honeypot research found a large minority of mainnet honeypot contracts had zero interactions and likely served as developer testing environments that can skew academic tool effectiveness metrics. ([source](https://github.com/crytic/not-so-smart-contracts/blob/master/honeypots/README.md))

### `DEFI-091` — llm_vulnerability_detection (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:ml_eval_repro`)
- **DON'T:** DO NOT train or deploy end-to-end LLMs directly on raw smart contract text without CFG/DFG-grounded atomic task decomposition.
- **WHEN:** When detecting reentrancy with LLMs under constrained labeled vulnerability data.
- **WHY:** Without decomposing into external-call identification, state updates, and CFG/DFG data-flow ordering, LLMs underperform traditional static analyzers.
- **PROOF:** Compositional generalization experiments in arXiv:2601.06914v1 reaching 98.2% accuracy and +20% recall on 31 real-world contracts via Slither CFG/DFG decomposition. ([source](http://arxiv.org/abs/2601.06914v1))

### `DEFI-130` — solodit_two_tx_frontrunning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER split a state-sensitive action across two separate transactions without locking or validating against intervening calls.
- **WHEN:** When a user workflow requires submitting two sequential transactions to complete one logical action.
- **WHY:** Separating an action across two transactions exposes a public mempool window between the first and second call where an attacker can intervene and alter contract state before completion.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-FrA-2 (Front-running Attack: two-transaction actions) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-159` — paused_protocol_debt_accrual_trap (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow user debt to continue accruing while simultaneously blocking debt repayment during a protocol pause.
- **WHEN:** Implementing emergency pause mechanisms on lending, borrowing, or debt protocols with active user positions.
- **WHY:** If a protocol blocks debt repayment during a paused state while continuing to accrue debt on existing positions, users cannot manage or close their positions and accumulate unpayable liabilities while paused.
- **PROOF:** Solodit/Cyfrin SOL-CR-1: Emergency pause accounting failure when users cannot repay debt while debt continues accruing. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-167` — external_call_gas_exhaustion (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT perform state-critical post-call logic without reserving sufficient gas for tasks after an external call.
- **WHEN:** When making low-level external calls to arbitrary or external contracts followed by required cleanup or accounting.
- **WHY:** An external call that consumes all forwarded gas can starve post-call operations of gas, causing subsequent protocol actions to halt.
- **PROOF:** Cyfrin Audit Checklist SOL-EC-7: external calls consuming all available gas halt subsequent post-call actions unless gas is reserved. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-171` — paired_function_state_symmetry (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER implement inverse state-transition pairs without symmetrically reversing every field updated on entry.
- **WHEN:** When writing paired functions such as deposit/withdraw, add/delete, or whitelist enrollment and removal.
- **WHY:** Asymmetries such as leaving fields set, skipping counter decrements, or omitting a removal path leave orphaned or inconsistent state across protocol lifecycles.
- **PROOF:** Cyfrin Audit Checklist SOL-Heuristics-16: asymmetric deposit/withdraw or add/delete pairs fail to undo prior state changes and corrupt invariants. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-172` — aave_pause_dependency_freeze (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume Aave protocol interactions always succeed without handling upstream Aave pause states.
- **WHEN:** When integrating lending, vault, or yield strategies that route user operations through Aave pools.
- **WHY:** When Aave is paused, external calls to its pools fail, freezing dependent contract workflows unless pause-resilient fallback behavior exists.
- **PROOF:** Cyfrin Audit Checklist SOL-Integrations-AC-3: pausing Aave blocks protocol interactions with Aave pools and requires explicit pause handling. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-178` — rocketpool_reth_burn_liquidity_dos (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT invoke Rocket Pool rETH burn() unconditionally without checking RocketDepositPool ETH liquidity or handling reverts gracefully.
- **WHEN:** When integrating Rocket Pool rETH redemptions in withdrawal queues, vaults, or liquidation flows on Ethereum.
- **WHY:** When RocketDepositPool holds insufficient ETH for the redemption, rETH burn() reverts unconditionally, causing denial-of-service or stuck user funds in protocols that lack liquidity pre-checks or graceful revert handling.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-LSD-rETH-3 (RocketDepositPool insufficient ether burn() revert) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-219` — zero_dust_tx_dos (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT accept zero-amount or sub-minimum dust transactions in state-mutating protocol entrypoints
- **WHEN:** When a contract stores per-transaction entries, queues, or iterates over user-initiated operations
- **WHY:** Without a minimum transaction amount threshold, attackers can submit zero-value or dust transactions at minimal capital cost to clog processing queues or exhaust protocol resources via dust spamming.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-DOSA-2 ("Is there a minimum transaction amount enforced?"): zero-amount and dust transactions enable resource-clogging DoS spamming when no minimum threshold is enforced. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-220` — dust_frontrunning_revert (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow negligible dust-amount calls from an arbitrary caller to mutate shared preconditions checked by subsequent user transactions
- **WHEN:** When user transactions depend on shared protocol state, balances, or thresholds observable in the public mempool
- **WHY:** An attacker observing a pending legitimate transaction can front-run it with a negligible dust amount that alters the checked state or execution flow, causing the victim's transaction to revert.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-FrA-3 ("Can users maliciously cause others' transactions to revert by preempting with dust?"): preempting legitimate calls with non-material dust amounts breaks state assumptions and triggers reverts. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-222` — dex_spot_price_flashloan (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER compute asset valuations or collateral prices directly from instantaneous DEX liquidity pool spot reserves
- **WHEN:** When a DeFi protocol prices collateral, liquidations, swaps, or shares on-chain using AMM pool data
- **WHY:** Spot prices read directly from DEX liquidity pool reserves can be distorted within a single transaction using flash loans that temporarily drain or skew one side of the pool, enabling undercollateralized borrows or favorable swaps.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-PMA-2 ("Is the price calculated from DEX liquidity pool spot prices?"): flash loans temporarily drain or skew DEX liquidity pools, corrupting instantaneous spot price readings. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-223` — cross_chain_signature_replay (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER verify off-chain user signatures without binding them to a chain-specific domain separator or chain ID
- **WHEN:** When a protocol deploys identical signature-verifying contracts across multiple EVM chains or forks
- **WHY:** A valid ECDSA/EIP-712 signature generated for execution on one chain remains cryptographically valid if replayed on another chain with the same contract address and state, enabling unauthorized execution.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-AM-ReplayAttack-2 ("Is there protection against replaying signatures on different chains?"): signatures lacking chain-specific parameters or domain separators can be replayed across chains. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-224` — storage_array_delete_gaps (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT use Solidity's delete keyword alone to remove an element from a dynamic storage array
- **WHEN:** When removing active entries from an indexed storage array that subsequent logic iterates over or counts by length
- **WHY:** Calling delete arr[i] only resets the slot at index i to its default zero value without shrinking array.length or shifting elements, leaving zeroed gaps that corrupt length-based accounting and iteration.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-AL-4 ("How does the protocol remove an item from an array?"): Solidity delete resets the element without rearranging or shrinking the array, requiring swap-and-pop instead. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-225` — batch_transfer_dust_residual (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT distribute pooled funds across shareholders in a loop using proportional division without assigning residual dust to the final transfer
- **WHEN:** When a contract iterates over a list of recipients to pay out funds proportionally to their shares
- **WHY:** Integer truncation in per-recipient share calculations causes the sum of loop payouts to fall slightly below the total pool balance, leaving unallocated dust funds trapped or breaking exact-balance invariants.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-AL-12 ("Is there a loop to handle batch fund transfer?"): share-based batch payouts accumulate unallocated dust unless the last iteration transfers the remaining residual. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-246` — amm_swap_slippage_oracle (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT execute a protocol-initiated AMM token swap without first computing minAmountOut from a validated, manipulation-resistant rate source.
- **WHEN:** When a smart contract routes funds through an AMM swap on behalf of the protocol or pooled users.
- **WHY:** Executing a swap without a pre-calculated minAmountOut (or deriving it from an unvalidated or manipulable price source) lets MEV searchers sandwich the transaction, extracting value through unfavorable swap execution rates.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-AS-11: protocols integrating AMMs without pre-determining minAmountOut from trustworthy rates suffer unfavorable rates and sandwich attacks. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-247` — same_block_flashloan_defense (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow users to withdraw funds in the same block as a deposit, loan, or state-changing protocol interaction when flashloan vectors apply.
- **WHEN:** When designing DeFi pools, staking vaults, or reward distributors exposed to flash-borrowed capital within a single transaction or block.
- **WHY:** Permitting deposit and withdrawal within the same block lets an attacker deploy zero-capital flashloan liquidity to distort share prices, voting weights, or reward snapshots and exit with profit before the block closes.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-FlashLoan-1: allowing withdrawals in the same block as deposits or loan actions enables flashloan attacks. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-248` — balance_accounting_desync (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on token.balanceOf(address(this)) or address(this).balance as the source of truth for protocol internal accounting.
- **WHEN:** When tracking user deposits, pool reserves, or share exchange rates in contracts that hold ERC20 tokens or native ETH.
- **WHY:** Anyone can send ERC20 tokens via direct transfer (or force-send ETH via selfdestruct or coinbase) bypassing protocol deposit hooks, inflating raw balances and breaking share-price, reserve, or solvency accounting.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-General-3: direct asset transfers outside protocol logic break accounting whenever contracts rely on balanceOf or address.balance. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-249` — pool_dust_boundary_edge_case (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT assume a pool or vault drains cleanly to zero without explicitly handling a 1-wei residual balance state.
- **WHEN:** When pool withdrawals, fee rounding, or share burns can leave a minimal 1-wei residual amount in the contract.
- **WHY:** Leaving 1 wei in a pool without explicit dust-handling logic causes rounding discrepancies, division-by-zero or underflow edge cases on subsequent interactions, or permanently locked residual funds.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-General-7: leaving a 1 wei residual amount in a pool creates accounting discrepancies or locked funds. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-251` — same_tx_self_collateral_manipulation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allow the same token to be both lent (deposited as collateral) and borrowed within a single transaction.
- **WHEN:** When building lending markets that permit atomic multi-action execution or flash-assisted position management.
- **WHY:** Lending and borrowing the identical asset within one transaction lets an attacker combine flash loans or rapid price inflation to artificially loop leverage, manipulate utilization or accounting, and drain protocol liquidity atomically.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-Lending-10: permitting the same token to be lent and borrowed in a single transaction exposes lending protocols to rapid price inflation and flash-loan exploits. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-253` — indexed_storage_pointer_corruption (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER update gas-optimized parallel or indexed storage structures for operators and validators without enforcing cross-structure index invariants.
- **WHEN:** When storing operator, validator, or delegation state across multiple inter-related mappings or arrays that reference each other by index to save gas.
- **WHY:** Update functions that overwrite records containing indexes into another storage location without updating or validating the reciprocal reference silently desynchronize the linked structures, corrupting validator and operator accounting.
- **PROOF:** Cyfrin Solodit checklist SOL-Defi-LSD-6: functions updating gas-optimized inter-related operator/validator storage structures can corrupt state by overwriting records that hold indexes into another storage location. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-255` — amm_spot_price_oracles (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely directly on AMM spot prices as an oracle without tamper-resistance checks.
- **WHEN:** Valuing collateral, minting, or liquidating positions using on-chain AMM pool ratios.
- **WHY:** Spot reserves on an AMM can be skewed within a single transaction via flashloans to misprice assets.
- **PROOF:** Cyfrin audit-checklist SOL-Defi-Oracle-13 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-256` — staking_reward_accounting (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER mutate staking balances or trigger claims without calling updateRewards first.
- **WHEN:** Executing deposits, withdrawals, transfers, or reward claims in staking contracts.
- **WHY:** Omitting the reward update checkpoint computes payouts against stale global or per-user reward indices.
- **PROOF:** Cyfrin audit-checklist SOL-Defi-Staking-3 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-257` — external_call_gas_griefing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT forward unbounded or large data payloads to untrusted external addresses.
- **WHEN:** Making external calls where callers or untrusted contracts control payload or return handling.
- **WHY:** Large calldata or return data processing enables gas-exhaustion griefing that stalls execution.
- **PROOF:** Cyfrin audit-checklist SOL-EC-8 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-258` — low_level_call_existence (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER perform low-level call, delegatecall, or staticcall without verifying target code exists.
- **WHEN:** Invoking dynamic or user-supplied target addresses using Solidity low-level calls.
- **WHY:** EVM low-level calls return success=true when targeting undeployed or self-destructed addresses.
- **PROOF:** Cyfrin audit-checklist SOL-EC-12 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-261` — protocol_self_actor_aliasing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT accept protocol-owned contract addresses as normal user or receiver inputs.
- **WHEN:** Validating caller-supplied recipient, spender, or actor addresses in protocol methods.
- **WHY:** Treating internal protocol contracts as external actors corrupts internal balances and invariants.
- **PROOF:** Cyfrin audit-checklist SOL-Heuristics-9 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-263` — operation_associativity_rounding (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT allow split smaller calls to yield a different state than one aggregate call.
- **WHEN:** Implementing deposits, withdrawals, fees, or swaps that accept arbitrary user-chosen amounts.
- **WHY:** Non-associative rounding or fee truncation lets callers split transactions to extract value or evade fees.
- **PROOF:** Cyfrin audit-checklist SOL-Heuristics-17 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-264` — aave_isolated_debt_ceiling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume Aave isolated-asset borrows will succeed without handling debt-ceiling saturation.
- **WHEN:** Integrating Aave borrowing flows backed by assets configured in isolation mode.
- **WHY:** Hitting an isolated asset's maximum debt ceiling reverts subsequent borrows and locks dependent flows.
- **PROOF:** Cyfrin audit-checklist SOL-Integrations-AC-8 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-272` — rebasing_lst_integration (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT integrate raw rebasing stETH into DeFi accounting logic expecting static balances when wstETH is available.
- **WHEN:** Accepting Lido staked ETH as collateral, vault deposits, or pool reserves in DeFi protocols
- **WHY:** Because stETH is a rebasing token whose token balances mutate externally over time, protocols that cache raw balances or assume non-rebasing ERC20 semantics suffer accounting drift and integration failures that wrapping via non-rebasing wstETH avoids.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-LSD-stETH-1: rebasing stETH accounting complexities vs non-rebasing wstETH ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-278` — erc20_receiver_restrictions (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume an ERC20 token can be transferred to any arbitrary address without receiver-side restrictions.
- **WHEN:** Designing push-based payouts, sweeps, or protocol-controlled transfers for arbitrary ERC20 tokens
- **WHY:** Tokens such as LUSD block or restrict transfers to certain receiver addresses; if protocol flows push tokens directly to restricted recipients or fail to accommodate receiver blacklisting, core transfers and settlements revert.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-FE-12: LUSD and restricted-receiver tokens block transfers to certain addresses ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-279` — erc20_transferfrom_allowance (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT decrement token allowance inside ERC20 transferFrom() when the sender address equals msg.sender.
- **WHEN:** Implementing or auditing ERC20 token contracts where the token owner invokes transferFrom(sender, recipient, amount) with sender == msg.sender.
- **WHY:** Decreasing allowance when the sender is already the caller corrupts allowance and balance accounting during self-initiated transferFrom() calls, causing unexpected failures or desynchronized approval tracking.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-FE-16 (Category: Token > Fungible : ERC20): allowance must not be decreased in transferFrom() when sender equals caller to avoid incorrect balance and allowance tracking. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-281` — cryptopunks_nonstandard_transfer (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume CryptoPunks supports ERC721 transferFrom() or call offerPunkForSaleToAddress() without front-running protection.
- **WHEN:** Integrating legacy CryptoPunks collections into escrow, marketplace, or vault contracts alongside standard ERC721 transfer and approval flows.
- **WHY:** CryptoPunks predates ERC721 and lacks transferFrom(); relying on offerPunkForSaleToAddress() without strict ownership and execution validation exposes a front-running vector where malicious actors can claim punk ownership.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Token-NfE1-8 (Category: Token > Non-fungible : ERC721/1155): CryptoPunks collections do not support transferFrom(), and offerPunkForSaleToAddress() is susceptible to front-running attacks that compromise token ownership. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-317` — cosmos_mempool_ordering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER route emergency Pause or oracle price-update messages through Tendermint's default FIFO mempool.
- **WHEN:** Operating Cosmos DeFi protocols with on-chain price voting or emergency circuit breakers.
- **WHY:** Tendermint's default FIFO mempool lacks fee-based ordering, letting attackers stuff blocks with cheap spam to freeze stale oracle prices or front-run emergency Pause transactions during exploits.
- **PROOF:** Tendermint ADR-067 FIFO mempool behavior on Cosmos oracle and Pause message prioritization ([source](https://github.com/crytic/building-secure-contracts/blob/master/not-so-smart-contracts/cosmos/messages_priority/README.md))

### `DEFI-334` — concentrated_insider_collateral_illiquidity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow single-insider native token collateral positions to exceed available on-chain liquidation depth
- **WHEN:** When a lending market permits a founder or large insider to borrow stablecoins against concentrated holdings of the protocol's own volatile token
- **WHY:** Standard loan-to-value limits assume orderly marginal liquidation; when a single borrower's collateral exceeds spot market depth, forced liquidation drives execution price below debt value before bots can unwind. The lending protocol absorbs bad debt at the exact moment its native token collapses.
- **PROOF:** In June 2024, Curve Finance founder Michael Egorov had $140M of leveraged CRV collateral liquidated across five DeFi protocols during a sharp price drop, overwhelming market liquidity and leaving ~$10M in bad debt concentrated in Curve's Llamalend markets. ([source](https://www.binance.com/en/square/post/9420381378458))

### `DEFI-352` — consensus_operation_pool_validity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER use "not yet slashed" as a proxy for "still slashable" when selecting queued slashing operations for inclusion in a new consensus block.
- **WHEN:** Building block proposals from an operation pool of gossiped proposer slashings across epoch boundaries where exited validators approach `withdrawable_epoch`.
- **WHY:** Once an exited validator crosses `withdrawable_epoch`, it becomes unslashable even though its `slashed` flag remains false; including the stale slashing causes honest block proposals to fail consensus validation.
- **PROOF:** sigp/lighthouse GHSA-22w9-383x-536m ([source](https://github.com/sigp/lighthouse/security/advisories/GHSA-22w9-383x-536m))

### `DEFI-359` — sui_shared_object_concurrency (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on multi-transaction sequential ordering or exclusive custody assumptions for Sui objects exposed via public_share_object.
- **WHEN:** Porting account-based Aptos or EVM protocol logic to Sui's object-centric consensus model using shared objects.
- **WHY:** Shared objects on Sui are globally accessible to concurrent transactions across validators; assuming linear single-caller state progression enables cross-transaction state interleavings, front-running, and invariant violations.
- **PROOF:** Move/Sui security analyses highlight improper public_share_object transitions and shared-object race conditions as structural concurrency hazards distinct from Aptos Block-STM (safeedges.in, hackenproof.com). ([source](https://safeedges.in/services/lang/move-audit))

### `DEFI-360` — move_vm_gas_metering (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow unbounded loops over dynamic fields or uncalibrated native cryptographic calls without explicit Move gas-schedule bounds.
- **WHEN:** Implementing custom Aptos/Sui Move VM natives, gas schedules, or protocol structures backed by dynamic object fields.
- **WHY:** Mismatch between Move interpreter or adapter gas accounting and actual CPU or storage cost allows attackers to trigger validator DoS via cheap loops or bloat state indefinitely until legitimate transactions exceed block gas limits.
- **PROOF:** Hackenproof Move VM and Sui/Aptos architecture reviews document gas-metering discrepancies in VM adapters, loops, cryptographic checks, and dynamic-field growth as validator DoS vectors (hackenproof.com, arxiv.org). ([source](https://hackenproof.com/blog/sui-move-smart-contract-security))

### `DEFI-363` — l2_upgrade_timelock_escape_hatch (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER grant an un-timelocked L1 multisig authority to upgrade rollup bridge or verifier contracts faster than the forced-inclusion window.
- **WHEN:** Configuring Security Council emergency powers and upgradeable proxy governance on Optimistic or ZK L2 rollups.
- **WHY:** Even with a formally verified forced-inclusion hatch and fraud or validity proof system, an un-timelocked multisig can push an instant L1 contract upgrade that invalidates queued exits or drains escrowed L1 collateral before users can escape.
- **PROOF:** L2BEAT Stage framework and Ethereum rollup security assessments require upgrade timelocks exceeding exit windows and bounded Security Council powers to preserve trustless L1 exit guarantees (blockclarityhub.com, ethereum.org). ([source](https://ethereum.org/developers/tools/l2beat/))

### `DEFI-369` — solidity_type_system (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on Solidity >=0.8.0 checked arithmetic to prevent overflow/underflow when explicitly downcasting integer types
- **WHEN:** Converting larger `uint`/`int` values to narrower types (`uint8`, `uint16`, `uint128`) for packed structs, timestamps, or token amounts in Solidity >=0.8.0
- **WHY:** Solidity >=0.8.0 only checks arithmetic operators, not explicit typecasts; downcasting truncates high-order bits silently without reverting, turning `258` into `2` and corrupting packed balances or deadlines.
- **PROOF:** kadenzipfel/smart-contract-vulnerabilities:vulnerabilities/overflow-underflow.md (Typecasting section: uint256 a = 258; uint8 b = uint8(a) silently storing 2) ([source](https://github.com/kadenzipfel/smart-contract-vulnerabilities/blob/master/vulnerabilities/overflow-underflow.md))

### `DEFI-371` — erc20_erc721_standards (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume every ERC-20 token returns a boolean on transfer/transferFrom and permits zero-value or zero-address transfers
- **WHEN:** Integrating arbitrary external ERC-20 tokens into vaults, DEXs, or bridges using standard `IERC20` interface calls without SafeERC20 wrappers
- **WHY:** Non-compliant tokens (like original BNB) omit return data—causing ABI-decoding reverts in Solidity—or revert on `0`-amount and `0x0` transfers, breaking withdrawal/sweep flows and permanently locking funds in the contract.
- **PROOF:** kadenzipfel/smart-contract-vulnerabilities:vulnerabilities/inadherence-to-standards.md (Original BNB ERC20 token lacking bool return and reverting on 0x0 and 0-value transfers) ([source](https://github.com/kadenzipfel/smart-contract-vulnerabilities/blob/master/vulnerabilities/inadherence-to-standards.md))

### `DEFI-350` — smart_contract_fuzzing_harnesses (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER fuzz a multi-contract DeFi protocol in Echidna using only the default single-contract target without enabling allContracts or explicit forwarding wrappers.
- **WHEN:** Setting up stateful property fuzzing across interacting contracts such as a flash-loan pool, a reward distributor, or a separate receiver contract.
- **WHY:** Without allContracts enabled, the fuzzer restricts transaction generation to the single harness contract and never invokes external entrypoints on sibling protocol contracts directly, completely missing cross-contract attack sequences like flash-borrowing from one pool to manipulate another.
- **PROOF:** Exercise-8 (TheRewarderPool and FlashLoanerPool) instructs configuring the allContracts option so Echidna can call external protocol contracts during fuzzing. ([source](https://github.com/crytic/building-secure-contracts/blob/master/program-analysis/echidna/exercises/Exercise-8.md))

### `DEFI-351` — smart_contract_fuzzing_harnesses (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on fuzzing dynamic calldata array parameters (e.g., uint256[] calldata) directly in Echidna to uncover unbounded-loop DoS or large-batch edge cases.
- **WHEN:** Testing smart contract functions that process arbitrary-length arrays, batch payouts, or dynamic queue inputs with property-based fuzzers.
- **WHY:** Echidna caps dynamic array inputs at 32 elements to bound deserialization cost and memory usage, so bugs that only manifest above 32 elements (such as block-gas exhaustion, pagination off-by-ones, or quadratic storage blowup) remain unreachable unless modeled via storage push()/pop() helpers.
- **PROOF:** fuzzing_tips.md documents Echidna's 32-element size limit on uint256[] calldata inputs and recommends storage push()/pop() handlers to build larger arrays. ([source](https://github.com/crytic/building-secure-contracts/blob/master/program-analysis/echidna/fuzzing_tips.md))

### `DEFI-096` — static_analysis_and_auditing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat local intra-contract static warnings without inter-contract slicing and reachability verification as sufficient for complex smart contracts.
- **WHEN:** When scanning complex multi-contract Solidity systems where existing static tools drop below 10% F1.
- **WHY:** Without Inter-contract Program Dependency Graph slicing and symbolic reachability verification, tools miss cross-contract paths and emit excessive unreachable warnings.
- **PROOF:** SliSE evaluation against 8 SOTA tools (arXiv:2403.11254v1), where prior tools peaked at 9.26% F1 vs 78.65% F1 for SliSE. ([source](http://arxiv.org/abs/2403.11254v1))

### `DEFI-097` — static_analysis_and_auditing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship raw alerts from a single rule-based reentrancy scanner directly to developers or CI gates without secondary filtering.
- **WHEN:** When running off-the-shelf reentrancy detectors across diverse production contracts, where baseline average precision is 0.5%.
- **WHY:** Overwhelming false positives degrade triage trust while fixed rules fail to generalize to novel reentrancy patterns.
- **PROOF:** ReEP evaluation of 8 SOTA reentrancy tools (arXiv:2402.09094v2), showing 0.5% raw average precision rising to 73%–83.6% with cross-tool verification. ([source](http://arxiv.org/abs/2402.09094v2))

### `DEFI-098` — static_analysis_and_auditing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume developer adherence to academic security fixes in Reentrancy or Arithmetic extends to Denial of Service, Bad Randomness, or Time Manipulation.
- **WHEN:** When auditing patches for DoS, Bad Randomness, or Time Manipulation in open-source Solidity codebases.
- **WHY:** Lower guideline adherence and literature gaps push developers toward ad-hoc fixes with inconsistent long-term sustainability.
- **PROOF:** Empirical DASP Top 10 GitHub commit study in arXiv:2504.12443v2 identifying 27 undocumented practical fix patterns. ([source](http://arxiv.org/abs/2504.12443v2))

### `DEFI-100` — vulnerability_benchmarks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER evaluate or train modern DeFi security detectors on outdated Solidity v0.4 vulnerability datasets.
- **WHEN:** When benchmarking LLM or static analyzers intended for contemporary DeFi protocols.
- **WHY:** Legacy v0.4 compiler semantics and bug patterns do not reflect modern Solidity architectures or real-world DeFi exploit classes.
- **PROOF:** Bastet dataset analysis (arXiv:2606.03387v1) contrasting v0.4 datasets against 394 modern Code4rena audits (1.49B USD lost in 2024). ([source](http://arxiv.org/abs/2606.03387v1))

### `DEFI-102` — vulnerability_benchmarks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use coarse single-layer labels to categorize real-world DeFi audit vulnerabilities.
- **WHEN:** When modeling DeFi business-logic flaws rather than isolated syntactic bugs.
- **WHY:** Single-layer tags collapse distinct root causes and business-logic semantics, obscuring why complex DeFi protocols actually fail.
- **PROOF:** Bastet two-layer taxonomy (46 Tags, 77 Subtags) over 4,402 Code4rena findings (arXiv:2606.03387v1). ([source](http://arxiv.org/abs/2606.03387v1))

### `DEFI-103` — vulnerability_benchmarks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER select or benchmark smart contract vulnerability scanners using synthesized test suites alone.
- **WHEN:** When comparing Reentrancy (RE) and Unhandled Exceptions (UX) analyzers for production deployment.
- **WHY:** Synthesized benchmarks skew toward artificial idioms that invert tool rankings relative to real-world crowdsourced contracts.
- **PROOF:** SCRUBD benchmark across 6 tools (arXiv:2412.09935v1), where Sailfish led synthesized RE sets while Slither led real-world crowdsourced RE and UX sets. ([source](http://arxiv.org/abs/2412.09935v1))

### `DEFI-135` — solodit_single_step_privilege_transfer (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT implement critical privilege or ownership transfers as a single-step immediate overwrite.
- **WHEN:** When transferring admin, owner, or critical privileged roles to a new address.
- **WHY:** A one-step transfer immediately reassigns privileges without confirmation from the recipient, leaving no safeguard against unintentional misconfiguration or malicious owner changes.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Basics-AC-4 (Access Control: transfer of privileges) ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-245` — emergency_pause_griefing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate user withdraw or debt-repayment entrypoints behind a global protocol pause modifier.
- **WHEN:** When implementing an emergency pause mechanism across a DeFi lending, vault, or staking protocol.
- **WHY:** Blocking withdrawals or loan repayments during a global pause traps user collateral and prevents borrowers from deleveraging, enabling a malicious or compromised operator to force liquidations or permanently freeze exits.
- **PROOF:** Cyfrin Solodit checklist SOL-CR-2: global pause mechanisms that block withdraw or repay functions prevent users from exiting or servicing debt while paused. ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-254` — oracle_configuration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hardcode immutable price feed addresses without an upgrade or fallback mechanism.
- **WHEN:** Integrating external oracle price feeds into immutable smart contracts.
- **WHY:** Deprecated or inaccurate hardcoded feeds cannot be swapped, leaving pricing logic permanently broken.
- **PROOF:** Cyfrin audit-checklist SOL-Defi-Oracle-9 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-266` — chainlink_ccip_extra_args (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hardcode Chainlink CCIP extraArgs parameters directly inside immutable contract logic.
- **WHEN:** Sending cross-chain messages through Chainlink CCIP routers with gas or version configs.
- **WHY:** CCIP protocol upgrades or destination gas changes render rigid hardcoded extraArgs incompatible.
- **PROOF:** Cyfrin audit-checklist SOL-Integrations-Chainlink-CCIP-7 ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-274` — uniswap_v3_fee_tier (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT hard-code a single Uniswap V3 pool fee tier parameter inside protocol swap functions.
- **WHEN:** Routing or executing Uniswap V3 swaps on-chain across arbitrary token pairs
- **WHY:** Uniswap V3 liquidity for a token pair is fragmented across multiple fee tiers; hard-coding a single fee tier forces swaps through potentially illiquid or wrong pools instead of letting callers supply the active fee tier.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Uniswap-10: hard-coded Uniswap V3 fee tier ignores cross-tier liquidity spread ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-275` — chainlink_vrf_confirmations (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT configure a low Chainlink VRF request confirmation count without evaluating the target chain's re-org depth.
- **WHEN:** Requesting verifiable randomness via Chainlink VRF on blockchains susceptible to chain reorganizations
- **WHY:** Choosing a request confirmation number smaller than the chain's realistic re-org depth exposes VRF randomness requests and fulfillments to chain reorganization risks, undermining randomness finality.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-Integrations-Chainlink-VRF-3: insufficient requestConfirmations under chain re-orgs ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-276` — multichain_token_upgradability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a canonical token or dependency shares identical upgradability properties across different EVM chains.
- **WHEN:** Deploying or integrating multi-chain protocols that rely on bridged or canonical tokens like USDT across networks
- **WHY:** The same asset can be immutable on one chain and upgradable on another—for example, USDT is non-upgradable on Ethereum but upgradable on Polygon—meaning an integration's immutability assumptions on L1 fail silently on other chains.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-McCc-7: USDT is upgradable on Polygon but not on Ethereum ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-277` — multichain_opcode_compatibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT deploy contracts to L2s like Arbitrum or Optimism without verifying every EVM opcode and operation is supported.
- **WHEN:** Compiling and deploying Solidity or inline-assembly contracts across heterogeneous EVM chains and L2 rollups
- **WHY:** Target chains such as Arbitrum and Optimism do not uniformly support every EVM opcode or low-level operation available on Ethereum mainnet, causing deployment failures or broken runtime behavior on incompatible chains.
- **PROOF:** Cyfrin Solodit Audit Checklist SOL-McCc-3: EVM opcode incompatibilities on chains like Arbitrum and Optimism ([source](https://github.com/Cyfrin/audit-checklist/blob/main/checklist.json))

### `DEFI-288` — upgradeability_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT choose delegatecall proxy upgradeability when contract migration meets system requirements.
- **WHEN:** Architecting smart contract upgrade paths before writing implementation or storage code.
- **WHY:** Delegatecall proxy patterns introduce persistent upgradeability attack surface and storage risks that clean contract migration architectures avoid.
- **PROOF:** Trail of Bits guidelines.md Upgradeability section favoring contract migration over delegatecall proxies. ([source](https://github.com/crytic/building-secure-contracts/blob/master/development-guidelines/guidelines.md))

### `DEFI-365` — l2_evm_equivalence (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume Solidity >=0.8.20 bytecode executes on every EVM-compatible chain without verifying PUSH0 opcode support
- **WHEN:** Compiling contracts with Solidity >=0.8.20 (Shanghai default) for deployment across multiple L2s or alt-EVM chains
- **WHY:** Solidity >=0.8.20 emits the Shanghai `PUSH0` (`0x5f`) opcode by default, causing deployment or execution to revert as an invalid opcode on EVM-compatible chains that have not yet activated Shanghai.
- **PROOF:** kadenzipfel/smart-contract-vulnerabilities:vulnerabilities/unsupported-opcodes.md (PUSH0 0x5f Shapella compatibility matrix and cast call --create 0x5f test) ([source](https://github.com/kadenzipfel/smart-contract-vulnerabilities/blob/master/vulnerabilities/unsupported-opcodes.md))

## Tier B — Behavioral, Cognitive & Social Mechanics (1)

### `DEFI-372` — inheritance_storage_layout (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER order Solidity multiple-inheritance lists from most-specific to most-general without accounting for right-to-left C3 linearization
- **WHEN:** Inheriting multiple base contracts that override shared hooks, modifiers, or access-control methods via `super`
- **WHY:** Solidity applies reverse C3 linearization from right to left (`is Base, Override` gives `Override` priority); reversing the order silently changes which base implementation wins and can bypass intended overrides.
- **PROOF:** kadenzipfel/smart-contract-vulnerabilities:vulnerabilities/incorrect-inheritance-order.md (Solidity reverse C3 linearization / Diamond Problem right-to-left precedence) ([source](https://github.com/kadenzipfel/smart-contract-vulnerabilities/blob/master/vulnerabilities/incorrect-inheritance-order.md))
