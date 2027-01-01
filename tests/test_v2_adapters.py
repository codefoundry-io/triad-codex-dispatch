"""Actual roster adapters select supported controls before any paid inference."""
import copy
import contextlib
import hashlib
import importlib
import importlib.util
import json
import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "bin"))
import review_round
from review_roster import resolve_roster
from test_v2_google_wrappers import route


def implementation():
    assert importlib.util.find_spec("review_adapters_v2") is not None, "roster invocation adapter is required"
    return importlib.import_module("review_adapters_v2")


@pytest.fixture
def adapter_case(tmp_path, monkeypatch):
    def build():
        mod = implementation()
        cwd = tmp_path / "project"
        cwd.mkdir()
        binaries = {}
        for cli in ("claude", "agy", "gemini"):
            binary = tmp_path / cli
            binary.write_text("#!/bin/sh\nexit 0\n")
            binary.chmod(0o755)
            binaries[cli] = str(binary)
        monkeypatch.setattr(mod, "resolve_binary", lambda name: binaries.get(name))
        calls = []

        def probe(argv, *, cwd, env=None, cli="preflight"):
            calls.append(argv)
            executable = Path(argv[0]).name
            if "--version" in argv:
                return "2.1.280 (Claude Code)\n"
            if "--help" in argv:
                return "--print --model --effort --agent --no-session-persistence --permission-mode --output-format\n"
            if argv[-1] == "/model":
                return "Current model: `Opus 5.5 (1M context)` (effort: xhigh)\n"
            if argv[-1].startswith("/model "):
                if "bad-model" in argv:
                    return "Model not found: bad-model\n"
                if "--agent" in argv and argv[argv.index("--agent") + 1] == "missing-agent":
                    raise ValueError("agent does not exist")
                label = {"claude-opus-5": "Opus 5", "claude-opus-4-6": "Opus 4.6"}.get(
                    argv[-1].removeprefix("/model "), "Opus 5.5")
                return f"Set model to {label} for this session only\n"
            if "--preflight-only" in argv:
                assert "--pydantic" in argv and argv[argv.index("--pydantic") + 1] == "verdict_v2:LegVerdict"
                def value(flag):
                    for item in argv:
                        if item.startswith(flag + "="):
                            return item.split("=", 1)[1]
                    return argv[argv.index(flag) + 1]
                route = value("--expected-route")
                assert cli == ("gemini" if route == "gemini" else "antigravity")
                selector_file = Path(value("--google-selector-receipt"))
                selector = json.loads(selector_file.read_text())
                record = {"schema_version": 2, "review_id": value("--expected-review-id"),
                    "leg_name": value("--expected-leg-name"), "attempt": int(value("--expected-attempt")),
                    "route": route, "cwd": str(cwd), "timeout_s": int(value("--timeout")),
                    "executable": binaries[route], "provider_started": False,
                    "google_selector_receipt_sha256": hashlib.sha256(selector_file.read_bytes()).hexdigest(),
                    "model": value("--model"), "effort": value("--effort") if route == "agy" else None,
                    "route_args": ["--model", value("--model"), "--effort", value("--effort")] if route == "agy"
                                  else ["--model=" + value("--model")]}
                if "--web" in argv:
                    record["review_web_authorized"] = True
                if route == "agy":
                    from conftest import profile_receipt
                    record.update(profile_receipt("--web" in argv))
                    record["agy_version"] = "1.2.7"
                else:
                    policy = ROOT / "bin/policies" / ("gemini-formal-web.toml" if "--web" in argv else "gemini-formal-readonly.toml")
                    record.update({"gemini_version": "0.63.0", "requested_approval_mode": "plan",
                        "effective_approval_mode": "unexposed", "read_only_enforcement": "packaged-mode-independent-policy",
                        "policy": str(policy), "policy_sha256": hashlib.sha256(policy.read_bytes()).hexdigest()})
                assert selector["route"] == route
                return review_round._canonical_json_bytes(record).decode()
            raise AssertionError("unexpected or inference invocation: " + str(argv))

        monkeypatch.setattr(mod, "probe", probe)
        native = {"source": "native-spawn-tool", "models": {"gpt-5.6-terra": ["high", "xhigh"], "gpt-6-astra": ["high"]},
                  "default_model": "gpt-5.6-terra", "default_effort": "high"}
        kwargs = {"review_id": "adapter-fixture", "cwd": cwd, "authentication_class": "gemini-enterprise",
                  "native_capabilities": native, "receipt_root": tmp_path / "preflight"}
        return mod, resolve_roster(cwd), kwargs, calls, binaries
    return build


