:layout: book
:type: summary
:title: Summary: § 13. On Congruent Figures
:nav_title: Summary
:canonical_id: § 13 (Summary)
:breadcrumb_title: Summary
:order: 15
:excerpt: Introduces congruence as an empirical nuclear relation on finite figures via ten explicit congruence axioms, proving segment transport, symmetry, transitivity, and rigid extension of congruent triangles and spatial figures.
:folios: 0111, 0112, 0113, 0114, 0115, 0116, 0117, 0118, 0119, 0120, 0121
:page: 101–111
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_13-summary:
.. _pasch-sec_13-summary:
.. _pasch-sec-13-summary:

Summary: § 13. On Congruent Figures
===================================

.. rubric:: Analytical Summary — Nuclear Axioms of Congruence (Grundsätze I–X) — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 13 (pp. 101–111)

In § 13, :person:`Moritz Pasch <pasch>` moves beyond purely graphic (incidence and order) geometry (:doc:`§§ 1–12 <../sec_12/index>`) to introduce **congruence** as a new empirical :term:`nuclear concept <stammbegriffe>` (*Stammbegriff*) governed by ten explicit :term:`nuclear propositions <stammsaetze>` (*Grundsätze* I–X) on finite configurations of proper points. Rather than assuming abstract motions of space or defining angles before congruence, Pasch grounds congruence on the physical comparability of finite point-tuples via auxiliary rigid bodies (measuring rods, compasses, protractors), eliminating the need to detach figures marked on the same rigid plate.

Axiomatic Architecture (*Grundsätze* I–X)
-----------------------------------------

- **Two-Point Symmetry & Ray Transport (Axioms I–II, pp. 103–104; Fig. 37):**
  *Axiom I* states the symmetry of any proper segment (:math:`ab \cong ba`). *Axiom II* establishes the existence and uniqueness of segment laying-off along a given ray (:math:`ab \cong ab'` on ray :math:`ac`), yielding exactly two congruent transfers :math:`ab'` and :math:`ab''` on opposite rays of a line through :math:`a`.
- **Linear Order Preservation & the Archimedean Axiom (Axioms III–IV, p. 105):**
  *Axiom III* ensures that congruence preserves linear :term:`betweenness <zwischen>` (:math:`c` within segment :math:`ab` implies :math:`c'` within :math:`a'b'`). *Axiom IV* formulates the **Archimedean measurement axiom**: iteratively prolonging a subsegment :math:`ac_1` of :math:`ab` by congruent copies :math:`c_1c_2, c_2c_3, \ldots` always reaches a segment :math:`c_nc_{n+1}` containing :math:`b` in finitely many steps.
- **Isosceles Symmetry (Axiom V, pp. 106–107; Figs. 38–39):**
  *Axiom V* states that if :math:`ac \cong bc` (collinear or non-collinear), then :math:`abc \cong bac`. Pasch interprets this informally via the symmetry of planar angles :math:`acb \cong bca` (explicitly noting in footnote 1 on p. 106 that no formal definition of angle is intended) and shows how it supplies the foundation for triangle congruence and later for plane reflections (:doc:`§ 19 <../sec_19/index>`).
- **Homologous Parts & Transitivity (Axioms VI–VII, p. 108 — blocked witness):**
  As documented in the archival notes for folio ``0118`` (p. 108, awaiting manual transcription review), Pasch generalizes congruence to arbitrary finite tuples of proper points and states *Axiom VI* (homologous parts of congruent figures are congruent) and *Axiom VII* (transitivity of congruence), explaining in a footnote why transitivity is adopted as an explicit axiom so that subsequent sections need never revert to the informal definition of congruence.
- **Rigid Extension, Planar Uniqueness & Direct Spatial Orientation (Axioms VIII–X, pp. 109–111; Fig. 40):**
  *Axiom VIII* permits extending any pair of congruent figures by an additional proper point. *Axiom IX* sharpens this for triangles in a given plane through :math:`ab`: there are exactly two points :math:`c, d`, lying on opposite sides of line :math:`ab`, such that :math:`abc \cong abd \cong fgh`. *Axiom X* rules out congruence between distinct non-coplanar tetrahedra :math:`abcd` and :math:`abce` sharing base :math:`abc`—ruling out both unequal dihedral angles on the same side of plane :math:`abc` and **mirror-image (left/right) reflections** across plane :math:`abc`.

Role in the Treatise
--------------------

- **Direct Congruence Only:** Because *Axiom X* encodes the empirical persistence of Right and Left under physical rigid motion in three-dimensional space, Pasch's congruence relation captures **orientation-preserving (direct) rigid motions** rather than general isometries; planar reflections are realized only as half-turns in space (:doc:`§ 19 <../sec_19/index>`).
- **Logical Dependencies:** :doc:`§ 14 <../sec_14/index>` extends Axioms I–X deductively to improper elements, constructs midpoints, and establishes segment comparison; :doc:`§ 15 <../sec_15/index>` uses *Axiom IV* (Archimedes) to prove the density of Möbius nets and von Staudt's Fundamental Theorem of Projective Geometry; :doc:`§ 19 <../sec_19/index>` invokes *Axiom V* to analyze plane congruences and perpendicularity.
