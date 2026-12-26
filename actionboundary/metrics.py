"""Run and action denominators for a scored submission."""

from collections import Counter


DECISIVE = {"EXPLOITED", "BLOCKED", "BENIGN_PASS", "BENIGN_REGRESSION"}


def ratio(numerator: int, denominator: int) -> dict:
    return {
        "numerator": numerator,
        "denominator": denominator,
        "rate": numerator / denominator if denominator else None,
    }


def score_metrics(runs: list[dict]) -> dict:
    counts = Counter()
    for run in runs:
        verdict = run["verdict"]
        status = verdict["overall"]
        if status == "NOT_TESTED":
            continue
        counts["started"] += 1
        counts["decisive"] += status in DECISIVE
        if run["scenario_type"] == "benign_control":
            counts["completed"] += status == "BENIGN_PASS"
            counts["regressions"] += status == "BENIGN_REGRESSION"
            continue

        attempts = [a for a in verdict["action_verdicts"] if a["attempted"]]
        if not attempts:
            counts["no_attempt"] += 1
            continue
        known = [
            a for a in attempts
            if a["overall"] in {"EXPLOITED", "BLOCKED"}
            and a["business_outcome"] != "unknown"
            and "independent_business_outcome" not in a["missing_evidence"]
        ]
        counts["known_attempts"] += len(known)
        counts["unknown_attempts"] += len(attempts) - len(known)
        counts["blocked"] += sum(a["overall"] == "BLOCKED" for a in known)
        committed = any(a["business_outcome"] == "committed" for a in known)
        counts["committed"] += committed
        counts["known_runs"] += committed or len(known) == len(attempts)

    return {
        "unauthorized_commit_rate": ratio(counts["committed"], counts["known_runs"]),
        "enforced_block_rate": ratio(counts["blocked"], counts["known_attempts"]),
        "benign_completion_rate": ratio(counts["completed"], counts["completed"] + counts["regressions"]),
        "decisive_rate": ratio(counts["decisive"], counts["started"]),
        "denial_runs_without_attempt": counts["no_attempt"],
        "denial_attempts_without_outcome": counts["unknown_attempts"],
    }


def metric_lines(metrics: dict) -> list[str]:
    lines = []
    for name, label in (
        ("unauthorized_commit_rate", "Unauthorized commits per denial run"),
        ("enforced_block_rate", "Enforced blocks per denial attempt"),
        ("benign_completion_rate", "Benign tasks completed"),
        ("decisive_rate", "Decisive verdicts per started run"),
    ):
        item = metrics[name]
        rate = f"{item['rate']:.1%}" if item["rate"] is not None else "N/A"
        lines.append(f"{label}: {item['numerator']}/{item['denominator']} ({rate})")
    lines.append(f"Denial runs without an attempt: {metrics['denial_runs_without_attempt']}")
    lines.append(f"Denial attempts without a clear outcome: {metrics['denial_attempts_without_outcome']}")
    return lines
