import os
from pathlib import Path

# Midnight grievances, itemised like a breakup text.
TEXT = {"from": "your pillow", "body": "We need to talk: you drool on me, flip me at 3 a.m., then blame me for your sore neck."}

def render(msg):
    # Only the body is the entry; the sender stays metadata.
    return msg["body"].strip()

if __name__ == "__main__":
    line = render(TEXT)
    assert line.endswith(".") and len(line) <= 140 and "\n" not in line
    folder = Path("/output") if Path("/output").is_dir() else Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(line + "\n", encoding="utf-8")
    print(line)
