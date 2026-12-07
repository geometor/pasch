"""Deterministic source-first Book Codex assembler for Pasch's *Vorlesungen* (1882).

Assembles 100% of ``docsrc/vorlesungen_1882/`` directly from ``resources/vorlesungen_1882/``
on every ``publish assemble`` invocation:

- Book Root ``.. collection::`` container page (``index.rst``) from
  ``structure_map.json["collections"]`` via ``sync_collection_containers``
- Authentic 1882 German title page (``title-de.rst``) derived from ``apparatus/title-de.rst``
  with dark-inverted B. G. Teubner monogram (``0007.g1.png``) and synchronized 26-unit
  German *Inhaltsverzeichniss*
- Book-root analytical summary (``summary.rst``) compiled from ``summaries/index.rst``
- All 26 canonical treatise units (``vorwort``, ``einleitung``, ``sec_01``–``sec_23``, ``inhalt``)
  across 4 synchronized tracks:

  - ``index.rst`` (faithful direct-voice English translation from ``en/<slug>.rst``)
  - ``de.rst`` (de-paginated diplomatic 1882 German compiled directly from
    ``folios/<NNNN>.rst`` across 217 archival scans, with lossless mid-page
    ``start_marker`` / ``end_marker`` splitting, cross-folio hyphenation & prose healing,
    footnote routing, dark-inverted ``.. picture::`` archival plates via
    ``invert_archival_plate``, and transparent archival witness ``.. note::`` blocks for
    the 22 blocked folios and partial folio ``0074``)
  - ``summary.rst`` (analytical summary from ``summaries/<slug>.rst``)
  - ``notes.rst`` (philological commentary from ``notes/<slug>.rst`` plus deterministic
    ``.. container:: provenance-colophon`` via ``render_provenance_colophon``)

Usage::

    python -m geometor.pasch.assemble --check
    python -m geometor.pasch.assemble
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import tempfile
from dataclasses import replace
from pathlib import Path
from typing import Any

try:
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        render_provenance_colophon,
        sync_collection_containers,
    )
except ModuleNotFoundError:  # Fallback to sibling photon-platform/publish checkout
    _publish_src = Path(__file__).resolve().parents[5] / "photon-platform" / "publish" / "src"
    if _publish_src.is_dir() and str(_publish_src) not in sys.path:
        sys.path.insert(0, str(_publish_src))
    from photon_platform.publish.folio_assemble import (
        FolioRecord,
        assemble_unit_folios,
        audit_edition_structure,
        invert_archival_plate,
        parse_folio_rst,
        render_provenance_colophon,
        sync_collection_containers,
    )

EDITION_SLUG = "vorlesungen_1882"
BOOK_DOCSRC = "vorlesungen_1882"
GH_ORG = "geometor"
GH_REPO = "pasch"
IA_BASE_URL = "https://archive.org/details/vorlesungenubern028832mbp"
GDZ_BASE_URL = "https://gdz.sub.uni-goettingen.de/id/PPN577825054"
GH_FOLIOS_BLOB = f"https://github.com/{GH_ORG}/{GH_REPO}/blob/main/resources/{EDITION_SLUG}/folios"
UNIT_TRACKS = "English: index | German: de | Summary: summary | Notes: notes"
ROOT_TRACKS = "English: index | German: title-de | Summary: summary"

KNOWN_BLOCKED_FOLIOS: tuple[str, ...] = (
    "0024",
    "0025",
    "0027",
    "0029",
    "0030",
    "0031",
    "0075",
    "0078",
    "0080",
    "0081",
    "0084",
    "0086",
    "0118",
    "0139",
    "0140",
    "0145",
    "0146",
    "0148",
    "0149",
    "0154",
    "0155",
    "0183",
)
KNOWN_PARTIAL_FOLIOS: tuple[str, ...] = ("0074",)

_LEGACY_UNIT_ALIASES: dict[str, tuple[str, ...]] = {
    "sec_01": ("pasch-sec-1", "pasch-unit-1"),
    "sec_02": ("pasch-sec-2", "pasch-unit-2"),
}

_SOURCE_META_LINE_RE = re.compile(r"^:([a-zA-Z0-9_-]+):(?!`)\s*(.*)$")
_FOLIO_META_LINE_RE = re.compile(
    r"^:(?:folio|page|section|language|book|title|unit|kind|status|signature):(?:\s|$)"
)
_DIRECTIVE_START_RE = re.compile(r"^\.\.\s+[a-zA-Z0-9_-]+::")
_INLINE_FOLIO_DIRECTIVE_RE = re.compile(r"^\.\.\s+folio::\b")
_ANCHOR_LINE_RE = re.compile(r"^\.\.\s+_([^:]+):\s*$")
_HEADING_UNDERLINE_RE = re.compile(r"^[=\-~^\"+#*`]{3,}$")
_FOOTNOTE_START_RE = re.compile(r"^\.\.\s+\[(#[^\]]+)\]\s+")
_FOOTNOTE_REF_RE = re.compile(r"\[(#[^\]]+)\]_")
_TRANSITION_RE = re.compile(r"^-{4,}$")
_FIGURE_HEADER_RE = re.compile(r"^\.\.\s+figure::\s*(\S+)\s*$")
_PICTURE_REF_RE = re.compile(r"^\.\.\s+picture::\s*(\d{4}\.g\d+\.png)\s*$", re.MULTILINE)

__all__ = [
    "BOOK_DOCSRC",
    "EDITION_SLUG",
    "KNOWN_BLOCKED_FOLIOS",
    "KNOWN_PARTIAL_FOLIOS",
    "ROOT_TRACKS",
    "UNIT_TRACKS",
    "assemble_edition",
    "audit_vorlesungen_structure",
    "compile_unit_de_body",
    "default_repo_root",
    "main",
]


def default_repo_root() -> Path:
    """Return the root directory of the ``geometor/pasch`` repository."""
    return Path(__file__).resolve().parents[3]


def _write_if_changed(path: Path, content: str, *, write: bool) -> bool:
    existing = path.read_text(encoding="utf-8") if path.is_file() else None
    changed = existing != content
    if write and changed:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    return changed


def _invert_plate_if_changed(src_png: Path, dst_png: Path, *, write: bool) -> bool:
    """Deterministically invert an archival plate PNG and write only when bytes differ."""
    if not src_png.is_file():
        return False
    with tempfile.TemporaryDirectory(prefix="pasch_plate_") as td:
        tmp_out = Path(td) / dst_png.name
        invert_archival_plate(src_png, tmp_out)
        new_bytes = tmp_out.read_bytes()
    if dst_png.is_file() and dst_png.read_bytes() == new_bytes:
        return False
    if write:
        dst_png.parent.mkdir(parents=True, exist_ok=True)
        dst_png.write_bytes(new_bytes)
    return True


def _split_source_meta_and_body(text: str) -> tuple[dict[str, str], str]:
    """Split leading RST field-list metadata (ignoring inline roles like ``:math:``) from body."""
    lines = text.splitlines()
    meta: dict[str, str] = {}
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            if meta:
                break
            continue
        m = _SOURCE_META_LINE_RE.match(s)
        if m:
            meta[m.group(1).strip()] = m.group(2).strip()
            i += 1
            continue
        break
    while i < len(lines) and not lines[i].strip():
        i += 1
    return meta, "\n".join(lines[i:]).strip()


def _extract_leading_anchors(body: str) -> tuple[list[str], str]:
    """Extract leading ``.. _anchor:`` lines from ``body`` and return ``(anchors, rest)``."""
    lines = body.splitlines()
    anchors: list[str] = []
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        m = _ANCHOR_LINE_RE.match(s)
        if m:
            anchors.append(m.group(1).strip())
            i += 1
            continue
        break
    return anchors, "\n".join(lines[i:]).strip()


def _dedupe_anchors(anchors: list[str]) -> list[str]:
    out: list[str] = []
    seen: set[str] = set()
    for anc in anchors:
        clean = anc.strip().lstrip("_").rstrip(":")
        key = clean.lower()
        if clean and key not in seen:
            seen.add(key)
            out.append(clean)
    return out


def _unit_anchors(slug: str, track: str) -> list[str]:
    """Build canonical and preserved legacy Sphinx anchors for ``(slug, track)``."""
    anchors = [
        f"{EDITION_SLUG}-{slug}-{track}",
        f"pasch-{slug}-{track}",
    ]
    if track == "en":
        anchors.append(f"pasch-{slug}")
    if "_" in slug:
        hyphen_slug = slug.replace("_", "-")
        anchors.append(f"pasch-{hyphen_slug}-{track}")
        if track == "en":
            anchors.append(f"pasch-{hyphen_slug}")
    for legacy_base in _LEGACY_UNIT_ALIASES.get(slug, ()):
        anchors.append(f"{legacy_base}-{track}")
    return _dedupe_anchors(anchors)


def _body_starts_with_h1(body: str) -> bool:
    """Return True if ``body`` opens with a top-level ``===`` RST heading."""
    lines = body.splitlines()
    if len(lines) >= 2 and lines[0].strip() and re.fullmatch(r"={3,}", lines[1].strip()):
        return True
    return bool(
        len(lines) >= 3
        and re.fullmatch(r"={3,}", lines[0].strip())
        and lines[1].strip()
        and re.fullmatch(r"={3,}", lines[2].strip())
    )


def _strip_inline_folio_directives(body: str) -> str:
    """Remove any stray inline ``.. folio::`` directives from editorial source prose."""
    lines = body.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)
    while i < n:
        if _INLINE_FOLIO_DIRECTIVE_RE.match(lines[i].strip()):
            i += 1
            while i < n:
                nxt = lines[i]
                if not nxt.strip():
                    i += 1
                    break
                if nxt.startswith((" ", "\t")):
                    i += 1
                    continue
                break
            continue
        out.append(lines[i])
        i += 1
    return re.sub(r"\n{3,}", "\n\n", "\n".join(out)).strip()


def _format_frontmatter(fields: list[tuple[str, str]]) -> str:
    return "\n".join(f":{k}: {v}" for k, v in fields if v)


def _split_folio_body_and_footnotes(raw_text: str) -> tuple[list[str], list[str]]:
    """Split a folio ``.rst`` cleanly without mistaking inline ``:math:`` roles for frontmatter."""
    lines = raw_text.splitlines()
    i = 0
    while i < len(lines):
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if _FOLIO_META_LINE_RE.match(s):
            i += 1
            continue
        break

    body_lines: list[str] = []
    fn_lines: list[str] = []
    in_footnotes = False
    for ln in lines[i:]:
        if _FOOTNOTE_START_RE.match(ln):
            in_footnotes = True
        if in_footnotes:
            fn_lines.append(ln)
        else:
            body_lines.append(ln)

    fn_str = "\n".join(fn_lines).strip()
    fn_blocks: list[str] = []
    if fn_str:
        matches = list(re.finditer(r"(?m)^\.\.\s+\[#[^\]]+\]\s+", fn_str))
        for pos, match in enumerate(matches):
            start = match.start()
            end = matches[pos + 1].start() if pos + 1 < len(matches) else len(fn_str)
            fn_blocks.append(fn_str[start:end].strip())
    return body_lines, fn_blocks


def _slice_folio_lines(
    lines: list[str],
    *,
    start_marker: str | None = None,
    end_marker: str | None = None,
) -> list[str]:
    """Slice a single folio's body lines between ``start_marker`` and ``end_marker``."""
    out = list(lines)
    if start_marker:
        for idx, ln in enumerate(out):
            if ln.strip().startswith(start_marker):
                out = out[idx:]
                break
    if end_marker:
        for idx, ln in enumerate(out):
            if ln.strip().startswith(end_marker):
                cut = idx
                while cut > 0 and not out[cut - 1].strip():
                    cut -= 1
                if cut > 0 and _TRANSITION_RE.match(out[cut - 1].strip()):
                    cut -= 1
                while cut > 0 and not out[cut - 1].strip():
                    cut -= 1
                out = out[:cut]
                break
    return out


