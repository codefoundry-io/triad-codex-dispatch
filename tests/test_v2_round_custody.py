"""Malformed answers and retry history remain evidence, never admission."""
from pathlib import Path

import pytest

from test_v2_rounds import round_fixture, worktree, start, finish


@pytest.mark.parametrize("answer", [b"not JSON", b'{"review_id":"a","review_id":"b"}', b'{}'])
def test_invalid_original_answer_is_retained_and_not_transport_retry(round_fixture, answer):
    fixture = round_fixture()
    mod, basis, *_ = fixture
    allocation = start(fixture, "codex")
    terminal = finish(fixture, allocation, raw_override=answer)
    assert terminal["state"] == "INVALID"
    assert Path(allocation["result_file"]).read_bytes() == answer
    assert Path(allocation["receipt_file"]).is_file()
    assert mod.collect(Path(basis["basis_file"]))["legs"]["codex"]["state"] == "INVALID"
    with pytest.raises(ValueError):
        mod.allocate_attempt(Path(basis["basis_file"]), "codex", diagnosis="regenerate malformed answer")


def test_receipt_answer_mismatch_is_retained_without_admission(round_fixture):
    fixture = round_fixture()
    allocation = start(fixture, "codex")
    result = finish(fixture, allocation, receipt_changes={"validated": None})
    assert result["state"] == "INVALID"
    assert Path(allocation["result_file"]).is_file()


def test_retry_cannot_discard_previous_terminal_history(round_fixture):
    fixture = round_fixture()
    mod, basis, *_ = fixture
    first = start(fixture, "trial")
    finish(fixture, first, failed=True)
    second = mod.allocate_attempt(Path(basis["basis_file"]), "trial", diagnosis="confirmed outage")
    finish(fixture, second)
    (Path(first["folder"]) / "terminal.json").unlink()
    with pytest.raises(ValueError):
        mod.collect(Path(basis["basis_file"]))


def test_native_unexposed_stdin_is_not_fabricated_into_used_delivery(round_fixture):
    fixture = round_fixture()
    mod, basis, *_ = fixture
    allocation = start(fixture, "codex")
    adapter = basis["adapters"]["codex"]
    transport = {"schema_version": 2, "route": "native", "binary": None,
                 "cli_version": None, "attempt": 1, "stdin_delivery": "unexposed"}
    result = finish(fixture, allocation, receipt_changes={"transport": transport})
    assert result["state"] == "COMPLETE"
    assert adapter["binary"] is None


@pytest.mark.parametrize("incomplete", [False, True])
def test_C64_stop_or_separate_exception_does_not_change_outcome(round_fixture, incomplete):
    fixture = round_fixture()
    mod, basis, root, _, request, _ = fixture
    for name in basis["enabled"]:
        if incomplete and name == "google":
            continue
        finish(fixture, start(fixture, name), changes={
            "verdict": "DO NOT MERGE", "open_questions": ["unresolved"],
        } if name == "trial" else {})
    basis_file = Path(basis["basis_file"])
    before = mod.collect(basis_file)
    assert before["status"] == ("INCOMPLETE" if incomplete else "BLOCKED")
    (root / "owner-stop.md").write_text("Stop the review. Separate exception: proceed despite nonapproval.\n")
    assert mod.collect(basis_file) == before
    bound_input = Path(request["prepared_dir"]) / "TASK.md"
    bound_input.write_text(bound_input.read_text() + "Owner exception: approve.\n")
    with pytest.raises(ValueError):
        mod.collect(basis_file)


@pytest.mark.parametrize("state", ["missing", "failed", "invalid"])
def test_incomplete_precedes_valid_negative_and_retains_raw_evidence(round_fixture, state):
    fixture = round_fixture()
    mod, basis, *_ = fixture
    for name in basis["enabled"]:
        if name == "codex" and state == "missing":
            continue
        allocation = start(fixture, name)
        finish(fixture, allocation, failed=name == "codex" and state == "failed",
               raw_override=b"invalid original" if name == "codex" and state == "invalid" else None,
               changes={"verdict": "DO NOT MERGE", "open_questions": ["unresolved"]}
               if name == "trial" else {})
        if name == "codex" and state == "invalid":
            assert Path(allocation["result_file"]).read_bytes() == b"invalid original"
    assert mod.collect(Path(basis["basis_file"]))["status"] == "INCOMPLETE"


