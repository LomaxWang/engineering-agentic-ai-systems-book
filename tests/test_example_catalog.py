"""Keep the public companion-resource catalog complete and the example tree navigable."""
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]
BASE = "https://github.com/datascale-ai/engineering-agentic-ai-systems-book/"


def test_chapter_resource_tables_cover_all_chapters_and_resolve():
    for language in ("zh", "en"):
        page = ROOT / "docs" / language / "asset_contract.md"
        text = page.read_text(encoding="utf-8")
        rows = re.findall(r"\|\s*(第)?(?:Chapters? )?(\d+)(?:—|–|-)(\d+)(?:章)?\s*\|([^\n]+)", text)
        rows += re.findall(r"\|\s*(第)?(?:Chapters? )?(\d+)(?:章)?\s*\|([^\n]+)", text)
        chapters = set()
        for row in rows:
            if len(row) == 4:
                start, end, cells = int(row[1]), int(row[2]), row[3]
                chapters.update(range(start, end + 1))
            else:
                number, cells = int(row[1]), row[2]
                chapters.add(number)
            targets = re.findall(r"\]\((https://github\.com/datascale-ai/engineering-agentic-ai-systems-book/(?:tree|blob)/main/[^)]+)\)", cells)
            assert targets, f"{page}: no resource target in row {row}"
            for target in targets:
                relative = target.removeprefix(BASE).removeprefix("tree/main/").removeprefix("blob/main/")
                assert (ROOT / relative).exists(), f"{page}: broken resource {target}"
        assert chapters == set(range(1, 40)), f"{page}: chapter coverage is {sorted(chapters)}"
        for target in re.findall(r"\]\((https://github\.com/datascale-ai/engineering-agentic-ai-systems-book/(?:tree|blob)/main/[^)]+)\)", text):
            relative = target.removeprefix(BASE).removeprefix("tree/main/").removeprefix("blob/main/")
            assert (ROOT / relative).exists(), f"{page}: broken resource {target}"


def test_example_tree_has_no_student_b_teaching_artifacts_or_stale_readme_paths():
    examples = ROOT / "examples"
    assert not (examples / "student_b").exists()
    assert not (examples / "student_b" / "instructor_notes.md").exists()
    assert not (ROOT / "examples" / "figures").exists()
    for path in [*examples.rglob("*.md"), ROOT / "tests" / "test_model_examples.py",
                 ROOT / "tests" / "test_model_studies.py"]:
        text = path.read_text(encoding="utf-8")
        assert "examples/student_b/" not in text
        assert "examples/figures/" not in text
        assert "instructor_notes.md" not in text
