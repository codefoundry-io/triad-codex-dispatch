"""Named-entry accounting uses real capture, immutable custody and v2 validation."""
from __future__ import annotations

import copy
import hashlib
import importlib
import importlib.util
import json
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "bin"))
import review_round
from test_v2_review_prompts import decoded_context
from test_review_round import worktree, _lifecycle_packet
from test_v2_producer_adapter import verdict


def implementation():
    assert importlib.util.find_spec("review_round_v2") is not None, "operational v2 collector is required"
    return importlib.import_module("review_round_v2")


@pytest.fixture
def round_fixture(tmp_path, monkeypatch, worktree):
    def build(*, make_basis=True, adapter_transform=None, request_changes=None, config_legs=None):
        mod = implementation()
        config_dir = worktree / ".agents"
        config_dir.mkdir()
        config = config_dir / "triad-review-legs.json"
        default_legs = [{
            "name": "trial", "vendor": "codex", "enabled": True,
            "acceptance": "informational", "timeout_s": 120,
            "codex": {"model": "gpt-5.6-terra", "reasoning": "high"}}]
        config.write_text(json.dumps({"schema": "triad-review-legs.v2",
                                      "legs": default_legs if config_legs is None else config_legs}))
        root, shared = _lifecycle_packet(tmp_path, monkeypatch, "v2-fixture", source_root=worktree)
        calls = []

        def adapters(roster, *, review_id, cwd, authentication_class, native_capabilities, receipt_root, attempt=1,
                     review_web_authorized=False, review_packet_dir=None):
            calls.append([entry["name"] for entry in roster["legs"] if entry["enabled"]])
            output = {}
            for entry in roster["legs"]:
                if not entry["enabled"]:
                    continue
                family = entry["vendor"]
                route = "agy" if family == "google" else None
                block = entry[route or family]
                output[entry["name"]] = {
                    "family": family, "route": route, "transport_route": route or ("native" if family == "codex" else "claude"),
                    "binary": None if family == "codex" else "/fixture/" + (route or family),
                    "cli_version": None if family == "codex" else "1.2.7",
                    "model": block["model"], "effort": block.get("reasoning", block.get("effort")),
                    "agent": block.get("agent"), "timeout_s": entry["timeout_s"],
                    "cwd": str(cwd), "capabilities_checked": True,
                    "preflight_sha256": "b" * 64 if route else None,
                    "preflight_file": None, "selector_file": None,
                }
                output[entry["name"]]["review_web_authorized"] = review_web_authorized
                if family == "codex" and review_web_authorized:
                    output[entry["name"]]["native_web_available"] = native_capabilities.get("web_available") is True
            return adapter_transform(output) if adapter_transform is not None else output

        monkeypatch.setattr(mod, "prepare_adapters", adapters)
        request = {"review_id": "v2-fixture", "project_root": str(worktree),
                   "prepared_dir": str(shared), "worktree": str(worktree), "mode": "guarded-worktree",
                   "objective": "Check complete API", "criteria": ["contract", "correctness"],
                   "approved_boundary": ["local plugin"], "authentication_class": "personal-google",
                   "native_capabilities": {"source": "native-spawn-tool", "web_available": True,
                                           "models": {"gpt-5.6-terra": ["high", "xhigh"]}},
                   "prior_residual": "Prior finding and rebuttal: no inherited approval."}
        request.update(request_changes or {})
        basis = mod.create_basis(request, root=root) if make_basis else None
        return mod, basis, root, worktree, request, calls
    return build


def start(fixture, name):
    mod, basis, *_ = fixture
    return mod.allocate_attempt(Path(basis["basis_file"]), name)


def test_invalid_roster_stops_before_adapter_preparation(round_fixture, monkeypatch):
    mod, _, root, _, request, calls = round_fixture(
        make_basis=False, config_legs=[{"name": "codex", "timeout_s": 0}])

    def forbidden(*args, **kwargs):
        pytest.fail("invalid input reached adapter preparation/provider preflight")

    monkeypatch.setattr(mod, "prepare_adapters", forbidden)
    with pytest.raises(ValueError, match='instance_path=\\["legs", 0, "timeout_s"\\]'):
        mod.create_basis(request, root=root)
    assert not (root / "basis-v2.json").exists()


