# Review context implementation plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Implement issue 39's explicit common instructions and route-specific context controls without conflating exec autoload with native inheritance.

**Architecture:** Extend the sealed v2 request and existing renderer. Keep native role selection in the host adapter and Claude omission controls in the child environment. Record exposure limits separately from requested controls.

**Tech Stack:** Python 3.12+, existing v2 lifecycle, pytest, source TRIAD skill.

**Spec:** `../triad-dispatch-lib/spec/reference/review-rules.md#R-PROMPT` (sibling repository), C87 and its `spec/decisions/2027-01-01-review-context.md`.

## Global constraints

- Owner requested source implementation after the exec/native distinction; no old-version fallbacks or global settings/auth changes.
- Source branch `codex/issue39-review-context`, based on host main `a62e4a5`; library main `01d9a62` fetched before design.
- Project leader edits source skill/tests/configuration; dedicated fresh Sol/high executor owns behavior observation. This project override restricts SDD implementation ownership to the leader; independent planning and combined task review remain delegated.
- Use Haiku or Luna for exploratory tests such as token measurements. The project's implementation roles, dedicated skill executor and formal review requirements still apply. Test models do not change production routing.
- Preserve owner-held untracked files. Do not inspect their contents. Keep the dev7 payload, schema identity and global configuration unchanged.
- The release follow-up targets 0.2.568. Align the manifest, bilingual upgrade guidance and release checks. Include the C87 preflight update diagnostic, estimated at 15 additional adapter lines. Keep PR checks, formal admission, publication and installation separate.
- Estimate: 130 production lines added, 20 removed; novel core under 150 lines across five existing modules. Tests/docs counted separately.

## Review focus

1. Exact Unicode/CRLF/blank-edge input survives all families and retry: JSON string framing, never stripping.
2. False isolation: native role feature disablement does not erase inherited instructions; missing capability is recorded, explicit unavailable selection refuses.
3. Environment scope: overrides reach only the child and pass credential scrubbing; parent stays unchanged.
4. Agent/model/effort/tool preservation: no safe-mode side effects or native-to-exec replacement.
5. Custody: instruction/profile controls are digest bound; changed input refuses collection; existing clipping and invocation checks remain.

### Task 1: Canonical rule and host controls

**Files:** `bin/review_prompts_v2.py`, `bin/review_round_v2.py`, `bin/review_adapters_v2.py`, `bin/claude_wrapper.py`, `bin/_common.py`; `tests/test_v2_review_isolation.py`; affected skill/public/security/migration docs; sibling spec decision/rule/case/log.

**Interfaces:** request `review_instructions: str` defaults to empty, validated as NUL-free strict UTF-8 before capture/preflight; renderer carries one JSON string and its SHA-256. Native capability optional `memory_disabled_agent = {agent_type, features: {memories: false}}` plus current `agent_types` list; adapter records requested control and effective status unverified. `_run_once(..., extra_env=None)` merges only scrubbed overrides into the scrubbed child mapping. Claude v2 preflight/structured execution use the same two documented disable variables.

- [x] Write failing tests; dedicated fresh executor observes 18 intended failures against canonical source, with unchanged fingerprints.
- [x] Implement smallest code and skill change, keeping legacy/raw controls unchanged.
- [x] Run the initial regressions, validators and distribution contract checks. Record the separate exploratory checks below.
- [x] Verify the corrected source at `542c03f` with a fresh dedicated Sol/high executor. The focused suite passed 23 tests. The full suite passed 2,994 with five skips. Four validators passed and all 179 fingerprints matched. The role scenario used a simulated catalog.
- [x] Independent Sol/high combined specification/quality review; reproduce findings and fix within scope.
- [ ] Complete the project's independent formal review on one unchanged basis and record its outcome separately.
- [x] Commit exact task files; report source verification and runtime/release limits in the separate host candidate PR.

## Verification commands

Run Python/tests through `/bin/zsh -lic` with escalation and an invocation-owned canonical TMPDIR per project verification policy. Focused: `python3 -m pytest -q tests/test_v2_review_isolation.py`. Complete: `python3 -m pytest -q tests --rootdir . -p no:cacheprovider`. Validate source skills with installed skill-creator `quick_validate.py`; distribution unit contracts are in the suite. Archive verification requires a clean release candidate and is outside this source-only task.

Library: `uv sync --locked`, `uv run --locked python spec/tools/check_authoring.py`, `uv run --locked python tools/sync_spec_assets.py --check`, `uv run --locked pytest -q`, both `git diff --check`.

For 0.2.568 recheck the supported CLI floor and missing-option diagnostics, release metadata, full suite and source validators. Verify the committed archive on clean native CI runners. Live native memory/profile activation and service token/quality impact remain unmeasured.

## Verification record

- Canonical source RED: fresh dedicated Sol/high executor, 18 intended failures, unchanged pre/post source fingerprints.
- Initial GREEN: 21 focused tests and all four skill validators passed. Full suite: 2,991 passed, five skipped,
  one failure in 983.50 seconds. The only failure was the source skill's 128-line body exceeding its 125-line budget.
  The entrypoint now routes context guidance through its existing lines and retains the original budget.
- Independent task review identified managed-policy qualification, native role recheck after resume/retry,
  preflight override scrubbing and Python surrogate normalization. The two code regressions failed before correction
  (two failed, five passed) and passed afterward. No parent environment or credential selector was changed.
- A supplementary Luna run checked the candidate: **297 passed in 92.03 seconds** across
  the 12 affected complete test modules (v2 isolation/adapters/prompts/context/runtime, Claude selection/agent/wrapper,
  adapter-wrapper bridge, child environment, shared runtime and distribution contract). All four validators and
  both repository diff checks passed. The prior full suite was not rerun; its one failed contract is in this passing set.
- Luna found no remaining concrete defect and confirmed the plan-only verified-role, unavailable-role and resumed-role
  controls. Its first byte fingerprint was captured during the regression run, so equality at completion is **not**
  pre-test identity proof. Preserve this limitation; do not claim fixed-executor certification or formal admission.
  The leader held host source unchanged during the run. Dedicated initial RED/GREEN captures retain their own
  pre/post proof. All test processes terminated and their exact owned temporary directories were removed.
- Library checks: 1,544 full tests passed; after final factual qualifications, 208 spec tests, authoring maps (2/2),
  generated-asset checks and diff checks passed. The library specification is independently reviewed in PR #40.
- Host: macOS arm64, Python 3.12.13, pytest 9.0.3. No native Ubuntu result is claimed here. No real provider inference,
  native profile activation, token reduction, installed-plugin exposure, new release or deployment was performed.
- The initial work mistakenly treated the exploratory test preference as an exception to the review process.
  The original Sol/high reviewer subsequently rechecked all four fixes at `5df916a` and found no further defect.
  That source review and the supplementary test run carry no formal admission credit.

Evidence is retained in the owner's workspace `_runs/issue39-red-report.md`, `_runs/issue39-green-report.md`,
`_runs/issue39-fix-red.txt` and `_runs/issue39-luna-report.md` with their command logs and receipts.
