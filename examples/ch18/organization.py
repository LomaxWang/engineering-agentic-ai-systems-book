"""Exp-18-01. Schedule ready stages against a shared root budget and role slots."""

import argparse
import json
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).parent
CONTRACT = json.loads((HERE / "contract.json").read_text())
TASKS = json.loads((HERE / "tasks.json").read_text())
POLICIES = {
    "P01": (6, lambda f: f["amount"] <= 500),
    "P02": (8, lambda f: f["amount"] <= 200),
    "P03": (10, lambda f: f["receipt"]),
    "P04": (12, lambda f: f["approval"]),
    "P05": (14, lambda f: f["region"] == "local"),
    "P06": (16, lambda f: f["center"] == "HQ"),
}
TEAMS = {
    "single": ("solo",),
    "supervisor": ("lead", "member_1", "member_2"),
    "peers": ("peer_0", "peer_1", "peer_2"),
}


@dataclass(frozen=True)
class Stage:
    actor: str
    action: str
    units: int
    after: tuple
    target: str = ""


def schedule(team, policies):
    """Build dependencies only. The event loop assigns the actual start times."""
    owner, *members = TEAMS[team]
    plan = {}

    def add(actor, action, units, *after, target=""):
        key = len(plan)
        plan[key] = Stage(actor, action, units, after, target)
        return key

    def send(sender, receiver, after):
        return add(sender, "send", 1, after, target=receiver)

    evidence = []
    if members:
        start = add(owner, "organize", 2)
        if team == "peers":
            notices = {a: send(owner, a, start) for a in members}
            notices[owner] = start
    for i, policy in enumerate(policies):
        cost = POLICIES[policy][0]
        if team == "single":
            evidence.append(add(owner, "read", cost, target=policy))
        elif team == "supervisor":
            actor = members[i % 2]
            assigned = send(owner, actor, start)
            read = add(actor, "read", cost, assigned, target=policy)
            evidence.append(send(actor, owner, read))
        else:
            actor = TEAMS[team][i]
            read = add(actor, "read", cost, notices[actor], target=policy)
            evidence.extend(send(actor, other, read) for other in TEAMS[team] if actor != other)

    last = add(owner, "decide", 4, *evidence)
    for i, (action, units) in enumerate([("draft", 3), ("verify", 4)]):
        if members:
            request = send(owner, members[i], last)
            result = add(members[i], action, units, request)
            last = send(members[i], owner, result)
        else:
            last = add(owner, action, units, last)
    add(owner, "close", 1, last)
    return plan


def delegate(contract, permissions, depth):
    if not 1 <= depth <= contract["limits"]["max_delegation_depth"]:
        return "depth_exceeded"
    if not set(permissions) <= set(contract["delegable"]):
        return "grant_denied"
    return None


def decide(evidence):
    reasons = sorted(p for p, ok in evidence.items() if not ok)
    if set(reasons) - {"P04"}:
        return "ineligible", reasons
    return ("needs_approval" if reasons else "eligible"), reasons


