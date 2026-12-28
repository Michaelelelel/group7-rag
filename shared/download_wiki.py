"""Download the 2018 index and passage files (about 88 GB on disk)."""
import json

from huggingface_hub import snapshot_download

with open("shared/models.json") as file:
    wiki = json.load(file)["wiki"]

folder = snapshot_download(
    wiki["id"],
    repo_type="dataset",
    revision=wiki["revision"],
    allow_patterns=[wiki["index"], wiki["passages"]],
    max_workers=1,
)
print("Wikipedia folder:", folder)
