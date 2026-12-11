"""Macro retrieval metrics with explicit unanswerable-query handling."""

import math
from collections import defaultdict
from statistics import mean


def metrics(ranked_ids: list[str], relevance: dict[str, int], k: int) -> dict:
    if type(k) is not int or k < 1:
        raise ValueError("k must be positive")
    if any(type(g) is not int or not 0 <= g <= 3 for g in relevance.values()):
        raise ValueError("grades must be integers from 0 to 3")
    unique = list(dict.fromkeys(ranked_ids))
    relevant = {key for key, grade in relevance.items() if grade > 0}
    base = {"recall": None, "precision": None, "mrr": None, "ndcg": None, "hit_rate": None}
    outcomes = {
        "answerable_empty_rate": float(not unique) if relevant else None,
        "nonempty_rate": float(bool(unique)) if not relevant else None,
        "returned_count": len(unique),
        "top_k_returned_count": len(unique[:k]),
    }
    if not relevant:
        return {**base, **outcomes, "empty_accuracy": float(not unique)}
    hits = sum(key in relevant for key in unique[:k])
    dcg = sum(
        (2 ** relevance.get(key, 0) - 1) / math.log2(rank + 2)
        for rank, key in enumerate(unique[:k])
    )
    ideal = sum(
        (2**grade - 1) / math.log2(rank + 2)
        for rank, grade in enumerate(sorted(relevance.values(), reverse=True)[:k])
    )
    return dict(
        recall=hits / len(relevant),
        precision=hits / k,
        mrr=next((1 / rank for rank, key in enumerate(unique, 1) if key in relevant), 0.0),
        ndcg=dcg / ideal,
        hit_rate=float(hits > 0),
        empty_accuracy=None,
        **outcomes,
    )


def aggregate(rows: list[dict]) -> dict:
    groups = defaultdict(list)
    for row in rows:
        answerability = "answerable" if row["metrics"]["recall"] is not None else "unanswerable"
        dimensions = ["overall", "language:" + row["language"], "category:" + row["category"]]
        if row.get("document_language") is not None:
            dimensions += [
                "document_language:" + row["document_language"],
                "language_pair:" + row["language"] + "->" + row["document_language"],
            ]
        for group in dimensions:
            groups[(row["method"], group)].append(row)
            groups[(row["method"], group + "/answerability:" + answerability)].append(row)
        groups[(row["method"], "answerability:" + answerability)].append(row)
    result = {}
    for (method, group), values in sorted(groups.items()):
        summary = {
            "queries": len(values),
            "answerable": sum(v["metrics"]["recall"] is not None for v in values),
        }
        summary["unanswerable"] = summary["queries"] - summary["answerable"]
        for metric in (
            "recall",
            "precision",
            "mrr",
            "ndcg",
            "hit_rate",
            "empty_accuracy",
            "answerable_empty_rate",
            "nonempty_rate",
            "returned_count",
            "top_k_returned_count",
        ):
            numbers = [v["metrics"][metric] for v in values if v["metrics"].get(metric) is not None]
            summary[metric] = mean(numbers) if numbers else None
        summary["latency_ms_mean"] = mean(v["latency_ms"] for v in values)
        result.setdefault(method, {})[group] = summary
    return result
