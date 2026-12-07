:layout: book
:type: section
:title: § 23. The Continuous Number Series in Geometry
:nav_title: § 23
:canonical_id: § 23
:breadcrumb_title: § 23
:order: 25
:excerpt: Completes the treatise by analyzing the passage from rational harmonic nets to the real continuum via nested intervals, establishing analytic geometry over continuous coordinates, and assessing Euclidean versus non-Euclidean accuracy, followed by the 1882 Errata (Berichtigungen).
:folios: 0197, 0198, 0199, 0200, 0201, 0202, 0203, 0204, 0205, 0206, 0207, 0208, 0209, 0210, 0211
:page: 187–201
:tracks: English: index | German: de | Summary: summary | Notes: notes
:featured: true
:card_image: 0211.g1.png
:media_style: dark-plate

.. _vorlesungen_1882-sec_23-en:
.. _pasch-sec_23-en:
.. _pasch-sec_23:
.. _pasch-sec-23-en:
.. _pasch-sec-23:

§ 23. The Continuous Number Series in Geometry
==============================================

.. rubric:: Moritz Pasch — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 23 (pp. 187–201)

When five points :math:`a, b, c, d, e`, of which no four lie in one plane, were held fixed, we were able to represent every element of the net :math:`abcde` by numbers. To every graphic relation among such elements there corresponded a certain connection among the numbers serving to represent the elements.

It could not yet be seen, however, whether the analytic treatment can be extended to all elements.

Numbers had first been introduced to distinguish the elements of nets in one-dimensional primitive forms; we shall accordingly now also take a one-dimensional primitive form into consideration first. Let :math:`a, b, e` be arbitrary points of a straight line containing the proper point :math:`p`, and in this straight line let the proper points :math:`f` and :math:`g` be taken on opposite sides of :math:`p`. In the net :math:`abe` I can (§ 21, p. 176) construct a proper point :math:`B` between :math:`f` and :math:`p`, a proper point :math:`E` between :math:`p` and :math:`g`, and finally a point :math:`A` not belonging to the segment :math:`BE`, so that :math:`BE` are separated by :math:`Ap`; and in order to determine whether :math:`p` belongs to the net :math:`abe`, I need only investigate the relation of that point to the net :math:`ABE`.

.. picture:: 0198.g1.png
   :class: archival-plate
   :alt: Unnumbered diagram showing segment BE with points h, p, k and approximating net points h', k'
   :caption: Unnumbered diagram (p. 188): bracketing a proper point :math:`p` on segment :math:`BE` by net points :math:`h', k'` within the threshold segments :math:`ph, pk`.

If now the point :math:`p` possesses an index in the net :math:`ABE`, then the latter is in any case situated between :math:`0` and :math:`1` (§ 21, p. 176); it will therefore suffice to construct in succession the points of the net :math:`ABE` corresponding to the indices

.. math::

   \frac{1}{2}; \quad \frac{1}{3}, \frac{2}{3}; \quad \frac{1}{4}, \frac{2}{4}, \frac{3}{4}; \quad \ldots

and to observe whether one encounters the point :math:`p` among them.

Yet according to the remarks already made in the first two sections (pp. 18 and 25; cf. also the end of § 15), this construction cannot be extended arbitrarily far; rather, taking into account the circumstances of the individual case, one can always specify a bound which one is not to exceed. To ascertain such a bound, one proceeds from the consideration:

   that in every individual case one is able to specify a segment :math:`MN` within which individual points are no longer distinguished from one another, and that the same holds of every congruent or smaller segment.

(Cf. the Introduction, p. 3.) Now on the straight line :math:`ab`, on both sides of :math:`p`, make the segments :math:`ph` and :math:`pk` congruent to :math:`MN`, and determine two points :math:`h'` and :math:`k'` of the net :math:`ABE` which fall between :math:`p` and :math:`h`, and between :math:`p` and :math:`k` respectively; the indices of :math:`h'` and :math:`k'` in the net :math:`ABE` are positive proper fractions, which—when brought to their least common denominator—may be represented by :math:`\frac{r}{v}, \frac{s}{v}`. Since :math:`p` lies between :math:`h'` and :math:`k'`, the only numbers that can come into consideration (§ 21, p. 176) as possible indices of :math:`p` in the net :math:`ABE` are those (positive proper fractional) numbers which lie between :math:`\frac{r}{v}` and :math:`\frac{s}{v}`. At least one such number occurs in the series

.. math::

   \frac{1}{v+1}, \frac{2}{v+1}, \ldots, \frac{v}{v+1};

the corresponding point, if it does not coincide exactly with :math:`p`, is still not noticeably distinct from :math:`p`, since otherwise it would have to be capable of being interposed between :math:`h'` and :math:`p` or between :math:`p` and :math:`k'`. The same holds for the denominators :math:`v+2, v+3, \ldots`; in general, the points corresponding to the numbers between :math:`\frac{r}{v}` and :math:`\frac{s}{v}`, insofar as their construction succeeds, will not differ noticeably from :math:`p`.

