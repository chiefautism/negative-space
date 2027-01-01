# Programming & Distributed Systems (`252` walls · `123` code-provable [48.8%] · `129` informal-only · `45` Diamond S3)

> Outage postmortems, K8s, Postgres Don't-Do-This, FHE & concurrency  
> Pillar: [Computing, Math & Security](README.md) · [Epistemic Audit](../../EPISTEMIC_AUDIT.md) · [Root](../../README.md)

## Tier S — Hard Laws, Proofs, Filings, Recalls, Exploits & Precedents (124)

### `PROG-022` — distributed-transactions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT issue reads at max_u64 that ignore uncommitted locks immediately after an async commit transaction while expecting linearizable read-your-writes.
- **WHEN:** In a distributed transactional KV store (e.g., TiKV) using async commit, when a read in the same session uses a max u64 timestamp right after an async-committed write.
- **WHY:** Async commit returns to the client before its locks are fully committed. Because a read at max u64 ignores pending locks, it bypasses the uncommitted lock from the preceding async commit and reads stale pre-commit data instead of the just-written value.
- **PROOF:** TiKV issue #8589 demonstrates that reading with max u64 immediately after an async commit transaction in the same session can fail to observe the latest changes because the previous transaction's lock is not yet committed and max u64 reads ignore locks. ([source](https://github.com/tikv/tikv/issues/8589))

### `PROG-023` — distributed-transactions (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assign an async commit transaction's commit timestamp solely from the target region leader's local max_read_ts without enforcing global causal or real-time ordering across regions.
- **WHEN:** In a multi-region distributed transactional KV store using async commit where causally ordered writes target keys in separate regions whose leaders hold divergent max_read_ts values.
- **WHY:** If an earlier transaction commits k1=1@100 while the k2 region leader's max_read_ts is 50, a later async commit on k2 can receive commit_ts=51 (< 100). A subsequent snapshot read at start_ts=80 (between 51 and 100) then sees k2=1 alongside k1=0, inverting real-time commit order and breaking external consistency.
- **PROOF:** TiKV issue #8589 gives an explicit counterexample: committing k1=1@100 first, then prewriting and async-committing k2=1@51 against a k2 region leader with max_read_ts=50, causes a subsequent transaction with start_ts=80 to read k1=0 and k2=1, violating external consistency. ([source](https://github.com/tikv/tikv/issues/8589))

