"""Actual wrapper persistence must retain exclusive v2 evidence on all outcomes."""
from __future__ import annotations

import json

import pytest

from test_v2_claude_wrapper import invoke
from test_v2_google_wrappers import route, ready
from test_v2_producer_adapter import binding, verdict
import _common


def evidence(cli):
    root = _common._LOG_DIR / cli
    audit = [json.loads(line) for line in (root / "audit.jsonl").read_text().splitlines()]
    paths = list((root / "runs").glob("*.json"))
    assert len(paths) == 1, "one original per-attempt provider record is required, including success"
    return audit[-1], json.loads(paths[0].read_text())


@pytest.mark.parametrize("vendor_exit", [0, 1])
def test_claude_original_provider_evidence_and_six_fields_survive_masked_audit(invoke, vendor_exit):
    rc, output, _, calls, _, expected = invoke(vendor_exit=vendor_exit)
    assert bool(rc) == bool(vendor_exit)
    audit, raw = evidence("claude")
    assert audit["review_binding"] == raw["review_binding"] == binding(expected)
    assert json.loads(raw["stdout"])["structured_output"] == expected
    assert raw["transport"] == audit["transport"]
    assert raw["transport"]["attempt"] == 2
    assert audit.get("stdout", audit.get("stdout_head")) == "<redacted>"
    assert len(calls) == 1


@pytest.mark.parametrize("vendor_exit", [0, 1])
def test_google_original_provider_evidence_owns_entry_and_attempt(route, vendor_exit):
    options, _ = ready(route)
    route["state"]["vendor_exit"] = vendor_exit
    rc, _, _ = route["invoke"](base=options)
    assert bool(rc) == bool(vendor_exit)
    audit, raw = evidence("antigravity" if route["name"] == "agy" else "gemini")
    expected = binding(verdict(route=route["name"], leg_name="google-second"))
    assert audit["review_binding"] == raw["review_binding"] == expected
    assert "google-second" in raw["stdout"]
    assert raw["transport"] == audit["transport"]
    assert audit.get("stdout", audit.get("stdout_head")) == "<redacted>"


def test_unconfigured_claude_v2_log_root_refuses_before_binary_resolution(invoke, monkeypatch):
    monkeypatch.setattr(_common, "_LOG_DIR_CONFIGURED", False)
    rc, _, _, calls, resolutions, _ = invoke()
    assert rc == _common.EXIT_ARG_ERROR
    assert calls == resolutions == []


def test_unconfigured_google_v2_log_root_refuses_before_inference(route, monkeypatch):
    options, _ = ready(route)
    monkeypatch.setattr(_common, "_LOG_DIR_CONFIGURED", False)
    rc, _, _ = route["invoke"](base=options)
    assert rc == _common.EXIT_ARG_ERROR and route["calls"] == []


def test_schema_failure_keeps_expected_binding_and_original_mismatched_reply(invoke):
    rc, _, _, _, _, expected = invoke(output={"leg_name": "wrong-sibling"})
    assert rc == _common.EXIT_SCHEMA_FAIL
    audit, raw = evidence("claude")
    assert raw["review_binding"] == audit["review_binding"] == binding(expected)
    assert json.loads(raw["stdout"])["structured_output"]["leg_name"] == "wrong-sibling"
    assert raw["validated"] is None


def test_legacy_success_still_writes_no_raw_run_log(tmp_path, monkeypatch):
    monkeypatch.setattr(_common, "_LOG_DIR", tmp_path)
    result = _common.RunResult(exit_code=0, stdout="legacy", stderr="", elapsed_s=0)
    assert _common.emit_run_log("claude", [], [], "prompt", result) is None
    assert list(tmp_path.iterdir()) == []


@pytest.fixture
def delivery(tmp_path):
    import hashlib
    import review_round_v2 as rounds

    prompt = tmp_path / "prompt.md"
    body = "head\n비공개\nend\n"
    prompt.write_bytes(body.encode())
    digest = hashlib.sha256(body.encode()).hexdigest()
    stream, dest = tmp_path / "child.jsonl", tmp_path / "observation.json"
    build = "0.179.0-alpha.5.1"
    spawn = dict(parent_thread_id="parent", agent_path="/root/task1", depth=1)
    meta = dict(id="child", cli_version=build, source=dict(subagent=dict(thread_spawn=spawn)))
    context = dict(turn_id="turn", model="selected", effort="high")
    events = [dict(type="session_meta", payload=meta),
              dict(type="event_msg", payload=dict(type="task_started", turn_id="turn")),
              dict(type="turn_context", payload=context)]
    for key, cmd, budget, stdout in [
        ("hash", f"shasum -a 256 {prompt}", 256, f"{digest}  {prompt}\n"),
        ("read", f"cat {prompt}", 16000, body),
    ]:
        command = f"text(await tools.exec_command({{cmd:'{cmd}',max_output_tokens:{budget}}}))\n"
        call = dict(type="custom_tool_call", status="completed", name="exec", input=command, call_id=key)
        result = dict(chunk_id="abc", wall_time_seconds=0.01, exit_code=0,
                      original_token_count=20, output=stdout)
        output = [dict(type="input_text", text="Script completed\nWall time 0.0 seconds\nOutput:\n"),
                  dict(type="input_text", text=json.dumps(result))]
        reply = dict(type="custom_tool_call_output", call_id=key, output=output)
        events.extend(dict(type="response_item", payload=p) for p in (call, reply))
    events.append(dict(type="event_msg", payload=dict(type="task_complete", turn_id="turn")))

    def extract(**kwargs):
        stream.write_text("".join(json.dumps(e) + "\n" for e in events))
        return rounds.extract_native_observation(
            stream, dest, prompt=prompt, digest=digest, parent="parent", handle="child",
            agent_path="/root/task1", model="selected", effort="high", build=build,
            read_tokens=16000, **kwargs)

    return events, extract, dest


