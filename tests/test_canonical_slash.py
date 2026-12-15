import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
from canonical_slash import TAGS, URL, add_slash  # noqa: E402


class CanonicalSlashTest(unittest.TestCase):
    """/landscape redirects to /landscape/, and a canonical must not point at a redirect."""

    def page(self, text):
        holder = tempfile.TemporaryDirectory()
        self.addCleanup(holder.cleanup)
        page = Path(holder.name) / "index.html"
        page.write_text(text)
        return page

    def test_canonical_and_og_url_end_in_a_slash_and_the_app_url_does_not(self):
        app = f'<script>window.baseDS = {{"url":"{URL}"}}</script>'
        page = self.page("".join(tag % URL for tag in TAGS) + app)
        add_slash(page.parent)
        self.assertEqual(page.read_text(), "".join(tag % f"{URL}/" for tag in TAGS) + app)

    def test_a_page_without_the_tags_fails_the_build(self):
        with self.assertRaises(SystemExit):
            add_slash(self.page("<html></html>").parent)


if __name__ == "__main__":
    unittest.main()
