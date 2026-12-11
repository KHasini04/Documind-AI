"""Approval metadata policy shared by validation, export and reporting."""

import argparse
import copy
import hashlib
import json
import os
import tempfile
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

QUESTION_STATUSES = {"draft_unreviewed", "in_review", "human_reviewed", "approved", "rejected"}
DATASET_STATUSES = QUESTION_STATUSES | {"mixed_review"}


def validate_review(review):
    if not isinstance(review, dict) or review.get("status") not in QUESTION_STATUSES:
        raise ValueError("Invalid query review status")
    if not isinstance(review.get("history"), list):
        raise ValueError("Review history must be a list")
    if review["status"] in {"approved", "rejected"}:
        for field in ("reviewer", "reviewed_at", "notes"):
            if not isinstance(review.get(field), str) or not review[field].strip():
                raise ValueError(f"Human review {field} must be a nonblank string")
        try:
            timestamp = datetime.fromisoformat(review["reviewed_at"])
        except ValueError:
            raise ValueError("Review timestamp must be ISO 8601 with a timezone") from None
        if timestamp.tzinfo is None or timestamp.utcoffset() is None:
            raise ValueError("Review timestamp must include a timezone")


def review_counts(queries, *, allow_missing=False):
    counts = dict(approved=0, human_reviewed=0, pending=0, rejected=0)
    for query in queries:
        review = query.get("review")
        if review is None and allow_missing:
            status = "draft_unreviewed"  # Legacy synthetic fixtures are never assumed approved.
        else:
            validate_review(review)
            status = review["status"]
        counts["pending" if status in {"draft_unreviewed", "in_review"} else status] += 1
    return counts


