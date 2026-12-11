"""Offline, printable YouTube previews; the website keeps its upstream player."""
from html.parser import HTMLParser
from pathlib import Path
import re

from docutils import nodes
from sphinx.transforms.post_transforms import SphinxPostTransform
from sphinx.util import logging
from sphinxcontrib.youtube.youtube import YouTube, youtube


ASSETS = Path(__file__).resolve().with_name("pdf_video_assets")
ID = r"[A-Za-z0-9_-]{11}"
EMBED = re.compile(rf"(?:https?:)?//(?:www\.)?youtube(?:-nocookie)?\.com/embed/({ID})(?:[?#].*)?")
LOG = logging.getLogger(__name__)


class Iframes(HTMLParser):
    def __init__(self):
        super().__init__()
        self.videos = []

    def handle_starttag(self, tag, attrs):
        if tag == "iframe":
            match = EMBED.fullmatch(dict(attrs).get("src") or "")
            if match:
                self.videos.append(match[1])


def preview(video):
    # Callers validate the ID before interpolating it into TeX or a filename.
    image = f"pdf-video-{video}.jpg"
    if not (ASSETS / image).is_file():
        image = "pdf-video-fallback.jpg"
    url = f"https://youtu.be/{video}"
    # One unbreakable block; both the thumbnail and printed URL are links.
    tex = (r"\par\smallskip\noindent\begin{minipage}{\linewidth}\centering" "\n"
           r"\begin{minipage}{.27\linewidth}"
           rf"\href{{{url}}}{{\includegraphics[width=\linewidth]{{{image}}}}}"
           r"\end{minipage}\hspace{1em}\begin{minipage}{.62\linewidth}\raggedright "
           rf"\href{{{url}}}{{\textbf{{Watch on YouTube}}}}\par\url{{{url}}}" "\n"
           r"\end{minipage}\end{minipage}\par\smallskip" "\n")
    return nodes.raw("", tex, format="latex")


class PrintVideos(SphinxPostTransform):
    formats = ("latex",)
    default_priority = 400

    def run(self, **kwargs):
        for node in self.document.findall(youtube):
            # Sharing parameters sometimes accompany the directive's ID.
            video = node["id"].partition("?")[0]
            if re.fullmatch(ID, video):
                node.replace_self(preview(video))
            else:
                LOG.warning("Invalid YouTube video ID: %s", node["id"], location=node)
                node.replace_self(nodes.paragraph(text="YouTube video unavailable"))
        for node in self.document.findall(nodes.raw):
            if node.get("format") != "html" or "iframe" not in node.astext().lower():
                continue
            parser = Iframes()
            parser.feed(node.astext())
            if parser.videos:
                node.replace_self([preview(video) for video in parser.videos])


def use_bundled_images(app, env):
    # sphinxcontrib-youtube 1.4.1 downloads registered thumbnails at priority
    # 500. Drop only its YouTube entries; do not affect other providers.
    if app.builder.format == "latex":
        prefix = YouTube._thumbnail_url.partition("{}")[0]
        for url in list(env.video_remote_images):
            if url.startswith(prefix):
                del env.video_remote_images[url]


def include_assets(app):
    if app.builder.format == "latex":
        app.config.latex_additional_files = [*app.config.latex_additional_files,
                                             *map(str, sorted(ASSETS.glob("pdf-video-*.jpg")))]


def setup(app):
    app.setup_extension("sphinxcontrib.youtube")
    app.connect("builder-inited", include_assets)
    app.connect("env-updated", use_bundled_images, priority=400)
    app.add_post_transform(PrintVideos)
    return {"version": "1", "parallel_read_safe": True, "parallel_write_safe": True}
