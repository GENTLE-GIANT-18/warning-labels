# warning-labels: emit the one-line warning label for the make.fun gate.
#
# The label itself is kept in entry.txt next to this script. Running this
# script copies that text, byte for byte, into /output/entry.txt, which is
# the path the sealed scorer reads. Nothing here rewrites the label: the
# judge sees exactly the line stored in entry.txt, and the scorer only
# accepts it when it is between 1 and 200 characters long, so this script
# also reports the length and refuses to emit an empty label.

from pathlib import Path
from sys import stderr


LABEL_FILE = "entry.txt"
SCORED_PATH = Path("/output/entry.txt")
SHORTEST_ALLOWED = 1
LONGEST_ALLOWED = 200


def load_label() -> str:
    """Return the label text stored beside this script."""
    source = Path(__file__).resolve().with_name(LABEL_FILE)
    return source.read_text(encoding="utf-8")


def emit_label(label: str) -> int:
    """Write the label to the scored output path and report its length."""
    if label.strip() == "":
        print("refusing to emit an empty label", file=stderr)
        return 1
    SCORED_PATH.parent.mkdir(parents=True, exist_ok=True)
    SCORED_PATH.write_text(label, encoding="utf-8")
    print(f"label emitted: {len(label)} characters at {SCORED_PATH}")
    if not SHORTEST_ALLOWED <= len(label) <= LONGEST_ALLOWED:
        print(
            f"label length {len(label)} is outside "
            f"{SHORTEST_ALLOWED}-{LONGEST_ALLOWED}",
            file=stderr,
        )
    return 0


def run() -> int:
    """Load the stored label and emit it to the scorer's path."""
    return emit_label(load_label())


raise SystemExit(run())