# This release records only the project owner's explicitly accepted batch.
# Callers receive a deep copy; edits to supplied decisions are rejected.
_ACCEPTED_BATCH = {
    "academic-q04": {
        "grades": {"academic-c1": 1, "academic-c2": 1, "academic-c3": 1, "academic-c4": 0},
        "notes": "Audit courses carry no earned credits and core courses "
        "cannot be replaced. academic-c3 independently supports the "
        "audit-credit part through its zero-credit row.",
        "explanations": {
            "academic-c1": "Provides the audit-credit part of the "
            "answer: audit courses carry no earned "
            "credits.",
            "academic-c2": "Provides the core-course part: core courses cannot be replaced.",
            "academic-c3": "The Audit courses | 0 table row "
            "independently supports the "
            "audit-credit part, but not the "
            "core-course replacement rule.",
        },
    },
    "scholarship-q04": {
        "grades": {
            "scholarship-c1": 1,
            "scholarship-c2": 1,
            "scholarship-c3": 0,
            "scholarship-c4": 0,
        },
        "notes": "The certified-disability marks exception and stated "
        "income ceiling are supported. Assuming INR 230000 means "
        "annual household income, the stated marks and income "
        "satisfy those numerical criteria. The question does not "
        "establish the applicant's first-year undergraduate status "
        "at Veyara Institute or whether another full tuition "
        "scholarship is received. Do not claim guaranteed overall "
        "eligibility.",
        "explanations": {},
    },
    "internship-q04": {
        "grades": {"internship-c1": 1, "internship-c2": 2, "internship-c3": 0, "internship-c4": 1},
        "notes": "The stated academic profile meets the listed criteria, but "
        "the online form and college nomination are both required. "
        "c2 directly resolves that the form alone is insufficient; "
        "c4 independently corroborates the two required "
        "submissions.",
        "explanations": {
            "internship-c1": "Confirms the stated year, "
            "discipline, minimum CGPA and "
            "backlog criteria; it does not "
            "waive nomination.",
            "internship-c2": "Directly states that a college "
            "nomination is required in "
            "addition to the online form, "
            "fully resolving the question.",
            "internship-c4": "Independently corroborates that "
            "both the online form and college "
            "nomination must arrive by the "
            "deadline.",
        },
    },
    "research-q01": {
        "grades": {"research-c1": 2, "research-c2": 0, "research-c3": 1, "research-c4": 0},
        "notes": "c1 directly identifies self-reported tap-use duration and "
        "the planned total of 60 volunteers. c3 independently "
        "confirms 60 total volunteers, with 30 targeted for each "
        "message; 60 is not the per-message count.",
        "explanations": {
            "research-c3": "The table independently confirms 60 "
            "total volunteers; it does not "
            "identify the measured outcome. The "
            "targets are 30 for each message."
        },
    },
    "research-q04": {
        "grades": {"research-c1": 0, "research-c2": 2, "research-c3": 0, "research-c4": 0},
        "notes": "c2 directly establishes age 18 or above, written consent and "
        "the exclusion of students enrolled in the investigator's "
        "assessed course. The exclusion applies despite meeting the "
        "age and consent conditions. c1 is study context rather than "
        "answer-supporting eligibility evidence.",
        "explanations": {
            "research-c2": "Directly states the age and "
            "written-consent conditions and the "
            "decisive exclusion of students in the "
            "investigator's assessed course."
        },
    },
    "research-q05": {
        "grades": {"research-c1": 1, "research-c2": 0, "research-c3": 2, "research-c4": 0},
        "notes": "c1 supports 60 volunteers overall and a two-week duration; "
        "random allocation of 60 alone does not establish equal "
        "groups. c3 directly establishes targets of 30 volunteers per "
        "message and 14 days. These are planned targets and "
        "observation periods, not completed results. c4 remains Grade "
        "0 as instructed.",
        "explanations": {
            "research-c1": "Provides partial answer support "
            "through the two-week duration and "
            "overall total of 60; it does not "
            "independently establish 30 per "
            "message.",
            "research-c3": "Directly gives the planned targets of "
            "30 volunteers for each message and "
            "the 14-day observation period.",
        },
    },
    "policy-q04": {
        "grades": {"policy-c1": 1, "policy-c2": 1, "policy-c3": 0, "policy-c4": 0},
        "notes": "Pseudonymised transcripts with a re-identification key remain "
        "restricted. External sharing requires participant consent "
        "covering the proposed use and data-steward approval. The "
        "restricted research vault requirement explicitly applies to "
        "identifiable interview recordings. Do not claim that the "
        "source explicitly requires pseudonymised transcripts to be "
        "stored in that vault. Interpret the answer as restricted "
        "status and sharing permissions; the original question is "
        "preserved.",
        "explanations": {},
    },
    "policy-q05": {
        "grades": {"policy-c1": 0, "policy-c2": 1, "policy-c3": 2, "policy-c4": 0},
        "notes": "c3 supplies standard retention after project closure: consent "
        "forms seven years and anonymised transcripts five years. c2 "
        "qualifies the answer: legally mandated retention suspends "
        "ordinary deletion until the legal hold is released.",
        "explanations": {
            "policy-c2": "Qualifies the standard retention answer: "
            "legally mandated retention suspends "
            "ordinary deletion until the legal hold is "
            "released."
        },
    },
    "fees-q01": {
        "grades": {"fees-c1": 2, "fees-c2": 1, "fees-c3": 1, "fees-c4": 0},
        "notes": "c1 directly establishes that the caution deposit is paid once on "
        "admission and is refundable after clearance of dues, not a "
        "tuition discount. c2 and c3 provide partial support identifying "
        "the refundable caution deposit without independently "
        "establishing its one-time nature.",
        "explanations": {
            "fees-c2": "Partially supports identification of the "
            "refundable caution deposit and distinguishes "
            "it from tuition payments, but does not "
            "establish one-time payment.",
            "fees-c3": "The refundable caution deposit row identifies "
            "the refundable charge, but does not establish "
            "that it is paid only once.",
        },
    },
    "fees-q04": {
        "grades": {"fees-c1": 1, "fees-c2": 2, "fees-c3": 0, "fees-c4": 0},
        "notes": "c2 directly states that the refundable caution deposit cannot be "
        "used to pay outstanding tuition while the student is enrolled. "
        "c1 provides the supporting refund-after-clearance condition and "
        "distinguishes it from a tuition discount.",
        "explanations": {
            "fees-c1": "Partially supports the answer through the "
            "refund-after-clearance condition and the "
            "distinction from a tuition discount.",
            "fees-c2": "Directly prohibits using the refundable "
            "caution deposit for outstanding tuition while "
            "enrolled, fully resolving the requested "
            "action.",
        },
    },
    "circular-q02": {
        "grades": {"circular-c1": 1, "circular-c2": 2, "circular-c3": 0, "circular-c4": 0},
        "notes": "c1 explains that a bonafide certificate confirms current "
        "enrolment, connecting the question's paraphrase to the named "
        "certificate. c2 directly establishes that unpaid library "
        "dues do not prevent obtaining one; the clearance restriction "
        "applies to the course-completion letter.",
        "explanations": {
            "circular-c1": "Defines a bonafide certificate as "
            "confirming current enrolment, "
            "connecting the question's description "
            "to the certificate named in c2."
        },
    },
    "employment-q01": {
        "grades": {"employment-c1": 2, "employment-c2": 0, "employment-c3": 1, "employment-c4": 0},
        "notes": "c1 directly establishes coverage for confirmed employees "
        "and 18 working days of annual leave per calendar year, "
        "credited monthly. c3 independently confirms the "
        "18-working-day annual leave entitlement but not employee "
        "scope.",
        "explanations": {
            "employment-c3": "Independently confirms the "
            "18-working-day annual leave "
            "entitlement, but does not "
            "establish which employees are "
            "covered."
        },
    },
    "employment-q04": {
        "grades": {"employment-c1": 2, "employment-c2": 1, "employment-c3": 0, "employment-c4": 0},
        "notes": "c1 directly establishes that trainees follow their "
        "training agreement instead of automatically receiving "
        "LP-07 benefits. c2 describes up to six unused annual-leave "
        "days carried forward, but this rule must not be assumed to "
        "apply to trainees.",
        "explanations": {
            "employment-c1": "Directly resolves automatic "
            "applicability: LP-07 covers "
            "confirmed employees, while "
            "trainees follow their training "
            "agreement instead.",
            "employment-c2": "Partially supports the referenced "
            "up-to-six-day carry-forward "
            "provision, without establishing "
            "trainee coverage.",
        },
    },
}
PROTECTED_SHA256 = {
    "multilingual-realistic-v1.json": (
        "be43d024a5a804b74c3d17783dcc510bdbbe48cd3163d43d122e24e74fc6f962"
    ),
    "multilingual-realistic-v1-corpus.md": (
        "900528bf9dc7096bcb089c4d26d3532b2de57adf6cc18af7c634d5846c7a35bd"
    ),
    "multilingual-realistic-v1-human-review.md": (
        "69ce3f010c9fe656e7d5525745c9484bdef12a8adea8dd6e47b02d45e982d5e5"
    ),
    (
        "multilingual-realistic-v1-review-working.before-13"
        "-decisions-20261125T104412402758+0530.json.bak"
    ): ("990c4ce1e2da3da05c17e8f9eba239973387f85b5ea964185983a0427164cbfa"),
    "multilingual-realistic-v1-approved-academic-q01.json": (
        "9b739b41973cd78addcaf19d17316fac2816d440b752403fc2310c9f77bfaef6"
    ),
    "multilingual-realistic-v1-approved-academic-q01-q02.json": (
        "3fee1c835e291635d8e1d1131e0210b70400a5fd8fc1a1d16b6e83f74ce563bf"
    ),
    "multilingual-realistic-v1-approved-academic-q01-q02-q03.json": (
        "d5c4f81b56fb0d7e1a3d203d101b7e4949ed386cbf6c984a0712b238c2b0e412"
    ),
    "multilingual-realistic-v1-README.md": (
        "6fe278da16b55d9afcff77619197fd2853988babb040c07db31a7fd2864c9bde"
    ),
    "synthetic-v1.json": ("dd01bc2319cef36ba2174f31080261c9cc604b0e8acc246ea9b5f0a5bf0f22fe"),
}
WORKING_NAME = "multilingual-realistic-v1-review-working.json"
BACKUP_NAME = (
    "multilingual-realistic-v1-review-working."
    "before-13-decisions-20261125T104412402758+0530.json.bak"
)
ORIGINAL_SHA256 = "990c4ce1e2da3da05c17e8f9eba239973387f85b5ea964185983a0427164cbfa"
PREVIOUS_APPROVALS = {"academic-q01", "academic-q02", "academic-q03"}
DEFAULT_WORKING = Path(__file__).parent / "datasets" / WORKING_NAME
EXPECTED_CHANGES = {
    ("academic-q04", "academic-c3"): (0, 1),
    ("internship-q04", "internship-c2"): (1, 2),
    ("internship-q04", "internship-c4"): (0, 1),
    ("research-q01", "research-c3"): (0, 1),
    ("research-q04", "research-c1"): (1, 0),
    ("research-q04", "research-c2"): (1, 2),
    ("research-q05", "research-c1"): (0, 1),
    ("policy-q05", "policy-c2"): (0, 1),
    ("fees-q01", "fees-c2"): (0, 1),
    ("fees-q01", "fees-c3"): (0, 1),
    ("fees-q04", "fees-c2"): (1, 2),
    ("circular-q02", "circular-c1"): (0, 1),
    ("employment-q01", "employment-c3"): (0, 1),
    ("employment-q04", "employment-c1"): (1, 2),
}