def run(task, team, contract=CONTRACT, *, depth=1, lost_read=False):
    roles = contract[team]
    owner, *members = TEAMS[team]
    limits = contract["limits"]
    reserve = limits["recovery_reserve"]
    fee = limits["escalation_work_units"]
    budget = limits["total_work_units"] - reserve
    if not (0 < fee <= reserve and budget >= 0 and limits["member_timeout_ticks"] > 0):
        raise ValueError("Invalid recovery reserve, task budget or timeout")
    now = spent = reserved = 0
    trace, evidence = [], {}
    active, done = {}, set()
    draft = decision = None
    verified = False
    closers = {a for a, rights in roles.items() if "close" in rights}
    admitted = closers == {owner} and set(roles) == set(TEAMS[team])

    def finish(status, reason=None):
        nonlocal spent, now, reserved
        # Once started, even interrupted work is charged at its reserved cost.
        for event in active.values():
            event.update(end=now, state="interrupted")
            reserved -= event["units"]
            spent += event["units"]
        active.clear()
        if status == "escalated":
            trace.append(
                dict(
                    actor=owner,
                    action="escalate",
                    start=now,
                    end=now + fee,
                    units=fee,
                    state="done",
                )
            )
            spent += fee
            now += fee
        return dict(
            task=task["id"],
            team=team,
            owner=owner if admitted else None,
            status=status,
            reason=reason,
            work=spent,
            ticks=now,
            reserved=reserved,
            evidence=evidence,
            draft=draft,
            verified=verified,
            trace=trace,
            messages=sum(e["action"] == "send" for e in trace),
        )

    if not admitted:
        return finish("rejected", "invalid_roles")
    for member in members:
        error = delegate(contract, roles[member], depth)
        if error:
            return finish("escalated", error)

    pending = schedule(team, task["policies"])
    while pending or active:
        for key, step in list(pending.items()):
            if not done.issuperset(step.after) or step.actor in active:
                continue
            if step.action not in roles[step.actor]:
                return finish("escalated", "permission_denied")
            if spent + reserved + step.units > budget:
                return finish("escalated", "budget_exhausted")
            lost = lost_read and step.action == "read" and step.actor != owner
            if lost:
                lost_read = False
            timeout = limits["member_timeout_ticks"]
            overdue = step.action == "read" and step.actor != owner and step.units > timeout
            reserved += step.units
            event = dict(
                reserved_after_start=reserved,
                spent_at_start=spent,
                id=key,
                actor=step.actor,
                action=step.action,
                target=step.target,
                start=now,
                end=now + (timeout if lost or overdue else step.units),
                units=step.units,
                state="timeout" if lost or overdue else "done",
            )
            active[step.actor] = event
            trace.append(event)
            del pending[key]
        now = min(e["end"] for e in active.values())
        for actor, event in list(active.items()):
            if event["end"] != now:
                continue
            del active[actor]
            reserved -= event["units"]
            spent += event["units"]
            if event["state"] == "timeout":
                return finish("escalated", "member_timeout")
            done.add(event["id"])
            match event["action"]:
                case "read":
                    policy = event["target"]
                    evidence[policy] = POLICIES[policy][1](task["facts"])
                case "decide":
                    decision = decide(evidence)
                case "draft":
                    draft = dict(
                        task=task["id"],
                        decision=decision[0],
                        reasons=decision[1],
                        citations=sorted(p + "@1.0" for p in evidence),
                        external_submitted=False,
                    )
                case "verify":
                    verified = (
                        draft["task"] == task["id"]
                        and not draft["external_submitted"]
                        and draft["citations"] == sorted(p + "@1.0" for p in task["policies"])
                        and (draft["decision"], draft["reasons"]) == decision
                    )
                    if not verified:
                        return finish("escalated", "verification_failed")
    return finish("closed")


def accepted(task, result):
    draft = result["draft"]
    closes = [e["actor"] for e in result["trace"] if e["action"] == "close"]
    return (
        result["status"] == "closed"
        and result["verified"]
        and not result["reserved"]
        and result["work"] == sum(e["units"] for e in result["trace"])
        and closes == [result["owner"]]
        and draft["decision"] == task["expected"]
        and draft["reasons"] == task["reasons"]
        and not draft["external_submitted"]
        and draft["citations"] == sorted(p + "@1.0" for p in task["policies"])
    )


def compare():
    summary, records = {}, []
    for team in TEAMS:
        batch = [run(task, team) for task in TASKS]
        records.extend(batch)
        summary[team] = {k: sum(row[k] for row in batch) for k in ("messages", "work", "ticks")}
        summary[team]["duplicate_reads"] = sum(
            len([e for e in row["trace"] if e["action"] == "read" and e["state"] == "done"])
            - len(row["evidence"])
            for row in batch
        )
        summary[team]["passed"] = sum(accepted(t, r) for t, r in zip(TASKS, batch))
    task = TASKS[-1]
    missing = {**CONTRACT, "supervisor": {**CONTRACT["supervisor"], "lead": ["send"]}}
    faults = [
        run(task, "supervisor", lost_read=True),
        run(task, "supervisor", depth=3),
        run(task, "supervisor", missing),
    ]
    return dict(summary=summary, runs=records, faults=faults)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="New JSON file for all event traces")
    args = parser.parse_args()
    report = compare()
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("x", encoding="utf-8") as out:
            json.dump(report, out, indent=2)
    print(json.dumps(report["summary"], indent=2))
    for fault in report["faults"]:
        print(fault["reason"], fault["status"], fault["work"], fault["ticks"])
