import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import md_toc


SAMPLE = """# Title

Intro text.

## Install

### Notes

```bash
# not a heading
```

## Usage

## Usage

### Deep dive
"""


class MdTocTests(unittest.TestCase):
    def test_slugify(self):
        self.assertEqual(md_toc.slugify("Hello, World!"), "hello-world")
        self.assertEqual(md_toc.slugify("API v2.0"), "api-v20")

    def test_extract_headings_ignores_code_fences(self):
        headings = md_toc.extract_headings(SAMPLE)
        self.assertEqual(
            headings,
            [
                (1, "Title"),
                (2, "Install"),
                (3, "Notes"),
                (2, "Usage"),
                (2, "Usage"),
                (3, "Deep dive"),
            ],
        )

    def test_build_toc_links_and_nesting(self):
        toc = md_toc.build_toc(SAMPLE)
        self.assertEqual(
            toc.splitlines(),
            [
                "- [Title](#title)",
                "  - [Install](#install)",
                "    - [Notes](#notes)",
                "  - [Usage](#usage)",
                "  - [Usage](#usage-1)",
                "    - [Deep dive](#deep-dive)",
            ],
        )

    def test_max_level(self):
        toc = md_toc.build_toc(SAMPLE, max_level=1)
        self.assertEqual(toc, "- [Title](#title)")


if __name__ == "__main__":
    unittest.main()