def test_native_delivery_ignores_full_preview_on_clipped_read(delivery):
    events, extract, dest = delivery
    block = events[6]["payload"]["output"][1]
    result = json.loads(block["text"])
    events.insert(6, dict(type="event_msg", payload=dict(type="item_completed", stdout=result["output"])))
    block["text"] = json.dumps(dict(result, output="head\n…\nend\n"))
    with pytest.raises(ValueError):
        extract()
    assert not dest.exists()


def test_native_delivery_seals_scoped_observation(delivery):
    events, extract, dest = delivery
    events.insert(7, {"type": "token_usage_record"})
    events.insert(3, {"type": "inter_agent_communication_metadata"})
    events.insert(2, {"type": "world_state"})
    observed = extract()
    assert json.loads(dest.read_bytes()) == observed
    assert observed["admissible"] is False
    assert observed["call_ids"] == ["hash", "read"]
    assert observed["bytes"] == len("head\n비공개\nend\n".encode())
    assert "비공개" not in str(observed)


@pytest.mark.parametrize("index,key,value", [
    (0, "id", "other"), (0, "source", {}), (0, "cli_version", "unknown"),
    (1, "turn_id", "different"), (2, "model", "foreign"), (2, "effort", "low"),
    (3, "status", "failed"), (3, "input", "cat /other"), (4, "call_id", "read"),
    (5, "input", "extra"), (5, "name", "other"), (6, "output", []),
    (7, "type", "turn_aborted"), (7, "turn_id", "other"),
])
def test_native_delivery_refuses_unbound_events(delivery, index, key, value):
    events, extract, dest = delivery
    events[index]["payload"][key] = value
    with pytest.raises(ValueError):
        extract()
    assert not dest.exists()


@pytest.mark.parametrize("index,change", [
    (4, dict(output="wrong")), (4, dict(exit_code=1)),
    (6, dict(output="head\n비공개\nend")), (6, dict(session_id=1)),
    (6, dict(exit_code=False)), (6, dict(truncated=True)),
])
def test_native_delivery_refuses_bad_result(delivery, index, change):
    events, extract, dest = delivery
    block = events[index]["payload"]["output"][1]
    block["text"] = json.dumps(dict(json.loads(block["text"]), **change))
    with pytest.raises(ValueError):
        extract()
    assert not dest.exists()


@pytest.mark.parametrize("position,command,allowed", [
    (3, "source", False), (7, "source", True), (7, "repeat", False), (8, "source", False),
])
def test_native_delivery_needs_adjudication_after_read(delivery, position, command, allowed):
    events, extract, dest = delivery
    call, reply = [dict(e, payload=dict(e["payload"], call_id="extra")) for e in events[5:7]]
    if command == "source":
        call["payload"]["input"] = "text(await tools.exec_command({cmd:'cat README.md'}))\n"
    events[position:position] = [call, reply]
    with pytest.raises(ValueError):
        extract()
    if allowed:
        assert extract(approved_calls=("extra",))["call_ids"][-1] == "extra"
    else:
        with pytest.raises(ValueError):
            extract(approved_calls=("extra",))
        assert not dest.exists()


@pytest.mark.parametrize("fault", ["no_terminal", "duplicate", "parent", "path", "swapped"])
def test_native_delivery_requires_one_ordered_child(delivery, fault):
    events, extract, dest = delivery
    spawn = events[0]["payload"]["source"]["subagent"]["thread_spawn"]
    if fault == "no_terminal":
        events.pop()
    elif fault == "duplicate":
        events.insert(1, events[0])
    elif fault == "parent":
        spawn["parent_thread_id"] = "another"
    elif fault == "path":
        spawn["agent_path"] = "/root/task2"
    else:
        events[3:7] = events[5:7] + events[3:5]
    with pytest.raises(ValueError):
        extract()
    assert not dest.exists()
