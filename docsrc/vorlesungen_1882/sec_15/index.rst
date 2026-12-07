:layout: book
:type: section
:title: § 15. Derivation of Certain Graphic Theorems
:nav_title: § 15
:canonical_id: § 15
:breadcrumb_title: § 15
:order: 17
:excerpt: Derives key projective graphic theorems—including Möbius’s harmonic net density, Pappus’s hexagon configuration, and the invariance of projectivities—combining order and congruence axioms before ascending to general projectivity.
:folios: 0128, 0129, 0130, 0131, 0132, 0133, 0134, 0135, 0136, 0137
:page: 118–127
:tracks: English: index | German: de | Summary: summary | Notes: notes
:card_image: 0129.g1.png
:media_style: dark-plate

.. _vorlesungen_1882-sec_15-en:
.. _pasch-sec_15-en:
.. _pasch-sec_15:
.. _pasch-sec-15-en:
.. _pasch-sec-15:

§ 15. Derivation of Certain Graphic Theorems
============================================

.. rubric:: Moritz Pasch — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 15 (pp. 118–127)

We shall first use the theory of congruent figures to complete the nuclear propositions of projective geometry. In doing so, the stipulation must again be maintained according to which all elements entering into the consideration form a single figure.

In a straight line let four proper points :math:`AB_0B_1P` be given, :math:`B_1` between :math:`A` and :math:`P`, and :math:`B_0` between :math:`A` and :math:`B_1`. From :math:`AB_0B_1`, new points :math:`B_2B_3B_4\ldots` are obtained by construction, namely such that :math:`AB_1B_0B_2`, :math:`AB_2B_1B_3`, :math:`AB_3B_2B_4,\ldots` are harmonic forms. Furthermore, let the segment :math:`B_0B_1` be prolonged by the congruent segment :math:`B_1C_2`, this by the congruent segment :math:`C_2C_3`, this by the congruent segment :math:`C_3C_4`, and so on. If :math:`B_2` belongs to the segment :math:`AP` (hence to the segment :math:`B_1P`), then :math:`B_1B_2` is larger than :math:`B_0B_1`, that is, larger than :math:`B_1C_2`, so :math:`AB_2` is larger than :math:`AC_2`. If :math:`B_3` also belongs to the segment :math:`AP` (hence to the segment :math:`B_2P`), then :math:`B_2B_3` is larger than :math:`B_1B_2`, and consequently larger than :math:`C_2C_3`, so :math:`AB_3` is larger than :math:`AC_3`. If :math:`B_4` also belongs to the segment :math:`AP` (hence to the segment :math:`B_3P`), then :math:`B_3B_4` is larger than :math:`B_2B_3`, and consequently larger than :math:`C_3C_4`, so :math:`AB_4` is larger than :math:`AC_4`, and so on. Now there exists (IV. Axiom in § 13) in the series of segments :math:`B_1C_2`, :math:`C_2C_3,\ldots` a definite segment :math:`C_nC_{n+1}` which contains the point :math:`P` (if necessary, :math:`B_1` is to be taken for :math:`C_1`). Consequently there exists in the series of points :math:`B_2B_3B_4\ldots` a definite point :math:`B_{\lambda+1}` which is preceded only by points of the segment :math:`AP`, while it itself does not belong to the segment :math:`AP`; :math:`B_\lambda` then either coincides with :math:`P` or is separated from :math:`B_{\lambda+1}` by :math:`A` and :math:`P`.

.. picture:: 0128.g1.png
   :class: archival-plate
   :alt: Unnumbered inline diagram showing harmonic net points A, B_0, B_1, B_2, B_3, B_4, ..., B_lambda, P, B_{lambda+1} and congruent segment markers C_2 through C_6
   :caption: Harmonic range of points :math:`A, B_0, B_1, \ldots, B_\lambda, P, B_{\lambda+1}` with comparison points :math:`C_2, C_3, \ldots, C_6`.

