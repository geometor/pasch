"""Publication-grade primary-source title parity and RST heading hygiene tests for Pasch."""

from __future__ import annotations

import json
import re
from pathlib import Path

from geometor.pasch.assemble import BOOK_DOCSRC, EDITION_SLUG

REPO_ROOT = Path(__file__).resolve().parents[1]
ED_DIR = REPO_ROOT / "resources" / EDITION_SLUG
BOOK_DIR = REPO_ROOT / "docsrc" / BOOK_DOCSRC

_RST_ADORNMENTS = set("=-~^\"#*+`:.'_")
_FORBIDDEN_H1_PATTERNS = (
    re.compile(r":math:", re.I),
    re.compile(r"\(pp?\.\s*[IVXLCDM0-9–\-]+\)", re.I),
    re.compile(r"\(\*[^*]+\*\)", re.I),
    re.compile(r"\((?:Deutsch|German|1882)\b", re.I),
    re.compile(r"—\s*(?:German|Deutsch)\b", re.I),
)


def _is_adornment(line: str, min_len: int = 3) -> bool:
    return len(line) >= min_len and len(set(line)) == 1 and line[0] in _RST_ADORNMENTS


def _extract_h1(path: Path) -> str:
    lines = path.read_text(encoding="utf-8").splitlines()
    for i in range(len(lines) - 1):
        cur = lines[i].strip()
        nxt = lines[i + 1].strip()
        if cur and not _is_adornment(cur) and _is_adornment(nxt) and len(nxt) >= len(cur):
            return cur
        if _is_adornment(cur) and i + 2 < len(lines):
            mid = lines[i + 1].strip()
            bot = lines[i + 2].strip()
            if mid and bot == cur:
                return mid
    raise AssertionError(f"Missing H1 heading in {path}")


def _extract_meta(text: str, key: str) -> str:
    m = re.search(rf"^:{re.escape(key)}:\s*(.+)$", text, re.MULTILINE)
    return m.group(1).strip() if m else ""


def _assert_all_heading_underlines_valid(path: Path) -> None:
    lines = path.read_text(encoding="utf-8").splitlines()
    i = 0
    while i < len(lines):
        cur = lines[i].strip()
        if (
            i + 2 < len(lines)
            and _is_adornment(cur)
            and lines[i + 1].strip()
            and lines[i + 2].strip() == cur
        ):
            title = lines[i + 1].strip()
            assert len(cur) >= len(title), f"Short overline/underline in {path}:{i + 2}: {title!r}"
            i += 3
            continue
        if (
            i + 1 < len(lines)
            and cur
            and not lines[i].startswith((" ", "\t", "..", ":"))
            and _is_adornment(lines[i + 1].strip())
        ):
            nxt = lines[i + 1].strip()
            # Skip horizontal transition rules `----` following a paragraph
            if not (set(nxt) == {"-"} and len(nxt) == 4 and len(cur) > 4):
                assert len(nxt) >= len(cur), f"Short underline in {path}:{i + 1}: {cur!r}"
            i += 2
            continue
        i += 1


def test_all_book_rst_underlines_and_h1_purity() -> None:
    """Verify every RST file in docsrc/vorlesungen_1882/ has valid underlines and pure H1s."""
    rst_files = sorted(BOOK_DIR.rglob("*.rst"))
    assert len(rst_files) == 107  # index + title-de + summary + 26 * 4

    for rst_path in rst_files:
        _assert_all_heading_underlines_valid(rst_path)
        text = rst_path.read_text(encoding="utf-8")
        h1 = _extract_h1(rst_path)
        title_meta = _extract_meta(text, "title")
        rel = rst_path.relative_to(REPO_ROOT).as_posix()
        for pat in _FORBIDDEN_H1_PATTERNS:
            assert not pat.search(h1), f"Forbidden pattern {pat.pattern!r} in H1 of {rel}: {h1!r}"
            if title_meta:
                assert not pat.search(title_meta), (
                    f"Forbidden pattern {pat.pattern!r} in :title: of {rel}: {title_meta!r}"
                )


def test_primary_source_1882_german_and_english_title_parity() -> None:
    """Verify authentic 1882 German titles on de.rst/title-de.rst and English parity."""
    smap = json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))

    # Book root & authentic 1882 title-de.rst
    assert _extract_h1(BOOK_DIR / "index.rst") == "Lectures on Modern Geometry"
    assert _extract_h1(BOOK_DIR / "summary.rst") == "Summary: Lectures on Modern Geometry"
    title_de_txt = (BOOK_DIR / "title-de.rst").read_text(encoding="utf-8")
    assert _extract_h1(BOOK_DIR / "title-de.rst") == "Vorlesungen über neuere Geometrie"
    assert _extract_meta(title_de_txt, "breadcrumb_title") == "Titelblatt"
    assert _extract_meta(title_de_txt, "language") == "de"

    # All 26 canonical units match exact 1882 Inhaltsverzeichniss titles & English parity
    for unit in smap["units"]:
        slug = unit["slug"]
        en_path = BOOK_DIR / slug / "index.rst"
        de_path = BOOK_DIR / slug / "de.rst"
        sum_path = BOOK_DIR / slug / "summary.rst"
        not_path = BOOK_DIR / slug / "notes.rst"

        en_txt = en_path.read_text(encoding="utf-8")
        de_txt = de_path.read_text(encoding="utf-8")

        assert _extract_h1(en_path) == unit["title_en"]
        assert _extract_meta(en_txt, "title") == unit["title_en"]
        assert _extract_meta(en_txt, "nav_title") == unit["breadcrumb_en"]
        assert _extract_meta(en_txt, "breadcrumb_title") == unit["breadcrumb_en"]

        assert _extract_h1(de_path) == unit["title_de"]
        assert _extract_meta(de_txt, "title") == unit["title_de"]
        assert _extract_meta(de_txt, "nav_title") == unit["breadcrumb_de"]
        assert _extract_meta(de_txt, "breadcrumb_title") == unit["breadcrumb_de"]
        assert _extract_meta(de_txt, "language") == "de"

        assert _extract_h1(sum_path) == f"Summary: {unit['title_en']}"
        assert _extract_h1(not_path) == f"Critical Notes: {unit['title_en']}"

        # Zero English leaks on German track H1
        assert _extract_h1(de_path) != _extract_h1(en_path)
