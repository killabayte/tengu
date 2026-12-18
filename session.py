"""Print the fixed profile for Kurama's optimize command. Start a review with /tengu."""
import argparse
import json
from pathlib import Path


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--show", action="store_true", required=True)
    parser.parse_args()
    pair = json.loads(Path(__file__).with_name("frontier.json").read_text())
    print(json.dumps(dict(pair, claude_effort="max", codex_effort="max")))