If one has not already encountered among the positive proper fractions with smaller denominator a number that represents the point :math:`p` exactly, it will accordingly be pointless to continue the trials beyond the denominator :math:`v+1`; and thus a finite number of constructions always leads to a number :math:`\xi` which, as index in the net :math:`ABE`, represents the point :math:`p` with sufficient accuracy. Finally, one computes a rational number :math:`x`, which as index in the net :math:`abe` specifies the point :math:`p` with sufficient accuracy, from the equation

.. math::

   \xi = \frac{(abeA) - (abeE)}{(abeB) - (abeE)} \frac{(abeB) - x}{(abeA) - x}.

Let a pencil of rays with a proper vertex now be assumed, and let three rays :math:`\alpha\beta\varepsilon` be held fixed in it. If :math:`\varrho` denotes an arbitrary ray of the pencil, the question arises whether :math:`\varrho` can be represented by an index in the net :math:`\alpha\beta\varepsilon`. Through a proper point :math:`p` of the ray :math:`\varrho` (as far removed as possible from the vertex of the pencil) lay a straight line cutting :math:`\alpha, \beta, \varepsilon` in :math:`a, b, e` respectively, and determine a rational number :math:`x` which, as index in the net :math:`abe`, reproduces the point :math:`p` exactly or else with sufficient accuracy; the number :math:`x`, conceived as index in the net :math:`\alpha\beta\varepsilon`, may be declared a sufficiently accurate representative of the ray :math:`\varrho`. One can always reduce to this determination whenever four elements :math:`a'b'e'p'` are given in a one-dimensional primitive form and it is asked whether an index in the net :math:`a'b'e'` belongs to :math:`p'`; for in the pencil :math:`\alpha\beta` one can construct the ray :math:`\varrho` such that the figures :math:`\alpha\beta\varepsilon\varrho` and :math:`a'b'e'p'` become projective, and one may then declare the number :math:`x` determined according to the above rule, conceived as index in the net :math:`a'b'e'`, to be a sufficiently accurate representative of the element :math:`p'`.

Since the possibility is hereby given of designating with sufficient accuracy, in every one-dimensional primitive form, the position of an arbitrary element relative to three fixed ones by an ordinary coordinate and consequently also by two homogeneous coordinates, the corresponding demand becomes fulfillable next for forms of the second stage as well. If, for instance, :math:`abce` are four points of a plane, of which no three lie in a straight line, and :math:`p` is a point of the plane :math:`abc` outside the straight lines :math:`bc, ca, ab`, one investigates how the ray :math:`ap` is situated relative to the rays :math:`ab, ac, ae`, the ray :math:`bp` relative to :math:`bc, ba, be`, and so forth. Once one has represented two of these rays as accurately as possible by indices in the respective nets, the three homogeneous coordinates corresponding to the two indices according to § 22 (p. 178) specify the position of the point :math:`p` with sufficient accuracy. If, finally, :math:`\mathrm{AB}\Gamma\Delta\mathrm{E}` denote five points of which no four lie in one plane, and :math:`p` a point outside the planes :math:`\mathrm{B}\Gamma\Delta, \Gamma\Delta\mathrm{A}, \Delta\mathrm{AB}, \mathrm{AB}\Gamma` or a plane outside the sheaves :math:`\mathrm{AB}\Gamma\Delta`, then from three determinations of indices there result the four homogeneous coordinates of an element coinciding exactly or approximately with :math:`p`; and when it is a question of designating the position of a straight line, two points or planes incident with it are used.

Moreover, as given elements one can in the last resort always regard a number of proper points which are to be represented as accurately as possible by proper points of the net :math:`\mathrm{AB}\Gamma\Delta\mathrm{E}`. In doing so one will take into account the relations holding among the given elements; if, for example, four points :math:`pqrs` are to lie in one plane, while :math:`pqr` do not lie in a straight line, then after the points :math:`pqr` and hence also the plane :math:`pqr` have been represented, one seeks directly only two of the three indices required for :math:`s`, while computing the third from the condition for the incidence of the plane :math:`pqr` and the point :math:`s`, and so forth.

For the sake of simplicity we shall consider only points as given. When these do not throughout coincide exactly with points of the net :math:`\mathrm{AB}\Gamma\Delta\mathrm{E}`—when, therefore, the figure corresponding to the coordinates ascertained does not agree exactly with the given figure—still the analytic investigation can refer only to the former, and its results will be confirmed on the latter *only approximately*. In every case, however, the following stipulations hold for the analytic investigation:

1. Every system of four real numbers—rational or irrational, yet not vanishing simultaneously—:math:`x_1 x_2 x_3 x_4` is called a mathematical point endowed with the homogeneous coordinates :math:`x_1 x_2 x_3 x_4` in the underlying coordinate system. Here all systems :math:`\varrho x_1, \varrho x_2, \varrho x_3, \varrho x_4`, where :math:`\varrho` denotes any finite and non-zero number—and only such—shall be representatives of one and the same point.