def finish(fixture, allocation, *, changes=None, failed=False, reads=None,
           raw_override=None, receipt_changes=None):
    mod, basis, *_ = fixture
    expected = allocation["binding"]
    adapter = basis["adapters"][expected["leg_name"]]
    data = verdict(**expected, **(changes or {}))
    transport = {"schema_version": 2, "route": adapter["transport_route"],
                 "binary": adapter["binary"], "cli_version": adapter["cli_version"],
                 "attempt": expected["attempt"],
                 "stdin_delivery": "complete" if adapter["family"] == "claude" else "not-used"}
    # Host receipt is an observation, not model-produced verdict content.
    receipt = {"review_binding": expected, "transport": transport,
               "exit_code": 1 if failed else 0, "vendor_exit_code": 1 if failed else 0,
               "classification": "unknown" if failed else "ok", "runtime_identity": "unexposed",
               "observation_source": "native-host" if adapter["family"] == "codex" else "cli-run-log",
               "provider_reference": "fixture-terminal-" + expected["leg_name"],
               "stdout": "" if failed else json.dumps(data), "stderr": "fixture failure" if failed else "",
               "validated": None if failed else data}
    read_evidence = {"review_binding": expected, "exposure": "unexposed", "observations": None}
    if reads is not None:
        read_evidence = reads
    receipt.update(receipt_changes or {})
    return mod.record_attempt(Path(basis["basis_file"]), expected["leg_name"],
                              receipt=receipt, raw_verdict=(raw_override if raw_override is not None
                                                          else b"" if failed else json.dumps(data).encode()),
                              read_evidence=read_evidence)


def all_success(fixture):
    return {name: finish(fixture, start(fixture, name)) for name in fixture[1]["enabled"]}


def test_completed_containment_refusal_is_not_a_transport_retry(round_fixture):
    fixture = round_fixture()
    result = finish(fixture, start(fixture, "google"), failed=True,
                    receipt_changes={"classification": "admission-refused", "exit_code": 65,
                                     "vendor_exit_code": 0})
    assert result["state"] == "INVALID"


@pytest.mark.parametrize("residual", ["", '현재 rebuttal: "증거"\n```excerpt```\nUnknown: deployed context'])
def test_C62_current_residual_is_included_once(round_fixture, residual):
    objective = '지원 2.1.205; locked 2.1.280; observed 2.1.300\nUnknown: runtime'
    criteria = ['현재 계약 "검토"', 'Unknown: deployment\n`source` evidence']
    fixture = round_fixture(request_changes={"prior_residual": residual,
                                            "objective": objective, "criteria": criteria})
    _, basis, root, *_ = fixture
    task_path = root / "shared/TASK.md"
    supplied_task_bytes = task_path.read_bytes()
    (root / "results/old-transcript.md").write_text("OLD_TRANSCRIPT_SENTINEL: historical approval")
    assert basis["request"]["prior_residual"] == residual
    contexts = []
    for name in basis["enabled"]:
        allocation = start(fixture, name)
        rendered = Path(allocation["prompt_file"]).read_text()
        scope, decoded_residual = decoded_context(rendered)
        assert decoded_residual == residual
        assert scope["objective"] == objective
        assert scope["criteria"] == criteria
        assert rendered.count("Prior findings and rebuttal evidence:") == 1
        assert "OLD_TRANSCRIPT_SENTINEL" not in rendered
        contexts.append((scope, decoded_residual))
    assert all(context == contexts[0] for context in contexts)
    assert task_path.read_bytes() == supplied_task_bytes


