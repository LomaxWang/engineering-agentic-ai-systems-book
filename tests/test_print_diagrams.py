"""Regression checks for the English diagrams redrawn for a 140 mm proof."""

import json
import math
from pathlib import Path
import re
from xml.etree import ElementTree as ET

import yaml


ROOT = Path(__file__).resolve().parents[1]


def chapter_path(chapter):
    return next((ROOT / "docs/en").glob(f"part*/ch{chapter:02d}_*.md"))


def figure(chapter, index, language="en"):
    # Manuscript order is authoritative. The two Ch39 source stems are reversed.
    page = ROOT / "docs" / language / chapter_path(chapter).relative_to(ROOT / "docs/en")
    refs = re.findall(r"!\[.*?\]\(([^)]+)\)", page.read_text(encoding="utf-8"))
    return ET.parse(page.parent / refs[index - 1]).getroot()


def test_print_diagrams_have_readable_labels():
    # Some chapters have additional illustrations scheduled for a later proof.
    reviewed = {
        1: (1, 2, 3), 2: (1, 2), 3: (1, 2), 4: (1, 2),
        5: (1, 2), 6: (1, 2), 7: (1, 2), 8: (1, 2),
        15: (1,), 16: (2, 3), 18: (1, 2), 19: (1, 2), 21: (2,),
        22: (1, 2), 23: (1, 2), 24: (1, 2, 3), 25: (1, 2),
        26: (1, 2), 27: (1, 2), 28: (2,), 29: (1, 2), 30: (1, 2),
        36: (1, 2, 3), 37: (2,), 38: (1, 2, 3), 39: (1, 2, 3),
    }
    for chapter, indices in reviewed.items():
        for index in indices:
            svg = figure(chapter, index)
            width = float(svg.attrib["viewBox"].split()[2])
            assert svg.findtext("{*}title") and svg.findtext("{*}desc")
            assert svg.find(".//{*}filter") is None
            # The ticket in Fig. 15.1 is rotated. Scaling a label or an
            # ancestor would invalidate the direct width-based calculation.
            for item in svg.iter():
                if "transform" in item.attrib and item.find(".//{*}text") is not None:
                    assert re.fullmatch(r"(?: *(?:translate|rotate)\([^)]+\))+", item.get("transform"))
            labels = svg.findall(".//{*}text")
            assert labels
            for label in labels:
                assert "transform" not in label.attrib
                pt = float(label.attrib["font-size"]) * 140 / 25.4 * 72 / width
                assert label.text and label.text.strip(), (chapter, index)
                assert pt >= 8, (chapter, index, label.text, pt)


def test_book_map_matches_part_titles():
    labels = [node.text for node in figure(1, 3).findall(".//{*}text")]
    for number in range(1, 10):
        page = ROOT / f"docs/en/part{number}/index.md"
        title = page.read_text(encoding="utf-8").splitlines()[0]
        part, name = title.removeprefix("# ").split(": ", 1)
        assert part in labels and name in labels


def test_routing_plot_matches_table_7_4():
    source = chapter_path(7).read_text(encoding="utf-8")
    section = source.split("**Table 7.4**", 1)[1]
    table = section.strip().split("\n\n", 2)[1]
    points = figure(7, 2)
    labels = [" ".join(node.text.split()) for node in points.findall(".//{*}text")]
    markers = {g.attrib["data-policy"]: g[0] for g in points.findall(".//{*}g[@data-policy]")}
    assert len(markers) == 3
    for row in table.splitlines()[2:]:
        policy, eligible, _, total, displayed_cost, _ = map(str.strip, row.strip("|").split("|"))
        successes, tasks = map(int, eligible.split("/"))
        cost = int(total) / successes
        assert displayed_cost == f"{cost:.2f}"
        assert policy in labels and f"{eligible} · Cost {displayed_cost}" in labels
        marker = markers.pop(policy)
        if marker.tag.endswith("circle"):
            x, y = float(marker.get("cx")), float(marker.get("cy"))
        elif marker.tag.endswith("rect"):
            x = float(marker.get("x")) + float(marker.get("width")) / 2
            y = float(marker.get("y")) + float(marker.get("height")) / 2
        else:
            vertices = [tuple(map(float, pair.split(","))) for pair in marker.get("points").split()]
            x, y = (sum(coords) / len(vertices) for coords in zip(*vertices))
        # Axes cover cost 4–6 and success 60–100%. Use unrounded cost for geometry.
        assert math.isclose(x, 98 + 300 * (cost - 4), abs_tol=0.001)
        assert math.isclose(y, 390 - 780 * (successes / tasks - 0.6), abs_tol=0.001)
    assert not markers


