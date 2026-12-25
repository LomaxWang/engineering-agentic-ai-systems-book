"""Validate the English manuscript's figure references and companion originals."""
from pathlib import Path
import re
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "docs/images"


def test_english_figure_files():
    pages = [ROOT / "docs/en/preface.md", *sorted((ROOT / "docs/en").glob("part*/ch*.md"))]
    for page in pages:
        for alt, ref in re.findall(r"!\[(.*?)\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
            path = (page.parent / ref).resolve()
            assert alt.strip() and path.is_relative_to(IMAGES), (page, ref)
            assert path.suffix == ".svg", path
            root = ElementTree.parse(path).getroot()
            assert root.tag == "{http://www.w3.org/2000/svg}svg", path
            assert root.get("viewBox") and root.find(".//{*}image") is None, path


def test_illustrator_sources_share_their_web_figure_stem():
    for number in (5, 6, 7, 8, 28, 29, 30):
        part = "part2" if number < 9 else "part7"
        chapter = next((ROOT / "docs/en" / part).glob(f"ch{number:02d}_*.md"))
        source = chapter.read_text(encoding="utf-8")
        for index in (1, 2):
            svg, = (IMAGES / part).glob(f"fig_{number:02d}_{index:02d}_*-EN.svg")
            assert f"](../../images/{part}/{svg.name})" in source
            assert not svg.with_suffix(".png").exists()
            for ext in (".ai", ".pdf"):
                assert svg.with_suffix(ext).is_file(), svg