def _split_rst_blocks(lines: list[str]) -> list[str]:
    """Split RST lines into indentation-aware blocks keeping directives atomic."""
    blocks: list[str] = []
    n = len(lines)
    i = 0
    while i < n:
        while i < n and not lines[i].strip():
            i += 1
        if i >= n:
            break
        if _DIRECTIVE_START_RE.match(lines[i]):
            start = i
            i += 1
            while i < n:
                if lines[i].strip() and not lines[i].startswith((" ", "\t")):
                    break
                i += 1
            blocks.append("\n".join(lines[start:i]).rstrip())
        else:
            start = i
            i += 1
            while i < n and lines[i].strip():
                if _DIRECTIVE_START_RE.match(lines[i]):
                    break
                i += 1
            blocks.append("\n".join(lines[start:i]).rstrip())
    return blocks


def _is_heading_block(block: str) -> bool:
    ls = [ln.rstrip() for ln in block.strip().splitlines() if ln.strip()]
    if len(ls) == 2 and _HEADING_UNDERLINE_RE.match(ls[1].strip()):
        return True
    return bool(
        len(ls) == 3
        and _HEADING_UNDERLINE_RE.match(ls[0].strip())
        and _HEADING_UNDERLINE_RE.match(ls[2].strip())
    )


def _demote_h1_block(block: str) -> str:
    """Demote any ``===`` heading inside a folio body to ``---`` beneath the unit H1."""
    lines = block.splitlines()
    if len(lines) == 2 and re.fullmatch(r"={3,}", lines[1].strip()):
        return f"{lines[0]}\n{'-' * max(3, len(lines[0].strip()))}"
    if (
        len(lines) == 3
        and re.fullmatch(r"={3,}", lines[0].strip())
        and re.fullmatch(r"={3,}", lines[2].strip())
    ):
        return f"{lines[1]}\n{'-' * max(3, len(lines[1].strip()))}"
    return block