def test_all_n_entries_and_resolved_invocations_are_bound_before_inference(round_fixture):
    round_fixture = round_fixture()
    mod, basis, root, _, _, calls = round_fixture
    assert calls == [["claude", "codex", "google", "trial"]]
    assert basis["enabled"] == ["claude", "codex", "google", "trial"]
    outputs = [start(round_fixture, name) for name in basis["enabled"]]
    assert len({row["result_file"] for row in outputs}) == 4
    assert len({row["read_evidence_file"] for row in outputs}) == 4
    for item in outputs:
        assert Path(item["prompt_file"]).is_file()
        assert item["binding"]["content_digest"] == basis["content_digest"]
        assert item["binding"]["attempt"] == 1
        assert "Prior finding and rebuttal" in Path(item["prompt_file"]).read_text()
        invocation = item["invocation"]
        if item["binding"]["family"] == "codex":
            assert invocation["tool"] == "collaboration.spawn_agent"
            assert invocation["arguments"]["fork_turns"] == "none"
            assert invocation["arguments"]["model"] == basis["adapters"][item["binding"]["leg_name"]]["model"]
            assert invocation["arguments"]["reasoning_effort"] == item["adapter"]["effort"]
            assert invocation["arguments"]["task_name"].endswith("_1")
            assert "Prior finding and rebuttal" not in invocation["arguments"]["message"]
        else:
            assert "input_file" not in item
            assert invocation["argv"][invocation["argv"].index("--prompt-file") + 1] == item["prompt_file"]
            assert "--expected-leg-name" in invocation["argv"]
            assert "--expected-attempt" in invocation["argv"]
            assert str(root / "results" / item["binding"]["leg_name"]) in invocation["env"]["TRIAD_DISPATCH_LOG_DIR"]


def test_unfinished_entry_blocks_and_all_n_positive_completion_agrees(round_fixture):
    round_fixture = round_fixture()
    mod, basis, *_ = round_fixture
    outcome = mod.collect(Path(basis["basis_file"]))
    assert outcome["status"] == "INCOMPLETE" and set(outcome["missing"]) == set(basis["enabled"])
    all_success(round_fixture)
    outcome = mod.collect(Path(basis["basis_file"]))
    assert outcome["status"] == "AGREED"
    assert outcome["families"] == ["claude", "codex", "google"]
    assert len(outcome["legs"]) == 4


@pytest.mark.parametrize("kind", ["blocking", "uncertainty"])
def test_informational_label_never_exempts_findings_or_questions(round_fixture, kind):
    round_fixture = round_fixture()
    mod, basis, *_ = round_fixture
    for name in basis["enabled"]:
        alloc = start(round_fixture, name)
        changes = {}
        if name == "trial":
            changes = {"verdict": "DO NOT MERGE"}
            if kind == "uncertainty":
                changes["open_questions"] = ["necessary evidence missing"]
            else:
                changes["findings"] = [{"path": "source.py", "line": 1,
                    "severity": "must-fix" if kind == "blocking" else "Minor",
                    "summary": "fixture", "trigger": "fixture input", "evidence": "source.py:1",
                    "context_known": True}]
        finish(round_fixture, alloc, changes=changes)
    outcome = mod.collect(Path(basis["basis_file"]))
    assert outcome["status"] == "BLOCKED"


@pytest.mark.parametrize("negative", ["DO NOT MERGE", "MERGE WITH FIXES"])
def test_C13_minor_negative_is_complete_but_blocked(round_fixture, negative):
    fixture = round_fixture()
    mod, basis, *_ = fixture
    for name in basis["enabled"]:
        result = finish(fixture, start(fixture, name), changes={
            "verdict": negative, "findings": [{
                "path": "source.py", "line": 1, "severity": "Minor", "summary": "fixture",
                "trigger": "fixture input", "evidence": "source.py:1", "context_known": True,
            }],
        } if name == "trial" else {})
        assert result["state"] == "COMPLETE"  # Both negative tokens remain wire-valid.
    basis_file = Path(basis["basis_file"])
    outcome = mod.collect(basis_file)
    assert outcome["legs"]["trial"]["state"] == "COMPLETE"
    assert outcome["selection_deviations"] == ["trial"]
    assert outcome["status"] == "BLOCKED"
    with pytest.raises(ValueError):
        mod.allocate_attempt(basis_file, "trial", diagnosis="disagree with verdict")


