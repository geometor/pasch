:layout: book
:type: summary
:title: Summary: § 20. The Absolute Polar Systems
:nav_title: Summary
:canonical_id: § 20 (Summary)
:breadcrumb_title: Summary
:order: 22
:excerpt: Synthesizes Cayley and Klein’s projective metric viewpoint through the spatial absolute polar system, unifying Euclidean, hyperbolic (Gauss-Lobachevsky), and elliptic (Riemann) geometries under one projective framework.
:folios: 0165, 0166, 0167, 0168, 0169, 0170, 0171, 0172, 0173, 0174
:page: 155–164
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_20-summary:
.. _pasch-sec_20-summary:
.. _pasch-sec-20-summary:

Summary: § 20. The Absolute Polar Systems
=========================================

.. rubric:: Analytical Summary — Euclidean, Hyperbolic (Gauss) & Elliptic (Riemann) Geometries — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 20 (pp. 155–164)

In § 20, :person:`Moritz Pasch <pasch>` unites metric congruence with projective polarity by constructing the **absolute polar system** in the plane, in the sheaf of rays at a proper point, and in full three-dimensional space—in both Euclidean (degenerate) and non-Euclidean (non-degenerate ordinary polar system) forms—proves the absolute theorems of spatial perpendicularity and rigid motions, and derives the classical **triangle angle-sum trichotomy** (Euclidean, Gaussian/hyperbolic, and Riemannian/elliptic) purely from projective separation of pairs in the absolute involution.

Key Results & Structure
-----------------------

* **Planar Absolute Polar System: Euclidean vs. Non-Euclidean (pp. 155–156, Folios ``0165``–``0166``, Fig. 64):**
  In a Euclidean plane :math:`E`, all proper points share a single improper **absolute straight line** :math:`e` (the line at infinity) bearing a single fixed-point-free **absolute involution** of orthogonal directions, independent of the base vertex (Fig. 64). In a non-Euclidean plane :math:`E`, distinct proper points have distinct absolute polars, and assigning four general proper points :math:`ABCD` to their absolute polars :math:`abcd` defines a unique, base-independent **absolute polar reciprocity** (an ordinary planar polar system).
* **Spatial Perpendicularity & Absolute Poles of Planes (pp. 156–157, Folios ``0166``–``0167``, Fig. 65):**
  Working neutrally without assuming Euclidean parallels, Pasch proves that all lines perpendicular to a line :math:`e` at :math:`P` form a unique normal plane :math:`E`, and that two perpendiculars :math:`e, e'` to the same plane :math:`E` are coplanar (:ref:`Euclid XI.6 <euclid:xi.6>`, stripping away its Euclidean parallelism claim so it holds in absolute geometry). Hence all normals to a proper plane :math:`E` concur at a single improper **absolute pole** of :math:`E`, orthogonal planes are characterized symmetrically by containing each other's absolute poles, and pairs of orthogonal planes through a proper axis :math:`g` form a fixed-point-free **absolute involution**.
* **Congruence in the Axial Pencil & Factorization of Spatial Motions (pp. 157–159, Folios ``0167``–``0169``, Fig. 66):**
  Proves that normal plane sections of a pencil of planes along :math:`g` are congruent (via reflection across the perpendicular midplane :math:`MNO`, Fig. 66), defines spatial **translation** along :math:`g`, classifies direct vs. inverse congruences of coaxial pencils of planes, establishes unique spatial **rotations** about an axis :math:`g`, and concludes that every translation reduces to two rotations and **every spatial congruence reduces to one translation and two rotations**.
* **Centric & Spatial Absolute Polar Systems (pp. 159–162, Folios ``0169``–``0172``):**
  Constructs the **absolute polar system of a proper point** :math:`P` (associating each ray with its normal plane in the sheaf :math:`P`), the **absolute polar plane** of :math:`P`, and the **absolute polar line** of a proper line :math:`g`. Passing to space via five general proper points :math:`ABCDE`, Pasch shows that in **Euclidean geometry** all proper points share a single improper **absolute plane** carrying a planar polar system (cut out from the sheaf polarity of any proper point :math:`A`), whereas in **non-Euclidean geometry** the pairs :math:`Aa, Bb, Cc, Dd, Ee` generate a unique three-dimensional ordinary **absolute polar system** (explicitly not a null system). In both geometries, **every congruence leaves the absolute polar system invariant**.
* **Projective Proof of the Triangle Angle-Sum Trichotomy (pp. 162–164, Folios ``0172``–``0174``, Fig. 67):**
  Using Theorem 13 of :doc:`§ 19 <../sec_19/index>` to pick an interior altitude :math:`Aa` of triangle :math:`ABC`, Pasch executes half-turns about the midpoints of :math:`AB` and :math:`AC` to transport the base angles alongside the perpendicular :math:`DAD'` at :math:`A` (Fig. 67). Because :math:`AB` is separated by :math:`Mb`, duality transfers separation to :math:`df` and :math:`eB` on :math:`BC`, forcing the half-ray :math:`AE` strictly between :math:`AD` and :math:`AF`. The three geometries then emerge immediately from the nature of the absolute involution on :math:`BC`:
  1. **Euclidean (parabolic):** :math:`d = e`, so :math:`AE = AD` and :math:`AE' = AD'` — the angle sum equals a straight angle.
  2. **Gaussian (hyperbolic):** pairs :math:`ad` and :math:`Bf` are *unseparated* (hyperbolic involution with real improper double points), placing :math:`AE` between :math:`Aa` and :math:`AD` — the angle sum is *less* than a straight angle.
  3. **Riemannian (elliptic):** pairs :math:`ad` and :math:`Bf` are *separated* (elliptic involution with no double points), placing :math:`AE` between :math:`AD` and :math:`Aa'` — the angle sum is *greater* than a straight angle.

Logical Dependencies
--------------------

* **Prerequisites:** Planar and spatial reciprocities, polar systems, and null systems in :doc:`§ 18 <../sec_18/index>`; involution separation criteria in :doc:`§ 16 <../sec_16/index>`; absolute points/involutions, absolute polars, orthogonal ray involutions, and the interior altitude-foot theorem (Theorem 13) in :doc:`§ 19 <../sec_19/index>`.
* **Downstream Role:** Completes Pasch’s purely synthetic unification of Euclidean and non-Euclidean metric geometry prior to numerical cross-ratios (:doc:`§ 21 <../sec_21/index>`) and coordinates (:doc:`§ 22 <../sec_22/index>`); the exact angle-sum configuration of Fig. 67 returns at the climax of the treatise in :doc:`§ 23 <../sec_23/index>` (pp. 200–201, Fig. 69), where Pasch interprets the cross-ratio :math:`A(BDaE)` empirically as lying in an interval around zero rather than being forced identically to zero.