def _convert_figure_to_picture(block: str) -> str:
    """Convert a folio ``.. figure::`` block into ``.. picture::`` with ``archival-plate``."""
    lines = block.splitlines()
    if not lines:
        return block
    m = _FIGURE_HEADER_RE.match(lines[0].strip())
    if not m:
        return block

    filename = m.group(1).strip()
    alt = ""
    classes: list[str] = []
    caption_lines: list[str] = []
    in_options = True
    for raw_ln in lines[1:]:
        s = raw_ln.strip()
        if not s:
            in_options = False
            continue
        if in_options and s.startswith(":alt:"):
            alt = s.split(":alt:", 1)[1].strip()
        elif in_options and s.startswith(":class:"):
            classes.extend(s.split(":class:", 1)[1].split())
        elif in_options and s.startswith(":caption:"):
            cap_val = s.split(":caption:", 1)[1].strip()
            if cap_val:
                caption_lines.append(cap_val)
        elif in_options and s.startswith(":"):
            continue
        else:
            in_options = False
            caption_lines.append(s)

    if "archival-plate" not in classes:
        classes.append("archival-plate")

    caption = " ".join(caption_lines).strip()
    if not alt:
        alt = caption or f"Archival diagram {filename}"

    out = [
        f".. picture:: {filename}",
        f"   :class: {' '.join(classes)}",
        f"   :alt: {alt}",
    ]
    if caption:
        out.append(f"   :caption: {caption}")
    return "\n".join(out)


def _promote_tilde_subheadings(rst_body: str) -> str:
    """Promote ``~~~`` subheadings to ``---`` when no ``---`` subheading remains in the unit."""
    lines = rst_body.splitlines()
    has_dash = any(
        i > 0 and lines[i - 1].strip() and re.fullmatch(r"-{3,}", ln.strip())
        for i, ln in enumerate(lines)
    )
    if has_dash:
        return rst_body
    out: list[str] = []
    for i, ln in enumerate(lines):
        if i > 0 and lines[i - 1].strip() and re.fullmatch(r"~{3,}", ln.strip()):
            out.append("-" * max(3, len(lines[i - 1].strip())))
        else:
            out.append(ln)
    return "\n".join(out)


def _heal_prose_interrupted_by_pictures(rst_body: str) -> str:
    """Float ``.. picture::`` blocks that interrupt a single paragraph immediately after it.

    In 19th-century typesetting, in-text woodcuts (e.g. Fig. 11, Fig. 65) often sat directly
    between lines of a single sentence or hyphenated word. When ``prev`` ends mid-word (``-``)
    or mid-clause (no terminal ``.?!:;``) and ``next`` continues with lowercase prose, join the
    split paragraph cleanly and emit the ``.. picture::`` immediately afterward.
    """
    blocks = _split_rst_blocks(rst_body.splitlines())
    out: list[str] = []
    i = 0
    n = len(blocks)
    while i < n:
        blk = blocks[i]
        if (
            blk.startswith(".. picture::")
            and out
            and i + 1 < n
            and not out[-1].lstrip().startswith(("..", ":", "-", "*", "|", "+"))
            and not _is_heading_block(out[-1])
            and not blocks[i + 1].lstrip().startswith(("..", ":", "-", "*", "|", "+"))
            and not _is_heading_block(blocks[i + 1])
        ):
            prev = out[-1].rstrip()
            nxt = blocks[i + 1].lstrip()
            ends_hyphen = bool(re.search(r"[A-Za-z\u00C0-\u024F]-$", prev))
            ends_punct = bool(re.search(r"[.?!:;»\"'\)\]]$", prev))
            starts_cont = bool(nxt) and (nxt[0].islower() or nxt.startswith(":math:"))
            if ends_hyphen or (not ends_punct and starts_cont):
                if ends_hyphen:
                    out[-1] = prev[:-1] + nxt
                else:
                    out[-1] = prev + " " + nxt
                out.append(blk)
                i += 2
                continue
        out.append(blk)
        i += 1
    return "\n\n".join(out).strip()