This consideration can be generalized in such a way that it becomes possible in any straight line. If :math:`AB_0B_1` are arbitrary points in a straight line, then a certain series of points :math:`B_2B_3B_4\ldots` can be obtained from them by construction; namely, :math:`AB_1B_0B_2`, :math:`AB_2B_1B_3`, :math:`AB_3B_2B_4,\ldots` are to be harmonic forms. To such a figure the term net\ [#f0129_1]_ may be applied, and specifically we shall call :math:`B_1` the first point of the net, :math:`B_2` the second, etc., :math:`A` the limit point, and :math:`B_0` the zero point. The net is determined by its limit point, zero point, and first point, so that it will be permissible to speak of the "net :math:`AB_0B_1`". — Since, with :math:`A` excluded, the point :math:`B_1` lies between :math:`B_0` and :math:`B_2`, :math:`B_2` between :math:`B_1` and :math:`B_3`, :math:`B_3` between :math:`B_2` and :math:`B_4`, etc., and consequently :math:`B_1` and :math:`B_2` lie between :math:`B_0` and :math:`B_3`, :math:`B_2` and :math:`B_3` between :math:`B_1` and :math:`B_4`, :math:`B_1B_2B_3` between :math:`B_0` and :math:`B_4`, and in general :math:`B_1B_2\ldots B_{\lambda-1}` between :math:`B_0` and :math:`B_\lambda`, the point :math:`B_\lambda` cannot coincide with any of the points :math:`AB_0B_1\ldots B_{\lambda-1}`. *The points of the net are distinct from the limit point and from one another.*

*If a rectilinear range of points* :math:`AB_0B_1B_\lambda` *is projected onto* :math:`ab_0b_1b_\lambda`, *and* :math:`B_\lambda` *is the* :math:`\lambda^{\text{th}}` *point of the net* :math:`AB_0B_1`, *then* :math:`b_\lambda` *is also the* :math:`\lambda^{\text{th}}` *point of the net* :math:`ab_0b_1`.

.. picture:: 0129.g1.png
   :class: archival-plate
   :alt: Fig. 42 — Projective construction of B_1 and C_1 in a Möbius net from A, B_0, B_n, C_n
   :caption: Fig. 42.

We can apply this when in a straight line :math:`f` three points :math:`AB_0B_n` are given and :math:`B_1` is sought such that :math:`B_n` turns out to be the :math:`n^{\text{th}}` point of the net :math:`AB_0B_1`. Through :math:`A` an arbitrary straight line :math:`g` is drawn, in it the point :math:`\alpha` is taken, and in the straight line :math:`B_0\alpha` the point :math:`P_1` is taken; :math:`P_n` is constructed as the :math:`n^{\text{th}}` point of the net :math:`\alpha B_0P_1`, :math:`B_n` is projected from :math:`P_n` onto :math:`g` to :math:`\beta`, and finally :math:`\beta` is projected from :math:`P_1` onto :math:`f` to :math:`B_1`; :math:`B_1` *is uniquely determined.*

If in the straight line :math:`f` the point :math:`C_n` is also given and :math:`C_1` is sought such that the :math:`n^{\text{th}}` point of the net :math:`AB_0C_1` falls at :math:`C_n`, one projects :math:`C_n` from :math:`P_n` onto :math:`g` to :math:`\gamma`, and :math:`\gamma` from :math:`P_1` onto :math:`f` to :math:`C_1`. One then observes further that :math:`AB_0B_nC_n` project from :math:`P_n` onto :math:`A\alpha\beta\gamma`, and the latter project from :math:`P_1` onto :math:`AB_0B_1C_1`. *Thus if* :math:`AC_n` *are separated by* :math:`B_0B_n`, *then* :math:`AC_1` *are also separated by* :math:`B_0B_1`.

Let four arbitrary points :math:`AB_0B_1P` now be taken in a straight line :math:`f`, with :math:`AB_1` separated by :math:`B_0P`. One can always project them from a proper point :math:`S` onto proper points :math:`ab_0b_1p` in such a way that :math:`b_1` comes to lie between :math:`a` and :math:`p`, and :math:`b_0` between :math:`a` and :math:`b_1`, and then specify the positive integer :math:`n` so that the :math:`n^{\text{th}}` point :math:`b_n` of the net :math:`ab_0b_1` either coincides with :math:`p` or is separated from the :math:`(n+1)^{\text{th}}` point :math:`b_{n+1}` by :math:`a` and :math:`p`. If :math:`b_n` and :math:`b_{n+1}` are projected from :math:`S` onto the straight line :math:`AP` to :math:`B_n` and :math:`B_{n+1}`, then :math:`B_n` is the :math:`n^{\text{th}}` and :math:`B_{n+1}` the :math:`(n+1)^{\text{th}}` point of the net :math:`AB_0B_1`.

.. picture:: 0130.g1.png
   :class: archival-plate
   :alt: Fig. 43 — Central projection from S of points A, B_0, B_1, B_n, P, B_{n+1} on line f onto proper points a, b_0, b_1, b_n, p, b_{n+1}
   :caption: Fig. 43.

*If in a straight line the points* :math:`AB_1` *are separated by* :math:`B_0P`, *then one can specify the positive integer* :math:`n` *such that the* :math:`n^{\text{th}}` *point of the net* :math:`AB_0B_1` *either coincides with* :math:`P` *or is separated from the* :math:`(n+1)^{\text{th}}` *by* :math:`A` *and* :math:`P`. *Then* :math:`B_0B_{n+1}` *are also separated by* :math:`AP`.

This is a graphic theorem in whose proof the concept of congruence has been used. By combining it with other—and specifically only with graphic—theorems, we arrive at the graphic theorems with which we are now still concerned.

.. picture:: 0130.g2.png
   :class: archival-plate
   :alt: Fig. 44 — Construction of the net AB_0B_1 on line f using auxiliary line g and centers P, Q, R
   :caption: Fig. 44.

First, let the construction of the net :math:`AB_0B_1` in the straight line :math:`f` be examined more closely. Through :math:`A` we draw a straight line :math:`g` and take the point :math:`P` arbitrarily in the plane :math:`fg`, outside :math:`f` and :math:`g`. Let :math:`B_0B_1` be projected from :math:`P` onto :math:`g` to :math:`C_0C_1`, let the straight lines :math:`AP` and :math:`B_1C_0` meet in :math:`Q`, and from :math:`Q` let :math:`C_1` be projected onto :math:`f` to :math:`B_2`; then the points :math:`AB_1B_0B_2` are harmonic, so :math:`B_2` is the second point of the net :math:`AB_0B_1`. If :math:`B_2` is projected from :math:`P` onto :math:`g` to :math:`C_2`, and then :math:`C_2` from :math:`Q` onto :math:`f` to :math:`B_3`, then :math:`B_3` is the third point of the net. In general, whenever :math:`B_n`, the :math:`n^{\text{th}}` point of the net :math:`AB_0B_1`, is projected from :math:`P` onto :math:`g` to :math:`C_n`, and then :math:`C_n` from :math:`Q` onto :math:`f` to :math:`B_{n+1}`, :math:`B_{n+1}` is the :math:`(n+1)^{\text{th}}` point.

Let the point of intersection of the straight lines :math:`C_1B_2` and :math:`C_2B_1` be denoted by :math:`R`, and that of the straight lines :math:`f` and :math:`PR` by :math:`M`. Since :math:`AB_2B_1B_3` and :math:`AC_1C_2C_0` are harmonic forms, :math:`B_3` is projected from :math:`R` onto :math:`g` to :math:`C_0`, that is, the straight line :math:`C_0B_3` passes through :math:`R`. Since :math:`AB_1B_2B_0` and :math:`AC_2C_1C_3` are harmonic forms, the straight line :math:`B_0C_3` likewise passes through :math:`R`. Consequently, not only the points :math:`B_1B_2`, but also the points :math:`B_0B_3`, are harmonically separated by :math:`AM`. To the points :math:`B_1B_2A` and :math:`B_0B_3A` belongs the same fourth harmonic point.

To this may be attached the explanation of a more general concept to which that of the net can be reduced. Namely, if :math:`Abcb'c'` are points in a straight line and the same fourth harmonic point :math:`M` belongs to :math:`bc'A` as to :math:`cb'A`, I shall say that the pairs :math:`bc` and :math:`b'c'` are equivalent for the limit point :math:`A`. Here :math:`bcb'c'` are to be distinct from :math:`A`; on the other hand, they need not be distinct from one another, and specifically, when :math:`b'` coincides with :math:`c`, :math:`c` is to be taken for :math:`M`, and likewise :math:`b` when :math:`c'` coincides with :math:`b`. — *If* :math:`bc` *and* :math:`b'c'` *are equivalent for some point, then* :math:`bc'` *are not separated by* :math:`cb'` (§ 11, page 90).

Keeping the limit point fixed, it follows immediately that every pair :math:`bc` is equivalent to itself; if the pairs :math:`bc` and :math:`b'c'` are equivalent, then so too are :math:`b'c'` and :math:`bc`, :math:`cb` and :math:`c'b'`, :math:`bb'` and :math:`cc'`, etc.; and if :math:`b` then coincides with :math:`c`, :math:`b'` cannot be distinct from :math:`c'` either.

The concept of equivalent pairs, like that of the net, can be transferred to pencils of rays and pencils of planes. Both are graphic concepts and self-reciprocal. Whenever they are applicable in one of two perspective figures, they can also be applied to the homologous elements of the other figure.

Let the pairs :math:`bc` and :math:`b'c'` in a straight line :math:`f` be equivalent for the limit point :math:`A`, that is, a point :math:`M` is the fourth harmonic point to :math:`bc'A` and :math:`cb'A` (or :math:`M` is identical with :math:`c` when :math:`b'` falls at :math:`c`, etc.). Through :math:`A` let another straight line :math:`g` be drawn, let the point :math:`P` be taken in the plane :math:`fg` outside :math:`f` and :math:`g`, let :math:`bcb'c'M` be projected from :math:`P` onto :math:`g` to :math:`\beta\gamma\beta'\gamma'\mu`, and finally let the fourth harmonic point to :math:`M\mu P` be denoted by :math:`R`. Then :math:`b\gamma'` and :math:`\beta c'`, and likewise :math:`c\beta'` and :math:`b'\gamma`, must meet in the point :math:`R`. Now if the straight lines :math:`b'\beta` and :math:`c'\gamma` (assuming they are distinct) intersect in :math:`Q`, then the rays :math:`f, g, AR, AQ` are harmonic, and so too are the rays :math:`f, g, AR, AP`, whence :math:`AP` and :math:`AQ` are identical. Accordingly, the straight lines :math:`b'\beta` and :math:`c'\gamma` always have a point :math:`Q` of the straight line :math:`AP` in common.

.. picture:: 0132.g1.png
   :class: archival-plate
   :alt: Fig. 45 — Projective construction of equivalent pairs bc, b'c', b_1c_1, and cd, c'd' with respect to limit point A on line f
   :caption: Fig. 45.

From this it follows first that :math:`Abcb'c'` can be carried by repeated projection to :math:`Ac'b'cb`; namely, :math:`Abcb'c'` are projected from :math:`P` to :math:`A\beta\gamma\beta'\gamma'`, and the latter from :math:`R` to :math:`Ac'b'cb`. *Thus if in a straight line the pairs* :math:`bc` *and* :math:`b'c'` *are equivalent for the limit point* :math:`A`, *and* :math:`bc'` *are separated by* :math:`Ab'`, *then* :math:`bc'` *are also separated by* :math:`Ac`. In addition, we obtain the following construction of the point :math:`c'` when the points :math:`Abcb'` are given in a straight line :math:`f` and the pairs :math:`bc`, :math:`b'c'` are to be equivalent for :math:`A`. Namely, through :math:`A` draw another straight line :math:`g`, take the point :math:`P` arbitrarily in the plane :math:`fg` outside :math:`f` and :math:`g`, project :math:`bc` from :math:`P` onto :math:`g` to :math:`\beta\gamma`, project :math:`\beta` from :math:`b'` onto :math:`AP` to :math:`Q`, and finally project :math:`\gamma` from :math:`Q` onto :math:`f` to :math:`c'`. The point :math:`c'` therefore always exists and is completely determined.

If now in the straight line :math:`f` the points :math:`d` and :math:`d'` are also adjoined such that the pairs :math:`cd` and :math:`c'd'` are likewise equivalent for :math:`A`, then the rays :math:`Pd` and :math:`Qd'` meet on the straight line :math:`g`, say in :math:`\delta`, and consequently the pairs :math:`bd` and :math:`b'd'` are also equivalent. From :math:`P`, :math:`Abcd` are projected to :math:`A\beta\gamma\delta`, and the latter from :math:`Q` to :math:`Ab'c'd'`. *If, therefore, in a straight line the pairs* :math:`bc` *and* :math:`b'c'` *are equivalent for the limit point* :math:`A`, *and likewise the pairs* :math:`cd` *and* :math:`c'd'`, *then so too are the pairs* :math:`bd` *and* :math:`b'd'`; *one can then carry* :math:`Abcd` *by repeated projection to* :math:`Ab'c'd'`, *and if* :math:`bc` *are separated by* :math:`Ad`, *then* :math:`b'c'` *are also separated by* :math:`Ad'`.

*If in a straight line* :math:`f` *the pairs* :math:`bc` *and* :math:`b'c'` *are equivalent for the limit point* :math:`A`, *and likewise the pairs* :math:`bc` *and* :math:`b_1c_1`, *then so too are the pairs* :math:`b'c'` *and* :math:`b_1c_1`. For if one draws an arbitrary straight line :math:`g` through :math:`A`, takes the point :math:`P` in the plane :math:`fg` (outside :math:`f` and :math:`g`), and projects :math:`bc` from :math:`P` onto :math:`g` to :math:`\beta\gamma`, then the rays :math:`b'\beta` and :math:`c'\gamma` meet in a point :math:`Q` of the straight line :math:`AP`, and likewise the rays :math:`b_1\beta` and :math:`c_1\gamma` in a point :math:`S` of this straight line. From this the assertion follows immediately.

To the concept of equivalence that of the net can be reduced as follows. Let us choose, for example, a net in a straight line, :math:`A` as limit point, :math:`B_0` as zero point, :math:`B_1` as first point, and let us call :math:`B_2` the second point, etc. Then :math:`B_0B_1` and :math:`B_1B_2` are equivalent pairs for :math:`A`, likewise :math:`B_1B_2` and :math:`B_2B_3`, and so on. Thereby the points :math:`B_2B_3\ldots` are completely determined while holding :math:`AB_0B_1` fixed. By the preceding theorem, the pairs :math:`B_\lambda B_{\lambda+1}` and :math:`B_\mu B_{\mu+1}` are equivalent for the limit point :math:`A` whenever :math:`\lambda` and :math:`\mu` are arbitrary (non-negative) integers.

The foregoing theorems have been gathered in order to prove a theorem indispensable for the foundation of projective geometry. The question at issue arises when four points :math:`ABCD` in a straight line are repeatedly projected until one returns to that same straight line. It can happen thereby that the final projections of three given points coincide with those points themselves; then the same holds of the fourth point, as is now to be proved.

I therefore suppose that :math:`ABCD` have been carried by repeated projection to :math:`ABCE`, and have to show that :math:`D` coincides with :math:`E`.

.. picture:: 0133.g1.png
   :class: archival-plate
   :alt: Unnumbered inline diagram showing collinear points A, B, F, G, C_1, B_1, C, B_n, C_lambda, D, C_{lambda+1}, E
   :caption: Range of points :math:`A, B, F, G, C_1, B_1, C, B_n, C_\lambda, D, C_{\lambda+1}, E`.

To this end, let the assumption that :math:`D` is distinct from :math:`E` be tested. With a suitable notation, :math:`AC` are separated by :math:`BD`, and consequently also by :math:`BE`. With :math:`B` excluded, :math:`D` and :math:`E` then lie between :math:`A` and :math:`C`, and consequently either :math:`D` lies between :math:`A` and :math:`E` or :math:`E` lies between :math:`A` and :math:`D`; let the latter hold—that is, let :math:`AD` be separated by :math:`BE`, and consequently also :math:`AD` and :math:`BD` by :math:`CE`. Now make the pair :math:`BB_1` equivalent to the pair :math:`DE` for the limit point :math:`A`; then :math:`BE` are separated by :math:`AB_1`, while :math:`AB` are not separated by :math:`B_1C`. If one therefore constructs the net :math:`ABB_1`, one arrives in any case at a point :math:`B_n` (:math:`n` is a positive integer and may be 1) which is separated from :math:`B` by :math:`AC`; one can then further determine the point :math:`C_1` so that :math:`C` comes out as the :math:`n^{\text{th}}` point of the net :math:`ABC_1` (:math:`C_1` may coincide with :math:`C`); here :math:`AC_1` are separated by :math:`BB_1`, and furthermore (when :math:`C` is distinct from :math:`C_1`) :math:`AC_1` are separated by :math:`BC`, hence in any case :math:`AC_1` are also separated by :math:`BD`. Now let the net :math:`ABC_1` be pursued until one of its points :math:`C_\lambda` coincides with :math:`D` or is separated from :math:`C_{\lambda+1}` by :math:`A` and :math:`D`, whereby the pairs :math:`BC_1` and :math:`C_\lambda C_{\lambda+1}` are equivalent for the limit point :math:`A`; finally, for the same limit point make the pairs :math:`BF` and :math:`GC_1` equivalent to the pair :math:`C_\lambda D`. (If :math:`C_\lambda` is not distinct from :math:`D`, then :math:`F` coincides with :math:`B` and :math:`G` with :math:`C_1`.) As the preceding theorems teach, the pairs :math:`FC_1` and :math:`DC_{\lambda+1}` are also equivalent, and furthermore :math:`BG` and :math:`FC_1`, hence :math:`BG` and :math:`DC_{\lambda+1}`; moreover (when :math:`C_\lambda` is distinct from :math:`D`), :math:`BC_1` are separated by :math:`AF` and consequently by :math:`AG`; hence in every case :math:`BB_1` are separated by :math:`AG`, and further :math:`DE` by :math:`AC_{\lambda+1}`. From this, however, it follows that :math:`AD` are separated by :math:`BC_{\lambda+1}`, and :math:`AC_{\lambda+1}` are separated by :math:`BE`. If one now extends the projections to which the points :math:`ABCD` were subjected by our hypothesis to the form :math:`ABCDC_1C_{\lambda+1}`, one returns to the given straight line, and specifically the points :math:`ABC` correspond to themselves, and therefore the points :math:`C_1C_{\lambda+1}` also correspond to themselves, whereas :math:`D` was assumed to be distinct from its corresponding point :math:`E`. According to the assumption, therefore, :math:`BC_{\lambda+1}`—which by the foregoing are separated by :math:`AD`—would also be separated by :math:`AE`, while at the same time :math:`AC_{\lambda+1}` are separated by :math:`BE`, from which the inadmissibility of the assumption follows.

The foregoing method of proof can easily be applied also to the following theorem: *If the forms* :math:`ABCD` *and* :math:`ABCE` *each consist of four distinct elements of a range of points, or of a pencil of rays, or of a pencil of planes, and have all graphic properties in common, then* :math:`D` *coincides with* :math:`E`.

*Three points* :math:`ABC` *arbitrarily given in a straight line can always be transferred by one or more projections to three points* :math:`\alpha\beta\gamma` *arbitrarily given in the same or in another straight line.* For if the straight lines :math:`AB` and :math:`\alpha\beta` are distinct from one another, yet :math:`ABC` and :math:`\alpha\beta\gamma` are not perspective, and say :math:`\alpha` does not lie in :math:`AB`, then draw through :math:`\alpha` a straight line that intersects :math:`AB` (not in :math:`A`), and project :math:`ABC` from a point on :math:`A\alpha` onto this straight line to :math:`\alpha B'C'`; the ranges of points :math:`\alpha B'C'` and :math:`\alpha\beta\gamma` are then perspective. If the straight lines :math:`AB` and :math:`\alpha\beta` coincide, and :math:`abc` is any projection of :math:`ABC`, then one can pass from :math:`abc` to :math:`\alpha\beta\gamma` by one or two projections.

.. picture:: 0135.g1.png
   :class: archival-plate
   :alt: Fig. 46 — Projection of three collinear points A, B, C onto alpha, B', C' and then onto alpha, beta, gamma
   :caption: Fig. 46.

*If* :math:`ABCD` *are four distinct points in a straight line, and likewise* :math:`\alpha\beta\gamma\delta`, *and the forms* :math:`ABCD` *and* :math:`\alpha\beta\gamma\delta` *have all graphic properties in common, then one can pass from the one to the other by one or more projections.* For the points :math:`\alpha\beta\gamma` can be carried by one or more projections to :math:`ABC`. If one applies the same projections simultaneously to :math:`\delta`, let :math:`E` result. Now if :math:`D` were distinct from :math:`E`, one could construct :math:`C_1` and :math:`C_{\lambda+1}` as before; :math:`C` would be the :math:`n^{\text{th}}` and :math:`C_{\lambda+1}` the :math:`(\lambda+1)^{\text{th}}` point of the net :math:`ABC_1`, with :math:`BC_{\lambda+1}` separated by :math:`AD` and :math:`AC_{\lambda+1}` separated by :math:`BE`. Introduce further :math:`\gamma_1` and :math:`\gamma_{\lambda+1}` such that :math:`\gamma` becomes the :math:`n^{\text{th}}` and :math:`\gamma_{\lambda+1}` the :math:`(\lambda+1)^{\text{th}}` point of the net :math:`\alpha\beta\gamma_1`; then :math:`\beta\gamma_{\lambda+1}` would be separated by :math:`\alpha\delta`, and consequently :math:`BC_{\lambda+1}` also by :math:`AE`, while at the same time by the above :math:`AC_{\lambda+1}` are separated by :math:`BE`, which is impossible.

The converse of this theorem will be proved in the :math:`17^{\text{th}}` section. —

Concerning the question whether the newly obtained graphic theorems can also be proved without the concept of congruence, let the following be remarked. We have used the properties of congruent figures to prove the theorem: If in a straight line the proper points :math:`AB_0B_1P` are given, :math:`B_1` between :math:`A` and :math:`P`, and :math:`B_0` between :math:`A` and :math:`B_1`, then one can specify the positive integer :math:`\lambda` such that the :math:`(\lambda+1)^{\text{th}}` point of the net :math:`AB_0B_1` is preceded only by points of the segment :math:`AP`, while it itself does not belong to the segment :math:`AP`. One could establish this theorem independently of the concept of congruence if one were willing to rely upon an axiom of the following content:

.. picture:: 0135.g2.png
   :class: archival-plate
   :alt: Unnumbered inline diagram showing a bounded monotone sequence A, A_1, A_2, A_3, ..., C, B on a segment
   :caption: Unbounded range of points :math:`A_1, A_2, A_3, \ldots` with limit point :math:`C` in the segment :math:`AB`.

"If in a straight segment :math:`AB` one can produce points :math:`A_1A_2A_3\ldots` in unlimited number such that :math:`A_1` lies between :math:`A` and :math:`B`, :math:`A_2` between :math:`A_1` and :math:`B`, :math:`A_3` between :math:`A_2` and :math:`B`, and so on, then there exists in that segment a point :math:`C` (which may coincide with :math:`B`) such that, however the point :math:`D` in the straight line :math:`AB` may be situated between :math:`A` and :math:`C`, not all points of the series :math:`A_1A_2A_3\ldots` lie between :math:`A` and :math:`D`, whereas between :math:`B` and :math:`C` no point of the series is located."

.. picture:: 0136.g1.png
   :class: archival-plate
   :alt: Unnumbered inline diagram showing collinear points A, B_0, B_1, D, B_n, C, P
   :caption: Points :math:`A, B_0, B_1, D, B_n, C, P` in the straight line :math:`AP`.

Indeed, let us take the proper points :math:`AB_0B_1P` in a straight line, :math:`B_1` between :math:`A` and :math:`P`, and :math:`B_0` between :math:`A` and :math:`B_1`, and construct the net :math:`AB_0B_1`. Then :math:`B_0` lies between :math:`A` and :math:`P`, and :math:`B_1` between :math:`B_0` and :math:`P`. If the points :math:`B_2B_3\ldots` of the net :math:`AB_0B_1` were all points of the segment :math:`AP`, then :math:`B_2` would also lie between :math:`B_1` and :math:`P`, :math:`B_3` between :math:`B_2` and :math:`P`, and so on, and there would exist in the segment :math:`AP` a point :math:`C` (which may coincide with :math:`P`) such that, however the point :math:`D` in the straight line :math:`AP` may be situated between :math:`A` and :math:`C`, not all points of the net lie between :math:`A` and :math:`D`, whereas between :math:`C` and :math:`P` no point of the net is located; I can choose the point :math:`D` so that equivalent pairs :math:`CD` and :math:`B_1B_0` arise for the limit point :math:`A`, whereby :math:`CB_0` would be separated by :math:`AB_1` and consequently also by :math:`AD`, that is, :math:`D` would lie between :math:`B_0` and :math:`C`. Between :math:`C` and :math:`D` one could then take two consecutive points :math:`B_n` and :math:`B_{n+1}` of the net :math:`AB_0B_1`; the pairs :math:`B_0B_1` and :math:`B_nB_{n+1}` would be equivalent for the limit point :math:`A`, and likewise :math:`B_0B_1` and :math:`DC`, hence also :math:`DC` and :math:`B_nB_{n+1}`; furthermore :math:`DB_{n+1}` would be separated by :math:`AB_n`, and consequently also by :math:`AC`, that is, :math:`C` would lie between :math:`D` and :math:`B_{n+1}`, whereas :math:`B_{n+1}` was supposed to lie between :math:`C` and :math:`D`.

The axiom by which Herr :person:`F. Klein <klein>`\ [#f0136_1]_ fills the gap in :person:`Staudt <staudt>`'s foundation of projectivity\ [#f0136_2]_ comes down to the proposition just formulated. To adopt this as an axiom would not be in harmony with the views maintained here. For apart from the fact that an observation can never refer to infinitely many things, the postulation of that proposition is also not yet admissible from our standpoint because (cf. page 18) we may not assume infinitely many points in a segment without giving to the meaning of the word "point" a wider extension than heretofore and thereby departing still further from its original significance. Such an extension becomes necessary when one wishes to bring the points of the straight line into complete analogy with the terms of the series consisting of the rational and irrational real numbers; it then takes place through an appropriate definition, to which that proposition attaches itself as a theorem\ [#f0137_1]_.

----

.. [#f0129_1] Following :person:`Möbius <mobius>`, *Der barycentrische Calcul*, Part II, Chapter 6.

.. [#f0136_1] *Mathem. Ann.*, vol. 6, p. 136; vol. 7, p. 532; cf. Cantor, *ibid.*, vol. 5, p. 128; Dedekind, *Stetigkeit und irrationale Zahlen* (Braunschweig, 1872), p. 18.

.. [#f0136_2] :person:`Staudt <staudt>`, *Geometrie der Lage*, p. 50; cf. Thomae, *Gebilde erster und zweiter Ordnung*, p. 12; Reye, *Die Geometrie der Lage*, Preface to the second edition; :person:`F. Klein <klein>`, *Mathem. Ann.*, vol. 6, p. 132; vol. 7, p. 531; vol. 17, p. 52; :person:`Darboux <darboux>`, *ibid.*, vol. 17, p. 55; Schur, *ibid.*, vol. 18, p. 252.

.. [#f0137_1] See § 23 below.

.. toctree::
   :hidden:

   de
   summary
   notes
