import os
from pathlib import Path

"""Phone-at-1% funniest excuse (140-char limit), in the phone's voice.

The joke reframes dying as quitting: concrete grievances (47 tabs,
flashlight burning in a pocket, 3% called 'plenty') build the case,
and the punchline lands last — the phone may reconsider, coward.
Writes the fixed text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

TEXT = "I didn't die at 1%—I quit: 47 tabs open, flashlight on in your pocket, and you called 3% 'plenty.' Plug me in; I may reconsider, coward."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(TEXT, encoding="utf-8")

if __name__ == "__main__":
    main()