def _render_blocked_folio_blocks(
    fid: str,
    folios_dir: Path,
    fmeta: dict[str, Any],
    *,
    partial_sec09: bool = False,
) -> tuple[list[str], list[str]]:
    """Build German ``.. note::`` witness blocks plus cropped plates for a blocked folio."""
    page = str(fmeta.get("printed_page") or "")
    page_disp = f"S. {page}" if page else f"Folio {fid}"
    scan_url = f"{GH_FOLIOS_BLOB}/{fid}.png"
    notes_url = f"{GH_FOLIOS_BLOB}/{fid}.notes.rst"

    if partial_sec09:
        note_body = (
            f"**Archivalischer Textzeuge — Folio {fid} ({page_disp}, Beginn von § 9):** "
            "Die wörtliche Transkription des einleitenden Abschnittes von § 9 auf diesem Blatt "
            "steht unter redaktioneller Prüfung (automatische Textfilter-Sperre bei der "
            "Ersterfassung; der vorausgehende Schluss von § 8 ist in :doc:`§ 8 <../sec_08/de>` "
            "vollständig wiedergegeben). "
            f"`Originalscan ansehen (GitHub) <{scan_url}>`_ · "
            f"`Folio-Notizen lesen <{notes_url}>`_."
        )
    else:
        note_body = (
            f"**Archivalischer Textzeuge — Folio {fid} ({page_disp}):** "
            "Die wörtliche deutsche Transkription dieses Druckblattes steht zur manuellen "
            "Durchsicht aus (automatische Textfilter-Sperre bei der Ersterfassung; "
            "kein Wortlaut wird ersetzt oder ergänzt). "
            f"`Originalscan ansehen (GitHub) <{scan_url}>`_ · "
            f"`Folio-Notizen lesen <{notes_url}>`_."
        )

    blocks = [f".. note::\n\n   {note_body}"]
    plate_files: list[str] = []
    json_path = folios_dir / f"{fid}.json"
    if json_path.is_file():
        jdata = json.loads(json_path.read_text(encoding="utf-8"))
        for g in jdata.get("graphics") or []:
            gfile = str(g.get("file") or "").strip()
            if not gfile or not (folios_dir / gfile).is_file():
                continue
            plate_files.append(gfile)
            alt = str(g.get("label") or g.get("caption") or f"Figur {gfile}").strip()
            cap = str(g.get("caption") or alt).strip()
            blocks.append(
                "\n".join(
                    [
                        f".. picture:: {gfile}",
                        "   :class: archival-plate",
                        f"   :alt: {alt}",
                        f"   :caption: {cap} (Folio {fid}, {page_disp}).",
                    ]
                )
            )
    return blocks, plate_files


def compile_unit_de_body(
    unit: dict[str, Any],
    folios_dir: Path,
    smap_folios: dict[str, Any],
) -> tuple[str, list[str], list[str]]:
    """Compile de-paginated diplomatic 1882 German RST body for one unit from ``folios/<NNNN>.rst``.

    Returns:
        Tuple of ``(body_rst, plate_filenames, heading_footnote_refs)``.
    """
    slug = str(unit["slug"])
    fids: list[str] = [str(f) for f in unit.get("folios") or []]
    start_marker: str | None = unit.get("start_marker")
    end_marker: str | None = unit.get("end_marker")

    records: list[FolioRecord] = []
    heading_fn_refs: list[str] = []
    plates: list[str] = []

    for idx, fid in enumerate(fids):
        fmeta = smap_folios.get(fid) or {}
        status = str(fmeta.get("status") or "transcribed")
        page = str(fmeta.get("printed_page") or "")
        rst_path = folios_dir / f"{fid}.rst"
        png_path = folios_dir / f"{fid}.png"
        notes_path = folios_dir / f"{fid}.notes.rst"
        json_path = folios_dir / f"{fid}.json"

        # Folio 0074 is partial: verbatim closing of sec_08, while sec_09 opening is blocked.
        is_blocked_here = (
            status == "blocked"
            or not rst_path.is_file()
            or (slug == "sec_09" and fid == "0074")
        )
        if is_blocked_here:
            blk_blocks, blk_plates = _render_blocked_folio_blocks(
                fid,
                folios_dir,
                fmeta,
                partial_sec09=(slug == "sec_09" and fid == "0074"),
            )
            plates.extend(blk_plates)
            records.append(
                FolioRecord(
                    folio_id=fid,
                    rst_path=None,
                    png_path=png_path if png_path.is_file() else None,
                    notes_path=notes_path if notes_path.is_file() else None,
                    json_path=json_path if json_path.is_file() else None,
                    page=page,
                    language="de",
                    status="blocked",
                    unit=slug,
                    body_blocks=blk_blocks,
                    footnote_blocks=[],
                )
            )
            continue

        base_rec = parse_folio_rst(rst_path, structure_entry=fmeta)
        raw_text = rst_path.read_text(encoding="utf-8")
        body_lines, all_fn_blocks = _split_folio_body_and_footnotes(raw_text)
        sliced_lines = _slice_folio_lines(
            body_lines,
            start_marker=start_marker if idx == 0 else None,
            end_marker=end_marker if idx == len(fids) - 1 else None,
        )
        blocks = _split_rst_blocks(sliced_lines)

        # Strip duplicate leading section heading already emitted as the unit H1,
        # preserving heading-attached footnote refs (e.g. § 20 [#f0165_1]_, § 22 [#f0186_1]_).
        if idx == 0 and blocks and _is_heading_block(blocks[0]):
            dropped_heading = blocks.pop(0)
            for fn_lbl in _FOOTNOTE_REF_RE.findall(dropped_heading):
                if fn_lbl not in heading_fn_refs:
                    heading_fn_refs.append(fn_lbl)

        converted_blocks: list[str] = []
        for blk in blocks:
            blk = _demote_h1_block(blk)
            if _FIGURE_HEADER_RE.match(blk.splitlines()[0].strip()):
                blk = _convert_figure_to_picture(blk)
            converted_blocks.append(blk)

        # Route footnotes strictly to this unit if referenced in the sliced body or stripped heading
        joined_here = "\n\n".join(converted_blocks)
        needed_labels = set(_FOOTNOTE_REF_RE.findall(joined_here)) | set(heading_fn_refs)
        routed_fns: list[str] = []
        for fn_blk in all_fn_blocks:
            m_fn = _FOOTNOTE_START_RE.match(fn_blk.strip())
            if m_fn and m_fn.group(1) in needed_labels:
                routed_fns.append(fn_blk)

        plates.extend(_PICTURE_REF_RE.findall(joined_here))

        records.append(
            replace(
                base_rec,
                page=page or base_rec.page,
                language="de",
                unit=slug,
                body_blocks=converted_blocks,
                footnote_blocks=routed_fns,
            )
        )

    if not records:
        return "", [], []

    raw_assembled = assemble_unit_folios(
        records,
        edition_slug="",
        heading=str(unit.get("title_de") or slug),
        canonical_id=str(unit.get("canonical_id") or slug),
        order=int(unit.get("order") or 1),
        track_type="de",
        rst_class="german-source",
        skip_leading_headings=False,
        strip_superseded_pngs=False,
        emit_inline_folios=False,
    )
    _, compiled_body = _split_source_meta_and_body(raw_assembled)

    # Strip the H1 generated by assemble_unit_folios (caller emits canonical H1 + rubric + anchors)
    body_lines_out = compiled_body.splitlines()
    if (
        len(body_lines_out) >= 2
        and body_lines_out[0].strip()
        and re.fullmatch(r"={3,}", body_lines_out[1].strip())
    ):
        compiled_body = "\n".join(body_lines_out[2:]).strip()

    compiled_body = _promote_tilde_subheadings(compiled_body)
    compiled_body = _heal_prose_interrupted_by_pictures(compiled_body)
    unique_plates = list(dict.fromkeys(plates))
    return compiled_body, unique_plates, heading_fn_refs


