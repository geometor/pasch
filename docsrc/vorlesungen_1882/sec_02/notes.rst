:layout: book
:type: notes
:title: Critical Notes: § 2. On Planes
:nav_title: Notes
:canonical_id: § 2 (Notes)
:breadcrumb_title: Notes
:order: 4
:excerpt: Introduces bounded planar surfaces and the four planar nuclear axioms—culminating in Pasch’s Axiom (IV. Grundsatz, p. 21)—and proves that a transversal enters and exits a triangle through strictly two open sides, dividing every plane into two half-planes.
:folios: 0030, 0031, 0032, 0033, 0034, 0035, 0036
:page: 20–26
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_02-notes:
.. _pasch-sec_02-notes:
.. _pasch-sec-02-notes:
.. _pasch-sec-2-notes:
.. _pasch-unit-2-notes:

Critical Notes: § 2. On Planes
==============================

.. rubric:: Philological & Historical Notes — Planar Surfaces & Pasch’s Planar Separation Axiom — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 2 (pp. 20–26)

Textual Apparatus, Blocked Folios & 1882 Print Emendations
----------------------------------------------------------

* **Archival Blocked Folios in § 2**: The opening two pages of § 2 triggered automated recitation-filter blocks during initial capture and remain untranscribed in the German track pending manual review:

  * **Folio ``0030`` (p. 20)**: Concludes :doc:`§ 1 <../sec_01/index>` (top 4 lines) and opens § 2, introducing bounded planar surfaces (*ebene Fläche*) and Axioms I–III (*I.–III. Grundsatz*). Note a historical typographical inconsistency in the 1882 print of *III. Grundsatz*: the protasis names the two planar surfaces ``P, P'`` while the apodosis writes ``E`` and ``E'``.
  * **Folio ``0031`` (p. 21)**: Introduces **Pasch's Axiom** (*IV. Grundsatz*) with **Fig. 5** (``0031.g1.png`` — triangle :math:`ABC` with :math:`F` on :math:`AB`, interior point :math:`E`, exterior point :math:`D`, and exit point :math:`G` on :math:`AC`), its reformulation, and **1. Theorem** (*1. Lehrsatz*) with proof. In the Internet Archive bitonal scan of Fig. 5, the thin diagonal strokes :math:`AC`, :math:`BC`, and :math:`DFEG` suffer thresholding dropouts while base :math:`AB` and all vertex labels remain intact (flagged for GDZ grayscale check during SVG calibration).

* **1882 Printer's Slips in Theorem 12 (p. 26, Folio ``0036``)**: In the proof of **12. Theorem**, the 1882 Teubner print contains two unmistakable letter-slips preserved diplomatically in the German track and emended for mathematical clarity in the English track:

  1. Line 16 prints ``die Gerade AC von BD zwischen A' und C`` — mathematically :math:`A'C`, since :math:`M` lies between :math:`A'` and :math:`C` (by Theorem 10 applied to :math:`\triangle AA'C` and line :math:`BD`).
  2. Line 21 prints ``so hat sie auch mit der Strecke A'M keinen Punkt gemein (10)`` — mathematically :math:`A'B`, the third side of :math:`\triangle A'BM`, from which Theorem 10 on :math:`\triangle AA'B` forces :math:`CD` to meet :math:`AB` between :math:`A` and :math:`B`.

* **Exact 1882 Theorem Numbering**: Note that **10. Theorem** (p. 25, Fig. 6) is the plane-and-line reformulation of *IV. Axiom*, while **11. Theorem** (p. 25, Fig. 7) establishes exclusivity—that no straight line can meet all three open sides of a triangle—which directly supplies the transitivity of half-plane separation in :doc:`§ 3 <../sec_03/index>`.
* **1882 Orthography**: Preserved pre-1901 German spellings across folios ``0032``–``0036`` include *nöthigenfalls*, *In Folge dessen*, *ausserhalb*, *mit einander*, *von einander*, *Ueberhaupt*, *existirt*, *in der That*, *heisst*, *theils*, *Construction*, *ergiebt*, and *anschliessen*.

Closing Euclid's Order Gaps & Constructive Verification
-------------------------------------------------------

