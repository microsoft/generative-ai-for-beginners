import tempfile
import unittest
from pathlib import Path

from checker import CoursePathsTrackingCheck
from markdown_checker.checks.broken_paths import BrokenPathsCheck
from markdown_checker.utils import get_links_from_md_file


class TranslationTrackingTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name).resolve()
        self.check = CoursePathsTrackingCheck(self.root / "translations")

    def links(self, content, document="README.md"):
        path = self.root / document
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        return get_links_from_md_file(path)

    def test_translation_links_need_no_tracking(self):
        links = self.links(
            "[French](./translations/fr/README.md)\n"
            "[Guide](./guide.md?WT.mc_id=academic-105485-koreyst)\n"
        )
        self.assertEqual(self.check.run(links), [])

    def test_authored_links_still_need_tracking(self):
        links = self.links("[French](./translations/fr/README.md)\n[Guide](./guide.md)\n")
        issues = self.check.run(links)
        self.assertEqual([issue.link for issue in issues], ["./guide.md"])
        self.assertEqual(issues[0].line_number, 2)

    def test_only_targets_inside_root_translations_are_exempt(self):
        links = self.links(
            "[French](../translations/fr/README.md)\n"
            "[Other folder](./translations/fr/README.md)\n"
            "[Escaping path](../translations/../guide.md)\n",
            "docs/README.md",
        )
        self.assertEqual(
            [issue.link for issue in self.check.run(links)],
            ["./translations/fr/README.md", "../translations/../guide.md"],
        )

    def test_missing_translation_targets_are_still_broken(self):
        links = self.links("[Missing](./translations/fr/missing.md)\n")
        self.assertEqual(self.check.run(links), [])
        self.assertEqual(
            [issue.link for issue in BrokenPathsCheck().run(links)],
            ["./translations/fr/missing.md"],
        )


if __name__ == "__main__":
    unittest.main()
