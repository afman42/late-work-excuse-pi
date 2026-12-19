"""Write the one-line late-work excuse entry to entry.txt."""

import os

ENTRY_TEXT = "Sorry I'm late: the elevator recognized me, remembered yesterday's small talk, and took the scenic route to avoid a sequel."


def write_entry(text, out_dir):
    """Write text to entry.txt in out_dir (UTF-8, no trailing newline)."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return path


if __name__ == "__main__":
    write_entry(ENTRY_TEXT, os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
