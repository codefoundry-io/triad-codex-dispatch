"""Issue 39: bound common instructions and route-specific context controls."""
import copy
import hashlib
import json
import os
import sys
from pathlib import Path

import pytest

from test_v2_review_prompts import arguments, renderer
from test_v2_rounds import round_fixture, worktree, start, finish, implementation
from test_v2_claude_wrapper import invoke
from test_v2_adapters import adapter_case
import _common
import review_adapters_v2


INSTRUCTIONS = '\r\n검토 기준: preserve <review-id> and ``` literally.\n\n'
CLAUDE_ENV = {"CLAUDE_CODE_DISABLE_CLAUDE_MDS": "1", "CLAUDE_CODE_DISABLE_AUTO_MEMORY": "1"}


@pytest.mark.parametrize("family", ["codex", "claude", "google"])
def test_identical_instruction_bytes_are_explicit_in_each_prompt(tmp_path, family):
    text = renderer().render_prompt(**arguments(tmp_path, family), review_instructions=INSTRUCTIONS)
    marker = "Bound review instructions (JSON string):\n"
    assert text.count(marker) == 1
    assert json.loads(text.split(marker)[1].splitlines()[0]) == INSTRUCTIONS
    assert hashlib.sha256(INSTRUCTIONS.encode()).hexdigest() in text


def test_instructions_survive_retry_and_are_part_of_basis(round_fixture):
    fixture = round_fixture(request_changes={"review_instructions": INSTRUCTIONS})
    mod, basis, *_ = fixture
    assert basis["request"]["review_instructions"] == INSTRUCTIONS
    first = start(fixture, "trial")
    finish(fixture, first, failed=True)
    second = mod.allocate_attempt(Path(basis["basis_file"]), "trial", diagnosis="fixture failed to run")
    assert json.dumps(INSTRUCTIONS, ensure_ascii=True) in Path(second["prompt_file"]).read_text()
    assert second["binding"]["content_digest"] == first["binding"]["content_digest"]
    changed = copy.deepcopy(basis)
    changed["request"]["review_instructions"] += "changed"
    path = Path(basis["basis_file"])
    raw = mod._bytes(changed)
    path.write_bytes(raw)
    path.with_suffix(".json.sha256").write_text(mod._hash(raw) + "\n")
    with pytest.raises(ValueError, match="content digest mismatch"):
        mod.collect(path)


@pytest.mark.parametrize("value", [None, [], 1, "bad\x00text", "\ud800", "\ud83d\ude00"])
def test_invalid_instructions_refuse_before_preflight(round_fixture, monkeypatch, value):
    mod, _, root, _, request, _ = round_fixture(make_basis=False, request_changes={"review_instructions": value})
    monkeypatch.setattr(mod, "prepare_adapters", lambda *a, **kw: pytest.fail("preflight reached"))
    with pytest.raises(ValueError, match="review_instructions"):
        mod.create_basis(request, root=root)


def native_capabilities():
    return {"source": "native-spawn-tool", "models": {"fixture": ["high"]},
            "agent_types": ["reviewer"], "memory_disabled_agent": {
                "agent_type": "reviewer", "features": {"memories": False}}}


def test_native_profile_selection_preserves_inheritance_limit(tmp_path):
    adapter = review_adapters_v2._native({"model": "fixture", "reasoning": "high"}, native_capabilities())
    assert adapter["agent_type"] == "reviewer"
    assert adapter["context_controls"]["memory"] == "disabled-by-agent-config"
    assert adapter["context_controls"]["effective_memory"] == "unverified"
    assert adapter["context_controls"]["instructions"] == "inherited; project discovery may still apply"
    binding = {"review_id": "case", "leg_name": "codex", "attempt": 1}
    call = implementation()._invocation(binding, {**adapter, "family": "codex"}, tmp_path / "results/codex/attempt-1")
    assert call["arguments"]["agent_type"] == "reviewer"
    assert call["arguments"]["fork_turns"] == "none"
    assert "--no-read-memories" not in call["arguments"]["message"]


@pytest.mark.parametrize("damage", ["catalog", "memory", "null", "extra"])
def test_explicit_native_profile_cannot_silently_fall_back(damage):
    capabilities = native_capabilities()
    if damage == "catalog":
        capabilities["agent_types"] = []
    elif damage == "memory":
        capabilities["memory_disabled_agent"]["features"]["memories"] = True
    elif damage == "null":
        capabilities["memory_disabled_agent"] = None
    else:
        capabilities["memory_disabled_agent"]["model"] = "overrides-roster"
    with pytest.raises(ValueError):
        review_adapters_v2._native({"model": "fixture", "reasoning": "high"}, capabilities)