def test_latency_points_match_simulation():
    log = ROOT / "examples/ch24/interrupt_timeline.jsonl"
    rows = [json.loads(line) for line in log.read_text(encoding="utf-8").splitlines()]
    expected = {(r["strategy"], r["case_id"]): r for r in rows}
    points = figure(24, 3).findall(".//{*}g[@data-case]")
    assert len(points) == len(expected) == len(rows)
    for point in points:
        key = point.attrib["data-policy"], point.attrib["data-case"]
        row = expected.pop(key)
        latency = row["visible_stop_latency_ms"]
        assert float(point.attrib["data-ms"]) == latency
        # The full policy has an explicitly expanded 0–70 ms axis.
        extent = 70 if key[0] == "cancel_plus_gen_and_flush" else 900
        symbol, = point
        if row["backpressure_active"]:
            center = float(symbol.attrib["x"]) + float(symbol.attrib["width"]) / 2
        else:
            center = float(symbol.attrib["cx"])
        assert abs(center - (40 + 672 * latency / extent)) < 0.001


def test_trace_fields_match_assertion_contract():
    config = ROOT / "examples/ch38/trace_assertions.yaml"
    contract = yaml.safe_load(config.read_text(encoding="utf-8"))
    labels = [node.text for node in figure(38, 3).findall(".//{*}text")]
    start = labels.index("Compare across versions") + 1
    split = labels.index("Exclude from exact comparison")
    assert labels[start:split] == contract["stable_fields"]
    assert labels[split + 1:] == contract["allowed_variable_fields"]


def test_localized_figures_use_the_same_geometry():
    for chapter, index in [(19, 1), (21, 2), (36, 1), (36, 2)]:
        en = figure(chapter, index)
        zh = figure(chapter, index, "zh")
        assert re.search(r"[一-鿿]", zh.findtext("{*}title"))
        assert not re.search(r"[一-鿿]", en.findtext("{*}title"))
        assert en.attrib["viewBox"] == zh.attrib["viewBox"]
        assert [(n.tag, n.attrib) for n in en] == [(n.tag, n.attrib) for n in zh]


def test_recovery_figures_match_chapter_results():
    def cells(chapter, prefix):
        lines = chapter_path(chapter).read_text(encoding="utf-8").splitlines()
        row, = [line for line in lines if line.startswith(f"| {prefix} |")]
        return [value.strip() for value in row.strip("|").split("|")]

    attempts = cells(28, "Downstream attempts for one timeout or slow tool")[1:]
    labels = [n.text for n in figure(28, 2).findall(".//{*}text")]
    assert f"Up to 3 × 3 × 3 = {attempts[0]} downstream attempts" in labels
    assert f"{attempts[1]} attempts" in labels
    assert f"{attempts[2]} attempt" in labels

    labels = [n.text for n in figure(30, 2).findall(".//{*}text")]
    for name, heading in [
        ("Full version rollback", "Versions alone"),
        ("Versions, caches, and in-flight tasks addressed", "Coordinated recovery"),
    ]:
        hits, total = cells(30, name)[3].split("/")
        start = labels.index(heading)
        assert f"{hits} of {total} queries recovered." in labels[start + 1:start + 4]
