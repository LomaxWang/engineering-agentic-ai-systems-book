"""Check the bilingual chapter index against the public examples on disk."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://github.com/datascale-ai/engineering-agentic-ai-systems-book/"
LINK = re.compile(r"\]\(" + re.escape(BASE) + r"(tree|blob)/main/([^)#]+)\)")


def test_companion_indexes_match_chapters_and_each_other():
    indexes = []
    for language in ("zh", "en"):
        root = ROOT / "docs" / language
        text = (root / "asset_contract.md").read_text(encoding="utf-8")
        rows = [line for line in text.splitlines() if "](part" in line and line.startswith("| [")]
        assert len(rows) == 39
        for number, row in enumerate(rows, 1):
            chapter = next(root.glob(f"part*/ch{number:02}_*.md"))
            assert f"]({chapter.relative_to(root).as_posix()})" in row
            directory = f"ch{number:02}"
            if number in (5, 6, 7, 8, 28, 29, 30):
                directory = f"model_studies/{directory}"
            elif 19 <= number <= 21:
                directory = f"ch36/reports/study_20261120/{directory}"
            assert any(path.rstrip("/") == f"examples/{directory}" or
                       path.startswith(f"examples/{directory}/") for _, path in LINK.findall(row)), row
        assert "examples/ch36/fixtures/study/role_contracts.json" in rows[17]
        for number, entry in [(18, "organization"), (26, "evaluate"), (27, "benchmark")]:
            assert (ROOT / "examples" / f"ch{number}" / f"{entry}.py").is_file()
        links = LINK.findall(text)
        for kind, path in links:
            target = ROOT / path
            assert (target.is_dir() if kind == "tree" else target.is_file()), path
        indexes.append(links)
    assert indexes[0] == indexes[1]


def test_public_example_links_resolve():
    examples = ROOT / "examples"
    readme = (examples / "README.md").read_text(encoding="utf-8")
    for directory in examples.iterdir():
        if directory.is_dir() and (not directory.name.startswith((".", "_"))):
            assert f"]({directory.name}/)" in readme
    for page in examples.rglob("*.md"):
        if any(part.startswith(".") for part in page.parts):
            continue
        text = page.read_text(encoding="utf-8")
        for ref in re.findall(r"\]\(([^ )#]+)", text):
            if not ref.startswith(("https:", "http:", "mailto:")):
                assert (page.parent / ref).exists(), (page, ref)


def test_organization_schedules_match_both_editions_of_table_18_5():
    from examples.ch18.organization import TASKS, TEAMS, run

    for language in ("zh", "en"):
        page = next((ROOT / "docs" / language / "part5").glob("ch18_*.md"))
        lines = page.read_text(encoding="utf-8").split('id="tab-18-5"', 1)[1].splitlines()
        rows = [line for line in lines if re.match(r"^\| T\d\d \|", line)]
        for task, line in zip(TASKS, rows, strict=True):
            cells = [v.strip() for v in line.strip("|").replace("／", "/").split("|")]
            assert cells[0] == task["id"]
            assert re.findall(r"P\d\d", cells[1]) == task["policies"]
            assert cells[2] == task["expected"]
            for team, cell in zip(TEAMS, cells[3:], strict=True):
                record = run(task, team)
                assert cell == f"{record['work']}/{record['ticks']}"
