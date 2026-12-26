"""Find missing and repeated frame numbers in render manifests."""
import re
from collections import Counter, defaultdict


def analyze(text):
    groups = defaultdict(Counter)
    for line in text.splitlines():
        if not line.strip():
            continue
        match = re.fullmatch(r"(.*?)([0-9]+)(\.[A-Za-z0-9]+)", line.strip())
        if not match:
            raise ValueError(f"Expected numbered frame: {line}")
        prefix, digits, ext = match.groups()
        groups[prefix + "#" * len(digits) + ext][int(digits)] += 1
    if not groups:
        raise ValueError("Empty manifest")
    result = {}
    for pattern, counts in groups.items():
        frames = sorted(counts)
        gaps = [[a + 1, b - 1] for a, b in zip(frames, frames[1:]) if b > a + 1]
        result[pattern] = dict(unique=len(frames), missing_inclusive=gaps,
                               duplicates=[n for n in frames if counts[n] > 1])
    return result

    
if __name__ == "__main__":
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="UTF-8 input")
    args = parser.parse_args()
    try:
        report = analyze(args.file.read_text(encoding="utf-8-sig"))
        print(json.dumps(report, indent=2, ensure_ascii=False, allow_nan=False))
    except (ValueError, OSError, ArithmeticError, KeyError, TypeError) as error:
        parser.error(str(error))
