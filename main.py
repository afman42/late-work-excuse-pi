import os

TEXT = "Sorry I'm late: the elevator recognized me, remembered yesterday's small talk, and took the scenic route to avoid a sequel."

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)

with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
