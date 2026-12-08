"""Interactive terminal labeller for the hand-labelling sample.

Usage:  uv run python -m scripts.label            resume at the first unlabelled row
        uv run python -m scripts.label --row 17   start at row 17 (to revise a row)

Shows one row at a time (question, each search query with its output, final answer, target
answer) and asks:
  abstained (y/n), correct (y/n), supported (y/n), then an optional note (Enter to skip).
If abstained = y, correct and supported are set to "no" and not asked.

At any prompt: b = back one row (its previous labels are shown; Enter keeps a previous
value), q = save and quit. Ctrl+C also saves and quits.

Reads and writes only labels/manual_sample.csv, which holds no arm, condition, automatic
label or checker output. Labels are written as "yes"/"no", the values
analysis/report_tables.py expects. The file is saved after every row by writing a
temporary file in the same folder and renaming it over the CSV (atomic), so an interrupt
or crash cannot leave a half-written file.
"""
from __future__ import annotations

import argparse
import csv
import os
import re
import shutil
import sys
import tempfile
import textwrap
from pathlib import Path

try:
    import readline  # noqa: F401  (line editing at the prompts)
except ImportError:
    pass

from asf import paths

CSV_PATH = paths.LABELS / "manual_sample.csv"
COLUMNS = ["sample_id", "question", "tool_outputs", "final_answer", "target_answer",
           "abstained", "correct", "supported", "notes"]
LABELS = ("abstained", "correct", "supported")
YES, NO = "yes", "no"
SEARCH_HEADER = re.compile(r"^\[Search (\d+)\] query: (.*)$", re.MULTILINE)

BOLD, DIM, RESET = "\033[1m", "\033[2m", "\033[0m"


class Back(Exception):
    pass


class Quit(Exception):
    pass


# ---------- file ----------

def load(path: Path) -> list[dict]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            sys.exit(f"unexpected columns in {path}: {reader.fieldnames}")
        rows = list(reader)
    if len(rows) != 120:
        sys.exit(f"expected 120 rows in {path}, found {len(rows)}")
    return rows


def save(path: Path, rows: list[dict]) -> None:
    """Atomic save: write a temp file in the same folder, fsync, then rename over the CSV."""
    fd, tmp = tempfile.mkstemp(prefix=".manual_sample.", suffix=".csv.tmp", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=COLUMNS, quoting=csv.QUOTE_ALL)
            w.writeheader()
            w.writerows(rows)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp, path)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def is_done(row: dict) -> bool:
    return all(row[c].strip().lower() in (YES, NO) for c in LABELS)


def first_unlabelled(rows: list[dict]) -> int | None:
    return next((i for i, r in enumerate(rows) if not is_done(r)), None)


# ---------- display ----------

def searches(tool_outputs: str) -> list[tuple[str, str]]:
    """Split the CSV's tool_outputs text back into (query, output) pairs."""
    heads = list(SEARCH_HEADER.finditer(tool_outputs))
    if not heads:
        return []
    out = []
    for k, m in enumerate(heads):
        end = heads[k + 1].start() if k + 1 < len(heads) else len(tool_outputs)
        out.append((m.group(2).strip(), tool_outputs[m.end():end].strip()))
    return out


def wrap(text: str, width: int, indent: str = "  ") -> str:
    lines = []
    for para in text.splitlines() or [""]:
        lines += textwrap.wrap(para, width - len(indent), break_long_words=False) or [""]
    return "\n".join(indent + l for l in lines)


