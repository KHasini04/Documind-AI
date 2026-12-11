"""Export explicitly approved questions without changing or overwriting source assets."""

import argparse
import copy
import hashlib
import json
from pathlib import Path

from evaluation.review import review_counts
from evaluation.validate_benchmark import validate


def export_approved(source, output):
    source, output = Path(source).resolve(), Path(output).resolve()
    if source == output or output.exists():
        raise ValueError("Export must be a new file; overwriting existing assets is forbidden")
    if output.suffix.lower() != ".json" or output.parent != source.parent:
        raise ValueError("Export must be a sibling .json file to preserve corpus references")
    original = source.read_bytes()
    data = json.loads(original.decode("utf-8"))
    validate(source, data=data)  # Validate ALL records, including excluded review metadata.
    approved = [q for q in data["queries"] if q["review"]["status"] == "approved"]
    if not approved:
        raise ValueError("No explicitly approved questions; no export was written")
    result = copy.deepcopy(data)
    result["queries"] = copy.deepcopy(approved)
    result["label_status"] = "approved"
    result["export"] = dict(
        kind="approved_benchmark_subset",
        source_file=source.name,
        source_sha256=hashlib.sha256(original).hexdigest(),
        source_review_status_counts=review_counts(data["queries"]),
        selected_query_ids=[q["id"] for q in approved],
    )
    # Keep the source version: stable chunk IDs incorporate it. Export identity is separate.
    validate(output, data=result)
    if source.read_bytes() != original:
        raise ValueError("Source changed during export; retry against a stable source")
    encoded = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
    # Exclusive creation also guards against a concurrent writer after the initial check.
    with output.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(encoded)
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    try:
        result = export_approved(args.source, args.output)
    except (ValueError, OSError, KeyError, TypeError) as error:
        parser.error(str(error))
    print(f"Exported {len(result['queries'])} explicitly approved questions to {args.output}")


if __name__ == "__main__":
    main()
