:layout: book
:type: notes
:title: Critical Notes: § 1. On the Straight Line
:nav_title: Notes
:canonical_id: § 1 (Notes)
:breadcrumb_title: Notes
:order: 3
:excerpt: Establishes the eight nuclear axioms (Grundsätze I–VIII) of bounded straight segments and linear betweenness, derives the prolonged straight line, ray separation, four-point order, and examines the empirical limits of geometric observation.
:folios: 0014, 0015, 0016, 0017, 0018, 0019, 0020, 0021, 0022, 0023, 0024, 0025, 0026, 0027, 0028, 0029, 0030
:page: 4–20
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_01-notes:
.. _pasch-sec_01-notes:
.. _pasch-sec-01-notes:
.. _pasch-sec-1-notes:
.. _pasch-unit-1-notes:

Critical Notes: § 1. On the Straight Line
=========================================

.. rubric:: Philological & Historical Notes — Bounded Straight Segments & Linear Betweenness Axioms — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 1 (pp. 4–20)

Textual Apparatus, Witness Status & Blocked Folios
--------------------------------------------------

* **Dual Print Witness (GDZ + IA)**: Folios ``0014``–``0015`` (pp. 4–5) are transcribed from GDZ SUB Göttingen (`PPN577825054`), while folios ``0016``–``0030`` (pp. 6–20) derive from Internet Archive (`vorlesungenubern028832mbp`).
* **1882 Typographical Emendation (p. 9, Folio ``0019``)**: Near the foot of p. 9 (right before Theorem 6), the 1882 Teubner print literally reads ``ebenso B nicht zwischen A und C (II).``—a printer's slip for Axiom **III** (asymmetry of betweenness, whereas Axiom II asserts interior density). The German track preserves ``(II)`` diplomatically; the English track supplies the mathematically intended reference ``(III)``.
* **Folio ``0021`` (p. 11) Completeness Note**: The bottom half of p. 11 (following Theorem 15 and containing the remark on Theorem 15, Theorem 16 with proof, Pasch's summary reduction of Axioms I–VIII to Theorems 4–12, and the enunciation of Theorem 17) is visually verified directly from the unblocked scan ``0021.png`` and translated in full in the English track so that Theorem 17's proof on p. 12 connects cleanly to its enunciation.
* **Archival Blocked Folios in § 1**: Five folios in this section triggered automated recitation-filter blocks during initial capture and remain untranscribed in the German track pending manual review (all figures cropped and verified):

  * **Folio ``0024`` (p. 14)**: Proof of cyclic symmetry *g)*, derivation of *f)* from *a, b, e*, further cyclic separation propositions *h)*–*l)*, and the axiomatic reduction of *a)*–*l)* to the four statements *a, b, e, k*.
  * **Folio ``0025`` (p. 15)**: Definition 4 transferring :term:`separated pairs <getrennte-paare>` back to points on a straight line, proof of **19. Theorem** (trichotomy of separation among four collinear points), and opening of **20. Theorem** (existence of a fourth point separating two given points with a third).
  * **Folio ``0027`` (p. 17)**: Critique of :ref:`Euclid I.Def.1 <euclid:i.def.1>`, :ref:`Euclid I.Def.2 <euclid:i.def.2>`, and :ref:`Euclid I.Def.4 <euclid:i.def.4>`, empirical origin of the axioms (with a printed footnote citing Hermann von Helmholtz's *Populäre wissenschaftliche Vorträge*, Heft 3, Braunschweig 1876), and the domain-of-validity reservations on Axioms I and VI.
  * **Folio ``0029`` (p. 19)**: Thought experiment of an observer restricted to a small neighborhood on a closed curve (**Fig. 3**, ``0029.g1.png``) and application to whether opposite sides :math:`AB` and :math:`CD` of a quadrilateral made of congruent triangles :math:`ABC` and :math:`CDA` can meet (**Fig. 4**, ``0029.g2.png``).
  * **Folio ``0030`` (p. 20, top 4 lines)**: Concludes § 1's discussion of bounded observational neighborhoods before opening :doc:`§ 2 <../sec_02/index>`.

* **1882 Orthography & Footnote Citations**: Preserved pre-1901 spellings include *Theil*, *sämmtliche*, *Formulirung*, *Lehrsätze*, *Grundsätze*, *giebt*, *Eigenthümlichkeit*, *Uebertragung*, *abgeleitete*, *schliesslich*, *verhältnissmässig*, and *definirt*. Footnote ``[#f0028_3]`` cites Bernhard Riemann's *Habilitationsvortrag* (*Gesammelte Werke*, p. 266) and :person:`Felix Klein <klein>`'s non-Euclidean memoirs in *Mathematische Annalen* (:cite:`Vol. 4, 1871 <klein:1871>`; :cite:`Vol. 6, 1873 <klein:1873>`).

Axiomatic Lineage & Cross-Corpus Connections
--------------------------------------------

* **Direct Lineage to Hilbert Group II (1899)**: Seventeen years after Pasch's *Vorlesungen*, :person:`David Hilbert <hilbert>` (:cite:`*Grundlagen der Geometrie* § 3 <hilbert:1899>`, ``geometor/hilbert``) distilled Pasch's *Grundsätze* I–VIII (and Pasch's own p. 11 reduction to Theorems 4–9 and 12) into his Group II linear order axioms: II 1 (symmetry and collinearity), II 2 (interior density and prolongation), and II 3 (at most one of three collinear points lies between the other two). In 1902, E. H. Moore proved that Hilbert's original four-point order axiom (Theorem 4 of the 1899 edition) follows deductively once Pasch's planar axiom (:doc:`§ 2 <../sec_02/index>`) is assumed.
* **Cyclic Separation & Projective Order**: Pasch's four-point separation calculus (propositions *a)*–*l)* and Theorems 19–23) laid the axiomatic foundation for :person:`Giovanni Vailati <vailati>`'s autonomous axioms of cyclic separation (:cite:`1895 <vailati:1895>`), :person:`Oswald Veblen <veblen>`'s order axioms (:cite:`1910 <veblen:1910>`), and :person:`Bertrand Russell <russell>`'s relational analysis of serial vs. cyclic order (:cite:`1903 <russell:1903>`).
* **Why Spherical Geometry Fails Axioms III & VI**: On a sphere (Riemannian elliptic geometry, explicitly flagged by Pasch in footnote ``[#f0028_3]`` and Fig. 3), great-circle segments prolonged sufficiently far return to their starting point, so :math:`C` can lie between :math:`A` and :math:`B` along one arc while :math:`A` lies between :math:`B` and :math:`C` along the complementary arc—violating **Axiom III** and breaking :person:`Euclid <euclid>`'s classical proof of the Exterior Angle Theorem (:ref:`Euclid I.16 <euclid:i.16>`, ``geometor/euclid``).
* **Exact Symbolic Implementation (`geometor.pasch.order`)**: In ``geometor.pasch.order``, ``is_collinear(A, B, C)`` checks exact collinearity via ``zero_test`` on the :math:`2 \times 2` determinant, ``is_between(A, B, C)`` verifies collinearity together with strict positivity of the inner product :math:`\overrightarrow{AC} \cdot \overrightarrow{CB} > 0` via ``exact_sign`` over SymPy rationals and quadratic radicals, and ``pair_separates(A, B, C, D)`` tests cyclic pair separation ``AB // CD`` via strict negativity of the projective cross-ratio :math:`(A, B; C, D) < 0`.

Primary witness: Moritz Pasch, *Vorlesungen über neuere Geometrie* (Leipzig: Druck und Verlag von B. G. Teubner, 1882; Internet Archive `vorlesungenubern028832mbp <https://archive.org/details/vorlesungenubern028832mbp>`__, supplemented for pp. 4–5 by GDZ SUB Göttingen `PPN577825054 <https://gdz.sub.uni-goettingen.de/id/PPN577825054>`__).

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0014``–``0030`` (pp. 4–20) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/pasch/tree/main/resources/vorlesungen_1882/folios>`_ · `Edit this unit <https://github.com/geometor/pasch/tree/main/docsrc/vorlesungen_1882/sec_01>`_.