@pytest.mark.parametrize("vendors,families", [
    (["codex"], ["codex"]),
    (["codex", "codex"], ["codex"]),
    (["codex", "claude", "google"], ["claude", "codex", "google"]),
])
@pytest.mark.parametrize("negative", [False, True])
def test_C33_nonempty_roster_approval_independent_of_family_count(round_fixture, vendors, families, negative):
    disabled = [{"name": name, "enabled": False} for name in ("claude", "codex", "google")]
    selections = {"codex": {"model": "gpt-5.6-terra", "reasoning": "high"},
                  "claude": {"model": "opus", "effort": "high"},
                  "google": {"model": "gemini-4-argon-high", "effort": "high"}}
    entries = [{"name": f"trial-{index}", "vendor": vendor, "enabled": True,
                "acceptance": "informational", "timeout_s": 120,
                "agy" if vendor == "google" else vendor: selections[vendor]}
               for index, vendor in enumerate(vendors)]
    fixture = round_fixture(config_legs=disabled + entries)
    mod, basis, _, _, _, calls = fixture
    assert calls == [[entry["name"] for entry in entries]]
    for entry in entries:
        adapter = basis["adapters"][entry["name"]]
        selection = selections[entry["vendor"]]
        assert adapter["model"] == selection["model"]
        assert adapter["effort"] == selection.get("reasoning", selection.get("effort"))
        finish(fixture, start(fixture, entry["name"]), changes={
            "verdict": "DO NOT MERGE", "open_questions": ["unresolved evidence"],
        } if negative and entry["name"] == "trial-0" else {})
    outcome = mod.collect(Path(basis["basis_file"]))
    assert outcome["families"] == families
    assert outcome["status"] == ("BLOCKED" if negative else "AGREED")


def test_C33_zero_enabled_entries_refuse_before_adapters(round_fixture):
    fixture = round_fixture(make_basis=False, config_legs=[
        {"name": name, "enabled": False} for name in ("claude", "codex", "google")])
    mod, _, root, _, request, calls = fixture
    with pytest.raises(ValueError, match="at least one enabled entry"):
        mod.create_basis(request, root=root)
    assert calls == []


def test_same_basis_failed_entry_only_retry_preserves_completed_siblings(round_fixture):
    round_fixture = round_fixture()
    mod, basis, root, *_ = round_fixture
    original = {}
    for name in basis["enabled"]:
        alloc = start(round_fixture, name)
        finish(round_fixture, alloc, failed=name == "trial")
        original[name] = Path(alloc["result_file"]).read_bytes() if name != "trial" else None
    second = mod.allocate_attempt(Path(basis["basis_file"]), "trial", diagnosis="transient provider refusal verified")
    assert Path(second["input_file"]) == root / "inputs/trial/attempt-2/prompt.md"
    assert (root / "inputs/trial/attempt-1/prompt.md").is_file()
    assert second["binding"]["attempt"] == 2
    assert second["binding"]["content_digest"] == basis["content_digest"]
    finish(round_fixture, second)
    assert mod.collect(Path(basis["basis_file"]))["status"] == "AGREED"
    assert (root / "results/trial/attempt-1/terminal.json").is_file()
    for name, raw in original.items():
        if raw is not None:
            assert (root / "results" / name / "attempt-1/result.json").read_bytes() == raw


def test_valid_negative_and_missing_diagnosis_are_not_transport_retry(round_fixture):
    round_fixture = round_fixture()
    mod, basis, *_ = round_fixture
    alloc = start(round_fixture, "codex")
    finish(round_fixture, alloc, changes={"verdict": "DO NOT MERGE", "open_questions": ["unresolved"]})
    with pytest.raises(ValueError):
        mod.allocate_attempt(Path(basis["basis_file"]), "codex", diagnosis="retry because dislike verdict")
    finish(round_fixture, start(round_fixture, "trial"), failed=True)
    with pytest.raises(ValueError):
        mod.allocate_attempt(Path(basis["basis_file"]), "trial")