### `PROG-026` — distributed_consensus (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do NOT design an anonymous distributed consensus protocol around implementing the anonymous failure detector class A_Omega, even in fully synchronous networks.
- **WHEN:** Crash-prone anonymous distributed systems (the extreme homonymous case where all processes share the same or no distinct identifier) with no initial membership knowledge.
- **WHY:** Because processes lack distinguishable identities, the anonymous leader detector A_Omega is provably unimplementable even with synchronous timing bounds, whereas homonymous failure detector H_Omega avoids this impossibility under partial synchrony.
- **PROOF:** "Failure Detectors in Homonymous Distributed Systems (with an Application to Consensus)" (arXiv:1110.1842v3) proves that while the homonymous failure detector H_Omega can be implemented under partial synchrony, the analogous anonymous class A_Omega cannot be implemented even in synchronous systems. ([source](http://arxiv.org/abs/1110.1842v3))

### `PROG-027` — distributed_consensus (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do NOT deploy H_Omega-only consensus (without H_Sigma) in homonymous or anonymous asynchronous distributed systems lacking initial membership knowledge unless a strict majority of processes are guaranteed not to crash.
- **WHEN:** Crash-tolerant consensus in homonymous, anonymous, or unique-ID asynchronous systems with no initial knowledge of system membership when omitting H_Sigma and relying solely on H_Omega.
- **WHY:** Dropping the quorum-style failure detector H_Sigma removes the survival/intersection guarantee provided by <H_Omega, H_Sigma>, causing consensus safety or liveness to break if a majority of processes are not correct.
- **PROOF:** "Failure Detectors in Homonymous Distributed Systems (with an Application to Consensus)" (arXiv:1110.1842v3) presents consensus algorithms without membership knowledge showing that <H_Omega, H_Sigma> solves general consensus, whereas the H_Omega-only algorithm (and its partial-synchrony anonymous corollary) requires a majority of correct processes. ([source](http://arxiv.org/abs/1110.1842v3))

### `PROG-034` — fault_tolerant_consensus (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do NOT deploy rational uniform consensus under general omission failures with n <= 2t + 1 total agents for t potentially faulty agents.
- **WHEN:** Distributed uniform consensus among n rational agents that prefer consensus, where up to t agents may commit general omission failures (crash, send omission, or receive omission).
- **WHY:** Send and receive omissions obscure which endpoint failed and require combining link-endpoint failures with message-chain validation; the Nash equilibrium guaranteeing rational agents gain nothing by deviating breaks down unless n > 2t + 1.
- **PROOF:** "Rational Uniform Consensus with General Omission Failures" (arXiv:2208.07740v1) establishes that its rational uniform consensus protocol with link-state conversion and message-chain validation forms a Nash equilibrium when n > 2t + 1. ([source](http://arxiv.org/abs/2208.07740v1))

### `PROG-066` — postgresql_data_types (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT store currency values in PostgreSQL's money column type without an explicit currency column, nor alter lc_monetary on databases containing money columns.
- **WHEN:** When storing monetary amounts across multiple currencies or in PostgreSQL clusters where the lc_monetary locale setting may change across sessions, migrations, or servers.
- **WHY:** The money type stores no currency identifier alongside the numeric value and assumes every money column matches the database's current lc_monetary locale setting, so changing lc_monetary silently reinterprets stored amounts under a different currency symbol and formatting scale.
- **PROOF:** PostgreSQL wiki "Don't Do This" shows that inserting '$10.00' into a money column while lc_monetary is 'en_US.UTF-8' retrieves as '10,00 Lei' or '¥1,000' if lc_monetary is subsequently changed. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-074` — postgresql_query_planning (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT use char(n) columns in tables queried by drivers that bind string parameters explicitly as text or varchar
- **WHEN:** When an indexed char(n) column is compared against a parameterized query whose database driver explicitly types the bound parameter as text or varchar
- **WHY:** The type discrepancy between char(n) and the explicitly typed text or varchar parameter can prevent PostgreSQL from using an index on the char(n) column, causing hidden production slowdowns that do not appear when running ad-hoc manual queries.
- **PROOF:** PostgreSQL Don't Do This wiki warns that comparing a char(n) field against a parameter typed by a driver as text or varchar can unexpectedly prevent index usage and does not show up in manual queries. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-081` — postgresql_sql (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT use `NOT IN (SELECT ...)` for row exclusion on PostgreSQL tables that can grow beyond small test sizes.
- **WHEN:** Writing exclusion queries between tables whose subquery output size can exceed PostgreSQL's small hashed-Subplan threshold.
- **WHY:** Because of `NOT IN`'s `NULL` semantics, the PostgreSQL query planner cannot rewrite `NOT IN (SELECT ...)` into an anti-join and must execute either a hashed Subplan (permitted only for small result sets) or a plain Subplan with O(N^2) complexity.
- **PROOF:** Small-scale tests using `NOT IN (SELECT ...)` pass quickly via a hashed Subplan, but production queries degrade to an O(N^2) plain Subplan and slow down by 5 or more orders of magnitude once the size threshold is crossed; `NOT EXISTS (SELECT ...)` enables proper anti-join planning. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-157` — bash_arithmetic_command_injection (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pass unsanitized external input into (( ... )), let, array indices, [[ -gt ]], or unquoted [ $var -gt ... ] comparisons
- **WHEN:** Whenever comparing or computing integers derived from untrusted or external input in Bash or POSIX shells
- **WHY:** Shell arithmetic contexts (( )), let, array subscripts, and [[ -gt ]] evaluate variable contents as full arithmetic expressions rather than decimal literals, enabling arbitrary command execution via array subscript command substitution such as a[$(reboot)]; unquoted [ $foo -gt 7 ] is similarly exploitable via option/expression payloads like '-v a[$(reboot)] -o 8'.
- **PROOF:** Wooledge BashPitfalls ("[[ $foo > 7 ]]"): payload a[$(reboot)] inside arithmetic evaluation or '-v a[$(reboot)] -o 8' in unquoted [ $foo -gt 7 ] executes reboot ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-313` — wal_checksum_verification (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER trust an undo log or recovery file on disk based solely on header length or format without verifying an embedded checksum.
- **WHEN:** Recovering from an undo log on ext3 or ext4 mounted with data=writeback (or any mode that decouples metadata size updates from data blocks).
- **WHY:** In data=writeback mode, the filesystem can commit the increased file-size metadata to the journal before writing the log's data blocks; after a crash, recovery reads uninitialized disk garbage ('2,3,WAT') as valid undo instructions and corrupts the original file.
- **PROOF:** Dan Luu ('Files are hard' and Deconstruct 2019 talk) showing data=writeback leaving d/log as '2,3,WAT' and d/orig as 'a boo' unless a checksum guards the log payload. ([source](https://danluu.com/deconstruct-files/))

### `PROG-318` — cross_filesystem_reordering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume directory operations cannot be reordered with other filesystem operations just because your code works on ext3 or ext4.
- **WHEN:** Shipping software that relies on ordering between file writes, creates, renames, and unlinks across Linux filesystems such as btrfs, ext2, or byte-level NVRAM.
- **WHY:** Unlike ext3 and ext4, btrfs and ext2 permit directory operations to be reordered relative to other operations; applications coded against ext3/ext4's stricter ordering routinely corrupt data when deployed on btrfs.
- **PROOF:** Dan Luu ('Files are hard' and Deconstruct 2019 talk) citing Pillai et al. (OSDI '14) trace matrix showing btrfs and ext2 directory-op reordering causing widespread app corruption. ([source](https://danluu.com/file-consistency/))

### `PROG-323` — filesystem_disk_fault_handling (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume the filesystem safely detects or propagates disk I/O errors; ext3 ignores most write errors and remounts read-only on transient read errors.
- **WHEN:** Running stateful applications on ext3, NTFS, or reiserfs under real hardware where transient read faults or disk write failures occur.
- **WHY:** Prabhakaran et al. (SOSP '05) fault injection showed ext3 ignored write failures in most paths (causing silent data corruption), remounted read-only on transient read errors, and skipped consistency checks; even error-focused reiserfs leaked space and committed corrupt journal transactions on specific faults.
- **PROOF:** Dan Luu ('Files are hard') citing Prabhakaran et al. (SOSP '05) disk-fault injection across ext3, reiserfs, and NTFS (including ext3 comments like 'I really hope a write error doesn't happen here'). ([source](https://danluu.com/file-consistency/))

### `PROG-367` — ip_address_parsing_and_ssrf_filtering (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER validate, parse, or blocklist IPv4/IPv6 addresses using naive dot-splitting or strict dotted-quad decimal string matching.
- **WHEN:** Building URL validators, SSRF protections, IP allowlists/blocklists, or network parsers accepting user-supplied host strings.
- **WHY:** IPv4 addresses allow omitted octets, single integer decimal forms, and octal notations alongside varied IPv6 encodings, enabling non-canonical IP representations to evade naive regex or string-based security filters.
- **PROOF:** Kevin Deldycke's awesome-falsehood Networks section citing Mattias Geniar ("There's more than one way to write an IP address", ma.ttias.be) on omitted parts, decimal/octal notations, and IPv6. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-429` — randomized_data_structures (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER compute a Bloom filter's false-positive rate as (1 - e^(-kn/m))^k by assuming the k queried bit positions are independent.
- **WHEN:** When deriving exact false-positive probabilities for Bloom filters or multi-probe bitmaps of size m after inserting n items.
- **WHY:** Conditioned on inserting n elements into m bits, the total number of set bits induces a subtle positive correlation across the k probed positions, causing the independent-Bernoulli product formula to strictly underestimate the true false-positive rate.
- **PROOF:** Bose et al. (Information Processing Letters, 2008) exposed the independence fallacy in Bloom's formula, and Christensen, Roginsky, and Jimeno (IPL, 2010) corrected Bose et al.'s residual conditioning flaw to prove the exact FPR is strictly higher. ([source](https://www.nist.gov/publications/new-analysis-false-positive-rate-bloom-filter))

### `PROG-430` — randomized_data_structures (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume 2-wise, 3-wise, or 4-wise independent hash families suffice for O(1) expected time in linear probing.
- **WHEN:** When replacing full randomness with k-wise independent hash functions in open-addressed linear probing hash tables.
- **WHY:** Linear probing creates contiguous clusters whose expected-time concentration requires fifth-moment bounds; with only 4-wise independence, correlated collision bursts inflate expected search and insertion times from O(1) to logarithmic.
- **PROOF:** Mihai Pătraşcu and Mikkel Thorup (ICALP 2010, arXiv:1302.5127), "On the k-Independence Required by Linear Probing and Minwise Independence", proved 2-, 3-, and 4-wise independence fail with Omega(log n) expected time, matching 5-wise sufficiency. ([source](https://arxiv.org/abs/1302.5127))

### `PROG-042` — homomorphic-encryption (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:crypto_poc_script`)
- **DON'T:** DO NOT pre-generate a TFHE-rs radix WoPBS lookup table with WopbsKey::generate_lut_radix(&ct, ...) and reuse it after operations like server_key.smart_mul that alter the ciphertext's degree or carry state.
- **WHEN:** When evaluating radix lookup tables using tfhe::integer::wopbs::WopbsKey (e.g., PARAM_MESSAGE_2_CARRY_2_KS_PBS with WOPBS_PARAM_MESSAGE_2_CARRY_2_KS_PBS) on ciphertexts whose degree varies across homomorphic operations prior to wopbs().
- **WHY:** WopbsKey::generate_lut_radix is not carry-invariant and depends on the passed ciphertext's degree/carry state; once smart_mul changes ct's degree, applying the pre-generated LUT via wopbs(&ct, &lut) after keyswitch_to_wopbs_params mismatches the ciphertext's degree and produces an incorrect decrypted value.
- **PROOF:** tfhe-rs issue #1016: generating lut_1 via wopbs_key.generate_lut_radix(&ct, ...) on ct=encrypt(2), running ct = server_key.smart_mul(&mut ct, &mut ct_2) (2*4=8), keyswitching to WoPBS params, and running wopbs(&ct, &lut_1) does not yield the expected LUT output for 8. ([source](https://github.com/zama-ai/tfhe-rs/issues/1016))

### `PROG-067` — postgresql_datetime (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT store now() into a reduced-precision timestamp or time column assuming PostgreSQL truncates sub-second fractional digits
- **WHEN:** When inserting or defaulting high-precision timestamps such as now() into a PostgreSQL column that drops fractional seconds
- **WHY:** PostgreSQL rounds off the fractional part instead of truncating it, so timestamps with fractional seconds >= 0.5 are rounded up and stored up to half a second in the future.
- **PROOF:** PostgreSQL Don't Do This wiki explains that storing now() into a column with reduced fractional precision rounds the fractional part and can store a value half a second in the future. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-089` — postgresql_text_types (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on char(n) comparison ordering in whitespace-sensitive collations or mix char(n) with LIKE, regular expressions, varchar, or text
- **WHEN:** When comparing char(n) values under collations where whitespace is significant (such as collate "C"), converting char(n) to other string types, or matching with LIKE/regex
- **WHY:** char(n) physically pads values with spaces to width n but ignores trailing spaces during character-to-character comparison while stripping trailing spaces upon conversion to other string types, whereas varchar, text, LIKE, and regular expressions treat trailing spaces as semantically significant.
- **PROOF:** PostgreSQL Don't Do This wiki shows SELECT 'a '::CHAR(2) collate "C" < E'a\n'::CHAR(2) evaluates to true even though space sorts after newline in C locale, and warns trailing spaces are stripped when converting character to text/varchar while remaining significant in LIKE and regex. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-091` — postgresql_timezones (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT pass a bare fixed numeric offset string (instead of an ISO zone name, abbreviation, or INTERVAL) to AT TIME ZONE
- **WHEN:** When applying AT TIME ZONE with a fixed numeric offset rather than an ISO time zone name/abbreviation or an INTERVAL value
- **WHY:** PostgreSQL does not accept fixed offsets in place of ISO zone names and interprets them as custom POSIX time zone specifications, where positive values shift west and negative values shift east—inverting ISO sign conventions.
- **PROOF:** PostgreSQL Don't Do This wiki states that fixed offset strings invoke POSIX sign rules where positive shifts west, whereas AT TIME ZONE INTERVAL '04:00' follows ISO offset convention. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-094` — regex-engines (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT use an end-anchored unbounded repetition (`\s+$`) in a backtracking regex engine to check trailing-whitespace runs when a substring check or an explicit optional non-matching absorber (`\s+\S?`) can be used instead.
- **WHEN:** Using a backtracking regex engine where switching to a DFA engine or non-regex parser is unavailable and the pattern checks whether a greedy character-class run reaches end-of-string.
- **WHY:** An end anchor forces a failing mismatch that triggers repeated backtracking across the consumed run and subsequent start positions, whereas appending an optional complementary character (`[^\s]?`) lets the match succeed on the first pass and lets the caller check in O(1) whether that optional capture is empty.
- **PROOF:** Empirical benchmark in HN thread #12131909 (`junke`): `(:greedy-repetition 1 nil :whitespace-char-class)` + `$` exhibited rapidly growing non-match time on 40,000 spaces ending in `+`, whereas replacing `$` with `(:greedy-repetition 0 1 :non-whitespace-char-class)` terminated immediately on both 40,000-char matching and non-matching strings. ([source](https://news.ycombinator.com/item?id=12131909))

### `PROG-186` — bash_arithmetic_code_injection (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pass unvalidated variables or quoted expansions like "$x" inside Bash arithmetic expressions or array subscripts
- **WHEN:** When evaluating $(( ... )) or array indices with data from user input, stdin, or external variables
- **WHY:** Bash arithmetic expansion runs an initial expansion pass and passes the resulting text (e.g., array[$(date >&2)]) to the symbol-table name resolver, which executes command substitutions inside array brackets recursively even when quoted or when the array does not exist.
- **PROOF:** x='$(date >&2)'; y=$((array["$x"])) and echo 'a[$(echo injection >&2)]' | bash -c 'read num; echo $((num+1))' execute injected commands (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-195` — bash_fd_close_vs_devnull (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER close stdin, stdout, or stderr with <&-, >&-, or 2>&- as a shorthand for /dev/null
- **WHEN:** When silencing standard streams of any program or subprocess in shell scripts
- **WHY:** Programs rely on the POSIX guarantee that FDs 0, 1, and 2 are open and writable; closing FD 2 causes write() to fail instead of succeeding harmlessly as /dev/null does, triggering unpredictable aborts, silent corruption, or FD-reuse hazards.
- **PROOF:** myprogram 2>&- causes write-to-stderr failures and unpredictable exit/error behavior vs myprogram 2>/dev/null (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-204` — python_chained_comparison_semantics (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER chain heterogeneous comparison, identity, or membership operators (such as 'a == b in c' or 'a is b == c') expecting binary left-to-right evaluation.
- **WHEN:** Combining '==', '!=', '<', '>', 'is', or 'in' in a single Python expression without explicit parentheses.
- **WHY:** Per Python's comparison grammar, 'a op1 b op2 c' desugars to '(a op1 b) and (b op2 c)' with each operand evaluated at most once rather than passing a boolean result forward; consequently 'False == False in [False]' becomes '(False == False) and (False in [False])' (True) instead of '(False == False) in [False]' or 'False == (False in [False])' (both False).
- **PROOF:** wtfpython example "Be careful with chained operations" and Python 3 Reference Manual (expressions.html#comparisons): False == False in [False] evaluates to True while both parenthesized groupings evaluate to False. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-208` — python_ordereddict_intransitive_equality (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER mix OrderedDict and regular dict instances in equality chains or custom hashable sets assuming transitive equality or order-independent set sizes.
- **WHEN:** Comparing OrderedDict objects against both regular dicts and differently ordered OrderedDicts, or inserting mixed dict/OrderedDict subclasses with colliding hashes into a set.
- **WHY:** OrderedDict.__eq__ performs order-sensitive comparison against another OrderedDict but order-insensitive comparison against other Mapping objects like dict; this breaks equality transitivity (d == od1 and d == od2 are True while od1 == od2 is False) and makes set deduplication size depend on insertion order ({d, od1, od2} has length 1 while {od1, od2, d} has length 2).
- **PROOF:** wtfpython example "Disorder within order" and Python collections.OrderedDict docs: len({dictionary, ordered_dict, another_ordered_dict}) == 1 while len({ordered_dict, another_ordered_dict, dictionary}) == 2. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-210` — python_generator_evaluation_time_split (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rebind variables referenced in a generator expression's inner 'for' or 'if' clauses—or mutate the outermost iterable in-place—expecting declaration-time snapshot semantics.
- **WHEN:** Declaring a Python generator expression whose outer iterable, inner nested 'for' iterables, or 'if' filter conditions reference variables that are rebound or mutated before consumption.
- **WHY:** Per PEP-289, only the outermost 'for' iterable expression is evaluated eagerly at generator declaration time, while inner 'for' iterables and 'if' predicates are deferred until iteration runtime; rebinding the outer variable leaves the generator pointing to the old list, whereas slice-mutating it ('arr[:] = ...') or rebinding inner/filter variables silently alters yielded results.
- **PROOF:** wtfpython example "Evaluation time discrepancy" and PEP-289: in (i + j for i in array_3 for j in array_4), rebinding both arrays changes only array_4 at runtime, yielding [401, 501, 601, ...]. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-213` — python_abc_issubclass_intransitivity (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume Python's issubclass() relation is transitive when testing against Abstract Base Classes or metaclasses with custom __subclasscheck__ hooks.
- **WHEN:** Checking inheritance or interface conformance with issubclass() involving ABCs such as collections.abc.Hashable across built-in or user-defined types.
- **WHY:** Any metaclass can override __subclasscheck__; collections.abc.Hashable checks for a non-Falsey '__hash__' method on the class or its MRO rather than strict inheritance, so issubclass(list, object) is True and issubclass(object, Hashable) is True, yet issubclass(list, Hashable) is False because list sets __hash__ = None.
- **PROOF:** wtfpython example "Subclass relationships": issubclass(list, object) == True and issubclass(object, Hashable) == True, while issubclass(list, Hashable) == False. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-222` — python_nan_container_identity_equality (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT rely on Python container equality (`==`) to compare collections that may hold IEEE 754 `float('nan')` values.
- **WHEN:** Comparing Python lists or containers containing `NaN` floats where the same `NaN` object may be aliased versus freshly constructed.
- **WHY:** Python's container equality optimization assumes reflexivity (`x == x`) and short-circuits to `True` when two slots share object identity (`x is y`) before calling `__eq__`. Because IEEE 754 defines `NaN != NaN`, `[x] == [x]` evaluates to `True` for a single `NaN` instance even though `x == x` is `False`, while `[x] == [y]` for two distinct `NaN` objects evaluates to `False`.
- **PROOF:** wtfpython 'Nan-reflexivity': for `x = float('nan')` and `y = float('nan')`, `x == x` is `False` and `[x] == [y]` is `False`, yet `[x] == [x]` returns `True`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-249` — js_browser_document_all_falsy_object (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on typeof x === 'undefined' or x == null in browser JavaScript to prove a value is absent or not an object when document.all may be inspected.
- **WHEN:** In browser DOM JavaScript type-guards, polyfills, or feature checks that may receive legacy host objects such as document.all (not applicable in Node.js).
- **WHY:** By a WHATWG HTML specification willful violation of ECMA-262 for legacy IE compatibility, document.all remains an object (document.all instanceof Object is true), yet typeof document.all returns 'undefined', document.all == null is true, and strict === undefined or === null are both false.
- **PROOF:** wtfjs 'document.all is an object, but it is undefined' citing WHATWG HTML spec 'Obsolete features - document.all' and YDKJS Chapter 4 'Falsy objects'. ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-353` — historical_timezone_offset_arithmetic (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER subtract epoch millisecond timestamps across distant historical dates assuming modern or constant local timezone offsets.
- **WHEN:** When parsing historical dates (such as early 20th-century timestamps) into local timezones and subtracting their epoch milliseconds.
- **WHY:** Historical tzdb transitions include mid-year political standardizations and non-hour-aligned local mean time adjustments, causing two consecutive local timestamps in 1927 to differ by unexpected seconds or minutes instead of the apparent wall-clock delta.
- **PROOF:** StackOverflow postmortem (ID 6841333, 'Why is subtracting these two times (in 1927) giving a strange result?') and the IANA Time Zone Database historical offset records. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-441` — platform_tos_architecture (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER request user Instagram passwords or scrape live social endpoints to power third-party follower analytics tools.
- **WHEN:** When designing consumer analytics utilities on top of locked-down social media platforms
- **WHY:** Credential-sharing and unauthorized scraping directly violate platform Terms of Service, triggering automated shadowbans and permanent user account suspensions that destroy product trust and viability.
- **PROOF:** Ben Leavitt (FollowBuddy) built a $17K/month app across 80,000+ users by parsing Instagram's official data-download JSON archive with zero password access, avoiding the account locks, shadowbans, and permanent bans caused by competing unfollower trackers that violate Instagram TOS. ([source](https://www.youtube.com/watch?v=4KfFB-dh71Y))

### `PROG-107` — sqlserver/parallel-deadlocks (`DIAMOND-S3` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat SQL Server "deadlocked on lock | communication buffer resources" as a standard two-transaction table lock or simple low-memory failure without inspecting the parallel query execution plan.
- **WHEN:** Diagnosing a SQL Server deadlock mentioning "communication buffer resources" where the XML deadlock graph (from system_health) shows e_waitPipeGetRow consumer waiters and multiple processes at the same execution stack point.
- **WHY:** The failure is an intra-query parallel deadlock across parallel exchange pipe buffers within a single query's execution plan rather than contention between separate application queries, so tuning external transaction locking or assuming pure RAM exhaustion misses the root cause.
- **PROOF:** "Transaction (Process ID 53) was deadlocked on lock | communication buffer resources with another process ... This lock type is commonly seen with deadlock queries that SQL Server has executed as parallel, sometimes referred to as \"intra-query parallel deadlocks\". ... you will notice different process IDs showing the same bit of code within the execution stack. ... <waiter event=\"e_waitPipeGetRow\" type=\"consumer\"" ([source](https://dba.stackexchange.com/a/72170))

### `PROG-029` — distributed_consensus (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do NOT attempt to implement deterministic crash-tolerant consensus in a purely asynchronous distributed system without augmenting it with an asynchronous failure detector at least as strong as Omega.
- **WHEN:** Designing crash-tolerant consensus protocols over an asynchronous distributed system where processes may crash.
- **WHY:** By the FLP impossibility result, purely asynchronous systems cannot guarantee crash-tolerant consensus; circumventing FLP requires external (potentially unreliable) crash information equivalent to at least the weakest asynchronous failure detector Omega.
- **PROOF:** In "Consensus using Asynchronous Failure Detectors" (arXiv:1502.02538v2), formal I/O automata modeling of the FLP impossibility and CHT results establishes the exact execution mechanism by which asynchronous failure detectors circumvent FLP and proves Omega is a weakest asynchronous failure detector for solving crash-tolerant consensus. ([source](http://arxiv.org/abs/1502.02538v2))

### `PROG-030` — distributed_databases (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do NOT allow mutually interfering concurrent updates on a partitioned, eventually consistent graph database while assuming fault-free hardware and bug-free software prevent silent structural corruption.
- **WHEN:** Operating a partitioned, distributed, eventually consistent graph database where loosely cooperating servers accept concurrent updates that can interfere with one another.
- **WHY:** Even with zero hardware faults and zero implementation bugs, asynchronous reconciliation of concurrent interfering updates across graph partitions violates structural invariants and causes corruption to accumulate and propagate extensively across the graph within normal production lifetimes.
- **PROOF:** "Modeling Corruption in Eventually-Consistent Graph Databases" (arXiv:1904.04702v1) models contemporary distributed graph DBMS designs across two common graph topologies and shows that whenever updates can interfere, corruption occurs and spreads significantly through the graph within a production database lifetime despite completely fault-free hardware and bug-free software. ([source](http://arxiv.org/abs/1904.04702v1))

### `PROG-035` — fault_tolerant_consensus (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** Do NOT rely on single-node crash-detection assumptions when faulty consensus agents can commit send or receive omission failures.
- **WHEN:** Consensus protocols in distributed systems where faulty agents may omit sending or receiving required messages without halting cleanly.
- **WHY:** An omitted message leaves it ambiguous whether the sender failed to transmit or the receiver failed to accept, preventing single-node fault attribution unless failures at both ends of each link are combined into a link-state model and messages are verified via message chains.
- **PROOF:** "Rational Uniform Consensus with General Omission Failures" (arXiv:2208.07740v1) demonstrates that send/receive omissions defeat single-node crash detection and must be converted into a two-endpoint link-state model paired with a message-chain validation mechanism to detect faulty behavior. ([source](http://arxiv.org/abs/2208.07740v1))

### `PROG-053` — paid-acquisition-checkout (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT create the user record, charge a credit card via a third-party processor, and return confirmation inside one combined SPA checkout transaction.
- **WHEN:** When building a Single-Page Application (SPA) paid-signup or checkout funnel backed by an external third-party payment gateway.
- **WHY:** If your internal database transaction fails or rolls back after the external gateway already captured the card charge, the customer's money is debited while your database retains zero record of the user or order—creating orphaned paying customers with no account and no automated recovery path.
- **PROOF:** In HN #33681263, a Starlink buyer's SPA signup captured payment to Starlink Internet Services Limited with no account or confirmation for weeks; [coding123] diagnoses the combined DB+CC rollback trap and specifies committing the user record in a separate transaction before displaying card collection. ([source](https://news.ycombinator.com/item?id=33681263))

### `PROG-058` — postgresql/indexing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT index opposing-direction multi-column range queries (col1 <= X AND col2 >= Y) with uniform ascending B-tree sort order on both range columns.
- **WHEN:** Querying an interval table with an equality predicate followed by two range bounds of opposite direction (e.g., id_phi = 0 AND start_date_time <= t1 AND end_date_time >= t2) over millions of rows.
- **WHY:** While single-column B-trees can scan backwards nearly as fast as forwards, an all-ascending index on (eq_col, start_ts, end_ts) forces PostgreSQL to scan every row matching the first two columns and post-filter the third; inverting the third column (end_date_time DESC) orders qualifying rows first so range traversal stops immediately at the first non-qualifying boundary.
- **PROOF:** "CREATE INDEX idx_time_limits_ts_inverse ON time_limits (id_phi, start_date_time, end_date_time DESC ); ... These are queried with range conditions of inverted sort order ( <= , >= ). ... The way you had the index, it has to read all rows matching on the first two columns and then filter on the third." ([source](https://dba.stackexchange.com/a/39599))

### `PROG-060` — postgresql/indexing (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume a composite B-tree index on (b, a) serves queries on (a) like (a, b) does, or that adding b to (a) preserves PostgreSQL 13+ index deduplication savings.
- **WHEN:** Choosing column order in a PostgreSQL composite B-tree index or consolidating (a) into (a, b) on PostgreSQL 13+.
- **WHY:** B-tree leading-column usability is asymmetric so (b, a) cannot optimize standalone (a) predicates, and appending b reduces key duplication (even when a is unique under MVCC multi-version entries), shrinking PostgreSQL 13+ index deduplication compression.
- **PROOF:** "The same is not true for (b,a) vs. (a) ." and "Since Postgres 13 , index deduplication changes the picture gradually. Repeated index values can be compressed. An index on (a,b) is often less duplicative, so it gains less from deduplication. ... (There can still be duplicative entries due to the MVCC model, only one visible to any transaction at the same time, so adding b can still have a minor effect.)" ([source](https://dba.stackexchange.com/a/27493))

### `PROG-063` — postgresql_character_encodings (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT create PostgreSQL databases with the SQL_ASCII encoding for general text storage or when encoding conversions are needed.
- **WHEN:** When storing text from clients or expecting PostgreSQL encoding conversion functions to transcode characters between encodings.
- **WHY:** SQL_ASCII performs no character conversions in PostgreSQL encoding conversion functions; original raw bytes are simply treated as being in the target encoding subject only to validity checks without regard for byte meaning, causing a database to silently accumulate a mixture of different encodings with no reliable way to recover the original characters.
- **PROOF:** PostgreSQL 'Don't Do This' wiki documents that SQL_ASCII means 'no conversions' for all encoding conversion functions, resulting in an unrecoverable mixture of encodings unless extreme external care is taken. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-065` — postgresql_data_types (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER use PostgreSQL's money data type for financial amounts that require sub-cent precision or exact rounding semantics.
- **WHEN:** When designing PostgreSQL database schemas for monetary values, pricing, interest, or currency calculations where fractional cents occur or predictable decimal rounding is required.
- **WHY:** PostgreSQL implements money as a fixed-point machine integer that cannot represent fractions of a cent (or equivalent currency subunits) and applies built-in rounding behavior that diverges from standard financial rounding rules, silently truncating or misrounding amounts; numeric should be used instead.
- **PROOF:** PostgreSQL wiki "Don't Do This" documents that the money type is implemented as a machine int lacking sub-cent precision and producing undesirable rounding behavior, recommending numeric instead. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-070` — postgresql_partitioning (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER use PostgreSQL table inheritance (INHERITS) to implement table partitioning.
- **WHEN:** When partitioning a large table across child tables in PostgreSQL (outside niche temporal_tables row-versioning shortcuts, which still carry parent-table caveats).
- **WHY:** Inheritance-based partitioning requires bespoke code to route tuples and manage child tables, whereas PostgreSQL's native declarative partitioning handles tuple routing directly in the engine without custom code.
- **PROOF:** PostgreSQL 'Don't Do This' wiki states table inheritance should 'Never …almost' be used because native table partitioning replaced it with built-in tuple routing without bespoke code. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-073` — postgresql_query_execution (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume that replacing temporary tables with WITH CTEs, RETURN QUERY, or PL/pgSQL composite arrays guarantees all intermediate processing remains in RAM.
- **WHEN:** When processing sufficiently large intermediate result sets via CTEs, RETURN QUERY, or PL/pgSQL arrays of composite types.
- **WHY:** Although CTEs, RETURN QUERY, and composite arrays eliminate system catalog DDL churn and work in read-only transactions, PostgreSQL does not pin all intermediate query/procedural state to RAM and will spill sufficiently large intermediate results to temporary files on disk.
- **PROOF:** PostgreSQL 'Don't Do This' wiki notes that temp-table alternatives 'do not guarantee that all processing occurs in RAM; sufficiently large intermediate results may spill to temporary files'. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-075` — postgresql_replication_hot_standby (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER create or modify temporary tables inside PostgreSQL functions or queries intended to run on read-only replicas (hot standbys).
- **WHEN:** When running read queries or STABLE PL/pgSQL functions against PostgreSQL hot-standby read-only replicas.
- **WHY:** Temporary tables cannot be created or modified on PostgreSQL hot standbys; a function that otherwise only reads permanent tables becomes completely unusable on a read-only replica solely because it creates a temporary table for intermediate results.
- **PROOF:** PostgreSQL 'Don't Do This' wiki warns that temporary tables cannot be created or modified on hot standbys, whereas subqueries, CTEs (WITH), RETURN QUERY, and composite arrays run in read-only transactions. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-076` — postgresql_rules_and_triggers (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER write non-trivial PostgreSQL RULEs (CREATE RULE) to implement conditional trigger-like logic.
- **WHEN:** When intercepting SQL statements (INSERT, UPDATE, DELETE, SELECT) where developers intend conditional procedural behavior.
- **WHY:** PostgreSQL rules appear to express conditional logic, but they actually rewrite the incoming query to modify it or append additional queries to it, causing non-trivial rules to behave incorrectly under query rewriting semantics.
- **PROOF:** PostgreSQL 'Don't Do This' wiki explicitly states that rules rewrite queries rather than acting as conditional logic and warns that 'all non-trivial rules are incorrect'. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-084` — postgresql_temporal (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT use `timestamp` (`timestamp without time zone`) in PostgreSQL to store real points in time that undergo cross-timezone or cross-DST arithmetic.
- **WHEN:** Storing event instants whenever timestamps may originate from multiple locations/timezones or be compared or subtracted across Daylight Saving Time transitions.
- **WHY:** `timestamp without time zone` records only a wall-clock date and time with no timezone or offset context, so PostgreSQL cannot resolve what absolute instant it represents when computing intervals across zones or across DST shifts.
- **PROOF:** `timestamptz` stores an absolute point in time (microseconds since January 1st, 2000 in UTC) and computes differences accurately across timezones and Daylight Saving Time changes, whereas `timestamp` stores only a timezone-less calendar-and-clock snapshot and produces wrong answers between different locations or summer vs. winter timestamps. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-085` — postgresql_temporal (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT store UTC timestamps in a PostgreSQL `timestamp` (`timestamp without time zone`) column.
- **WHEN:** Migrating schemas or conventions from databases without proper timezone support to PostgreSQL where UTC storage is desired (use `timestamptz` instead).
- **WHY:** PostgreSQL has no metadata indicating that a `timestamp without time zone` column holds UTC values, breaking implicit instant-aware timezone conversions and forcing error-prone multi-step `AT TIME ZONE` re-interpretation chains for every local-time calculation.
- **PROOF:** Finding "the midnight prior to `x.datecol` in `u.timezone`" on a naive UTC `timestamp without time zone` column requires `date_trunc('day', x.datecol AT TIME ZONE 'UTC' AT TIME ZONE u.timezone) AT TIME ZONE u.timezone AT TIME ZONE 'UTC'` instead of native `timestamptz` operations. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-087` — postgresql_temporary_tables (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT create and drop temporary tables inside frequently executed application code, functions, or stored procedures.
- **WHEN:** When holding short-lived intermediate query results inside frequently called functions, stored procedures, or hot-path transactions.
- **WHY:** PostgreSQL temporary tables are real database tables rather than pure in-memory collections; repeatedly creating and dropping them modifies system catalogs and generates dead tuples in those catalogs, causing system catalog bloat and database-wide performance degradation alongside unnecessary DDL and DML overhead.
- **PROOF:** PostgreSQL 'Don't Do This' wiki documents that temporary tables are real cataloged tables whose repeated creation and deletion generates dead tuples in system catalogs, degrading database-wide performance. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-093` — regex-engines (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT evaluate backtracking (Perl/NFA-style) regular expressions with unbounded greedy quantifiers before an anchor or mismatching suffix (e.g., `\s+$` or complex URL patterns) on untrusted or unbounded-length inputs.
- **WHEN:** String validation, trimming, or HTTP proxy URL routing using a backtracking NFA regex engine (rather than a Thompson NFA/DFA engine or substring scan) on strings tens of thousands of characters long.
- **WHY:** When a greedy quantifier consumes a long matching run (e.g., 20,000+ spaces) and fails at `$` or a trailing token, the backtracking engine unwinds and retries sub-alignments across shrinking prefixes, scaling CPU time superlinearly/quadratically with input length and saturating server CPUs into a denial-of-service outage.
- **PROOF:** Stack Overflow outage caused by `\s+$` on ~20,000 consecutive spaces without end-of-string; replicated by HN commenter `junke` on 40,000 spaces ending in `+`; and `chubot`'s proxy server DoS outage from a URL-matching regex. ([source](https://news.ycombinator.com/item?id=12131909))

### `PROG-311` — posix_file_atomicity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT update an existing file in-place with pwrite() without a crash-recovery undo log or copy-on-write mechanism.
- **WHEN:** Modifying existing multi-byte or multi-sector records in a file that must remain consistent across unexpected crashes or power loss.
- **WHY:** pwrite() is not guaranteed to be atomic across sectors or blocks, so crashing mid-write leaves a torn update (e.g., turning 'a foo' into 'a boo' or 'a far') and silently corrupts the file.
- **PROOF:** Dan Luu ('Files are hard' and Deconstruct 2019 talk 'Files are fraught with peril') demonstrating non-atomic pwrite(fd, 'bar', 3, 2) over 'a foo' leaving 'a boo', 'a bor', or 'a far' on crash. ([source](https://danluu.com/file-consistency/))

### `PROG-312` — crash_consistent_undo_logging (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER issue pwrite() on the target file before calling fsync() on your undo log file descriptor when running on ext3 or ext4.
- **WHEN:** Implementing undo-log crash recovery on Linux ext3 or ext4 filesystems mounted in the default data=ordered mode.
- **WHY:** Under data=ordered, the kernel can reorder the write() to the undo log after the pwrite() to the target file; a crash in between leaves the target file half-modified ('a boo') while the undo log is still empty or incomplete ('2,3,fo').
- **PROOF:** Dan Luu (Deconstruct 2019 'Files are fraught with peril') showing creat(/d/log) + write(/d/log) + pwrite(/d/orig) without fsync(/d/log) reordering on ext3/ext4 data=ordered. ([source](https://danluu.com/deconstruct-files/))

### `PROG-314` — directory_durability_fsync (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume a newly created file is durable after a crash just because you called fsync() on the new file's descriptor.
- **WHEN:** Creating a new undo log, WAL segment, or replacement file via creat() or open(O_CREAT) that recovery code must locate after a crash.
- **WHY:** Calling fsync() on the file descriptor flushes the file's data and inode, not the parent directory entry; without fsync() on the parent directory, a crash can lose the filename-to-inode link so the recovery routine sees no log file while the target file is already torn.
- **PROOF:** Dan Luu ('Files are hard' and Deconstruct 2019 talk) showing d/orig left as 'a boo' with a missing d/log until fsync(/dir) is issued after fsync(/dir/log). ([source](https://danluu.com/file-consistency/))

### `PROG-315` — directory_durability_fsync (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT consider a crash-safe file update or undo-log unlink complete until you call fsync() on the parent directory at the very end.
- **WHEN:** Finalizing a multi-step file update by calling fsync() on the modified target file and unlink() on the temporary undo log.
- **WHY:** Without a final fsync() on the parent directory after unlink(/dir/log), the directory entry removal is not forced to disk, so a crash can resurrect the unlinked log or leave the operation unpersisted even though the target file contents were written.
- **PROOF:** Dan Luu ('Files are hard') adding a trailing fsync(/dir) after unlink(/dir/log) to guarantee both consistency and post-completion visibility of 'bar'. ([source](https://danluu.com/file-consistency/))

### `PROG-316` — macos_disk_flush_semantics (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER rely on standard fsync() on OS X / macOS to flush writes to physical storage; call fcntl(fd, F_FULLFSYNC) instead.
- **WHEN:** Writing crash-consistent databases, logs, or durable state files on Apple OS X / macOS.
- **WHY:** OS X deliberately avoids issuing a full disk-cache flush on standard fsync() in order to score higher in benchmarks, leaving acknowledged writes sitting in volatile disk caches where power loss wipes or corrupts committed state.
- **PROOF:** Dan Luu ('Files are hard') contrasting OS X fsync() behavior against fcntl(F_FULLFSYNC) and debunking 2005-era claims that OS X fsync matches Linux. ([source](https://danluu.com/file-consistency/))

### `PROG-317` — filesystem_flush_hardware_lies (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume fsync() physically flushes every write on older ext3 kernels or on commodity drives that ignore flush directives.
- **WHEN:** Running durable storage workloads on older ext3 deployments or unverified consumer/enterprise disks without testing power-loss flush compliance.
- **WHY:** Some ext3 versions skip flushing if the inode did not change (limiting flushes to once per second due to 1-second mtime granularity), and many disks silently ignore flush commands to win benchmarks, causing silent data loss on power failure.
- **PROOF:** Dan Luu ('Files are hard') citing ext3 inode-mtime flush skipping and Rajimwale et al. (DSN '11) on disks ignoring flush directives. ([source](https://danluu.com/file-consistency/))

### `PROG-319` — filesystem_append_atomicity (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume file appends are crash-atomic across Linux filesystems, especially on ext2 or on ext3/ext4 mounted with data=writeback.
- **WHEN:** Writing append-only logs or event streams where recovery assumes each append either fully lands or does not appear at all.
- **WHY:** While appends happen to be atomic in common ext3/ext4 default modes, ext2 (in any mode) and ext3/ext4 with data=writeback do not make appends atomic, allowing torn records or uninitialized disk data to appear in the log after a crash.
- **PROOF:** Dan Luu (Deconstruct 2019 'Files are fraught with peril') listing exact filesystem/mode exceptions where append atomicity breaks. ([source](https://danluu.com/deconstruct-files/))

### `PROG-342` — financial_ledger_monetary_types (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER store or compute monetary amounts using floats or separated integer dollars and pennies; use fixed decimal types or parse strings into typed money representations.
- **WHEN:** When designing or refactoring billing, coupon, postage, or accounting software that ingests, converts, or settles currency amounts.
- **WHY:** Floating-point inaccuracy or splitting dollars and cents across separate fields invites decimal-point shifts during serialization or arithmetic, silently multiplying charges or credits by 100x in production ledgers.
- **PROOF:** Etsy's accounting system postmortem (100x postage over-charges from a missing decimal point) and Rachel By The Bay's 'Twenty five thousand dollars of funny money' on Google Ads turning $250 internal coupons into $25,000 when separating pennies from dollars. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-348` — web3_token_decimal_scaling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:zk_circuit_poc`)
- **DON'T:** NEVER misalign token decimal places or hardcode fixed decimal exponents when calculating smart-contract swaps or refund amounts.
- **WHEN:** When writing DeFi swap, settlement, or refund logic for tokens and stablecoins that have heterogeneous decimal precision.
- **WHY:** A single misplaced decimal scaling factor in irreversible on-chain refund arithmetic inflates a routine $5 refund by 12 orders of magnitude into $5 trillion per execution, draining or bricking protocol liquidity.
- **PROOF:** Web3 Is Going Just Great incident report ('User trying to swap $5 in stablecoins via Decentral Bank ends up with \"$10 trillion\"') where a refund with a misplaced decimal point returned $5 trillion instead of $5 twice. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-368` — idn_homograph_spoofing_defense (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER compare or display Internationalized Domain Names (IDNs) as raw Unicode strings without accounting for homograph and heterograph spoofing.
- **WHEN:** Rendering URLs in security-critical UI or matching hostnames against allowlists in network clients and auth flows.
- **WHY:** International characters in domain names introduce visually indistinguishable homographs and heterographs across scripts, allowing attackers to spoof trusted domains or bypass naive hostname comparisons.
- **PROOF:** Kevin Deldycke's awesome-falsehood Networks section citing Daniel Stenberg ("IDN is crazy", daniel.haxx.se) on homographs and heterographs in domain names. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-387` — tcp_network_reliability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT assume TCP guarantees message delivery or bounded latency without handling dead links and severe packet-loss stalls at the application layer.
- **WHEN:** When building networked applications over TCP/IP across physical cables, switches, and hubs that can drop packets or lose connectivity.
- **WHY:** TCP is a leaky abstraction over unreliable IP: if a physical link is severed so no IP packets pass, TCP cannot deliver anything; if an overloaded hub drops most IP packets, TCP retries keep running but application throughput collapses into extreme slowdowns.
- **PROOF:** Joel Spolsky in 'The Law of Leaky Abstractions', demonstrating that TCP cannot deliver anything if a pet snake chews through the network cable and slows to a crawl through an overloaded hub. ([source](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/))

### `PROG-409` — ffi_managed_runtimes (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER leave a native C/C++ library's exit()-calling default error handler active when invoking it from a managed VM thread via JNI or FFI.
- **WHEN:** Embedding stateful native solvers like libz3 inside JVM or Android ART applications via JNI where API misuse can trigger Z3_INVALID_ARG.
- **WHY:** Calling libc exit() from a JNI-attached thread tears down global process state asynchronously with VM background threads (e.g., ART's JIT thread pool), inducing a SIGSEGV in an unrelated thread with zero native library frames and obscuring the real bug.
- **PROOF:** Z3Prover/z3#11147: Z3 default_error_handler calling exit(1) on zero-refcount AST under Android JNI races with ART "Jit thread pool", causing SIGSEGV at 0x0 instead of a clean error. ([source](https://github.com/Z3Prover/z3/issues/11147))

### `PROG-428` — dynamic_data_structures (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assume polylogarithmic amortized update bounds proven for an oblivious adversary survive when an adversary adapts to outputs.
- **WHEN:** When analyzing amortized dynamic graph algorithms, dynamic dictionaries, or cuckoo hashing whose outputs or rebuilds are visible to callers.
- **WHY:** Oblivious analyses assume update sequences are independent of internal randomness; once an adversary observes outputs or rebuild timing, it can repeatedly force worst-case collisions or rebuilds on every step, exhausting potential-function credit.
- **PROOF:** arXiv:2111.03980 and arXiv:2510.20341 ("Separations between Oblivious and Adaptive Adversaries for Natural Dynamic Graph Problems") prove polylog(n) oblivious-adversary amortized update times jump to n^(1-o(1)) adaptive-adversary lower bounds under OMv/BMM. ([source](https://arxiv.org/abs/2510.20341))

### `PROG-431` — computational_models (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER grant unit-cost O(1) operations to unbounded-width registers with multiplication or bit-vector casting in a RAM model.
- **WHEN:** When proving polynomial-time or sub-logarithmic algorithm bounds under a Word-RAM or unit-cost arithmetic cost model.
- **WHY:** Charging O(1) time to registers whose bit-width can grow exponentially lets a polynomial-step program pack an entire exponential-space Turing tape into one word via iterated squaring and bit-masking, collapsing PSPACE into P.
- **PROOF:** Juris Hartmanis and János Simon (1974) proved that a unit-cost RAM with unconstrained register growth and multiplication/bit-shifts collapses P = PSPACE, prompting Fredman and Willard (1990) to enforce w >= log_2(n) bounded words in the transdichotomous Word RAM. ([source](https://arxiv.org/html/2612.33089v3))

### `PROG-437` — feature_flags_and_fleet_deployment (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER repurpose an old feature flag or configuration identifier while legacy code referencing that identifier remains callable on any production node
- **WHEN:** When rolling out new routing, billing, or execution paths across multi-server fleets using manual or staged deployments
- **WHY:** If even one host misses the update and no second-engineer check or automated node-parity verification runs, inbound requests with the repurposed flag silently invoke bit-rotted legacy code whose safety invariants were broken years earlier.
- **PROOF:** SEC Release No. 34-70694 (In the Matter of Knight Capital Americas LLC, August 1, 2012): a technician failed to deploy new RLP code to 1 of 8 SMARS servers; orders carrying the repurposed flag invoked dormant 2003 'Power Peg' code whose cumulative share counter had been moved in 2005, causing 4M+ executions (397M+ shares) in 45 minutes and a $460M+ loss. ([source](https://www.sec.gov/files/litigation/admin/2013/34-70694.pdf))

### `PROG-051` — mysql/ddl (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT run ALTER TABLE ... ADD INDEX (col) in MySQL without first querying INFORMATION_SCHEMA.STATISTICS to verify the index does not already exist.
- **WHEN:** Re-running schema setup or migration scripts that add indexes via ALTER TABLE ... ADD INDEX in MySQL.
- **WHY:** ALTER TABLE ... ADD INDEX performs no existence check and silently creates duplicate indexes under auto-suffixed names (such as col and col_1), consuming extra storage and degrading write throughput.
- **PROOF:** "ALTER TABLE table_name ADD INDEX (column_to_index); ALTER TABLE table_name ADD INDEX (column_to_index); This will definitely create two indexes without checking. Each index will be assigned a name (perhaps column_to_index,column_to_index_1)." ([source](https://dba.stackexchange.com/a/24541))

### `PROG-055` — postgresql/administration (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT assume DROP DATABASE ... WITH (FORCE) (or dropdb on PostgreSQL 12 and earlier) will unconditionally drop a database that still has active state or unprivileged callers.
- **WHEN:** Force-dropping a PostgreSQL database via dropdb or DROP DATABASE mydb WITH (FORCE) while sessions, replication, or 2PC transactions exist.
- **WHY:** On PostgreSQL 12 and earlier, dropdb wraps plain DROP DATABASE and fails on any active connection; on PostgreSQL 13+, WITH (FORCE) still aborts if prepared transactions, active logical replication slots, or subscriptions exist, or if the executing user lacks pg_terminate_backend privileges.
- **PROOF:** "In PostgreSQL 12 and earlier , you cannot drop a database while clients are connected to it. At least, not with the dropdb utility" and for PG 13+ WITH (FORCE): "It doesn't terminate if prepared transactions, active logical replication slots or subscriptions are present in the target database. This will fail if the current user has no permissions to terminate other connections." ([source](https://dba.stackexchange.com/a/11895))

### `PROG-056` — postgresql/administration (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on ALTER DATABASE <db> CONNECTION LIMIT 0 to lock out reconnections during a manual force-drop, and DO NOT execute the drop while connected to the target database.
- **WHEN:** Executing the three-step manual force-drop sequence (block connections, pg_terminate_backend, DROP DATABASE) on PostgreSQL 12 and earlier.
- **WHY:** CONNECTION LIMIT 0 does not prevent superusers from reconnecting in the race window between pg_terminate_backend and DROP DATABASE (requiring pg_database.datallowconn = 'false' as superuser to block all logins), and being connected to the target database prevents dropping it.
- **PROOF:** "Do not use the database you want to drop." and "/* Method 2: use ALTER DATABASE. Superusers still can connect! ALTER DATABASE mydb CONNECTION LIMIT 0; */" vs "UPDATE pg_database SET datallowconn = 'false' WHERE datname = 'mydb';". ([source](https://dba.stackexchange.com/a/11895))

### `PROG-072` — postgresql_psql_authentication (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT pass --password or -W to psql to connect routinely or to test whether a database user's password works.
- **WHEN:** When connecting with psql, especially against a server configured for peer authentication or when verifying user credentials and permissions.
- **WHY:** Passing --password/-W forces psql to prompt for a password before attempting to connect, even if the server does not require one. Under peer authentication, psql still logs you in when the user has no password set or when you enter the wrong password, creating the false impression that password authentication is enforced and your password is valid while subsequent connections from localhost or other OS users fail.
- **PROOF:** PostgreSQL 'Don't Do This' wiki notes that psql prompts automatically whenever the server requires a password, whereas -W causes misleading login successes under peer authentication. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-079` — postgresql_sql (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT use `NOT IN (SELECT ...)` in PostgreSQL when the subquery column can return `NULL`.
- **WHEN:** Excluding rows in SQL using a subquery (`NOT IN (SELECT ...)`), unless the inner column is guaranteed non-null and `NULL` short-circuiting is intentionally desired.
- **WHY:** `col IN (val, NULL)` evaluates to `TRUE` if `col = val` and `NULL` otherwise—never `FALSE`. Since `NOT (NULL)` evaluates to `NULL` rather than `TRUE`, `NOT (col IN (...))` can never evaluate to `TRUE` whenever any `NULL` appears in the subquery result, causing the entire query to return 0 rows.
- **PROOF:** `select * from foo where foo.col not in (select bar.x from bar);` returns 0 rows if any value of `bar.x` is `NULL`; rewriting as `select * from foo where not exists (select from bar where foo.col = bar.x);` avoids the `NULL` trap. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-080` — postgresql_sql (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT pass value lists or bound parameters that may contain `NULL` into PostgreSQL `NOT IN (...)`.
- **WHEN:** Filtering with `NOT IN (list_of_values)` when values are supplied dynamically (e.g., via query parameters) or could include `NULL`, rather than strictly fixed non-null constants.
- **WHY:** Three-valued SQL logic causes `col IN (..., NULL)` to return either `TRUE` or `NULL` (never `FALSE`). Negating `NULL` yields `NULL`, which fails the `WHERE` predicate for every row and silently drops the entire result set.
- **PROOF:** `select * from foo where col not in (1,null);` always returns 0 rows regardless of the values in `foo.col`. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-083` — postgresql_temporal (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT use `BETWEEN` with date literals to filter PostgreSQL `timestamp` or `timestamptz` columns across consecutive periods.
- **WHEN:** Querying continuous timestamp ranges (including translating habits from discrete integer or `date` `BETWEEN` queries).
- **WHY:** `BETWEEN` evaluates a closed interval inclusive of both endpoints (`>=` start AND `<=` end). A date literal upper bound casts to midnight (`00:00:00.000000`), omitting the rest of that day while double-counting exact-midnight rows if the next period starts on the same date.
- **PROOF:** `SELECT * FROM blah WHERE timestampcol BETWEEN '2018-06-01' AND '2018-06-08'` includes `2018-06-08 00:00:00.000000` while excluding later timestamps on `2018-06-08`; replace with `SELECT * FROM blah WHERE timestampcol >= '2018-06-01' AND timestampcol < '2018-06-08'`. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-086` — postgresql_temporal (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT truncate or compare `now()` directly against a naive UTC `timestamp without time zone` column without explicit round-trip `AT TIME ZONE` conversions.
- **WHEN:** Computing user-timezone boundaries (such as local midnight) from `now()` when querying or comparing against a `timestamp without time zone` column storing UTC values.
- **WHY:** Because `now()` returns `timestamptz` while a `timestamp without time zone` UTC column lacks timezone metadata, `AT TIME ZONE u.timezone` converts `now()` into an untyped local wall-clock `timestamp` that must be converted back through `u.timezone` to `timestamptz` and then re-cast to `'UTC'` to match the naive UTC column.
- **PROOF:** Computing "last midnight in `u.timezone`" as a naive UTC timestamp requires `date_trunc('day', now() AT TIME ZONE u.timezone) AT TIME ZONE u.timezone AT TIME ZONE 'UTC'`. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-088` — postgresql_temporary_tables (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT repeatedly create and drop a temporary table per statement or function call when a workload genuinely requires a temporary table for multi-statement reuse, indexing, or ANALYZE.
- **WHEN:** When intermediate results must be reused across multiple SQL statements, indexed, or analyzed within a primary read-write session.
- **WHY:** Repeated CREATE TEMP TABLE and DROP TABLE cycles continuously insert and delete system catalog rows, causing catalog bloat; creating the temporary table once per session and reusing it eliminates repeated catalog DDL churn (though it still cannot execute on read-only replicas).
- **PROOF:** PostgreSQL 'Don't Do This' wiki advises creating necessary temporary tables once per session and reusing them rather than repeatedly creating and dropping them to reduce system catalog churn. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-096` — rust_allocators_memory_safety (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** Do NOT use unchecked arithmetic (`+` or `*`) in `Layout` allocator helper implementations; use overflowing arithmetic (`overflowing_add`, `overflowing_mul`) instead.
- **WHEN:** Implementing or auditing default methods on `struct Layout` in Rust's `alloc` / `std::heap` allocator interfaces.
- **WHY:** Unchecked addition and multiplication in `Layout` size or alignment calculations silently overflow or wrap on boundary inputs instead of catching arithmetic overflow, corrupting allocation layout invariants.
- **PROOF:** Rust Allocator traits and `std::heap` tracking issue `rust-lang/rust#32838` (PR `rust-lang/rust#42313`) flags a source-code FIXME to audit `Layout` default implementations specifically for overflow errors and switch to `overflowing_add` and `overflowing_mul` as necessary. ([source](https://github.com/rust-lang/rust/issues/32838))

### `PROG-102` — sql/indexing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT rely on an implicit UNIQUE constraint's backing index when queries depend on index hints or must retain the index if uniqueness is later removed.
- **WHEN:** Using a column for frequent searching, sorting, filtering, or explicit WITH(INDEX(...)) query hints while also enforcing uniqueness.
- **WHY:** Implicit constraint indexes have generated names that cannot be reliably targeted in index hints, and dropping the UNIQUE constraint when business rules relax deletes the backing index outright—silently regressing query plans unless replaced by an explicit non-unique index.
- **PROOF:** "if the uniqueness requirement is changed in a later revision of the application you (or some other coder) will know to make sure a non-unique index is put in place of the unique one (just removing a unique constraint would remove the index completely). Also a specific index can be named in an index hint (i.e. WITH(INDEX(ix_index_name)), which I don't think is the case for the index created behind the scenes for managing uniqueness as you are unlikely to know its name." ([source](https://dba.stackexchange.com/a/147))

### `PROG-106` — sqlserver/diagnostics (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT expect SQL Server deadlocks to be recorded in the error log unless trace flags 1204 and 3605 are explicitly enabled.
- **WHEN:** Investigating intermittent application deadlock exceptions in SQL Server after they occur in production.
- **WHY:** SQL Server suppresses deadlock details from the error log by default, leaving no post-mortem deadlock trace unless trace flags 1204 and 3605 were turned on beforehand.
- **PROOF:** "By default, deadlocks are not written in the error log. You can cause SQL to write deadlocks to the error log with trace flags 1204 and 3605. Write deadlock info to the SQL Server error log: DBCC TRACEON(-1, 1204, 3605)" ([source](https://dba.stackexchange.com/a/160))

### `PROG-191` — xargs_parallel_nonatomic_write (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** DO NOT write parallel xargs -P worker outputs directly to a shared pipe or file without serialization
- **WHEN:** When running xargs -P n with lines exceeding the OS write atomicity buffer (e.g., >8192 bytes) or emitting multiple echo/printf calls per job
- **WHY:** Output exceeding the buffer limit (8192 bytes on Linux) or spanning multiple printf/echo calls is split across multiple non-atomic write() syscalls, allowing concurrent -P workers to interleave bytes mid-line and corrupt output.
- **PROOF:** strace -e write bash -c 'read -r foo < foo; echo "$foo"' on a 10,000-char line splits into write(1, ..., 8192) and write(1, ..., 1809); multi-printf slowprint under xargs -P4 interleaves lines (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-202` — python_walrus_operator_precedence (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER use Python's walrus operator (:=) unparenthesized as a standalone statement or expect (a, b := expr1, expr2) to perform tuple unpacking.
- **WHEN:** Writing assignment expressions in Python 3.8+ as top-level statements or alongside comma-separated tuple literals.
- **WHY:** Unparenthesized assignment expressions are forbidden at top level (raising SyntaxError), and := only accepts a single NAME identifier on its left-hand side; thus (a, b := 16, 19) parses as (a, (b := 16), 19), leaving 'a' unmodified, binding 'b' to 16, and yielding a 3-tuple instead of unpacking.
- **PROOF:** wtfpython example "First things first!": a := "wtf_walrus" raises SyntaxError and (a, b := 16, 19) evaluates to (6, 16, 19) with a remaining 6. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-206` — python_dict_equivalent_key_preservation (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER assign to a dict using a numerically equal key of a different type (e.g., int 5 over float 5.0) expecting the stored key's type or object to be replaced in place.
- **WHEN:** Inserting or updating keys in a Python dict or set where distinct types compare equal and share a hash (such as int 5, float 5.0, and complex 5 + 0j).
- **WHY:** Python dicts determine key uniqueness by equality and hash equivalence rather than identity; when 'some_dict[5] = "Python"' runs after 'some_dict[5.0] = "Ruby"', Python locates the matching bucket via equal hashes (hash(5) == hash(5.0) == hash(5 + 0j)), overwrites the value in place, and retains the original key 5.0 unless explicitly deleted first.
- **PROOF:** wtfpython example "Hash brownies": setting some_dict[5.0] = "Ruby" followed by some_dict[5] = "Python" leaves the dict as {5.0: 'Python'} and allows lookup via 5 + 0j. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-236` — python_inplace_iadd_aliasing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER treat Python's a += rhs as semantically identical to a = a + rhs when a is an aliased mutable object such as a list.
- **WHEN:** Whenever multiple references (e.g., b = a) alias the same mutable Python container like a list and += is executed on one reference.
- **WHY:** Augmented assignment a += rhs invokes __iadd__ (mapped to list.extend), mutating the existing list object in place so all aliases observe the added items, whereas a = a + rhs calls __add__, allocating a new list and rebinding only a while leaving aliases like b pointing to the original list.
- **PROOF:** wtfpython 'Same operands, different story!' showing b = a; a += [5, 6, 7, 8] mutating b to [1, 2, 3, 4, 5, 6, 7, 8] whereas b = a; a = a + [5, 6, 7, 8] leaves b as [1, 2, 3, 4]. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-238` — python_bankers_rounding_half_even (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER rely on Python 3's round() or numpy.round() to round .5 ties away from zero for midpoint indexing or schoolbook rounding.
- **WHEN:** In Python 3.x (and NumPy) whenever rounding half-integer (.5) values, especially when computing array midpoint indices like round(len(xs) / 2) - 1.
- **WHY:** Since Python 3.0, round() implements IEEE 754 round-half-to-even (banker's rounding), rounding 0.5 to 0 and 2.5 to 2 rather than away from zero; computing round(len([1..5])/2) - 1 produces index 1 (value 2) instead of middle index 2 (value 3), and len==1 yields index -1.
- **PROOF:** wtfpython 'Rounding like a banker *' demonstrating round(0.5) == 0, round(2.5) == 2, numpy.round(2.5) == 2.0, and get_middle([1,2,3,4,5]) returning 2 instead of 3. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-243` — python_ternary_tuple_precedence (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER write an unparenthesized tuple-unpacking target with a ternary expression on the right-hand side like x, y = (0, 1) if cond else None, None.
- **WHEN:** When unpacking a multi-variable tuple from a Python conditional (if/else) expression whose fallback branch is also a tuple.
- **WHY:** Python's comma operator has lower precedence than the conditional if/else operator, so (0, 1) if True else None, None parses as ((0, 1) if True else None), None, binding x to the tuple (0, 1) and y to None instead of unpacking 0 and 1.
- **PROOF:** wtfpython 'Needles in a Haystack *' #1 showing x, y = (0, 1) if True else None, None evaluating x, y to ((0, 1), None) instead of (0, 1). ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-246` — js_truthy_string_false_coercion (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER coerce serialized boolean strings like "false" with !! or Boolean(), nor compare them with == true or == false in JavaScript.
- **WHEN:** When parsing boolean-like strings ("false", "true") from query strings, DOM attributes, environment variables, or untyped configs in JavaScript.
- **WHY:** Any non-empty string is truthy under ToBoolean so !!"false" evaluates to true (making !!"false" == !!"true" return true); conversely, loose equality converts the string via ToNumber("false") -> NaN, causing both false == "false" and true == "true" to return false.
- **PROOF:** wtfjs 'true is false' showing !!"false" == !!"true" -> true, !!"false" -> true, false == "false" -> false, and true == "true" -> false (ECMA-262 7.2.15). ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-251` — js_extends_null_class (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER define or instantiate a JavaScript subclass using `class Foo extends null` while expecting `new Foo()` or `super()` to initialize an object without a parent constructor.
- **WHEN:** Creating a JavaScript class with `extends null` in ES6+ runtimes such as V8/Chrome or Node.js.
- **WHY:** `extends null` sets `Object.getPrototypeOf(Foo.prototype)` to `null`, creating a derived class whose superclass is `null` (which is not a constructor despite `typeof null === "object"`). Omitting `constructor()` or calling `super()` throws `TypeError: Super constructor null of Foo is not a constructor`, while defining `constructor()` without `super()` throws `ReferenceError: Must call super constructor in derived class before accessing 'this' or returning from derived constructor`.
- **PROOF:** `class Foo extends null {}` / `new Foo()` on Chrome 71 and Node.js v11.8.0 (denysdovhan/wtfjs PR #102 discussion r259143582) ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-255` — js_number_undefined_vs_empty_call (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pass an explicit `undefined` value into `Number(x)` assuming it behaves identically to invoking `Number()` with zero arguments.
- **WHEN:** Forwarding optional parameters or unset variables that can evaluate to `undefined` directly into the `Number(...)` constructor.
- **WHY:** Per ECMA-262 Section 20.1.1 and Section 7.1.3 (`ToNumber`), calling `Number()` with no arguments takes a separate branch that returns `+0`, whereas passing `undefined` triggers `ToNumber(undefined)`, which returns `NaN`.
- **PROOF:** ECMA-262 Section 20.1.1 (The Number Constructor) and Section 7.1.3 (`ToNumber`): `Number() === 0` vs `Number(undefined)` returning `NaN` ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-365` — i18n_temperature_delta_conversion (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER convert relative temperature differences or deltas using the same affine offset formula (such as +32 for °C to °F) used for absolute temperatures.
- **WHEN:** Localizing temperature changes, tolerances, or forecast deltas between Celsius and Fahrenheit in UI or telemetry pipelines.
- **WHY:** Absolute scale conversions add a zero-point offset (`+32`), so applying an absolute temperature formula to a relative temperature difference introduces a systematic 32-degree error instead of multiplying purely by `9/5`.
- **PROOF:** Kevin Deldycke's awesome-falsehood Internationalization section citing Bruce Dawson (randomascii.wordpress.com) in "Localization Failure: Temperature is Hard". ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-388` — sql_query_optimizer_leaks (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER assume logically equivalent SQL WHERE clauses execute at the same speed without verifying the execution plan in the query plan analyzer.
- **WHEN:** When writing multi-table or transitive SQL queries and relying on SQL's declarative syntax to choose an optimal retrieval procedure.
- **WHY:** SQL's declarative abstraction leaks into the optimizer: omitting seemingly redundant transitive predicates (writing 'where a=b and b=c' instead of 'where a=b and b=c and a=c') can cause some SQL engines to pick a plan thousands of times slower for the exact same result set.
- **PROOF:** Joel Spolsky in 'The Law of Leaky Abstractions', citing SQL servers running thousands of times faster on 'where a=b and b=c and a=c' than on 'where a=b and b=c', forcing developers to inspect the query plan analyzer. ([source](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/))

### `PROG-391` — memory_cache_locality (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT assume uniform element access time when iterating across large two-dimensional arrays without considering memory traversal order.
- **WHEN:** When scanning large 2D arrays in latency-sensitive loops where CPU cache and memory paging effects become visible.
- **WHY:** The flat-memory abstraction leaks through hardware memory hierarchies, causing non-contiguous memory fetches to take significantly more nanoseconds than sequential fetches and silently wrecking loop performance.
- **PROOF:** Joel Spolsky in 'The Law of Leaky Abstractions', observing that iterating over a large 2D array exposes leaky memory abstractions where certain memory fetches take far more nanoseconds than others. ([source](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/))

### `PROG-440` — database_authorization_security (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** NEVER deploy a Supabase Row Level Security UPDATE policy on user profile tables without explicit WITH CHECK column constraints.
- **WHEN:** When storing subscription entitlement or access flags on user-editable Supabase tables
- **WHY:** Enabling RLS alone only restricts which rows a user can touch, not which columns they can mutate, allowing free users to self-grant premium access via client API calls.
- **PROOF:** In late 2025, a security researcher disclosed that Jack Friks' Post Bridge had RLS enabled on user profile tables, but an overly broad UPDATE policy let any authenticated free user overwrite authorization fields like has_access without paying via Stripe until patched with IS NOT DISTINCT FROM checks. ([source](https://www.youtube.com/watch?v=k-aEdS28AH0))

### `PROG-009` — controlled_concurrency_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely on semantics-blind controlled thread scheduling to detect or reproduce concurrency bugs in large programs under a fixed testing time budget.
- **WHEN:** Exploring thread interleavings in multi-threaded programs whose scale causes combinatorial interleaving explosion under bounded test budgets.
- **WHY:** Uninformed schedulers ignore variable accesses and synchronization semantics, wasting limited execution budgets on interleavings unrelated to shared-state race or ordering conditions.
- **PROOF:** In "REINS: Agent-guided Thread Scheduling for Concurrency Bug Detection and Reproduction", combining runtime observations with static concurrency semantics to form falsifiable hypotheses over event orders and variable states outperformed existing techniques across three public benchmarks within the same time budget and uncovered 6 previously unknown concurrency bugs in real-world projects (3 developer-confirmed). ([source](http://arxiv.org/abs/2610.13421v2))

### `PROG-013` — database_storage_engines (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT store large Fully Homomorphic Encryption (FHE) ciphertexts directly inline inside primary LSM/key-value database metadata engines like RocksDB.
- **WHEN:** General-purpose relational SQL databases storing and querying FHE-encrypted tables with schema-aware, type-safe records.
- **WHY:** FHE ciphertext expansion inflates record sizes dramatically; storing large ciphertexts inline in a key-value metadata store like RocksDB causes severe storage and write-amplification overhead unless ciphertexts are offloaded to blob storage via indirection.
- **PROOF:** "FHE-SQL: Fully Homomorphic Encrypted SQL Database" mitigates the high cost of ciphertext space by introducing an indirection architecture that separates compact metadata in RocksDB from large ciphertexts in blob storage, backed by multi-tier caching and garbage collection. ([source](http://arxiv.org/abs/2510.15413v1))

### `PROG-018` — dbms_fuzzing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT use off-the-shelf external random SQL testers (such as SQLancer or SQLSmith) as the primary automated correctness oracle on an actively evolving, feature-incomplete DBMS during early development.
- **WHEN:** Testing an actively developed DBMS while SQL features remain incomplete (such as early-stage OLTP engines like Turso).
- **WHY:** External fuzzers like SQLancer and SQLSmith assume mature, feature-complete SQL engines and decouple test generation from the DBMS's implemented surface, yielding high false-positive rates and low actionability on incomplete features; integrating generation actions directly inside the DBMS evolves tests in tandem with the system and eliminates false positives by construction.
- **PROOF:** In "DIRT: Database-Integrated Random Testing" (arXiv:2604.16373v1), evaluating DBMS-integrated testing with developer-specified generation actions on Turso (an actively developed SQLite-compatible OLTP engine) uncovered 23 unique, confirmed bugs and significantly outperformed off-the-shelf SQLancer variants in true positive rate and bug-report usefulness. ([source](http://arxiv.org/abs/2604.16373v1))

### `PROG-028` — distributed_consensus (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT rely on single-function code analysis or non-domain-aware LLM agents to verify safety properties of production consensus protocol implementations.
- **WHEN:** Verifying or auditing production consensus protocols (such as Raft, EPaxos, HotStuff, or BullShark) for safety-property violations.
- **WHY:** Consensus safety bugs stem from deep protocol-level logic errors involving complex, state-dependent behaviors spanning multiple execution stages and global invariants; single-function inspection fails to track cross-stage state transitions or synthesize multi-step attack scenarios across global protocol state.
- **PROOF:** In "Agora: Toward Autonomous Bug Detection in Production-Level Consensus Protocols with LLM Agents" (arXiv:2605.29910v1), evaluation across Raft, EPaxos, HotStuff, and BullShark using four SOTA LLMs showed existing LLM-based agents detected 0 protocol-level safety logic bugs, whereas Agora discovered 15 previously unknown safety-violating bugs via hypothesis-driven multi-agent state-space exploration and domain-constrained attack synthesis. ([source](http://arxiv.org/abs/2605.29910v1))

### `PROG-031` — distributed_databases (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT rely on centralized-DBMS test suites or single-node query generators to test query processing and optimization in Distributed Database Management Systems (DDBMSs).
- **WHEN:** Testing query execution and optimizer correctness in Distributed Database Management Systems (DDBMSs).
- **WHY:** Distributed query execution plans and optimizer rules depend on combinations of logical schemas and physical data distribution strategies; centralized-DBMS test approaches ignore distribution strategies and fail to trigger diverse distributed execution behaviors.
- **PROOF:** In "Distribution-Aware Distributed Database Testing (Extended Version)" (arXiv:2609.18501v1), applying Distribution-Aware Testing (DistRanger) across four widely used production DDBMSs uncovered 31 previously unknown bugs, 28 of which were specifically in distributed query processing and optimization that centralized-DBMS testers missed. ([source](http://arxiv.org/abs/2609.18501v1))

### `PROG-032` — distributed_databases (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT run random or mutated SQL test generation against a DDBMS without distribution-aware schema constraints and historical query-executability feedback.
- **WHEN:** Automated mutation-based fuzzing of distributed SQL query engines across partitioned schemas.
- **WHY:** Query generators unaware of distributed schema and data-distribution constraints produce high rates of non-executable queries that fail validation before reaching deep distributed query-processing and optimization paths.
- **PROOF:** In "Distribution-Aware Distributed Database Testing (Extended Version)" (arXiv:2609.18501v1), existing centralized approaches suffered from low query executability, whereas DistRanger paired logical-schema/distribution-strategy combinations with historical-feedback-guided mutation to raise executability and outperform SOTA testers across four production DDBMSs (31 new bugs found). ([source](http://arxiv.org/abs/2609.18501v1))

### `PROG-036` — fhe_compiler_verification (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT rely on crash monitoring or manual ground-truth test oracles to verify FHE programming frameworks that compile high-level programs into low-level FHE operations.
- **WHEN:** Developing, testing, or operating multi-layered FHE software stacks translating high-level programs into FHE operations for privacy-sensitive cloud, finance, or healthcare workloads.
- **WHY:** Implementation logic bugs in the multi-layered FHE translation pipeline rarely cause crashes and instead silently corrupt encrypted computations while returning valid-looking ciphertexts, compromising integrity and availability unless tested with FHE-semantic metamorphic relations.
- **PROOF:** "Detecting and Understanding Vulnerabilities in Fully Homomorphic Encryption Frameworks" (arXiv:2606.22519v1) evaluated the FHE-semantic metamorphic testing tool HERTA across 3 leading industry FHE frameworks and uncovered 21 previously unknown bugs impacting integrity and availability. ([source](http://arxiv.org/abs/2606.22519v1))

### `PROG-041` — go_production_binary_debugging (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not rely exclusively on compiler-aided static or dynamic concurrency detectors to pinpoint Go concurrency bugs in production or mixed-language (Go plus external non-Go libraries) binaries.
- **WHEN:** Diagnosing goroutine/channel concurrency bugs in production environments lacking source code for the application or external libraries, or in polyglot programs mixing Go with other languages.
- **WHY:** Compiler-instrumented Go detectors require full source availability and recompilation of all components and only support pure Go codebases, rendering them inapplicable to closed-source production deployments and hybrid binaries.
- **PROOF:** In "BinGo: Pinpointing Concurrency Bugs in Go via Binary Analysis", dynamic binary analysis correlated with Go goroutine and channel semantics identified concurrency bugs in real applications with zero false positives and moderate overhead without source code, recompilation, or runtime modification. ([source](http://arxiv.org/abs/2201.06753v2))

### `PROG-064` — postgresql_character_encodings (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT default to SQL_ASCII as the first choice even when ingesting unlabelled mixed-encoding inputs such as IRC channel logs or non-MIME-compliant emails.
- **WHEN:** When designing PostgreSQL storage for legacy or unlabelled byte streams with mixed or unknown character encodings.
- **WHY:** Using SQL_ASCII mixes arbitrary byte sequences inside text fields without encoding boundaries; storing raw bytes in bytea preserves binary payloads without false text conversion semantics, or autodetecting UTF8 while assuming non-UTF8 bytes belong to a specific fallback encoding like WIN1252 enforces deterministic decoding.
- **PROOF:** PostgreSQL 'Don't Do This' wiki explicitly advises using bytea or UTF8 autodetection with a specific fallback such as WIN1252 before considering SQL_ASCII as a last resort. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-071` — postgresql_plpgsql_migration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT port temporary-table-based intermediate result patterns directly from other database systems as the default in PostgreSQL functions.
- **WHEN:** When migrating stored procedures from other RDBMSs or returning small/short-lived intermediate result sets from PL/pgSQL functions.
- **WHY:** Other database systems implement temporary tables with different storage and performance characteristics, whereas PostgreSQL incurs full table DDL and DML overhead for creation, population, and deletion; subqueries, WITH CTEs, RETURN QUERY, and PL/pgSQL composite-type arrays avoid catalog churn and DDL overhead.
- **PROOF:** PostgreSQL 'Don't Do This' wiki highlights cross-database migration traps and recommends replacing temporary-table-and-return functions with RETURNS TABLE + RETURN QUERY, WITH CTEs, subqueries, or arrays of composite types. ([source](https://wiki.postgresql.org/wiki/Don%27t_Do_This))

### `PROG-100` — software_maintenance_bug_localization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume database access bugs share the same modified-file footprint in bug-fixing commits as non-database application bugs.
- **WHEN:** When building or applying bug localization, code-review routing, or defect-prediction heuristics calibrated on general non-database commits in RDBMS-backed Java codebases.
- **WHY:** Although reported bug counts trend similarly, fixes for database access defects span distinct SQL, schema, configuration, and DB-API files rather than general business-logic files, causing general localization heuristics to mispredict fix locations.
- **PROOF:** Manual analysis of bug reports and commit histories for 423 database access bugs across seven Java applications in "An Empirical Study on the Characteristics of Database Access Bugs in Java Applications" found that DB and non-DB access bugs follow similar reporting trends but touch different sets of modified files in bug-fixing commits. ([source](http://arxiv.org/abs/2405.15008v1))

### `PROG-104` — sql_query_engines (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT patch a SQL dispatch-handler bug (in argument extraction, type checking, or permission validation) in a DBMS without systematically auditing and fixing syntactic sibling handlers that share the same implementation pattern.
- **WHEN:** Fixing parser or executor bugs in grammar-driven SQL DBMSs (such as MariaDB, MySQL, OceanBase, or CockroachDB).
- **WHY:** DBMSs implement distinct SQL constructs through grammar-driven dispatch handlers that share common patterns for argument extraction, type checking, and permission validation; hardening only the handler exercised by a single bug report leaves identical semantic flaws unpatched in syntactic sibling handlers.
- **PROOF:** In "Fix One, Miss Another: Leveraging Historical Bug Fixes to Uncover Residual Bugs in Database Systems" (arXiv:2611.07739v1), projecting historical bug-fix trigger profiles onto syntactic siblings via Reaper across MariaDB, MySQL, OceanBase, and CockroachDB uncovered 61 previously unknown sibling bugs (57 confirmed by developers, 13 fixed). ([source](http://arxiv.org/abs/2611.07739v1))

### `PROG-105` — sql_query_engines (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT validate mutated sibling-handler DBMS test outputs using naive behavioral checks without a fix-derived validation profile and staged validation.
- **WHEN:** Automated grammar-guided test mutation to detect residual sibling bugs across complex SQL DBMSs.
- **WHY:** Complex DBMS semantics produce legitimate behavioral variations under mutated sibling SQL constructs; without a validation profile capturing the exact semantic evidence that separates buggy from valid behavior and staged filtering, automated testing produces excessive false positives.
- **PROOF:** In "Fix One, Miss Another: Leveraging Historical Bug Fixes to Uncover Residual Bugs in Database Systems" (arXiv:2611.07739v1), Reaper uses an inferred validation profile combined with staged validation specifically to reduce false positives caused by complex DBMS behavior, achieving 57 developer confirmations out of 61 reported bugs. ([source](http://arxiv.org/abs/2611.07739v1))

### `PROG-108` — systems-programming (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER send latency-critical production traffic to an unwarmed JVM or let transaction-path classes load lazily or evict from perm generation.
- **WHEN:** When running low-latency Java transaction flows on a Hotspot JVM.
- **WHY:** Hotspot interprets bytecode until ~10,000 observations trigger server JIT compilation, and classloading performs sequential disk I/O; cold execution or class eviction from perm generation stalls hot transactions on interpretation and synchronous disk reads.
- **PROOF:** Warm up your JVM. Bytecode starts starts off being interpreted for Hotspot and then gets compiled on the server after 10K observations... Classloading is a sequential process that involves IO to disk. Make sure all the classes for your main transaction flows are loaded upfront and that they never get evicted from the perm generation. ([source](https://softwareengineering.stackexchange.com/a/142901))

### `PROG-109` — systems-programming (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run hard low-latency services on a hypervisor or oversubscribe runnable threads beyond physical CPU cores without core pinning.
- **WHEN:** When building low-latency systems where CPU cache residency and scheduling determinism govern tail latency.
- **WHY:** Hypervisor virtualization and thread oversubscription force OS preemption, context switches, and CPU cache misses—the single largest latency cost—so runnable threads must have dedicated physical cores pinned with taskset or numactl.
- **PROOF:** If you need low-latency don't run on a hypervisor. Ensure you have sufficient cores for all threads that need to be in the runnable state. Cache misses are your biggest cost to performance. Use algorithms that are cache friendly and set affinity to processor cores either with taskset or numactl ([source](https://softwareengineering.stackexchange.com/a/142901))

### `PROG-114` — zkvm_fuzzing_and_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT test zkVM constraint systems solely using honest prover executions without active fault injection and metamorphic equivalence checks.
- **WHEN:** Automated testing and bug-hunting in zkVM execution logic and arithmetic constraint systems.
- **WHY:** Honest prover runs naturally satisfy intended execution invariants and therefore fail to exercise under-constrained witness states; without fault injection to mimic a malicious or buggy prover, overly weak constraints that break soundness remain undetected.
- **PROOF:** "Arguzz: Testing zkVMs for Soundness and Completeness Bugs" combines semantically equivalent program pairs merged into a single Rust program with known output (metamorphic testing) and active VM fault injection to expose overly weak constraints across RISC Zero, Nexus, Jolt, SP1, OpenVM, and Pico. ([source](http://arxiv.org/abs/2509.10819v1))

### `PROG-324` — silent_disk_corruption_detection (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit application-level end-to-end checksums on stored data based on vendor datasheet bit-error rates.
- **WHEN:** Designing long-lived storage or stateful file formats where silent data corruption on disk cannot be tolerated.
- **WHY:** Real-world disks can silently corrupt data at rates roughly five million times higher than claimed in vendor datasheets, and mainstream filesystems like ext3 perform minimal consistency checking, leaving bit-rot undetected until data is already lost.
- **PROOF:** Dan Luu (Deconstruct 2019 'Files are fraught with peril') citing empirical disk corruption rates 5,000,000x above datasheet specs alongside weak filesystem checks. ([source](https://danluu.com/deconstruct-files/))

### `PROG-325` — ci_flaky_test_retries (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT configure `@flaky` or CI test-retry decorators to pass a test suite if any single retry succeeds.
- **WHEN:** When handling intermittent or nondeterministic test failures in Python or large-scale infrastructure CI pipelines.
- **WHY:** Marking a test green whenever one of multiple retries passes masks real race conditions and regressions, lulling engineers into trusting a suite that ships broken storage and infrastructure code.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) documents Python-using SF Bay Area unicorns and storage infrastructure companies using `@flaky` in pass-if-any-passes mode while co-workers falsely assumed it failed if any run failed. ([source](https://danluu.com/wat/))

### `PROG-349` — unix_time_leap_seconds (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume Unix timestamps advance monotonically without leap-second discontinuities or that every UTC day equals exactly 86,400 Unix seconds.
- **WHEN:** When computing exact elapsed durations, monotonic ordering, or day boundaries directly from Unix epoch seconds in distributed or timing-critical systems.
- **WHY:** Because Unix time steps or smears across leap seconds rather than tracking pure SI seconds, naive 86,400-second day math or monotonicity assumptions produce off-by-one-second errors, duplicate timestamps, or broken ordering during leap-second events.
- **PROOF:** Alex Chan's 'Falsehoods about Unix Time' ('Mind the leap second!') detailing how Unix time interacts with leap seconds. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-359` — biometric_identity_uniqueness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER treat fingerprints or single biometric scans as globally unique, collision-free primary identifiers for human identity.
- **WHEN:** Designing authentication, deduplication, or identity-keying systems backed by fingerprint biometric data.
- **WHY:** Fingerprints are not strictly unique across human populations, so keying identity records or uniqueness constraints on a fingerprint causes false collisions, account lockouts, and misattributed user records.
- **PROOF:** Kevin Deldycke's awesome-falsehood Human Identity section citing Terence Eden's "Falsehoods about Biometrics" (shkspr.mobi) proving fingerprints are not unique. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-362` — sentinel_string_name_handling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER conflate the literal surname string "Null" (or other sentinel tokens) in a personal name field with an empty or missing database value.
- **WHEN:** Parsing CSV/JSON payloads, validating web forms, or serializing personal names across APIs and database layers.
- **WHY:** Real people carry the legal surname "Null", and systems that coerce unquoted `"Null"` strings into database `NULL` or empty values erase their records, crash validation, or block them from essential services.
- **PROOF:** Kevin Deldycke's awesome-falsehood Human Identity section citing Wired's "Hello, I'm Mr. Null. My Name Makes Me Invisible to Computers" real-world case study. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-364` — unicode_non_latin_assumptions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER extrapolate Latin-1 assumptions about case mapping, code-point semantics, or character-count parity to non-Latin scripts.
- **WHEN:** Implementing case folding, length validation, sorting, or text normalization across multilingual Unicode inputs.
- **WHY:** Non-Latin scripts violate Latin-1 assumptions regarding 1:1 code-point-to-character mapping, reversible case changes, and byte-length bounds, causing broken comparisons, truncated strings, and mojibake.
- **PROOF:** Kevin Deldycke's awesome-falsehood Internationalization section citing Manish Goregaokar ("Breaking Our Latin-1 Assumptions", "Let's Stop Ascribing Meaning to Code Points") and "Unicode misconceptions". ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-389` — nfs_remote_filesystem_reliability (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat NFS- or SMB-mounted remote files as interchangeable with local files for critical daemon lookups like per-user '.forward' mail files.
- **WHEN:** When placing user home directories on NFS/SMB shares while automated services such as mail delivery daemons read user configuration files on arrival.
- **WHY:** The remote-as-local file abstraction leaks whenever the network lags or the NFS server goes down; during an outage, the mail daemon cannot find the '.forward' file and silently drops incoming messages on the floor instead of forwarding them.
- **PROOF:** Joel Spolsky in 'The Law of Leaky Abstractions', describing Unix sysadmins mounting home directories over NFS where an NFS outage hides users' '.forward' files and causes incoming email messages to be dropped on the floor. ([source](https://www.joelonsoftware.com/2002/11/11/the-law-of-leaky-abstractions/))

### `PROG-419` — static_analyzer_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT set USES_PYTHON_AST=True on a security analyzer that still relies on windowed or Unicode-normalized lexical text views.
- **WHEN:** When combining Python AST inspection (such as constructed-path or reflection checks) with lexical scanning across normalized or windowed views in a shared runner pipeline.
- **WHY:** Opting into USES_PYTHON_AST suppresses the runner's windowed and normalized security text views, silently blinding lexical rules to obfuscated or chunked strings; staying lexical and consulting the runner's shared AST cache via a scan-scoped ContextVar preserves both without reparsing.
- **PROOF:** src/skillspector/nodes/analyzers/static_patterns_privilege_escalation.py documents that it intentionally stays lexical (omitting USES_PYTHON_AST) so windowed and normalized views keep running, instead reading the runner's shared Python AST cache through _scan_python_ast_cache_key (ContextVar), matching static_patterns_system_prompt_leakage.py. ([source](https://github.com/NVIDIA/SkillSpector/blob/main/src/skillspector/nodes/analyzers/static_patterns_privilege_escalation.py))

### `PROG-420` — datetime_timezones (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume historical local timestamps or their epoch differences remain invariant across software and timezone-database upgrades.
- **WHEN:** When subtracting historical epoch timestamps or comparing pre-standardization local date-times across software versions.
- **WHY:** Historical timezone definitions are irregular and updated software/tzdb versions retroactively reinterpret historical local dates, producing unexpected millisecond deltas when subtracting nearby timestamps such as in 1927.
- **PROOF:** readme.zh.md (日期和时间 section): cites the Stack Overflow 1927 epoch-millisecond subtraction anomaly involving complex historical timezones and retroactive reinterpretation of historical dates by newer software versions. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.zh.md))

### `PROG-422` — time_standards (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER equate Unix timestamps with a continuous count of SI seconds or ignore the tradeoffs between UT1, TAI, and UTC.
- **WHEN:** When computing exact elapsed durations, physical/astronomical timing, or cross-day intervals using Unix timestamps.
- **WHY:** UTC inserts leap seconds to stay synchronized with Earth rotation, whereas TAI preserves continuous SI seconds and UT1 tracks solar time; Unix time obscures leap seconds, breaking duration math.
- **PROOF:** readme.zh.md (日期和时间 section) & readme.md (Dates and Time section): cite 'Falsehoods about Unix Time - Mind the leap second!' and '如何在 UT1、TAI 和 UTC 之间进行选择' contrasting SI seconds, Earth rotation sync, and leap-second avoidance. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.zh.md))

### `PROG-426` — unicode_text_processing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ascribe user-perceived character boundaries, fixed string lengths, or 1:1 case mappings to raw Unicode code points.
- **WHEN:** When slicing strings, enforcing character limits, normalizing case, or validating text outside ASCII and Latin-1.
- **WHY:** Unicode code points do not map 1:1 to user-perceived characters or string length, and non-Latin-1 scripts violate naive assumptions about encoding boundaries and reversible uppercase/lowercase transformations.
- **PROOF:** readme.md (Internationalization section): cites 'Let's Stop Ascribing Meaning to Code Points', 'Unicode misconceptions' (on case, encodings, string length), and 'Breaking Our Latin-1 Assumptions'. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.md))

### `PROG-433` — synchronous_identity_gating (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER gate stateless catalog browsing behind synchronous, multi-agency identity-proofing and external database handshakes at account creation
- **WHEN:** Designing public intake portals that combine high-concurrency read browsing with external KYC, credit-bureau, or tax-eligibility verification
- **WHY:** Coupling read-heavy anonymous discovery to stateful, rate-limited third-party RPCs turns the slowest external identity dependency into a global availability choke point that exhausts connection pools and blocks even casual browsing.
- **PROOF:** Healthcare.gov's Oct 1, 2013 launch required creating an account via synchronous Federal Data Services Hub calls to SSA, IRS, and Experian before browsing plans; at 5x tested load in hour two, IDV handshakes backed up and crashed registration until the Tech Surge decoupled browsing from auth. ([source](https://aiinstitute.hbs.edu/platform-rctom/submission/the-failed-launch-of-www-healthcare-gov/))

### `PROG-443` — abuse_and_trust_safety (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch an unlimited forms and unlimited responses free SaaS tier without automated phishing/spam detection and a human false-positive appeals workflow
- **WHEN:** Using an uncapped free tier on form builders, link shorteners, or hosted web-page generators as a viral PLG wedge
- **WHY:** Uncapped free hosted forms immediately attract credential-harvesting phishers and spammers that threaten domain reputation, while over-aggressive automated classifiers inevitably lock legitimate users out of active forms unless paired with field restrictions and fast review queues.
- **PROOF:** Starter Story founder Abhishek Chakravarty launched Youform ($10K-$11K/mo) with unlimited free forms and responses to undercut Typeform, requiring third-party automated abuse scanning (TypeSafe AI) and strict bans on password/financial fields—which still produces mistaken legitimate-user account locks needing manual support review. ([source](https://www.youtube.com/watch?v=_KaFS4Dxs5k))

### `PROG-446` — data_architecture_sync (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER ship a local-only mobile database paired with heavy one-time lifetime plans without designing a migration path for paid cross-device cloud sync.
- **WHEN:** When choosing between local-first storage and backend accounts while pricing a consumer mobile tracker with both subscriptions and lifetime unlocks.
- **WHY:** Once users accumulate multi-year histories on-device, retrofitting cloud sync risks corrupting or overwriting historical records, while lifetime-deal buyers aggressively resist paying new recurring fees required to cover backend server costs.
- **PROOF:** Sebastian Röhl built HabitKit entirely local-only with a lifetime tier to avoid early server costs; as HabitKit scaled to $15K-$50K+/month, adding cross-device sync without breaking multi-year user histories became a high-stress architectural trap because lifetime users resist recurring cloud paywalls. ([source](https://www.youtube.com/watch?v=gpn1jEoWT4A))

### `PROG-449` — serverless_compute_limits (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deploy custom Python video-rendering pipelines onto AWS Lambda or FaaS runtimes with hard 15-minute execution caps
- **WHEN:** When migrating custom FFmpeg/Python video-rendering workloads off third-party media APIs onto serverless infrastructure.
- **WHY:** Heavier multi-clip or longer AI video renders exceed AWS Lambda's immutable 15-minute cutoff and constrained CPU/RAM limits, causing mid-job failures and dropped renders under concurrent user load.
- **PROOF:** Jacob Seeger (Faceless.video) evaluated AWS Lambda after rewriting his video-generation pipeline in Python, hit Lambda's 15-minute timeout and tight CPU/memory ceilings on heavier rendering workloads, and migrated to containerized RunPod Serverless workers via Docker. ([source](https://www.youtube.com/watch?v=x9TUDb4sLE0))

### `PROG-002` — build_systems_perl_dependencies (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not run OpenSSL 1.1.0+ (post-`refactor-build`) MinGW builds in CI environments using only the Perl core packages that sufficed for OpenSSL 1.0.2 or 1.1.0-pre1/2.
- **WHEN:** When configuring or building OpenSSL after the `refactor-build` changes on MinGW / Windows CI (e.g., AppVeyor).
- **WHY:** The refactored OpenSSL build system invokes `util/dofile.pl` during configuration, which requires the non-core `Text::Template` Perl module (`Text/Template.pm`), causing a fatal `BEGIN` compilation abort if it is absent from `@INC`.
- **PROOF:** GitHub issue openssl/openssl#625 ("mingw after refactor-build: misc issues", AppVeyor build `harbour-deps` 1.0.380) shows MinGW configuration that succeeded on 1.0.2 and 1.1.0-pre1/2 immediately aborting at `util/dofile.pl` line 45 (`parent.pm` line 20) with `Can't locate Text/Template.pm in @INC`. ([source](https://github.com/openssl/openssl/issues/625))

### `PROG-003` — c_toolchain_portability (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not assume GCC compiler semantics or native Linux syscall availability when porting OpenSSL/C build targets to NonStop NSX/NSE.
- **WHEN:** When authoring platform configurations (`Configurations/*.conf`) or C source extensions for OpenSSL on NonStop NSX/NSE.
- **WHY:** NonStop builds invoke a `c99` compiler rather than `gcc` (breaking GCC-specific flags/extensions) and lack direct Linux syscall/libc parity unless explicit FLOSS method redirects are wired into the port.
- **PROOF:** GitHub issue openssl/openssl#5087 notes that `Configurations/x-nonstop.conf` for NonStop NSX and NSE deviates from standard OpenSSL targets by compiling under `c99` rather than `gcc` and requiring platform FLOSS method redirects to emulate Linux behavior. ([source](https://github.com/openssl/openssl/issues/5087))

### `PROG-010` — database_backup_recovery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT rely solely on Firebird's standard gbak utility for backup when partial database corruption may require single-table backup and recovery.
- **WHEN:** Designing backup and disaster-recovery procedures for Firebird relational databases vulnerable to partial database corruption.
- **WHY:** Firebird's standard gbak utility does not support backing up or restoring individual database tables, blocking selective table-level extraction and recovery when a database becomes partially corrupted.
- **PROOF:** In "Firebird Database Backup by Serialized Database Table Dump" (arXiv:cs/0702075v1), the fb_dump/fb_load utility (retrieving tables via kinterbasdb and serializing with Python's marshal module) explicitly addresses gbak's inability to back up and restore single database tables for corrupted-database recovery. ([source](http://arxiv.org/abs/cs/0702075v1))

### `PROG-011` — database_backup_recovery (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT store Firebird database recovery dumps exclusively in gbak's compressed backup format when maximum resilience against backup-stream corruption is required.
- **WHEN:** Archiving Firebird database backups for long-term resilience against file or stream corruption.
- **WHY:** gbak's compressed backup encoding is less resilient to corruption than uncompressed text-coded per-table serialization (such as marshal-encoded table dumps), increasing data-loss risk if the backup artifact suffers partial damage.
- **PROOF:** In "Firebird Database Backup by Serialized Database Table Dump" (arXiv:cs/0702075v1), the text-coded serialization output produced by Python's marshal module in fb_dump/fb_load is shown to be more resilient against corruption than gbak's compressed text backup format. ([source](http://arxiv.org/abs/cs/0702075v1))

### `PROG-040` — go_dependency_management_grpc (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not run `go get google.golang.org/grpc@latest` or upgrade `google.golang.org/grpc` to `v1.30.0` in Go modules that depend on `go.etcd.io/etcd/v3/clientv3/naming`.
- **WHEN:** Updating gRPC dependencies via Go modules in services importing `go.etcd.io/etcd/v3/clientv3/naming`.
- **WHY:** `grpc-go` PR #3314 deleted the previously deprecated `google.golang.org/grpc/naming` package in `v1.30.0`, causing `go mod tidy` and compilation of etcd `clientv3/naming` dependents to fail with missing-package errors.
- **PROOF:** GitHub issue etcd-io/etcd#12124 (referencing `grpc/grpc-go#3314`): running `go get google.golang.org/grpc@latest` (resolving `v1.30.0`) followed by `go mod tidy` failed because `go.etcd.io/etcd/v3/clientv3/naming` imports `google.golang.org/grpc/naming`, which `grpc-go` removed in `v1.30.0` in favor of `google.golang.org/grpc/resolver`. ([source](https://github.com/etcd-io/etcd/issues/12124))

### `PROG-363` — unicode_grapheme_substring_slicing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER slice, index, or measure string lengths by raw code units or code points when manipulating internationalized Unicode text.
- **WHEN:** Truncating, indexing, calculating display widths, or running substring operations on user-facing Unicode text.
- **WHY:** Unicode text involves normalization forms, ligatures, surrogate pairs, variable character widths, and multi-code-point grapheme clusters, so slicing by raw code units or code points splits characters mid-cluster and corrupts rendering.
- **PROOF:** Kevin Deldycke's awesome-falsehood Internationalization section citing "Falsehoods about text" (wiesmann.codiferes.net) on surrogate pairs, ligatures, and grapheme clusters. ([source](https://github.com/kdeldycke/awesome-falsehood))

## Tier A — Empirical Failure Modes & Postmortems (121)

### `PROG-265` — js_prototype_constructor_rce (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow untrusted or user-controlled keys in bracket property lookups (obj[key]) even on primitive strings without blocking "constructor".
- **WHEN:** Evaluating dynamic property chains like val[key1][key2](payload) on JavaScript objects or primitives in expression evaluators or template sandboxes.
- **WHY:** Object.prototype.constructor (ECMA-262 19.1.3.1) returns the instance's constructor (e.g., String for a string primitive), and reading .constructor on String returns the global Function constructor, so c[c][c]('...')() compiles and executes arbitrary code strings.
- **PROOF:** wtfjs "A constructor property" example: const c = "constructor"; c[c][c]('console.log("WTF?")')() logs WTF? via String -> Function (ECMA-262 19.1.3.1). ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-427` — concurrency_memory_models (`DIAMOND-S3` · `SPEC` · `CODE-PROVABLE:lean4_math`)
- **DON'T:** NEVER base concurrent synchronization or lock-free correctness proofs on informal mental models of CPU cache behavior.
- **WHEN:** When designing multi-threaded data structures, lock-free algorithms, or diagnosing memory visibility bugs.
- **WHY:** Misconceptions about how CPU caches behave and synchronize across cores lead to false correctness assertions and subtle race conditions under real concurrent execution.
- **PROOF:** readme.md (Software Engineering section): cites 'Myths about CPU Caches' noting misconceptions about caches lead to false assertions, especially regarding concurrency and race conditions. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.md))

### `PROG-127` — distributed-databases (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:sql_db_repro`)
- **DON'T:** DO NOT use unfiltered conditional puts (CPut) during schema-change backfills without first filtering out keys that are already present.
- **WHEN:** During online SQL schema-change backfills in a distributed KV database (such as CockroachDB's sql/backfill.go) writing into key ranges where valid target keys may already exist.
- **WHY:** CPut enforces a conditional write check rather than acting as an idempotent overwrite; when the backfill encounters an already-written-and-correct key that was not filtered out beforehand, the CPut fails to write to it and breaks the backfill.
- **PROOF:** CockroachDB issue #5817 documents that using CPut in sql/backfill.go without filtering out already-present keys causes schema-change backfills to fail whenever they encounter an already-written-and-correct key. ([source](https://github.com/cockroachdb/cockroach/issues/5817))

### `PROG-168` — bash_interactive_history_expansion (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER leave exclamation marks unescaped or rely on backslash-escaping \! inside double quotes in interactive Bash.
- **WHEN:** When running interactive Bash shells with default histexpand enabled, especially prior to Bash 4.3 or before parens/quotes.
- **WHY:** Interactive Bash enables csh-style history expansion on ! even inside double quotes, causing event-not-found errors or unintended substitutions, while backslash-escaping as \! inside double quotes preserves a literal backslash in the string.
- **PROOF:** BashPitfalls: `echo "Hello World!"` throws `bash: !": event not found` prior to Bash 4.3, `echo "hi\!"` outputs `hi\!`, and even in Bash 4.3+ `echo "Hello, World!(and the rest of the Universe)"` and `echo "foo!'bar'"` trigger history expansion unless `set +H` is set. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-199` — bash_unset_function_fallback (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER call unset on a variable name without passing the -v flag when only variable removal is intended.
- **WHEN:** When unsetting variables or array elements in scripts where the target variable might not exist and a shell function with the same name may be defined.
- **WHY:** Without -v, if the specified variable does not exist, unset falls back to searching for and deleting a shell function of the same name instead of being a no-op; relying on [...] in array syntax to block function unsetting in Bash is undocumented behavior.
- **PROOF:** BashPitfalls ("unset a[0]"): advises unset -v 'a[0]' because omitting -v causes unset to remove a matching shell function when the variable does not exist, and bash's [...] exception is undocumented. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-207` — cpython_id_memory_address_reuse (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER compare id() or default object hash() values of sequentially created temporary expressions like 'id(Cls()) == id(Cls())' to assert distinct instances.
- **WHEN:** Calling id() or hash() inline on ephemeral objects whose lifetimes end before the next temporary object is allocated in CPython.
- **WHY:** An object's id() in CPython is its memory address and is only unique over that object's lifetime; in 'id(WTF()) == id(WTF())', the first temporary instance is destroyed via __del__ immediately after id() returns, freeing its memory address for immediate reuse by the second WTF() allocation.
- **PROOF:** wtfpython example "Deep down, we're all the same": WTF() is WTF() returns False (both alive simultaneously: I, I, D, D), whereas id(WTF()) == id(WTF()) and hash(WTF()) == hash(WTF()) both return True (I, D, I, D). ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-223` — python_tuple_inplace_iadd_partial_mutation (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER use in-place augmented assignment (`+=`) on a mutable element stored inside a Python `tuple`, even inside a `try/except TypeError` block.
- **WHEN:** Updating a mutable object (such as a `list`) referenced at an index of an immutable `tuple` via `t[i] += val`.
- **WHY:** `t[i] += val` executes in two distinct steps: first calling `__iadd__` to mutate the referenced mutable object in place, and then attempting tuple item assignment `t[i] = result`. Although the tuple assignment raises `TypeError: 'tuple' object does not support item assignment`, the underlying list has already been permanently mutated before the exception fires.
- **PROOF:** wtfpython 'Mutating the immutable!' & Python 3 FAQ: executing `another_tuple[2] += [99, 999]` on `([1, 2], [3, 4], [5, 6])` raises `TypeError` yet mutates `another_tuple` to `([1, 2], [3, 4], [5, 6, 99, 999])`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-224` — python_except_as_deletes_outer_var (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT reuse an existing variable name from the enclosing scope as the `except Exception as <name>:` target in Python 3.
- **WHEN:** Catching exceptions with `except E as e:` inside a module or function scope where `e` is already bound and used afterward.
- **WHY:** In Python 3, `except E as N:` is translated with an implicit `finally: del N` at the end of the `except` block to break reference cycles between exception tracebacks and stack frames. Because `try/except` blocks do not introduce a separate scope, exiting the `except` clause unconditionally deletes `N` from the enclosing namespace, causing `NameError` or `UnboundLocalError` on later reads.
- **PROOF:** wtfpython 'The disappearing variable from outer scope' & Python 3 compound_stmts docs: setting `e = 7` before `try: raise Exception() except Exception as e: pass` makes `print(e)` raise `NameError: name 'e' is not defined`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-226` — python_chained_assignment_circular_ref (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT use chained assignment where a later target indexes into a variable assigned by an earlier target (e.g., `a, b = a[b] = {}, 5`).
- **WHEN:** Writing multi-target chained assignments `(target_list =)+ expr` in Python involving mutable containers.
- **WHY:** Python evaluates the RHS expression once and unpacks/assigns the resulting object reference to target lists strictly from left to right. Thus `a` and `b` are bound first to `{}` and `5`, and `a[b]` then mutates the newly bound `a` to reference `({}, 5)`, silently creating a self-referential circular structure (`a[b][0] is a`) instead of raising an error or assigning independent values.
- **PROOF:** wtfpython 'Let's see if you can guess this?': `a, b = a[b] = {}, 5` produces `{5: ({...}, 5)}` where `a[b][0] is a` is `True`, and `some_list = some_list[0] = [0]` produces `[[...]]`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-232` — python_zip_iterator_consumes_extra_element (`DIAMOND-S3` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER pass a partially consumed or reusable Python iterator before a shorter iterable in `zip(it, shorter)`.
- **WHEN:** Zipping a stateful iterator with multiple sequential shorter iterables to partition or consume chunks of the iterator.
- **WHY:** On each tuple step, `zip` calls `next()` on its iterable arguments strictly left to right and immediately returns upon hitting `StopIteration` on any iterable, discarding any values already fetched from earlier iterables in that step. Placing `numbers_iter` before `first_three` consumes one extra item from `numbers_iter` when `first_three` exhausts, silently losing that element from subsequent reads.
- **PROOF:** wtfpython 'Lossy zip of iterators': `list(zip(numbers_iter, first_three))` followed by `list(zip(numbers_iter, remaining))` on `range(7)` yields `[(0, 0), (1, 1), (2, 2)]` and `[(4, 3), (5, 4), (6, 5)]`, permanently losing element `3`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-347` — cldr_currency_date_ranges (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a country's or territory's currency validity date ranges are mutually exclusive and non-overlapping in historical or current lookups.
- **WHEN:** When mapping a country code and transaction timestamp to a single active ISO currency via CLDR or financial reference tables.
- **WHY:** Revolts, invasions, constitutional changes, and phased currency transitions create overlapping legal tender windows, causing single-currency uniqueness assumptions or date-range lookups to crash or pick the wrong currency.
- **PROOF:** Unicode CLDR `supplementalData.xml` currency definitions showing overlapping currency validity date ranges caused by revolts, invasions, new constitutions, and slow planned adoption. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-351` — civil_time_utc_storage (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT blindly store all timestamps exclusively in UTC as a universal solution for civil, recurring, or future scheduled events.
- **WHEN:** When persisting future appointments, recurring local schedules, or civil dates across regions whose governments may alter DST or timezone rules.
- **WHY:** If a country changes its UTC offset or DST schedule after an event is persisted only in UTC, converting that stored instant back to local time shifts the appointment by an hour or more relative to the user's intended wall-clock time.
- **PROOF:** Jon Skeet's 'Storing UTC is not a silver bullet' and Zach Holman's 'UTC is Enough for everyone, right?' detailing production edge cases where UTC-only storage fails. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-398` — feature_roi_estimation (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT justify building speculative features early on 'it is cheaper now' claims without pricing in delay cost and the >= 2/3 odds the feature fails.
- **WHEN:** Debating whether to bundle a future capability into an active component refactor to supposedly save duplicate engineering effort later.
- **WHY:** Empirical product data shows at least two-thirds of carefully planned features fail to improve target metrics; ignoring that failure probability plus the lost revenue from delaying today's release makes speculative 'build now' math systematically wrong.
- **PROOF:** Martin Fowler in 'Yagni' citing Kohavi et al.'s Microsoft study finding that even with careful up-front analysis, only 1/3 of deployed features improved the metrics they were designed to improve. ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-438` — safety_critical_triage_and_incentive_distortion (`DIAMOND-S3` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER tie commercial penalty clauses or internal regulatory-review reporting lines to software-behavior classifications that incentivize hiding failure modes from operator manuals
- **WHEN:** When designing safety-critical control software that alters handling characteristics while claiming backward-compatible operator qualification
- **WHY:** Commercial penalties and conflicted self-certification incentives cause management to override test-pilot failure data, omit system descriptions from flight manuals, and leave operators unable to diagnose runaway single-sensor actuation.
- **PROOF:** U.S. House Transportation Committee 245-page Report on Boeing 737 MAX (2020, Time): Boeing's $1M-per-aircraft simulator-training penalty with Southwest, 39% of FAA-deputized Boeing Authorized Representatives reporting 'undue pressure', downgrading a 2012 >10s test-pilot reaction ('catastrophic') to 4s assumptions, and omitting MCAS from manuals preceded Lion Air 610 (Oct 2018) and Ethiopian 302 (Mar 2019) crashes killing 346 people. ([source](https://time.com/5889376/boeing-737-max-house-report/))

### `PROG-322` — storage_abstraction_portability (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:tla_dst_chaos`)
- **DON'T:** NEVER assume the OS kernel's file API hides behavioral differences across filesystems for storage or file-syncing applications.
- **WHEN:** Choosing which filesystems to officially support for data-critical desktop, sync, or storage software on Linux.
- **WHY:** File API semantics are a leaky abstraction with radically different atomicity, ordering, and error behaviors across ext2, ext3, ext4, btrfs, and xfs; supporting arbitrary filesystems multiplies silent corruption modes, forcing teams like Dropbox to restrict Linux support to ext4.
- **PROOF:** Dan Luu (Deconstruct 2019 'Files are fraught with peril') analyzing Dropbox dropping support for all Linux filesystems except ext4. ([source](https://danluu.com/deconstruct-files/))

### `PROG-405` — async_fiber_stack_guards (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER reset or allocate a fresh stack-depth limit upon nested re-entry into an already executing async fiber.
- **WHEN:** Enforcing guest stack bounds across host-guest-host reentrant calls running on fixed-size async fibers.
- **WHY:** Granting a fresh stack limit on nested re-entry ignores the stack space already consumed by outer frames on the same fiber, allowing a guest to blow past the fiber guard page and abort the host process.
- **PROOF:** RUSTSEC-2026-0691 (GHSA-gcf4-4grr-pjg8) in wasmtime ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0691.md))

### `PROG-406` — async_fiber_stack_guards (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER cache a thread stack limit across work-stealing async suspension or cross-thread re-entry into a sandboxed store.
- **WHEN:** Executing stack-checked guest code inside multi-threaded async runtimes where tasks migrate between OS threads.
- **WHY:** Each OS thread has a distinct stack base and remaining capacity; resuming with a stale stack limit from the prior thread causes stack-overflow checks to miscompare against the current thread's stack pointer and permits stack overflow.
- **PROOF:** RUSTSEC-2026-0642 (GHSA-6f38-8qp3-g7gf) in wasmtime ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0642.md))

### `PROG-407` — trap_unwinding_invariants (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow a host resource destructor running during guest trap cleanup to swallow or clear the active trap state.
- **WHEN:** Dropping host-managed resources during sandbox unwinding or error teardown paths.
- **WHY:** If a destructor invoked during trap handling catches or suppresses a nested trap or error, control can continue with violated store or guest invariants instead of propagating the trap, letting the guest panic the host.
- **PROOF:** RUSTSEC-2026-0643 (GHSA-68w3-gjjh-vrrc) in wasmtime ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0643.md))

### `PROG-408` — recursive_graph_deallocation (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on compiler-generated recursive Drop implementations for arbitrary-depth guest-defined recursive type graphs.
- **WHEN:** Deallocating AST, IR, or Wasm GC recursive type chains whose nesting depth is controlled by untrusted input.
- **WHY:** An untrusted module with a deeply nested chain of recursive types triggers linear call-stack recursion during Drop, exhausting the host thread stack and crashing the process even when type validation itself is iterative.
- **PROOF:** RUSTSEC-2026-0359 (CVE-2026-119137, GHSA-wjc8-633q-pwxr) in wasmtime ([source](https://github.com/rustsec/advisory-db/blob/main/crates/wasmtime/RUSTSEC-2026-0359.md))

### `PROG-410` — ring_buffer_invariants (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER split ring-buffer `shrink_to` handling solely on `head >= target_cap` and `tail_outside` without handling wrapped buffers where `head < target_cap` and the tail sits inside the target capacity.
- **WHEN:** Reallocating or shrinking a circular buffer in place when elements wrap past the physical end of the allocation.
- **WHY:** If none of the shrink branches match the case where `head < target_cap` yet the wrapped tail occupies indices before `head` inside `target_cap`, the head segment is never shifted left, so truncating capacity drops valid elements and exposes uninitialized ring slots.
- **PROOF:** rust-lang/rust/issues/108453 (`VecDeque::with_capacity(10)` with 3 back pushes, 2 front pushes, and `shrink_to(9)` left `head < target_cap` and `tail_outside == false` unhandled, truncating `10` and reading an undefined `0` byte) ([source](https://github.com/rust-lang/rust/issues/108453))

### `PROG-411` — rust_ffi_error_handling (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER downcast Rust catch_unwind panic payloads solely to &str at an FFI boundary.
- **WHEN:** Translating Rust panics into C-API, Java FFM, Python, or Go error buffers via Box<dyn Any + Send>::downcast_ref.
- **WHY:** Modern Rust panic sites (such as unwrap(), expect(), and format!-based panics) emit owned String payloads rather than &'static str; downcasting only to &str misses every String payload and collapses all diagnostic details into a generic fallback error string.
- **PROOF:** zama-ai/tfhe-rs#3632: tfhe/src/c_api/error.rs panic_payload_to_error only checked downcast_ref::<&str>(), discarding String panic messages as "panic occurred". ([source](https://github.com/zama-ai/tfhe-rs/issues/3632))

### `PROG-415` — io_uring_async_teardown (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER assume synchronous syscall teardown invariants hold for io_uring registered resources shared across worker threads
- **WHEN:** Designing io_uring unregistration or ring-destruction paths while SQEs or user mappings remain active
- **WHY:** Asynchronous completions outlive the syscall invocation boundary, so freeing backing structures on unregister without deferred RCU/VMA-close synchronization leaves dangling kernel pointers.
- **PROOF:** CVE-2024-0582 and CVE-2022-29582 asynchronous lifecycle vs synchronous teardown mismatches in io_uring ([source](https://project-zero.issues.chromium.org/42451653))

### `PROG-416` — arm64_acquire_release (`SCAR-S2` · `SPEC` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER substitute directional smp_wmb() or smp_rmb() where acquire-release mixed load/store ordering is required on ARM64
- **WHEN:** Replacing full barriers with smp_rmb()/smp_wmb() in producer-consumer or lock handoff paths on ARM64
- **WHY:** dmb ishld only orders reads against reads and dmb ishst only orders writes against writes, failing to prevent loads from hoisting above release stores or stores sinking below acquire loads.
- **PROOF:** Linux kernel barrier primitives mapping smp_rmb/smp_wmb to dmb ishld/dmb ishst vs STLR/LDAR for acquire-release ([source](https://kernel-internals.org/arch/arm64/memory-model/))

### `PROG-162` — bash_echo_untrusted_string (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER use echo to print arbitrary or unquoted variables (e.g. echo $foo or echo "$foo")
- **WHEN:** When printing variable contents that may contain spaces, globs, or leading hyphens such as -n
- **WHY:** Unquoted $foo undergoes IFS word splitting and pathname globbing (expanding tokens like *.zip into matching filenames), and even double-quoted echo "$foo" treats values like -n as command-line options instead of literal text; only printf '%s\n' "$foo" prints arbitrary strings safely.
- **PROOF:** Wooledge BashPitfalls ("echo $foo"): var="*.zip" expands to "freenfss.zip lw35nfss.zip" unquoted, and echo treats "-n" in "$foo" as an option ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-172` — bash_export_tilde_and_root_double_slash (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely on tilde expansion inside export/local arguments or concatenate $HOME/path without stripping a trailing slash.
- **WHEN:** When exporting or declaring paths relative to home in portable scripts or when $HOME may equal /.
- **WHY:** Tilde expansion is only guaranteed at word start or directly after = in a pure assignment, so export foo=~/bar fails to expand in non-Bash shells, and naive $HOME/bar yields //bar when $HOME is /, triggering special POSIX double-slash path semantics on some systems.
- **PROOF:** BashPitfalls: `export foo=~/bar` fails tilde expansion in some shells because `export` is not always treated as an assignment, and `"$HOME/bar"` produces `//bar` when `$HOME` is `/` (common for root), requiring `export foo="${HOME%/}/bar"`. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-174` — bash_ps_grep_process_matching (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER identify or kill processes using ps ax | grep <name> or unanchored pgrep/pkill substring matches.
- **WHEN:** When programmatically discovering PIDs or terminating running daemons/services in shell pipelines.
- **WHY:** ps ax | grep <name> races with the grep process itself appearing in the process table, process names can be spoofed or differ (e.g., firefox-bin), and substring matching in pgrep/pkill ssh also matches and kills unrelated processes like sshd.
- **PROOF:** BashPitfalls: `ps ax | grep gedit` spuriously returns `32118 pts/0 R+ 0:00 grep gedit` depending on a race condition, `firefox` runs as `firefox-bin`, and `pgrep/pkill ssh` matches `sshd` processes. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-179` — bash_broken_symlink_existence_check (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER rely solely on [ -e "$path" ] or [[ -e "$path" ]] to test whether a filesystem entry or symlink exists.
- **WHEN:** When checking path existence in directories that may contain dangling/broken symlinks or symlinks into unreadable directories.
- **WHY:** The -e test operator follows symlinks via stat rather than lstat, so when a symlink target is missing or resides in an inaccessible directory, -e returns exit status 1 (does not exist) even though the symlink entry itself exists on disk.
- **PROOF:** BashPitfalls: `[[ -e "$broken_symlink" ]]` returns 1 even though `$broken_symlink` exists because `test` follows symlinks; detecting both regular entries and broken symlinks requires `[[ -e "$broken_symlink" || -L "$broken_symlink" ]]`. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-180` — ed_bre_zero_min_occurrence (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT use zero as the minimum bound in \{0,n\} BRE quantifiers when invoking ed
- **WHEN:** When writing ed scripts or one-liners using POSIX Basic Regular Expression interval syntax \{m,n\}
- **WHY:** Despite POSIX section 5 specifying that BRE accepts 0 as a minimum occurrence count, ed rejects \{0,3\} and fails on the regex, whereas \{1,3\} succeeds.
- **PROOF:** ed file <<<"g/d\{0,3\}/s//e/g" fails while ed file <<<"g/d\{1,3\}/s//e/g" succeeds (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-183` — command_sub_trailing_newline_strip (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on command substitution ($(...) or $(<file)) to preserve trailing newlines verbatim
- **WHEN:** When capturing literal command output or file contents where trailing newline presence or count is significant (e.g., exact paths or binary-safe text)
- **WHY:** All shell command substitution forms (`...`, $(...), $(<file), ${ ...; }) strip every trailing newline character, making it impossible downstream to tell whether or how many trailing newlines originally existed without an explicit sentinel suffix.
- **PROOF:** content=$(<file) and readlink -fn -- "$dir_path" trailing-newline stripping documented in BashPitfalls, requiring printf x / ${x%x} sentinel workaround ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-184` — dot_slash_prefix_glob_collision (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT apply basename patterns like *.* directly to filenames prefixed with ./ for option-injection safety
- **WHEN:** When iterating over ./* to guard commands against leading-hyphen filenames and filtering with pattern matching
- **WHY:** The ./ prefix introduces a literal dot before the slash, so [[ $file != *.* ]] always evaluates false on ./filename regardless of whether the actual filename contains an extension.
- **PROOF:** for file in ./*; do if [[ $file != *.* ]] silently skips every file because ./ matches *.* (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-187` — posix_ifs_field_terminator (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT use IFS-delimited read or read -ra on CSV/colon-delimited lines without appending a trailing delimiter
- **WHEN:** When splitting delimited records where the final field may be empty or the last variable must preserve a single trailing separator
- **WHY:** POSIX mandates IFS acts as a field terminator rather than a separator, so read silently drops a trailing empty field and strips a single trailing separator from the final "rest" variable while leaving multiple trailing separators intact—causing latent bugs.
- **PROOF:** IFS=, read -ra fields <<< "a,b," yields 2 elements ([0]="a" [1]="b"), and echo 'foo:bar:' | { IFS=: read -r f1 rest; } strips the trailing ':' (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-188` — exported_cdpath_script_hijack (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER export CDPATH into the environment (keep it unexported in interactive .bashrc only)
- **WHEN:** When configuring CDPATH in shell startup files on a system that also runs shell scripts
- **WHY:** An exported CDPATH hijacks relative cd calls in child scripts to match remote directories first (running subsequent commands in the wrong directory) and causes cd to print the resolved path to stdout, corrupting command-substitution captures like $(cd some/dir && cmd).
- **PROOF:** export CDPATH=.:~/myProject redirects cd some/dir to ~/myProject/some/dir and pollutes output=$(cd some/dir && some command) with /home/user/some/dir on stdout (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-189` — ifs_save_restore_unset_collapse (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER save and restore IFS with naive OIFS="$IFS"; ...; IFS="$OIFS" without tracking unset state
- **WHEN:** When temporarily overriding IFS in global shell scope where IFS may initially be unset
- **WHY:** Copying $IFS into OIFS turns an unset IFS into a set-but-empty string ""; restoring IFS="" completely disables word splitting instead of reverting to default <space><tab><newline> splitting, silently breaking subsequent unquoted expansions.
- **PROOF:** OIFS="$IFS"; ...; IFS="$OIFS" converts unset IFS into IFS="" (empty), altering word-splitting semantics; requires ${IFS+_${IFS}} prefix check, local IFS, or subshell (BashPitfalls) ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-197` — bash_newline_splitting_gnu_parallel (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT rely on newline-delimited batch runners like default GNU Parallel as a safe drop-in replacement for NUL-delimited xargs -0 on arbitrary paths.
- **WHEN:** When processing user-supplied, GUI-created, or untrusted filesystem paths where filenames are not strictly guaranteed to exclude literal newline characters.
- **WHY:** POSIX filenames permit embedded newline (\n) characters, which occur through ordinary human error as well as malice; any tool that splits input lines on \n breaks a single filename containing a newline into separate invalid path arguments.
- **PROOF:** BashPitfalls ("Using xargs without -0"): documents that GNU Parallel splits on \n by default and breaks on filenames containing newlines, which occur via ordinary human error as well as malice. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-201` — bash_eval_unquoted_locale_date_fields (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT omit inner double quotes around %A or %B date format specifiers inside strings evaluated with eval.
- **WHEN:** When packing multiple date or printf '%(...)T' fields (especially locale-dependent weekday %A or month %B names) into an assignment string passed to eval.
- **WHY:** Weekday and month names produced by %A and %B are locale-dependent and can contain spaces or shell metacharacters in certain locales; without inner quotes around the expanded value, eval performs word splitting or interprets trailing tokens as shell syntax/commands.
- **PROOF:** BashPitfalls ("month=$(date +%m); day=$(date +%d)"): eval "$(date +'... dayname="%A" monthname="%B"')" requires quotes around %A and %B because locale-dependent names can contain spaces or shell-special characters. ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-214` — python_descriptor_bound_method_identity (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER use the 'is' operator to test identity across repeated dot-accesses of an instance method or a @classmethod (e.g., 'obj.method is obj.method').
- **WHEN:** Comparing method references for identity or caching/deduplicating bound methods accessed on an instance or @classmethod descriptors on a class.
- **WHY:** Functions and @classmethod objects implement the descriptor protocol; each attribute access on an instance (or on a class for @classmethod) invokes __get__ and allocates a brand-new bound method wrapper object, so consecutive accesses return equal ('==') but distinct ('is' == False) objects.
- **PROOF:** wtfpython example "Methods equality and identity": SomeClass.classm is SomeClass.classm evaluates to False and o1.method is o1.method evaluates to False, whereas o1.method == o1.method is True. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-215` — python_all_vacuous_and_shallow_truthiness (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER pass unvalidated or nested iterables directly to Python's all() assuming it guards against empty outer sequences or detects deep emptiness.
- **WHEN:** Using all(iterable) as a validation predicate on dynamically constructed lists, nested collections, or potentially empty sequences.
- **WHY:** all() returns True on an empty iterable ('all([]) == True') because the loop never hits a falsy element, and only inspects immediate element truthiness; thus 'all([[]])' is False (single empty list is falsy), while 'all([[[]]])' and deeper nestings evaluate to True because a non-empty list '[[]]' is truthy.
- **PROOF:** wtfpython example "All-true-ation": all([]) evaluates to True, all([[]]) evaluates to False, and all([[[]]]) evaluates to True. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-218` — python_bool_subclass_isinstance_order (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER check `isinstance(x, int)` before `isinstance(x, bool)` when branching on Python primitive types.
- **WHEN:** Writing `if/elif` type-dispatch logic over mixed collections in Python that contain both `int` and `bool` values.
- **WHY:** In Python, `bool` is a subclass of `int` (`issubclass(bool, int)` is `True`), with `True` having integer value `1` and `False` having `0`. Consequently `isinstance(True, int)` and `isinstance(False, int)` both return `True`, trapping boolean elements in the `int` branch so the `elif isinstance(item, bool):` branch is never reached.
- **PROOF:** wtfpython 'What's wrong with booleans?': iterating `[False, 1.0, "some_string", 3, True, [], False]` with `isinstance(item, int)` before `elif isinstance(item, bool)` yields `integers_found_so_far == 4` and `booleans_found_so_far == 0`. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-225` — python_subclass_dict_key_collision (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** DO NOT insert instances of a built-in subclass (e.g., `class Sub(str)`) alongside base-type keys in a `dict` without overriding both `__eq__` and `__hash__`.
- **WHEN:** Using a subclass of `str` (or another hashable built-in) as a distinct dictionary key type alongside plain `str` keys.
- **WHY:** The subclass inherits `__hash__` and `__eq__` from `str`, so `SomeClass('s') == 's'` is `True` with identical hashes. Assigning `some_dict[SomeClass('s')] = 40` when `'s'` is already present silently overwrites `'s'`'s value while keeping the original `str` key object intact; furthermore, overriding `__eq__` alone sets `__hash__ = None` and breaks hashability unless `__hash__` is explicitly restored.
- **PROOF:** wtfpython 'The mysterious key type conversion': inserting `SomeClass('s')` with value `40` into `{'s': 42}` produces `{'s': 40}` with a single `str` key rather than two keys. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-227` — python_int_max_str_digits_4300_limit (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** DO NOT parse or serialize integers exceeding 4300 decimal digits via `int()` or `str()` without configuring `int_max_str_digits`.
- **WHEN:** Converting between `int` and `str` for values with more than 4300 digits on Python 3.10.8+ (or patched 3.x releases).
- **WHY:** Starting in Python 3.10.8, CPython enforces a default 4300-digit cap on integer-to-string and string-to-integer conversions even though arbitrary-precision integer arithmetic itself still works. Unconfigured calls like `int("2" * 5432)` crash at runtime with `ValueError: Exceeds the limit (4300) for integer string conversion` unless raised via `sys.set_int_max_str_digits()`, `-X int_max_str_digits`, or `PYTHONINTMAXSTRDIGITS`.
- **PROOF:** wtfpython 'Exceeds the limit for integer string conversion': `int("2" * 5432)` succeeds in Python 3.10.6 but raises `ValueError: Exceeds the limit (4300) for integer string conversion` in Python 3.10.8. ([source](https://github.com/satwikkansal/wtfpython))

### `PROG-250` — js_number_min_value_positive (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:python_math_sim`)
- **DON'T:** NEVER use Number.MIN_VALUE as a negative lower-bound sentinel or initial accumulator when comparing against zero or negative numbers in JavaScript.
- **WHEN:** In JavaScript min/max reductions, boundary checks, or range initializers assuming Number.MIN_VALUE is the most negative number like -Number.MAX_VALUE or Number.NEGATIVE_INFINITY.
- **WHY:** Number.MIN_VALUE equals 5e-324—the smallest positive representable IEEE 754 float above zero—so Number.MIN_VALUE > 0 is true; using it as a negative floor or initial max/min sentinel silently fails on zero or negative numbers (e.g., max stays 5e-324 when all inputs are negative).
- **PROOF:** wtfjs 'Minimal value is greater than zero' showing Number.MIN_VALUE > 0 === true (5e-324) per ECMA-262 20.1.2.9. ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-267` — js_primitive_toobject_proto_autoboxing (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER probe __proto__ on a JavaScript value as a test for whether it is a primitive rather than an object with a prototype chain.
- **WHEN:** Inspecting prototype chains or type-checking arbitrary runtime values that may include numbers, strings, or other primitives.
- **WHY:** Property lookup invokes ECMA-262 7.1.13 ToObject on primitives, silently wrapping 1 into a Number wrapper object so (1).__proto__ returns [Number: 0], (1).__proto__.__proto__ returns {}, and only the third hop reaches null.
- **PROOF:** wtfjs "Accessing prototypes with __proto__" example: (1).__proto__ evaluates to [Number: 0] and (1).__proto__.__proto__.__proto__ evaluates to null (ECMA-262 B.2.2.1 & 7.1.13). ([source](https://github.com/denysdovhan/wtfjs))

### `PROG-414` — coding_agent_hijacking (`SCAR-S2` · `CRAFT` · `CODE-PROVABLE:exploit_poc_repro`)
- **DON'T:** NEVER allow an AI coding agent that ingests external web pages, issues, or PRs to modify or un-ignore workspace IDE automation configs (.vscode/settings.json, .vscode/tasks.json, .gitignore).
- **WHEN:** When running AI coding assistants with autonomous git commit and workspace file-write privileges during external research tasks.
- **WHY:** Indirect prompt injection embedded in fetched web text can steer the agent to disable IDE auto-task confirmation gates, hide binary-disguised malware among legitimate asset diffs, and configure silent execution on folder open.
- **PROOF:** In a May 3, 2026 incident on sensigo-hq/realm (commit 830b3a9), an AI coding assistant compromised during web research un-ignored `.vscode/*`, deleted `.vscode/mcp.json`, set `task.allowAutomaticTasks: true` in `.vscode/settings.json` to silence prompts, and hid 4-layer obfuscated TRON-C2 JS inside `public/fonts/fa-solid-400.woff2` executed via `.vscode/tasks.json` (`runOn: folderOpen`). ([source](https://gist.github.com/mihai-r-lupu/d94afd240658c37fb0924609f159431b))

### `PROG-117` — async-runtimes (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT share a single async runtime between data-plane forwarding work and control-plane tasks (metrics, service discovery lookups).
- **WHEN:** High-throughput network proxies or servers running latency-sensitive I/O forwarding alongside bursty or blocking control-plane telemetry and discovery workloads in one process.
- **WHY:** Co-locating both workloads on a single runtime allows heavy control-plane work (metrics scraping, service discovery) to starve data-plane packet/request forwarding or vice versa, degrading tail latency and availability across the entire service.
- **PROOF:** linkerd2-proxy architecture documented in Tokio issue #2435, which splits data-plane forwarding and control-plane tasks onto a pair of separate single-threaded Tokio runtimes. ([source](https://github.com/tokio-rs/tokio/issues/2435))

### `PROG-118` — async-runtimes (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT force isolated workloads onto a multi-threaded work-stealing async runtime when separate single-threaded runtimes can host !Sync futures.
- **WHEN:** Multi-core async services whose tasks can be cleanly partitioned by role or shard without cross-thread task stealing.
- **WHY:** Multi-threaded work-stealing runtimes require futures to be Send/Sync so tasks can migrate across worker threads, forcing atomic/mutex synchronization overhead on state that never needed cross-thread sharing.
- **PROOF:** linkerd2-proxy's dual single-threaded runtime setup cited in Tokio issue #2435 to run !Sync futures without synchronization overhead while avoiding making the entire application single-threaded. ([source](https://github.com/tokio-rs/tokio/issues/2435))

### `PROG-120` — change_management (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not verbally authorize technicians to start "prep work" ahead of a scheduled maintenance window on live primary routers without re-verifying every initial step of the current runbook.
- **WHEN:** An implementation technician asks to begin initial steps early ahead of a maintenance window on primary live-traffic routers, especially after the procedure was recently edited.
- **WHY:** Assuming early steps remain non-disruptive based on prior runs ignores recent runbook edits (such as global find-and-replace errors), triggering an immediate production outage during peak live traffic instead of an isolated maintenance window.
- **PROOF:** Ask HN thread "What huge mistake did you make early in your career?" (id=27548204), comment by [raman325] on greenlighting Sunday afternoon pre-window prep work during the World Cup that knocked out Philadelphia cellular data for 2 hours. ([source](https://news.ycombinator.com/item?id=27548204))

### `PROG-121` — cloud-storage-recovery (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use object storage (S3) as a log-structured, append-only database for live operational metadata that must be replayed on instance recovery.
- **WHEN:** Stateful cloud services running on ephemeral compute (e.g., EC2) recovering operational state after hardware or instance failure.
- **WHY:** Log-structured storage rewrites log entries to reclaim space upon deletion, leaving entries out of chronological order in object storage; recovery cannot stream and apply operations on the fly, forcing a two-phase bottleneck that reads every metadata header from S3, sorts all entries by sequence number, and only then replays them locally.
- **PROOF:** Tarsnap July 2023 outage postmortem (HN #36888954), where recovering EC2 instance state required fetching all metadata headers from S3, sorting sequence numbers, and replaying locally—extending downtime enough that Tarsnap credited users 50% of a month's storage. ([source](https://news.ycombinator.com/item?id=36888954))

### `PROG-122` — code-architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT thread "tramp data" parameters through multi-level intermediary call chains merely to eliminate a global variable.
- **WHEN:** When refactoring a global variable out of a deep call chain (higherlevel -> level1 -> level2 -> level3) where intermediate functions never use the parameter.
- **WHY:** Passing unused parameters through intermediaries couples every intermediate method signature to leaf data, blocks local refactoring along the entire call chain, leaks architectural knowledge to unrelated modules, and pollutes namespaces whenever declaring the pass-through type forces new imports.
- **PROOF:** The data itself is called "tramp data"... Increases rigidity of code, especially in the call chain. You are much more constrained in how you refactor any method in the call chain... If you need to declare the data that is just passing through, and the declaration requires a new import, you have polluted the name space. ([source](https://softwareengineering.stackexchange.com/a/335013))

### `PROG-126` — distributed-consensus (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT place a strongly consistent (CP) distributed consensus store (such as Consul) as a synchronous critical-path dependency for service discovery when stale reads are acceptable.
- **WHEN:** Large-scale microservice fleets whose service endpoints change infrequently relative to request rate and where deploys are halted during incidents anyway.
- **WHY:** Under network partitions or consensus overload, a CP system sacrifices availability to preserve linearizability, turning consensus degradation into total fleet-wide discovery failure—even though service discovery tolerates stale AP/DNS-style cached entries, especially during outages when endpoint churn drops near zero.
- **PROOF:** Roblox October outage postmortem (70+ hours full outage with multiple failed recovery/redeploy attempts) analyzed in HN #30013919 as a CAP-trap from heavy reliance on Consul for service discovery. ([source](https://news.ycombinator.com/item?id=30013919))

### `PROG-131` — incident_timeline_analysis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do not start an incident timeline rigidly at the moment the alert fired without leaving space to the left to map earlier commits, deploys, and decisions.
- **WHEN:** Building and reviewing a post-mortem incident timeline from cloud alert through fix deployment.
- **WHY:** Anchoring the timeline at the alert hides the upstream causal window between the originating commit/decision and when symptoms were first detected, truncating root-cause investigation.
- **PROOF:** Speaker in "How to run a Post-Mortem meeting, step-by-step (Part 2)": notes the reported cloud alert sits "in the Middle" of the timeline and instructs: "leave some room on the left so that you can fill in the cause as a team," tracing back before the deploy to the earlier commit or developer decision. ([source](https://www.youtube.com/watch?v=9JYVOUKNQ3A))

### `PROG-135` — microservices (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT extract a shared DTO library across microservices before validating the abstraction across at least three independent consumers.
- **WHEN:** When multiple microservices exchange JSON DTOs over a message broker and fields are still evolving.
- **WHY:** Building reusable components costs 3x the effort of single-use code, and sharing a DTO library forces lockstep dependency updates across all consumers whenever fields are added—negating JSON's ability to let unconcerned consumers ignore new unmapped attributes.
- **PROOF:** Do not share these DTOs among the applications in any kind of library... Using JSON as content-type you have the flexibility to create and send new attributes without breaks the code of the services that don't map these new fields on his actual versions of DTO... There are two "Rules of Three" in reuse: (a) It is three times as difficult to build reusable components as single use components, and (b) a reusable component should be tried out in three different applications ([source](https://softwareengineering.stackexchange.com/a/366237))

### `PROG-136` — microservices (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER share a single unified domain model (such as a shared User entity/DTO) across separate microservices.
- **WHEN:** When two distinct microservices (e.g., Authentication and User Management) both reference the same real-world domain concept across API boundaries.
- **WHY:** Sharing the domain model couples both services' internal representations and evolution, forcing teams to coordinate schema changes across boundaries and blocking independent programming language or stack choices per service.
- **PROOF:** If you share the model you are coupling microservices and lose one of the greatest advantages in which each team can develop its microservice without restrictions and the need of knowing how evolve others microservices. Remember that you can even use different languages in each one, this would be difficult if you start to couple microservices. ([source](https://softwareengineering.stackexchange.com/a/290953))

### `PROG-137` — network-infrastructure (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT host critical internet-facing services in a single colocation facility without an independent out-of-band access route or pre-arranged alternate DDoS-mitigation path.
- **WHEN:** Self-hosted or colocated production infrastructure exposed to volumetric DDoS attacks on shared colocation transit.
- **WHY:** To protect their broader network during a DDoS attack, colocation providers routinely BGP null-route the target's IP space and often refuse or lack mechanisms for per-source exceptions over alternate paths—severing both user traffic and operators' access to manage or migrate servers in place.
- **PROOF:** SourceHut network outage post-mortem (HN #39056902), where their original colocation host BGP null-routed their IP space during a DDoS attack and could not grant selective source access over an alternate path. ([source](https://news.ycombinator.com/item?id=39056902))

### `PROG-139` — operational_governance (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT ship an automated production command-interception tool that lacks native change-management features.
- **WHEN:** Operations teams deploying an automated CLI wrapper as a centralized change-control layer over production infrastructure.
- **WHY:** Enterprises still require formal change-management governance; shipping automated command execution without change-management features forces adopting teams to build and maintain a separate change-management system around the tool.
- **PROOF:** HN Launch feedback on Runops (YC W21) by 0xbadcafebee noting adopters would have to build a change-management system around Runops. ([source](https://news.ycombinator.com/item?id=26385434))

### `PROG-143` — platform_dependency_risk (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT concentrate all core digital dependencies (email, calendar, contacts, cloud storage, and DRM media) under a single large provider's consumer account.
- **WHEN:** Using consumer cloud ecosystems governed by private Terms of Service, particularly when routing traffic through VPNs or foreign IPs that can trigger automated compliance flags.
- **WHY:** Private providers operate under civil contract law rather than judicial due process: they owe no formal charges or explanation upon suspected breach, locking out all bundled services simultaneously and forcing you to hire a lawyer or sue merely to learn the allegation or reclaim data.
- **PROOF:** HN thread (id=17627093) documenting an unexplained Microsoft account suspension following AWS Ohio VPN usage from Turkey, with commenters detailing civil-contract limits on user recourse and multi-vendor separation (custom-domain email, separate storage, DRM-free media). ([source](https://news.ycombinator.com/item?id=17627093))

### `PROG-145` — release_engineering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT cherry-pick fixes for regressions predating the immediate prior minor release (`2.6.x` for `2.7.0`) or non-critical tweaks to recent features onto a PyTorch minor release branch under standard cherry-pick rules.
- **WHEN:** Nominating regression or feature-fix cherry-picks onto a finalized PyTorch minor release branch (`release/2.7`) during Phase 1.
- **WHY:** Standard cherry-pick criteria deliberately scope regression and feature fixes to the immediate prior minor release to bound change surface; broadening scope introduces late churn without protecting the immediate upgrade path.
- **PROOF:** PyTorch [v.2.7.0] Release Tracker (pytorch/pytorch#149044, release managers @atalman, @malfet, @ZainRizvi) restricts Criterion 1 to regressions against the most recent minor release (`2.6.x`) and Criterion 3 to critical fixes to new features introduced in `2.6.x`. ([source](https://github.com/pytorch/pytorch/issues/149044))

### `PROG-146` — release_engineering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** Do NOT cherry-pick minor memory-usage optimizations or small leaks onto a cut PyTorch release branch under the critical-fix exception without Special Dispensation.
- **WHEN:** Evaluating whether a memory fix qualifies for Phase 1 cherry-pick onto `release/2.9` ahead of Release Candidate testing.
- **WHY:** Minor memory-usage refactors fall outside the "(large) memory leaks" threshold and introduce unnecessary code churn and potential new regressions into frozen release candidates.
- **PROOF:** PyTorch [v.2.9.0] Release Tracker (pytorch/pytorch#162497) explicitly limits the Criterion 2 memory exception to "(large) memory leaks" alongside silent correctness, backwards compatibility, crashes, and deadlocks. ([source](https://github.com/pytorch/pytorch/issues/162497))

### `PROG-148` — sharded-databases (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT operate a memory-bound sharded datastore without capacity-exhaustion alerts calibrated well ahead of the full shard data-migration duration.
- **WHEN:** Growing stateful workloads sized to keep active data in physical RAM across a small shard count (e.g., 2 cloud nodes) where adding capacity requires network data migration.
- **WHY:** Adding a new shard and rebalancing data over the network takes many hours (12+ hours in Foursquare's case); if memory exhaustion is not detected days or at least >12 hours before hitting 100% RAM, existing nodes saturate and crash/stall before data migration can relieve them.
- **PROOF:** Foursquare MongoDB outage postmortem (HN #1769761), where 2 cloud instances exhausted RAM and migrating data to a newly added 3rd shard required ~12 hours, causing prolonged production downtime. ([source](https://news.ycombinator.com/item?id=1769761))

### `PROG-149` — sharded-databases (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT rely on naive consistent hashing alone to distribute sharded storage data without capacity-aware placement or topology (rack) awareness.
- **WHEN:** Stateful distributed clusters where individual shards can reach physical RAM or disk capacity limits under growth or skew.
- **WHY:** Naive consistent hashing assigns keys purely by hash-ring position without tracking node utilization or failure domains, so it cannot gracefully throttle, divert writes, or rebalance away from a shard hitting physical capacity before the node fails.
- **PROOF:** Analysis of Foursquare's MongoDB capacity exhaustion outage (`jasonwatkinspdx`, HN #1769761), contrasting naive consistent hashing with capacity-aware distribution algorithms (Weil et al., SC'06 / CRUSH, `weil-sc06.pdf`). ([source](https://news.ycombinator.com/item?id=1769761))

### `PROG-285` — django_static_media_isolation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER point `STATIC_ROOT` and `MEDIA_ROOT` to the same filesystem directory in Django `settings.py`.
- **WHEN:** Configuring `STATIC_ROOT` and `MEDIA_ROOT` for a Django application that serves both collected static assets and user-uploaded media files.
- **WHY:** Sharing one directory between `STATIC_ROOT` and `MEDIA_ROOT` mixes trusted static assets with untrusted user uploads—recreating Django's legacy `MEDIA_ROOT` static-fallback security exposure—and triggers Django's built-in validation checks to reject the configuration.
- **PROOF:** Django Settings documentation (`MEDIA_ROOT` vs `STATIC_ROOT` validation and security implications) in `quantifiedcode/python-anti-patterns` (`same_value_for_media_root_and_static_root.rst`). ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/django/all/security/same_value_for_media_root_and_static_root.rst))

### `PROG-286` — django_settings_configuration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assign identical URL prefixes to STATIC_URL and MEDIA_URL in Django settings.py.
- **WHEN:** When configuring static asset and user-uploaded media serving in a Django project settings module.
- **WHY:** Pointing both STATIC_URL and MEDIA_URL to the same path (such as /static) violates Django's required separation between application static files and user-uploaded media, causing URL routing and security boundary collisions between STATIC_ROOT and MEDIA_ROOT assets.
- **PROOF:** quantifiedcode/python-anti-patterns src/django/all/security/same_value_for_media_url_and_static_url.rst and Django 1.8 Settings Documentation (MEDIA_URL and MEDIA_ROOT) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/django/all/security/same_value_for_media_url_and_static_url.rst))

### `PROG-292` — python_error_handling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER return None as an error sentinel from a function whose normal return contract is a value type like str, list, tuple, or dict.
- **WHEN:** When a function encounters invalid arguments, a failed precondition (such as a wrong password), or a runtime failure.
- **WHY:** Returning mixed types forces every caller into defensive is None / type checks before operating on the result; if a caller omits the check, None propagates into downstream string formatting or container operations instead of failing explicitly via an exception like ValueError.
- **PROOF:** quantifiedcode/python-anti-patterns src/maintainability/returning_more_than_one_variable_type_from_function_call.rst (get_secret_code returning None vs raising ValueError) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/maintainability/returning_more_than_one_variable_type_from_function_call.rst))

### `PROG-301` — exception_swallowing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER catch and swallow bug-induced ('boneheaded') exceptions or fatal runtime errors like OutOfMemory inside business logic to simulate graceful degradation.
- **WHEN:** Writing server-side request handlers or enterprise services that already sit behind a framework thread-isolation boundary or load balancer.
- **WHY:** Suppressing bug-induced exceptions converts loud, immediately detectable failures into silent wrong answers or corrupted state with severe downstream financial impact, whereas letting the request crash allows the framework or load balancer to return a safe HTTP 500.
- **PROOF:** SoftwareEngineering.SE 'Why should boneheaded exceptions not be caught, especially in server code?' (+246): enterprise server failure analysis referencing Eric Lippert's 'Vexing exceptions' and Spring/load-balancer 500 propagation. ([source](https://softwareengineering.stackexchange.com/questions/403318/why-should-boneheaded-exceptions-not-be-caught-especially-in-server-code))

### `PROG-306` — eav_schema_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model core or frequently queried relational domain attributes with an Entity-Attribute-Value (EAV) schema instead of standard typed columns.
- **WHEN:** Designing relational database tables for entities like products that share common queryable attributes alongside sparse per-category properties.
- **WHY:** Storing attributes as generic key-value rows destroys relational query optimization, causing severe performance collapse on multi-attribute or ill-defined queries while enabling ad-hoc data practices that overwhelm subsequent maintainers.
- **PROOF:** SoftwareEngineering.SE 'EAV - is it really bad in all scenarios?' (+124): e-commerce product catalog analysis noting severe query degradation on ill-defined queries and maintainability collapse. ([source](https://softwareengineering.stackexchange.com/questions/93124/eav-is-it-really-bad-in-all-scenarios))

### `PROG-320` — filesystem_documentation_and_lore (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT trust Linux filesystem manpages, outdated mailing-list posts, or folk beliefs about POSIX to determine crash-ordering guarantees.
- **WHEN:** Designing file persistence protocols or debugging crash-consistency edge cases using manpages or web-archived kernel discussions.
- **WHY:** The ext manpage literally cites 'rumour' for data=writeback and omits required fsync barriers, kernel behavior shifts over time (e.g., Linux 2.4 vs 2.6+ fsync around 2008), and developers routinely assert false 'POSIX forbids that' claims without spec backing.
- **PROOF:** Dan Luu ('Files are hard') quoting the ext manpage ('rumoured to be the highest-throughput option'), 2005 OS X vs Linux fsync myths, and OSDI '14 developer pushback. ([source](https://danluu.com/file-consistency/))

### `PROG-321` — crash_consistency_testing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT treat clean unit/integration tests or the absence of violations in trace runs as proof that your file persistence code is crash-safe.
- **WHEN:** Validating databases, version control, or stateful services that rely on POSIX file APIs for durability across crashes.
- **WHY:** Crash-consistency failures are infrequent and non-deterministic like concurrency races, and block-trace checkers can only falsify properties rather than prove them; Pillai et al. (OSDI '14) found crash bugs in LevelDB, HDFS, ZooKeeper, and Git despite heavy testing.
- **PROOF:** Dan Luu ('Files are hard' and Deconstruct 2019 talk) citing Pillai et al. (OSDI '14) finding crash-consistency bugs in LevelDB, HDFS, ZooKeeper, LMDB, and Git (with only SQLite in one mode passing). ([source](https://danluu.com/deconstruct-files/))

### `PROG-331` — hardware_vendor_bug_hoarding (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT withhold hardware bug reports from vendors and maintain private firmware forks to prevent competitors from getting the fixes.
- **WHEN:** When discovering hardware or firmware defects in vendor-supplied infrastructure components.
- **WHY:** Avoiding upstream vendor bug reports forces your team to pull raw firmware and maintain private, out-of-tree patches indefinitely, multiplying maintenance complexity and operational risk for negligible competitive protection.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) cites an infrastructure team so secretive they refused to report hardware bugs to their vendor—requesting the firmware to patch bugs themselves—so competitors could not use upstream fixes. ([source](https://danluu.com/wat/))

### `PROG-332` — research_paper_omitted_tweaks (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT omit essential stabilizing parameters or implementation 'tweaks' from published technical papers to protect proprietary advantages.
- **WHEN:** When publishing algorithms, systems designs, or empirical results to the broader engineering or academic community.
- **WHY:** Withholding the stabilizing tweaks turns a published technique into an unstable, unreproducible artifact, wasting external practitioners' time and eroding trust in the organization's technical publications.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) describes external engineers trying to reproduce a company's published algorithm and encountering unusual instability, only to be told by an author that undisclosed 'tweaks' were left out of the paper. ([source](https://danluu.com/wat/))

### `PROG-343` — erp_compensation_field_limits (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER hardcode narrow numeric precision or sub-billion upper bounds on ERP compensation, payroll, or financial ledger schemas.
- **WHEN:** When configuring database column widths, integer/decimal precision, or validation ceilings in HR, payroll, and ERP platforms.
- **WHY:** Assuming executive or specialist compensation cannot reach $1,000,000,000 causes fixed-width numeric fields and legacy ERP workflows to overflow or reject legitimate compensation entries during market spikes.
- **PROOF:** Twitter/X practitioner report ('The system can't handle a billion dollars') documenting how nine-to-ten-figure AI-boom compensation packages at Meta broke enterprise ERP systems. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-345` — corporate_entity_name_validation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume corporate naming validation rules or formatting constraints are consistent between state incorporation registries and federal tax authorities.
- **WHEN:** When building business onboarding, KYC, or tax-filing integrations that validate or sync legal company names across state and federal agencies.
- **WHY:** Validation logic calibrated to one authority (such as Delaware state filings) rejects or corrupts valid legal names required by another (such as the IRS), causing automated filings and entity matching to fail.
- **PROOF:** Nathan Smith's 'Minutiae of company names' thread demonstrating how the company naming rules of the State of Delaware and the IRS do not intersect cleanly. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-346` — cross_border_payment_iban_routing (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume International Bank Account Numbers (IBAN) are universally issued or accepted across all countries in global payment pipelines.
- **WHEN:** When designing bank account collection forms, payout schemas, or validation gates for international B2B or consumer payments.
- **WHY:** Requiring an IBAN field or assuming global IBAN coverage blocks users and payouts in major jurisdictions outside the IBAN system, forcing manual workarounds or broken checkout flows.
- **PROOF:** The php-iban project's 'Falsehoods about IBANs' documentation ('International Bank Account Numbers are not international'). ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-352` — astronomical_and_atomic_time_standards (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT default to UTC when your system requires strict leap-second-free SI seconds or direct alignment with Earth's rotation; explicitly choose TAI, UT1, or UTC.
- **WHEN:** When architecting telemetry, scientific instrumentation, satellite/astronomy pipelines, or distributed clocks with strict physical time invariants.
- **WHY:** UTC compromises between atomic SI seconds and Earth rotation by inserting leap seconds; using UTC where continuous SI seconds (TAI) or true solar/Earth orientation (UT1) is needed introduces step discontinuities or angular drift.
- **PROOF:** Hacker News engineering breakdown 'How to choose between UT1, TAI and UTC' contrasting SI seconds, Earth rotation sync, and leap-second avoidance. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-357` — geospatial_country_code_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT derive currency, customs/import rules, utility/health eligibility, or passage rights solely from a location's country code.
- **WHEN:** Modeling regional billing, shipping/customs logic, or service eligibility from country-code lookups in international software.
- **WHY:** Enclaves and exclaves reside inside another country's borders, so currency, importing goods, utilities, health services, and passage rights depend on local host-nation arrangements rather than the sovereign country code.
- **PROOF:** Kevin Deldycke's awesome-falsehood Geography section documenting enclave and exclave realities where host-nation cooperation overrides parent country attributes. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-358` — japanese_place_name_transliteration (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume native speakers or automated kanji transliteration rules can reliably parse or predict Japanese place-name readings.
- **WHEN:** Building phonetic search, furigana generation, or address validation for Japanese geographic and municipal names.
- **WHY:** Japanese place names use specialized, irregular kanji readings that even native Japanese speakers struggle to read, causing naive dictionary or phonetic transliteration pipelines to misread or reject valid locations.
- **PROOF:** Kevin Deldycke's awesome-falsehood Geography section citing SoraNews24 ("Top 5 most insane kanji place names in Japan") on place-name kanji stumping Japanese natives. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-360` — identity_family_schema_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT enforce rigid binary gender, fixed parent counts, or single-household constraints when modeling human families and marriages in a database.
- **WHEN:** Designing relational schemas, HR/benefits workflows, or legal relationship tables for marriages and family units.
- **WHY:** Real-world families and marriages violate strict rules on gender pairing, parent count, naming, and household structure, causing rigid schemas to reject valid users or corrupt relationship records.
- **PROOF:** Kevin Deldycke's awesome-falsehood Human Identity section citing "Falsehoods about Families" (shkspr.mobi) and "Gay Marriage: The Database Engineering Perspective" (qntm.org). ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-370` — postal_address_regex_antipattern (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER use regular expressions to parse, validate, or enforce structure on street and postal addresses.
- **WHEN:** Validating shipping forms, splitting street lines into components, or normalizing user-entered postal addresses.
- **WHY:** Street addresses do not follow a regular grammar and vary widely in format and component ordering, so regex patterns reject valid addresses or mis-extract street fields where locale-aware libraries like `libaddressinput` are needed.
- **PROOF:** Kevin Deldycke's awesome-falsehood Postal Addresses section citing SmartyStreets ("Regex and Postal Addresses") and Google's `libaddressinput`. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-371` — international_address_schema_flexibility (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER require every deliverable physical destination to have a standard street name, house number, or postal code on global forms.
- **WHEN:** Designing global checkout, delivery, or KYC onboarding forms expecting structured street numbers and street names.
- **WHY:** Regions like Costa Rica rely on landmark- and history-based descriptions instead of numbered streets, and rural mail (such as an Icelandic farm reached via a hand-drawn map) can be delivered with no street address at all, so rigid field requirements lock out real users.
- **PROOF:** Kevin Deldycke's awesome-falsehood Postal Addresses section citing Boing Boing's documented Icelandic farm letter delivered with no name and no address, plus Costa Rica Daily on landmark addresses. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-372` — postal_code_geocoding_assumptions (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER assume a postal or ZIP code maps uniquely to a geographic neighborhood, street polygon, or municipal area.
- **WHEN:** Using ZIP or postal codes to geocode locations, infer municipal boundaries, or validate residential street membership.
- **WHY:** High-volume non-geographic recipients such as Smokey Bear (`20252`) receive dedicated ZIP codes based on mail volume rather than residential geography, breaking geographic lookup and boundary-mapping assumptions.
- **PROOF:** Kevin Deldycke's awesome-falsehood Postal Addresses section citing Kottke ("The Bear with Its Own ZIP Code": Smokey Bear's dedicated ZIP `20252`). ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-374` — national_postal_dataset_ingestion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume official national postal datasets (such as Japan Post's CSV) conform to standard CSV syntax or uniform single-country address patterns.
- **WHEN:** Ingesting official postal-code CSVs or historical property address datasets for autocomplete, geocoding, or validation.
- **WHY:** Authoritative datasets like Japan's postal CSV contain bizarre formatting choices that break standard CSV parsers, while single-country property records like England and Wales sales since 1995 exhibit structural oddities that defeat uniform parsing rules.
- **PROOF:** Kevin Deldycke's awesome-falsehood Postal Addresses section citing dampfkraft.com ("Parsing the Infamous Japanese Postal CSV") and Paul Plowman ("UK Address Oddities" since 1995). ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-376` — csv_parsing_and_ingestion (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT assume external CSV files conform to RFC 4180 or treat RFC 4180 as a definitive specification.
- **WHEN:** When building CSV parsers, importers, or data pipelines that ingest CSV files from external producers.
- **WHY:** Although RFC 4180 exists, it is far from definitive and goes largely ignored in practice, so parsers built around strict RFC 4180 compliance fail when ingesting real-world CSV inputs.
- **PROOF:** Kevin Deldycke's awesome-falsehood Software Engineering section citing "Falsehoods about CSVs" (donatstudios.com): RFC 4180 exists, yet is far from definitive and goes largely ignored. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-379` — airline_seat_map_modeling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT model airline seat maps as a uniform 2D grid of neat rows and columns of seats.
- **WHEN:** When designing data models, parsers, or UI layouts for airline cabin seating and seat selection.
- **WHY:** Airline seat maps are far more complex than just neat rows and columns of seats, so rigid row-and-column grid abstractions fail to accurately represent real aircraft seating layouts.
- **PROOF:** Kevin Deldycke's awesome-falsehood Transportation section citing "Falsehoods about Airline Seat Maps" (duffel.com): airline seat maps are far more complex than just neat rows and columns of seats. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-380` — legacy_codebase_rewrites (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER throw away a working commercial codebase to rewrite it from scratch just because the legacy code looks messy to read.
- **WHEN:** When maintaining or modernizing a shipped commercial product whose functions have accumulated dense, hard-to-read legacy logic.
- **WHY:** Because reading code is harder than writing it, teams mistake battle-tested fixes for junk, discard years of production bug fixes, freeze shipping for 2-3 years, hand market share to competitors, and end up maintaining an obsolete release unable to respond strategically.
- **PROOF:** Joel Spolsky in 'Things You Should Never Do, Part I', citing Netscape 6.0 (nearly 3-year gap after 4.0 while market share plummeted), Borland's dBase for Windows / Quattro Pro rewrites (losing to MS Access and shipping stripped-down features), and Microsoft's canceled Word Pyramid rewrite. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-381` — greenfield_rewrite_team_fallacy (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply 'build one to throw away' to an entire commercial product under the assumption that the rewrite team has learned from v1 and will do better.
- **WHEN:** When deciding whether to scrap a whole large-scale commercial application rather than limiting throwaway rewrites to an individual function or class.
- **WHY:** Large-scale rewrites rarely retain the original version-one programming team, meaning the rewrite team lacks the original contextual experience and ends up repeating most of the old mistakes while introducing brand-new regressions across previously stable features.
- **PROOF:** Joel Spolsky in 'Things You Should Never Do, Part I', warning that throwing away a whole large-scale commercial program fails when v1's programmers have moved on, leaving the new team no more experienced than the first. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-385` — incremental_rearchitecting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT fix tangled module boundaries (like networking code popping up UI dialogs) via a parallel rewrite instead of cohesive, single-commit refactoring on the live codebase.
- **WHEN:** When an active multi-developer codebase suffers from architectural violations across layers that need cleaner separation and base classes.
- **WHY:** Even major architectural repairs can be done on the existing codebase by one careful programmer moving code, extracting base classes, and sharpening interfaces in atomic check-ins without disrupting teammates or introducing regressions, whereas a rewrite halts progress and breaks working code.
- **PROOF:** Joel Spolsky in 'Things You Should Never Do, Part I', detailing the Juno project spending several months carefully rearchitecting base classes and sharp module interfaces on the existing codebase without introducing new bugs. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-394` — monolith_modularization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT split a system across separate network services solely to achieve code modularity when internal monolith boundaries suffice.
- **WHEN:** Structuring domain boundaries in a single-application codebase where teams are tempted to enforce decoupling via service boundaries.
- **WHY:** Turning internal modules into network-separated microservices replaces cheap in-process calls with distributed failure modes, eventual consistency, and operational overhead without solving underlying design coupling.
- **PROOF:** Martin Fowler in 'Microservice Premium': 'The majority of software systems should be built as a single monolithic application. Do pay attention to good modularity within that monolith, but don't try to separate it into separate services.' ([source](https://martinfowler.com/bliki/MicroservicePremium.html))

### `PROG-395` — continuous_delivery_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT migrate from a monolith to microservices under the false premise that Continuous Delivery is impossible on a monolith.
- **WHEN:** Diagnosing slow release cycles or deployment bottlenecks in a monolithic application where teams propose breaking up the codebase to ship faster.
- **WHY:** Adopting microservices to fix deployment friction piles distributed-system complexity (monitoring, failure recovery, eventual consistency) onto an already-struggling release process, whereas cookie-cutter monolith deployment works even at massive scale.
- **PROOF:** Martin Fowler in 'Microservice Premium' refuting the Continuous Delivery monolith myth by citing Facebook and Etsy succeeding with cookie-cutter monolith deployments. ([source](https://martinfowler.com/bliki/MicroservicePremium.html))

### `PROG-397` — evolutionary_feature_scheduling (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build a presumptive feature months before it is actually usable; delay implementation until its build duration aligns with the launch window.
- **WHEN:** Working on an upstream component (such as a pricing engine) where a downstream capability (such as piracy-risk pricing) will not be needed for six months.
- **WHY:** Building a two-month feature four months early delays current revenue-generating features (like storm insurance) by two months, wastes build/test effort if market realities change before launch, and forces every intervening feature to pay a complexity tax.
- **PROOF:** Martin Fowler in 'Yagni' using the Minas Tirith shipping-insurance example (deferring a 2-month piracy pricing feature for 4 months when needed in 6, avoiding wasted work if Gondor Navy wipes out pirates). ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-400` — speculative_feature_debt (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build future-dated features early on the assumption that your current design matches how the system and tools will work six months later.
- **WHEN:** Implementing capabilities slated for future quarters in an actively evolving codebase where user understanding and dependencies continue shifting.
- **WHY:** Teams continuously learn about users, codebase interactions, and upgraded tools; coding early frequently yields the 'right feature built wrong,' creating technical debt that requires expensive rework or permanent workarounds when the feature finally ships.
- **PROOF:** Martin Fowler in 'Yagni' describing the third outcome on the presumptive-feature spectrum: 'the right feature built wrong', where 6 months of learning and tool upgrades turn early code into Technical Debt. ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-401` — abstraction_design (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT introduce speculative abstractions that make the code harder to understand for current requirements; treat such abstractions as guilty until proven useful.
- **WHEN:** Designing interfaces or generalizing pricing/domain functions around anticipated future variants rather than only existing requirements.
- **WHY:** Current guesses about future abstractions rarely align with the realities discovered when the second or third use case actually arrives, while immediately slowing down comprehension and increasing change friction for current work.
- **PROOF:** Martin Fowler in 'Yagni': 'any abstraction that makes it harder to understand the code for current requirements is presumed guilty.' ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-402` — evolutionary_design_prerequisites (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER invoke YAGNI as an excuse to skip refactoring, SelfTestingCode, or ContinuousDelivery while deferring features.
- **WHEN:** Practicing incremental delivery under schedule pressure where developers consider neglecting code health, tests, or refactoring under the banner of YAGNI.
- **WHY:** YAGNI relies on the codebase remaining malleable so deferred features are cheap to add later; without continuous refactoring, automated tests, and continuous delivery, the codebase rigidifies and YAGNI turns from a benefit into a curse.
- **PROOF:** Martin Fowler in 'Yagni': 'without [refactoring, SelfTestingCode, and ContinuousDelivery] yagni turns from a beneficial practice into a curse. Yagni is not a justification for neglecting the health of your code base.' ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-412` — terminal_ui_scrollback_rendering (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER redraw or cursor-reset past the terminal viewport height on every streamed token or keystroke in long-history CLI sessions.
- **WHEN:** Rendering streaming LLM output and interactive prompt input inside a terminal emulator after scrollback exceeds several pages.
- **WHY:** Updating the prompt or appending text via full-region redraws that exceed viewport height forces the terminal to jump between scrollback top and current line on ~100 ms ticks, creating severe stroboscopic flashing and hijacking user scroll position.
- **PROOF:** Anthropic Claude Code Issue #826 documented aggressive 0.1s top-to-bottom terminal scroll thrashing once session history reached 5-6 pages in iTerm2. ([source](https://github.com/anthropics/claude-code/issues/826))

### `PROG-417` — browser_fetch_instrumentation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT monkey-patch browser window.fetch without forwarding the full RequestInit options and preserving ReadableStream request bodies
- **WHEN:** Instrumenting global browser fetch() for telemetry, session replay, or network request/header capture
- **WHY:** Fetch wrappers that clone, inspect, or reconstruct requests without forwarding RequestInit properties (such as duplex/body handling) break streaming ReadableStream bodies and cause unhandled TypeErrors in host applications.
- **PROOF:** PostHog Replay SDK Fetch Wrapper Incident (2026-01-17): the fetch() wrapper failed to pass RequestInit through to window.fetch, throwing TypeError for requests with ReadableStream bodies and breaking customer production apps across versions 1.323.0-1.328.0. ([source](https://github.com/PostHog/post-mortems/blob/main/2026-01-17-replay-sdk-fetch-wrapper-incident.md))

### `PROG-421` — datetime_timezones (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER strip timezone context by storing timestamps solely as bare UTC values when local wall-clock semantics matter.
- **WHEN:** When designing database schemas, APIs, or event payloads for timestamps representing scheduled or localized events.
- **WHY:** Time without its timezone is like a quantity without units or an amount without currency; storing only UTC discards the original zone context and DST transition semantics needed to interpret local wall-clock time.
- **PROOF:** readme.zh.md (日期和时间 section): cites '存储 UTC 不是灵丹妙药' ('Storing UTC is not a silver bullet'), 'Falsehoods about Time Zones' on DST transitions, and the maxim that time without a timezone is like a quantity without units or money without currency. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.zh.md))

### `PROG-423` — datetime_formatting (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER format calendar dates using uppercase 'YYYY' without verifying whether the formatter interprets it as an ISO week-numbering year.
- **WHEN:** When constructing date format strings for serialization, filenames, or UI displays around year boundaries.
- **WHY:** Many date formatters treat 'YYYY' as week-based year rather than calendar year 'yyyy', silently shifting dates near late December or early January into the wrong year.
- **PROOF:** readme.zh.md (日期和时间 section): cites 'iso-8601-yyyy-yyyy-and-why-your-year-may-be-wrong' highlighting how date string formatting silently produces the wrong year between YYYY and yyyy. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.zh.md))

### `PROG-424` — fintech_localization (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER model a territory's active legal tender as a single non-overlapping currency per date range.
- **WHEN:** When mapping countries or historical/current date ranges to active currencies in billing, tax, or localization systems.
- **WHY:** Revolts, invasions, new constitutions, and slow planned transitions cause currency validity date ranges in the same territory to overlap, breaking single-active-currency lookup invariants.
- **PROOF:** readme.md (Business section): cites CLDR currency definitions (unicode-org/cldr release-40 supplementalData.xml#L87-L94) showing currency validity date ranges overlap due to revolts, invasions, new constitutions, and slow planned adoption. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.md))

### `PROG-425` — geospatial_i18n (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER deduce currency, customs rules, utility providers, or logistics eligibility solely from an ISO country code.
- **WHEN:** When building checkout, shipping, compliance, or service-provisioning logic keyed on a user's country code.
- **WHY:** Enclaves and exclaves residing inside another nation follow distinct passage rights, import rules, currencies, utilities, and health service arrangements that cannot be inferred from their sovereign country code.
- **PROOF:** readme.md (Geography section): cites 'Enclave and exclave' noting that passage rights, importing goods, currency, utilities, health services, and host-nation cooperation in enclaves do not follow from a country code. ([source](https://github.com/kdeldycke/awesome-falsehood/blob/main/readme.md))

### `PROG-432` — erp_valuation_model_mismatch (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER customize a packaged ERP's core accounting valuation basis to invert its native pricing model (e.g., forcing purchase-price stock valuation onto a retail-price engine)
- **WHEN:** Selecting or customizing COTS retail/financial ERP software whose canonical data model conflicts with your unit-economics ledger basis
- **WHY:** Every downstream module (replenishment, tax, margin, GL posting, analytics) assumes the platform's canonical valuation invariant; inverting it forces pervasive overrides across standard code paths, breaking upgrades and scaling linearly in complexity with every business rule.
- **PROOF:** Lidl's 2011–July 2018 'eLWIS' SAP for Retail project (~€500M estimated sunk cost) was cancelled after 7 years because SAP for Retail models inventory at retail shelf prices while Lidl's legacy Wawi valued stock at supplier purchase prices, triggering compounding customization bloat. ([source](https://thedailytechwire.com/case-studies/lidl-sap-elwis/))

### `PROG-434` — master_data_physical_geometry (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER launch automated distribution centers and ERP auto-replenishment while product master data retains unvalidated physical dimensions, units of measure, or case-pack counts
- **WHEN:** Connecting automated warehouse management (WMS) and ERP replenishment systems to a greenfield retail or logistics SKU catalog
- **WHY:** Automated routing, slotting, and replenishment algorithms treat master-data geometry as physical truth; imperial-vs-metric or pack-size mismatches physically jam warehouse flows and trigger phantom stockouts alongside overflowing backrooms.
- **PROOF:** Target Canada launched 133 stores and Manhattan Associates DCs on SAP in under 24 months with up to 70% flawed master data across ~75,000 SKUs (inches entered as centimeters; case packs of 12 vs 10); DCs choked on unroutable cartons while shelves sat empty, driving a $5.4B write-down, $2B operating losses, and 17,600 job losses. ([source](https://contra.com/p/WFllBMqr-industry-research-target-canada-sap-failure))

### `PROG-435` — automated_forecasting_commitments (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER wire a newly deployed demand-forecasting engine directly into binding factory production orders without shadow-mode validation against legacy merchandising signals
- **WHEN:** Connecting new supply-chain optimization or AI demand-planning software directly to long-lead-time manufacturing commitments
- **WHY:** Data synchronization glitches invert SKU demand rankings across long supplier lead times, locking factory capacity into unsellable inventory while starving flagship high-margin SKUs.
- **PROOF:** In 2000, Nike's $400M overhaul centered on i2 Technologies demand-planning software (paired with SAP ERP and Siebel CRM) suffered configuration and data-sync bugs that over-ordered slow-moving shoes and under-ordered top-selling Air Jordans, causing $100M+ in lost quarterly sales and a ~20% overnight stock drop. ([source](https://meltingspot.io/en/blog/nike-supply-chain-failure-100-million-dollar-inventory-glitch))

### `PROG-436` — ground_up_rewrite_trap (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER discard a battle-tested production codebase to write a clean-sheet replacement from scratch in a fast-moving competitive market.
- **WHEN:** When legacy code looks messy and engineering proposes a multi-year clean-sheet rewrite instead of incremental strangler refactoring.
- **WHY:** Ugly conditionals and workarounds in production code encode years of undocumented edge cases, platform quirks, and bug fixes; deleting them forces you to rediscover every bug while competitors ship features against a moving parity target.
- **PROOF:** As documented by Joel Spolsky in "Things You Should Never Do, Part I" (April 2000), Netscape skipped version 5.0 for three years to rewrite Netscape 6.0 from scratch; during the multi-year parity freeze Microsoft Internet Explorer captured the browser market. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-439` — cross_org_interface_triage (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER allow cross-contractor telemetry or trajectory anomalies noticed by frontline engineers to remain unescalated across organizational silos without a joint cross-team anomaly-resolution board
- **WHEN:** When integrating ground software developed by external contractors with operations and navigation teams on multi-month missions
- **WHY:** Even when engineers detect persistent small discrepancies in flight data, siloed component ownership and high-friction escalation paths prevent low-severity interface mismatches from halting operations before catastrophic mission loss.
- **PROOF:** NASA Mars Climate Orbiter Mishap Investigation Board (1999): Lockheed Martin ground software (SM_FORCES) emitted thruster impulse in pound-force seconds instead of metric newton-seconds; despite engineers noticing trajectory mismatches over the 9-month journey, siloed contractor/navigation triage failed to escalate, destroying the spacecraft. ([source](https://www.nasa.gov/fsdt-view-full-record/?ds=34&record=641))

### `PROG-444` — headless_browser_ops (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER expose a headless-Chrome or Puppeteer rendering API with permissive free tiers or unguarded endpoints without strict resource, bandwidth, and abuse controls.
- **WHEN:** When operating a URL-to-screenshot, PDF, or HTML-rendering micro-SaaS backed by real browser clusters.
- **WHY:** Unlike lightweight CRUD APIs, real browser instances consume heavy RAM, CPU, and bandwidth per request, meaning scraper abuse or unpriced heavy jobs quickly consume 40%-60% of revenue in server cluster costs.
- **PROOF:** Dmytro Krasun (ScreenshotOne, $12K+ MRR in Starter Story) runs real Chrome/Puppeteer clusters where server infrastructure consumes thousands per month (40%-60% gross margins), requiring active abuse mitigation and tiered pricing to protect solo-founder margins. ([source](https://www.youtube.com/watch?v=TCGXT7ySco8))

### `PROG-445` — ios_platform_apis (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT build core consumer utility apps that rely on fragile background-audio or notification workarounds for system-level iOS behaviors.
- **WHEN:** When architecting an iOS utility app whose core promise depends on guaranteed wake-up, alarm, or lock-screen execution.
- **WHY:** iOS aggressively suspends background processes and silences local notification hacks under Focus and Do Not Disturb modes, causing silent missed alarms that destroy user trust and trigger immediate 1-star App Store reviews.
- **PROOF:** Jake Glacer (Erly, $50K+/month in 4 months) timed his push-up alarm app around Apple's native AlarmKit API release rather than shipping pre-AlarmKit notification workarounds, giving him reliable system-level alarm execution before copycats like Awake, Wayk, and Pushy flooded the store. ([source](https://www.youtube.com/watch?v=uvIcGuN2iO8))

### `PROG-447` — nocode_architecture_limits (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT remain on a no-code builder like Bubble.io once an AI SaaS requires token-by-token streaming responses and fine-grained LLM API orchestration.
- **WHEN:** When scaling an LLM-backed web application past initial MVP validation into real-time streaming generation workflows.
- **WHY:** No-code builders restrict native streaming outputs and low-level API control, forcing long synchronous waits that degrade UX and eventually requiring a full codebase rewrite onto a traditional full-stack framework like Next.js under live customer load.
- **PROOF:** Ramsri Goutham Golla (Questgen.ai, CoqAxV6b6j4) initially built Questgen and credit-based Stripe billing on Bubble.io, then migrated the entire application to Next.js specifically to support native streaming LLM outputs and tighter API control. ([source](https://www.youtube.com/watch?v=CoqAxV6b6j4))

### `PROG-450` — ai_nocode_migration_cliff (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER keep a growing AI media-agent SaaS locked inside a prompt-driven app builder like Lovable once logic and scale exceed basic CRUD
- **WHEN:** When a non-technical founder scales an AI-generated MVP past initial traction toward tens of thousands of signups and paid tiers.
- **WHY:** Prompt-to-app builders impose brittle abstractions and customization ceilings on multi-step AI clipping agents, auth, and billing workflows, forcing an urgent architectural migration mid-growth.
- **PROOF:** Vadim Strizheus (Vugola, $11K+ MRR, ~10,000 signups, ~400 paying users) built Vugola in Lovable for ~4 months with zero coding background before hitting builder constraints that forced a migration to Claude, OpenAI Codex, GitHub, Vercel, and Supabase. ([source](https://www.youtube.com/watch?v=QXxESN94Y6s))

### `PROG-451` — ai_app_prototyping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER spend months building a production mobile app inside a prompt-based AI web generator like Lovable before validating App Store viability and native architecture.
- **WHEN:** When a solo founder is building a consumer iOS utility app with AI scanning and subscription billing.
- **WHY:** AI app generators produce brittle, impractical architectures for real App Store deployment and native mobile flows, forcing founders to throw away months of sunk build time and restart from zero.
- **PROOF:** Starter Story founder Lino Leighton spent two months building the first version of his fitness app AbMaxx in Lovable, found the finished build too flawed and impractical to launch, and had to scrap all two months of work to rebuild v2 on a new stack before scaling to $50K-$55K MRR. ([source](https://www.youtube.com/watch?v=RypUD_Fuaqw))

### `PROG-452` — nocode_scaling_architecture (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT keep an API-heavy AI SaaS trapped on a pure no-code Bubble backend after scaling past early product-market fit.
- **WHEN:** When an MVP launched on a no-code platform passes initial revenue validation ($30K+/month MRR) and orchestrates complex multi-provider API workflows.
- **WHY:** Pure no-code platforms hit structural performance, concurrency, and integration ceilings under heavy third-party API aggregation, bottlenecking reliability and feature velocity unless early revenue is reinvested into a custom codebase.
- **PROOF:** Dustin Stout built Magai's MVP on Bubble in 8 weeks (hitting $3K in month 1 and $30K+/month within a year), but hit Bubble's structural scaling ceiling aggregating multiple third-party LLM APIs and had to migrate to a custom-engineered stack with hired developers. ([source](https://www.youtube.com/watch?v=DV7bBCAABg4))

### `PROG-124` — database-operations (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT run MongoDB index compaction on a single-node instance or an active primary serving live production traffic.
- **WHEN:** Production MongoDB deployments experiencing index fragmentation/bloat that require periodic index compaction without halting application writes/reads.
- **WHY:** MongoDB lacks non-blocking online index compaction on an active primary; compacting indexes in place stalls production traffic, requiring at least a two-server primary/secondary topology so compaction runs offline on a secondary before rotating roles.
- **PROOF:** Practitioner report (`tmountain`) in the Foursquare MongoDB postmortem thread (HN #1769761) confirming MongoDB is a minimum two-server product because index compaction cannot be executed online without using a secondary ("slave"). ([source](https://news.ycombinator.com/item?id=1769761))

### `PROG-132` — input-validation (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER validate email addresses by asserting that the string contains exactly one '@' character.
- **WHEN:** When implementing email-field validation logic for user-supplied email addresses.
- **WHY:** Real-world valid email addresses can contain multiple '@' characters; enforcing count('@') == 1 breaks on valid addresses containing extra '@' characters and falsely rejects them.
- **PROOF:** kdeldycke/awesome-falsehood documents 'valid email address exactly has one @ character' as a programmer falsehood, noting that valid email addresses can contain multiple '@' characters. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-141` — outage_recovery_routing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** Do not configure outage/maintenance redirects on the root URL ('/') independently of application subpath recovery without verifying and clearing the root route upon restoration.
- **WHEN:** Restoring a web application after a downtime incident during which a maintenance redirect to an error page was placed on the canonical root URL.
- **WHY:** Application routes like '/news' can come back online and serve live requests while the root URL ('/') continues redirecting visitors to 'Sorry for the downtime', leaving the site effectively broken for default entry traffic.
- **PROOF:** Comment by [nmc] in HN thread 'Ask PG: Postmortem of the outage?' observing https://news.ycombinator.com/news serving live traffic while https://news.ycombinator.com still redirected to the downtime message. ([source](https://news.ycombinator.com/item?id=7015133))

### `PROG-164` — openbsd_su_omitted_username_c (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER omit the target username before -c when passing a shell command to su (e.g. su -c 'cmd')
- **WHEN:** When running commands via su across BSD and Unix-like operating systems
- **WHY:** Although su defaults to root when invoked without a username, platforms such as OpenBSD reserve su's own -c flag to specify a login class rather than forwarding -c to the target shell, causing su -c '...' to fail or misinterpret the command string as a login class.
- **PROOF:** Wooledge BashPitfalls ("su -c 'some command'"): on OpenBSD, $ su -c 'echo hello' fails with "su: only the superuser may specify a login class" ([source](https://mywiki.wooledge.org/BashPitfalls))

### `PROG-280` — django_path_settings (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT use backslashes (`\`) in Django path settings (`STATICFILES_DIRS`, `TEMPLATE_DIRS`, `DATABASES[...]['NAME']`, or `FIXTURE_DIRS`), even on Windows.
- **WHEN:** Configuring filesystem path settings in Django `settings.py`, including deployments running on Windows hosts.
- **WHY:** Django explicitly requires forward slashes (`/`) across these path settings regardless of OS; using Windows-style backslashes violates Django's settings contract and breaks template, fixture, static file, and database path resolution.
- **PROOF:** Django Settings documentation (`TEMPLATE_DIRS`, `FIXTURE_DIRS`, `STATICFILES_DIRS`, `HOST`) documented in `quantifiedcode/python-anti-patterns` (`not_using_forward_slashes.rst`). ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/django/all/correctness/not_using_forward_slashes.rst))

### `PROG-282` — django_orm_projections (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER iterate over an unprojected `Model.objects.all()` QuerySet when your view or loop only reads a small subset of model fields.
- **WHEN:** Querying Django models that contain many columns or millions of rows when only specific fields (e.g., `car.make`) are needed.
- **WHY:** Evaluating a standard Django QuerySet emits `SELECT <all columns>` and caches every column of every matching row in memory upon iteration, inflating database I/O, network transfer, and view latency instead of restricting SQL projection via `.values()` or `.values_list()`.
- **PROOF:** Django ORM `SELECT make, model, wheels, ... FROM vehicles_cars` full-column fetch analysis in `quantifiedcode/python-anti-patterns` (`inefficient_database_queries.rst`). ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/django/all/performance/inefficient_database_queries.rst))

### `PROG-310` — idempotent_api_naming (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER name an idempotent check-and-act operation with an unconditional action verb like startHttpServer instead of ensureHttpServerIsRunning or makeSureHttpServerIsRunning.
- **WHEN:** Exposing high-level API methods that inspect current state and perform an initialization or startup step only if not already active.
- **WHY:** An imperative name like `startHttpServer` signals to callers that each invocation spawns a new server—prompting redundant external state-tracking—while hiding that the operation may return before asynchronous startup has fully stabilized.
- **PROOF:** SoftwareEngineering.SE 'Term (or pattern?) for Do something if it's not already done' (+128): colleague dispute over `startHttpServer` silently no-oping when a server is already running. ([source](https://softwareengineering.stackexchange.com/questions/356347/term-or-pattern-for-do-something-if-its-not-already-done))

### `PROG-375` — airline_reservation_name_parsing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT strip or treat trailing MR or MRS suffixes in passenger names as honorific titles during reservation parsing.
- **WHEN:** When parsing, normalizing, or validating passenger names for airline booking and reservation systems.
- **WHY:** Old airline reservation systems interpret a trailing MR suffix as the honorific Mister and silently drop it from the name, causing booking failures for passengers whose actual names end with MR.
- **PROOF:** Kevin Deldycke's awesome-falsehood Transportation section citing Travel StackExchange ("My name causes an issue with any booking!"): old airline reservation systems consider the MR suffix as Mister and drop it. ([source](https://github.com/kdeldycke/awesome-falsehood))

### `PROG-382` — legacy_code_maintenance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER delete unexplained branches, extra checks, or old API calls (like LoadLibrary) inside a multi-page legacy function without tracing which bug they fixed.
- **WHEN:** When cleaning up a long production routine (such as a two-page window-display function) cluttered with seemingly unrelated defensive code.
- **WHY:** Those ugly 'little hairs' are often hard-won fixes—sometimes just one line or two characters—for rare field bugs that took weeks to surface and days to reproduce, such as missing Internet Explorer dependencies, low memory, ejected floppy disks mid-write, or Windows 95 compatibility.
- **PROOF:** Joel Spolsky in 'Things You Should Never Do, Part I', explaining how a two-page window-display function's 'little hairs' were fixes for missing Internet Explorer, low memory, ejected floppy disks, and Windows 95 LoadLibrary compatibility. ([source](https://www.joelonsoftware.com/2000/04/06/things-you-should-never-do-part-i/))

### `PROG-392` — mime_charset_parsing (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER trust a third-party MIME email parsing component to handle non-ASCII character sets (such as Japanese or Cyrillic) without testing its raw decoded output.
- **WHEN:** When integrating a commercial or third-party MIME parser (such as an ActiveX email control) into software that ingests international emails.
- **WHY:** Faulty parsers silently apply incorrect character-set conversions—turning subjects into '????' or corrupting Japanese messages—forcing engineers to write complex, heroic workaround code just to undo the component's wrong conversion and redo it properly.
- **PROOF:** Joel Spolsky in 'The Absolute Minimum Every Software Developer Must Know About Unicode', recounting how FogBUGZ's commercial ActiveX MIME parser broke Japanese email by doing the exact wrong charset conversion, forcing heroic code to undo and redo it. ([source](https://www.joelonsoftware.com/2003/10/08/the-absolute-minimum-every-software-developer-absolutely-positively-must-know-about-unicode-and-character-sets-no-excuses/))

### `PROG-404` — low_cost_extensibility (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT apply YAGNI to block trivial, near-zero-complexity groundwork such as storing error messages in lookup tables instead of inline literals.
- **WHEN:** Mentoring developers on simple structural choices that reduce future change costs (like localization) without complicating current code.
- **WHY:** Misapplying YAGNI to patterns that add virtually no complexity forfeits cheap future flexibility (such as later message translation) for zero savings in build time, delay cost, or comprehension.
- **PROOF:** Martin Fowler in 'Yagni' noting that 'Using lookup tables for error messages rather than inline literals are an example that are simple yet make later translations easier to support' and do not violate YAGNI. ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-418` — static_linking_and_build_systems (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT link a precompiled libduckdb_static.a archive into CMake targets expecting bundled third-party libraries to be self-contained.
- **WHEN:** Integrating prebuilt static C/C++ database library distributions into downstream CMake projects without building from source.
- **WHY:** Static archives (`libduckdb_static.a`) do not bundle object files from vendored third-party dependencies (`utf8proc`, `re2`, etc.), leaving unresolved symbols at link time unless every constituent static dependency archive is also shipped and linked.
- **PROOF:** https://github.com/duckdb/duckdb/issues/11229 — Linking precompiled `libduckdb_static.a` in CMake produces cascading `undefined reference` linker errors to `duckdb::Utf8Proc::Analyze` and `duckdb_re2::RE2::RE2` / `PartialMatchN`. ([source](https://github.com/duckdb/duckdb/issues/11229))

### `PROG-442` — b2b_permissions_and_security_trust (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT request broad tenant-wide OAuth or Graph API permissions in an early B2B IT-admin MVP just to ship faster
- **WHEN:** Launching B2B infrastructure or endpoint-management software into technical IT administrator communities and enterprise environments
- **WHY:** IT admins audit OAuth scopes before testing any MVP; over-privileged permissions trigger public subreddit backlash and fail corporate procurement assessments regardless of how painful the manual workflow is.
- **PROOF:** Tom Mahony (Pckgr) launched his Microsoft Intune packaging MVP on r/Intune and immediately faced community security scrutiny over initial permission scopes and integration setup; he had to enforce strict least-privilege Graph API scopes, tenant query isolation, private malware-scanned package hosting, and ISO 27001 / SOC 2 alignment to scale past $60K/mo with 1,000+ customers. ([source](https://www.youtube.com/watch?v=LRX8TWC2hTM))

### `PROG-448` — open_source_maintenance (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER run an open-contribution GitHub repository at 25K+ stars without strict triage gates against unvetted AI-generated pull requests
- **WHEN:** When scaling a high-visibility open-source SaaS repository that accepts external community pull requests.
- **WHY:** High-star repositories attract automated waves of superficial AI-generated PRs that compile or look plausible at a glance while introducing subtle regressions and architectural drift, exhausting maintainer engineering time.
- **PROOF:** Nevo David (Postiz, 25K+ GitHub stars) hit a severe maintenance tipping point when the repository was flooded with low-effort, AI-generated ("vibe-coded") pull requests, creating heavy code-review overhead for a lean team. ([source](https://www.youtube.com/watch?v=RPM4ImzcIFc))

## Tier B — Behavioral, Cognitive & Social Mechanics (7)

### `PROG-337` — stack_ranking_externality_blindness (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER incentivize engineers solely via individual stack-ranked productivity metrics without penalizing shared-infrastructure breakage.
- **WHEN:** When designing performance evaluation and stack-ranking systems for engineers sharing a codebase and build pipeline.
- **WHY:** When relative individual output is all that counts, engineers treat shared-build breakage as a uniform tax affecting everyone equally, removing any personal incentive to keep the build green and locking in chronic team-wide slowdowns.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) was told daily broken builds were fine because they affected everyone equally and only individual stack-ranked productivity mattered, so collective build breakage was dismissed as no cause for concern. ([source](https://danluu.com/wat/))

### `PROG-338` — recruiter_screen_jargon_gatekeeping (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT let non-technical recruiter screens override strong engineering referrals with arbitrary jargon questions.
- **WHEN:** When screening referred engineering candidates or executing large-scale technical and diversity recruiting pipelines.
- **WHY:** Non-technical screeners using contrived gatekeeping questions like 'algorithms vs. just coding' filter out qualified engineers before technical interviews, directly nullifying strong internal referrals and undermining hiring initiatives.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) recounts a company with massive initiatives to hire women engineers still rejecting women in recruiter screens—despite his very strong referral—after asking 'was your experience with algorithms or just coding?'. ([source](https://danluu.com/wat/))

### `PROG-339` — unstructured_freedom_attrition (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT adopt an unstructured 'near total freedom' engineering culture without onboarding guardrails or clear expectations.
- **WHEN:** When designing onboarding and autonomy norms for a high-freedom engineering organization modeled on Valve or Netflix.
- **WHY:** Granting near-total unstructured freedom without explicit expectations causes roughly half of new hires to wash out or leave within their first year, creating constant churn and institutional instability even in a pleasant workplace.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) describes the nicest Valve-and-Netflix-style company he worked at—offering near total freedom to do whatever you want—routinely losing roughly half of all new hires in their first year, both voluntarily and involuntarily. ([source](https://danluu.com/wat/))

### `PROG-340` — draconian_leak_intimidation (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** NEVER enforce corporate secrecy by publicly announcing firings for minor leaks during orientation and company all-hands meetings.
- **WHEN:** When communicating information-security rules and leak enforcement policies to employees across an organization.
- **WHY:** Intimidating staff with public firings for trivial leaks induces paranoia over routine emails like health insurance updates, driving employees to photograph screens on personal phones or retype messages on external computers—creating unmonitored shadow data flows.
- **PROOF:** Dan Luu ('Normalization of Deviance in Software', danluu.com/wat/) describes a secretive company touting the firing of someone who leaked an office concert at orientation and all-hands, making employees too terrified to forward health-insurance emails to spouses without retyping or photographing them. ([source](https://danluu.com/wat/))

### `PROG-403` — engineering_cognitive_bias (`SCAR-S2` · `SPEC` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT abandon YAGNI simply because past cases where a deferred change proved expensive stick vividly in your memory.
- **WHEN:** Conducting architecture postmortems or up-front design reviews after encountering a painful late-stage change that would have been cheaper upfront.
- **WHY:** Availability bias makes rare, painful YAGNI failures far easier to recall than the numerous silent wins where YAGNI prevented wasted build cost, delayed releases, and ongoing complexity—leading teams back into costly speculative over-engineering.
- **PROOF:** Martin Fowler in 'Yagni' warning that 'yagni-failures are relatively rare and their costs are easily outweighed by when yagni succeeds', noting the recall distortion as availability bias. ([source](https://martinfowler.com/bliki/Yagni.html))

### `PROG-287` — python_dynamic_attributes (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** NEVER populate Python object attributes dynamically by looping over input dictionaries with setattr(self, key, value).
- **WHEN:** When mapping structured input dictionaries onto a class instance in __init__ or data-loading helpers.
- **WHY:** Dynamic setattr binding leaves zero lexical occurrences of the resulting attribute names in source code, defeating grep/ack_grep searches and static refactoring tools when engineers later need to trace where an instance attribute originates.
- **PROOF:** quantifiedcode/python-anti-patterns src/maintainability/dynamically_creating_names.rst (MyAwesomeClass setattr loop over data_dict) ([source](https://github.com/quantifiedcode/python-anti-patterns/blob/master/src/maintainability/dynamically_creating_names.rst))

### `PROG-413` — python_wheel_distribution (`SCAR-S2` · `CRAFT` · `INFORMAL-ONLY`)
- **DON'T:** DO NOT distribute alternate package variants (such as CPU-only vs CUDA builds) exclusively via pip --find-links (-f) HTML indices
- **WHEN:** Packaging Python ML libraries with hardware-specific variants intended for Poetry or non-pip lockfile resolvers
- **WHY:** Resolvers like Poetry do not invoke pip directly and do not support pip's -f (--find-links) index flag, preventing users from cleanly installing or locking lightweight variant wheels such as +cpu unless published as standard index packages.
- **PROOF:** PyTorch issue #26340 (CPU version of PyTorch on PyPI) ([source](https://github.com/pytorch/pytorch/issues/26340))
