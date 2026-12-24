"""Keep chapter headings and keyword lists visible in both editions."""
import re
from pathlib import Path

DOCS = Path(__file__).resolve().parents[1] / "docs"


def test_bilingual_chapter_openings():
    chapters = sorted((DOCS / "zh").glob("part*/ch*.md"))
    assert len(chapters) == 39
    for n, chapter in enumerate(chapters, 1):
        counts = []
        for lang, title, abstract, keywords, separator in (
            ("zh", f"第{n}章 ", "摘要", "关键词", "；"),
            ("en", f"Chapter {n}: ", "Abstract", "Keywords", " · "),
        ):
            path = DOCS / lang / chapter.parent.name / chapter.name
            text = path.read_text(encoding="utf-8")
            opening, marker, _ = text.partition(f"\n## {n}.1 ")
            assert marker and opening.startswith("# " + title), path
            head, body = opening.split(f"\n## {abstract}\n\n")
            assert not re.search(r"^\*\*[A-Za-z](?!uthor:)", head, re.M), path
            assert len(re.findall(r"^# ", head, re.M)) == 1, path
            summary, terms = body.split(f"\n## {keywords}\n\n")
            assert summary.strip(), path
            line = terms.splitlines()[0]
            items = line.split(separator)
            assert len(items) > 1 and all(x.strip() == x and x for x in items), path
            assert not re.search(r"[,;、（）]|[.。]$", line), path
            counts.append(len(items))
        assert counts[0] == counts[1], chapter