@pytest.mark.parametrize("swap", ["name", "attempt", "route", "digest"])
def test_sibling_or_changed_read_evidence_is_rejected(round_fixture, swap):
    round_fixture = round_fixture()
    alloc = start(round_fixture, "trial")
    expected = copy.deepcopy(alloc["binding"])
    key, value = {"name": ("leg_name", "codex"), "attempt": ("attempt", 2),
                  "route": ("route", "agy"), "digest": ("content_digest", "f" * 64)}[swap]
    expected[key] = value
    with pytest.raises(ValueError):
        finish(round_fixture, alloc, reads={"review_binding": expected, "exposure": "unexposed", "observations": None})


@pytest.mark.parametrize("changed", ["source", "basis", "prompt", "result", "read-evidence"])
def test_final_integrity_refuses_every_changed_basis_or_evidence(round_fixture, changed):
    round_fixture = round_fixture()
    mod, basis, root, worktree, *_ = round_fixture
    all_success(round_fixture)
    targets = {"source": worktree / "source.py", "basis": Path(basis["basis_file"]),
               "prompt": root / "results/codex/attempt-1/prompt.md",
               "result": root / "results/codex/attempt-1/result.json",
               "read-evidence": root / "results/codex/attempt-1/read-evidence.json"}
    target = targets[changed]
    target.write_bytes(target.read_bytes() + b" ")
    with pytest.raises(ValueError):
        mod.collect(Path(basis["basis_file"]))


def test_no_attempt_or_terminal_result_can_be_overwritten(round_fixture):
    round_fixture = round_fixture()
    mod, basis, *_ = round_fixture
    alloc = start(round_fixture, "codex")
    with pytest.raises(ValueError):
        mod.allocate_attempt(Path(basis["basis_file"]), "codex")
    finish(round_fixture, alloc)
    with pytest.raises(ValueError):
        finish(round_fixture, alloc)


@pytest.mark.parametrize("phase", ["omitted", "formal-plan", "implementation-review", "pre-merge",
                                  None, "unknown", "", 1, True, [], {}])
def test_C60_phase_request_default_and_refusal_before_probes(round_fixture, phase):
    mod, _, root, _, request, calls = round_fixture(make_basis=False)
    if phase != "omitted":
        request["review_kind"] = phase
    if phase not in ("omitted", "formal-plan", "implementation-review", "pre-merge"):
        with pytest.raises(ValueError):
            mod.create_basis(request, root=root)
        assert calls == []
        assert not (root / "basis-v2.json").exists()
        assert not (root / "preflight-v2").exists()
        return
    basis = mod.create_basis(request, root=root)
    expected = "pre-merge" if phase == "omitted" else phase
    assert basis["request"]["review_kind"] == expected
    for name in basis["enabled"]:
        item = mod.allocate_attempt(Path(basis["basis_file"]), name)
        metadata = json.loads(Path(item["prompt_file"]).read_text().splitlines()[0].split(": ", 1)[1])
        assert metadata["review_kind"] == expected


@pytest.mark.parametrize("phase", ["formal-plan", "implementation-review", "pre-merge"])
def test_C60_failed_to_run_retry_preserves_phase(round_fixture, phase):
    fixture = round_fixture(request_changes={"review_kind": phase})
    mod, basis, root, *_ = fixture
    for name in basis["enabled"]:
        finish(fixture, start(fixture, name), failed=name == "trial")
    original = {str(path): path.read_bytes() for path in (root / "results").rglob("*") if path.is_file()}
    second = mod.allocate_attempt(Path(basis["basis_file"]), "trial", diagnosis="transient failure diagnosed")
    assert Path(second["input_file"]) == root / "inputs/trial/attempt-2/prompt.md"
    assert (root / "inputs/trial/attempt-1/prompt.md").is_file()
    assert second["binding"]["attempt"] == 2
    assert second["binding"]["content_digest"] == basis["content_digest"]
    metadata = json.loads(Path(second["prompt_file"]).read_text().splitlines()[0].split(": ", 1)[1])
    assert metadata["review_kind"] == phase
    finish(fixture, second)
    assert mod.collect(Path(basis["basis_file"]))["status"] == "AGREED"
    assert {name: Path(name).read_bytes() for name in original} == original


