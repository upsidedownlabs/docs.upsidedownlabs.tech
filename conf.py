# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

import os
import re
import sys
import yaml
from pathlib import Path
from typing import Any, Dict
import pydata_sphinx_theme

sys.path.append(str(Path(".").resolve()))

project = 'upsidedownlabs.github.io'
copyright = '2026, Upside Down Labs'
author = 'Upside Down Labs'

# Configure PDF build and sidebar links
latex_documents = []
latex_additional_files = ["_static/logo/logo_black_full.pdf"]  # header logo (PDF copy of the .svg)
latex_datasheets = []
pdfs = []

def tex_escape(text):
    """Escape LaTeX special characters in plain text from the datasheet YAML files.
    "10^12" is written as a superscript, as in the docs tables."""
    chars = {"\\": r"\textbackslash{}", "&": r"\&", "%": r"\%", "$": r"\$", "#": r"\#",
             "_": r"\_", "{": r"\{", "}": r"\}", "~": r"$\sim$", "^": r"\textasciicircum{}"}
    escaped = "".join(chars.get(c, c) for c in str(text).strip())
    return re.sub(r"\\textasciicircum\{\}(\w+)", r"\\textsuperscript{\1}", escaped)

def datasheet_tex(tex_name, ds_file):
    """LaTeX lines that set the datasheet first page values for one PDF."""
    with open(ds_file, 'r', encoding='utf-8') as f:
        ds = yaml.safe_load(f) or {}
    lines = ["\\udlset{%s}{datasheet}{}" % tex_name]
    for key in ("tagline", "overview", "note"):
        if ds.get(key):
            lines.append("\\udlset{%s}{%s}{%s}" % (tex_name, key, tex_escape(ds[key])))
    for key in ("features", "applications", "contents"):
        if ds.get(key):
            items = "".join("\\item " + tex_escape(item) for item in ds[key])
            lines.append("\\udlset{%s}{%s}{%s}" % (tex_name, key, items))
    if ds.get("specifications"):
        rows = "\\sphinxhline ".join(
            "\\textbf{%s} & %s \\\\ " % (tex_escape(name), tex_escape(value))
            for name, value in ds["specifications"])
        lines.append("\\udlset{%s}{specifications}{%s}" % (tex_name, rows))
    if ds.get("image"):
        latex_additional_files.append(ds["image"])
        lines.append("\\udlset{%s}{image}{%s}" % (tex_name, ds["image"].split('/')[-1]))
    return lines

with open('conf.yml', 'r') as conf_file:
    conf_data = yaml.safe_load(conf_file)

    pdf_build_all = True
    pdf_build = []
    if(conf_data["pdf_build"] != "all"):
        for name in conf_data["pdf_build"].split(","):
            pdf_build.append(name.lstrip())
        pdf_build_all = False

    for type, data in conf_data.items():
        # PDFs
        if(type == "PDFs"):
            for board, data in conf_data["PDFs"].items():
                name = board
                path = data['path']
                pdf = data.get('pdf', False)

                # Summary sections marked in the product's docs page, left out of its own PDF.
                # Defined for every product, as other PDFs may include the page (e.g. kits)
                if(pdf and os.path.exists(pdf + ".yml")):
                    latex_datasheets.append("\\udlsummary{%s}" % pdf.split('/')[-1])

                # PDF build details
                if(pdf and (name in pdf_build or pdf_build_all)):
                    tex_name = pdf.split('/')[-1]
                    pdfs.append((path, tex_name))
                    latex_documents.append((pdf, tex_name+".tex", "", author, "manual"))
                    # Datasheet first page (optional)
                    if(os.path.exists(pdf + ".yml")):
                        latex_datasheets += datasheet_tex(tex_name, pdf + ".yml")

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = [
    "sphinx_design",
    "pdf_layout",
    "sphinxcontrib.youtube",
    "_extensions.pdf_video",
    "sphinx_copybutton",
    "sphinx.ext.todo",
]

todo_include_todos = False
templates_path = ['_templates']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store', 'env', ".venv"]

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'pydata_sphinx_theme'
html_static_path = ['_static']
html_logo = "_static/logo/logo_black_hr_nbg.svg"
html_favicon = "_static/logo/logo_sqr_bgw.svg"
html_sourcelink_suffix = ""
html_last_updated_fmt = ""
html_theme_path = [pydata_sphinx_theme.Path()]
html_baseurl = "docs.upsidedownlabs.tech"
html_css_files = [
    'css/custom.css',
]

# Pages entry without primary (left) sidebar

# html_sidebars = {

# }