def accepted_decisions():
    """Return a fresh copy of the fixed, explicitly accepted decisions."""
    return copy.deepcopy(_ACCEPTED_BATCH)


def _require(condition, message):
    # Security checks must remain active under python -O.
    if not condition:
        raise ValueError(message)


def _digest(raw):
    return hashlib.sha256(raw).hexdigest()


def build_batch_proposal(path, data, *, decisions=None):
    """Build and fully validate a proposal without changing input or writing files.

    The optional decisions argument may only repeat the exact authorized batch.
    Preview timestamps describe a proposal, not an approval already saved.
    """
    from evaluation.validate_benchmark import validate

    authorized = accepted_decisions()
    supplied = authorized if decisions is None else decisions
    _require(
        json.dumps(supplied, sort_keys=True, allow_nan=False)
        == json.dumps(authorized, sort_keys=True, allow_nan=False),
        "Decisions must exactly match the 13 accepted decisions",
    )
    validate(path, data=data)
    _require(data["label_status"] == "mixed_review", "Expected mixed_review working copy")
    _require(
        {q["id"] for q in data["queries"] if q["review"]["status"] == "approved"}
        == PREVIOUS_APPROVALS,
        "Previous approvals differ",
    )
    _require(
        review_counts(data["queries"])
        == dict(approved=3, human_reviewed=69, pending=0, rejected=0),
        "Expected 3 approved and 69 human_reviewed questions",
    )
    proposal = copy.deepcopy(data)
    documents = {d["id"]: d for d in proposal["documents"]}
    timestamp = datetime.now(ZoneInfo("Asia/Kolkata")).isoformat(timespec="seconds")
    changes = []
    modified = set()
    for query in proposal["queries"]:
        query_id = query["id"]
        if query_id not in authorized:
            continue
        modified.add(query_id)
        old = copy.deepcopy(query)
        decision = authorized[query_id]
        review = query["review"]
        _require(review["status"] == "human_reviewed", "Target is not human_reviewed")
        chunks = documents[query["document_id"]]["chunks"]
        labels = [chunk["label"] for chunk in chunks]
        _require(
            len(labels) == 4 and set(labels) == set(decision["grades"]),
            "Candidate chunk labels do not match accepted decisions",
        )
        prior_evidence = {entry["chunk_id"]: entry for entry in old["evidence"]}
        for chunk in chunks:
            key, label = chunk["id"], chunk["label"]
            old_grade = query["relevance"][key]
            new_grade = decision["grades"][label]
            if old_grade != new_grade:
                changes.append(
                    dict(
                        question_id=query_id,
                        chunk_label=label,
                        chunk_id=key,
                        old_grade=old_grade,
                        new_grade=new_grade,
                    )
                )
                query["relevance"][key] = new_grade
                review["history"].append(
                    dict(
                        action="grade_correction",
                        chunk_id=key,
                        chunk_label=label,
                        old_grade=old_grade,
                        new_grade=new_grade,
                        judgment_kind="answer_support",
                        explanation=decision["explanations"].get(label, decision["notes"]),
                        reviewer="Project owner",
                        reviewed_at=timestamp,
                        timezone="Asia/Kolkata",
                    )
                )
        query["expected_relevant_chunk_ids"] = [
            chunk["id"] for chunk in chunks if query["relevance"][chunk["id"]] > 0
        ]
        evidence = []
        for chunk in chunks:
            key, label = chunk["id"], chunk["label"]
            if query["relevance"][key] == 0:
                continue
            if key in prior_evidence:
                entry = copy.deepcopy(prior_evidence[key])
            else:
                entry = dict(
                    chunk_id=key, quote=chunk["text"], source_ref=copy.deepcopy(chunk["source_ref"])
                )
            entry["explanation"] = decision["explanations"].get(
                label, entry.get("explanation", decision["notes"])
            )
            evidence.append(entry)
        query["evidence"] = evidence
        notes = "Approved after human review. " + decision["notes"]
        review["history"].append(
            dict(
                action="approval",
                old_status=old["review"]["status"],
                new_status="approved",
                reviewer="Project owner",
                reviewed_at=timestamp,
                timezone="Asia/Kolkata",
                explanation=notes,
                previous_review_metadata={
                    key: old["review"][key]
                    for key in ("status", "reviewer", "reviewed_at", "notes")
                },
                previous_relevance=old["relevance"],
                previous_evidence=old["evidence"],
                previous_expected_relevant_chunk_ids=old["expected_relevant_chunk_ids"],
            )
        )
        review.update(
            status="approved", reviewer="Project owner", reviewed_at=timestamp, notes=notes
        )
        # All other review metadata, including original_* fields, stays intact.
        _require(
            {
                k: v
                for k, v in review.items()
                if k not in {"status", "reviewer", "reviewed_at", "notes", "history"}
            }
            == {
                k: v
                for k, v in old["review"].items()
                if k not in {"status", "reviewer", "reviewed_at", "notes", "history"}
            },
            "Original review metadata changed",
        )
        _require(
            review["history"][: len(old["review"]["history"])] == old["review"]["history"],
            "Previous history changed",
        )
        _require(
            {
                k: v
                for k, v in query.items()
                if k not in {"review", "relevance", "evidence", "expected_relevant_chunk_ids"}
            }
            == {
                k: v
                for k, v in old.items()
                if k not in {"review", "relevance", "evidence", "expected_relevant_chunk_ids"}
            },
            "Unrelated question data changed",
        )
    _require(modified == set(authorized), "Accepted questions missing")
    _require(
        {(c["question_id"], c["chunk_label"]): (c["old_grade"], c["new_grade"]) for c in changes}
        == EXPECTED_CHANGES
        and len(changes) == 14,
        "Expected exactly the 14 accepted grade corrections",
    )
    for old, new in zip(data["queries"], proposal["queries"], strict=True):
        if old["id"] not in authorized:
            _require(old == new, "Question outside accepted batch changed")
    _require(
        {k: v for k, v in proposal.items() if k != "queries"}
        == {k: v for k, v in data.items() if k != "queries"},
        "Non-question dataset data changed",
    )
    summary = validate(path, data=proposal)
    _require(
        summary["review_status"] == {"approved": 16, "human_reviewed": 56},
        "Unexpected final review counts",
    )
    return proposal, dict(
        accepted_question_ids=list(authorized),
        grade_changes=changes,
        proposal_timestamp=timestamp,
        validation=summary,
        previous_approvals_unchanged=3,
        other_questions_unchanged=56,
    )


