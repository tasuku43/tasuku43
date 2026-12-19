from collections import Counter
from copy import deepcopy
from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from unittest.mock import patch

import yaml

import build


class Links(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.hrefs = []
        self.ids = []
        self.feed(html)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.append(attrs["id"])
        if tag == "a":
            self.hrefs.append(attrs["href"])


class ProfileTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.resume = build.load("resume")
        cls.portfolio = build.load("portfolio")
        cls.output = build.render(cls.resume, cls.portfolio)

    def test_public_files_and_links(self):
        self.assertEqual(set(self.output), {"resume.md", "portfolio.md", "dist/index.html"})
        site = Links(self.output["dist/index.html"])
        self.assertEqual(len(site.ids), len(set(site.ids)))
        self.assertNotIn("resume-private", self.output["dist/index.html"])
        markdown = []
        for name in build.PAGES:
            markdown.extend(Links(build.MD.render(self.output[name + ".md"])).hrefs)
            self.assertIn("#" + name, site.hrefs)
        for name in build.PAGES:
            self.assertIn("./" + name + ".md", markdown)
        for href in site.hrefs:
            if href.startswith("#"):
                self.assertIn(href[1:], site.ids)
            else:
                self.assertTrue(href.startswith("https://"), href)
        self.assertEqual(Counter(h for h in markdown if h.startswith("https://")),
                         Counter(h for h in site.hrefs if h.startswith("https://")))

    def test_changes_reach_both_formats(self):
        resume, portfolio = deepcopy(self.resume), deepcopy(self.portfolio)
        resume["name"] = "テスト 太郎"
        portfolio["articles"][0]["items"][0]["title"] = "新しい記事"
        output = build.render(resume, portfolio)
        for name, text in (("resume", "テスト 太郎"), ("portfolio", "新しい記事")):
            self.assertIn(text, output[name + ".md"])
            self.assertIn(text, output["dist/index.html"])

    def test_roles_follow_end_dates(self):
        data = deepcopy(self.resume)
        data["experience"] = [{
            "company": "Example", "start": "2020年1月", "end": None,
            "roles": [
                {"team": "New", "start": "2023年1月", "end": None, "description": "A"},
                {"team": "Old", "start": "2020年1月", "end": "2022年12月", "description": "B"},
            ],
        }]
        build.validate("resume", data)
        output = build.render(data, self.portfolio)
        self.assertIn("New（2023年1月 ~ 現在）", output["resume.md"])
        self.assertRegex(output["dist/index.html"], r'class="role current">\s*<h4>New')
        self.assertRegex(output["dist/index.html"], r'class="role">\s*<h4>Old')
        data["experience"][0]["roles"][1]["end"] = None
        with self.assertRaisesRegex(ValueError, "複数"):
            build.validate("resume", data)

    def test_schema_errors(self):
        for key, value in (("name", ""), ("summary", "not a list"), ("typo", "unknown")):
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "resume.yaml"):
                build.validate("resume", dict(self.resume, **{key: value}))
        invalid = deepcopy(self.portfolio)
        del invalid["talks"][0]["event"]
        with self.assertRaisesRegex(ValueError, "event"):
            build.validate("portfolio", invalid)
        invalid = deepcopy(self.portfolio)
        invalid["talks"][0]["url"] = "javascript:alert(1)"
        with self.assertRaisesRegex(ValueError, "url"):
            build.validate("portfolio", invalid)

    def test_duplicate_yaml_keys(self):
        with self.assertRaisesRegex(ValueError, "重複"):
            yaml.load("team: A\nteam: B", Loader=build.UniqueLoader)

    def test_raw_text_is_escaped(self):
        attack = "<script>alert(1)</script>"
        data = dict(self.resume, name=attack, summary=[attack])
        html = build.render(data, self.portfolio)["dist/index.html"]
        self.assertNotIn(attack, html)
        self.assertIn("&lt;script&gt;", html)

    def test_chart_and_prose_use_the_same_numbers(self):
        item = {"text": "約{before}分から約{after}分",
                "comparison": {"label": "時間", "before": 6, "after": 3, "unit": "分"}}
        resume = dict(self.resume, achievements=[{"category": "改善", "items": [item]}])
        build.validate("resume", resume)
        output = build.render(resume, self.portfolio)
        self.assertIn("約6分から約3分", output["resume.md"])
        self.assertIn("約6分から約3分", output["dist/index.html"])
        self.assertIn("width:50.0%", output["dist/index.html"])
        del item["comparison"]
        with self.assertRaisesRegex(ValueError, "comparison"):
            build.validate("resume", resume)

    def test_check_detects_stale_markdown_without_overwriting(self):
        with TemporaryDirectory() as directory, patch.object(build, "ROOT", Path(directory)):
            build.write_files(self.output)
            build.write_files(self.output, check=True)
            path = Path(directory) / "resume.md"
            path.write_text("edited", encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "resume.md"):
                build.write_files(self.output, check=True)
            self.assertEqual(path.read_text(encoding="utf-8"), "edited")
