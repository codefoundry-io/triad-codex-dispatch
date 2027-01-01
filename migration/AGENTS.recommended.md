# Recommended AGENTS.md For Triad Codex Dispatch Consumers

Use this as a repo-local `AGENTS.md` starting point for teams that install the
Codex-led triad dispatch toolkit.

```md
# Triad Codex Dispatch Usage

Run TRIAD from the same authenticated login terminal and repository worktree
used for development. Installed plugin skills load from the plugin cache in a
new Codex thread. Do not add a repo-local `.agents/skills/` mirror for this
toolkit while the plugin is installed, or Codex will show duplicate triad
skills.

Use the installed triad dispatch skills instead of invoking wrapper scripts
directly:

- `$triad-claude-dispatch` for a single-shot Claude Code consult.
- `$triad-antigravity-dispatch` for an authorized raw INVESTIGATION consult,
  including web-grounded research and live URL checks. Public v2 binds the owner's standing review-web authorization. Legacy REVIEW defaults to no web; enable its bound all-leg option only on a direct owner request for that round.
- `$triad-gemini-dispatch` for a standalone authorized Gemini CLI compatibility
  consult; it does not choose or lead a formal Google-family review.
- `$triad-cross-family-review` before risky merges.

Documentation calls the `gemini` executable route Legacy Gemini CLI. Keep actual
authentication identifiers and supported-version preflights unchanged.

Keep the existing project gate on its selected protocol. When the owner/project
explicitly selects public v2, follow the installed skill's `public-v2-review.md`
procedure for the named roster, generated invocations, actual host evidence and
same-basis retry; the legacy formal route and failed-round rules below do not
replace that procedure. Every selected enabled v2 entry explicitly approves,
including informational entries; any nonempty roster is valid regardless of
family count. Use the request's review_kind for plan versus code purpose and
retain current evidence through the existing export/cleanup lifecycle. Candidate
schema presence alone does not select v2 or adopt a revision tag.
For new native v2 attempts, submit the allocated short message verbatim.
Supply applicable authorized review instructions through `review_instructions`, without operator
memory. Follow the skill's context-controls reference for a currently exposed memory-disabled native
role and preserve any allocated `agent_type`. Fresh history does not erase inherited instructions;
record unavailable controls without silently switching routes or editing global settings.
Use the public v2 procedure to record observed delivery failures. Keep old
inline rounds on their retained toolkit.

For formal review, record `personal-google` or `gemini-enterprise` before any
family starts. Personal Google Sign-In requires AGY. Gemini Enterprise OAuth
prefers AGY and selects Gemini CLI only when AGY is absent. Freeze the selected
route by exclusive-creating one review-ID selector receipt, preflight it once,
then pass that selector and canonical preflight receipt through every render and
Google dispatch; bind both receipt SHA values plus the selected model and effort into
the common review digest. Never
switch after the selected provider starts or fails.

AGY legacy/v2 formal review requires explicit profile setup from the selected
toolkit's `docs/installation.md` before preflight, repeated after an upgrade
changes the packaged profile bytes; dispatch never installs or replaces them.

Once any provider leg has started, a later required-leg start or result failure invalidates
admission but already-started sibling families finish. Strictly validate their
available terminal results and run post-review integrity verification. Preserve
valid sibling findings as advisory only, reproduce and correct every in-scope
defect, then classify and correct the failed leg or verify recovery from a transient vendor incident before a fresh complete
three-family round. No sibling result admits the failed round or supplies later
admission credit.

Select provider permissions and project trust in that authenticated developer
environment before dispatch. TRIAD does not install a separate Codex profile,
rule, permission mode, or pre-spawn `shell_environment_policy`.
Formal AGY preflight and dispatch never pass `--dangerously-skip-permissions`.
Only permissive raw investigations retain version-gated headless adaptation,
unless `AGY_NO_HEADLESS_AUTOAPPROVE=1` opts out. Read-only calls select explicitly
provisioned native-tool profiles with component exclusion and require AGY>=1.2.1.
No call writes/locks/restores global settings. Legacy backup/lease residue is
preserved; explicit projects are validated without permission-file writes.
Trusted Python and `PATH` values are prerequisites. After trusted launcher and
interpreter startup, wrapper descendants remain scrubbed of loader and
interpreter injection variables.

Launch all TRIAD lifecycle, provider, test, and development commands outside the
Codex workspace sandbox under the user-selected Codex host policy. Use an
interactive workspace policy: `sandbox_mode = "workspace-write"`,
`approval_policy = "on-request"`, and `approvals_reviewer = "user"` for a human
Yes/No decision. Where organization policy permits an agent reviewer, change
only that last field to `approvals_reviewer = "auto_review"`; this changes the
reviewer, not the permission grant. Ask for the outside-sandbox launch directly
instead of first running a command that is known to fail in the workspace
sandbox. The OpenAI plugin model applies the host sandbox and approval policy to
plugin capabilities and documents no plugin-level install-time sandbox grant.
TRIAD does not install or mutate that host policy. Do not mix permission profiles
with legacy `sandbox_mode` settings.
Preserve existing config fields and tables. Set root-level permission keys before
any TOML table header, and update existing keys rather than adding duplicates.

Repair analysis uses a fresh native proposal-only child with prompt-controlled
no-edit behavior. The child reads an untrusted absolute run-log path and the
local classifier framework as needed, then returns a proposal or escalation.
When needed, it may search/fetch public sources using sanitized error/version
context and cite them in `reason`; it never sends private log content, reruns a
vendor or derives entries from errors seen only in public sources, and escalates
when necessary research is unavailable or inconclusive.
The owner applies a validated proposal locally from the authenticated terminal
with the printed absolute bootstrap command for `bin/apply_patch.py`, including
the pinned absolute `--classifier-file`. Run logs remain available as untrusted
evidence until the wrapper's age-floor cleanup; do not manually remove them
after analysis.
The applier refuses `oauth-env` proposals; authentication recovery remains with
the user. Existing curated rules, semantic checks, locking and atomic writes stay;
reason-length and entry-count caps are removed.
When loading an extension, unsupported vendor-exit classes and exit-zero entries
are ignored with a diagnostic. Valid siblings, curated authentication and source
file bytes remain intact; this does not permit new authentication proposals.
After apply, use the same command with `--verify-run-log <absolute-run-log-path>`
to verify classification from the saved failure without another vendor call.
Unchanged classes and transport failures that bypassed runtime classification are
not verified repairs. Retained nonzero vendor diagnoses follow their runtime path.
Report mismatches or unsupported records; do not admit a failed review from
this check. Only unknown/extraction-error enter repair, not timeout or auth.

The plugin-add step prints a safely quoted absolute bootstrap command from its
returned `installedPath`. Run that printed absolute bootstrap command exactly
from a normal terminal outside the plugin cache or checkout. Do not carry a
temporary plugin-path variable across terminal or process boundaries.

Installed operation resolves that canonical plugin root through its packaged
`bin/shared_runtime.py resolve --plugin-root ROOT --json`. Authenticate the returned
binding, retained toolkit and per-binding launchers before preparing a round.
Use that same toolkit for all helper, provider, schema and reference calls;
public v2 includes the returned `runtime_binding` and seals its execution context.
Run allocations exactly as returned and retain the binding through retries and
collection. Do not select Codex through an unqualified generic command, guess
from PATH/CODEX_HOME, choose the latest receipt or write a global binding export.
Ambiguous or invalid context stops preparation. Source-SOT remains direct.

During first shared migration, preserve the original command group and toolkit
until the new verified bootstrap has retained them. Shared removal unregisters
only the selected installation receipt and retains shared assets. Direct rounds
begun before migration and retained AGY legacy targets still need their original
installation; independent older AGY installers and external dependencies need
separate coordination. Follow the packaged shared-runtime guide.

For source-SOT pre-deployment staging, follow the canonical leg-contract recipe:
preserve login `HOME` and `CODEX_HOME`, and scope bootstrap's Codex directory with
`TRIAD_BOOTSTRAP_CODEX_ROOT`. This does not change provider authentication or grant
authority over other user-global paths.

An owner-provisioned dedicated AGY project can be selected with
`--project <canonical-lowercase-UUID> --cwd <absolute-review-root> --sandbox read-only`.
Follow the canonical leg contract's project record and bound web condition.
A false condition (the legacy default) requires the five raw read-only denies plus
`read_url(*)`. A true condition (public v2 standing authorization or a legacy direct
request) retains the five raw denies and refuses an existing `read_url(*)` deny
before inference without removing it.
The wrapper validates that record without a global settings lease or permission
mutation; provisioning remains separately authorized owner work. Use the same
project for preflight and dispatch, and both Pro/Flash preflights when paired.
The existing receipt hash binds its route arguments. Keep the project record
stable during the call; omission skips project-record validation. Global settings
remain untouched on either route.

Claude, AGY, and organization Gemini Enterprise OAuth are managed independently
from Codex auth. Auth failures should be surfaced to the user, not repaired by
editing the wrapper engine.
```
