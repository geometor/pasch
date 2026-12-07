:layout: book
:type: section
:title: § 22. Coordinates
:nav_title: § 22
:canonical_id: § 22
:breadcrumb_title: § 22
:order: 24
:excerpt: Constructs homogeneous projective coordinates for points, lines, and planes from fundamental reference frames, derives linear equations of incidence and duality, and represents projectivities, collineations, and correlations algebraically.
:folios: 0186, 0187, 0188, 0189, 0190, 0191, 0192, 0193, 0194, 0195, 0196, 0197
:page: 176–187
:tracks: English: index | German: de | Summary: summary | Notes: notes
:card_image: 0188.g1.png
:media_style: dark-plate

.. _vorlesungen_1882-sec_22-en:
.. _pasch-sec_22-en:
.. _pasch-sec_22:
.. _pasch-sec-22-en:
.. _pasch-sec-22:

§ 22. Coordinates
=================

.. rubric:: Moritz Pasch — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 22 (pp. 176–187)

If three elements :math:`abe` are held fixed in a one-dimensional primitive form\ [#f0186_1]_, and if :math:`p` denotes an arbitrary element of the net :math:`abe` and :math:`x` the index of :math:`p` in the net, then :math:`x = (abep)` runs through all rational values\ [#f0186_2]_, including the number :math:`\infty`, and the element :math:`p` in the net :math:`abe` is just as completely determined by the value of :math:`x` as conversely :math:`x` is by :math:`p`. Following the usage of analytic geometry, we may therefore call the number :math:`x` a coordinate of the element :math:`p`. Since

.. math::

   (abea) = \infty,\quad (abeb) = 0,\quad (abee) = 1,

:math:`a, b, e` have the coordinates :math:`\infty, 0, 1` respectively; :math:`a` shall be called the infinity element or first fundamental element, :math:`b` the zero element or second fundamental element, :math:`e` the unit element, and :math:`x` the coordinate of :math:`p` in the coordinate system defined by :math:`a` as first and :math:`b` as second fundamental element and :math:`e` as unit element—or more briefly, the coordinate of :math:`p` in the net :math:`abe`.

Every number can be written as the quotient of two finite numbers :math:`x_1 : x_2`; :math:`x_1` and :math:`x_2` assume all finite values independently of one another, except that they may not be taken simultaneously :math:`= 0`. Every such pair of values :math:`(x_1, x_2)` can serve as a representative of a definite number, namely the quotient :math:`x_1 : x_2`; conversely, however, this number has not one, but infinitely many representatives, namely all pairs of values of the form :math:`(\varrho x_1, \varrho x_2)`, where :math:`\varrho` denotes an arbitrary finite and non-zero number. Those pairs of values whose terms stand in a rational ratio will represent the coordinates of all elements of a net and may therefore be regarded as representatives of the elements themselves. If in the net :math:`abe` the pair :math:`(x_1, x_2)` is the representative of the element :math:`p` with the coordinate :math:`x`, then :math:`x_1, x_2` are called homogeneous coordinates corresponding to the (ordinary) coordinate :math:`x = \frac{x_1}{x_2}`, or homogeneous coordinates of the element :math:`p` in the net :math:`abe`, and one denotes the element :math:`p` by :math:`(x_1, x_2)`. For finite :math:`x` one may take :math:`x_1 = x, x_2 = 1`; for :math:`x = \infty` one may take :math:`x_1 = 1, x_2 = 0`. The fundamental elements are represented by :math:`(1, 0)` and :math:`(0, 1)`, and the unit element by :math:`(1, 1)`.

Homogeneous coordinates already prove convenient in solving the problem: to compute the cross-ratio of four elements :math:`pqrs` which in the net :math:`abe` are represented by :math:`(x_1, x_2)`, :math:`(y_1, y_2)`, :math:`(z_1, z_2)`, :math:`(t_1, t_2)`. If first :math:`pqrs` are distinct from one another and from :math:`a`, there results:

.. math::

   (pqrs) &= \frac{\left(\frac{x_1}{x_2} - \frac{z_1}{z_2}\right)\left(\frac{y_1}{y_2} - \frac{t_1}{t_2}\right)}{\left(\frac{y_1}{y_2} - \frac{z_1}{z_2}\right)\left(\frac{x_1}{x_2} - \frac{t_1}{t_2}\right)} = \frac{(x_1 z_2 - x_2 z_1)(y_1 t_2 - y_2 t_1)}{(y_1 z_2 - y_2 z_1)(x_1 t_2 - x_2 t_1)} \\
          &= (srqp) = (rspq) = (qpsr),

.. math::

   (pqra) = \frac{\frac{x_1}{x_2} - \frac{z_1}{z_2}}{\frac{y_1}{y_2} - \frac{z_1}{z_2}} = \frac{(x_1 z_2 - x_2 z_1)(y_1 \cdot 0 - y_2 \cdot 1)}{(y_1 z_2 - y_2 z_1)(x_1 \cdot 0 - x_2 \cdot 1)}.

Accordingly, the formula

.. math::

   (pqrs) = \frac{(x_1 z_2 - x_2 z_1)(y_1 t_2 - y_2 t_1)}{(y_1 z_2 - y_2 z_1)(x_1 t_2 - x_2 t_1)}

remains valid even when one of the elements falls at :math:`a`, and finally also when two elements are identical. — This formula shows once again that :math:`pqrs` may be permuted into :math:`srqp`, :math:`rspq`, :math:`qpsr`. It does not change if one replaces :math:`x_1` and :math:`x_2` by :math:`\varrho x_1` and :math:`\varrho x_2`, or :math:`y_1` and :math:`y_2` by :math:`\varrho y_1` and :math:`\varrho y_2`, and so forth—as was to be foreseen.

.. picture:: 0188.g1.png
   :class: archival-plate
   :alt: Fig. 68: Projection of unit point e and point p from vertices a, b, c onto sides bc, ca, ab of fundamental triangle abc
   :caption: Fig. 68.

Passing to forms of the second stage, we first take in a plane four fixed points :math:`abce`, of which no three lie in a straight line, and project :math:`e` from the points :math:`a, b, c` onto the straight lines :math:`bc, ca, ab` respectively to :math:`e_1, e_2, e_3`. If :math:`p_1` is a point of the net :math:`bce_1`, :math:`p_2` a point of the net :math:`cae_2`, :math:`p` the point of intersection of the rays :math:`ap_1` and :math:`bp_2`, and finally :math:`p_3` the projection of :math:`p` from :math:`c` onto :math:`ab`, then the pencils :math:`b(caep)` and :math:`p(e_1aeb)` are perspective, and consequently

.. math::

   (cae_2p_2) &= b(caep) = p(e_1aeb), \\
   (bce_1p_1) &= p(bce_1a) = p(e_1abc);

hence there also exists a cross-ratio

.. math::

   p(e_1ace) = c(bape) = (bap_3e_3) = (abe_3p_3),

that is, :math:`p_3` is a point of the net :math:`abe_3`. Every point :math:`p` of the plane :math:`abc` which projects from :math:`a, b, c` onto :math:`bc, ca, ab` respectively to points of the nets :math:`bce_1, cae_2, abe_3` is called a point of the net :math:`abce`; in particular, all points of the nets :math:`bce_1, cae_2, abe_3` are points of the net :math:`abce`. If we denote by :math:`v_1, v_2` the coordinates of :math:`p_1` in the net :math:`bce_1`, by :math:`w_1, w_2` those of :math:`p_2` in the net :math:`cae_2`, and by :math:`x_1, x_2` those of :math:`p_3` in the net :math:`abe_3`, then

.. math::

   \frac{v_1}{v_2}\frac{w_1}{w_2}\frac{x_1}{x_2} = (bce_1p_1)(cae_2p_2)(abe_3p_3) = p(e_1aeb)\, p(e_1abc)\, p(e_1ace) = 1.

If we further denote the common value of the quotients

.. math::

   \frac{x_2 v_2}{v_1} = \frac{x_1 w_1}{w_2}

by :math:`x_3`, then

.. math::

   x_2 : x_3 = v_1 : v_2, \qquad x_3 : x_1 = w_1 : w_2.

There thus exist three numbers :math:`x_1, x_2, x_3` of such a nature that

.. math::

   \frac{x_2}{x_3} = (bce_1p_1) = a(bcep), \qquad \frac{x_3}{x_1} = (cae_2p_2) = b(caep), \\
   \frac{x_1}{x_2} = (abe_3p_3) = c(abep).

This remains true even when :math:`p` lies on a side of the triangle :math:`abc`, though not at a vertex. If :math:`p` falls, for example, on :math:`ab`, but not at :math:`a` or :math:`b` itself, then :math:`p_1, p_2, p_3` fall at :math:`b, a, p` respectively, and one has :math:`x_3 = 0`, while :math:`x_1` and :math:`x_2` are different from zero. If, however, :math:`p` lies at a vertex of that triangle, then one of the points :math:`p_1, p_2, p_3` becomes indeterminate; if :math:`p` coincides, for instance, with :math:`a`, then :math:`p_1` becomes indeterminate, :math:`p_2` and :math:`p_3` fall at :math:`a`, and one takes :math:`x_2 = 0, x_3 = 0` and for :math:`x_1` any finite, non-zero number.

Since at most one of the quotients :math:`x_2 : x_3, x_3 : x_1, x_1 : x_2` can become indeterminate, the numbers :math:`x_1, x_2, x_3` furnish definite positions for at least two of the points :math:`p_1, p_2, p_3` or of the rays :math:`ap_1, bp_2, cp_3`, and thus always determine the point :math:`p` as the point of intersection of these rays. Conversely, the three numbers are not completely determined by :math:`p`; rather, together with the system of values :math:`(x_1, x_2, x_3)` as representative of the point :math:`p`, infinitely many others are always equally entitled, namely all systems :math:`(\varrho x_1, \varrho x_2, \varrho x_3)`, where :math:`\varrho` denotes any finite, non-zero number. If, therefore, we call :math:`x_1, x_2, x_3` coordinates of the point :math:`p` in the net :math:`abce`, these coordinates are to be designated as homogeneous. Apart from the fact that they cannot vanish simultaneously, the coordinates are still subject to the restriction that their ratios must be rational numbers, but otherwise they may be chosen arbitrarily.

For all points of the nets :math:`bce_1, cae_2, abe_3`—and only for these—we have respectively :math:`x_1 = 0, x_2 = 0, x_3 = 0`. The points :math:`a, b, c` have in order the representatives :math:`(1, 0, 0), (0, 1, 0), (0, 0, 1)` and are called the first, second, and third fundamental point. The point :math:`e` has the coordinates :math:`(1, 1, 1)` and is called the unit point. The three fundamental points (in fixed order) together with the unit point determine the coordinate system.

If one now assumes in a plane four fixed straight lines :math:`ABCE`, of which no three pass through a point, and calls every straight line :math:`G` for which two of the cross-ratios :math:`A(BCEG)`, :math:`B(CAEG)`, :math:`C(ABEG)` exist a straight line of the net :math:`ABCE`, then one can introduce homogeneous coordinates :math:`u_1, u_2, u_3` for the straight lines of this net such that in general

.. math::

   \frac{u_2}{u_3} = A(BCEG), \qquad \frac{u_3}{u_1} = B(CAEG), \qquad \frac{u_1}{u_2} = C(ABEG).

If two of these cross-ratios exist, the third exists as well, except when :math:`G` is one of the straight lines :math:`ABC`. For :math:`A` one takes as coordinates :math:`(1, 0, 0)` or :math:`(\varrho, 0, 0)`, for :math:`B` :math:`(0, 1, 0)` or :math:`(0, \varrho, 0)`, for :math:`C` :math:`(0, 0, 1)` or :math:`(0, 0, \varrho)`; :math:`E` is represented by :math:`(1, 1, 1)` or :math:`(\varrho, \varrho, \varrho)`. The straight lines :math:`ABCE`—the first three as fundamental lines, the last as unit line—determine the coordinate system.

It is customary to introduce point and line coordinates simultaneously in the plane by fixing in it a triangle and a pair of elements which are pole and polar with respect to the triangle (§ 11, p. 91). Let :math:`abc` be the vertices of the triangle, :math:`ABC` their opposite sides, and the point :math:`e` the pole of the straight line :math:`E` for :math:`abc`; of the points :math:`abce` no three are to lie on one straight line, and hence of the rays :math:`ABCE` no three are to lie in one pencil. (The figures :math:`abce\,ABCE` and :math:`ABCE\,abce` are polar-reciprocal.) Let us take a point :math:`p(x_1, x_2, x_3)` in the net :math:`abce` and a straight line :math:`G(u_1, u_2, u_3)` in the net :math:`ABCE`; then :math:`G` is met by the rays :math:`A, B, C, ap, bp, cp` in :math:`\gamma_1, \gamma_2, \gamma_3, p_1, p_2, p_3` respectively, in such a way that

.. math::

   (\gamma_2 \gamma_3 \gamma_1 p_1) = -\frac{x_3 u_3}{x_2 u_2}, \qquad (\gamma_3 \gamma_1 \gamma_2 p_2) = -\frac{x_1 u_1}{x_3 u_3}, \qquad (\gamma_1 \gamma_2 \gamma_3 p_3) = -\frac{x_2 u_2}{x_1 u_1},

or

.. math::

   (\gamma_1 \gamma_2 \gamma_3 p_1) = \frac{x_2 u_2}{x_2 u_2 + x_3 u_3}, \qquad (\gamma_1 \gamma_2 \gamma_3 p_2) = \frac{x_1 u_1 + x_3 u_3}{x_1 u_1}, \\
   (\gamma_1 \gamma_2 \gamma_3 p_3) = -\frac{x_2 u_2}{x_1 u_1};

for if :math:`\varepsilon` momentarily denotes the point :math:`AE`, then

.. math::

   a(bcep) = \frac{x_2}{x_3}, \qquad A(BCEG) = (cb\varepsilon\gamma_1) = \frac{u_2}{u_3}, \qquad a(cbe\varepsilon) = -1, \\
   -\frac{x_2 u_2}{x_3 u_3} = a(cbpe) \cdot a(cbe\varepsilon) \cdot a(cb\varepsilon\gamma_1) = a(cbp\gamma_1) = (\gamma_2 \gamma_3 p_1 \gamma_1) \text{ and so forth.}

If :math:`p` lies on :math:`G`, then :math:`p` coincides with :math:`p_1, p_2, p_3`, the cross-ratios :math:`(\gamma_1 \gamma_2 \gamma_3 p_1)`, :math:`(\gamma_1 \gamma_2 \gamma_3 p_2)`, :math:`(\gamma_1 \gamma_2 \gamma_3 p_3)` become identical, the sum :math:`x_1 u_1 + x_2 u_2 + x_3 u_3` becomes zero, and conversely. One easily convinces oneself that this also remains true when one or more coordinates vanish.

If now :math:`q(y_1, y_2, y_3)` and :math:`r(z_1, z_2, z_3)` are points of the net :math:`abce`, and we set

.. math::

   v_1 = y_2 z_3 - y_3 z_2, \qquad v_2 = y_3 z_1 - y_1 z_3, \qquad v_3 = y_1 z_2 - y_2 z_1,

then :math:`v_1, v_2, v_3` stand in the ratios of integers without being able to vanish simultaneously, and since

.. math::

   y_1 v_1 + y_2 v_2 + y_3 v_3 = 0, \qquad z_1 v_1 + z_2 v_2 + z_3 v_3 = 0,

they represent a straight line belonging to the net :math:`ABCE` and containing the points :math:`qr`, that is: *If one joins two points of the net* :math:`abce`, *one obtains a straight line of the net* :math:`ABCE`; *if one finds the point of intersection of two straight lines of the net* :math:`ABCE`, *one obtains a point of the net* :math:`abce`. If we therefore also call such straight lines “straight lines of the net :math:`abce`,” their coordinates “coordinates in the net :math:`abce`,” those points “points of the net :math:`ABCE`,” and so forth, *then all points and straight lines which arise from the points* :math:`abce` *or from the straight lines* :math:`ABCE` *solely by joining points by straight lines and finding points of intersection of straight lines in the plane* :math:`abc` *are to be called elements of the net* :math:`abce` *or at pleasure of* :math:`ABCE`. *And by § 15 (pp. 120 f.) all elements of the net can be produced from the points* :math:`abce` *or from the straight lines* :math:`ABCE` *by those constructions alone.*

The equation :math:`x_1 u_1 + x_2 u_2 + x_3 u_3 = 0` is the necessary and sufficient condition for the incidence of the elements :math:`(x_1, x_2, x_3)` and :math:`(u_1, u_2, u_3)`, of which the one is a point and the other a straight line of the net :math:`abce`.

Let the element :math:`(x_1, x_2, x_3)` be denoted by :math:`x`, the element :math:`(p_1, p_2, p_3)` by :math:`p`, and so forth. Through the point :math:`x` of the net :math:`abce` one can draw four rays belonging to the net by joining :math:`x` with four points :math:`pqrs` of the net. The ray :math:`xp` has the coordinates

.. math::

   x_2 p_3 - x_3 p_2, \qquad x_3 p_1 - x_1 p_3, \qquad x_1 p_2 - x_2 p_1.

Consequently the cross-ratio is

.. math::

   A(B, C, E, xp) = \frac{x_3 p_1 - x_1 p_3}{x_1 p_2 - x_2 p_1}, \qquad \text{likewise } A(B, C, E, xq) = \frac{x_3 q_1 - x_1 q_3}{x_1 q_2 - x_2 q_1} \text{ and so forth.}

From this, however, there also results for the rays :math:`xp`, :math:`xq`, :math:`xr`, :math:`xs` a cross-ratio

.. math::

   \frac{(x_3 p_1 - x_1 p_3)(x_1 r_2 - x_2 r_1) - (x_1 p_2 - x_2 p_1)(x_3 r_1 - x_1 r_3)}{(x_3 q_1 - x_1 q_3)(x_1 r_2 - x_2 r_1) - (x_1 q_2 - x_2 q_1)(x_3 r_1 - x_1 r_3)} \times \\
   \frac{(x_3 q_1 - x_1 q_3)(x_1 s_2 - x_2 s_1) - (x_1 q_2 - x_2 q_1)(x_3 s_1 - x_1 s_3)}{(x_3 p_1 - x_1 p_3)(x_1 s_2 - x_2 s_1) - (x_1 p_2 - x_2 p_1)(x_3 s_1 - x_1 s_3)},

and if, for instance, :math:`(xpr)` denotes the determinant :math:`\Sigma \pm x_1 p_2 r_3`, then

.. math::

   x(pqrs) = \frac{(xpr)(xqs)}{(xqr)(xps)}.

Had :math:`x_1 = 0`, one would have had to replace :math:`ABC` by :math:`BCA` or :math:`CAB`.

On the straight line :math:`u` of the net :math:`abce`, one can determine four points of the net by intersecting :math:`u` with four rays :math:`\alpha\beta\gamma\delta` of the net. For these points there results the cross-ratio

.. math::

   u(\alpha\beta\gamma\delta) = \frac{(u\alpha\gamma)(u\beta\delta)}{(u\beta\gamma)(u\alpha\delta)}.

If, therefore, :math:`xpqrs` are elements of like kind in the net :math:`abce`, and if of the four elements :math:`pqrs` no three lie in a one-dimensional primitive form, then at least two of the cross-ratios

.. math::

   p(qrsx), \qquad q(rpsx), \qquad r(pqsx)

exist; that is, :math:`x` is an element of the net :math:`pqrs`, and in general all points and straight lines of the net :math:`abce` belong to the net :math:`pqrs`, in particular :math:`abce\,ABCE` themselves. *If* :math:`pqrs` *denote four points of the net* :math:`abce`, *of which no three lie in a straight line, or four straight lines of the net* :math:`abce`, *of which no three meet in a point, then all elements of the net* :math:`abce` *also belong to the net* :math:`pqrs`, *and conversely.*

The foregoing planimetric considerations can immediately be carried over to centric figures. Through an arbitrary point draw three rays :math:`abc`, which are joined by three planes :math:`ABC`, and outside these planes a ray :math:`e` together with the plane :math:`E` belonging to :math:`e` as its polar for :math:`abc` (by § 11, p. 92). Those rays and planes of the sheaf :math:`abc` which arise from the rays :math:`abce` or from the planes :math:`ABCE` solely by joining rays by planes and finding lines of intersection of planes are called elements of the net :math:`abce` or :math:`ABCE`. If :math:`pqrs` are four rays or four planes of the net :math:`abce`, of which no three lie in a pencil, then all elements of the net :math:`abce` also belong to the net :math:`pqrs`, and conversely. Each of these elements has three homogeneous coordinates in the net :math:`abce` or :math:`ABCE`; :math:`abc` are called fundamental rays, :math:`e` the unit ray, :math:`ABC` fundamental planes, and :math:`E` the unit plane of the coordinate system. If :math:`x_1 x_2 x_3` are the coordinates of the ray :math:`x` and :math:`u_1 u_2 u_3` those of the plane :math:`u` in the net :math:`abce`, then one has:

.. math::

   \frac{x_2}{x_3} = a(bcex) \text{ etc.,} \qquad \frac{u_2}{u_3} = A(BCEu) \text{ etc.}

The ray :math:`x` and the plane :math:`u` are incident if and only if

.. math::

   x_1 u_1 + x_2 u_2 + x_3 u_3 = 0.

If :math:`xpqrs` are rays or planes of the net, then one has:

.. math::

   x(pqrs) = \frac{(xpr)(xqs)}{(xqr)(xps)}.

With this we leave forms of the second stage. We now assume five fixed points, :math:`abcde`, of which no four lie in one plane, and project :math:`e` from the points :math:`a, b, c, d` onto the planes :math:`bcd, cda, dab, abc` respectively to :math:`e_1, e_2, e_3, e_4`. Let the plane :math:`abe` cut the straight line :math:`cd` in the point :math:`e_{12}`, the plane :math:`ace` the straight line :math:`bd` in the point :math:`e_{13}`, and so forth. If :math:`p_{12}, p_{23}, p_{34}` are points of the nets :math:`cde_{12}, ade_{23}, abe_{34}` respectively, if :math:`p` is the point of intersection of the planes :math:`abp_{12}, bcp_{23}, cdp_{34}`, and if the straight lines :math:`ac, ad, bd` are met by the planes :math:`bdp, bcp, acp` in the points :math:`p_{24}, p_{23}, p_{13}` respectively, then :math:`p_{24}, p_{23}, p_{13}` are points of the nets :math:`ace_{24}, ade_{23}, bde_{13}` respectively; for if one also projects :math:`p` from :math:`a, b, c, d` onto :math:`bcd, cda, dab, abc` respectively to :math:`p_1, p_2, p_3, p_4`, then in the plane :math:`cda` the point :math:`e_2` is projected from :math:`c, d, a` onto :math:`da, ac, cd` respectively to :math:`e_{23}, e_{24}, e_{12}`, and likewise :math:`p_2` to :math:`p_{23}, p_{24}, p_{12}`; consequently :math:`p_{24}` lies in the net :math:`ace_{24}`, and so forth; and one observes that the points :math:`p_1, p_2, p_3, p_4` belong respectively to the nets :math:`bcde_1, cdae_2, dabe_3, abce_4`. Every point :math:`p` which projects from :math:`a, b, c, d` onto :math:`bcd, cda, dab, abc` respectively to points of the nets :math:`bcde_1, cdae_2, dabe_3, abce_4` is called a point of the net :math:`abcde`; the straight line :math:`cd` is met by the plane :math:`abp` in a point :math:`p_{12}` of the net :math:`cde_{12}`, and so forth. In particular, all points of the nets :math:`bcde_1, cdae_2, dabe_3, abce_4` are to be counted in the net :math:`abcde`.

Let :math:`x_1 x_2 x_3` be the coordinates of :math:`p_4` in the net :math:`abce_4`, so that

.. math::

   \frac{x_2}{x_3} = (bce_{14}p_{14}), \qquad \frac{x_3}{x_1} = (cae_{24}p_{24}), \qquad \frac{x_1}{x_2} = (abe_{34}p_{34}).

Then one can adjoin the number :math:`x_4` so that :math:`x_2 x_3 x_4` become the coordinates of :math:`p_1` in the net :math:`bcde_1`, that is, so that in addition

.. math::

   \frac{x_3}{x_4} = (cde_{12}p_{12}), \qquad \frac{x_4}{x_2} = (dbe_{13}p_{13}).

From the values of :math:`(ace_{24}p_{24})` and :math:`(cde_{12}p_{12})`, or of :math:`(abe_{34}p_{34})` and :math:`(bde_{13}p_{13})`, it follows that:

.. math::

   \frac{x_4}{x_1} = (dae_{23}p_{23}).

The numbers :math:`x_1 x_2 x_3 x_4` therefore have the property that :math:`x_2 x_3 x_4` represent the coordinates of :math:`p_1` in the net :math:`bcde_1`, :math:`x_3 x_4 x_1` those of :math:`p_2` in the net :math:`cdae_2`, :math:`x_4 x_1 x_2` those of :math:`p_3` in the net :math:`dabe_3`, and :math:`x_1 x_2 x_3` those of :math:`p_4` in the net :math:`abce_4`. Such numbers also exist when :math:`p` lies in a straight line with two of the points :math:`abcd`, without falling at any of these points. If :math:`p` lies, for instance, on :math:`ab`, but not at :math:`a` or :math:`b`, then :math:`p_1 p_2 p_3 p_4` fall at :math:`b, a, p, p` respectively, and one has :math:`x_3 = 0, x_4 = 0`, while :math:`x_1, x_2` are not zero. If :math:`p` coincides with one of the points :math:`abcd`, then one of the projections :math:`p_1 p_2 p_3 p_4` becomes indeterminate; if :math:`p` falls, for instance, at :math:`a`, then :math:`p_1` becomes indeterminate, :math:`p_2 p_3 p_4` fall at :math:`a`, and one takes :math:`x_2 = 0, x_3 = 0, x_4 = 0` and for :math:`x_1` any finite, non-zero number.

The numbers :math:`x_1 x_2 x_3 x_4` determine the point :math:`p` as the point of intersection of the planes :math:`abp_{12}`, :math:`acp_{13}`, and so forth, and are called coordinates of :math:`p` in the net :math:`abcde`; instead of them one may also take :math:`\varrho x_1`, :math:`\varrho x_2`, :math:`\varrho x_3`, :math:`\varrho x_4`, provided :math:`\varrho` is neither :math:`0` nor :math:`\infty`. These coordinates are again to be designated as homogeneous; they cannot vanish simultaneously, their ratios are rational numbers, and no other restrictions exist. For all points of the net :math:`bcde_1` we have :math:`x_1 = 0`, for all points of the net :math:`cde_{12}` we have :math:`x_1 = x_2 = 0`, and so forth. The points :math:`a, b, c, d, e` have in order the representatives :math:`(1, 0, 0, 0)`, :math:`(0, 1, 0, 0)`, :math:`(0, 0, 1, 0)`, :math:`(0, 0, 0, 1)`, :math:`(1, 1, 1, 1)` and are called the first, second, third, and fourth fundamental point, and the unit point respectively. The four fundamental points (in fixed order) together with the unit point determine the coordinate system.

Analogously, by the Law of Reciprocity between point and plane, when of five fixed planes :math:`ABCDE` no four lie in one sheaf, the planes of the net :math:`ABCDE` and their coordinates are defined; :math:`ABCD` become the fundamental planes, and :math:`E` the unit plane of the coordinate system. If :math:`P` is a plane of the net :math:`ABCDE` with the coordinates :math:`u_1 u_2 u_3 u_4`, then in general one has:

.. math::

   \frac{u_1}{u_2} &= (CDA, CDB, CDE, CDP), \\
   \frac{u_1}{u_3} &= (BDA, BDC, BDE, BDP), \quad \text{etc.}

It is customary to introduce point and plane coordinates simultaneously by assuming four fixed points :math:`a, b, c, d`, which are joined by four planes :math:`A, B, C, D` (namely :math:`bcd, cda, dab, abc`), and outside these planes a point :math:`e` together with its polar plane :math:`E` for :math:`abcd` (end of § 11), so that :math:`abcde\,ABCDE` and :math:`ABCDE\,abcde` become polar-reciprocal. The point :math:`e_1`, in which the straight line :math:`ae` meets the plane :math:`A`, is then the pole of the straight line :math:`AE` for :math:`bcd`. Let :math:`p(x_1, x_2, x_3, x_4)` be a point in the net :math:`abcde`, and :math:`P(u_1, u_2, u_3, u_4)` a plane in the net :math:`ABCDE`; let :math:`P` be met by the planes :math:`A, B, C, D` in the straight lines :math:`g_1, g_2, g_3, g_4`, and by the rays :math:`ap, bp, cp, dp` in the points :math:`p_1, p_2, p_3, p_4`. In the net :math:`bcde_1`, the straight line :math:`g_1` has the coordinates :math:`u_2 u_3 u_4`, and the projection :math:`p'` of the point :math:`p` from :math:`a` onto :math:`A` has the coordinates :math:`x_2 x_3 x_4`. If one denotes the point :math:`g_1 g_2`, that is :math:`ABP` (hence the point of intersection of the straight line :math:`cd` with the plane :math:`P`), by :math:`\gamma_{12}` and so forth, then :math:`\gamma_{12} p_3 p_4` lie on one straight line (namely on the planes :math:`P` and :math:`cdp`), and so forth.

If of the straight lines :math:`g_1 g_2 g_3 g_4` no three pass through a point (that is, if :math:`P` contains no fundamental point, or if :math:`u_1 u_2 u_3 u_4` are different from zero), then in the plane :math:`P` one can construct, say, the pole :math:`\varepsilon` of :math:`g_1` with respect to :math:`g_2 g_3 g_4` (or :math:`\gamma_{34}\gamma_{24}\gamma_{23}`) and finds

.. math::

   x_2 u_2, \qquad x_3 u_3, \qquad x_4 u_4

as coordinates of :math:`p_1` in the net :math:`g_2 g_3 g_4 g_1` (or :math:`\gamma_{34}\gamma_{24}\gamma_{23}\varepsilon`),

.. math::

   -x_1 u_1 - x_3 u_3 - x_4 u_4, \qquad x_3 u_3, \qquad x_4 u_4

as coordinates of :math:`p_2` in the same net, and so forth. Namely, if in the plane :math:`A` the point :math:`p'` is projected from :math:`b` onto the straight line :math:`cd` to :math:`p''`, then by a remark made above (p. 180), taking further into account that :math:`p'' p_2 \gamma_{34}` lie on one straight line (namely on the planes :math:`P` and :math:`abp`) and that the indices may be permuted, one obtains:

.. math::

   (\gamma_{13}\gamma_{14}\gamma_{12} p'') &= -\frac{x_4 u_4}{x_3 u_3}, \\
   p_2(\gamma_{13}\gamma_{14}\gamma_{12}\gamma_{34}) &= \gamma_{34}(\gamma_{13}\gamma_{14}\gamma_{12} p_2) = -\frac{x_4 u_4}{x_3 u_3}, \\
   p_2(\gamma_{34}\gamma_{14}\gamma_{24}\gamma_{13}) &= -\frac{x_1 u_1}{x_3 u_3}, \qquad \gamma_{34}(\gamma_{24}\gamma_{23}\gamma_{12} p_1) = -\frac{x_3 u_3}{x_4 u_4}; \\
   p_2(\gamma_{34}\gamma_{14}\gamma_{24}\gamma_{12}) &= p_2(\gamma_{34}\gamma_{14}\gamma_{24}\gamma_{13}) \cdot p_2(\gamma_{34}\gamma_{14}\gamma_{13}\gamma_{12}) = \frac{-x_1 u_1}{x_3 u_3 + x_4 u_4}, \\
   p_2(\gamma_{13}\gamma_{34}\gamma_{23}\gamma_{24}) &= \frac{-x_4 u_4}{x_1 u_1 + x_3 u_3}, \qquad \gamma_{24}(\gamma_{23}\gamma_{34}\gamma_{13} p_2) = \frac{x_4 u_4}{x_1 u_1 + x_3 u_3 + x_4 u_4}; \\
   \gamma_{34}(\gamma_{24}\gamma_{23}\varepsilon p_1) &= \gamma_{34}(\gamma_{24}\gamma_{23}\varepsilon\gamma_{12}) \cdot \gamma_{34}(\gamma_{24}\gamma_{23}\gamma_{12} p_1) = \frac{x_3 u_3}{x_4 u_4}, \\
   \gamma_{24}(\gamma_{23}\gamma_{34}\varepsilon p_1) &= \frac{x_4 u_4}{x_2 u_2}, \qquad \gamma_{23}(\gamma_{34}\gamma_{24}\varepsilon p_1) = \frac{x_2 u_2}{x_3 u_3}; \\
   \gamma_{34}(\gamma_{24}\gamma_{23}\varepsilon p_2) &= \gamma_{34}(\gamma_{24}\gamma_{23}\varepsilon p_1) = \frac{x_3 u_3}{x_4 u_4}, \\
   \gamma_{24}(\gamma_{23}\gamma_{34}\varepsilon p_2) &= \frac{-x_4 u_4}{x_1 u_1 + x_3 u_3 + x_4 u_4}, \\
   \gamma_{23}(\gamma_{34}\gamma_{24}\varepsilon p_2) &= \frac{x_1 u_1 + x_3 u_3 + x_4 u_4}{-x_3 u_3}.

If :math:`p` lies on :math:`P`, then :math:`p` coincides with :math:`p_1, p_2, p_3, p_4`, the sum :math:`x_1 u_1 + x_2 u_2 + x_3 u_3 + x_4 u_4` becomes zero, and conversely. One can easily free oneself from the restriction that :math:`P` shall contain no fundamental point. If, therefore, :math:`q(y_1 y_2 y_3 y_4)`, :math:`r(z_1 z_2 z_3 z_4)`, :math:`s(t_1 t_2 t_3 t_4)` are points of the net :math:`abcde`, and one sets the determinants

.. math::

   \begin{vmatrix} y_2 & y_3 & y_4 \\ z_2 & z_3 & z_4 \\ t_2 & t_3 & t_4 \end{vmatrix} = v_1, \qquad
   \begin{vmatrix} y_3 & y_1 & y_4 \\ z_3 & z_1 & z_4 \\ t_3 & t_1 & t_4 \end{vmatrix} = v_2, \\
   \begin{vmatrix} y_1 & y_2 & y_4 \\ z_1 & z_2 & z_4 \\ t_1 & t_2 & t_4 \end{vmatrix} = v_3, \qquad
   -\begin{vmatrix} y_1 & y_2 & y_3 \\ z_1 & z_2 & z_3 \\ t_1 & t_2 & t_3 \end{vmatrix} = v_4,

then the sums

.. math::

   y_1 v_1 + y_2 v_2 + y_3 v_3 + y_4 v_4, \qquad z_1 v_1 + z_2 v_2 + z_3 v_3 + z_4 v_4, \\
   t_1 v_1 + t_2 v_2 + t_3 v_3 + t_4 v_4

vanish, and :math:`v_1 v_2 v_3 v_4` represent a plane which belongs to the net :math:`ABCDE` and contains the points :math:`q, r, s`, that is: *If one joins three points of the net* :math:`abcde`, *one obtains a plane of the net* :math:`ABCDE`; *if one finds the point of intersection of three planes of the net* :math:`ABCDE`, *one obtains a point of the net* :math:`abcde`. Accordingly, the straight lines which join any two points of the net :math:`abcde` coincide with the straight lines in which any two planes of the net :math:`ABCDE` intersect. These straight lines shall be called “straight lines of the net :math:`abcde`” or “straight lines of the net :math:`ABCDE`,” the planes of the net :math:`ABCDE` also “planes of the net :math:`abcde`,” their coordinates also “coordinates in the net :math:`abcde`,” the points of the net :math:`abcde` also “points of the net :math:`ABCDE`,” and their coordinates also “coordinates in the net :math:`ABCDE`.” *All points, straight lines, and planes which arise from the points* :math:`abcde` *or from the planes* :math:`ABCDE` *by graphic constructions are elements of the net* :math:`abcde` *(or of the net* :math:`ABCDE`). *And all elements of the net are produced from the points* :math:`abcde` *or from the planes* :math:`ABCDE` *by graphic constructions.*

The equation :math:`x_1 u_1 + x_2 u_2 + x_3 u_3 + x_4 u_4 = 0` is the necessary and sufficient condition for the incidence of the elements :math:`(x_1 x_2 x_3 x_4)` and :math:`(u_1 u_2 u_3 u_4)`, of which the one is a point and the other a plane of the net :math:`abcde`.

Let the element :math:`(x_1 x_2 x_3 x_4)` be denoted by :math:`x`, the element :math:`(y_1 y_2 y_3 y_4)` by :math:`y`, and so forth. Through the points :math:`x` and :math:`y` of the net :math:`abcde` one can lay four planes belonging to the net by joining the straight line :math:`xy` with four points :math:`pqrs` of the net. The plane :math:`xyp` has the coordinates :math:`\Sigma \pm x_2 y_3 p_4`, :math:`\Sigma \pm x_3 y_1 p_4`, and so forth, so that

.. math::

   CD(A, B, E, xyp) = \frac{\Sigma \pm x_2 y_3 p_4}{\Sigma \pm x_3 y_1 p_4},

and likewise

.. math::

   CD(A, B, E, xyq) = \frac{\Sigma \pm x_2 y_3 q_4}{\Sigma \pm x_3 y_1 q_4}

and so forth. Consequently the planes :math:`xyp, xyq, xyr, xys` determine a cross-ratio

.. math::

   &\frac{\Sigma \pm x_2 y_3 p_4 \cdot \Sigma \pm x_3 y_1 r_4 - \Sigma \pm x_3 y_1 p_4 \cdot \Sigma \pm x_2 y_3 r_4}{\Sigma \pm x_2 y_3 q_4 \cdot \Sigma \pm x_3 y_1 r_4 - \Sigma \pm x_3 y_1 q_4 \cdot \Sigma \pm x_2 y_3 r_4} \\
   \times\ &\frac{\Sigma \pm x_2 y_3 q_4 \cdot \Sigma \pm x_3 y_1 s_4 - \Sigma \pm x_3 y_1 q_4 \cdot \Sigma \pm x_2 y_3 s_4}{\Sigma \pm x_2 y_3 p_4 \cdot \Sigma \pm x_3 y_1 s_4 - \Sigma \pm x_3 y_1 p_4 \cdot \Sigma \pm x_2 y_3 s_4}.

If, therefore, :math:`(xypr)`, for example, denotes the determinant :math:`\Sigma \pm x_1 y_2 p_3 r_4`, then

.. math::

   xy(pqrs) = \frac{(xypr)(xyqs)}{(xyqr)(xyps)}.

In the case :math:`x_3 y_4 - x_4 y_3 = 0`, that is :math:`x_3 : x_4 = y_3 : y_4`, one replaces :math:`ABCD` by a permutation.

On the line of intersection of two planes :math:`u` and :math:`v` of the net :math:`abcde`, four points of the net are determined by cutting the straight line :math:`uv` with four planes :math:`\alpha\beta\gamma\delta` of the net. For these points there results the cross-ratio

.. math::

   uv(\alpha\beta\gamma\delta) = \frac{(uv\alpha\gamma)(uv\beta\delta)}{(uv\beta\gamma)(uv\alpha\delta)}.

If, therefore, :math:`xypqrs` are elements of like kind in the net :math:`abcde`, and if of the five elements :math:`pqrsx` no four lie in a form of the second stage, then at least three of the cross-ratios

.. math::

   rs(pqxy), \qquad qs(prxy), \qquad qr(psxy) \quad \text{etc.}

exist; that is, :math:`y` is an element of the net :math:`pqrsx`, and in general all elements of the net :math:`abcde` belong to the net :math:`pqrsx`, in particular :math:`abcde\,ABCDE` themselves. *If* :math:`pqrsx` *denote five points of the net* :math:`abcde`, *of which no four lie in one plane, or five planes of the net* :math:`abcde`, *of which no four pass through one point, then all elements of the net* :math:`abcde` *are also elements of the net* :math:`pqrsx`, *and conversely.*

----

.. [#f0186_1] Cf. for this section :person:`Möbius <mobius>`, *Der barycentrische Calcul* (:cite:`1827 <mobius:1827>`), Part II, Chapter 6; :person:`von Staudt <staudt>`, *Beiträge zur Geometrie der Lage* (:cite:`1857 <staudt:1857>`), § 29; Lüroth, *Mathem. Annalen*, vol. 8, pp. 207 ff.; Sturm, *ibid.*, vol. 9, pp. 343 ff.; Fiedler, *Darstellende Geometrie*, 2nd ed., pp. 523 ff. and pp. 739 f. — The content of this and the preceding section derives essentially from a lecture course delivered in the winter semester of 1873/74.

.. [#f0186_2] With the restriction that will be discussed in § 23.

.. toctree::
   :hidden:

   de
   summary
   notes