def test_C60_phase_drift_requires_new_basis(round_fixture):
    mod, basis, *_ = round_fixture(request_changes={"review_kind": "formal-plan"})
    path = Path(basis["basis_file"])
    changed = copy.deepcopy(basis)
    changed["request"]["review_kind"] = "implementation-review"
    raw = mod._bytes(changed)
    path.write_bytes(raw)
    # Even a refreshed file checksum cannot admit a changed substantive basis.
    path.with_suffix(".json.sha256").write_text(mod._hash(raw) + "\n")
    with pytest.raises(ValueError, match="content digest mismatch"):
        mod.allocate_attempt(path, "codex")
    with pytest.raises(ValueError, match="content digest mismatch"):
        mod.collect(path)


def test_C60_phase_alone_changes_digest_and_default_normalizes(round_fixture, monkeypatch):
    mod, _, root, _, request, _ = round_fixture(make_basis=False)
    # Keep root, review ID, capture and preparation equal. Suppress only writes
    # so repeated production construction can compare exactly the same inputs.
    preparation = mod._preparation(root)
    monkeypatch.setattr(mod, "_preparation", lambda supplied_root: preparation)
    monkeypatch.setattr(mod, "_seal", lambda path, value: None)
    omitted = mod.create_basis(request, root=root)
    explicit = mod.create_basis({**request, "review_kind": "pre-merge"}, root=root)
    assert omitted["request"]["review_kind"] == "pre-merge"
    assert omitted == explicit
    plan = mod.create_basis({**request, "review_kind": "formal-plan"}, root=root)
    code = mod.create_basis({**request, "review_kind": "implementation-review"}, root=root)
    def other_inputs(basis):
        result = copy.deepcopy(basis)
        result.pop("content_digest")
        result["request"].pop("review_kind")
        return result
    assert other_inputs(plan) == other_inputs(code) == other_inputs(explicit)
    assert len({plan["content_digest"], code["content_digest"], explicit["content_digest"]}) == 3


def test_native_copy_preserves_rendered_bytes_through_export(round_fixture, monkeypatch, tmp_path):
    fixture = round_fixture()
    mod, basis, root, *_ = fixture
    prompt = "  검토\t\n\n  trailing space  \n"
    monkeypatch.setattr(mod, "render_prompt", lambda **kwargs: prompt)
    item = start(fixture, "codex")
    relative = Path("inputs/codex/attempt-1/prompt.md")
    assigned = root / relative
    assert item["input_file"] == str(assigned)
    assert item["input_sha256"] == hashlib.sha256(prompt.encode()).hexdigest()
    assert assigned.read_bytes() == Path(item["prompt_file"]).read_bytes() == prompt.encode()
    assert not assigned.stat().st_mode & 0o222
    assert json.dumps(str(assigned)) in item["invocation"]["arguments"]["message"]
    retained = tmp_path.resolve() / "retained"
    review_round.export_review_workspace("v2-fixture", root, retained, temp_root=tmp_path.resolve())
    assert review_round.cleanup_review_workspace("v2-fixture", root, temp_root=tmp_path.resolve()).removed
    assert (retained / "artifacts" / relative).read_bytes() == prompt.encode()


def test_earlier_native_toolkit_refuses_new_allocation(round_fixture, monkeypatch):
    mod = implementation()
    toolkit = mod._toolkit
    with monkeypatch.context() as earlier:
        earlier.setattr(mod, "_toolkit", lambda: {**toolkit(), "bin/review_round_v2.py": "0" * 64})
        fixture = round_fixture()
    with pytest.raises(ValueError, match="toolkit"):
        start(fixture, "codex")
    assert not (fixture[2] / "inputs").exists()
