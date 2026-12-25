from copy import deepcopy

import pytest

from examples.ch18.organization import CONTRACT, TASKS, accepted, compare, run


@pytest.mark.parametrize(
    "team, work, ticks, messages",
    [
        ("single", 390, [18, 20, 22, 24, 28, 30, 30, 32, 40, 44, 48, 54], 0),
        ("supervisor", 510, [26, 28, 30, 32, 31, 31, 33, 33, 39, 43, 43, 49], 96),
        ("peers", 534, [28, 30, 32, 34, 31, 31, 33, 33, 34, 36, 38, 38], 120),
    ],
)
def test_tables_18_4_and_18_5(team, work, ticks, messages):
    report = compare()
    assert report["summary"][team] == dict(
        work=work, ticks=sum(ticks), messages=messages, passed=12, duplicate_reads=0
    )
    batch = [r for r in report["runs"] if r["team"] == team]
    assert [r["ticks"] for r in batch] == ticks
    for task, row in zip(TASKS, batch, strict=True):
        reads = [e["target"] for e in row["trace"] if e["action"] == "read"]
        assert sorted(reads) == task["policies"]
        assert sum(e["units"] for e in row["trace"]) == row["work"] <= 76
        ends = {}
        for event in row["trace"]:
            assert event["spent_at_start"] + event["reserved_after_start"] <= 76
            assert event["start"] >= ends.get(event["actor"], 0)
            ends[event["actor"]] = event["end"]


def test_table_18_6_and_partial_evidence():
    faults = compare()["faults"]
    assert [(r["status"], r["work"], r["ticks"]) for r in faults] == [
        ("escalated", 34, 25),
        ("escalated", 2, 2),
        ("rejected", 0, 0),
    ]
    assert faults[0]["evidence"] == {"P05": True}
    assert faults[0]["owner"] == "lead" and faults[-1]["owner"] is None
    for r in faults:
        assert r["reserved"] == 0 and not r["draft"]
        assert not any(e["action"] == "close" for e in r["trace"])


def test_delegation_and_direct_rights_are_separate():
    contract = deepcopy(CONTRACT)
    assert "read" not in contract["supervisor"]["lead"]
    assert run(TASKS[0], "supervisor", contract)["status"] == "closed"
    contract["supervisor"]["member_1"].remove("read")
    assert run(TASKS[0], "supervisor", contract)["reason"] == "permission_denied"
    contract["supervisor"]["member_1"].append("approve")
    assert run(TASKS[0], "supervisor", contract)["reason"] == "grant_denied"
    contract["supervisor"]["member_1"].append("close")
    assert run(TASKS[0], "supervisor", contract)["work"] == 0


def test_in_flight_reservations_prevent_overspend():
    contract = deepcopy(CONTRACT)
    contract["limits"]["total_work_units"] = 22
    result = run(TASKS[-1], "supervisor", contract)
    assert result["reason"] == "budget_exhausted"
    assert result["messages"] == 2
    assert [e["units"] for e in result["trace"] if e["state"] == "interrupted"] == [12]
    assert result["work"] == 2 + 2 + 12 + 2  # organize, assignments, accepted read, escalation
    assert result["reserved"] == 0


def test_expected_answer_is_not_an_input_to_decision():
    task = dict(TASKS[0], expected="ineligible")
    result = run(task, "single")
    assert result["draft"]["decision"] == "eligible"
    assert not accepted(task, result)
