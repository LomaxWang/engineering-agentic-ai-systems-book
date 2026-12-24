from pathlib import Path
import re
import tomllib

import yaml

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

EXPECTED_PARTS = {
    1: (1, 4), 2: (5, 8), 3: (9, 13), 4: (14, 17), 5: (18, 21),
    6: (22, 25), 7: (26, 30), 8: (31, 35), 9: (36, 39),
}


def chapter_files(locale: str):
    return sorted((DOCS / locale).glob("part*/ch*.md"))


def test_bilingual_chapter_set_is_complete_and_aligned():
    zh = chapter_files("zh")
    en = chapter_files("en")
    assert len(zh) == len(en) == 39
    assert {p.relative_to(DOCS / "zh") for p in zh} == {
        p.relative_to(DOCS / "en") for p in en
    }
    numbers = [int(re.search(r"ch(\d{2})_", p.name).group(1)) for p in zh]
    assert numbers == list(range(1, 40))


def test_part_boundaries_and_chapter_content():
    for part, (start, end) in EXPECTED_PARTS.items():
        files = sorted((DOCS / "zh" / f"part{part}").glob("ch*.md"))
        nums = [int(re.search(r"ch(\d{2})_", p.name).group(1)) for p in files]
        assert nums == list(range(start, end + 1))
        for path in files:
            text = path.read_text(encoding="utf-8")
            assert "Writing scaffold" not in text  # Chinese source has Chinese marker
            assert len(text.strip()) > 500


def test_front_matter_appendices_and_public_assets_exist():
    required = {
        "index.md", "preface.md", "publication_metadata.md", "abbreviations.md",
        "authors.md", "figures_tables.md", "asset_contract.md", "acknowledgements.md",
        "afterword.md",
        "appendix_a_terms.md", "appendix_b_metrics.md", "appendix_c_schemas.md",
        "appendix_d_deployment.md", "appendix_e_config.md", "appendix_f_security.md",
        "appendix_g_failures.md", "appendix_h_reading.md",
    }
    for locale in ("zh", "en"):
        actual = {p.name for p in (DOCS / locale).glob("*.md")}
        assert required <= actual


def test_mkdocs_config_and_python_project_metadata_are_valid():
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    assert config["theme"]["name"] == "material"
    assert "javascripts/extra.js" in config["extra_javascript"]
    assert config["plugins"][-1]["i18n"]["languages"][0]["locale"] == "zh"
    project = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))
    assert project["project"]["name"] == "engineering-agentic-ai-systems-book"
    assert project["project"]["requires-python"] == ">=3.11"


def test_public_overview_and_front_matter():
    zh = (DOCS / "zh" / "index.md").read_text(encoding="utf-8")
    en = (DOCS / "en" / "index.md").read_text(encoding="utf-8")
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    english_site_name = config["plugins"][2]["i18n"]["languages"][1]["site_name"]

    assert "Handbook of Engineering Agentic AI Systems: From LLMs to Production-Grade Agents" in en
    assert "Handbook of Engineering Agentic AI Systems: From LLMs to Production-Grade Agents" == english_site_name
    assert "智能体人工智能系统工程手册：从大语言模型到生产级智能体" in zh
    assert config["site_name"] == "智能体人工智能系统工程手册：从大语言模型到生产级智能体"
    for locale, page in (("zh", zh), ("en", en)):
        root = DOCS / locale
        assert "提案" not in page and "proposal" not in page.lower()
        for chapter in chapter_files(locale):
            assert page.count(f"]({chapter.relative_to(root).as_posix()})") == 1
        for part in EXPECTED_PARTS:
            assert f"](part{part}/index.md)" in page
        assert "](preface.md)" in page
        assert not (root / "reader_guide.md").exists()
        assert 'id="fig-fm-1"' in (root / "preface.md").read_text(encoding="utf-8")
        for name in ("publication_metadata.md", "acknowledgements.md"):
            assert name not in page
            assert f"**/{name}" in config["exclude_docs"]
        authors = (root / "authors.md").read_text(encoding="utf-8")
        names = re.findall(r"^\*\*(.+?)\*\*$", authors, re.M)
        assert len(names) == len(set(names)) == 28
        metadata = (root / "publication_metadata.md").read_text(encoding="utf-8")
        if locale == "en":
            assert config["site_author"].split(", ") == names
            assert ", ".join(names) in metadata
        else:
            assert "、".join(
                f"{zh_name}（{en_name}）"
                for zh_name, en_name in zip(names, config["site_author"].split(", "), strict=True)
            ) in metadata


def test_public_repository_links_use_the_renamed_slug():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    config = yaml.safe_load((ROOT / "mkdocs.yml").read_text(encoding="utf-8"))
    public_text = readme + (ROOT / "mkdocs.yml").read_text(encoding="utf-8")

    assert "https://github.com/datascale-ai/engineering-agentic-ai-systems-book" in public_text
    assert "https://datascale-ai.github.io/engineering-agentic-ai-systems-book/" in public_text
    assert "Agentic_AI_Systems_book" not in public_text
    assert config["site_url"] == "https://datascale-ai.github.io/engineering-agentic-ai-systems-book/"


def test_sidebar_scroll_restore_script_targets_only_primary_navigation():
    script = (DOCS / "javascripts" / "extra.js").read_text(encoding="utf-8")
    assert ".md-sidebar--primary .md-sidebar__scrollwrap" in script
    assert "sessionStorage" in script
    assert "document$.subscribe" in script
    assert "scrollTop" in script
    assert "sidebar.scrollTo =" in script


def test_private_materials_are_ignored():
    ignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
    for pattern in ("private_materials/", "editorial/", "*.pdf", "学生任务单/"):
        assert pattern in ignore


def test_reader_facing_chapter_references():
    """Leave file names, code examples and case identifiers such as Ch13-011 intact."""
    from xml.etree import ElementTree

    short = re.compile(
        r"(?<![a-z0-9_./])(?:chs?\.?[ \t]*\d{1,2}(?![a-z0-9_/-])|chapters? 0\d|第 *0\d *章)",
        re.IGNORECASE,
    )
    nonprose = re.compile(
        r"^ *(```|~~~).*?^ *\1 *$|`[^`\n]+`|\]\([^\n)]*\)|<[^>\n]*>|https?://\S+",
        re.MULTILINE | re.DOTALL,
    )
    for locale in ("zh", "en"):
        for path in (DOCS / locale).rglob("*.md"):
            prose = nonprose.sub(" ", path.read_text(encoding="utf-8"))
            assert "## Writing placeholder" not in prose, path
            assert "scaffold page awaiting final material" not in prose, path
            assert not short.search(prose), path
    for path in (DOCS / "images").rglob("*.svg"):
        for node in ElementTree.parse(path).iter():
            if node.tag.split("}")[-1] in {"text", "title", "desc"}:
                assert not short.search("".join(node.itertext())), path


def test_chapter_anchors_and_section_numbers_match_across_languages():
    patterns = (
        r'^#{2,4} +(\d+(?:\.\d+)+)\b',
        r'id="((?:fig|tab|ref)-[^"]+)"',
    )
    for zh in chapter_files("zh"):
        en = DOCS / "en" / zh.relative_to(DOCS / "zh")
        for pattern in patterns:
            assert re.findall(pattern, zh.read_text(encoding="utf-8"), re.M) == re.findall(
                pattern, en.read_text(encoding="utf-8"), re.M
            ), zh
