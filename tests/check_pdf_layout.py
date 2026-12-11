"""Run after `make latex`: python tests/check_pdf_layout.py _build/latex."""
import re
import sys
from pathlib import Path


def check(directory):
    files = sorted(directory.glob("*.tex"))
    assert files, f"No generated manuals in {directory}"
    for path in files:
        tex = path.read_text()
        assert all(pos == "H" for pos in re.findall(r"\\begin\{figure\}\[([^]]+)\]", tex)), path

    patchy = (directory / "muscle-bioamp-patchy.tex").read_text()
    step = patchy.split("Step 1: Connect reference cable}")[-1].split("Step 2: Connecting sensor")[0]
    markers = ["Orient the", "ref-cable-connection", "Push the plug", "patchy-electrode-connection"]
    assert [step.index(m) for m in markers] == sorted(step.index(m) for m in markers), "Step 1 photo order"
    for label in ("EMG Filter", "EMG Envelope"):
        item = patchy.split("}{" + label + "}", 1)[0].rsplit(r"\item {}", 1)[1]
        assert "\n\n" not in item.strip(), f"Detached list marker: {label}"


if __name__ == "__main__":
    check(Path(sys.argv[1]))
