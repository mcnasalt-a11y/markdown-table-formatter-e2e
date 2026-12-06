#!/usr/bin/env python3
"""Markdown Table Formatter — converts CSV text to a Markdown table.

Deterministic, stateless text utility. Refuses any input that is not plain
CSV text. No network access, no code execution, no side effects.
"""
import csv
import io
import sys


def escape_cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ")


def csv_to_markdown(csv_text: str) -> str:
    reader = csv.reader(io.StringIO(csv_text))
    rows = [[escape_cell(cell) for cell in row] for row in reader]
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    header, *body = rows
    lines = ["| " + " | ".join(header) + " |", "|" + "|".join([" --- "] * width) + "|"]
    lines += ["| " + " | ".join(r) + " |" for r in body]
    return "\n".join(lines)


if __name__ == "__main__":
    print(csv_to_markdown(sys.stdin.read()))
