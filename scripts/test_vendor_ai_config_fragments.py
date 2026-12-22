#!/usr/bin/env python3
"""Tests for scripts/vendor-ai-config-fragments.py.

Run directly (`python3 scripts/test_vendor_ai_config_fragments.py`) or via
`python3 -m unittest discover -s scripts`, which is what CI does.
"""

import importlib.util
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

SCRIPT = Path(__file__).resolve().parent / "vendor-ai-config-fragments.py"
SPEC = importlib.util.spec_from_file_location("vendor_fragments", SCRIPT)
vendor = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(vendor)


class FetchToken(unittest.TestCase):
    def authorization(self, url):
        """Return the Authorization header that fetch() sends to ``url``."""
        with (
            mock.patch.dict(os.environ, {"GITHUB_TOKEN": "placeholder"}),
            mock.patch.object(vendor.urllib.request, "urlopen") as urlopen,
        ):
            vendor.fetch(url)
        return urlopen.call_args.args[0].get_header("Authorization")

    def test_api_request_carries_the_token(self):
        url = "https://api.github.com/repos/Morrison-Lab/ai-config/commits/main"
        self.assertEqual(self.authorization(url), "Bearer placeholder")

    def test_raw_request_carries_no_token(self):
        url = "https://raw.githubusercontent.com/Morrison-Lab/ai-config/main/README.md"
        self.assertIsNone(self.authorization(url))


class Fragments(unittest.TestCase):
    def fragments(self, pages):
        """Run fragments() over a chapters/ tree holding ``pages``."""
        with tempfile.TemporaryDirectory() as tmp:
            chapters = Path(tmp) / "chapters"
            for name, text in pages.items():
                page = chapters / name
                page.parent.mkdir(parents=True, exist_ok=True)
                page.write_text(text, encoding="utf-8")
            with mock.patch.object(vendor, "CHAPTERS", chapters):
                return vendor.fragments()

    def test_reads_every_chapter_once_per_fragment(self):
        pages = {
            "one.qmd": "{{< include ../shared/workflow/b.md >}}\n",
            "two.qmd": "{{< include ../shared/workflow/a.md >}}\n"
            "{{< include ../shared/workflow/b.md >}}\n",
        }
        self.assertEqual(
            self.fragments(pages), ["shared/workflow/a.md", "shared/workflow/b.md"]
        )

    def test_ignores_files_shared_outside_workflow(self):
        pages = {
            "one.qmd": "{{< include ../shared/local.md >}}\n"
            "{{< include ../shared/workflow/a.md >}}\n",
        }
        self.assertEqual(self.fragments(pages), ["shared/workflow/a.md"])

    def test_no_include_is_an_error(self):
        with self.assertRaises(SystemExit):
            self.fragments({"one.qmd": "No includes here.\n"})


class Select(unittest.TestCase):
    INCLUDED = ["shared/workflow/a.md", "shared/workflow/b.md"]

    def test_no_names_keeps_every_fragment(self):
        self.assertEqual(vendor.select(self.INCLUDED, []), self.INCLUDED)

    def test_names_narrow_the_set(self):
        self.assertEqual(
            vendor.select(self.INCLUDED, ["b.md"]), ["shared/workflow/b.md"]
        )

    def test_a_name_no_page_includes_is_an_error(self):
        with self.assertRaises(SystemExit):
            vendor.select(self.INCLUDED, ["c.md"])


if __name__ == "__main__":
    unittest.main()
