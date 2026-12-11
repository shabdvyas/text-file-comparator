#!/usr/bin/env python3
"""Text File Comparator - show the differences between two text files.

Usage:
    python3 text_file_comparator.py <file1> <file2> [--unified] [--context N]
"""
import argparse
import difflib
import sys


def compare(path1, path2, unified=False, context=3):
    """Return a list of diff lines between two text files."""
    with open(path1, "r", encoding="utf-8", errors="replace") as fh:
        lines1 = fh.readlines()
    with open(path2, "r", encoding="utf-8", errors="replace") as fh:
        lines2 = fh.readlines()

    if unified:
        return list(difflib.unified_diff(
            lines1, lines2, fromfile=path1, tofile=path2, n=context))
    return list(difflib.ndiff(lines1, lines2))


def main():
    parser = argparse.ArgumentParser(description="Compare two text files line by line.")
    parser.add_argument("file1", help="First file")
    parser.add_argument("file2", help="Second file")
    parser.add_argument("--unified", action="store_true",
                        help="Show a unified diff instead of the default ndiff")
    parser.add_argument("--context", type=int, default=3,
                        help="Lines of context for unified diff (default: 3)")
    parser.add_argument("--summary-only", action="store_true",
                        help="Only print how many lines differ, not the diff itself")
    args = parser.parse_args()

    try:
        diff = compare(args.file1, args.file2, args.unified, args.context)
    except FileNotFoundError as exc:
        print(f"Error: {exc.filename} not found.")
        return 1
    except OSError as exc:
        print(f"Error reading file: {exc}")
        return 1

    if args.unified:
        changed = [line for line in diff if line.startswith(("+", "-"))
                   and not line.startswith(("+++", "---"))]
    else:
        changed = [line for line in diff if line.startswith(("+ ", "- "))]

    if not changed:
        print("Files are identical.")
        return 0

    print(f"Files differ: {len(changed)} changed line(s).")
    if not args.summary_only:
        print()
        for line in diff:
            print(line, end="")
    return 0


if __name__ == "__main__":
    sys.exit(main())