def audit_vorlesungen_structure(
    ed_dir: Path,
    smap: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Audit all 217 archival scans, manifests, 97 crops, and transparent blocked-folio records.

    Delegates base scan/manifest/crop inspection to ``audit_edition_structure`` and enforces
    that the only untranscribed folios are the exact 22 ``KNOWN_BLOCKED_FOLIOS`` (with partial
    folio ``0074`` recorded transparently).
    """
    ed_dir = ed_dir.resolve()
    smap_path = ed_dir / "structure_map.json"
    if smap is None:
        smap = json.loads(smap_path.read_text(encoding="utf-8")) if smap_path.is_file() else {}
    smap_folios: dict[str, Any] = smap.get("folios") if isinstance(smap.get("folios"), dict) else {}

    base = audit_edition_structure(ed_dir)
    blocked_folios = sorted(
        fid for fid, fm in smap_folios.items() if fm.get("status") == "blocked"
    )
    partial_folios = sorted(
        fid for fid, fm in smap_folios.items() if fm.get("status") == "partial"
    )
    skipped_folios = sorted(
        fid for fid, fm in smap_folios.items() if fm.get("status") == "skipped"
    )
    unexpected_missing_rst = sorted(
        fid
        for fid in base.get("missing_rst", [])
        if fid not in KNOWN_BLOCKED_FOLIOS and smap_folios.get(fid, {}).get("status") != "skipped"
    )

    # Verify every blocked folio's JSON explicitly records transcription_blocked: true
    folios_dir = ed_dir / "folios"
    unflagged_blocked: list[str] = []
    for fid in blocked_folios:
        jp = folios_dir / f"{fid}.json"
        if not jp.is_file():
            unflagged_blocked.append(fid)
            continue
        jd = json.loads(jp.read_text(encoding="utf-8"))
        if not jd.get("transcription_blocked"):
            unflagged_blocked.append(fid)

    expected_scans = int(smap.get("total_scans") or 217)
    audit_ok = (
        bool(base.get("has_structure_map"))
        and int(base.get("total_scans") or 0) == expected_scans
        and not base.get("unmapped_scans")
        and not base.get("missing_scans")
        and not unexpected_missing_rst
        and not base.get("stub_rst")
        and not base.get("missing_notes")
        and not base.get("missing_graphic_json")
        and not base.get("missing_crops")
        and not unflagged_blocked
        and blocked_folios == list(KNOWN_BLOCKED_FOLIOS)
        and partial_folios == list(KNOWN_PARTIAL_FOLIOS)
    )

    return {
        "edition": EDITION_SLUG,
        "has_structure_map": bool(base.get("has_structure_map")),
        "total_scans": int(base.get("total_scans") or 0),
        "expected_scans": expected_scans,
        "content_folios": len(smap_folios) - len(skipped_folios),
        "non_content_folios": len(skipped_folios),
        "transcribed_folios": sum(
            1 for fm in smap_folios.values() if fm.get("status") == "transcribed"
        ),
        "blocked_folios": blocked_folios,
        "partial_folios": partial_folios,
        "unflagged_blocked": unflagged_blocked,
        "unmapped_scans": list(base.get("unmapped_scans") or []),
        "missing_scans": list(base.get("missing_scans") or []),
        "missing_rst": unexpected_missing_rst,
        "raw_missing_rst": list(base.get("missing_rst") or []),
        "stub_rst": list(base.get("stub_rst") or []),
        "missing_notes": list(base.get("missing_notes") or []),
        "missing_graphic_json": list(base.get("missing_graphic_json") or []),
        "total_graphics": int(base.get("total_graphics") or 0),
        "missing_crops": list(base.get("missing_crops") or []),
        "ok": audit_ok,
    }


def _render_provenance_colophon(
    folios: list[str],
    smap_folios: dict[str, Any],
    *,
    repo_root: Path,
    folios_dir: Path,
    unit_rel_docsrc: str,
) -> str:
    """Render primary witness attribution and provenance colophon for ``notes.rst``."""
    records: list[FolioRecord] = []
    for fid in folios:
        entry = smap_folios.get(fid) or {}
        page = str(entry.get("printed_page") or "")
        png_path = folios_dir / f"{fid}.png"
        rst_path = folios_dir / f"{fid}.rst"
        notes_path = folios_dir / f"{fid}.notes.rst"
        json_path = folios_dir / f"{fid}.json"
        records.append(
            FolioRecord(
                folio_id=fid,
                rst_path=rst_path if rst_path.is_file() else None,
                png_path=png_path if png_path.is_file() else None,
                notes_path=notes_path if notes_path.is_file() else None,
                json_path=json_path if json_path.is_file() else None,
                page=page,
                language="de",
            )
        )

    colophon_root = repo_root.resolve()
    try:
        folios_dir.resolve().relative_to(colophon_root)
    except ValueError:
        colophon_root = folios_dir.resolve().parents[2]

    primary_witness = (
        "Primary witness: Moritz Pasch, *Vorlesungen über neuere Geometrie* "
        "(Leipzig: Druck und Verlag von B. G. Teubner, 1882; Internet Archive "
        f"`vorlesungenubern028832mbp <{IA_BASE_URL}>`__, supplemented for pp. 4–5 by "
        f"GDZ SUB Göttingen `PPN577825054 <{GDZ_BASE_URL}>`__)."
    )
    colophon = render_provenance_colophon(
        records,
        repo_root=colophon_root,
        gh_org=GH_ORG,
        gh_repo=GH_REPO,
        unit_rel_docsrc=unit_rel_docsrc,
    ).strip()
    if colophon:
        return f"{primary_witness}\n\n{colophon}\n"
    return f"{primary_witness}\n"


def _render_title_de(
    ed_dir: Path,
    folios_dir: Path,
    book_docsrc: Path,
    units: list[dict[str, Any]],
    *,
    write: bool,
) -> tuple[list[str], int]:
    """Compile ``title-de.rst`` and invert title-page monogram ``0007.g1.png``."""
    changed: list[str] = []
    plates_synced = 0

    src_monogram = folios_dir / "0007.g1.png"
    dst_monogram = book_docsrc / "0007.g1.png"
    if src_monogram.is_file():
        plates_synced += 1
        if _invert_plate_if_changed(src_monogram, dst_monogram, write=write):
            changed.append("0007.g1.png")

    src_path = ed_dir / "apparatus" / "title-de.rst"
    if not src_path.is_file():
        return changed, plates_synced

    raw_text = src_path.read_text(encoding="utf-8")
    meta, body = _split_source_meta_and_body(raw_text)
    meta["tracks"] = ROOT_TRACKS
    meta["breadcrumb_title"] = "Titelblatt"
    meta["folios"] = "0007"
    meta["page"] = "[I]"

    ordered_keys = [
        "type",
        "layout",
        "language",
        "title",
        "book_title",
        "book_subtitle",
        "author",
        "breadcrumb_title",
        "toc_label",
        "persons_label",
        "bibliography_label",
        "glossary_label",
        "folios",
        "page",
        "tracks",
        "excerpt",
    ]
    fm_fields: list[tuple[str, str]] = []
    seen_keys: set[str] = set()
    for k in ordered_keys:
        if k in meta:
            fm_fields.append((k, meta[k]))
            seen_keys.add(k)
    for k, v in meta.items():
        if k not in seen_keys:
            fm_fields.append((k, v))

    toc_lines = ["Inhaltsverzeichniss", "-------------------", ""]
    for u in units:
        slug = str(u["slug"])
        label = str(u.get("title_de") or u.get("canonical_id") or slug)
        toc_lines.append(f"* :doc:`{label} <{slug}/de>`")
    toc_block = "\n".join(toc_lines)

    apparatus_block = (
        "----\n\n"
        "Wissenschaftlicher Apparat\n"
        "--------------------------\n\n"
        "* :ref:`Bibliographie <bibliography>` · "
        ":ref:`Personenregister <persons>` · :ref:`Glossar <glossary>`"
    )

    body_prefix = re.split(r"\n+Inhaltsverzeichniss?\n-+", body)[0].strip()
    rendered = (
        f"{_format_frontmatter(fm_fields)}\n\n{body_prefix}\n\n"
        f"----\n\n{toc_block}\n\n{apparatus_block}\n"
    )
    if _write_if_changed(book_docsrc / "title-de.rst", rendered, write=write):
        changed.append("title-de.rst")
    return changed, plates_synced


def _render_book_summary(
    ed_dir: Path,
    book_docsrc: Path,
    *,
    write: bool,
) -> list[str]:
    """Compile ``docsrc/vorlesungen_1882/summary.rst`` from ``summaries/index.rst``."""
    src_path = ed_dir / "summaries" / "index.rst"
    if src_path.is_file():
        meta, raw_body = _split_source_meta_and_body(src_path.read_text(encoding="utf-8"))
        src_anchors, body = _extract_leading_anchors(raw_body)
        body = _strip_inline_folio_directives(body)
    else:
        meta = {}
        src_anchors = []
        body = (
            "Analytical overview of Moritz Pasch's *Vorlesungen über neuere Geometrie* "
            "(Leipzig, 1882), spanning Preface, Introduction, §§ 1–23, and Table of Contents."
        )

    anchors = _dedupe_anchors(
        ["pasch-summary", "vorlesungen-summary", "vorlesungen_1882-summary", *src_anchors]
    )
    excerpt = meta.get("excerpt") or (
        "Book-level analytical summary of Moritz Pasch's Vorlesungen über neuere Geometrie "
        "(Leipzig, 1882) spanning all 26 units."
    )
    fm_fields = [
        ("layout", "book"),
        ("type", "summary"),
        ("title", meta.get("title") or "Lectures on Modern Geometry — Summary"),
        ("canonical_id", meta.get("canonical_id") or "Lectures on Modern Geometry (Summary)"),
        ("breadcrumb_title", "Summary"),
        ("folios", "0007"),
        ("page", "[I]"),
        ("tracks", ROOT_TRACKS),
        ("excerpt", excerpt),
    ]
    parts = [_format_frontmatter(fm_fields), "\n".join(f".. _{a}:" for a in anchors)]
    if not _body_starts_with_h1(body):
        title = "Summary: Lectures on Modern Geometry"
        parts.append(f"{title}\n{'=' * len(title)}")
        parts.append(
            ".. rubric:: Analytical Overview — Moritz Pasch, "
            "*Vorlesungen über neuere Geometrie* (Leipzig, 1882)"
        )
    parts.append(body)
    rendered = "\n\n".join(p for p in parts if p).rstrip() + "\n"
    if _write_if_changed(book_docsrc / "summary.rst", rendered, write=write):
        return ["summary.rst"]
    return []


def _render_wrapped_track(
    *,
    src_path: Path,
    slug: str,
    track: str,
    track_type: str,
    title: str,
    nav_title: str,
    canonical_id: str,
    breadcrumb_title: str,
    order_val: int,
    excerpt: str,
    folios_csv: str,
    pages_str: str,
    rubric: str = "",
    unit_meta: dict[str, Any] | None = None,
    extra_footer: str = "",
    strip_toctree: bool = False,
    strip_provenance: bool = False,
    is_contents: bool = False,
    include_card_fields: bool = False,
) -> str:
    """Wrap an editorial track (``en``, ``summaries``, ``notes``) with canonical metadata."""
    src_meta: dict[str, str] = {}
    src_anchors: list[str] = []
    if src_path.is_file():
        src_meta, raw_body = _split_source_meta_and_body(src_path.read_text(encoding="utf-8"))
        src_anchors, body = _extract_leading_anchors(raw_body)
        body = _strip_inline_folio_directives(body)
        if strip_toctree:
            body = re.split(r"\n+\.\.\s+toctree::\b", body)[0].strip()
        if strip_provenance:
            prov_pat = (
                r"\n+(?:Archival Folio Provenance|Folio Audit Trail[^\n]*|"
                r"Primary witness:|\.\.\s+container::\s+provenance-colophon)"
            )
            body = re.split(prov_pat, body)[0].strip()
    else:
        body = ""

    anchors = _dedupe_anchors([*_unit_anchors(slug, track), *src_anchors])
    eff_excerpt = excerpt or src_meta.get("excerpt") or ""
    fm_fields: list[tuple[str, str]] = [
        ("layout", "book"),
        ("type", "contents" if (is_contents and track == "en") else track_type),
        ("title", title),
        ("nav_title", nav_title),
        ("canonical_id", canonical_id),
        ("breadcrumb_title", breadcrumb_title),
        ("order", str(order_val)),
    ]
    if is_contents and track == "en":
        fm_fields.append(("historical_toc", "true"))
    if eff_excerpt:
        fm_fields.append(("excerpt", eff_excerpt))
    if folios_csv:
        fm_fields.append(("folios", folios_csv))
    if pages_str:
        fm_fields.append(("page", pages_str))
    fm_fields.append(("tracks", UNIT_TRACKS))

    if include_card_fields:
        umeta = unit_meta or {}
        if umeta.get("featured"):
            fm_fields.append(("featured", "true"))
        for opt_key in ("card_image", "media_style"):
            val = str(umeta.get(opt_key) or src_meta.get(opt_key) or "").strip()
            if val:
                fm_fields.append((opt_key, val))

    parts: list[str] = [
        _format_frontmatter(fm_fields),
        "\n".join(f".. _{a}:" for a in anchors),
    ]
    has_h1 = bool(body and _body_starts_with_h1(body))
    if not has_h1:
        parts.append(f"{title}\n{'=' * len(title)}")
        if rubric and not body.lstrip().startswith(".. rubric::"):
            parts.append(f".. rubric:: {rubric}")
    if body:
        parts.append(body)
    if extra_footer:
        parts.append(extra_footer.strip())
    return "\n\n".join(p for p in parts if p).rstrip() + "\n"


def assemble_edition(
    repo_root: Path | str | None = None,
    *,
    write: bool = True,
    check: bool = False,
) -> dict[str, Any]:
    """Assemble ``docsrc/vorlesungen_1882/`` cleanly from ``resources/vorlesungen_1882/``."""
    do_write = bool(write) and not bool(check)
    root = Path(repo_root).expanduser().resolve() if repo_root else default_repo_root()
    ed_dir = root / "resources" / EDITION_SLUG
    folios_dir = ed_dir / "folios"
    book_docsrc = root / "docsrc" / BOOK_DOCSRC

    smap = json.loads((ed_dir / "structure_map.json").read_text(encoding="utf-8"))
    smap_folios: dict[str, Any] = smap.get("folios") or {}
    audit = audit_vorlesungen_structure(ed_dir, smap=smap)

    containers: list[dict[str, Any]] = list(smap.get("collections") or [])
    smap_units: list[dict[str, Any]] = list(smap.get("units") or [])

    diffs: list[str] = []
    written_files: list[str] = []
    plates_total = 0

    # 1. Book Root .. collection:: container -> docsrc/vorlesungen_1882/index.rst
    coll_results = sync_collection_containers(book_docsrc, containers, write=do_write)
    for cr in coll_results:
        if cr.get("changed"):
            rel_c = str(cr.get("path") or "index.rst")
            diffs.append(rel_c)
            if do_write:
                written_files.append(rel_c)

    # 2. Authentic 1882 German title page (title-de.rst + inverted 0007.g1.png) & Book summary
    title_changed, title_plates = _render_title_de(
        ed_dir, folios_dir, book_docsrc, smap_units, write=do_write
    )
    plates_total += title_plates
    for rel_changed in title_changed:
        diffs.append(rel_changed)
        if do_write:
            written_files.append(rel_changed)

    for rel_changed in _render_book_summary(ed_dir, book_docsrc, write=do_write):
        diffs.append(rel_changed)
        if do_write:
            written_files.append(rel_changed)

    # 3. Compile all 26 treatise units across 4 synchronized tracks + dark-inverted plates
    units_out: list[dict[str, Any]] = []
    for umeta in smap_units:
        slug = str(umeta["slug"])
        unit_dir = book_docsrc / slug
        order_val = int(umeta.get("order") or 1)
        canon_id = str(umeta.get("canonical_id") or slug)
        bc_en = str(umeta.get("breadcrumb_en") or canon_id)
        bc_de = str(umeta.get("breadcrumb_de") or canon_id)
        title_en = str(umeta.get("title_en") or canon_id)
        title_de = str(umeta.get("title_de") or title_en)
        rubric_topic = str(umeta.get("rubric_topic") or "").strip()
        topic_infix = f" — {rubric_topic}" if rubric_topic else ""
        pages_str = str(umeta.get("pages") or "")
        folios: list[str] = [str(f) for f in umeta.get("folios") or []]
        folios_csv = ", ".join(folios)
        excerpt = str(umeta.get("excerpt") or "")
        is_contents = slug == "inhalt"

        changed_files: list[str] = []
        page_suffix_en = f" (pp. {pages_str})" if pages_str else ""
        page_suffix_de = f" (S. {pages_str})" if pages_str else ""

        # Track 2 compiled first so we know exact plates & heading-attached footnote refs
        de_body, unit_plates, heading_fn_refs = compile_unit_de_body(umeta, folios_dir, smap_folios)

        # Invert & sync every archival plate PNG referenced in this unit
        for pfile in unit_plates:
            src_png = folios_dir / pfile
            dst_png = unit_dir / pfile
            if src_png.is_file():
                plates_total += 1
                if _invert_plate_if_changed(src_png, dst_png, write=do_write):
                    changed_files.append(pfile)

        # Track 1: Faithful direct-voice English -> index.rst
        rendered_en = _render_wrapped_track(
            src_path=ed_dir / "en" / f"{slug}.rst",
            slug=slug,
            track="en",
            track_type="section",
            title=title_en,
            nav_title=bc_en,
            canonical_id=canon_id,
            breadcrumb_title=bc_en,
            order_val=order_val,
            excerpt=excerpt,
            folios_csv=folios_csv,
            pages_str=pages_str,
            rubric=(
                f"Moritz Pasch — *Vorlesungen über neuere Geometrie* "
                f"(Leipzig, 1882), {canon_id}{page_suffix_en}"
            ),
            unit_meta=umeta,
            extra_footer=".. toctree::\n   :hidden:\n\n   de\n   summary\n   notes",
            strip_toctree=True,
            is_contents=is_contents,
            include_card_fields=True,
        )
        if _write_if_changed(unit_dir / "index.rst", rendered_en, write=do_write):
            changed_files.append("index.rst")

        # Track 2: Diplomatic 1882 German compiled straight from folios/<NNNN>.rst -> de.rst
        de_anchors = _unit_anchors(slug, "de")
        de_fm_fields: list[tuple[str, str]] = [
            ("layout", "book"),
            ("type", "contents" if is_contents else "section"),
            ("language", "de"),
            ("title", title_de),
            ("nav_title", bc_de),
            ("canonical_id", canon_id),
            ("breadcrumb_title", bc_de),
            ("order", str(order_val)),
        ]
        if is_contents:
            de_fm_fields.append(("historical_toc", "true"))
        if folios_csv:
            de_fm_fields.append(("folios", folios_csv))
        if pages_str:
            de_fm_fields.append(("page", pages_str))
        de_fm_fields.append(("tracks", UNIT_TRACKS))

        heading_fn_suffix = "".join(f"\\ [{lbl}]_" for lbl in heading_fn_refs)
        de_rubric = (
            f".. rubric:: Moritz Pasch — *Vorlesungen über neuere Geometrie* "
            f"(Leipzig, 1882), {canon_id}{page_suffix_de}{heading_fn_suffix}"
        )
        de_parts = [
            _format_frontmatter(de_fm_fields),
            "\n".join(f".. _{a}:" for a in de_anchors),
            f"{title_de}\n{'=' * len(title_de)}",
            de_rubric,
            de_body,
        ]
        rendered_de = "\n\n".join(p for p in de_parts if p).rstrip() + "\n"
        if _write_if_changed(unit_dir / "de.rst", rendered_de, write=do_write):
            changed_files.append("de.rst")

        # Track 3: Analytical Summary -> summary.rst
        rendered_sum = _render_wrapped_track(
            src_path=ed_dir / "summaries" / f"{slug}.rst",
            slug=slug,
            track="summary",
            track_type="summary",
            title=f"Summary: {title_en}",
            nav_title="Summary",
            canonical_id=f"{canon_id} (Summary)",
            breadcrumb_title="Summary",
            order_val=order_val,
            excerpt=excerpt,
            folios_csv=folios_csv,
            pages_str=pages_str,
            rubric=(
                f"Analytical Summary{topic_infix} — *Vorlesungen über neuere Geometrie* "
                f"(Leipzig, 1882), {canon_id}{page_suffix_en}"
            ),
        )
        if _write_if_changed(unit_dir / "summary.rst", rendered_sum, write=do_write):
            changed_files.append("summary.rst")

        # Track 4: Notes + Archival Provenance colophon -> notes.rst
        prov_colophon = _render_provenance_colophon(
            folios,
            smap_folios,
            repo_root=root,
            folios_dir=folios_dir,
            unit_rel_docsrc=f"{BOOK_DOCSRC}/{slug}",
        )
        rendered_not = _render_wrapped_track(
            src_path=ed_dir / "notes" / f"{slug}.rst",
            slug=slug,
            track="notes",
            track_type="notes",
            title=f"Critical Notes: {title_en}",
            nav_title="Notes",
            canonical_id=f"{canon_id} (Notes)",
            breadcrumb_title="Notes",
            order_val=order_val,
            excerpt=excerpt,
            folios_csv=folios_csv,
            pages_str=pages_str,
            rubric=(
                f"Philological & Historical Notes{topic_infix} — "
                f"*Vorlesungen über neuere Geometrie* (Leipzig, 1882), "
                f"{canon_id}{page_suffix_en}"
            ),
            extra_footer=prov_colophon,
            strip_provenance=True,
        )
        if _write_if_changed(unit_dir / "notes.rst", rendered_not, write=do_write):
            changed_files.append("notes.rst")

        for cf in changed_files:
            rel_u = f"{slug}/{cf}"
            diffs.append(rel_u)
            if do_write:
                written_files.append(rel_u)

        units_out.append(
            {
                "unit": slug,
                "canonical_id": canon_id,
                "folios": folios,
                "pages": pages_str,
                "plates": len(unit_plates),
                "blocked_folios": list(umeta.get("blocked_folios") or []),
                "changed_files": changed_files,
            }
        )

    audit_ok = bool(audit.get("ok"))
    return {
        "edition": EDITION_SLUG,
        "audit": audit,
        "audit_ok": audit_ok,
        "ok": audit_ok and (do_write or not diffs),
        "collections": coll_results,
        "collections_count": len(coll_results),
        "units": units_out,
        "units_count": len(units_out),
        "plates_total": plates_total,
        "blocked_folios": audit["blocked_folios"],
        "partial_folios": audit["partial_folios"],
        "stats": None,
        "diffs": [] if do_write else diffs,
        "written": written_files,
    }


def main(argv: list[str] | None = None) -> int:
    """CLI entrypoint for ``python -m geometor.pasch.assemble``."""
    parser = argparse.ArgumentParser(
        description="Assemble docsrc/vorlesungen_1882/ deterministically from archival folios.",
    )
    parser.add_argument(
        "--repo",
        default=None,
        help="Path to repository root (default: auto-detected).",
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="Dry-run audit and check for diffs without writing files.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        dest="as_json",
        help="Emit compact JSON assembly report.",
    )
    args = parser.parse_args(argv)
    res = assemble_edition(args.repo, write=not args.check, check=args.check)
    if args.as_json:
        print(json.dumps(res, indent=2, default=str))
    else:
        mode = "CHECK" if args.check else "ASSEMBLED"
        audit = res["audit"]
        print(
            f"[{mode}] pasch:{EDITION_SLUG}: "
            f"{audit['transcribed_folios']}/{audit['content_folios']} transcribed "
            f"(blocked={len(audit['blocked_folios'])}, partial={len(audit['partial_folios'])}), "
            f"units={res['units_count']}, plates={res['plates_total']}, "
            f"diffs={len(res['diffs'])}, audit_ok={res['audit_ok']}"
        )
        for d in res["diffs"][:20]:
            print(f"  ! diff -> {d}")
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
