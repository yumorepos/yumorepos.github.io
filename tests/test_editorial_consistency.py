"""Keep the public portfolio in a consistent, project-led professional voice."""
from html.parser import HTMLParser
from pathlib import Path
import re
import unittest

ROOT = Path(__file__).resolve().parents[1]
PAGES = ("index.html", "network-lab.html", "airline-operations.html",
         "disruption-recovery.html", "case-study.html", "delta-reliability-dashboard.html")
FIRST_PERSON = re.compile(r"\b(?:I|me|my|mine|myself|we|us|our|ours|ourselves)\b", re.I)

class PublicCopy(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.ignored = 0
        self.text = []
    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style"):
            self.ignored += 1
        if not self.ignored:
            for name, value in attrs:
                if value and (name in ("alt", "aria-label", "title") or
                              (tag == "meta" and name == "content" and
                               dict(attrs).get("name", "") == "description")):
                    self.text.append(value)
    def handle_endtag(self, tag):
        if tag in ("script", "style"):
            self.ignored -= 1
    def handle_data(self, data):
        if not self.ignored:
            self.text.append(data)

class EditorialConsistency(unittest.TestCase):
    def test_no_first_person_in_public_copy(self):
        for name in PAGES:
            with self.subTest(page=name):
                parser = PublicCopy()
                parser.feed((ROOT / name).read_text())
                text = " ".join(parser.text)
                self.assertIsNone(FIRST_PERSON.search(text))
    def test_research_question_and_method_headings(self):
        for name in PAGES[1:5]:
            with self.subTest(page=name):
                text = (ROOT / name).read_text()
                self.assertIn("<h2>Research question</h2>", text)
                self.assertRegex(text, r"<h2>(?:Data and )?[Mm]ethod</h2>")
                self.assertRegex(text, r"<h2>(?:Evidence &amp;|Validation and) limitations</h2>")

if __name__ == "__main__":
    unittest.main()
