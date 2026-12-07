:layout: book
:type: notes
:title: Critical Notes: § 15. Derivation of Certain Graphic Theorems
:nav_title: Notes
:canonical_id: § 15 (Notes)
:breadcrumb_title: Notes
:order: 17
:excerpt: Derives key projective graphic theorems—including Möbius’s harmonic net density, Pappus’s hexagon configuration, and the invariance of projectivities—combining order and congruence axioms before ascending to general projectivity.
:folios: 0128, 0129, 0130, 0131, 0132, 0133, 0134, 0135, 0136, 0137
:page: 118–127
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_15-notes:
.. _pasch-sec_15-notes:
.. _pasch-sec-15-notes:

Critical Notes: § 15. Derivation of Certain Graphic Theorems
============================================================

.. rubric:: Philological & Historical Notes — Harmonic Nets, Continuity Density & Pappus-Pascal Theorems — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 15 (pp. 118–127)

Philological & Textual Notes
----------------------------

- **1882 Print Errata & Textual Details:**
  - On p. 119 (folio ``0129``, line 23), the 1882 print reads ``des Netzes AB_0P_1`` for the net on the auxiliary line :math:`B_0\alpha`. Inspection of **Fig. 42** (``0129.g1.png``) confirms that the collinear points on that auxiliary line are :math:`\alpha, B_0, P_1, P_n`, which project from :math:`\beta` onto :math:`A, B_0, B_1, B_n` on :math:`f` (and from :math:`\gamma` onto :math:`A, B_0, C_1, C_n`); thus the limit point is :math:`\alpha`, not :math:`A`. The German transcription preserves ``AB_0P_1`` verbatim; the English translation restores :math:`\alpha B_0 P_1` for mathematical fidelity.
  - The printed *Berichtigungen* at the end of the 1882 edition (:doc:`§ 23 <../sec_23/index>`, p. [201]) explicitly notes an erratum in the footnote on p. 119 (``Seite 119, Fussnote``) correcting a compositor typo in ``Calcul`` (rendered cleanly as ``Calcul`` in both tracks).
  - On p. 124 (folio ``0134``, last line), Pasch writes elliptically ``aus einem Punkte A\alpha`` (meaning "from a point on the straight line :math:`A\alpha`"); rendered naturally in English as "from a point on :math:`A\alpha`".
  - Four unnumbered full-width inline diagrams (``0128.g1.png``, ``0133.g1.png``, ``0135.g2.png``, ``0136.g1.png``) and five numbered figures (**Fig. 42**–**Fig. 46**, ``0129.g1.png``, ``0130.g1.png``, ``0130.g2.png``, ``0132.g1.png``, ``0135.g1.png``) appear in this section—nine plates in total. On the original pages, several inline diagrams and figures interrupt sentences mid-clause; in the digital edition each plate sits cleanly at the adjacent paragraph boundary while preserving exact prose continuity.
- **Footnotes & Contemporary Literature (pp. 119, 126–127):** Pasch's four footnotes trace the exact 19th-century debate over the Fundamental Theorem of Projective Geometry: :person:`Möbius <mobius>` (:cite:`1827 <mobius:1827>`), :person:`von Staudt <staudt>` (:cite:`1847 <staudt:1847>`, p. 50), :person:`Felix Klein <klein>` (:cite:`1873 <klein:1873>`, *Math. Ann.* 6, 7, 17), :person:`Gaston Darboux <darboux>` (:cite:`1880 <darboux:1880>`, *Math. Ann.* 17, p. 55), alongside Cantor (*Math. Ann.* 5, 1872), Dedekind (*Stetigkeit und irrationale Zahlen*, 1872), Thomae, Reye, and Friedrich Schur (*Math. Ann.* 18, 1881).

Historical & Cross-Corpus Connections
-------------------------------------

- **The Gap in :person:`von Staudt <staudt>`'s *Geometrie der Lage* (:cite:`1847 <staudt:1847>`):** In :ref:`von Staudt, Geometrie der Lage § 9 <staudt:geometrie-sec-09>` (p. 50), von Staudt asserted that a harmonic-preserving bijection of a projective line fixing three points must fix every point, assuming implicitly that a harmonic (Möbius) net is dense on the line. :person:`Felix Klein <klein>` (:cite:`1873 <klein:1873>`) first exposed this topological gap and bridged it via a continuity axiom equivalent to Dedekind completeness; :person:`Darboux <darboux>` (:cite:`1880 <darboux:1880>`) refined the analysis by showing that monotonicity (preservation of separation) plus continuity suffices. Pasch's decisive contribution in § 15 is showing that **Archimedean congruence alone** (Axiom IV of :doc:`§ 13 <../sec_13/index>`) suffices to close von Staudt's gap—without postulating Dedekind continuity or infinite sets of points!
- **Hilbert's *Grundlagen der Geometrie* (:cite:`1899 <hilbert:1899>`):** Pasch's methodological separation between the **Archimedean axiom** (finitary measurement) and **Dedekind/Cantor continuity** directly shaped :person:`David Hilbert <hilbert>`'s Group V Continuity architecture (:ref:`Hilbert § 8 <hilbert:grundlagen-townsend-s8>`, :ref:`Concordance § 8 <hilbert:concordance-sec-08-continuity>`). Likewise, Pasch's construction of **equivalent pairs** (:math:`bc \sim b'c'` for limit point :math:`A`) gives a purely projective realization of one-dimensional vector addition, anticipating the geometric algebra of segments in :ref:`Hilbert Chapter V <hilbert:grundlagen-chapter-5>` and :ref:`Chapter VI <hilbert:grundlagen-chapter-6>` (and Gerhard Hessenberg's later proof (:cite:`1905 <hessenberg:1905>`) that Pappus implies Desargues).
- **Empiricism & the Continuum:** Pasch's refusal on pp. 126–127 to accept an infinitary continuity axiom as a *Grundsatz*—grounding geometry strictly in finitely observable spatial relations—became a touchstone in modern philosophy of geometry, discussed by :person:`Bertrand Russell <russell>` (:cite:`1897 <russell:1897>`, :cite:`1903 <russell:1903>`) and :person:`Peter Hoenen <hoenen>` (:cite:`1954 <hoenen:1954>`, cf. :ref:`Hoenen on Pasch 1882 <hoenen:work-pasch-1882>`). Pasch returns to prove the monotone-sequence principle as an analytic theorem after introducing irrational coordinates in :doc:`§ 23 <../sec_23/index>`.

Primary witness: Moritz Pasch, *Vorlesungen über neuere Geometrie* (Leipzig: Druck und Verlag von B. G. Teubner, 1882; Internet Archive `vorlesungenubern028832mbp <https://archive.org/details/vorlesungenubern028832mbp>`__, supplemented for pp. 4–5 by GDZ SUB Göttingen `PPN577825054 <https://gdz.sub.uni-goettingen.de/id/PPN577825054>`__).

.. container:: provenance-colophon

   **Archival Provenance:** Folios ``0128``–``0137`` (pp. 118–127) · `Inspect witness scans & transcriptions on GitHub <https://github.com/geometor/pasch/tree/main/resources/vorlesungen_1882/folios>`_ · `Edit this unit <https://github.com/geometor/pasch/tree/main/docsrc/vorlesungen_1882/sec_15>`_.
