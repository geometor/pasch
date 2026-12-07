:layout: book
:type: summary
:title: Summary: § 22. Coordinates
:nav_title: Summary
:canonical_id: § 22 (Summary)
:breadcrumb_title: Summary
:order: 24
:excerpt: Constructs homogeneous projective coordinates for points, lines, and planes from fundamental reference frames, derives linear equations of incidence and duality, and represents projectivities, collineations, and correlations algebraically.
:folios: 0186, 0187, 0188, 0189, 0190, 0191, 0192, 0193, 0194, 0195, 0196, 0197
:page: 176–187
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_22-summary:
.. _pasch-sec_22-summary:
.. _pasch-sec-22-summary:

Summary: § 22. Coordinates
==========================

.. rubric:: Analytical Summary — Homogeneous Projective Coordinates & Bilinear Transformations — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 22 (pp. 176–187)

Building directly upon the projective rational cross-ratios of :doc:`§ 21 <../sec_21/index>`, :person:`Pasch <pasch>` constructs **homogeneous projective coordinates** across one-, two-, and three-dimensional rational nets purely from incidence and :term:`harmonic <harmonisches-gebilde>` constructions, deriving the algebraic duality of point, line, and plane incidence without any metric presuppositions.

Key Developments
----------------

* **One-Dimensional Homogeneous Coordinates (pp. 176–177):** Identifies the index :math:`x = (abep)` in a rational net :math:`abe` as the coordinate of :math:`p` relative to the infinity element :math:`a` (:math:`\infty`), zero element :math:`b` (:math:`0`), and unit element :math:`e` (:math:`1`). Passes to homogeneous pairs :math:`(x_1, x_2) \sim (\varrho x_1, \varrho x_2)` with rational ratio and derives the unified bilinear cross-ratio formula :math:`(pqrs) = \frac{(x_1 z_2 - x_2 z_1)(y_1 t_2 - y_2 t_1)}{(y_1 z_2 - y_2 z_1)(x_1 t_2 - x_2 t_1)}`, valid even for :math:`\infty` and coinciding elements.
* **Planar Point & Line Coordinates (pp. 178–182):** Fixes a fundamental triangle :math:`abc` and unit point :math:`e` (Fig. 68), projecting :math:`p` onto the three sides to obtain homogeneous coordinates :math:`(x_1, x_2, x_3)` satisfying :math:`x_2 : x_3 = a(bcep)`, :math:`x_3 : x_1 = b(caep)`, :math:`x_1 : x_2 = c(abep)`. Introduces dual line coordinates :math:`(u_1, u_2, u_3)` via four lines :math:`ABCE`, coupling both systems through the harmonic pole-polar pair :math:`(e, E)` of :doc:`§ 11 <../sec_11/index>` (p. 91) to establish the bilinear incidence condition :math:`x_1 u_1 + x_2 u_2 + x_3 u_3 = 0`.
* **Closure, Determinant Cross-Ratios & Centric Duality (pp. 180–182):** Proves that the planar rational net :math:`abce` is closed under joining points and intersecting lines (generating exactly all graphic constructions from :math:`abce` or :math:`ABCE`, cf. :doc:`§ 15 <../sec_15/index>`), expresses cross-ratios of four rays or four points via :math:`3\times 3` determinants :math:`x(pqrs) = \frac{(xpr)(xqs)}{(xqr)(xps)}`, proves frame independence for any four general net elements :math:`pqrs`, and transfers the entire construction to a sheaf (*Bündel*) of rays and planes.
* **Three-Dimensional Spatial Coordinates & Reciprocity (pp. 182–187):** Fixes five points :math:`abcde` (no four coplanar) and their polar-reciprocal planes :math:`ABCDE` (:doc:`§ 11 <../sec_11/index>`, conclusion; :doc:`§ 12 <../sec_12/index>`), defining four homogeneous rational coordinates :math:`(x_1, x_2, x_3, x_4)` for points and :math:`(u_1, u_2, u_3, u_4)` for planes. Verifies the spatial incidence equation :math:`x_1 u_1 + x_2 u_2 + x_3 u_3 + x_4 u_4 = 0`, proves closure of the Möbius spatial net under all graphic constructions via :math:`3\times 3` cofactor determinants, expresses spatial cross-ratios via :math:`4\times 4` determinants :math:`xy(pqrs) = \frac{(xypr)(xyqs)}{(xyqr)(xyps)}`, and proves that any five general elements :math:`pqrsx` generate the identical net.

Logical Role in the Treatise
----------------------------

:doc:`§ 22 <../sec_22/index>` completes the purely rational coordinatization of projective space over :math:`\mathbb{Q}` from synthetic foundations alone. Its algebraic incidence and determinant cross-ratio formulas provide the exact analytical machinery that :doc:`§ 23 <../sec_23/index>` immediately generalizes from rational nets to the full real continuum :math:`\mathbb{R}\mathbb{P}^3`.
