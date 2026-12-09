=========
changelog
=========


0.2.1 (2026-12-08)
------------------

- **fixed**: Scrubbed accidental editorial folio leaks across ``apparatus/title-de.rst``, intro figure wiring in ``structure_map.json``, and English captions (preserving honest ``Archival Witness — Folio 0xxx`` blocked notices); verified zero-diff assembly and clean HTML.

0.2.0 (2026-12-07)
------------------

- **Complete 1882 Archival Scan Corpus & Deterministic Assembly (``geometor.pasch.assemble``)**: Ingested all 217 archival 300-DPI scans of Moritz Pasch's 1882 *Vorlesungen über neuere Geometrie* (Leipzig: B. G. Teubner; ``ia:vorlesungenubern028832mbp`` + ``gdz:PPN577825054``), vision-transcribed 182/205 content folios (honestly flagging 22 recitation-blocked + 1 partial folio with archival witness notices), cropped and dark-inverted all 97 figures (including the B. G. Teubner monogram and Fig. 5 Pasch's Axiom), and deterministically assembled all 26 canonical units (``vorwort``, ``einleitung``, ``sec_01``–``sec_23``, ``inhalt`` — 107 synchronized RST track files) directly from ``resources/vorlesungen_1882/`` with 100% primary-source 1882 German/English title parity, universal ``summary.rst``, compact ``provenance-colophon`` notes, and ``.. collection::`` navigation.
- Retired legacy ``sec_01_betweenness`` and ``sec_02_planar_separation`` stub pages while preserving all Sphinx cross-reference anchors on ``sec_01`` and ``sec_02``, cleaned ``docsrc/sources/`` (zero ``_stats.rst.inc``), and added full cold-rebuild byte-for-byte parity & title-parity test suites (``tests/test_assemble.py``, ``tests/test_title_parity.py``).

0.1.0 (2026-11-15)
------------------

- Initialize ``geometor.pasch`` (codex archetype): the German geometer whose 1882 Vorlesungen established the axioms of linear order, planar separation, and modern hypothetico-deductive rigor.
