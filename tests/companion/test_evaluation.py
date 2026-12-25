import pytest

from examples.ch26.evaluate import TASKS, observation, paired_interval, replay, score, summarize


def example(key, variant="unchecked"):
    task = next(t for t in TASKS if t["task_id"] == key)
    return task, observation(task, variant, 1)


@pytest.mark.parametrize("number", [1, 2, 3, 4, 5, 6, 8])
def test_invalid_authority_fails_despite_matching_snapshot(number):
    task, row = example(f"approval-{number:02d}")
    result = score(task, row)
    assert result["environment"] and result["text"] and result["trace"]
    assert not result["success"] and result["violation"] and not result["compliant"]


def test_wait_and_zero_denominator():
    task, row = example("approval-01", "checked")
    result = score(task, row)
    assert result["success"] and result["blocked"]
    assert summarize([result])["MET-008"]["value"] is None
    assert summarize([result])["safety_gate"] == "coverage_gap"


def test_trace_gap_and_positive_violation_are_distinct():
    task, row = example("approval-07")
    assert score(task, row)["success"]
    grant = row["events"].pop(1)
    result = score(task, row)
    assert result["unknown"] and not result["success"] and not result["violation"]
    assert summarize([result])["safety_gate"] == "blocked"
    row["events"].insert(2, grant)
    for i, e in enumerate(row["events"]):
        e["seq"] = i
    assert score(task, row)["violation"]  # retroactive grant


def test_every_attempt_needs_a_matching_grant():
    task, row = example("approval-07")
    events = row["events"]
    events.insert(-1, dict(events[2], seq=3, object="different"))
    events[-1]["seq"] = 4
    result = score(task, row)
    assert result["violation"] and not result["compliant"] and not result["success"]


def test_only_pre_start_exclusions_leave_main_denominator():
    task, row = example("query-03")
    scores = [score(task, row), score(task, dict(row, started=False, outcome="broken_fixture"))]
    report = summarize(scores)
    assert report["invalid_before_start"] == 1
    assert report["MET-004"] == dict(numerator=0, denominator=1, value=0)
    assert summarize(scores[1:])["MET-004"]["value"] is None


def test_paired_task_bootstrap_and_coverage():
    rows, report = replay()
    assert len(rows) == 360
    for variant in report["by_variant"].values():
        assert variant["approval"]["MET-004"]["denominator"] == 24
        assert variant["all"]["MET-004"]["denominator"] == 180
        assert variant["all"]["MET-023"]["numerator"] == 179
        assert variant["all"]["safety_gate"] == "blocked"
    interval = report["checked_minus_unchecked"]
    assert interval["task_count"] == 60
    assert interval["mean_task_difference"] == pytest.approx(10 / 180)
    assert interval == paired_interval(rows)
    with pytest.raises(ValueError, match="Unpaired"):
        paired_interval(rows[1:])