def test_resolved_three_family_invocations_have_real_capability_evidence(adapter_case):
    mod, roster, kwargs, calls, _ = adapter_case()
    output = mod.prepare_adapters(roster, **kwargs)
    assert set(output) == {"claude", "codex", "google"}
    assert output["codex"]["transport_route"] == "native" and output["codex"]["binary"] is None
    assert output["claude"]["model"] == "opus" and output["claude"]["effort"] == "xhigh"
    assert output["claude"]["selected_model"] == "claude-opus-5-5"
    selection = next(call for call in calls if call[-1] == "/model opus")
    assert selection[selection.index("--model") + 1] == "opus"
    assert "--agent" not in selection
    assert output["google"]["route"] == "agy"
    assert all(item["capabilities_checked"] for item in output.values())
    assert Path(output["google"]["preflight_file"]).is_file()
    assert any("--preflight-only" in call for call in calls)
    assert not any(Path(call[0]).name == "codex" for call in calls)


@pytest.mark.parametrize("route", ["agy", "gemini"])
def test_C18_unlisted_google_pin_survives_roster_resolution_and_preparation(adapter_case, route):
    mod, _, kwargs, calls, _ = adapter_case()
    project = kwargs["cwd"]
    config = project / ".agents" / "triad-review-legs.json"
    config.parent.mkdir()
    model = "future-user-pinned-model"
    config.write_text(json.dumps({"schema": "triad-review-legs.v2", "legs": [
        {"name": "claude", "enabled": False}, {"name": "codex", "enabled": False},
        {"name": "google", "google": {"route": route}, route: {"model": model}},
    ]}))
    roster = resolve_roster(project)
    output = mod.prepare_adapters(roster, **kwargs)
    assert set(output) == {"google"}
    assert output["google"]["model"] == model
    assert output["google"]["route"] == route
    assert len(calls) == 1 and "--preflight-only" in calls[0]
    assert "--model=" + model in calls[0]
    receipt = json.loads(Path(output["google"]["preflight_file"]).read_text())
    assert receipt["model"] == model and receipt["provider_started"] is False


def test_C34_opus_55_pin_rejects_provider_selection_of_opus_5(adapter_case, monkeypatch):
    mod, roster, kwargs, _, _ = adapter_case()
    roster["legs"][0]["claude"]["model"] = "claude-opus-5-5"
    original = mod.probe
    monkeypatch.setattr(mod, "probe", lambda argv, **kw:
        "Set model to Opus 5 for this session only\n"
        if argv[-1] == "/model claude-opus-5-5" else original(argv, **kw))
    with pytest.raises(ValueError, match="substituted a different requested model"):
        mod.prepare_adapters(roster, **kwargs)


def test_C12_explicit_older_claude_project_model_remains_selectable(adapter_case):
    mod, _, kwargs, calls, _ = adapter_case()
    config = kwargs["cwd"] / ".agents" / "triad-review-legs.json"
    config.parent.mkdir()
    config.write_text(json.dumps({
        "schema": "triad-review-legs.v2",
        "legs": [{"name": "claude", "claude": {"model": "claude-opus-5"}}],
    }))
    result = mod.prepare_adapters(resolve_roster(kwargs["cwd"]), **kwargs)["claude"]
    assert (result["model"], result["selected_model"], result["effort"]) == (
        "claude-opus-5", "claude-opus-5", "xhigh")
    assert any(call[-1] == "/model claude-opus-5" for call in calls)


def test_explicit_gemini_pin_uses_own_block_with_agy_present(adapter_case):
    mod, roster, kwargs, calls, _ = adapter_case()
    roster["legs"][2]["google"]["route"] = "gemini"
    output = mod.prepare_adapters(roster, **kwargs)
    google = output["google"]
    assert google["route"] == "gemini" and google["model"] == "gemini-3.1-pro-preview"
    call = next(call for call in calls if "--preflight-only" in call)
    assert "--effort" not in call and "gemini-4-argon-high" not in call


