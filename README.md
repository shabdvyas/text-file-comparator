# Text File Comparator

![Python](https://img.shields.io/badge/Python-3.8%2B-blue) ![License](https://img.shields.io/badge/License-MIT-green) ![CLI](https://img.shields.io/badge/Type-CLI-orange)

A command-line tool that compares two text files line by line and shows exactly what changed — useful for checking config files, notes, or code before and after an edit.

## Features

- Default `ndiff` view with `+` / `-` / `?` markers, or `--unified` diff format
- Reports "Files are identical." when nothing changed
- `--summary-only` prints just the count of changed lines
- Configurable context lines for unified diffs (`--context N`)

## How to Run

```bash
python3 text_file_comparator.py old.txt new.txt
python3 text_file_comparator.py old.txt new.txt --unified
python3 text_file_comparator.py old.txt new.txt --summary-only
```

## Example Output

```
Files differ: 2 changed line(s).

  line one
- line two
+ line TWO
  line three
```

## Author

**Shabd Vyas** — [github.com/shabdvyas](https://github.com/shabdvyas)
