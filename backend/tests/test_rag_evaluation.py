import json
import math

import pytest

from evaluation.metrics import aggregate, metrics
from evaluation.runner import DEFAULT_DATASET, OfflineHashEmbedding, evaluate, load_dataset


def test_perfect_ranking():
    m = metrics(["a", "b"], {"a": 3, "b": 1}, 2)
    assert all(m[k] == 1 for k in ("recall", "precision", "mrr", "ndcg", "hit_rate"))


@pytest.mark.parametrize("ranked", [[], ["x", "y"]])
def test_no_hits(ranked):
    m = metrics(ranked, {"a": 1}, 2)
    assert all(m[k] == 0 for k in ("recall", "precision", "mrr", "ndcg", "hit_rate"))


def test_lower_rank_and_multiple_relevant():
    m = metrics(["x", "a", "b"], {"a": 3, "b": 1}, 2)
    assert m["recall"] == 0.5 and m["precision"] == 0.5 and m["mrr"] == 0.5
    assert m["ndcg"] == pytest.approx((7 / math.log2(3)) / (7 + 1 / math.log2(3)))
    assert metrics(["x", "x2", "a"], {"a": 1}, 2)["mrr"] == 1 / 3


def test_short_result_precision_uses_k():
    assert metrics(["a"], {"a": 1}, 3)["precision"] == 1 / 3


@pytest.mark.parametrize("ids,expected", [([], 1), (["x"], 0)])
def test_no_evidence(ids, expected):
    m = metrics(ids, {}, 2)
    assert m["empty_accuracy"] == expected
    assert all(m[k] is None for k in ("recall", "precision", "mrr", "ndcg", "hit_rate"))


def test_duplicates_do_not_inflate_metrics():
    assert metrics(["a", "a", "b"], {"a": 1, "b": 1}, 2) == metrics(["a", "b"], {"a": 1, "b": 1}, 2)


def test_aggregation():
    rows = [
        dict(
            method="dense",
            language="en",
            category="keyword",
            latency_ms=2,
            metrics=metrics(["a"], {"a": 1}, 1),
        ),
        dict(
            method="dense",
            language="te",
            category="no_evidence",
            latency_ms=4,
            metrics=metrics(["x"], {}, 1),
        ),
    ]
    s = aggregate(rows)["dense"]
    assert s["overall"]["recall"] == 1 and s["overall"]["empty_accuracy"] == 0
    assert s["overall"]["queries"] == 2 and s["overall"]["answerable"] == 1
    assert s["overall"]["latency_ms_mean"] == 3
    assert s["language:te"]["recall"] is None
    assert s["category:keyword"]["hit_rate"] == 1


def test_dataset_scope_validation(tmp_path):
    data = load_dataset(DEFAULT_DATASET)
    data["queries"][0]["relevance"] = {data["documents"][1]["chunks"][0]["id"]: 1}
    path = tmp_path / "invalid.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    with pytest.raises(ValueError, match="query document"):
        load_dataset(path)


def test_hash_embedding_is_deterministic_and_not_label_dependent():
    provider = OfflineHashEmbedding()
    assert provider.embed_query("భుగతాన tax") == provider.embed_documents(["భుగతాన tax"])[0]
    assert len(provider.embed_query("tax")) == 768


def test_runner_reproducible_without_clock_noise():
    a = evaluate(k=2, candidates=3, clock=lambda: 0, exploratory=True)
    b = evaluate(k=2, candidates=3, clock=lambda: 0, exploratory=True)
    assert a == b
    assert len(a["rows"]) == 48
    assert a["mode"] == "offline_hash_simulation_not_gemini"
    assert set(a["summary"]) == {"dense", "bm25", "hybrid"}
    assert all(len(row["ranked"]) <= 3 for row in a["rows"])