def test_uncontrolled_native_is_reported_without_dropping_leg():
    adapter = review_adapters_v2._native({"model": "fixture", "reasoning": "high"},
        {"source": "native-spawn-tool", "models": {"fixture": ["high"]}})
    assert adapter["context_controls"]["memory"] == "uncontrolled"
    assert "agent_type" not in adapter


@pytest.mark.parametrize("agent", [None, "Plan"])
def test_claude_v2_sets_scoped_controls_without_changing_agent_or_parent(invoke, agent):
    before = dict(os.environ)
    rc, _, _, calls, _, _ = invoke(extra=[] if agent is None else ["--agent", agent])
    assert rc == 0
    assert calls[0][4].get("extra_env") == CLAUDE_ENV
    assert calls[0][1][0] == "/fixture/claude"
    assert "--safe-mode" not in calls[0][1]
    if agent:
        assert calls[0][1][calls[0][1].index("--agent") + 1] == agent
    assert os.environ.get("CLAUDE_CODE_DISABLE_AUTO_MEMORY") == before.get("CLAUDE_CODE_DISABLE_AUTO_MEMORY")


def test_child_environment_controls_are_scoped_and_still_scrubbed(tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDE_CODE_DISABLE_AUTO_MEMORY", "0")
    command = [sys.executable, "-c", 'import os,json; print(json.dumps([os.getenv("CLAUDE_CODE_DISABLE_AUTO_MEMORY"),os.getenv("ANTHROPIC_API_KEY")]))']
    result = _common._run_once("claude", command, str(tmp_path), 5, classify_and_log=False,
        extra_env={**CLAUDE_ENV, "ANTHROPIC_API_KEY": "synthetic-must-be-scrubbed"})
    assert result.exit_code == 0
    assert json.loads(result.stdout) == ["1", None]
    assert os.environ["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] == "0"


def test_claude_preflight_uses_same_controls_and_google_remains_uncontrolled(adapter_case, monkeypatch):
    mod, roster, kwargs, _, _ = adapter_case()
    original = mod.probe
    observations = []
    def capture(argv, **options):
        observations.append((argv, options.get("env")))
        return original(argv, **options)
    monkeypatch.setattr(mod, "probe", capture)
    adapters = mod.prepare_adapters(roster, **kwargs)
    assert next(env for argv, env in observations if argv[-1] == "/model opus") == CLAUDE_ENV
    assert adapters["claude"]["context_env"] == CLAUDE_ENV
    assert adapters["google"]["context_controls"]["memory"] == "uncontrolled"


def test_preflight_overrides_reach_child_through_the_scrubber(tmp_path, monkeypatch):
    monkeypatch.setenv("CLAUDE_CODE_DISABLE_AUTO_MEMORY", "0")
    command = [sys.executable, "-c", 'import os,json; print(json.dumps([os.getenv("CLAUDE_CODE_DISABLE_AUTO_MEMORY"),os.getenv("ANTHROPIC_API_KEY")]))']
    output = review_adapters_v2._probe(command, cwd=tmp_path, runtime_context=None,
        env={**CLAUDE_ENV, "ANTHROPIC_API_KEY": "synthetic-must-be-scrubbed"})
    assert json.loads(output) == ["1", None]
    assert os.environ["CLAUDE_CODE_DISABLE_AUTO_MEMORY"] == "0"


def test_legacy_structured_call_keeps_existing_environment(invoke):
    _, _, _, calls, _, _ = invoke(
        replace={"--pydantic": "verdict_schema:LegVerdict", "--effort": "xhigh"},
        omit=["--expected-leg-name", "--expected-attempt", "--expected-route"])
    assert len(calls) == 1
    assert "extra_env" not in calls[0][4]


def test_profile_selection_is_sealed_in_round_and_native_invocation(round_fixture):
    def select(adapters):
        adapters["codex"]["agent_type"] = "reviewer"
        adapters["codex"]["context_controls"] = {"memory": "disabled-by-agent-config",
            "instructions": "inherited; project discovery may still apply", "effective_memory": "unverified"}
        return adapters
    fixture = round_fixture(adapter_transform=select)
    mod, basis, *_ = fixture
    allocation = start(fixture, "codex")
    call = allocation["invocation"]
    assert call["arguments"]["agent_type"] == "reviewer"
    changed = copy.deepcopy(basis)
    changed["adapters"]["codex"]["agent_type"] = "other"
    path = Path(basis["basis_file"])
    raw = mod._bytes(changed)
    path.write_bytes(raw)
    path.with_suffix(".json.sha256").write_text(mod._hash(raw) + "\n")
    with pytest.raises(ValueError, match="content digest mismatch"):
        mod.allocate_attempt(path, "trial")
