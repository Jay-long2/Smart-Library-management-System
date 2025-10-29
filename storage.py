"""
storage.py

Simple JSON-lines file storage helpers for books, members and transaction log.
"""
import json
from typing import List, Dict


def load_jsonl(path: str) -> List[Dict]:
    items = []
    try:
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                items.append(json.loads(line))
    except FileNotFoundError:
        # return empty list if file doesn't exist yet
        pass
    return items


def save_jsonl(path: str, items: List[Dict]) -> None:
    # overwrite file with JSON-lines
    with open(path, "w", encoding="utf-8") as f:
        for item in items:
            f.write(json.dumps(item, ensure_ascii=False) + "\n")


def append_line(path: str, line: str) -> None:
    with open(path, "a", encoding="utf-8") as f:
        f.write(line + "\n")