def _preflight(path):
    _require(
        path.name == WORKING_NAME and not path.is_symlink(),
        "Only the designated working filename is allowed; symlinks are forbidden",
    )
    raw = path.read_bytes()
    _require(_digest(raw) == ORIGINAL_SHA256, "Working JSON original SHA-256 mismatch")
    backup = path.parent / BACKUP_NAME
    _require(backup.read_bytes() == raw, "Backup differs from working JSON")
    protected = {}
    for name, expected in PROTECTED_SHA256.items():
        file = path.parent / name
        _require(not file.is_symlink(), f"Protected file is a symlink: {name}")
        actual = _digest(file.read_bytes())
        _require(actual == expected, f"Protected file SHA-256 mismatch: {name}")
        protected[name] = actual
    return raw, protected


def _atomic_save(path, raw, encoded, protected):
    """Flush a sibling temporary file and replace only after repeated preflight."""
    from evaluation.validate_benchmark import validate

    fd, name = tempfile.mkstemp(prefix=".review-batch-", suffix=".tmp", dir=path.parent)
    temporary = Path(name)
    try:
        with os.fdopen(fd, "wb") as stream:
            stream.write(encoded)
            stream.flush()
            os.fsync(stream.fileno())
        validate(path, data=json.loads(temporary.read_bytes()))
        current, hashes = _preflight(path)
        _require(current == raw and hashes == protected, "Files changed during preview")
        os.replace(temporary, path)
    finally:
        temporary.unlink(missing_ok=True)
    _require(path.read_bytes() == encoded, "Saved dataset verification failed")
    validate(path)
    for name, expected in protected.items():
        _require(
            _digest((path.parent / name).read_bytes()) == expected,
            f"Protected file changed after save: {name}",
        )