2. Of the mathematical points which satisfy a linear equation

   .. math::

      u_1 x_1 + u_2 x_2 + u_3 x_3 + u_4 x_4 = 0

   we say that they lie in a mathematical plane, and we call :math:`u_1 u_2 u_3 u_4` the homogeneous coordinates of this plane.

3. Of the mathematical points which are simultaneously contained in two planes—which thus satisfy two linear equations :math:`u_1 x_1 + u_2 x_2 + u_3 x_3 + u_4 x_4 = 0`, :math:`v_1 x_1 + v_2 x_2 + v_3 x_3 + v_4 x_4 = 0`—we say that they lie in a mathematical straight line.

Before making further stipulations, let us draw several consequences from these. Four mathematical points :math:`(x_1 x_2 x_3 x_4)`, :math:`(y_1 y_2 y_3 y_4)`, :math:`(z_1 z_2 z_3 z_4)`, :math:`(t_1 t_2 t_3 t_4)` lie in one plane\ [#f0201_1]_ if and only if the determinant :math:`\Sigma \pm x_1 y_2 z_3 t_4` vanishes. Three points :math:`(x_1 x_2 x_3 x_4)`, :math:`(y_1 y_2 y_3 y_4)`, :math:`(z_1 z_2 z_3 z_4)` lie in one straight line if and only if all determinants formed from any three columns of the array

.. math::

   \begin{matrix}
   x_1 & x_2 & x_3 & x_4 \\
   y_1 & y_2 & y_3 & y_4 \\
   z_1 & z_2 & z_3 & z_4
   \end{matrix}

vanish. If in a plane one takes three points :math:`(a_1 a_2 a_3 a_4)`, :math:`(b_1 b_2 b_3 b_4)`, :math:`(c_1 c_2 c_3 c_4)` which do not lie in a straight line, then all points of the plane are represented by the number systems

.. math::

   \varkappa a_1 + \lambda b_1 + \mu c_1, \qquad \varkappa a_2 + \lambda b_2 + \mu c_2, \qquad \varkappa a_3 + \lambda b_3 + \mu c_3, \\
   \varkappa a_4 + \lambda b_4 + \mu c_4

where :math:`\varkappa\lambda\mu` independently run through all real values, yet may not simultaneously become zero; the values :math:`\varrho\varkappa, \varrho\lambda, \varrho\mu`, where :math:`\varrho` is arbitrary but neither zero nor infinite—and only these—represent the same point as :math:`\varkappa\lambda\mu`. If in a straight line one takes two points :math:`(a_1 a_2 a_3 a_4)`, :math:`(b_1 b_2 b_3 b_4)`, then all points of the straight line are represented by the number systems

.. math::

   \varkappa a_1 + \lambda b_1, \qquad \varkappa a_2 + \lambda b_2, \qquad \varkappa a_3 + \lambda b_3, \qquad \varkappa a_4 + \lambda b_4

where :math:`\varkappa\lambda` independently run through all real values, yet may not simultaneously become zero; retaining the above meaning of :math:`\varrho`, the values :math:`\varrho\varkappa, \varrho\lambda`—and only these—represent the same point as :math:`\varkappa\lambda`. — If the expressions and notations relating to the incidence of the “elements”—point, straight line, plane—continue to be retained in the sense explained earlier, one recognizes that in the preceding remarks the words “point” and “plane” may be interchanged with one another, and that Theorems 1, 2, 4, 5, and 7–15 of the eighth section remain valid. Let the element :math:`(x_1 x_2 x_3 x_4)` be denoted by :math:`x`, and so forth. If four planes of a pencil are then given, and one takes two points :math:`x, y` on the axis of the pencil and four points :math:`p, q, r, s` respectively in those planes but outside the axis, then the quotient

.. math::

   \frac{(xypr)(xyqs)}{(xyqr)(xyps)},

where, for instance, :math:`(xypr)` denotes the determinant :math:`\Sigma \pm x_1 y_2 p_3 r_4`, represents a number dependent solely on the given planes. In view of this, one assigns

4. in the pencil whose axis contains the points :math:`x` and :math:`y`, to the four planes passing to the points :math:`p, q, r, s` (in this order), a definite cross-ratio, defined by the expression

   .. math::

      \frac{(xypr)(xyqs)}{(xyqr)(xyps)}.

Likewise,

5. on the straight line in which the planes :math:`u` and :math:`v` intersect, for the four points through which the planes :math:`\alpha, \beta, \gamma, \delta` (in this order) pass, the expression

   .. math::

      \frac{(uv\alpha\gamma)(uv\beta\delta)}{(uv\beta\gamma)(uv\alpha\delta)},

   which depends solely on these four points, is introduced as their cross-ratio.

If :math:`\alpha, \beta, \gamma, \delta` are the planes :math:`xyp, xyq, xyr, xys`, one may choose:

.. math::

   \alpha_1 = \Sigma \pm x_2 y_3 p_4, \qquad \alpha_2 = -\Sigma \pm x_1 y_3 p_4, \qquad \alpha_3 = \Sigma \pm x_1 y_2 p_4, \\
   \alpha_4 = -\Sigma \pm x_1 y_2 p_3

and so forth, and obtains:

.. math::

   (uv\alpha\gamma) = -\begin{vmatrix}
   u_1 & u_2 & u_3 & u_4 \\
   v_1 & v_2 & v_3 & v_4 \\
   \alpha_1 & \alpha_2 & \alpha_3 & \alpha_4
   \end{vmatrix}
   \begin{vmatrix}
   x_1 & x_2 & x_3 & x_4 \\
   y_1 & y_2 & y_3 & y_4 \\
   r_1 & r_2 & r_3 & r_4
   \end{vmatrix}
   = -\begin{vmatrix}
   u_x & u_y & u_r \\
   v_x & v_y & v_r \\
   \alpha_x & \alpha_y & \alpha_r
   \end{vmatrix},

where, for instance, :math:`u_x = u_1 x_1 + u_2 x_2 + u_3 x_3 + u_4 x_4`. Since :math:`\alpha_x = \alpha_y = 0` and :math:`\alpha_r = -(xypr)`, we get

.. math::

   (uv\alpha\gamma) = (xypr)(u_x v_y - u_y v_x),

and likewise

.. math::

   (uv\beta\delta) = (xyqs)(u_x v_y - u_y v_x)

and so forth. The difference :math:`u_x v_y - u_y v_x` is not zero; consequently the planes :math:`\alpha\beta\gamma\delta` have the same cross-ratio as the perspective range of points on the straight line :math:`uv`. One concludes from this: any two perspective ranges of points have the same cross-ratio, and likewise any two perspective pencils of planes.

6. The fixed cross-ratio of all ranges of points and pencils of planes that lie in perspective with four rays of a pencil of rays is called the cross-ratio of the four rays.

The cross-ratio of four elements :math:`abcd` of a one-dimensional primitive form is therefore equal to the cross-ratio of every projective figure. It shall also be called the index of :math:`d` in the net :math:`abc`; if its value is an integer :math:`n`, :math:`d` shall be called the :math:`n^{\mathrm{th}}` element of the net :math:`abc`.

7. If :math:`abcd` are four elements in a one-dimensional primitive form, the pairs :math:`ab` (or :math:`ba`) and :math:`cd` (or :math:`dc`) are said to be separated or not separated according as the cross-ratio of :math:`abcd` is negative or positive.

The words “point” and “plane” can now again be interchanged everywhere with one another.

The concepts thus introduced are again called graphic or projective. From them all concepts and designations that we had introduced in projective geometry are now likewise derived in the same way. This is of course admissible only because all graphic theorems—*and indeed now without any reservation*—remain valid, as shall first be briefly shown.

Namely, the cross-ratio of four points :math:`pqrs` of a straight line can be brought into a simple form if one introduces two further points :math:`ab` of the straight line and then sets, for :math:`i = 1, 2, 3, 4`,

.. math::

   p_i = a_i + \varkappa b_i, \qquad q_i = a_i + \lambda b_i, \qquad r_i = a_i + \mu b_i, \qquad s_i = a_i + \nu b_i,

whereby, using temporarily two arbitrary points :math:`xy` on a straight line not intersecting the former, that cross-ratio becomes

.. math::

   \frac{(xypr)(xyqs)}{(xyqr)(xyps)} = \frac{(\varkappa - \mu)(\lambda - \nu)}{(\lambda - \mu)(\varkappa - \nu)}.

From this form one immediately derives the connection between the cross-ratios arising by permutation of the points :math:`pqrs`, as stated in § 21 (p. 173), and carries it over to arbitrary one-dimensional primitive forms. One further proves for five elements :math:`pqrst` of a one-dimensional primitive form that the cross-ratios of the three figures :math:`pqst, pqtr, pqrs` yield unity as their product. From this follows the truth of the last four theorems of § 7. Of the graphic theorems of the ninth section only one need be proved here, say the third; retaining the notation used there, the cross-ratios of the figures :math:`KLii'`, :math:`LJkk'`, :math:`JKll'` yield the product unity (cf. the consideration on p. 178); hence if the first cross-ratio is negative and the second positive, the third is negative. The graphic theorems of §§ 10–12 are deduced from the preceding graphic theorems. — Figures with equal cross-ratio are projective. The cross-ratio of four harmonic elements is negative and equal to its reciprocal value, hence :math:`= -1`. Any four elements with cross-ratio :math:`-1` are harmonic.

Retaining the previous notation, one finds:

.. math::

   \overset{abs}{\operatorname{ind}}\, p = \frac{(xyas)(xybp)}{(xybs)(xyap)} = \frac{\nu}{\varkappa}, \qquad
   \overset{abs}{\operatorname{ind}}\, q = \frac{\nu}{\lambda}, \qquad
   \overset{abs}{\operatorname{ind}}\, r = \frac{\nu}{\mu},

.. math::

   \overset{pqr}{\operatorname{ind}}\, a = \frac{(xypr)(xyqa)}{(xyqr)(xypa)} = \frac{(\mu - \varkappa)\lambda}{(\mu - \lambda)\varkappa} = \frac{\frac{\nu}{\varkappa} - \frac{\nu}{\mu}}{\frac{\nu}{\lambda} - \frac{\nu}{\mu}};

if, therefore, in the net :math:`abs` the index of :math:`r` lies between the indices of :math:`p` and :math:`q`, then the cross-ratio of the points :math:`pqra` is negative, and the pairs :math:`pq` and :math:`ra` are separated. — The points :math:`pqra` are harmonic under the condition

.. math::

   \frac{2}{\mu} = \frac{1}{\varkappa} + \frac{1}{\lambda}.

This is satisfied, among other cases, when :math:`p, q, r` have the indices :math:`n - 1, n + 1, n` in the net :math:`abs`, where :math:`n` denotes an integer; that is, under the present definition of integer indices as well, the :math:`(n - 1)^{\mathrm{st}}` point of the net is harmonically separated from the :math:`(n + 1)^{\mathrm{st}}` by the :math:`n^{\mathrm{th}}` and the zero point, so the definition coincides with the earlier one. If now on a straight line the points :math:`AB_1` are separated by :math:`B_0 P`—so that the cross-ratio of the points :math:`AB_1 B_0 P` is negative, and consequently that of the points :math:`AB_0 B_1 P` is greater than unity—and if further :math:`n` is the greatest positive integer not exceeding the index of :math:`P` in the net :math:`AB_0 B_1`, and :math:`B_n` is the :math:`n^{\mathrm{th}}` and :math:`B_{n+1}` the :math:`(n + 1)^{\mathrm{st}}` point of the net :math:`AB_0 B_1`, then either :math:`B_n` coincides with :math:`P`, or (the index of :math:`P` falls between :math:`n` and :math:`n + 1` and) :math:`B_n B_{n+1}` are separated by :math:`AP`. Hereby that graphic theorem of § 15 (p. 120) is proved which from the standpoint taken there could not be deduced from graphic theorems, and all the remaining graphic theorems that we derived in §§ 15–18 follow immediately from it. — The pairs :math:`pq` and :math:`rs` are equivalent for :math:`a` under the condition

.. math::

   \frac{1}{\lambda} + \frac{1}{\mu} = \frac{1}{\varkappa} + \frac{1}{\nu}, \qquad \text{or } \frac{1}{\varkappa} - \frac{1}{\lambda} = \frac{1}{\mu} - \frac{1}{\nu}.

In order to be able to extend all theorems of § 21 to irrational indices, we observe that

.. math::

   \overset{apq}{\operatorname{ind}}\, r = \overset{rqp}{\operatorname{ind}}\, a = \frac{(\varkappa - \mu)\lambda}{(\varkappa - \lambda)\mu} = \frac{\frac{1}{\varkappa} - \frac{1}{\mu}}{\frac{1}{\varkappa} - \frac{1}{\lambda}},

and define for an arbitrary position of the five points

.. math::

   \overset{a}{\operatorname{ind}} \binom{rs}{pq} = \frac{\frac{1}{\mu} - \frac{1}{\nu}}{\frac{1}{\varkappa} - \frac{1}{\lambda}},

so that

.. math::

   \overset{a}{\operatorname{ind}} \binom{pr}{pq} = \overset{apq}{\operatorname{ind}}\, r

and consequently, whenever the pairs :math:`pq` and :math:`rt` are equivalent for :math:`a`:

.. math::

   \overset{a}{\operatorname{ind}} \binom{rs}{pq} = \overset{a}{\operatorname{ind}} \binom{rs}{rt} = \overset{art}{\operatorname{ind}}\, s,

a definition which for the point-ranges considered in § 21 is easily brought into agreement with the one given there. The theorems given in § 21 are now recognized as valid also for indices that are not throughout rational—first in the range of points, and in consequence also in the pencil of rays and the pencil of planes. Thereby, finally, the restrictions in § 22 also fall away according to which the ratios of coordinates had to be rational numbers and only those elements were representable by coordinates which arose by certain constructions from the elements determining the coordinate system. The concept of coordinates is extended in such a way that a coordinate system can be formed from any five points of which no four lie in one plane, whereby the cross-ratios are computed from the coordinates in the same way in every coordinate system and the condition for the incidence of point and plane always possesses the exact same form.

Through the preceding stipulations, the nuclear concepts of projective geometry have attained that more comprehensive meaning to which reference was made at the end of the fifteenth section. To be able to state the theorem discussed there, all that is still needed is the stipulation that,

8. when :math:`abc` are proper points on a straight line, with :math:`c` lying between :math:`a` and :math:`b`, every point of the straight line :math:`ab` not separated from :math:`c` by :math:`a` and :math:`b` is called a “point of the segment :math:`ab`” or a “point lying between :math:`a` and :math:`b`,” and

9. when :math:`d` and :math:`e` are points of the segment :math:`ab`, every point :math:`f` of the straight line :math:`ab` separated from :math:`a` or :math:`b` by :math:`d` and :math:`e` is called a “point lying between :math:`d` and :math:`e`.”

For the points of the segment :math:`ab`, Theorems 6–18 and Definition 4 of the first section hold; for the proof one can introduce the indices in the net :math:`abc`, whereby the points of the segment :math:`ab` correspond to all positive values and the index of :math:`f` falls between the indices of :math:`d` and :math:`e` (cf. § 21, p. 176). Let us now take within a straight segment :math:`AB` the improper point :math:`E`, and assume that on the straight line :math:`AB` points :math:`A_1 A_2 A_3 \ldots` are defined in unlimited number. In the net :math:`ABE` let :math:`a_1 a_2 a_3 \ldots` be the indices of the points :math:`A_1 A_2 A_3 \ldots`; these positive numbers possess a positive lower bound :math:`c`, such that none of those numbers falls below the value :math:`c`, whereas, if :math:`d` denotes any number lying above :math:`c`, not all numbers :math:`a_1 a_2 a_3 \ldots` lie above :math:`d`. If one assigns to the indices :math:`c` and :math:`d` the points :math:`C` and :math:`D`, then :math:`C` either falls at :math:`B` or between :math:`A` and :math:`B`; no point of the sequence :math:`A_1 A_2 A_3 \ldots` lies between :math:`B` and :math:`C`; and not all points of the sequence lie between :math:`A` and :math:`D`. With this the theorem formulated in § 15 (pp. 125 f.) is proved, and at the same time also the more general theorem:

If three elements :math:`ABF` are given in a one-dimensional primitive form, and if one can define in this form elements :math:`A_1 A_2 A_3 \ldots` in unlimited number which are separated from :math:`F` by :math:`A` and :math:`B`, then there exists an element :math:`C`, separated from :math:`F` by :math:`A` and :math:`B` or identical with :math:`B`, such that however the element :math:`D` separated from :math:`F` and :math:`A` by :math:`C` may be situated in the form, not all elements of the sequence :math:`A_1 A_2 A_3 \ldots` are separated from :math:`F` by :math:`A` and :math:`D`, whereas no element of the sequence is separated from :math:`F` by :math:`B` and :math:`C`.

One can apply this theorem, for example, in finding the double elements of an involution in a one-dimensional primitive form. The involution is determined by two pairs of elements; if the pairs are separated, no double elements exist (§ 16, p. 131). Accordingly, let the point pairs :math:`a\alpha, b\beta` be given, say on a straight line :math:`h`, in non-separated position; let the pairs :math:`a\beta, b\alpha` be separated.

.. picture:: 0207.g1.png
   :class: archival-plate
   :alt: Unnumbered diagram showing straight line h with points a, b, c, f, gamma, beta, alpha
   :caption: Unnumbered diagram (p. 197): locating the double point :math:`f` of an involution determined by non-separated pairs :math:`a\alpha, b\beta`.

If one takes on :math:`h` the point :math:`c` between :math:`b` and :math:`\beta` for the limit point :math:`a`, and calls :math:`\gamma` the homologous point in the involution determined by the pairs :math:`a\alpha, b\beta`, then for :math:`a` the point :math:`\gamma` also lies between :math:`b` and :math:`\beta` (§ 16, p. 131), and consequently :math:`\gamma` lies either between :math:`b` and :math:`c` or between :math:`c` and :math:`\beta`. If we consider only those positions of :math:`c` for which the latter occurs, and call :math:`f` the point of the straight line :math:`h` between :math:`b` and :math:`\beta` determined by this set of points according to the preceding theorem, then :math:`f` lies between :math:`c` and :math:`\gamma` (for no point :math:`c` lies between :math:`\beta` and :math:`\gamma`); to every point between :math:`b` and :math:`f` there corresponds in the involution a point between :math:`\beta` and :math:`f`, and conversely; consequently :math:`f` corresponds to itself, and likewise (§ 16, p. 131) the fourth harmonic point :math:`g` to :math:`a\alpha f`. *Thus, if two non-separated pairs of elements are given in a one-dimensional primitive form, the involution determined by them possesses two double elements.* The question of the double elements of two superposed one-dimensional primitive forms which are projective, yet neither equivalent nor involutory, can be reduced to the case of the involution; for such double elements must simultaneously become double elements of the involution determined by the given projectivity according to the last theorem of § 16, and conversely\ [#f0207_1]_.

The same result regarding the involution is reached from the equality of the cross-ratios :math:`(ab\beta x)` and :math:`(\alpha\beta b\xi)` for conjugate elements :math:`x\xi`. If for brevity one sets the negative quantity :math:`(a\beta b\alpha) = -m`, then

.. math::

   (ab\beta x) = 1 - (a\beta bx),

.. math::

   (\alpha\beta b\xi) = \frac{(\alpha\beta ba)}{(\alpha\beta\xi a)} = \frac{1 + m}{1 - (a\beta\xi\alpha)} = \frac{1 + m}{1 + \frac{m}{(a\beta b\xi)}},

.. math::

   \bigl(1 - (a\beta bx)\bigr)\bigl(m + (a\beta b\xi)\bigr) = (1 + m)(a\beta b\xi).

If :math:`x` becomes a double point, so that :math:`(a\beta bx)` and :math:`(a\beta b\xi)` become equal to one and the same number :math:`\varphi`, there results :math:`\varphi^2 + 2m\varphi = m` and

.. math::

   \varphi = -m \pm \sqrt{m(m + 1)}.

These two values of :math:`\varphi` are the coordinates of the double points :math:`f` and :math:`g` in the net :math:`a\beta b`. Since :math:`m(m + 1) < (1 + m)^2`, to the upper sign corresponds a value :math:`(a\beta bf)` between :math:`0` and :math:`1`, and to the lower a value :math:`(a\beta bg) < -m`.

Both values are in general *irrational*, and the question therefore arises what they signify geometrically. Here we may restrict ourselves to the case in which the given points :math:`a, \alpha, b, \beta` are proper points of a straight line; :math:`m` is then a positive rational number and, conceived as index in the net :math:`a\beta b`, designates the position of the point :math:`\alpha` or of a point not noticeably distinct from :math:`\alpha` which takes the place of :math:`\alpha` for the further consideration. The index of :math:`f` in that net,

.. math::

   (a\beta bf) = x, \qquad \text{where } 0 < x < 1,

is in general irrational, yet even when it is rational, it may happen that it demands more constructions than the figure permits to be carried out.

.. picture:: 0208.g1.png
   :class: archival-plate
   :alt: Unnumbered diagram showing collinear points a, b, A_v, f', B_v, e_2, e_1, beta, alpha
   :caption: Unnumbered diagram (p. 198): rational harmonic approximation of an irrational double point :math:`f'` within threshold segment :math:`A_v B_v`.

One now determines the positive integer :math:`\lambda` so large that the point :math:`e_1` corresponding to the index :math:`\lambda` in the net :math:`\beta ab` bounds with :math:`\beta` a segment not greater than the segment :math:`MN` defined on p. 188. If in the net :math:`a\beta e_1` the points :math:`e_2, e_3, \ldots` correspond to the indices :math:`2, 3, \ldots`, then

.. math::

   (a\beta be_1) = \frac{1}{\lambda}, \qquad (a\beta be_2) = \frac{2}{\lambda}, \qquad (a\beta be_3) = \frac{3}{\lambda}, \ldots;

the forms :math:`ae_1\beta e_2`, :math:`ae_2 e_1 e_3`, :math:`ae_3 e_2 e_4`, :math:`\ldots` are harmonic, and by § 14 (p. 117) the segments :math:`e_1 e_2, e_2 e_3, \ldots` are smaller than the segment :math:`\beta e_1`, hence also smaller than :math:`MN`. In the series

.. math::

   0, \quad \frac{1}{w}, \quad \frac{2}{w}, \quad \ldots, \quad \frac{w - 1}{w}, \quad 1

let :math:`a_w, a_w + \frac{1}{w}` be those numbers between which :math:`x` lies, let :math:`A_w` and :math:`B_w` be the corresponding points, and in the series :math:`2, 3, \ldots, \lambda` let :math:`v` be the first number for which the segment :math:`A_v B_v` turns out to be not greater than :math:`MN`. If then :math:`x` is not to be found among the numbers

.. math::

   \frac{1}{2}; \quad \frac{1}{3}, \frac{2}{3}; \quad \ldots, \quad \frac{1}{v}, \frac{2}{v}, \ldots, \frac{v - 1}{v},

let :math:`f'` denote a proper point between :math:`A_v` and :math:`B_v`; of the points conjugate to :math:`A_v` and :math:`B_v` in the involution, one lies outside the segment :math:`A_v B_v`, while the other—say the one conjugate to :math:`A_v`—falls between :math:`A_v` and :math:`B_v` and is thus not noticeably distinct from :math:`f'`. Since accordingly :math:`A_v f'` are approximately to be regarded as a pair of the involution, :math:`f'` is not noticeably distinct from its conjugate point and possesses at least approximately the properties of the point :math:`f`. For this reason, in the application of analytic geometry, the proper point which we just called :math:`f'` is denoted outright by :math:`f` and regarded as the point corresponding to the index :math:`x`, hence as the double point of the involution. — According to the exposition on p. 189, this result can be carried over to arbitrary involutions in one-dimensional primitive forms.

In order to conceive the question just touched upon in full generality, I assume that by analytic means a point :math:`f` has been determined which stands in a prescribed projective relation to a figure given by proper elements of a net :math:`\mathrm{AB}\Gamma\Delta\mathrm{E}` (cf. p. 190). We then have for that point coordinates :math:`f_1 f_2 f_3 f_4` whose ratios are real, yet need not be rational, or at any rate need not be suited to exact construction. The preceding example may suffice to make clear that there always exists a proper point—or a point representable by proper rays—which stands exactly or approximately in the required relation to the given figure. In the application of analytic geometry this point is denoted outright by :math:`f` and regarded as the geometric representative of the system of values :math:`f_1 f_2 f_3 f_4`.

The given figure can be enlarged by the point now denoted by :math:`f`, and the enlarged figure subjected anew to analytic treatment. If, however, one seeks to ascertain coordinates in the net :math:`\mathrm{AB}\Gamma\Delta\mathrm{E}` in accordance with the original stipulations, their ratios do not always turn out rational, and in any event need not agree with the ratios of the numbers :math:`f_1 f_2 f_3 f_4`—which we have just set up as coordinates of :math:`f`. The contradiction lying herein is removed only by taking proper account of the imprecision attaching to coordinates. Every determination of coordinates was reduced to the problem of representing, in the joining line of two proper points :math:`B, E`, the position of the proper point :math:`p` lying between :math:`B` and :math:`E` by an index in the net :math:`ABE`, where we took :math:`A` outside the segment :math:`BE`. When :math:`\frac{r}{v}` and :math:`\frac{s}{v}` were the indices of two proper points :math:`h'` and :math:`k'` between which :math:`p` lies, such that within the segment :math:`h'k'` individual points can no longer be distinguished from one another, and a proper point could be constructed for the rational number :math:`\xi` lying between :math:`\frac{r}{v}` and :math:`\frac{s}{v}`, that point was not noticeably distinct from :math:`p`, and we therefore took :math:`\xi` as coordinate of :math:`p` in the net :math:`ABE`. We must now broaden this stipulation to the effect that every number :math:`\xi'`—rational or irrational—lying between :math:`\frac{r}{v}` and :math:`\frac{s}{v}` can with equal right be taken as coordinate of :math:`p`; for if one seeks to represent :math:`\xi'` within the segment :math:`BE` in the manner discussed just above, one arrives at a point not noticeably distinct from :math:`p`. Thereby we assign to the point :math:`p` a continuous range of numbers, each of which reproduces the position of :math:`p` with sufficient accuracy; and coordinate ratios in general, since each may be taken arbitrarily from a certain range of numbers, acquire that indeterminacy which is conditioned by the imprecision of geometric concepts already emphasized at the close of the Introduction. Calculation infers from given numerical relations others that unconditionally coexist with them, and produces from given numbers others that correspond with complete exactness to prescribed relations with the given numbers; yet the translation of the figure into numbers and the return from the results of calculation to the figure cannot take place with equal accuracy.

In the foregoing we have taken only graphic constructions into consideration, yet those connected with the concept of congruence are no less affected by imprecision. If, as in § 20 (p. 162), :math:`ABDEaa'` denote proper points of a plane such that :math:`Aaa'` lie in a straight line, :math:`A` between :math:`a` and :math:`a'`, :math:`B` and :math:`D` on the same side of :math:`aa'`, :math:`a` and :math:`E` on opposite sides of :math:`AB`, :math:`aB` and :math:`AD` stand perpendicular to :math:`aa'`, and the figures :math:`ABa`, :math:`BAE` are congruent, then in Euclidean geometry the leg :math:`AE` coincides with the leg :math:`AD`, in Gauss’s geometry it falls between the legs :math:`AD` and :math:`Aa`, and in Riemann’s between the legs :math:`AD` and :math:`Aa'`. Accordingly the cross-ratio :math:`A(BDaE)` is either zero, or negative, or positive. Experiment teaches that the legs :math:`AD` and :math:`AE` coincide or at least do not noticeably diverge. We are therefore entitled to take the value of that cross-ratio—the index of the ray :math:`AE` in the net :math:`A(BDa)`—arbitrarily from a continuous range of positive and negative numbers lying in a certain neighborhood of zero; yet we are not compelled to set it strictly equal to zero, as Euclidean geometry demands—which, to be sure, possesses sufficient accuracy for the figures considered by us (cf. § 1, p. 18).

.. picture:: 0211.g1.png
   :class: archival-plate
   :alt: Fig. 69: Orthogonal rays aB and AD on line aa' with ray AE distinguishing Euclidean, Gaussian, and Riemannian geometries
   :caption: Fig. 69.

----

Errata
------

| Page 37, heading, read “Sheaf of Rays” (*Strahlenbündel*) instead of “Sheaf of Planes” (*Ebenenbündel*).
| Page 64, heading, read “*Anwendung*” instead of “*Anwenduug*”.
| Page 119, footnote, read “*Calcul*” instead of “*Calcul*”.
| Page 185, line 9 from top, read :math:`p_1` instead of :math:`p_2`.
| Page 185, line 11 from top, read :math:`p_2` instead of :math:`p_1`.

----

.. [#f0201_1] The adjective “mathematical” will be omitted before points, straight lines, and planes in what follows; by contrast, proper elements or elements defined by proper elements will be specially marked.

.. [#f0207_1] Cf. *Zeitschrift f. Math. u. Phys.*, vol. 27, p. 124.

.. toctree::
   :hidden:

   de
   summary
   notes
