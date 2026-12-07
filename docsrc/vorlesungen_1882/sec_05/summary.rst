:layout: book
:type: summary
:title: Summary: § 5. On the Sheaf of Rays
:nav_title: Summary
:canonical_id: § 5 (Summary)
:breadcrumb_title: Summary
:order: 7
:excerpt: Constructs the sheaf of rays determined by two coplanar non-intersecting lines purely through finite intersections of planes, laying the finite geometric basis for ideal points without Euclid’s parallel postulate.
:folios: 0043, 0044, 0045, 0046, 0047, 0048, 0049
:page: 33–39
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_05-summary:
.. _pasch-sec_05-summary:
.. _pasch-sec-05-summary:

Summary: § 5. On the Sheaf of Rays
==================================

.. rubric:: Analytical Summary — Proper & Improper Ray Sheaves Constructed Finitely — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 5 (pp. 33–39)

Section 5 launches :person:`Pasch <pasch>`'s finite, axiomatically rigorous construction of :term:`ideal elements <unendlich-fernes-element>` — without invoking Euclid's Parallel Postulate or points "at infinity" — by generalizing the **sheaf of rays** (*Strahlenbündel*) so that any two coplanar lines determine a sheaf whether or not they meet in a proper point.

* **Core Coplanarity / Transitivity Theorem (pp. 33–35, Fig. 11):** Given two coplanar lines :math:`l, m` and external points :math:`A, B`, the auxiliary planes :math:`Al \cap Am = \lambda` and :math:`Bl \cap Bm = \mu` would obviously be coplanar if :math:`l \cap m = S` existed. Using a purely finite, order-based Desargues-type construction inside planes :math:`lm`, :math:`l\lambda`, and :math:`l\mu` (guaranteed to stay inside bounded regions via :doc:`§ 2 <../sec_02/index>`, *10. Lehrsatz*), Pasch proves that if pairs :math:`lm, l\lambda, m\lambda, l\mu, m\mu` are each coplanar (with :math:`\lambda, \mu \notin lm`), then :math:`\lambda` and :math:`\mu` are necessarily coplanar even without any proper intersection point.
* **Extended Sheaf of Rays (*Strahlenbündel*, pp. 35–36):** Defining a ray :math:`g` to lie in the sheaf :math:`ef` whenever :math:`e, f, g` are pairwise coplanar (and either non-coplanar, or coplanar and pairwise coplanar with a fourth non-coplanar line :math:`k`), Pasch proves equivalence and basis-invariance: any two rays in :math:`ef` are coplanar and uniquely determine the exact same sheaf, while a sheaf whose rays actually meet is distinguished as a **proper sheaf** (*eigentliches Strahlenbündel*).
* **Extended Incidence Calculus for Sheaves, Lines, and Planes (pp. 36–39):** Extending *Strahlenbüschel* (flat pencil) correspondingly, Pasch replaces proper points by arbitrary sheaves wherever possible in the incidence theorems of :doc:`§ 1 <../sec_01/index>` (Theorems 4–5) and :doc:`§ 2 <../sec_02/index>` (Theorems 2–9). Joining two sheaves by a line or three sheaves by a plane still requires at least one *proper* sheaf, whereas **intersection existence** gains strict generality: two coplanar lines always share a sheaf, a line and a plane always share a sheaf, two planes always share sheaves, and three planes share a sheaf whenever two of them intersect.
* **Boundary of the Generalization (p. 39):** Pasch explicitly notes that linear :term:`betweenness <zwischen>` does not transfer to arbitrary sheaves on a line and therefore remains restricted to proper points for the time being (setting up :doc:`§ 6 <../sec_06/index>`'s linguistic shift to extended "points" and :doc:`§ 7 <../sec_07/index>`–:doc:`§ 9 <../sec_09/index>`'s projective recovery of separated pairs and ideal order).
