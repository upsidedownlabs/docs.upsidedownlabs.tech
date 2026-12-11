"""Run with: python -m unittest discover -s tests -p test_pdf_video.py"""
import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
EXT = ROOT / "_extensions"


class VideoBuild(unittest.TestCase):
    def build(self, folder, builder, enabled):
        src = folder / "src"
        src.mkdir(exist_ok=True)
        (src / "index.rst").write_text("""Videos
======

.. youtube:: qRKU_HvapDE
   :align: center

.. raw:: html

   <center><iframe src="https://www.youtube.com/embed/91SVSdoEFzU"></iframe></center>

.. youtube:: vwmID4WjRrE?si=QdjEdg9xENhE_Ubp

.. youtube:: new-video01
""")
        (src / "conf.py").write_text(
            "import sys, socket\n"
            "def offline(*args, **kwargs): raise RuntimeError('unexpected network access')\n"
            "socket.socket.connect = offline\n"
            f"sys.path.insert(0, {str(EXT)!r})\n"
            "project = 'Video test'\n"
            "extensions = ['sphinxcontrib.youtube']\n"
            + ("extensions.append('pdf_video')\n" if enabled else "")
        )
        out = folder / (builder + str(enabled))
        result = subprocess.run([sys.executable, "-m", "sphinx", "-W", "-b", builder,
                                 str(src), str(out)], capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr)
        return out

    def test_all_documented_embeds_have_a_bundled_still(self):
        pattern = re.compile(r"(?:\.\. youtube::\s+|youtube\.com/embed/)([\w-]{11})")
        for section in ("courses", "guides", "hardware", "kits", "research", "software"):
            for doc in (ROOT / section).rglob("*.rst"):
                for video in pattern.findall(doc.read_text(encoding="utf-8")):
                    image = EXT / "pdf_video_assets" / f"pdf-video-{video}.jpg"
                    self.assertTrue(image.read_bytes().startswith(b"\xff\xd8"), str(doc))

    def test_latex_previews_offline(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = self.build(Path(tmp), "latex", True)
            tex = next(out.glob("*.tex")).read_text()
            for video in ("qRKU_HvapDE", "91SVSdoEFzU", "vwmID4WjRrE", "new-video01"):
                self.assertIn("https://youtu.be/" + video, tex)
            for stem in ("qRKU_HvapDE", "91SVSdoEFzU", "vwmID4WjRrE", "fallback"):
                name = f"pdf-video-{stem}.jpg"
                self.assertIn(name, tex)
                self.assertTrue((out / name).is_file())
            self.assertIn("Watch on YouTube", tex)

    def test_html_body_unchanged(self):
        with tempfile.TemporaryDirectory() as tmp:
            outputs = [self.build(Path(tmp), "html", enabled) for enabled in (False, True)]
            bodies = [re.findall(r"<body.*?</body>", (out / "index.html").read_text(), re.S)[0]
                      for out in outputs]
            self.assertEqual(*bodies)
