"""Print inline icon roles without requiring a web icon font in TeX."""
from docutils import nodes
from sphinx_design.icons import fontawesome


def prepare_print_layout(app, doctree, docname):
    if app.builder.format != "latex":
        return
    # Opt-in for paired detail photos: leave diagrams and screenshots full-size.
    for figure in doctree.findall(nodes.figure):
        if "compact-photo" in figure["classes"]:
            for image in figure.findall(nodes.image):
                image.setdefault("width", "55%")
    for icon in list(doctree.findall(fontawesome)):
        parent = icon.parent
        if not parent.astext().strip():
            # An icon-only link still needs a visible, clickable label.
            parent.replace(icon, nodes.Text(icon["icon"]))
            continue
        if parent[0] is icon and len(parent) > 1 and isinstance(parent[1], nodes.Text):
            # An RST line break after a leading icon must not start a new
            # TeX paragraph between a list marker and its link.
            parent[1] = nodes.Text(parent[1].astext().lstrip())
        parent.remove(icon)


def setup(app):
    app.connect("doctree-resolved", prepare_print_layout)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
