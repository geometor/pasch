:layout: book
:type: summary
:title: Summary: § 21. Cross-Ratios
:nav_title: Summary
:canonical_id: § 21 (Summary)
:breadcrumb_title: Summary
:order: 23
:excerpt: Introduces numerical indices and projective cross-ratios directly from harmonic nets (following von Staudt and Möbius), proving the algebraic identities, permutation laws, and order-sign criterion of cross-ratios.
:folios: 0174, 0175, 0176, 0177, 0178, 0179, 0180, 0181, 0182, 0183, 0184, 0185, 0186
:page: 164–176
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_21-summary:
.. _pasch-sec_21-summary:
.. _pasch-sec-21-summary:

Summary: § 21. Cross-Ratios
===========================

.. rubric:: Analytical Summary — Algebra of Throws, Harmonic Nets & Numerical Cross-Ratios — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 21 (pp. 164–176)

In :doc:`§ 21 <../sec_21/index>`, :person:`Pasch <pasch>` bridges pure synthetic projective geometry and arithmetic by constructing numerical **indices** and **cross-ratios** (*Doppelverhältnisse*) directly from the projective equivalence and :term:`harmonic <harmonisches-gebilde>` net constructions of :doc:`§ 15 <../sec_15/index>` and :doc:`§ 16 <../sec_16/index>`, without appealing to metric length or congruence.

Key Developments
----------------

* **Epistemological Place of Number in Geometry (p. 164):** Opens by distinguishing the autonomous conceptual domain of pure arithmetic/analysis from geometry, which incorporates numerical concepts not only via metric counting of congruent segments (:doc:`§ 13 <../sec_13/index>`, Axiom IV) but also projectively by counting repeated harmonic/equivalence steps in one-dimensional primitive forms.
* **Two-Sided Integer Nets & Indices (pp. 164–169):** Extends the one-sided net :math:`ua_0a_1a_2\ldots` of :doc:`§ 15 <../sec_15/index>` to negative integers :math:`a_{-1}, a_{-2}, \ldots`, proves that every element :math:`p \neq u` is bracketed between :math:`a_n` and :math:`a_{n+1}`, and defines the integer index :math:`\overset{u}{\operatorname{ind}}\binom{pq}{\alpha\beta}`. Establishes equivalence invariance, sign antisymmetry under pair reversal, the Chasles-type additive identity :math:`\overset{u}{\operatorname{ind}}\binom{pq}{\alpha\beta} + \overset{u}{\operatorname{ind}}\binom{qr}{\alpha\beta} + \overset{u}{\operatorname{ind}}\binom{rp}{\alpha\beta} = 0`, and the multiplicative chain rule.
* **Extension to All Finite Rational Indices (pp. 169–171):** Proves that for any two pairs admitting indices relative to a common auxiliary unit pair :math:`ab`, there exists a common refinement pair :math:`a'b'`, rendering the ratio :math:`\overset{u}{\operatorname{ind}}\binom{rs}{ab} : \overset{u}{\operatorname{ind}}\binom{pq}{ab}` independent of :math:`ab`. This defines :math:`\overset{u}{\operatorname{ind}}\binom{rs}{pq}` across all finite rationals while preserving every additive, multiplicative, and equivalence law.
* **Projective Cross-Ratios & Change of Frame (pp. 171–174):** Specializes to :math:`\overset{abc}{\operatorname{ind}} p = \overset{a}{\operatorname{ind}}\binom{bp}{bc}`, notes its invariance under the Klein four-group permutations (:math:`abcp, pcba, cpab, bapc`), characterizes :term:`harmonic tetrads <harmonisches-gebilde>` by :math:`\overset{abc}{\operatorname{ind}} p = -1`, and derives the projective transformation formula
  :math:`\overset{pqr}{\operatorname{ind}} s = \frac{(abcp) - (abcr)}{(abcq) - (abcr)}\frac{(abcq) - (abcs)}{(abcp) - (abcs)}`,
  explaining the Euclidean origin of the term *cross-ratio* (*Doppelverhältniss*) as a quotient of two division ratios (with :math:`a` at the absolute point of :doc:`§ 19 <../sec_19/index>`). *(Folio ``0183``, p. 173, introducing the parenthesis notation ``(abcd)`` and the six permutation values, awaits manual witness review.)*
* **Order-Sign Criterion, Degenerate Values & Net Density (pp. 174–176):** Proves that :math:`(abcd) < 0` if and only if the pairs :math:`ab` and :math:`cd` are :term:`mutually separated <getrennte-paare>`, adjoins :math:`0, 1, \infty` for coinciding elements so that :math:`(abca) = \infty`, proves that any three distinct net elements generate the exact same rational net, and demonstrates **density**: between any two proper points :math:`e, f` on a line, there lie proper points of any net :math:`abc`, with order of indices strictly matching linear :term:`betweenness <zwischen>` whenever :math:`a \notin ef`.

Logical Role in the Treatise
----------------------------

This section supplies the complete projective arithmetic of rational throws required to construct homogeneous projective coordinates in :doc:`§ 22 <../sec_22/index>` and to analyze the passage from countable rational nets to the real continuum in :doc:`§ 23 <../sec_23/index>`. Its order-sign criterion and density theorem directly prepare the analytic proof of the completeness theorem deferred at the end of :doc:`§ 15 <../sec_15/index>`.