def run_batch(path=DEFAULT_WORKING, *, write=False):
    """Preview by default. Writing is limited to the checksum-pinned working copy."""
    path = Path(path)
    raw, protected = _preflight(path)
    proposal, report = build_batch_proposal(path, json.loads(raw))
    encoded = (json.dumps(proposal, ensure_ascii=False, indent=2, allow_nan=False) + "\n").encode(
        "utf-8"
    )
    current, hashes = _preflight(path)
    _require(current == raw and hashes == protected, "Files changed during preview")
    if write:
        _atomic_save(path, raw, encoded, protected)
    return dict(
        mode="written" if write else "preview_no_writes",
        **report,
        working_sha256=_digest(path.read_bytes()),
        original_working_sha256=ORIGINAL_SHA256,
        protected_sha256=protected,
        timestamp_note="Recorded approval time" if write else "Provisional; no approval saved",
    )


def main(argv=None):
    parser = argparse.ArgumentParser(description="Preview the 13 accepted human-review decisions.")
    parser.add_argument("--dataset", type=Path, default=DEFAULT_WORKING)
    parser.add_argument("--write", action="store_true", help="Explicitly save the validated batch")
    args = parser.parse_args(argv)
    try:
        result = run_batch(args.dataset, write=args.write)
    except (ValueError, OSError, KeyError, TypeError) as exc:
        parser.exit(2, f"Review batch refused: {exc}\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
