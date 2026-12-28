import json
import resource
import sys

import faiss
import numpy as np
from huggingface_hub import hf_hub_download

with open("shared/models.json") as file:
    config = json.load(file)

wiki = config["wiki"]
path = hf_hub_download(wiki["id"], wiki["index"], repo_type="dataset", revision=wiki["revision"])
index = faiss.read_index(path)
index.nprobe = config["retrieval"]["nprobe"]

# A random vector is enough to check memory usage.
query = np.random.rand(1, index.d).astype("float32")
_, rows = index.search(query, config["retrieval"]["k"])

print(f"Found {(rows >= 0).sum()} hits across {index.ntotal:,} passages")
peak = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
peak_bytes = peak if sys.platform == "darwin" else peak * 1024
print(f"Peak RAM: {peak_bytes / 1024**3:.2f} GiB")
