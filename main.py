"""Write the one-line late-work excuse entry to entry.txt."""

import os

ENTRY_TEXT = "Sorry I'm late: the elevator recognized me, remembered yesterday's small talk, and took the scenic route to avoid a sequel."


def write_entry(text, out_dir):
    """Write entry.txt (UTF-8, no trailing newline) into out_dir."""
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    write_entry(ENTRY_TEXT, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
