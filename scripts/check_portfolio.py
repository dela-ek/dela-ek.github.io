"""Guard the public project's catalog, case-study evidence and search metadata."""
from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
import json
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.h1 = 0
        self.ids = []
        self.links = []
        self.cards = []
        self.filters = []
        self.meta = {}
        self.text = []
        self.feed(path.read_text(encoding='utf-8'))
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "h1": self.h1 += 1
        if "id" in a: self.ids.append(a["id"])
        if tag == "a" and "href" in a: self.links.append(a["href"])
        if tag == "article" and "data-category" in a: self.cards.append(a)
        if tag == "button" and "data-filter" in a: self.filters.append(a["data-filter"])
        if tag == "meta" and "name" in a: self.meta[a["name"]] = a.get("content", "")
    def handle_data(self, data):
        self.text.append(data)

def norm(s):
    return re.sub(r"\s+", " ", s).strip()

projects = json.loads((root / "assets/project-index.json").read_text())
assert len(projects) == 15, "Expected 15 verified project records"
assert len({x["slug"] for x in projects}) == len(projects), "Duplicate project slugs"
directory = Page(root / "projects/index.html")
assert len(directory.cards) == len(projects), "Directory card count mismatch"
assert Counter(c["data-category"] for c in directory.cards) == Counter(p["category"] for p in projects)
assert set(directory.filters) == {"all"} | {p["category"] for p in projects}
for p in projects:
    assert p["url"] in directory.links, f"Missing case study: {p['slug']}"
    cards = [c for c in directory.cards if p["title"] in c["data-search"]]
    assert len(cards) == 1, f"Missing/duplicate title in directory: {p['title']}"
    card = cards[0]
    assert card["data-category"] == p["category"]
    for metric, label in p["metrics"]:
        assert metric in card["data-search"] and label in card["data-search"], f"Missing search metric: {p['slug']}"
    assert p["dataset"] in card["data-search"]
    case = Page(root / p["url"].lstrip("/"))
    case_text = norm(" ".join(case.text))
    for metric, label in p["metrics"]:
        assert metric in case_text, f"Case study lacks its catalog metric: {p['slug']} {metric}"
    assert p["dataset"] in case_text, f"Case study lacks dataset label: {p['slug']}"
site_map = {n.text for n in ET.parse(root / "sitemap.xml").getroot().iter("{http://www.sitemaps.org/schemas/sitemap/0.9}loc")}
for p in projects:
    assert "https://dela-ek.github.io" + p["url"] in site_map, f"Sitemap omission: {p['slug']}"
for path in root.rglob("*.html"):
    page = Page(path)
    assert page.h1 == 1, f"Expected one page heading: {path}"
    assert len(page.ids) == len(set(page.ids)), f"Duplicate IDs: {path}"
    assert page.meta.get("viewport"), f"Missing mobile viewport: {path}"
for path in ["assets/fonts/dm-sans-regular.woff","assets/fonts/dm-sans-bold.woff","assets/fonts/fraunces-regular.woff","assets/dela_resume.pdf"]:
    assert (root / path).stat().st_size > 500, f"Missing/truncated asset: {path}"
print(f"Validated {len(projects)} catalog records, evidence metrics, dataset labels, sitemap and all page headings.")