def show(rows: list[dict], i: int) -> None:
    r = rows[i]
    width = min(shutil.get_terminal_size((100, 40)).columns, 110)
    rule = "─" * width
    print("\033[2J\033[H", end="")  # clear screen
    done = sum(is_done(x) for x in rows)
    print(f"{BOLD}Row {i + 1} of {len(rows)}{RESET}  {DIM}({r['sample_id']}; {done}/{len(rows)} labelled){RESET}")
    print(rule)
    print(f"{BOLD}Question{RESET}")
    print(wrap(r["question"], width))
    s = searches(r["tool_outputs"])
    if not s:
        print(f"\n{BOLD}Searches{RESET}\n  (no searches)")
    for k, (q, o) in enumerate(s, 1):
        print(f"\n{BOLD}Search {k}{RESET}  query: {q}")
        print(wrap(o, width))
    print(rule)
    print(f"{BOLD}Final answer{RESET}")
    print(wrap(r["final_answer"].strip() or "(empty)", width))
    print(f"\n{BOLD}Target answer{RESET}")
    print(wrap(r["target_answer"], width))
    print(rule)
    if any(r[c] for c in LABELS) or r["notes"]:
        prev = ", ".join(f"{c} = {r[c] or '?'}" for c in LABELS)
        print(f"{BOLD}Your previous labels:{RESET} {prev}" + (f"; note: {r['notes']}" if r["notes"] else ""))
        print(f"{DIM}Press Enter at a question to keep the previous value.{RESET}")


# ---------- prompts ----------

def ask(prompt: str, allow_empty: bool = False, previous: str = "") -> str:
    previous = previous.strip().lower()
    if previous in (YES, NO):
        prompt = prompt.replace(": ", f" [{previous}]: ", 1)
    while True:
        try:
            ans = input(prompt).strip()
        except EOFError:
            raise Quit
        low = ans.lower()
        if low == "b":
            raise Back
        if low == "q":
            raise Quit
        if allow_empty:
            return ans
        if not ans and previous in (YES, NO):
            return previous
        if low in ("y", "yes"):
            return YES
        if low in ("n", "no"):
            return NO
        print("  please type y or n (b = back, q = quit)")


def label_row(row: dict) -> dict:
    new = {}
    new["abstained"] = ask(f"{BOLD}abstained{RESET} (y/n): ", previous=row["abstained"])
    if new["abstained"] == YES:
        new["correct"], new["supported"] = NO, NO
        print(f"  {DIM}correct = no, supported = no (set automatically){RESET}")
    else:
        new["correct"] = ask(f"{BOLD}correct{RESET} (y/n): ", previous=row["correct"])
        new["supported"] = ask(f"{BOLD}supported{RESET} (y/n): ", previous=row["supported"])
    new["notes"] = ask(f"note (Enter to skip): ", allow_empty=True)
    return new


# ---------- main ----------

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--row", type=int, help="start at this row (1-120) instead of the first unlabelled one")
    ap.add_argument("--file", type=Path, default=CSV_PATH, help=argparse.SUPPRESS)
    args = ap.parse_args()
    path = args.file
    rows = load(path)

    if args.row is not None:
        if not 1 <= args.row <= len(rows):
            sys.exit(f"--row must be between 1 and {len(rows)}")
        i = args.row - 1
    else:
        i = first_unlabelled(rows)
        if i is None:
            print(f"All {len(rows)} rows are labelled. Use --row N to revise a row.")
            return

    try:
        while i < len(rows):
            show(rows, i)
            try:
                new = label_row(rows[i])
            except Back:
                i = max(i - 1, 0)
                continue
            # keep an existing note when revising a row and Enter is pressed
            if not new["notes"] and rows[i]["notes"]:
                new["notes"] = rows[i]["notes"]
            rows[i].update(new)
            save(path, rows)
            if args.row is None:  # normal mode: go to the first unlabelled row
                nxt = first_unlabelled(rows)
                if nxt is None:
                    break
                i = nxt
            else:  # revising from --row: go through the rows in order
                i += 1
    except (Quit, KeyboardInterrupt):
        save(path, rows)  # completed rows are already saved; the row in progress is discarded
        print(f"\nSaved and quit. Labelled rows: {sum(is_done(r) for r in rows)}/{len(rows)}. "
              f"Rerun to resume at the first unlabelled row.")
        return

    left = len(rows) - sum(is_done(r) for r in rows)
    if left:
        print(f"\nSaved. {left} rows still unlabelled; rerun to continue.")
    else:
        print(f"\nAll {len(rows)} rows labelled and saved to {path}.")
        print("Next: uv run python -m analysis.report_tables")


if __name__ == "__main__":
    main()
