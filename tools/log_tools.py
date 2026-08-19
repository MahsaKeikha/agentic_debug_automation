from __future__ import annotations
import re
from collections import Counter
from typing import List, Tuple


ERROR_PATTERNS = [
    r"Traceback \(most recent call last\):",
    r"ERROR\s+.*",
    r"TimeoutError.*",
    r"ConnectionError.*",
    r"HTTP\s*5\d\d.*",
    r"Exception:.*",
]


def extract_error_signatures(log_text: str, limit: int = 10) -> List[Tuple[str, int]]:
    lines = log_text.splitlines()
    found: Counter[str] = Counter()
    for line in lines:
        for pat in ERROR_PATTERNS:
            if re.search(pat, line):
                # normalize numbers slightly
                sig = re.sub(r"\d+", "N", line.strip())[:160]
                found[sig] += 1
                break
    return found.most_common(limit)