html_theme_options = {
    "external_links": [
        {
            "url": "https://www.digikey.com/en/supplier-centers/myupsidedownlab",
            "name": "DigiKey",
        },
        {
            "url": "https://www.mouser.com/manufacturer/upside-down-labs/",
            "name": "Mouser",
        },
        {
            "url": "https://www.tindie.com/stores/upsidedownlabs/",
            "name": "Tindie",
        },
        {
            "url": "https://www.amazon.in/stores/UpsideDownLabs/Homepage/page/476F15A3-A296-4D5F-A91A-D266CB247355",
            "name": "Amazon India",
        },
        {
            "url": "https://store.upsidedownlabs.tech/",
            "name": "Store India",
        },
        {
            "url": "https://t.ly/ExlaF",
            "name": "GeM India",
        }
    ],
    "header_links_before_dropdown": 6,
    "show_prev_next": True,
    "icon_links": [
        {
            "name": "GitHub",
            "url": "https://github.com/upsidedownlabs/",
            "icon": "fa-brands fa-github",
            "attributes": {"target": "_blank"},
        },
        {
            "name": "Docs",
            "url": "https://docs.upsidedownlabs.tech",
            "icon": "fa-solid fa-book",
            "attributes": {"target": "_blank"},
        },
        {
            "name": "Discord",
            "url": "https://discord.gg/SzYRVz8xRw",
            "icon": "fa-brands fa-discord",
            "attributes": {"target": "_blank"},
        },
        {
            "name": "Instructables",
            "url": "https://www.instructables.com/member/Upside%20Down%20Labs/instructables/",
            "icon": "_static/logo/instructables.svg",
            "type": "local",
            "attributes": {"target": "_blank"},
        },
        {
            "name": "Upside Down Labs",
            "url": "https://upsidedownlabs.tech/",
            "icon": "_static/logo/logo_sqr_bgw.svg",
            "type": "local",
            "attributes": {"target": "_blank"},
        },
    ],
    "logo": {
        "image_dark": "_static/logo/logo_white_hr_nbg.svg",
    },
    "use_edit_page_button": True,
    "show_toc_level": 1,
    "navbar_align": "right",
    "show_nav_level": 1,
    "announcement": "Welcome to Upside Down Labs docs site!",
    # "show_version_warning_banner": True,
    "navbar_center": ["navbar-nav"],
    "navbar_start": ["navbar-logo"],
    "navbar_end": ["theme-switcher", "navbar-icon-links"],
    # "navbar_persistent": ["search-button"],
    "footer_start": ["copyright"],
    "footer_end": ["last-updated"],
    # "content_footer_items": ["last-updated"],
    "secondary_sidebar_items": {
        "**": ["page-toc", "edit-this-page", "sourcelink","pdf"]
    },
}

html_context = {
    "display_github": True,
    "github_user": "upsidedownlabs",
    "github_repo": "upsidedownlabs.github.io",
    "github_version": "main",
    "doc_path": "",
    "conf_py_path": "",
    "show_license": True,
    "pages_url": "https://docs.upsidedownlabs.tech",
    "pages_slug": "",
    "docs_url": "https://docs.upsidedownlabs.tech",
    "edit_page_url_template": "{{ my_vcs_site }}{{ file_name }}",
    "edit_page_provider_name": "GitHub",
    "my_vcs_site": "https://github.com/upsidedownlabs/upsidedownlabs.github.io/edit/main",
    "pdfs": pdfs
}

# -- Options for LaTeX output --
latex_elements = {
    "papersize": "a4paper",
    # Keep instructional figures at the point where readers need them.
    "figure_align": "H",
    "sphinxsetup": (
        "TitleColor={RGB}{31,57,67},InnerLinkColor={RGB}{21,87,106},"
        "OuterLinkColor={RGB}{21,87,106},TableRowColorHeader={RGB}{224,236,238}"
    ),
    "preamble": open("_static/latex/preamble.tex").read() + "\n".join(latex_datasheets),
    "maketitle": "\\udlmaketitle",
    "tableofcontents": "\\udltableofcontents",
    "fncychap": "",  # compact chapter headings are defined in preamble.tex
}

# PDF links to pages that are not part of that PDF: Sphinx keeps only the link text,
# so link them to the page on the docs site instead
from sphinx.builders.latex import LaTeXBuilder

class DocsSiteLinkLaTeXBuilder(LaTeXBuilder):
    def get_target_uri(self, docname, typ=None):
        if docname not in self.docnames:
            return "%s/%s.html" % (html_context["docs_url"], docname)
        return super().get_target_uri(docname, typ)

def setup(app):
    app.add_builder(DocsSiteLinkLaTeXBuilder, override=True)
