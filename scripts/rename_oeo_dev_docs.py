#!/usr/bin/env python3
"""Rename exported oeo-dev meeting files to a date-prefixed scheme.

Etherpad exports arrive named like ``oeo-dev-100.txt`` / ``.html`` / ``.etherpad``.
The convention for this directory is ``yyyy-mm-dd_oeo-dev-<n>.<ext>``, where the
date is the meeting date recorded inside the file on a ``Date:`` line.

This script finds every file matching ``^oeo-dev-\\d{2,3}\\.(txt|etherpad|html)$``,
determines the meeting date once per meeting number (the three files for a
meeting share a date), and renames each file accordingly.

Usage:
    scripts/rename_oeo_dev_docs.py [DIR] [--dry-run]

DIR defaults to ``oeo-dev-docs`` relative to the repository root.
Use --dry-run to preview the renames without touching the filesystem.
"""

import argparse
import json
import os
import re
import subprocess
import sys

# Matches the export names we want to rename, capturing the meeting number.
NAME_RE = re.compile(r"^oeo-dev-(\d{2,3})\.(txt|etherpad|html)$")

# An ISO date: first match wins, so ranges like "2025-02-13 - 2025-02-14" and
# "2025-10-27/28" resolve to the start date.
ISO_RE = re.compile(r"(\d{4})-(\d{2})-(\d{2})")

# German "dd.mm.yyyy". Day is the first number; month/year come from the trailing
# ".mm.yyyy", so a range like "16./17.04.2026" resolves to 2026-04-16.
GERMAN_RE = re.compile(r"(\d{1,2})\.[\d./]*?(\d{2})\.(\d{4})")

# Read order when resolving a meeting's date: the plain-text export is cleanest.
EXT_PRIORITY = ("txt", "html", "etherpad")


def date_value(path, ext):
    """Return the raw text on the file's ``Date:`` line, or None."""
    with open(path, encoding="utf-8", errors="replace") as fh:
        raw = fh.read()

    if ext == "etherpad":
        # The export is JSON; pull out the pad body so the embedded "\n"
        # separators become real newlines we can match line-by-line.
        try:
            data = json.loads(raw)
            for key, value in data.items():
                if key.startswith("pad:") and isinstance(value, dict):
                    raw = value.get("atext", {}).get("text", "") or raw
                    break
        except (json.JSONDecodeError, AttributeError):
            pass
        m = re.search(r"Date:[ \t]*([^\n]*)", raw)
    elif ext == "html":
        # Value runs until the closing tag or end of line.
        m = re.search(r"Date:[ \t]*([^<\n]*)", raw)
    else:  # txt
        m = re.search(r"^Date:[ \t]*([^\n]*)", raw, re.MULTILINE)

    return m.group(1).strip() if m else None


def normalize(value):
    """Turn a 'Date:' line value into 'yyyy-mm-dd', or None if it has no date."""
    if not value:
        return None
    m = ISO_RE.search(value)
    if m:
        return f"{m.group(1)}-{m.group(2)}-{m.group(3)}"
    m = GERMAN_RE.search(value)
    if m:
        day, month, year = m.group(1), m.group(2), m.group(3)
        return f"{year}-{month}-{int(day):02d}"
    return None


def repo_root():
    try:
        out = subprocess.check_output(
            ["git", "rev-parse", "--show-toplevel"], stderr=subprocess.DEVNULL
        )
        return out.decode().strip()
    except (subprocess.CalledProcessError, OSError):
        return os.getcwd()


def main():
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("directory", nargs="?",
                        help="directory to scan (default: <repo>/oeo-dev-docs)")
    parser.add_argument("--dry-run", action="store_true",
                        help="show what would be renamed without doing it")
    args = parser.parse_args()

    directory = args.directory or os.path.join(repo_root(), "oeo-dev-docs")
    if not os.path.isdir(directory):
        sys.exit(f"error: not a directory: {directory}")

    # Group matching files by meeting number: {number: {ext: filename}}.
    meetings = {}
    for filename in os.listdir(directory):
        m = NAME_RE.match(filename)
        if m:
            meetings.setdefault(m.group(1), {})[m.group(2)] = filename

    renamed = skipped = 0
    for number in sorted(meetings, key=int):
        files = meetings[number]

        # Resolve the meeting date once, from the most reliable available source.
        date = None
        for ext in EXT_PRIORITY:
            if ext in files:
                date = normalize(date_value(os.path.join(directory, files[ext]), ext))
                if date:
                    break

        if date is None:
            for ext in sorted(files):
                print(f"SKIP   {files[ext]}: no meeting date found")
                skipped += 1
            continue

        for ext in sorted(files):
            filename = files[ext]
            new_name = f"{date}_oeo-dev-{number}.{ext}"
            src = os.path.join(directory, filename)
            dst = os.path.join(directory, new_name)

            if os.path.exists(dst):
                print(f"SKIP   {filename}: target already exists ({new_name})")
                skipped += 1
                continue

            print(f"{'DRY    ' if args.dry_run else 'RENAME '}{filename} -> {new_name}")
            if not args.dry_run:
                os.rename(src, dst)
            renamed += 1

    verb = "would rename" if args.dry_run else "renamed"
    print(f"\n{verb} {renamed} file(s), skipped {skipped}.")


if __name__ == "__main__":
    main()
