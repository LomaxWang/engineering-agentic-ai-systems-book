"""Validate the English manuscript's figure references and companion originals."""
from pathlib import Path
import re
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
IMAGES = ROOT / "docs/images"


def check_print_labels(svg, path, width_mm=140):
    """Check the nominal label size at the working proof width."""
    assert svg.findtext("{*}title") and svg.findtext("{*}desc"), path
    assert svg.find(".//{*}filter") is None, path
    view_width = float(svg.attrib["viewBox"].split()[2])
    points_per_unit = width_mm / 25.4 * 72 / view_width
    labels = svg.findall(".//{*}text")
    assert labels, path
    # This estimate assumes explicit font sizes and unscaled text. Rotation
    # and translation are used in illustrations and do not change the size.
    for node in svg.iter():
        transform = node.get("transform")
        if transform and (node in labels or node.find(".//{*}text") is not None):
            assert re.fullmatch(r"(?: *(?:translate|rotate)\([^)]+\))+", transform), path
    for label in labels:
        assert label.text and label.text.strip(), path
        assert label.find(".//{*}tspan") is None, path
        pt = float(label.attrib["font-size"]) * points_per_unit
        assert 8 <= pt <= 12, (path, label.text, pt)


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
            check_print_labels(root, path)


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
