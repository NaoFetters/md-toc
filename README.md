# md-toc

Generate a clean table of contents for any Markdown file.

## Features

- Detects ATX headings (`#` to `######`)
- Ignores headings inside fenced code blocks
- Produces GitHub-style anchor links
- Handles duplicate headings with numeric suffixes
- Configurable maximum heading depth

## Requirements

Python 3.9+ (standard library only)

## Usage

```bash
python md_toc.py README.md
python md_toc.py docs/guide.md --max-level 2 -o TOC.md
```

### Example

Input:

```md
# Title

## Install

### Notes

## Usage
```

Output:

```md
- [Title](#title)
  - [Install](#install)
    - [Notes](#notes)
  - [Usage](#usage)
```

## Tests

```bash
python -m unittest discover -s tests -v
```

## License

MIT
