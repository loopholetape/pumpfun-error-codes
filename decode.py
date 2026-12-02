#!/usr/bin/env python3
"""Look up a pump.fun or PumpSwap error in errors.json, which has to lie beside this script.

  python decode.py 0x1772
  python decode.py 6004 --program pumpswap
  python decode.py "Program pAMMBay6oceH9fJKBRHGP5D4bD4sWpmSwMn52FMfXEA failed: custom program error: 0x1774"
  python decode.py TooMuchSolRequired
  python decode.py 0x1772 --json

A code alone is looked up in both programs, because both count from 6000 and the same code means different things on
each. A log line that names the program that failed is answered with that program's meaning only, and a name is looked
up as it is written in the interface. The script reads one file and sends nothing anywhere.
"""
import argparse
import json
import re
import sys
from pathlib import Path

NUMBER = r"(0x[0-9a-fA-F]{1,8}|[0-9]{1,10})(?![0-9A-Za-z])"
# The first such line of a log belongs to the program that raised the error, and the programs that called it repeat it.
LINE = re.compile(r"Program ([1-9A-HJ-NP-Za-km-z]{32,44}) failed: custom program error: " + NUMBER)
CUSTOM = re.compile(r"custom program error: " + NUMBER, re.I)
CUSTOM_JSON = re.compile(r'"?Custom"?\s*:\s*([0-9]{1,10})(?![0-9A-Za-z])')
ALONE = re.compile(NUMBER)
NAME = re.compile(r"[A-Za-z][A-Za-z0-9]{2,80}")


def number(text):
    return int(text, 16) if text.lower().startswith("0x") else int(text)


def read(text):
    """The program's address, or None, and the code from a log line, an error message or a code alone; None when the
    text holds no code."""
    found = LINE.search(text)
    if found:
        return found.group(1), number(found.group(2))
    found = CUSTOM.search(text) or CUSTOM_JSON.search(text) or ALONE.fullmatch(text.strip())
    return (None, number(found.group(1))) if found else None


def covered(listing, key):
    """The addresses to look under: every program the list knows, or the one that was asked for."""
    if key:
        return {p["address"] for p in listing["programs"] if p["key"] == key}
    return {p["address"] for p in listing["programs"]} | {a for row in listing["outside"] for a in row["programs"]}


def matches(listing, address, code, key=None):
    """Every entry the code can mean, narrowed to one program when the log line or the caller named it."""
    wanted = covered(listing, key)
    out = []
    for program in listing["programs"]:
        if program["address"] in wanted and address in (None, program["address"]):
            out += [dict(row, where="on " + program["name"]) for row in program["errors"] if row["code"] == code]
    for row in listing["outside"]:
        raised_by = set(row["programs"]) & wanted
        if row["code"] == code and (address in raised_by if address else raised_by):
            out.append(dict(row, where="from " + row["origin"]))
    return out


def named(listing, name, key=None):
    """Every entry with this name, whatever the case of its letters."""
    wanted = covered(listing, key)
    out = []
    for program in listing["programs"]:
        if program["address"] in wanted:
            out += [dict(row, where="on " + program["name"]) for row in program["errors"] if row["name"].lower() == name.lower()]
    for row in listing["outside"]:
        if row["name"].lower() == name.lower() and set(row["programs"]) & wanted:
            out.append(dict(row, where="from " + row["origin"]))
    return out


def sentence(row):
    code = f'{row["hex"]} ({row["code"]}) ' if row["hex"] else ""
    text = f'{code}{row["where"]} is {row["name"]}' if code else f'{row["name"]} comes {row["where"]} and has no number'
    if row.get("message"):
        text += f', and pump.fun’s message for it is “{row["message"]}”'
    # A message that ends its own sentence inside the quotation marks needs no second full stop after them.
    text += "" if text.endswith((".”", "!”", "?”")) else "."
    if row.get("meaning"):
        text += " " + row["meaning"]
    if row.get("guide_url"):
        text += " A guide with a decoded example is at " + row["guide_url"]
    return text


def main(argv=None):
    parser = argparse.ArgumentParser(description="Look up a pump.fun or PumpSwap error without a network connection.")
    parser.add_argument("input", help="a code such as 0x1772 or 6002, an error's name, or a log line or message that holds the code")
    parser.add_argument("--program", choices=("pump", "pumpswap"), help="look in one program only")
    parser.add_argument("--json", action="store_true", help="print the matching entries as JSON")
    parser.add_argument("--file", default=str(Path(__file__).with_name("errors.json")), help="the list to read")
    args = parser.parse_args(argv)
    listing = json.loads(Path(args.file).read_text(encoding="utf-8"))
    text = args.input.strip()
    found = read(text)
    if found:
        address, code = found
        if address and address not in covered(listing, None):
            print(f"The line names the program {address}, which this list does not cover, so it cannot say what {hex(code)} means there.",
                  file=sys.stderr)
            return 1
        rows = matches(listing, address, code, args.program)
        missing = f"The list holds no error with the code {hex(code)} ({code})" + (" for that program." if address or args.program else ".")
    elif NAME.fullmatch(text):
        rows = named(listing, text, args.program)
        missing = f"The list holds no error named {text}."
    else:
        print("The input holds no code such as 0x1772 or 6002, no error name and no line with “custom program error”.", file=sys.stderr)
        return 2
    if args.json:
        print(json.dumps(rows, indent=1, ensure_ascii=False))
    elif rows:
        print("\n\n".join(sentence(row) for row in rows))
    if not rows:
        print(missing, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
