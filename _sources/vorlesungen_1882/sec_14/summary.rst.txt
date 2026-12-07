:layout: book
:type: summary
:title: Summary: § 14. Extension of Congruence to Arbitrary Elements
:nav_title: Summary
:canonical_id: § 14 (Summary)
:breadcrumb_title: Summary
:order: 16
:excerpt: Extends congruence from proper point configurations to arbitrary proper and improper elements, proving existence and uniqueness of segment midpoints, perpendicularity, and comparison of unequal segments.
:folios: 0121, 0122, 0123, 0124, 0125, 0126, 0127, 0128
:page: 111–118
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_14-summary:
.. _pasch-sec_14-summary:
.. _pasch-sec-14-summary:

Summary: § 14. Extension of Congruence to Arbitrary Elements
============================================================

.. rubric:: Analytical Summary — Congruence of Improper Elements, Midpoints & Segment Comparison — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 14 (pp. 111–118)

In § 14, :person:`Moritz Pasch <pasch>` begins the purely deductive development of metric geometry strictly from the ten axioms of :doc:`§ 13 <../sec_13/index>` and the graphic foundations of :doc:`§§ 1–12 <../sec_12/index>`, explicitly setting aside the informal physical illustrations of § 13. His aim is to extend congruence from finite tuples of proper points to **all projective elements** (proper and improper points, lines, and planes), prove the uniqueness and existence of midpoints, and establish the metric order relation on segments.

Main Structural Results
-----------------------

- **Graphic Invariance of Proper Congruences (pp. 111–112):**
  Using Axioms III and VI of :doc:`§ 13 <../sec_13/index>` together with :doc:`§ 2 <../sec_02/index>`, Theorem 12, Pasch proves that congruent proper point-figures preserve collinearity, linear :term:`betweenness <zwischen>`, :term:`separated pairs <getrennte-paare>`, and coplanarity. Homologous connecting lines and planes may therefore be adjoined to congruent figures while preserving all incidence and order properties.
- **Global Rigidity & Extension to Improper Elements (pp. 113–115):**
  From Axiom X of :doc:`§ 13 <../sec_13/index>`, Pasch proves that a congruence between two figures is uniquely determined across all of space by three non-collinear proper points :math:`abc` and their images :math:`a'b'c'` (since distinct :math:`i, k` cannot make :math:`fghi \cong fghk`). Because homologous proper lines carry sheaves of rays (*Strahlenbündel*, :doc:`§ 5 <../sec_05/index>`) to sheaves of rays, the correspondence extends uniquely to every **improper** (:term:`infinitely distant <unendlich-fernes-element>`) point, line, and plane. Pasch codifies the resulting global properties in **Theorems 1–7**, culminating in Theorem 6 (rigidity from three non-collinear proper points) and Theorem 7 (rigidity of a range of points from two proper points, proved via harmonic conjugates).
- **Midpoints & the Improper Fourth Harmonic Point (pp. 115–117; Fig. 41):**
  Invoking Axiom I of :doc:`§ 13 <../sec_13/index>` for the first time (while noting in footnote 1 that Axiom IV waits for :doc:`§ 15 <../sec_15/index>` and Axiom V for :doc:`§ 19 <../sec_19/index>`), Pasch defines the **midpoint** :math:`B` of a segment :math:`AC`, proves its uniqueness, and deduces that the fourth harmonic point :math:`D` to :math:`ACB` must be an **improper point**. Using the complete quadrangle construction of **Fig. 41**—driven by a congruence swapping :math:`f \leftrightarrow g` and :math:`c \leftrightarrow d` on the same side of :math:`fg`, whose auxiliary intersection :math:`b = cf \cdot dg` may be improper—he proves that **every** proper segment possesses a midpoint, without invoking Euclid's Parallel Postulate or circle intersections.
- **Harmonic Comparison & Order of Segments (pp. 117–118):**
  Combining the midpoint harmonic quadruple :math:`fghk` with :doc:`§ 11 <../sec_11/index>` (p. 90), Pasch proves the key inequality: *if proper points* :math:`fguv` *are harmonic with* :math:`f` *between* :math:`u` *and* :math:`g`, *then segment* :math:`fv` *is smaller than* :math:`gv`. Defining "smaller" via congruence to a proper subsegment, he proves that no segment is congruent to one of its proper parts, establishing strict trichotomy, congruence-invariance, transitivity, and additivity for segment comparison.

Role in the Treatise
--------------------

- **Bridge to Projective Completeness:** The harmonic segment inequality on p. 117 is the exact engine that powers :doc:`§ 15 <../sec_15/index>`: it shows that successive harmonic steps in a Möbius net grow strictly larger than repeated congruent copies, enabling Axiom IV (Archimedes) to force the net past any target point :math:`P`.
- **Non-Euclidean Generality:** Notice that Pasch's proof of the midpoint's existence (Fig. 41) requires *neither* Euclidean parallelism (the point :math:`b = cf \cdot dg` is allowed to be improper) *nor* circle-intersection continuity, preparing the absolute geometric framework analyzed in :doc:`§§ 19–20 <../sec_20/index>`.
