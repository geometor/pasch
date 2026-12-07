:layout: book
:type: summary
:title: Summary: § 15. Derivation of Certain Graphic Theorems
:nav_title: Summary
:canonical_id: § 15 (Summary)
:breadcrumb_title: Summary
:order: 17
:excerpt: Derives key projective graphic theorems—including Möbius’s harmonic net density, Pappus’s hexagon configuration, and the invariance of projectivities—combining order and congruence axioms before ascending to general projectivity.
:folios: 0128, 0129, 0130, 0131, 0132, 0133, 0134, 0135, 0136, 0137
:page: 118–127
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_15-summary:
.. _pasch-sec_15-summary:
.. _pasch-sec-15-summary:

Summary: § 15. Derivation of Certain Graphic Theorems
=====================================================

.. rubric:: Analytical Summary — Harmonic Nets, Continuity Density & Pappus-Pascal Theorems — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 15 (pp. 118–127)

Section 15 is the pivotal theorem-proving bridge between congruence (:doc:`§§ 13–14 <../sec_14/index>`) and the full machinery of projective geometry (:doc:`§§ 16–22 <../sec_16/index>`). Using only the **Archimedean congruence axiom** (Axiom IV of :doc:`§ 13 <../sec_13/index>`) together with the harmonic segment inequality of :doc:`§ 14 <../sec_14/index>`, :person:`Moritz Pasch <pasch>` proves a purely graphic Archimedean separation property for **Möbius harmonic nets** and derives from it the **Fundamental Theorem of Projective Geometry** (von Staudt's Theorem)—avoiding any primitive continuity axiom.

Core Theorems & Constructions
-----------------------------

- **Archimedean Property of Harmonic Nets (pp. 118–120; Figs. 42–43):**
  Given collinear points :math:`A, B_0, B_1`, Pasch defines the **net** :math:`AB_0B_1` (after :person:`August Ferdinand Möbius <mobius>`) recursively by taking :math:`AB_1B_0B_2, AB_2B_1B_3, \ldots` as :term:`harmonic forms <harmonisches-gebilde>`, calling :math:`A` the *limit point* and :math:`B_0` the *zero point*. For proper points with :math:`B_0` between :math:`A` and :math:`B_1`, and :math:`B_1` between :math:`A` and :math:`P`, the harmonic segment inequality of :doc:`§ 14 <../sec_14/index>` ensures :math:`B_1B_2 > B_0B_1`, :math:`B_2B_3 > B_1B_2`, etc., so Axiom IV of :doc:`§ 13 <../sec_13/index>` forces some :math:`B_{\lambda+1}` past :math:`P`. By central projection from a proper point :math:`S` (**Fig. 43**), this yields the general **Graphic Net Separation Theorem** (p. 120): if :math:`AB_1` are separated by :math:`B_0P`, some :math:`B_n` of the net either equals :math:`P` or is separated from :math:`B_{n+1}` by :math:`A, P`. Pasch also gives the projective subdivision construction (**Fig. 42**) producing the unique first point :math:`B_1` for a given :math:`n^{\text{th}}` point :math:`B_n`.
- **Projective Equivalence of Point-Pairs (pp. 120–123; Figs. 44–45):**
  Analyzing the auxiliary-line construction of a net (**Fig. 44**), Pasch introduces **equivalent pairs** :math:`bc \sim b'c'` with respect to a limit point :math:`A` (meaning :math:`bc'A` and :math:`cb'A` share the same fourth harmonic point :math:`M`—the projective counterpart of equal translations/vectors along an affine line with point at infinity :math:`A`). Via **Fig. 45**, he proves that equivalence is graphic, self-reciprocal, uniquely constructible, additive (:math:`bc \sim b'c'` and :math:`cd \sim c'd'` imply :math:`bd \sim b'd'`), and transitive, and that all consecutive steps :math:`B_\lambda B_{\lambda+1}` of a net :math:`AB_0B_1` are mutually equivalent for :math:`A`.
- **Fundamental Theorem of Projective Geometry (pp. 123–125; Fig. 46):**
  Combining net separation, subdivision, and equivalent pairs, Pasch proves by contradiction that *if four collinear points* :math:`ABCD` *are carried by repeated projection to* :math:`ABCE`, *then* :math:`D = E`—and more generally, if :math:`ABCD` and :math:`ABCE` share all graphic properties, :math:`D = E`. Showing via **Fig. 46** that any three collinear points can be projected onto any other three, he deduces that any two quadruples :math:`ABCD` and :math:`\alpha\beta\gamma\delta` sharing all graphic properties are connected by a finite chain of projections (deferring the converse to :doc:`§ 17 <../sec_17/index>`).
- **Critique of Continuity Axioms (pp. 125–127):**
  Pasch demonstrates that the Graphic Net Separation Theorem *could* alternatively be deduced without congruence from a monotone-sequence completeness axiom (equivalent to :person:`Felix Klein <klein>`'s continuity axiom for :person:`von Staudt <staudt>`'s projectivity). Yet he explicitly **rejects** admitting completeness as a nuclear axiom (*Grundsatz*), insisting on empiricist grounds (:doc:`§ 1 <../sec_01/index>`, p. 18) that observation never encompasses infinitely many points; the continuous real-number line belongs instead to an analytic definition introduced in :doc:`§ 23 <../sec_23/index>`.

Role in the Treatise
--------------------

- **Completion of Graphic Foundations:** In :doc:`§ 16 <../sec_16/index>`, Pasch adds the Graphic Net Separation Theorem and its plane-pencil dual to the graphic :term:`nuclear propositions <stammsaetze>` of :doc:`§§ 7–9 <../sec_09/index>`, establishing full duality for all subsequent projective geometry, cross-ratios (:doc:`§ 21 <../sec_21/index>`), and projective coordinates (:doc:`§ 22 <../sec_22/index>`).
