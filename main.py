"""Undervisited Radar forecaster (stub, to be authored in recorded session)."""
import json
from pathlib import Path

def main():
    out = Path("/output")
    out.mkdir(parents=True, exist_ok=True)
    for path in sorted(Path("/input").glob("*.in")):
        (out / (path.stem + ".out")).write_text(json.dumps({"ranked": []}) + "\n")

if __name__ == "__main__":
    main()
