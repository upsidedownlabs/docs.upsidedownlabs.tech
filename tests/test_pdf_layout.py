"""Run with python -m unittest discover -s tests in the docs environment."""
import unittest
from types import SimpleNamespace

from docutils import nodes
from sphinx_design.icons import fontawesome

from pdf_layout import prepare_print_layout


class PrintRolesTest(unittest.TestCase):
    def test_icon_only_link_keeps_label(self):
        link = nodes.reference("", "", fontawesome(icon="github", classes=["fab"]), refuri="https://github.com/")
        prepare_print_layout(SimpleNamespace(builder=SimpleNamespace(format="latex")), link, "guide")
        self.assertEqual(link.astext(), "github")

    def test_html_keeps_icon_and_whitespace(self):
        paragraph = nodes.paragraph("", "", fontawesome(icon="github"), nodes.Text("\nExample"))
        before = paragraph.pformat()
        prepare_print_layout(SimpleNamespace(builder=SimpleNamespace(format="html")), paragraph, "guide")
        self.assertEqual(paragraph.pformat(), before)
