:layout: book
:type: notes
:title: Critical Notes: § 21. Cross-Ratios
:nav_title: Notes
:canonical_id: § 21 (Notes)
:breadcrumb_title: Notes
:order: 23
:excerpt: Introduces numerical indices and projective cross-ratios directly from harmonic nets (following von Staudt and Möbius), proving the algebraic identities, permutation laws, and order-sign criterion of cross-ratios.
:folios: 0174, 0175, 0176, 0177, 0178, 0179, 0180, 0181, 0182, 0183, 0184, 0185, 0186
:page: 164–176
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_21-notes:
.. _pasch-sec_21-notes:
.. _pasch-sec-21-notes:

Critical Notes: § 21. Cross-Ratios
==================================

.. rubric:: Philological & Historical Notes — Algebra of Throws, Harmonic Nets & Numerical Cross-Ratios — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 21 (pp. 164–176)

Historical & Mathematical Lineage
---------------------------------

* **From von Staudt’s Algebra of Throws to Pasch’s Equivalence Indices:** Where :person:`Karl Georg Christian von Staudt <staudt>` constructed an intrinsic calculus of projective throws (*Würfe*) in his *Beiträge zur Geometrie der Lage* (:cite:`1857 <staudt:1857>`) and :person:`August Ferdinand Möbius <mobius>` pioneered harmonic nets in *Der barycentrische Calcul* (:cite:`1827 <mobius:1827>`), :person:`Pasch <pasch>` streamlines the introduction of numerical cross-ratios by building directly on the projective equivalence of point pairs relative to a limit element :math:`u` (developed in :doc:`§ 15 <../sec_15/index>` and :doc:`§ 16 <../sec_16/index>`). As Pasch discloses in the opening footnote of :doc:`§ 22 <../sec_22/index>`, the substance of §§ 21–22 originated in his Giessen winter semester lectures of 1873/74.
* **Autonomous Arithmetic vs. Non-Autonomous Geometry:** Pasch’s opening philosophical distinction (p. 164) — that arithmetic/analysis forms a self-contained conceptual domain whereas geometry draws upon number concepts — reflects his empirical foundationalism and directly anticipates the arithmetization debates of :person:`David Hilbert <hilbert>` (:cite:`1899 <hilbert:1899>`, Chapter III, *Streckenrechnung*) and :person:`Oswald Veblen <veblen>` & Young (:cite:`1910 <veblen:1910>`), as well as the epistemological analysis of geometric measurement in :person:`Peter Hoenen <hoenen>` (:cite:`1954 <hoenen:1954>`).
* **Cross-Ratio Notation & Sign Convention:** Note that Pasch writes :math:`(abcp) = \overset{abc}{\operatorname{ind}} p = \overset{a}{\operatorname{ind}}\binom{bp}{bc}`, which in terms of Euclidean signed segments (with :math:`a` at infinity) yields :math:`(p_1p_2p_3p_4) = \frac{(x_1 - x_3)(x_2 - x_4)}{(x_2 - x_3)(x_1 - x_4)}`, placing the limit element first (:math:`\infty`), the zero element second (:math:`0`), and the unit element third (:math:`1`). Under this ordering, :math:`(abcd) < 0` characterizes :term:`mutually separated pairs <getrennte-paare>` :math:`ab` and :math:`cd`, and :math:`(abcd) = -1` characterizes :term:`harmonic tetrads <harmonisches-gebilde>`.

Philological & Textual Notes (1882 Leipzig Witness)
---------------------------------------------------

* **Blocked Archival Folio ``0183`` (p. 173):** Folio ``0183`` could not be verbatim-transcribed during initial capture due to an automated safety/recitation filter block (``"transcription_blocked": true``). As documented in ``0183.notes.rst``, printed p. 173 continues the sentence from the foot of p. 172 (*“Ist :math:`d` irgend ein Element, welches in dem beliebigen Netze …”*), introduces the standard parenthesis notation :math:`(abcd)` for the cross-ratio, derives its symmetries under the 24 permutations of four elements grouped into the six cross-ratio values (:math:`\lambda, \frac{1}{\lambda}, 1-\lambda, \frac{1}{1-\lambda}, \frac{\lambda}{\lambda-1}, \frac{\lambda-1}{\lambda}`), and notes the three harmonic values :math:`-1, 2, \frac{1}{2}`. No wording has been fabricated in either the German or English track.
* **1882 Typesetting Slips Silently Emended in the English Track:** Visual inspection of the Leipzig B. G. Teubner scans confirms three minor print misprints preserved diplomatically in the German track but corrected in the English translation for mathematical soundness:
  1. **p. 167 (folio ``0177``):** prints :math:`b_{\lambda+1}b_\lambda` instead of :math:`b_{\lambda-1}b_\lambda` in the chain :math:`a_1a_0, a_0b_1, b_1b_2, \ldots, b_{\lambda-1}b_\lambda`.
  2. **p. 168 (folio ``0178``):** prints :math:`\overset{u}{\operatorname{ind}}\binom{pq}{\alpha\beta} = -\overset{u}{\operatorname{ind}}\binom{pq}{\alpha\beta} = \overset{u}{\operatorname{ind}}\binom{qp}{\beta\alpha}`, where the middle term inadvertently repeats :math:`\alpha\beta` instead of :math:`\beta\alpha` (corrected by Pasch himself on p. 170).
  3. **p. 168 (folio ``0178``, bottom display):** prints :math:`\overset{u}{\operatorname{ind}}\binom{pr}{\alpha\beta} = \overset{u}{\operatorname{ind}}\binom{pr}{\alpha\beta} + \overset{u}{\operatorname{ind}}\binom{rq}{\alpha\beta}`, where the left-hand numerator mistakenly prints :math:`pr` instead of :math:`pq` (printed correctly on p. 170).
* **1882 Orthography & Conventions:** Retains pre-1901 German spellings throughout the Leipzig witness (*Verhältniss*, *Doppelverhältniss*, *selbstständige*, *eigenthümliche*, *giebt*, *citirten*, *cyklisch*, *existiren*, *Theilungsverhältniss*). Footnote ``[#f0181_1]`` (p. 171) explicitly flags that the surjectivity of the rational index onto finite rational values holds subject to the empirical-construction limits examined in :doc:`§ 23 <../sec_23/index>`.
* **Archival Figure:** Contains one unnumbered inline line diagram on p. 165 (``0175.g1.png``) depicting the two-sided net elements :math:`a_{-2}, a_{-1}, a_0, a_1, a_2` together with the limit element :math:`u`.

Primary witness: Moritz Pasch, *Vorlesungen über neuere Geometrie* (Leipzig: Druck und Verlag von B. G. Teubner, 1882; Internet Archive `vorlesungenubern028832mbp <https://archive.org/details/vorlesungenubern028832mbp>`__, supplemented for pp. 4–5 by GDZ SUB Göttingen `PPN577825054 <https://gdz.sub.uni-goettingen.de/id/PPN577825054>`__).

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0174``–``0186`` (pp. 164–176) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/pasch/tree/main/resources/vorlesungen_1882/folios>`_ · `Edit this unit <https://github.com/geometor/pasch/tree/main/docsrc/vorlesungen_1882/sec_21>`_.
