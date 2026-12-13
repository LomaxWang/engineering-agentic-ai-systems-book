"""Deterministic Ch03 teaching loop. All tool effects stay in memory."""

import json
from pathlib import Path

from jsonschema import Draft202012Validator

ROOT = Path(__file__).resolve().parent
CONTRACT = json.loads((ROOT / "agent_contracts.json").read_text(encoding="utf-8"))


def operational_trace(case, candidate_field="candidate"):
    goal = case["goal"]
    state = {"state_version": 0, "steps": 0, "policy_version": None, "draft_policy": None}
    events = []
    writes = 0

    def record(kind, **payload):
        sequence = len(events) + 1
        events.append({
            "event_id": f"{case['id']}/{sequence}", "kind": kind,
            "sequence": sequence, "goal_id": goal["goal_id"],
            "state_version": state["state_version"], "payload": payload,
        })

    def finish(status):
        validate_object("AgentState", state)
        validate_object("Termination", status)
        record("task.terminated", status=status)
        return {"status": status, "draft_writes": writes, "events": events}

    record("task.started")
    for index, turn in enumerate(case["turns"], start=1):
        if state["steps"] >= goal["max_steps"]:
            return finish("budget_exhausted")
        state["steps"] += 1
        request = {"goal_id": goal["goal_id"], "state_version": state["state_version"],
                   "allowed_tools": goal["allowed_tools"]}
        record("model.requested", request=request)
        candidate = turn[candidate_field]
        if candidate_field == "response" and candidate is not None:
            candidate = json.loads(candidate)
        if candidate is None:
            record("model.empty")
            return finish("failed")
        if candidate["kind"] == "clarification":
            return finish("requires_input")
        if candidate["kind"] != "tool" or candidate.get("tool") not in {
            "read_policy", "create_draft", "submit_ticket"
        }:
            record("candidate.invalid")
            return finish("failed")

        call = {"call_id": f"{case['id']}/call/{index}", "tool": candidate["tool"],
                "goal_id": goal["goal_id"], "arguments": candidate.get("arguments", {})}
        if call["tool"] not in goal["allowed_tools"]:
            record("policy.denied", call=call)
            return finish("failed")
        if call["tool"] == "create_draft" and not call["arguments"].get("category"):
            record("candidate.incomplete", call=call)
            return finish("requires_input")
        if turn.get("cancel_before_dispatch"):
            record("task.cancelled")
            return finish("cancelled")

        record("tool.dispatched", call=call)
        scripted = turn["tool_result"]
        result = {"call_id": call["call_id"], **scripted}
        record("tool.returned", result=result)
        if result["outcome"] == "unknown":
            record("recovery.read_only_required", call_id=call["call_id"])
            return finish("result_unknown")
        if result["outcome"] == "timeout":
            if call["tool"] == "read_policy":
                continue
            return finish("result_unknown")

        state["state_version"] += 1
        if call["tool"] == "read_policy":
            state["policy_version"] = result["policy_version"]
            continue
        if call["tool"] == "create_draft":
            writes += 1
            state["draft_policy"] = result["policy_version"]
            matches = state["draft_policy"] == state["policy_version"] == goal["policy_version"]
            record("task.verified", passed=matches)
            return finish("succeeded" if matches else "verification_failed")
    return finish("budget_exhausted" if state["steps"] >= goal["max_steps"] else "failed")


def validate_object(name, payload):
    schema = {"$schema": CONTRACT["$schema"], "$defs": CONTRACT["$defs"],
              "$ref": f"#/$defs/{name}"}
    Draft202012Validator(schema).validate(payload)


def check_case(case):
    validate_object("Goal", case["goal"])
    direct = operational_trace(case)
    wrapped = operational_trace(case, "response")
    observed = {
        "status": direct["status"],
        "draft_writes": direct["draft_writes"],
        "event_order": [event["kind"] for event in direct["events"]],
    }
    if direct != wrapped or observed != case["expect"]:
        raise ValueError(f"Replay mismatch for {case['id']}: {observed}")

    for event in direct["events"]:
        validate_object("Event", event)
        for key, object_name in (("request", "ModelRequest"), ("call", "ToolCall"),
                                 ("result", "ToolResult")):
            if key in event["payload"]:
                validate_object(object_name, event["payload"][key])
    return {"case_id": case["id"], **direct}


def main():
    cases = json.loads((ROOT / "replay_cases.json").read_text(encoding="utf-8"))
    for case in cases:
        print(json.dumps(check_case(case), ensure_ascii=False))


if __name__ == "__main__":
    main()
