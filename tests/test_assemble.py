"""Deterministic source-first assembly and cold-rebuild parity tests for Pasch."""

from __future__ import annotations

import hashlib
import itertools
import json
import re
from pathlib import Path

from PIL import Image

from geometor.pasch.assemble import (
    BOOK_DOCSRC,
    EDITION_SLUG,
    KNOWN_BLOCKED_FOLIOS,
    KNOWN_PARTIAL_FOLIOS,
    _slice_folio_lines,
    _split_folio_body_and_footnotes,
    assemble_edition,
    audit_vorlesungen_structure,
    compile_unit_de_body,
)

REPO_ROOT = Path(__file__).resolve().parents[1]
ED_DIR = REPO_ROOT / "resources" / EDITION_SLUG
BOOK_DIR = REPO_ROOT / "docsrc" / BOOK_DOCSRC


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _border_luma_median(png_path: Path) -> float:
    with Image.open(png_path) as im:
        gray = im.convert("L")
        w, h = gray.size
        bw = max(1, min(16, w // 12))
        bh = max(1, min(16, h // 12))
        strips = (
            gray.crop((0, 0, w, bh)),
            gray.crop((0, h - bh, w, h)),
            gray.crop((0, 0, bw, h)),
            gray.crop((w - bw, 0, w, h)),
        )
        hist = [0] * 256
        for strip in strips:
            sh = strip.histogram()
            for idx in range(256):
                hist[idx] += sh[idx]
        target = max(1, sum(hist) // 2)
        acc = 0
        for level, count in enumerate(hist):
            acc += count
            if acc >= target:
                return float(level)
        return 255.0


def _load_smap() -> dict:
    return json.loads((ED_DIR / "structure_map.json").read_text(encoding="utf-8"))


def test_structure_map_covers_all_217_scans_and_known_blocked_folios() -> None:
    """Verify all 217 archival scans, 97 crops, and exact 22 blocked + 1 partial folio records."""
    smap = _load_smap()
    folios_dir = ED_DIR / "folios"
    assert smap["edition"] == EDITION_SLUG
    assert smap["total_scans"] == 217

    units = smap["units"]
    assert len(units) == 26
    assert [u["slug"] for u in units] == [
        "vorwort",
        "einleitung",
        *(f"sec_{i:02d}" for i in range(1, 24)),
        "inhalt",
    ]

    disk_scans = sorted(
        p.stem
        for p in folios_dir.glob("[0-9][0-9][0-9][0-9].png")
        if re.fullmatch(r"\d{4}", p.stem)
    )
    assert len(disk_scans) == 217
    assert set(smap["folios"].keys()) == set(disk_scans)

    for fid in disk_scans:
        assert (folios_dir / f"{fid}.notes.rst").is_file(), f"Missing {fid}.notes.rst"
        assert (folios_dir / f"{fid}.json").is_file(), f"Missing {fid}.json"
        if fid in KNOWN_BLOCKED_FOLIOS:
            assert smap["folios"][fid]["status"] == "blocked"
            jdata = json.loads((folios_dir / f"{fid}.json").read_text(encoding="utf-8"))
            assert jdata.get("transcription_blocked") is True
            assert not (folios_dir / f"{fid}.rst").is_file()
        else:
            assert (folios_dir / f"{fid}.rst").is_file(), f"Missing {fid}.rst"

    audit = audit_vorlesungen_structure(ED_DIR, smap=smap)
    assert audit["ok"] is True
    assert audit["total_scans"] == 217
    assert audit["content_folios"] == 205
    assert audit["non_content_folios"] == 12
    assert audit["transcribed_folios"] == 182
    assert audit["blocked_folios"] == list(KNOWN_BLOCKED_FOLIOS)
    assert audit["partial_folios"] == list(KNOWN_PARTIAL_FOLIOS)
    assert audit["total_graphics"] == 97
    assert audit["missing_crops"] == []
    assert audit["missing_rst"] == []
    assert audit["missing_notes"] == []
    assert audit["missing_graphic_json"] == []


def test_mid_page_section_splits_are_lossless() -> None:
    """Verify transcribed shared boundary folios split cleanly without loss or duplication."""
    smap = _load_smap()
    units = smap["units"]
    folios_dir = ED_DIR / "folios"
    checked: set[str] = set()

    for prev_u, next_u in itertools.pairwise(units):
        if prev_u["folios"][-1] != next_u["folios"][0]:
            continue
        shared_fid = next_u["folios"][0]
        if shared_fid in KNOWN_BLOCKED_FOLIOS or shared_fid in KNOWN_PARTIAL_FOLIOS:
            continue
        checked.add(shared_fid)
        body_lines, _ = _split_folio_body_and_footnotes(
            (folios_dir / f"{shared_fid}.rst").read_text(encoding="utf-8")
        )
        head = _slice_folio_lines(body_lines, end_marker=prev_u["end_marker"])
        tail = _slice_folio_lines(body_lines, start_marker=next_u["start_marker"])
        raw_non_empty = [
            ln for ln in body_lines if ln.strip() and not re.fullmatch(r"-{4,}", ln.strip())
        ]
        rejoined = [
            ln for ln in (*head, *tail) if ln.strip() and not re.fullmatch(r"-{4,}", ln.strip())
        ]
        assert rejoined == raw_non_empty, f"Lossy or duplicate split on folio {shared_fid}"

    for key_fid in ("0014", "0036", "0056", "0065", "0082", "0093", "0128", "0174", "0186", "0197"):
        assert key_fid in checked


def test_de_tracks_healing_footnotes_and_dark_plates() -> None:
    """Verify balanced footnotes, healed cross-folio words, and all 97 dark-inverted plates."""
    smap = _load_smap()
    folios_dir = ED_DIR / "folios"
    by_slug = {u["slug"]: u for u in smap["units"]}

    # Cross-folio & cross-picture hyphen healing spot-checks
    sec01_de, _, _ = compile_unit_de_body(by_slug["sec_01"], folios_dir, smap["folios"])
    assert "es wird gezeigt" in sec01_de
    sec05_de, _, _ = compile_unit_de_body(by_slug["sec_05"], folios_dir, smap["folios"])
    assert "auf verschiedenen, so begegnen" in sec05_de
    sec20_de, _, sec20_hdr_fns = compile_unit_de_body(by_slug["sec_20"], folios_dir, smap["folios"])
    assert "schneiden sich daher" in sec20_de
    assert sec20_hdr_fns == ["#f0165_1"]
    sec22_de, _, sec22_hdr_fns = compile_unit_de_body(by_slug["sec_22"], folios_dir, smap["folios"])
    assert sec22_hdr_fns == ["#f0186_1"]
    assert "Coordinaten" in sec22_de
    sec23_de, _, _ = compile_unit_de_body(by_slug["sec_23"], folios_dir, smap["folios"])
    assert "Jede Coordinatenbestimmung" in sec23_de
    assert "Berichtigungen." in sec23_de

    # Check all 26 units' de.rst and index.rst for balanced footnotes and purity
    for unit in smap["units"]:
        slug = unit["slug"]
        for fname in ("index.rst", "de.rst", "summary.rst", "notes.rst"):
            fpath = BOOK_DIR / slug / fname
            assert fpath.is_file(), f"Missing {slug}/{fname}"
            txt = fpath.read_text(encoding="utf-8")
            assert ".. folio::" not in txt, f"Forbidden inline .. folio:: in {slug}/{fname}"
            assert ".. py_file::" not in txt, f"Forbidden .. py_file:: in {slug}/{fname}"
            assert ".. figure::" not in txt, f"Unconverted .. figure:: in {slug}/{fname}"
            refs = set(re.findall(r"\[(#[^\]]+)\]_", txt))
            defs = set(re.findall(r"^\.\.\s+\[(#[^\]]+)\]", txt, re.MULTILINE))
            assert refs == defs, f"Unbalanced footnotes in {slug}/{fname}: refs={refs} defs={defs}"

    # Verify all 97 archival plates are inverted in docsrc/ while raw crops stay un-inverted
    doc_plates = sorted(BOOK_DIR.rglob("*.g*.png"))
    assert len(doc_plates) == 97
    for dst_png in doc_plates:
        src_png = folios_dir / dst_png.name
        assert src_png.is_file(), f"Missing raw crop for {dst_png}"
        assert _border_luma_median(dst_png) < 30.0, f"Expected dark ground in {dst_png}"
        assert _border_luma_median(src_png) > 120.0, f"Raw crop should stay un-inverted: {src_png}"


def test_assemble_edition_dry_run_zero_diffs() -> None:
    """Verify assemble_edition dry-run parity (write=False and check=True) reports zero diffs."""
    res_wf = assemble_edition(REPO_ROOT, write=False)
    assert res_wf["ok"] is True
    assert res_wf["audit_ok"] is True
    assert res_wf["diffs"] == []
    assert res_wf["units_count"] == 26
    assert res_wf["plates_total"] == 97
    assert res_wf["blocked_folios"] == list(KNOWN_BLOCKED_FOLIOS)
    assert res_wf["partial_folios"] == list(KNOWN_PARTIAL_FOLIOS)

    res_chk = assemble_edition(REPO_ROOT, check=True)
    assert res_chk["ok"] is True
    assert res_chk["audit_ok"] is True
    assert res_chk["diffs"] == []


def test_cold_rebuild_byte_for_byte_parity(tmp_path: Path) -> None:
    """Cold-rebuilding docsrc/vorlesungen_1882/ in tmp_path matches committed files identically."""
    tmp_repo = tmp_path / "pasch"
    (tmp_repo / "resources").mkdir(parents=True)
    (tmp_repo / "resources" / EDITION_SLUG).symlink_to(ED_DIR, target_is_directory=True)
    (tmp_repo / "docsrc").mkdir()

    res = assemble_edition(tmp_repo, write=True)
    assert res["ok"] is True
    assert res["audit_ok"] is True
    assert res["diffs"] == []
    assert res["units_count"] == 26
    assert res["plates_total"] == 97
    assert res["collections_count"] == 1

    rebuilt_root = tmp_repo / "docsrc" / BOOK_DOCSRC
    rebuilt_files = sorted(
        p.relative_to(rebuilt_root).as_posix() for p in rebuilt_root.rglob("*") if p.is_file()
    )
    committed_files = sorted(
        p.relative_to(BOOK_DIR).as_posix() for p in BOOK_DIR.rglob("*") if p.is_file()
    )
    assert rebuilt_files == committed_files

    mismatches = [
        rel
        for rel in rebuilt_files
        if _sha256_file(rebuilt_root / rel) != _sha256_file(BOOK_DIR / rel)
    ]
    assert mismatches == [], f"Byte-level mismatches on cold rebuild: {mismatches[:10]}"

    chk = assemble_edition(tmp_repo, check=True)
    assert chk["ok"] is True
    assert chk["diffs"] == []


def test_provenance_colophon_legacy_anchors_and_ci_hygiene() -> None:
    """Verify provenance colophons, zero _stats.rst.inc, retired stubs, anchors, and clean init."""
    # Zero _stats.rst.inc anywhere under docsrc/sources/
    stats_files = list((REPO_ROOT / "docsrc" / "sources").rglob("_stats.rst.inc"))
    assert stats_files == [], f"Unexpected _stats.rst.inc files found: {stats_files}"

    # Legacy stub directories retired
    assert not (BOOK_DIR / "sec_01_betweenness").exists()
    assert not (BOOK_DIR / "sec_02_planar_separation").exists()

    # Preserved legacy anchors on sec_01 and sec_02
    track_files = (
        ("en", "index.rst"),
        ("de", "de.rst"),
        ("summary", "summary.rst"),
        ("notes", "notes.rst"),
    )
    for track, fname in track_files:
        s1_txt = (BOOK_DIR / "sec_01" / fname).read_text(encoding="utf-8")
        s2_txt = (BOOK_DIR / "sec_02" / fname).read_text(encoding="utf-8")
        assert f".. _pasch-sec-1-{track}:" in s1_txt
        assert f".. _pasch-unit-1-{track}:" in s1_txt
        assert f".. _pasch-sec-2-{track}:" in s2_txt
        assert f".. _pasch-unit-2-{track}:" in s2_txt

    # Compact provenance colophon on all 26 unit notes.rst
    notes_files = sorted(BOOK_DIR.glob("*/notes.rst"))
    assert len(notes_files) == 26
    for nf in notes_files:
        txt = nf.read_text(encoding="utf-8")
        assert ".. container:: provenance-colophon" in txt, f"Missing colophon in {nf}"
        assert "**Archival Provenance:**" in txt, f"Missing provenance line in {nf}"
        assert "resources/vorlesungen_1882/folios" in txt, f"Missing folios link in {nf}"

    # CRITICAL CI RULE: __init__.py must NOT import assemble or photon_platform
    init_path = REPO_ROOT / "src" / "geometor" / "pasch" / "__init__.py"
    init_txt = init_path.read_text(encoding="utf-8")
    assert "assemble" not in init_txt
    assert "photon_platform" not in init_txt