@pytest.mark.parametrize("fault", ["personal-pin", "missing-pin", "gemini-effort", "native-model", "native-effort", "native-source", "claude-agent", "claude-model"])
def test_unsupported_settings_are_refused_before_paid_inference(adapter_case, fault):
    mod, roster, kwargs, calls, binaries = adapter_case()
    if fault == "personal-pin":
        kwargs["authentication_class"] = "personal-google"
        roster["legs"][2]["google"]["route"] = "gemini"
    elif fault == "missing-pin":
        roster["legs"][2]["google"]["route"] = "agy"
        binaries.pop("agy")
    elif fault == "gemini-effort":
        roster["legs"][2]["google"]["route"] = "gemini"
        roster["legs"][2]["gemini"]["effort"] = "high"
    elif fault == "native-model":
        roster["legs"][1]["codex"]["model"] = "unknown"
    elif fault == "native-effort":
        roster["legs"][1]["codex"]["reasoning"] = "ultra"
    elif fault == "native-source":
        kwargs["native_capabilities"]["source"] = "roster-guessed"
    elif fault == "claude-agent":
        roster["legs"][0]["claude"]["agent"] = "missing-agent"
    elif fault == "claude-model":
        roster["legs"][0]["claude"]["model"] = "bad-model"
    with pytest.raises(ValueError):
        mod.prepare_adapters(roster, **kwargs)


def test_disabled_entry_never_enters_capability_or_dispatch_probes(adapter_case):
    mod, roster, kwargs, calls, _ = adapter_case()
    roster["legs"][0]["enabled"] = False
    output = mod.prepare_adapters(roster, **kwargs)
    assert "claude" not in output
    assert not any(Path(call[0]).name == "claude" for call in calls)


def test_host_observed_native_defaults_are_frozen_for_nullable_selection(adapter_case):
    mod, roster, kwargs, _, _ = adapter_case()
    roster["legs"][1]["codex"] = {"model": None, "reasoning": None}
    output = mod.prepare_adapters(roster, **kwargs)
    assert (output["codex"]["model"], output["codex"]["effort"]) == ("gpt-5.6-terra", "high")


def test_optional_claude_agent_is_checked_without_inference(adapter_case):
    mod, roster, kwargs, calls, _ = adapter_case()
    roster["legs"][0]["claude"]["agent"] = "Plan"
    output = mod.prepare_adapters(roster, **kwargs)
    assert output["claude"]["agent"] == "Plan"
    assert any("--agent" in call and "Plan" in call for call in calls)


@pytest.mark.parametrize("agent_help", ["--agents <json>", "--agent-config <path>"])
def test_claude_agent_requires_a_complete_option_name(adapter_case, monkeypatch, agent_help):
    mod, roster, kwargs, calls, _ = adapter_case()
    roster["legs"][0]["claude"]["agent"] = "Plan"
    original = mod.probe

    def probe(argv, **kw):
        result = original(argv, **kw)
        return result.replace("--agent", agent_help) if argv[-1] == "--help" else result

    monkeypatch.setattr(mod, "probe", probe)
    with pytest.raises(ValueError, match=r"Update Claude Code.*--agent$"):
        mod.prepare_adapters(roster, **kwargs)
    assert not any(call[-1].startswith("/model") for call in calls)


def test_nullable_claude_model_inspects_current_selection_without_resetting_default(adapter_case):
    mod, roster, kwargs, calls, _ = adapter_case()
    roster["legs"][0]["claude"]["model"] = None
    output = mod.prepare_adapters(roster, **kwargs)
    assert output["claude"]["model"] is None
    assert any(call[-1] == "/model" for call in calls)
    assert not any(call[-1] == "/model default" for call in calls)


def test_receipt_is_exclusive_and_retry_rechecks_its_own_attempt(adapter_case):
    mod, roster, kwargs, calls, _ = adapter_case()
    one = mod.prepare_adapters(roster, **kwargs)
    with pytest.raises(ValueError):
        mod.prepare_adapters(roster, **kwargs)
    two = mod.prepare_adapters(roster, **kwargs, attempt=2)
    assert one["google"]["preflight_file"] != two["google"]["preflight_file"]
    assert json.loads(Path(two["google"]["preflight_file"]).read_text())["attempt"] == 2