* **Closing :ref:`Euclid I.16 <euclid:i.16>` and :ref:`Euclid I.21 <euclid:i.21>` (`geometor.pasch.order`)**:

  * In :ref:`Euclid I.16 <euclid:i.16>` (*Exterior Angle Theorem*, ``geometor/euclid`` & ``geometor/elements``), :person:`Euclid <euclid>` bisects :math:`AC` at :math:`E`, doubles :math:`BE` to :math:`F`, and assumes from the diagram that :math:`F` lies inside exterior angle :math:`\angle ACD`. In ``geometor.pasch.order``, ``demonstrate_euclid_i16_pasch_gap()`` applies :person:`Pasch <pasch>`'s :term:`IV. Axiom <pasch-grundsatz>` to :math:`\triangle ABD` and transversal :math:`CF`: since :math:`B\text{--}C\text{--}D` on side :math:`BD` while :math:`CF` meets :math:`BF` at :math:`F` beyond :math:`E`, ray :math:`CF` is forced to pierce crossbar :math:`AD` internally at :math:`K` (:math:`A\text{--}K\text{--}D`).
  * In :ref:`Euclid I.21 <euclid:i.21>`, given an interior point :math:`D` of :math:`\triangle ABC`, Euclid writes "let :math:`BD` be drawn through to :math:`E` [on :math:`AC`]" without proof. ``demonstrate_euclid_i21_pasch_gap()`` draws :math:`CD` meeting :math:`AB` at :math:`M` (:math:`A\text{--}M\text{--}B`, :math:`C\text{--}D\text{--}M`) and applies *IV. Axiom* to sub-triangle :math:`\triangle AMC`: since :math:`BD` enters open side :math:`CM` at :math:`D` and meets :math:`AM` externally at :math:`B`, it **must** exit open side :math:`AC` at :math:`E` (:math:`A\text{--}E\text{--}C`).
  * ``demonstrate_pasch_axiom(model, A, B, C, line_P, line_Q)`` audits *IV. Axiom* and **10.–11. Theorems** symbolically via exact half-plane orientations :math:`\operatorname{orient}(P, Q, V) \in \{-1, 0, +1\}` and verifies that any vertex-free transversal intersects either 0 or exactly 2 open sides of :math:`\triangle ABC`.

* **Historical Reception (Hilbert, Tarski, Hoenen)**:

  * :person:`David Hilbert <hilbert>` adopted Pasch's *IV. Axiom* verbatim as Axiom **II 4** (originally II 5 in 1899) of :cite:`*Grundlagen der Geometrie* <hilbert:1899>` (``geometor/hilbert``), crediting Pasch as the first to investigate order axioms systematically.
  * :person:`Alfred Tarski <tarski>` reformulated Pasch's principle as an elementary first-order inner/outer axiom in his decidable axiomatization of Euclidean geometry (:cite:`1959 <tarski:1959>`).
  * In ``geometor/hoenen`` (:cite:`*De Noetica Geometriae*, 1954, Cap. IV–V <hoenen:1954>`), :person:`Fr. Petrus Hoenen, S.J. <hoenen>` praises Pasch for exposing the tacit separation steps in :ref:`Euclid I.16 <euclid:i.16>` and planar triangles, while arguing against Pasch's empiricism that the grasp of :term:`Stammsätze <stammsaetze>` rests on intellectual abstraction (*judicium per phantasma*) rather than physical induction.

Primary witness: Moritz Pasch, *Vorlesungen über neuere Geometrie* (Leipzig: Druck und Verlag von B. G. Teubner, 1882; Internet Archive `vorlesungenubern028832mbp <https://archive.org/details/vorlesungenubern028832mbp>`__, supplemented for pp. 4–5 by GDZ SUB Göttingen `PPN577825054 <https://gdz.sub.uni-goettingen.de/id/PPN577825054>`__).

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0030``–``0036`` (pp. 20–26) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/pasch/tree/main/resources/vorlesungen_1882/folios>`_ · `Edit this unit <https://github.com/geometor/pasch/tree/main/docsrc/vorlesungen_1882/sec_02>`_.
