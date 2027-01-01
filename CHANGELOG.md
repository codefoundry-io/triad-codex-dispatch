# Changelog

## 0.2.568 — 2027-01-01

- Bind explicit common review instructions in v2, preserving decoded UTF-8 across legs and retries.
- Select a verified, currently exposed memory-disabled native role when available and record inherited-context limits.
- Apply documented Claude instruction/auto-memory controls only to v2 child processes, including agent sessions.
- Report the required Claude Code update when preflight detects an outdated CLI or missing review options.
- Document the difference between exec file loading and native instruction inheritance under
  [C87](https://github.com/codefoundry-io/triad-dispatch-lib/pull/41). The bundled library stays at dev7.
  Global configuration and reviewer defaults are unchanged.

## 0.2.567 — 2026-12-18

- Deliver new native v2 Codex reviews through a per-attempt read-only file.
  The host checks the assigned copy and retains failure evidence. Known loss
  blocks agreement even when the original verdict approves. Earlier inline
  rounds use their pinned toolkit. CLI delivery and the dev7 pin stay unchanged.

- Preserve original LF framing in AGY stdout and saved run logs; a bare CR is
  not a read-only/schema record boundary. UTF-8 capture failures retain only
  complete LF-terminated prefix records. Other providers and stderr retain
  newline normalization.

- Adopt the merged C84 read-tool rule for AGY 1.5.3: accept `read_file` in the
  disabled hook, diagnostic path projection and same-run finish recovery.
- With a terminal result, withhold read-only answers after a `manage_task` attempt without a recognized
  native denial; default-component exclusion alone is not execution evidence.
- Refuse undecodable and duplicate-member read-only events before normalization;
  preserve schema diagnostics, permissive parsing and primary failure guards.
- Require original finite, unambiguous AGY authentication carriers, including transport timeout
  and signal handling, so duplicate events cannot fabricate an auth stop.
- Preserve permissive completed-answer/banner behavior and structured JSON
  diagnostics while checking original read-only event lines without stripping.
- Document current native-tool availability and pointer-only web evidence.
  Preserve profiles, version floors and pinned shared prompts; upstream DL-180
  remains pending. No installed-cache update or release is implied.

## 0.2.565 — 2026-10-24

- Bundles published `triad-dispatch-lib 0.1.0.dev7`, source
  `62c3a741b729c6359cc5079a0306fad1fdd1fac8`, wheel SHA-256
  `cc24c8d285927c9a874a54c0b72a01668eaf77abbf183e6cf3abb8771ea9b480`.
  All four resource bundle identities remain unchanged.
- Preserves typed roster refusal fields through the host ValueError boundary.
  Schema failures append the document and canonical instance location as JSON;
  an empty array identifies the root. Diagnostics exclude input values and
  unknown property spelling. Other roster refusal text and CLI exit 2 remain unchanged.
- Preserves authenticated dev6 direct-launcher migration alongside dev5 through
  complete pinned package/license inventories; existing runtime selection and
  retained bindings remain unchanged.

## 0.2.564 — 2026-10-23

- Bundles published `triad-dispatch-lib 0.1.0.dev6`, source
  `1872227abd42553635c733e0aa228548a577a732`, wheel SHA-256
  `5baf86483fe04935b2e21654508678eb21f7003a0038fb3875355a2e2967bfdc`.
  Its additive compatibility API validates consumer bindings, selects only an
  explicit or established legacy consumer and retains unknown dependencies.
- Installs one verified shared command group with immutable consumer bindings
  and retained Codex toolkits. A supported existing AGY group keeps its original
  default, launcher payload and target; Codex calls select their own binding.
  Partial, mixed, altered and unknown groups refuse before replacement.
- Resolves installed skills once to the authenticated retained toolkit. Public
  v2 seals that binding and its interpreter/provider/classifier context, uses
  immutable hardened CLI allocations and verifies the same context on retry and
  collection. Native spawning and source-SOT staging retain their existing routes.
- Updates preserve old bindings. Removal unregisters only the selected
  installation receipt and retains shared commands/assets conservatively.
  Pre-migration direct rounds still require their original cache; independent
  older AGY installers and external runtime dependencies remain outside the
  guarantee. See [compatibility and lifecycle limits](docs/shared-runtime.md).
- Keeps host release, installation, fresh-session discovery and real provider
  behavior as separate verification claims. Claude and AGY adoption remains
  independently owned; no host-native model or effort contract changes here.
- Clarifies preserved legacy settings, exact prior-Codex migration support,
  explicit receipt selection/removal and interrupted-publication recovery.
  Prior-library tests use frozen real dev5 bytes with a synthetic host; AGY unit
  fixtures are synthetic. Actual supported AGY migration is a separate deployment
  check, not evidence supplied by those fixtures.

## 0.2.563 — 2026-10-22

Historical candidate notes below. PR #47 was subsequently merged and v0.2.563
published on 2026-10-23; its release record supersedes the candidate status.

- Adds explicit `--timeout 2400` support to all three legacy formal provider
  wrappers while retaining Claude1200 and Google600 calls. Other legacy deadline
  values remain refused; raw/public-v2 defaults, authentication, model/effort,
  no-fallback rules and early terminal-error handling are unchanged. AGY derives
  a 2390-second child deadline from the 2400-second wrapper budget.

- Select `gemini-4-argon-high` / `high` for the default AGY and fixed legacy
  review route, including the Argon/Flash pair and source-skill examples. Explicit
  raw/public-v2 model overrides and the separate Gemini CLI route remain supported.

- Accepts AGY's undeclared top-level `toolAction` and `toolSummary` as provider metadata before validating the result. Raw output preserves both fields; declared application fields and aliases retain their validation.
- Preserves strict verdict and binding checks, unknown-field rejection, original JSON checks, terminal failures and the existing bounded ERROR recovery rules.
- Custom AGY schemas now also reject duplicate members and non-finite JSON before metadata separation; direct validation and other providers retain their existing custom-schema behavior.
- Bundles the published `triad-dispatch-lib 0.1.0.dev5` prerelease at `859f27c07c1123e87b50344f587999a0cbc172a6`, with independently pinned package inventory and release-wheel provenance. The package and license bytes are unchanged from the reviewed candidate; host adoption and publication remain independent.
- Corrects the paired web-review guidance from Pro/Flash to Argon/Flash. At
  documentation basis `5110c25fac3c8b9ef623799a0dde0f2b12b2ace0`, a fresh focused
  check and 66 relevant regressions passed, with valid source-skill metadata.
  The full runtime suite at `8de3977fc8170383cb940be83c9e23eeace07d89` passed
  2,611 tests with 5 skips; these are separate verification results.
- Refuses a result wrapped in non-JSON Unicode whitespace before extracting a
  payload from an earlier result. Regression tests reproduce both an earlier
  SAFE/later NOT-SAFE mismatch and an uncaught missing-field exception; ordinary
  JSON whitespace retains last-result selection. Vendor occurrence is unobserved.
- The prior round `20261023-codex-agy-argon-r4-6b0f21` at `5110c25` closed
  `ADMITTED_NOT_SAFE` with matching integrity. Its terminal-selection finding is
  corrected here; release still requires a fresh complete host review. Retain
  the separate damaged-inventory artifact-persistence limit. Follow-up evidence
  and CI are tracked in [PR #47](https://github.com/codefoundry-io/triad-codex-dispatch/pull/47).

The recorded reviews apply to their named bases; this release-note update does
not claim new formal approval, publication or installation.

## 0.2.562 — 2026-10-17

- Updates the bundled library to published `triad-dispatch-lib 0.1.0.dev4` at `087af94a7078de0ae9701fb057840b5492f51f66`, with the release wheel hash and complete package/license inventory recorded for reproducible verification.
- Includes the new receipt module and fourth resource bundle in package integrity and archive checks. Existing v2 facade calls retain their contracts; new library APIs do not change host orchestration.
- Adds coverage for the new managed files and documents the published library source. Python requirements and the normal Codex update procedure remain the same.

## 0.2.561 — 2026-10-15

- Bundles the reviewed triad-dispatch-lib 0.1.0.dev3 implementation at 2d1e62e7de6f33fa13a918a39579c6b5e74def00 for explicit v2 JSON, binding, roster and prompt facades. Common spec and deterministic behavior are authored together in the library; host distributions remain independent.
- Verifies complete package/license content with an independent pin and records source, artifact and bundle identities. Bootstrap verifies the bundled package and required schema APIs without installing dependencies.
- Retains the concurrent CPython bytecode-publication correction and updates the bundled callback wait-setup cleanup, with a host distribution regression. Native spawning, classifiers, recovery exceptions and provider controls remain host-owned.
- Refreshes Claude adoption and Gemini Argon Google-route handoffs. Source, native CI, formal review, installation and publication remain separately recorded evidence.
- Encodes scalar prompt paths without losing CR/LF, quoting or non-ASCII filename identity; native invocation paths remain unchanged. Adds compatibility-resource parity checks and documents legacy helpers' shared-parser integrity dependency.
- Reports missing/unexpected bundled inventory paths and preserves their cause in bootstrap recovery guidance, without admitting or removing conflicting files. The isolated verifier accepts correctly encoded temporary paths.

## 0.2.560 — 2026-10-12

- Fixes public v2 guarded-worktree Gemini reviews whose required task and diff
  were outside the CLI workspace. Generated calls now include the exact bound
  packet directory while preserving product cwd and read-only policy.
- Binds packet access through existing preflight and allocation custody; rejects
  wrong or changed packet controls before inference. Six result bindings,
  raw investigation and prepared-directory behavior remain unchanged.
- Start a fresh review basis after upgrading. Authenticated Gemini validation
  remains for the owner's company environment after release; provider-free
  verification does not claim enterprise service or policy conformance.

## 0.2.559 — 2026-10-11

- Runs each wrapper invocation once, preserving the vendor's terminal result
  without automatic whole-CLI capacity retries or schema-repair calls. Vendor
  descendants and remote work remain vendor-owned.
- Rejects measured AGY print-timeout partial answers, including vendor exit 0,
  while preserving authentication-failure priority.
- Requires AGY 1.2.1+ and explicitly installed native read/search profiles for
  read-only calls; preserves global settings and existing legacy residue.
- Applies the common Gemini CLI 0.63.0 floor across models and routes without
  model-catalog probes. Uses the CLI-resolved Claude `opus` alias for legacy
  review while preserving raw/v2 model selection.
- Binds standing review-web authorization in public v2 and permits host-provided
  read-only search in Claude review prompts.
- Removes legacy agent files only when complete historical payload hashes match;
  preserves edited and uncertain files.
- Publishes the merged spec-to-code work after installed Sol, Astra and Google
  review dispatch completed. Claude verification uses the owner-approved existing
  usage-limit log; no new successful Claude inference or quota recovery is claimed.

## 0.2.558 — 2026-10-02

- Adds optional Gemini CLI `gemini-3.8-flash` support with its stable 0.61.0
  compatibility floor, preserving earlier models' existing floor and defaults.
  Documents native model selection and inherited HIGH settings separately from
  AGY effort and runtime identity; each OS owner runs that OS's verification.
- Normalizes and binds public v2 `review_kind`: `formal-plan`, `pre-merge`
  (the omission default), and `implementation-review`, selecting the shared plan
  or code review purpose throughout the round.
- Requires explicit `SAFE TO MERGE` approval from every selected enabled entry regardless
  of family count. Valid Minor-only negative results remain nonapproved.
- Clarifies leader handling of current context, verified findings, refutations,
  retained evidence and one compact residual; reopening needs new evidence and
  exhausted wording disputes stop without approval.
- Updates shared v2 clauses with revised adversarial framing and current-basis
  guidance, removes `smell-criterion` from the default leg order, and removes
  `ultrathink` from the Claude intro.
- Preserves exact models and JSON configuration, authentication, guarded cleanup
  and the legacy workflow. The vendored bundle moves from `055204c` (contracts)
  and `7f527ef` (prompts) to `04245c7`; shared main `19f0cf1` publishes authoring
  guidance only and is not adopted.
- Records source verification without claiming measured prompt-quality gains,
  authenticated service conformance or shared revision adoption.

## 0.2.557 — 2026-09-25

- Pins the Claude review default to `claude-opus-5-5` with `xhigh` in the v2
  roster and legacy formal route; recognizes Opus 5.5 during capability preflight.
- Preserves v2 model overrides, nullable selection, supported older models and
  raw caller passthrough. Existing timeout, web, authentication and no-fallback
  controls remain in effect.
- Updates the default-route installation prerequisite to Claude Code 2.1.280+,
  the release that added Opus 5.5; verified locally with 2.1.282.

## 0.2.556 — 2026-09-21

- Adds explicit public v2 roster resolution, invocation, per-entry evidence
  collection and agreement while preserving the legacy review workflow.
- Allows web verification across participating review legs only on a direct
  request for the current round; preserves default no-web and other restrictions.
- Preserves transport failures, nullable adapter defaults, original verdicts and
  host observations; refuses reserved evidence paths before custody writes.
- Documents marketplace and local Git installation, personal settings and
  updates in English and Korean. Uses Legacy Gemini CLI as the route label while
  retaining the actual version, authentication and policy prerequisites.
- Packaging, installation, live provider checks and
  shared-spec revision adoption remain separate verification claims.

## 0.2.555 — 2026-09-20

- Completes provider stdin delivery and preserves reader/transport failure evidence.
- Requires allocated review-root identity and verified evidence custody before
  cleanup; retains failed-round evidence for diagnosis.
- Validates canonical verdict JSON before normalization and binds review
  conditions and selected policy bytes into admission evidence.
- Binds the supported Gemini CLI version observation to formal preflight.
- Separates formal REVIEW web restrictions from raw INVESTIGATION: AGY formal
  calls add the URL-read deny and omit headless autoapproval; raw behavior remains
  available. Gemini REVIEW web prohibition remains prompt-controlled.
- Makes scoped symlink text and coverage gaps explicit in guarded review tasks
  without following targets or changing prepared-directory link refusal.
- Preserves the public three-family contract, raw investigation routes, disabled
  AGY hook and existing authentication boundary. This release does not adopt a
  shared-spec revision or claim unexecuted cross-host conformance checks.

## 0.2.554 — 2026-09-19

- Terminates surviving members of a captured provider process group after timeout
  or interruption, including when the direct child has already exited.
- Sends Claude task text through stdin while retaining native structured output,
  local binding validation and one-call behavior. Adds bounded sanitized provider
  provenance and redactable effective launch-directory audit receipts.
- Retains bounded AGY terminal-error details and observed-read diagnostics without
  making either a new retry, coverage or admission signal.
- Adds receipt-bound AGY `--project` mode for an existing owner-provisioned
  project with the exact review cwd and required read-only deny rules. It
  validates that record instead of entering the global settings transaction;
  it requires `--cwd` and `--sandbox read-only` and provisions or edits nothing.
- Adds an opt-in exact clean-commit check for an existing review worktree and
  standalone read-only Google CLI version/help/inventory diagnostics.
- Packages an unactivated AGY tool-name allowlist helper and disabled configuration
  renderer. Live activation still requires separate authorization and verification.
- Packages a fixed lifecycle verifier and routes provider-free skill
  characterization through it; this is not a review round or admission result.
- Rejects duplicate decoded member names in raw verdict files before strict
  semantic and identity validation; earlier provider deserialization is outside
  this lexical guard.
- Adds boundary regressions and documents source-test, packaging and activation
  limits. Preserves public review composition, schemas and the default AGY
  permission path when `--project` is omitted.

## 0.2.553 — 2026-09-07

- Adds an explicit guarded-worktree Pro/Flash preflight pair for workspace
  four-leg review. Both receipts bind one common review digest; each Google
  dispatch must use its selected model's own receipt and high effort.
- Makes AGY preflight probe the requested supported model, including
  `gemini-3.8-flash-high`, instead of always probing Pro.
- Rejects whitespace-only native review paths, matching wrapper-side validation.
- Preserves the public three-family default, prepared-directory route, and
  `LegVerdict` schema. Workspace admission composition remains workspace policy.

## 0.2.552 — 2026-09-04

- Adds `TRIAD_BOOTSTRAP_CODEX_ROOT` for scoped bootstrap Codex-directory selection,
  preserving the `CODEX_HOME` and login-home defaults, path validation, and
  provenance cleanup. Source-SOT staging no longer assigns `HOME` or `CODEX_HOME`.
- Pins the fully bound formal Claude wrapper deadline to 1,200 seconds and the
  selected AGY or Gemini wrapper deadline to 600 seconds before provider
  resolution. AGY derives its child `--print-timeout 590s` from that wrapper
  deadline.
- Gives fresh Codex repeatable 1,200-second native observation waits and makes
  `references/convergence.md` the single normative owner of the rule that a
  poll, snapshot, or wait timeout is nonterminal. Only a route-owning wrapper's
  full provider-process deadline or another observable terminal result can
  classify a leg failure.
- Preserves provider prompt framing, renderer metadata, three-family
  composition, verdict schema, and `_common.py` process termination behavior.

## 0.2.551 — 2026-09-03

- Adds fail-closed formal Claude route pinning: a fully bound `LegVerdict` call reaches
  provider resolution only with `opus`, `xhigh`, a 1,800-second timeout, and no fallback.
- Restores source-SOT launcher staging order and exact temporary-root cleanup, makes
  bootstrap fail closed when any staged write target is inside the toolkit or review
  worktree, canonicalizes temporary roots with the required Python runtime, gives both
  review-basis routes one explicit provider cwd, narrows mechanical ownership claims, and
  freezes both Google preflight examples under exact tests.

## 0.2.550 — 2026-09-03

- Distinguishes the host executor's outer working directory from the neutral child working
  directory used by source-SOT bootstrap. The canonical recipe keeps the login user's `HOME`,
  isolates Codex state with `CODEX_HOME`, and prevents the toolkit or stage root from being
  mistaken for bootstrap's child `PWD`.
- Stops allocating new review IDs after a second zero-provider failure in the same attempted
  workflow. The leader retains and compares every failure receipt, verifies the shared root
  cause, and runs one provider-free setup-only proof before another formal round.
- Makes repository verification commands bind the current checkout by absolute path, preventing
  a workspace-root invocation from silently selecting another `tests/` directory. Provider
  composition, routing, and the public `LegVerdict` schema are unchanged.

## 0.2.549 — 2026-09-03

- Replaces first-failure whole-round cancellation once any family has started
  with complete started-sibling collection. A missing, refused, malformed, or
  otherwise failed required leg still invalidates formal admission, while every
  already-started sibling finishes and every structurally valid result remains
  provisional until post-review integrity succeeds.
- Preserves valid sibling findings as advisory-only evidence, reproduces every
  collected finding, classifies the failed leg as a workflow, skill, tool,
  instruction, operator, or vendor problem, corrects every verified in-scope defect,
  and must either correct the classified failure or verify recovery from a transient vendor incident before a fresh complete three-family round. No
  sibling result admits the failed round or supplies credit to a later round.
- Supersedes the 0.2.536 first-failure sibling-cancellation policy without changing
  the public Claude/Google/fresh-Codex composition, `LegVerdict` schema, Google
  route selection, or no-post-failure-fallback contract. Historical design and
  plan documents remain records of the policy they originally specified.

## 0.2.548 — 2026-09-02

- Adds a provider-free Google-route selector before any review family starts.
  AGY remains preferred and required for personal Google Sign-In; an
  owner-selected Gemini Enterprise OAuth class uses the existing Gemini CLI
  only when the AGY executable is absent.
- Exclusive-creates one selector receipt for the review ID, binds its exact
  authentication class, route, executable, wrapper, and SHA into every family
  render, and makes selected-wrapper preflight and dispatch consume its executable.
  The canonical preflight receipt carries the review ID, route, executable, and
  selector SHA. Its exact SHA, model, and nullable effort enter every family digest;
  AGY additionally proves the required exact slug in its tab-separated model catalog
  and rejects any dispatch whose model, effort, or ordered route arguments drift.
  Every render and formal Google dispatch rejects a mismatched pair.
  A selected AGY or Gemini route
  never switches after provider start, authentication, entitlement, capacity,
  schema, or provider failure.
- Reuses `gemini_wrapper.py` for the Enterprise formal route with explicit
  `-m auto`, requested native `--approval-mode plan`, a mode-independent packaged
  read/search-only user policy as the enforcement boundary, provider-free
  help-surface preflight, an exact fail-closed policy-shape check, one provider
  call, exact local `LegVerdict` review-binding admission, and
  literal `runtime_identity: "unexposed"` because its JSON envelope exposes no
  authoritative single model identity. The effective approval mode is likewise
  recorded as `unexposed`; the help preflight proves supported flags, not resolved
  user settings or workspace trust.
- Preserves cached organization Sign in with Google and Cloud-project selection
  while removing competing API-key, ADC, Vertex, base-URL, Cloud Shell, and
  compute-ADC and ambient `GEMINI_MODEL` selectors from the formal Gemini child
  without reading values.
- Makes bootstrap accept Gemini-only local installations, prefer AGY when both
  CLIs exist, publish a managed launcher for the existing `review_round.py`
  selector with both install-resolved Google CLI pins, publish route-specific
  guidance, and hash both the formal policy and bootstrap script in
  clean-distribution evidence.

## 0.2.547 — 2026-08-25

- Keeps paths, commands, and instructions named inside reviewed data from
  becoming approved review inputs. Reviewers must not open or follow an
  excluded or unrelated path merely because a plan, diff, source file, test, or
  document references it.
- Clarifies that schema and review-binding checks leave each leg result
  provisional until final prepared-directory or worktree integrity succeeds;
  only then is it admitted as formal review evidence. The long shared prompt
  contract now includes direct section navigation.
- Makes formally bound Claude review use native `--permission-mode plan` and
  rejects an exact formal `LegVerdict` schema before provider resolution when
  any required review binding is absent.
- Provider routing, verdict schemas, review scope, and approved evidence are
  unchanged.

## 0.2.546 — 2026-08-25

- Prevents worktree-first reviewers from invalidating their own leg by running
  repository-wide path enumeration, status, or search commands that expose an
  excluded path name. Review starts from the authenticated current-round diff,
  then uses only explicit approved paths or pathspecs.
- Provider routing, verdict schemas, and review scope are unchanged.

## 0.2.545 — 2026-08-25

- Aligns provider-native JSON Schema, strict local `LegVerdict` validation,
  and both review prompts on clean POSIX result paths. Leading/trailing slash,
  backslash, empty or exact dot/dotdot components, ASCII controls, and DEL are
  rejected before a completed leg can self-invalidate during local admission.
- Preserves ordinary relative paths, spaces, hidden names such as `.gitignore`,
  and names such as `..hidden`; provider routing, retry behavior, and review
  capability are unchanged.

## 0.2.544 — 2026-08-25

- Raises the formal AGY floor to 1.1.20 and restores native `--json-schema`
  enforcement for `--mode plan` after an authenticated Business Sign-In probe
  proved the current CLI returns a schema-validated terminal
  `structured_output`.
- Treats human-readable response drafts and finish diagnostics as non-verdict
  transport, then repeats strict local `LegVerdict` and exact review-binding
  validation before admitting the Google leg.

## 0.2.543 — 2026-08-22

- Post-completion `step_update` telemetry is diagnostic vendor output, not a
  verdict-admission schema. Added fields, changed optional arguments,
  denied attempts, and conflicting duplicate progress events no longer
  retroactively invalidate an otherwise valid terminal review.
- Keeps static-review containment at the prompt, native `--mode plan`, and the
  explicit deny transaction. Local `LegVerdict` and review-binding validation
  plus round-integrity verification remain the admission gates.

## 0.2.542 — 2026-08-21

- Raises the formal AGY floor to 1.1.17 and restores native `grep_search` using
  only its documented `SearchPath`, `Query`, and optional public arguments.
- Keeps the three required family legs, native CLI sign-in, plan-mode static
  boundary, local verdict admission, and fail-closed round lifecycle unchanged.

## 0.2.541 — 2026-08-20

- Makes the formal Google-family prompt explicitly forbid command, write,
  experiment, notebook, subagent, browser-actuation, and scratch-space tools;
  unresolved static uncertainty must be reported in `open_questions`.
- Aligns the prompt with the deployed settings transaction: MCP calls are
  denied, conditionally authorized external evidence uses AGY native
  official-web reads, and headless auto-approve removes interactive prompts
  without removing explicit deny entries.
- Aligns Google source inspection with observed AGY 1.1.16 behavior: native
  `list_dir`, `find_by_name`, and `view_file` may be used as needed inside the
  prepared directory. Formal review excludes `grep_search` because AGY 1.1.16
  intermittently rejects public-schema-valid calls before result admission.
  Each view uses the required `AbsolutePath` argument, while large files use
  explicit positive-integer `StartLine` and `EndLine` ranges. `ContentOffset`,
  `IsSkillFile`, and implicit another-page continuation remain forbidden.
- Historical 0.2.541 behavior, superseded in 0.2.543: the wrapper scans formal
  `step_update` telemetry, admits only the fixed native
  read/search tool set, and terminates the leg as `tool-contract-violation` for
  any other tool, non-object parameters, a missing or non-integer step index, or
  conflicting duplicate step telemetry.
- Repairs the formal `--mode plan` structured-output regression by omitting the
  unsupported native `--json-schema` finish contract, requiring the terminal
  `response` to contain one JSON object, accepting AGY's optional single
  Markdown fence around that object, and applying strict local `LegVerdict` and
  exact review-binding validation. Native personal and Gemini Enterprise
  Business Sign-In and the transient permission-deny transaction remain
  unchanged.
- Adds dedicated RED/GREEN route contracts and authenticated Business Sign-In
  probes for the plan-mode local-validation path.
- Marks superseded AGY plans as historical, records the 1.1.16 denied-write
  runtime proof, and makes the one-view instruction worktree-path neutral.

## 0.2.540 — 2026-08-19

- Runs formal AGY review in native `--mode plan` so headless Google-family legs
  use read-only search and file-view tools instead of requesting denied shell
  commands after returning a verdict.
- Raises the formal AGY floor to 1.1.12, the first release that applies
  `--mode` in headless `-p` runs, while preserving personal and Gemini
  Enterprise Business Sign-In and the five-deny settings transaction.
- Adds RED/GREEN wrapper and distribution contracts plus a real authenticated
  plan-mode spike that completes with a schema-bound terminal verdict.

## 0.2.539 — 2026-08-14

- Makes the formal Google leg use the deployed Claude-led AGY behavior: native
  personal or Gemini Enterprise Business Sign-In, `--sandbox read-only`, the
  transient five-deny global-settings transaction, and the wrapper-owned
  headless adaptation with its operator opt-out and intent-only residual. This
  0.2.539 permission statement is historical; 0.2.541 supersedes its intent-only
  residual with explicit deny enforcement plus separate round-integrity
  detection.
- Removes API-key, ADC, Vertex, SDK-enterprise, cloud-project, location, and
  quota route selectors from the formal AGY child without reading their values;
  TRIAD never switches accounts or falls back to another provider.
- Validates the settings transaction during provider-free preflight, preserves
  the selected AGY authentication class on failure, and makes the standalone
  Gemini wrapper explicitly ineligible as a formal Google-leg substitute.
- Adds focused restoration, provider-failure, preflight-failure, bootstrap,
  distribution, and skill behavior regressions while preserving the copied
  Claude settings helper byte-for-byte.

## 0.2.538 — 2026-08-13

- Binds the formal Claude verdict schema to the exact review ID, Claude family,
  and content digest before provider generation, then repeats those equality
  checks during local admission.
- Rejects partial, malformed, or non-formal binding arguments before provider
  resolution while preserving generic structured-output compatibility.
- Synchronizes the canonical and standalone published Claude review routes and
  pins both surfaces with regression tests.

## 0.2.537 — 2026-08-12

- Requires every reviewer to copy the complete review ID, family, and content
  digest directly from the single canonical metadata record and compare all
  three values character-for-character before returning its verdict.

## 0.2.536 — 2026-08-12

- Binds the formal Antigravity verdict schema to the exact review ID, Google
  family, content digest, and repository-relative inspected-surface shape before
  generation, while retaining the local semantic checks after generation.
- Makes any required-leg infrastructure failure invalidate the whole round
  immediately: running sibling provider process groups are terminated and
  reaped, every current-round verdict is discarded, and only a fresh review ID
  may be used after the infrastructure defect is repaired.

## 0.2.535 — 2026-08-12

- Keeps operational three-family review prompts under the Codex leader and
  makes skill/prompt best-practices review an explicit-only workflow rather
  than an automatic attachment to ordinary review rounds.
- Makes staged and unstaged worktree fingerprints independent of mutable Git
  diff presentation settings and external textconv filters.
- Refuses `assume-unchanged`, `skip-worktree`, and sparse-checkout states that
  can hide tracked mutations from both status and diff fingerprinting.
- Opens selected regular-file leaves without following a raced-in symlink,
  rejects a raced-in FIFO without blocking, and streams digest-only reads in
  fixed-size chunks while preserving the existing digest and symlink-record
  formats.
- Defines the reviewer deployment-context and untrusted-input boundary contract
  in both prepared-directory and worktree prompts without changing the verdict
  schema, provider routes, or review-root protocol.

## 0.2.534 — 2026-08-11

- This is the first immutable release tag containing the post-`v0.2.533`
  review-lifecycle revision already merged to `main`; the public `v0.2.533` tag
  predates those bytes.
- Publishes the unique-ID system-temporary review lifecycle, exact member-list
  copying, canonical `SOURCE_SHA256SUMS` manifests, metadata-bound prompts and
  verdicts, prepared-directory plus prepare-source-bound and member-rechecked
  canonical-worktree integrity verification, exact-root cleanup, current-root wrapper logs, and
  the documented packaged AGY headless selection without changing user settings.
- Qualifies the focused-review benchmark so its preregistered 3/3 recall is
  distinct from the amended checked-in 4/4 aggregate.
- Defines how non-blocking hardening suggestions, missing correctness context,
  and correctness-relevant surfaces omitted from a prepared directory travel
  through the existing `Minor` and `open_questions` carriers without expanding
  the verdict schema or path-root protocol.
- States the exact native-tool containment residual: the prepared-directory and
  canonical-worktree fingerprints do not prevent or detect mutations in
  Git-ignored worktree paths not selected as packet members or elsewhere, or
  network egress; final verification discards rather than prevents verdicts
  produced from mid-round tampered bytes.
- Tightens the review skill instructions with shell-safe path arguments,
  explicit metadata binding, exact manifest coverage, pre-root failure cleanup,
  and direct leg-contract navigation.

## 0.2.533 — 2026-08-05

- Replaces batched review evidence with one focused directory and one strict
  Claude, Google, and fresh Codex `LegVerdict` per round.
- Retains the formal Claude leg's existing 1,800-second deadline and adds an
  explicit 1,800-second deadline to the selected AGY leg; the AGY wrapper default
  and separately authorized Gemini fallback remain unchanged, and shorter leader
  polls remain wake-up boundaries rather than provider failures.
- Preserves provider-native, installed CLI, and configured MCP read/search
  tools for formal review, forbids only mutation, external-state change, and
  candidate execution, and requires `SOURCE_SHA256SUMS` in every managed
  lifecycle `shared/` directory produced by `prepare`.
- Qualifies the packaged AGY child's `always-proceed` selection in formal routing
  and documents that configured wrapper allowed roots must include the canonical
  system temp base used by formal review paths.
- Makes every packaged headless AGY call internally insert
  `--dangerously-skip-permissions`; callers do not pass the flag. This does not
  edit user settings, add a sandbox or command-specific allowlist, or suppress
  installed CLI, MCP, read, or search tools. The review prompt controls the
  no-mutation boundary, and a denied or invalid leg requires a fresh-ID
  complete restart.
- Retains the existing caller-facing `--preflight-only` version/route receipt;
  it does not inspect or gate permission state. Only the rejected permission
  `--init-preflight` and `--expected-permission-mode` paths remain removed.
- Implements the unique-ID system-temp lifecycle guarantee: exclusive
  `prepare`, exact JSON member-list source copying, current-packet manifest
  validation, exact-root `cleanup`, and next-prepare cleanup for managed roots
  inactive for strictly more than 30 days.
- Makes `prepare` require exactly one non-empty `--required-members-json` array
  of unique paths and reject repeated arguments, duplicate paths, or any required
  path absent from the full member list before root creation.
  This replaces the fallible leader-side subset command without adding another
  file, subcommand, Git inference, state record, lock, or registry.
- Defines the member list as a sorted JSON array of non-empty normalized POSIX
  relative paths and generates `SOURCE_SHA256SUMS` exclusively through the
  lifecycle tool. The manifest is a sorted JSON array of exact decoded
  `{path, sha256}` objects in canonical bytes, matching capture validation and
  rejecting even a semantically equivalent manual reformat before review.
- The lifecycle reader rejects non-regular member-list nodes before reading and
  maps prepared-file I/O failures to the controlled lifecycle error instead of
  blocking on a FIFO or leaking a traceback.
- Every rendered prompt carries dynamic values only in one canonical
  `Review metadata: ` JSON record, so quotes, backslashes, line controls, and
  Unicode separators are not reinterpreted as prompt framing.
- Makes the exact digest printed by `capture` the only supported digest handoff
  into prompt rendering and verdict validation. Leaders do not parse snapshot
  fields to recover or recheck it; the packaged `verify` command owns final
  snapshot validation.
- Aligns three reviewed contract edges without adding lifecycle machinery:
  out-of-base lifecycle-shaped paths report the boundary error before review-ID
  parsing, managed JSON records use canonical compact serialization with one final LF, and
  rendered prompts carry the governing affected-consumer tracing instruction.
- Creates `.last_activity` only after every exact source copy succeeds, uses a
  regular non-symlink marker mtime when available, and uses the exact managed
  root mtime for sweep and successful lifecycle CLI activity only when that
  marker is absent or safely identified as unsafe. Marker inspection or update
  failure remains best-effort and does not change the completed operation
  result; no second completion marker or lifecycle registry is added.
- Preserves the owner-approved prepared-directory digest algorithm, including
  its symlink and unsupported-entry rejection. The reviewed `git hash-object` replacement proposal is not adopted;
  a reviewer finding alone does not reopen that decision.
- Treats review IDs as single-use and relies on exclusive root creation for
  collision handling, without adding `flock`, lock files, registries, or
  background coordination.
- Excludes the currently requested ID from the 30-day stale sweep, so an old
  same-ID root still collides instead of being deleted and silently reused.
- Binds source copying to no-follow file descriptors, rejects lifecycle-shaped
  paths outside the current temp base, reports ineligible managed-prefix roots,
  rejects member paths with no POSIX component, maps unrepresentable path input
  to the controlled error contract, and never treats a remaining dangling
  symlink as successful cleanup.
- Rejects capture/render/verify for a canonical managed review root itself and
  every descendant other than its exact `shared/` child.
- Makes lifecycle verification reuse the existing packet validator before
  reporting success and brackets worktree fingerprinting with packet-digest
  checks; digest equality does not replace semantic packet and manifest validation.
- Routes formal wrapper logs into the configured current review root, reports a
  real configured review-root storage error as unavailable for either successful
  or failed provider results, and does not fall back outside that root. Advisory
  lock contention or attestation skips and post-append rotation failure do not
  mislabel a healthy successful result. Unconfigured wrapper fallback behavior
  remains unchanged.
- Makes the current owner-supplied task or explicitly designated executable
  plan the `triad-cross-family-review` execution authority. It must carry every
  retained or rejected decision needed for execution; an omitted needed
  decision requires owner clarification, not runtime recovery from this file.
- Repeats complete three-family rounds after bounded fixes until unanimous
  admitted `SAFE`, conflict, oscillation, invalidity, or an owner decision.
- Requires owner approval before design, specification, capability,
  generalization, or scope changes; external reviewers never write code.
- Migrates AGY to the 1.1.10 native `stream-json` and `json-schema` contract,
  uses the exact `gemini-3.1-pro-high --effort high` route, invalidates every
  exposed model conflict, and removes PTY, sentinel, sandbox, caller-facing
  permission controls, packet, batch, and receipt runtime paths.
- Requires packaged-byte and fresh-process evidence before a distribution claim.
- Limits the separately authorized formal Gemini fallback to one provider call;
  capacity failure and invalid structured output are terminal without hidden
  capacity or schema-repair calls. The ceiling applies to both supported
  packaged `LegVerdict` operand syntaxes.
- Records `unexposed` runtime identity when an AGY request times out before an
  init event can expose the selected model.
- Rejects benchmark inputs with zero cases or zero planted findings, and adds a
  clean-HEAD distribution verifier that stages exact archive bytes, compares
  load-bearing hashes, and runs tests from the extracted package.
- Records a two-round runtime benchmark: six total provider calls, 3/3
  preregistered defect recall, 3/3 confirmation `SAFE`, zero admitted mutations,
  and an 87.5% call reduction against the captured 24-call batch plan. `LOCAL-2`
  was added to the expected IDs after reviewer output, so the checked-in 4/4 and
  zero-false-finding aggregate uses amended ground truth; the call and artifact
  measurements are unaffected.

## 0.2.532 — 2026-08-03

- Adopts AGY 1.1.10's repaired headless model-selection contract for formal
  Google review. Authenticated `agy --version` must report 1.1.10 or newer,
  authenticated `agy models` must expose catalog selector
  `gemini-3.1-pro-high`, and the outbound model argument
  `gemini-3.1-pro-high` uses no `--effort`. The display-label compatibility
  route is historical; generic wrapper model/effort passthrough remains
  unchanged. This 0.2.532 route is historical and superseded by the exact
  0.2.533 route above.
- Candidate release: provider, user, and project settings now own permission
  selection and workspace trust. TRIAD does not install or inject a permission
  profile, command rule, pre-spawn `shell_environment_policy`, read-only repair
  agent, sandbox mode, or bypass. Trusted terminal/Python/`PATH` startup remains
  a prerequisite; wrapper child-process scrubbing remains after trusted startup.
  This 0.2.532 permission statement is historical; 0.2.533 supersedes it with
  the disclosed wrapper-internal AGY flag and no user-settings mutation.
- Binds the full diff to the complete affected-source closure and exact current
  candidate bytes. Formal plan and pre-merge gates include all repository test
  source for this release, while normal SDD implementation review includes
  relevant test source. Every required family reviews every affected production
  source in every deterministic batch with source-grounded observations, exact
  full-file ranges, and strict digest-bound coverage admission.
- Retains the packaged `FormalReview` operand and unbatched `formal-gate` result
  only for explicit compatibility callers. Operational pre-merge review uses
  `batched-full-coverage` and the strict `BatchReceipt` contract; the two result
  shapes are not interchangeable.
- Makes native AGY `permission-unavailable` a terminal post-dispatch result.
  Ordinary/non-formal Gemini fallback is limited to no-final-summary exit `4`
  plus the wrapper-owned pre-submission `PtyStartError` diagnostic. Every
  final-summary result is fallback-ineligible. Missing/invalid `TRIAD_AGY_BIN`
  and missing `agy` on `PATH` are direct route-setup errors, not fallback
  triggers.
- Requires separate owner authorization for an exact formal Gemini route and
  preserves the same immutable prepared directory, prompt-controlled no-edit
  contract, digest/mutation invalidation, full batch matrix, and strict
  admission. An unavailable required family leaves an invalid round.
- Replaces the installed repair Custom Agent and apply launcher with a fresh
  native proposal-only child and a bootstrap-printed login-shell
  `python3 bin/apply_patch.py` owner argv carrying the same explicit pinned
  `--classifier-file` used by provider launchers.
- Removes wrapper `--sandbox` flags and current permission-controller setup.
  Install/remove clean up only exact plugin-owned legacy profiles, rules,
  repair registration, pre-spawn environment-policy fragments, and retired
  launchers; owner-authored settings and credentials are preserved.
- Current non-UTF-8 source fails closed with `non-UTF-8 source`; it cannot be
  omitted from closure. Candidate verification, formal admission, installation,
  and publication remain pending and are not release facts in this changelog.

## 0.2.531 — 2026-07-25

- Adds one provider-neutral review prompt contract for Claude, Google-family,
  and fresh Codex legs. It records the review mode, objective, perspective,
  provider and destination, approved and excluded data, test-source boundary,
  digest, inspection rules, evidence rules, and selected result profile before
  dispatch.
- Separates `consult`, `advisory-review`, and `formal-gate` result profiles.
  Formal review retains the existing semantic verdict, evidence, citation,
  digest, and invalidation rules; consult and advisory results cannot be
  promoted to formal gate passes.
- Requires explicit invocation for Claude, Antigravity, and Gemini provider
  dispatch skills. Implicit cross-family activation may prepare a bounded review
  but waits for an explicit owner request or matching standing authorization
  before sending repository data externally.
- Replaces broad independent-opinion defaults with prompts that require the
  objective, approved data, exclusions, and result profile. Wrapper, model,
  effort, fallback, extraction, repair, and AGY compatibility behavior remain
  unchanged.

## 0.2.530 — 2026-07-25

- Revalidates the formal AGY route against authenticated AGY 1.1.7. Controlled
  runtime probes and AGY's `/model` response exposed both
  `--model gemini-3.1-pro-high` and
  `--model gemini-3.1-pro --effort high` as Gemini 3.6 Flash High, while
  `--model "Gemini 3.1 Pro (High)"` with no `--effort` exposed Gemini 3.1 Pro
  High. The current formal display-label route therefore remains selected.
- Requires every future AGY update to compare the completed catalog selector,
  base selector plus effort, and current display-label control as separate
  runtime probes. Catalog presence or provider acceptance alone never
  authorizes a formal-route change; exposed identity must also agree.
- Keeps the wrapper transport unchanged because its exact `--model` and optional
  `--effort` passthrough already supports all three candidates without
  inventing an effective model.

## 0.2.529 — 2026-07-23

- Applies the owner-approved minimal formal-review correction: formal plan and
  pre-merge gates use one leader-prepared shared review directory containing
  current approved production source, configuration, and documentation. Project
  instructions or the owner supply exact test-source exclusions; if unavailable,
  stop and ask the owner. Every leg receives the same directory and task. No
  prompt inlines a diff or file body. Record one simple content digest before
  dispatch and compare it after every required leg terminates; a mismatch
  invalidates the round. Normal SDD implementation review includes relevant
  test source, and classify every test failure as production defect,
  test-case defect, or intentional specification change before a formal gate.
- Historical R14-R17 path-list attempts remain preserved verbatim as historical
  evidence and do not direct the current shared-directory flow. Provider
  authorization, route selection, and result handling remain governed by their
  existing skills.
- Keeps ordinary/non-formal fallback available after proven pre-submission agy
  unavailability and centralizes the complete formal Gemini admission policy in
  the [formal reviewer routing contract](skills/triad-cross-family-review/references/reviewer-routing.md).
  The shipped distribution carries no qualifying proof and runs no automatic
  enforcement probe, so formal fallback remains closed by default.
- Uses fresh Codex `gpt-5.6-terra`/`xhigh`, Claude `opus`/`xhigh`, and primary
  agy authenticated `agy models` catalog selector `gemini-3.1-pro-high`; its
  exact outbound model argument `Gemini 3.1 Pro (High)` with no `--effort`.
  Sol and Fable remain conditional long-running escalation routes rather than
  routine reviewers.
- Keeps ordinary `codex` as the normal path, leaves the owner's approval,
  reviewer, sandbox, and Auto-review policy unchanged, installs exact wrapper
  rules with `decision = "prompt"`, and adds a provenance-marked native
  loader-environment guard before those launchers execute. Agent Review requires
  `on-request`/`auto_review`; granular policies must also keep `rules` and
  `sandbox_approval` interactive. Commit, push, install, merge, tag, and release
  remain separate owner decisions.
- Keeps agy's own-line truncation marker fail-closed as terminal
  `truncated-answer` while requiring a new bounded, compact read-only dispatch;
  it does not restore the 0.2.528 generic `write_file` or sandbox-bypass
  workaround.
- Keeps the hand-maintained migration rules on the same Agent Review `prompt`
  boundary as generated rules, and preserves repair-analyzer registration order
  across repeated installs when `config.toml` was initially absent, its managed
  environment policy was edited, or owner keys were appended later.
- Removes the expired `--check`/`--uninstall` aliases. The legacy profile uses
  `TRIAD_BOOTSTRAP_INSTALL_CODEX_PROFILE=1`; the shell entry requires both that
  flag and `TRIAD_BOOTSTRAP_INSTALL_SHELL_ENTRY=1`. Ordinary installs continue
  to use `--install`/`--remove` and plain `codex`.
- Prevents a late repair-analyzer registration failure from publishing provider
  wrapper launchers, `triad-apply-repair`, analyzer/registration, command rules,
  or the legacy shell entry, avoiding a partially activated install.
- `--model` and optional `--effort` pass through unchanged to agy; preflight
  reports the requested `model` and `effort` only, while provider identity is
  admitted separately when exposed and recorded as `unexposed` when absent.
- Avoids a registration-only backup on a fresh config and keeps malformed
  registration edits fail-closed during removal.
- Preserves a pre-existing empty `config.toml` across install/remove while still
  deleting a bootstrap-created config that did not exist before installation.
- Scopes absent-file restoration to the case where both provenance-marked managed
  registration and environment-policy blocks remain intact; owner files and
  altered or partial managed blocks are preserved.
- Keeps the loader-environment guard when command-rule publication is opted out
  but owner-maintained rules remain at the configured path and may still launch
  the managed wrappers.
- Removes the managed separator with the loader guard so a pre-existing owner
  config that lacked a final newline round-trips byte-for-byte.
- On upgrade, a plain install retains exact managed legacy profile and
  `codex-triad` shell artifacts and warns with their paths; it never deletes
  them automatically. Use deliberate `--remove` followed by ordinary
  reinstall, or explicitly opt into the legacy profile and shell entry. An
  unsafe or unreadable unselected path is reported with its refusal detail but
  is not followed or changed, and selected ordinary installation continues;
  selected profile, rules, and shell targets remain strict.
- Ordinary `codex` remains the normal start path. The retired no-prompt
  `allow` posture is not restored; exact launcher rules remain `prompt`.
- A pre-0.2.529 config that was initially absent but carries stale
  `original config existed = true` provenance is left as a safe zero-byte file,
  because it is indistinguishable from a genuinely pre-existing empty file.

## 0.2.528 — 2026-07-22

- Added terminal `truncated-answer` detection for agy's lossy own-line
  `<truncated N bytes|lines>` marker. This release also documented an
  absolute-path `write_file` workaround; 0.2.529 supersedes that workaround
  with the bounded, compact, read-only re-dispatch contract.

## 0.2.527 — 2026-07-21

- Gives every Pydantic Antigravity call one JSON-body-plus-sentinel response
  contract; schema repair rebuilds from the unsealed prompt and uses the same
  sealer instead of stacking conflicting output instructions.
- Treats an Antigravity terminal `DONE` whose `truncated_fields` includes
  `content` as incomplete and falls back to the existing PTY extraction path.
- Lets a byte-identical sealed review snapshot move between packet parents while
  retaining its generated directory name as the logical snapshot identity;
  renaming still invalidates verification.
- Installs the exact read-only `triad-repair-analyzer` registration and stable
  `triad-apply-repair` argv launcher with transactional, provenance-checked
  install and removal.
- Bootstrap performs no provider, authentication, or model probes. It prefers
  `agy` and reports a discovered `gemini` executable only as a fallback
  candidate; the formal workflow accepts that Gemini Enterprise/Business,
  Vertex, or API-key route only after owner-terminal proof.
- Keeps wrapper file IPC shell-safe, preserves fresh concurrent run logs during
  age-floor pruning, and renders dynamic owner commands from argv with Python
  `shlex.join`.
- Verified the shipped test suite on macOS and Ubuntu 24.04 using Python 3.12;
  bootstrap verification does not invoke a provider CLI.
- Formal sealed calls verify `PACKET_SHA256, SHA256SUMS, and INPUT_SHA256SUMS`
  before provider resolution, so cached workspaces cannot substitute review
  evidence. `schema-fail is terminal for that invocation`; a leader may make an
  explicit new invocation after deciding what to do.
- Uses the packaged `FormalReview` operand and one
  `Critical | Major | Minor` contract across providers. Claude and Gemini now
  carry the paired sealed-packet context through initial validation;
  the model verifies manifest-listed citation bytes and line ranges. Gemini is
  advertised only as a proven pre-dispatch agy-unavailability fallback.
- Historical behavior kept provider results authoritative when audit/debug
  storage failed and used unique private file IPC if the configured run-log root
  was unavailable. 0.2.533 supersedes the configured-root fallback; only an
  unconfigured primary log root may use the private temporary fallback.
- Pins one canonical classifier path into provider/apply launchers and closes
  repair-bootstrap overwrite/removal races with private quarantine plus
  no-clobber publication and recovery.
- Preflights all three provider wrapper command targets before the first
  persistent bootstrap mutation, and stops without partially installing other
  artifacts when any target is unsafe or unmanaged.
- Rejects Python runtime paths that portable macOS/Linux shebangs cannot encode.
- Uses collision-resistant native subagent task labels with explicit collision retry, leaves identical versus perspective-split
  prompt strategy with the leader unless the owner constrains it, and keeps nonterminal tool
  handles pending through event-driven status checks; poll timeouts are wake-up boundaries only.
- Cleans managed UUID/file-IPC entries older than 3,600 seconds best-effort before
  provider execution for each normal non-`--repair-mode` wrapper invocation that reaches its
  dispatch driver, and before Antigravity `--preflight-only`; cleanup errors never block dispatch
  and no perfect garbage collector is claimed. Bootstrap newly publishes only the three
  provider wrapper commands; `triad-setup` and `triad-doctor` are remove-only
  legacy cleanup names. Provider installation and login remain user-owned in a
  normal authenticated terminal, with no credential copying, sandbox-login
  attempt, account-provisioning flow, or authorization store.
- Rejects unlisted files and filesystem objects in a sealed review packet,
  preflights foreign profile/rules files before command publication, preserves
  malformed shell RC blocks, and claims managed profile/rules/legacy-agent
  inodes before removal.
- Distinguishes a genuine first-attempt AGY executable start failure from a
  vendor process that exits 127, bounds the PTY start handshake by the existing
  timeout, and keeps prompt/cwd/resource failures ineligible for Gemini
  fallback.
- Writes and prunes failure run logs through descriptor-bound, no-follow Python
  operations; a symlinked log ancestor or foreign symlink/hardlink leaf is left
  untouched and primary storage falls back to unique private file IPC.
- Recognizes public wrapper ownership only from the exact generated command
  grammar, so copied marker text cannot authorize install-time replacement or
  removal of an unrelated executable.
- Treats every packet/review identity mismatch as an invalid formal leg outside
  `FormalReview`, and injects the complete canonical nested finding schema plus
  verdict rules into every external formal-review prompt.
- Runs transaction finalization and rollback for mutation-time interrupts as
  well as ordinary errors, and suppresses an already validated Antigravity
  answer when settings restoration fails.
- Registers rollback state before public `rename`/`link` mutations, binds each
  managed command's shebang interpreter to its exec interpreter, recognizes
  only exact current or shipped legacy pin/command ASTs, and rechecks IPC age
  on the final held descriptor before stale or cap-based deletion.
- Makes formal review input code-complete for the scoped repository, treats the
  diff only as a navigation index, validates native Codex JSON through the same
  packaged sealed-packet schema, and defines deterministic no-summary wrapper
  handling without inventing repair or Google-fallback evidence. The packaged
  Python snapshot helper keeps complete enumeration evidence in file IPC while
  returning only a compact path/hash receipt on stdout.
- Publishes managed shell-RC changes and legacy repair-agent quarantine through
  exact-state Python transactions, and writes Antigravity settings through
  unique no-follow/no-clobber temporary inodes instead of predictable paths.
- Keeps snapshot source reads beneath a retained repository descriptor, refuses
  filesystem entries Git cannot safely enumerate, normalizes sealed executable
  modes, and streams candidate verification. Personal migration templates no
  longer contain fleet deployment or managed-configuration instructions.
- Declares the formal-review runtime dependency in `requirements.txt`; bootstrap
  feature-probes Pydantic 2 before mutation and prints an argv-safe command for
  the owner-selected Python instead of installing packages itself.
- Refuses a managed shell-entry install during preflight when owner bytes lack a
  final newline, before any persistent install mutation. Documentation now states
  the actual default: exact installed wrapper launchers are auto-approved by
  generated rules, while unrelated commands remain `on-request`.
- Pins audit prompt redaction in every generated provider launcher, including the
  normal profile start that does not use the optional hardened shell entry.
  Sealed Antigravity prompts now place trusted packet identity inside the request
  before applying the existing schema wrapper, keeping the complete
  `FormalReview` JSON instruction last.
- Rejects a symlinked Antigravity `settings.json` before starting a settings
  transaction, preserving both the link and its target.
- Formal Google review prompts put fenced runtime evidence before a compact
  complete-envelope contract, include SAFE and NOT-SAFE few-shots, require
  concrete packet-relative `path:line` locations and empty arrays for no
  issues, and bind both the trusted review ID and packet hash.

## 0.2.526 — 2026-07-18

**Cross-family review v0.17.0 — CONFLICTED verdicts CALL THE OWNER.**
The consolidation rules gain a CONFLICTED round class: a head-on
same-decision contradiction between review legs, with both sides
surviving the deterministic fact-check probe, triggers an IMMEDIATE
owner call (push notification where available, else an OWNER-CALL
conflict table) instead of leader-side compromise adjudication;
non-conflicted findings keep converging in parallel. Probe-refuted
sides, complementary findings, and same-defect convergence remain
non-conflicts (rules 4b/4c/12 + Flow step 5).

_(Prior release 0.2.524 — **claude worker `--model` dispatch-time
selection**: `claude_wrapper.py` accepts `--model <alias-or-name>`,
free string, never pinned in code; `--effort` already wired.)_

_(Prior release 0.2.521 — **agy ≥1.1.3 headless permission fix**: the
wrapper version-gates `--dangerously-skip-permissions` on agy ≥1.1.3
so the soft-denied headless leg runs again. The flag auto-approves
permission prompts, while the injected deny rules retain precedence
and `--sandbox` stays in the provider argv. Strict deployments can opt
out with `AGY_NO_HEADLESS_AUTOAPPROVE=1`.)_

**Review orchestration discipline** (from an earlier release's
hardened-audit custody + agy extraction strictness + review-packet
lifecycle):

- The cross-family-review skill now spells out the LEADER's
  consolidation role (fact-check every finding with a deterministic
  probe, classify the round CONVERGING vs OSCILLATING, and hand an
  oscillating round's conflict table to the user instead of another
  round) and hub-and-spoke leg orchestration (one generous
  event-driven wait per leg — a wait timeout is a wake-up boundary,
  not a failure; steer a running leg instead of respawning it), and
  recommends pinning the fresh reviewer as a `.codex/agents/`
  custom agent with `sandbox_mode = "read-only"` plus a high
  reasoning effort so both are config-enforced per spawn.
- Redact mode (hardened default via bootstrap): the durable audit now
  stores `stdout`/`stdout_head`/`stderr` as `"<redacted>"` plus
  lengths on every record and caps `extraction_error` at 500 chars;
  the transient failure run-log keeps full copies. NOTE: audit files
  written by earlier hardened installs may contain full non-ok
  streams — rotate/purge them once.
- The antigravity pty-fallback extractor accepts its completion marker
  only when TERMINAL (whitespace-only tail AND newline-preceded, per the
  sealed prompt's own-line instruction); a truncated run whose only
  marker is an early echo fails closed instead of returning a partial
  answer as ok.

Built from the Triad source of truth. Full history: https://github.com/codefoundry-io/triad-codex-dispatch/commits/main (each release commit summarizes its delta).
