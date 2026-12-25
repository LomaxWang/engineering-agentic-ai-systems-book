"""Regression checks for the English diagrams redrawn for a 140 mm proof."""

import json
from pathlib import Path
import re
from xml.etree import ElementTree as ET

import yaml


ROOT = Path(__file__).resolve().parents[1]


def figure(chapter, index):
    # Manuscript order is authoritative. The two Ch39 source stems are reversed.
    page = next((ROOT / "docs/en").glob(f"part*/ch{chapter}_*.md"))
    refs = re.findall(r"!\[.*?\]\(([^)]+)\)", page.read_text(encoding="utf-8"))
    return ET.parse(page.parent / refs[index - 1]).getroot()


def test_print_diagrams_have_readable_labels():
    for chapter, count in {22: 2, 23: 2, 24: 3, 25: 2, 38: 3, 39: 3}.items():
        for index in range(1, count + 1):
            svg = figure(chapter, index)
            width = float(svg.attrib["viewBox"].split()[2])
            assert svg.findtext("{*}title") and svg.findtext("{*}desc")
            assert svg.find(".//{*}filter") is None
            # This calculation is valid for this set of unscaled, single-line labels.
            assert svg.find(".//*[@transform]") is None
            labels = svg.findall(".//{*}text")
            assert labels
            for label in labels:
                pt = float(label.attrib["font-size"]) * 140 / 25.4 * 72 / width
                assert pt >= 8, (chapter, index, label.text, pt)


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
