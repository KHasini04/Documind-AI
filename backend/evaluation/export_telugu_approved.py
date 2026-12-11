import copy
import hashlib
import json
import sys
from pathlib import Path

# Add backend to sys.path so evaluation modules can be imported
sys.path.insert(0, str(Path(r"C:\projects\DocumindAI\backend").resolve()))

from evaluation.review import review_counts
from evaluation.schema_v2 import validate_external_processing
from evaluation.validate_benchmark import validate

source = Path(r"C:\projects\DocumindAI\backend\evaluation\datasets\multilingual-native-v1\corpus.json")
output = Path(r"C:\projects\DocumindAI\backend\evaluation\datasets\multilingual-native-v1\corpus-telugu-approved.json")

with open(source, "r", encoding="utf-8") as f:
    data = json.load(f)

telugu_docs = [d for d in data["documents"] if d["language"] == "te"]
telugu_doc_ids = {d["id"] for d in telugu_docs}

approved_queries = [
    q for q in data["queries"]
    if q["document_id"] in telugu_doc_ids and q["review"]["status"] == "approved"
]

chunk_ids = {c["id"] for d in telugu_docs for c in d["chunks"]}
filtered_queries = []
for q in copy.deepcopy(approved_queries):
    q["relevance"] = {k: v for k, v in q["relevance"].items() if k in chunk_ids}
    filtered_queries.append(q)

result = copy.deepcopy(data)
result["documents"] = copy.deepcopy(telugu_docs)
result["queries"] = filtered_queries
result["label_status"] = "approved"
result["stage"] = "approved_benchmark"
result["export"] = dict(
    kind="approved_telugu_subset",
    source_file=source.name,
    source_sha256=hashlib.sha256(source.read_bytes()).hexdigest(),
    source_review_status_counts=review_counts(data["queries"]),
    selected_query_ids=[q["id"] for q in approved_queries],
    document_count=len(telugu_docs),
    chunk_count=len(chunk_ids),
    query_count=len(approved_queries)
)

validate(output, data=result)
validate_external_processing(result)

encoded = json.dumps(result, ensure_ascii=False, indent=2, allow_nan=False) + "\n"
with output.open("w", encoding="utf-8", newline="\n") as stream:
    stream.write(encoded)

print("Export success!")
print("Doc count:", len(result["documents"]), "Docs:", [d["id"] for d in result["documents"]])
print("Chunk count:", len(chunk_ids))
print("Query count:", len(result["queries"]))