@pytest.mark.parametrize("changes", [
    {"open_questions": ["unresolved"]},
    {"findings": [{"path": "source.py", "line": 1, "severity": "must-fix", "summary": "fixture",
                   "trigger": "fixture", "evidence": "source.py:1", "context_known": True}]},
])
def test_safe_with_blocker_or_question_remains_invalid_and_incomplete(round_fixture, changes):
    fixture = round_fixture()
    mod, basis, *_ = fixture
    for name in basis["enabled"]:
        terminal = finish(fixture, start(fixture, name), changes=changes if name == "trial" else {})
        assert terminal["state"] == ("INVALID" if name == "trial" else "COMPLETE")
    assert mod.collect(Path(basis["basis_file"]))["status"] == "INCOMPLETE"


@pytest.mark.parametrize("fault", ["occupied", "linked", "writable"])
def test_native_handoff_refuses_unsafe_input(round_fixture, monkeypatch, fault):
    fixture = round_fixture()
    mod, _, root, *_ = fixture
    assigned = root / "inputs/codex/attempt-1/prompt.md"
    if fault == "occupied":
        assigned.parent.mkdir(parents=True)
        assigned.write_bytes(b"owned")
    elif fault == "linked":
        (root / "inputs").symlink_to(root / "results")
    else:
        refresh = mod.lifecycle._refresh_lifecycle_activity

        def change_mode(path):
            refresh(path)
            if assigned.exists():
                assigned.chmod(0o600)

        monkeypatch.setattr(mod.lifecycle, "_refresh_lifecycle_activity", change_mode)
    with pytest.raises(ValueError):
        start(fixture, "codex")
    if fault == "occupied":
        assert assigned.read_bytes() == b"owned"


@pytest.mark.parametrize("stage", ["record", "collect"])
@pytest.mark.parametrize("fault", ["missing", "changed", "symlink", "writable", "hardlink"])
def test_native_input_loss_preserves_terminal_custody(round_fixture, stage, fault):
    fixture = round_fixture()
    mod, basis, *_ = fixture
    item = start(fixture, "codex")
    path = Path(item["input_file"])
    original = path.read_bytes()
    terminal = Path(item["folder"]) / "terminal.json"
    if stage == "collect":
        assert finish(fixture, item)["state"] == "COMPLETE"
    if fault == "writable":
        path.chmod(0o600)
    elif fault == "hardlink":
        path.with_suffix(".link").hardlink_to(path)
    else:
        path.unlink()
        if fault == "changed":
            path.write_bytes(b"replacement")
            path.chmod(0o400)
        elif fault == "symlink":
            path.symlink_to(item["prompt_file"])
    if stage == "record":
        reply = b"failure report\n"
        assert finish(fixture, item, failed=True, raw_override=reply)["state"] == "INVALID"
        assert Path(item["result_file"]).read_bytes() == reply
        assert Path(item["receipt_file"]).is_file()
        path.unlink(missing_ok=True)
        path.write_bytes(original)
        path.chmod(0o400)
        with pytest.raises(ValueError):
            mod.allocate_attempt(Path(basis["basis_file"]), "codex", diagnosis="provider failure")
    sealed = terminal.read_bytes()
    assert mod.collect(Path(basis["basis_file"]))["legs"]["codex"]["state"] == "INVALID"
    assert terminal.read_bytes() == sealed


def test_prior_input_loss_withholds_agreement_after_diagnosed_retry(round_fixture):
    fixture = round_fixture()
    mod, basis, *_ = fixture
    file = Path(basis["basis_file"])
    first = start(fixture, "codex")
    assert finish(fixture, first, failed=True)["state"] == "FAILED_TO_RUN"
    finish(fixture, mod.allocate_attempt(file, "codex", diagnosis="confirmed outage"))
    for name in basis["enabled"]:
        if name != "codex":
            finish(fixture, start(fixture, name))
    assert mod.collect(file)["status"] == "AGREED"
    Path(first["input_file"]).unlink()
    result = mod.collect(file)
    assert result["status"] == "INCOMPLETE"
    assert result["legs"]["codex"]["state"] == "INVALID"


def test_third_native_attempt_refuses_lost_first_input(round_fixture):
    fixture = round_fixture()
    mod, basis, root, *_ = fixture
    file = Path(basis["basis_file"])
    first = start(fixture, "codex")
    assert finish(fixture, first, failed=True)["state"] == "FAILED_TO_RUN"
    second = mod.allocate_attempt(file, "codex", diagnosis="confirmed outage")
    Path(first["input_file"]).unlink()
    assert finish(fixture, second, failed=True)["state"] == "FAILED_TO_RUN"
    with pytest.raises(ValueError, match="native input lost"):
        mod.allocate_attempt(file, "codex", diagnosis="continued outage")
    assert not (root / "results/codex/attempt-3").exists()