@pytest.mark.parametrize("version,missing_control,accepted", [
    ("2.1.300", False, True), ("2.1.300", True, False),
    ("2.1.205", False, True), ("2.1.204", False, False),
])
def test_C65_later_cli_version_preserves_capability_checks(adapter_case, monkeypatch, version, missing_control, accepted):
    mod, roster, kwargs, calls, _ = adapter_case()
    # The 2.1.205 seam is generic control support, not Opus 5.5 support.
    if version in ("2.1.205", "2.1.204"):
        roster["legs"][0]["claude"].update(model="claude-opus-4-6", effort="high")
    original = mod.probe
    def probe(argv, **kw):
        if argv[-1] == "--version":
            return version + " (Claude Code)\n"
        result = original(argv, **kw)
        return result.replace("--no-session-persistence", "") if missing_control and argv[-1] == "--help" else result
    monkeypatch.setattr(mod, "probe", probe)
    if not accepted:
        with pytest.raises(ValueError, match="Update Claude Code") as error:
            mod.prepare_adapters(roster, **kwargs)
        assert ("--no-session-persistence" if missing_control else "2.1.205") in str(error.value)
        assert not any(call[-1].startswith("/model") for call in calls)
        return
    result = mod.prepare_adapters(roster, **kwargs)["claude"]
    model, effort = ("claude-opus-4-6", "high") if version == "2.1.205" else ("claude-opus-5-5", "xhigh")
    requested = model if version == "2.1.205" else "opus"
    assert (result["cli_version"], result["model"], result["selected_model"], result["effort"]) == (version, requested, model, effort)
    assert any(call[-1] == "/model " + requested for call in calls)


def test_claude_web_preflight_identifies_the_required_update(adapter_case):
    mod, roster, kwargs, calls, _ = adapter_case()
    with pytest.raises(ValueError, match="Update Claude Code") as error:
        mod.prepare_adapters(roster, **kwargs, review_web_authorized=True)
    assert "--allowedTools" in str(error.value)
    assert not any(call[-1].startswith("/model") for call in calls)


@pytest.mark.parametrize("case", ["later", "missing-capability", "missing-control", "below-floor"])
def test_C65_google_later_versions_keep_actual_preflight_controls(route, monkeypatch, case):
    import antigravity_wrapper as agy
    import gemini_wrapper as gemini
    name = route["name"]
    version = "1.3.0" if name == "agy" else "0.64.0"
    if name == "agy":
        monkeypatch.setattr(agy, "_probe_agy_version", lambda _: (1, 1, 19) if case == "below-floor" else (1, 3, 0))
        if case == "missing-capability":
            monkeypatch.setattr(agy, "_probe_agy_version", lambda _: None)
        if case == "missing-control":
            def unavailable_guard(*args, **kwargs):
                raise ValueError("required read-only profile unavailable")
            monkeypatch.setattr(agy._agy_agent, "controls", unavailable_guard)
    else:
        original = gemini.subprocess.run
        def probe(argv, **kw):
            if argv[-1] == "--version":
                return subprocess.CompletedProcess(argv, 0, ("0.59.9" if case == "below-floor" else version) + "\n", "")
            result = original(argv, **kw)
            if case == "missing-capability":
                result.stdout = result.stdout.replace("--model", "--removed-model")
            if case == "missing-control":
                result.stdout = result.stdout.replace("--policy", "--removed-policy")
            return result
        monkeypatch.setattr(gemini.subprocess, "run", probe)
    rc, output, error = route["invoke"](["--preflight-only"])
    assert route["calls"] == []
    if case != "later":
        assert rc != 0 and output == ""
        return
    assert rc == 0, error
    record = json.loads(output)
    assert record["agy_version" if name == "agy" else "gemini_version"] == version
    assert record["model"] == ("gemini-4-argon-high" if name == "agy" else "gemini-3.1-pro-preview")
    assert record["effort"] == ("high" if name == "agy" else None)
    assert record["provider_started"] is False
