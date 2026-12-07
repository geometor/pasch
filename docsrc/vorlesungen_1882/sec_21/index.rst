:layout: book
:type: section
:title: § 21. Cross-Ratios
:nav_title: § 21
:canonical_id: § 21
:breadcrumb_title: § 21
:order: 23
:excerpt: Introduces numerical indices and projective cross-ratios directly from harmonic nets (following von Staudt and Möbius), proving the algebraic identities, permutation laws, and order-sign criterion of cross-ratios.
:folios: 0174, 0175, 0176, 0177, 0178, 0179, 0180, 0181, 0182, 0183, 0184, 0185, 0186
:page: 164–176
:tracks: English: index | German: de | Summary: summary | Notes: notes
:card_image: 0175.g1.png
:media_style: dark-plate

.. _vorlesungen_1882-sec_21-en:
.. _pasch-sec_21-en:
.. _pasch-sec_21:
.. _pasch-sec-21-en:
.. _pasch-sec-21:

§ 21. Cross-Ratios
==================

.. rubric:: Moritz Pasch — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 21 (pp. 164–176)

Among the concepts that serve for the description of phenomena, the mathematical concepts form an independent group. They can be linked to one another by a series of relations without needing to bring in any other concepts.

In the same way, within mathematics one may detach the group of those concepts with which the theory of numbers (arithmetic, algebra, analysis) is concerned. Geometry adjoins other concepts peculiar to itself; these, however, do not constitute an independent group, inasmuch as they are brought into connection not merely among themselves, but with the aid of the concepts of number, whereby the application of the theory of numbers to geometry is conditioned.

Number is most frequently employed in geometry in measurement. All measurements can be reduced to the simplest case, in which a figure—for instance, a straight segment—is composed out of several congruent ones and the latter are counted. The laying off of congruent segments end to end along a straight line is a construction by which, relying upon Axiom IV in § 13, one can introduce numbers for the points of the straight line. Yet the concepts of the net and of equivalent pairs introduced in § 15 offer us another means for introducing numbers, in the first instance for the elements of one-dimensional primitive forms, by repeatedly carrying out a certain projective construction and counting the number of constructions.

Let :math:`ua_0a_1` be arbitrary elements of a one-dimensional primitive form. If we make the pairs :math:`a_0a_1, a_1a_2, a_2a_3, \ldots` equivalent for the limit element :math:`u`, a net arises. We will first extend this concept by likewise making the pairs :math:`a_1a_0, a_0b_1, b_1b_2, \ldots` equivalent for the limit element :math:`u`. The newly added elements :math:`b_1, b_2, \ldots`, distinct from one another and from :math:`ua_0a_1a_2a_3\ldots`, may also be denoted by

.. math::

   a_{-1}, a_{-2}, \ldots

and called the :math:`(-1)^{\mathrm{st}}, (-2)^{\mathrm{nd}}, \ldots` elements of the net :math:`ua_0a_1`. *If* :math:`\lambda` *and* :math:`\mu` *now represent arbitrary integers, then the pairs* :math:`a_\lambda a_{\lambda+1}` *and* :math:`a_\mu a_{\mu+1}` *are equivalent for* :math:`u`; *the form* :math:`a_{\lambda-1}a_{\lambda+1}a_\lambda u` *is harmonic; given three elements* :math:`ua_0a_\lambda`, *the element* :math:`a_1` *can be uniquely determined so that* :math:`a_\lambda` *becomes the* :math:`\lambda^{\mathrm{th}}` *element of the net* :math:`ua_0a_1`. — If in the same form an element :math:`p` is taken arbitrarily, distinct from :math:`u`, then one can specify the integer :math:`n` such that the :math:`n^{\mathrm{th}}` element of the net either coincides with :math:`p` or is separated from the :math:`(n+1)^{\mathrm{st}}` by :math:`p` and :math:`u`. For if :math:`p` is distinct from :math:`a_0, a_1, b_1`, then either :math:`a_0a_1` are separated by :math:`pu`, or :math:`a_0p` by :math:`a_1u`, or :math:`a_1p` by :math:`a_0u`; in the first case :math:`n = 0`, the second is settled in § 15 (p. 120); in the third case, since :math:`a_1b_1` and :math:`a_0u` are separated, :math:`b_1p` are not separated by :math:`a_0u`, but rather either :math:`a_0b_1` are separated by :math:`pu`—in which case one must take :math:`n = -1`—or :math:`a_0p` are separated by :math:`b_1u`, so that one can apply the cited theorem of § 15 to the net :math:`ua_0b_1`.

.. picture:: 0175.g1.png
   :class: archival-plate
   :alt: Unnumbered diagram showing net elements a_{-2}, a_{-1}, a_0, a_1, a_2, u on a line
   :caption: Unnumbered diagram (p. 165): net elements :math:`a_{-2}, a_{-1}, a_0, a_1, a_2` and limit element :math:`u`.

In Euclidean geometry the case is of special interest in which :math:`a_0` and :math:`a_1` are proper points and :math:`u` is placed at the absolute point of the straight line :math:`a_0a_1`. Equivalence with the limit point :math:`u` and the corresponding points :math:`a_0a_1` is there, by § 19 (p. 146), a direct congruence on the straight line :math:`a_0a_1`; hence the pairs :math:`a_\lambda a_{\lambda+1}` and :math:`a_\mu a_{\mu+1}` are directly congruent. The absolute value of the number :math:`\lambda` states into how many segments directly congruent to :math:`a_0a_1` the segment from :math:`a_0` to :math:`a_\lambda` (for positive :math:`\lambda`) or the segment from :math:`a_\lambda` to :math:`a_0` (for negative :math:`\lambda`) can be decomposed. The number :math:`\lambda` is therefore called the ratio of the two segments :math:`a_0a_\lambda` and :math:`a_0a_1`, and further the number :math:`\frac{\lambda}{\mu}` is called the ratio of the segments :math:`a_0a_\lambda` and :math:`a_0a_\mu`, where each segment may be replaced by a directly congruent one.

If, however, :math:`p` is the :math:`\lambda^{\mathrm{th}}` element of the arbitrary net :math:`ua_0a_1`, we shall call the integer :math:`\lambda`, completely determined by :math:`ua_0a_1p`, the index of the element :math:`p` in the net :math:`ua_0a_1`, or also the index of the pairs :math:`a_0p, a_0a_1` for the limit element :math:`u`, and write:

.. math::

   \overset{ua_0a_1}{\operatorname{ind}} p = \overset{u}{\operatorname{ind}} \binom{a_0 p}{a_0 a_1} = \lambda,

so that

.. math::

   \overset{u}{\operatorname{ind}} \binom{a_0 a_0}{a_0 a_1} = 0, \quad \overset{u}{\operatorname{ind}} \binom{a_0 a_1}{a_0 a_1} = 1.

Here the pair :math:`a_0a_1` may be called the unit pair. If :math:`\alpha\beta` denotes a pair equivalent to the unit pair for :math:`u` in the same form (:math:`\alpha, \beta` distinct from each other and from :math:`u`), then the element :math:`a_1` and consequently the unit pair altogether can be uniquely determined by the elements :math:`\alpha\beta a_0`. With regard to this we shall also call the number :math:`\lambda` the index of the pairs :math:`a_0p, \alpha\beta` for the limit element :math:`u`, in symbols

.. math::

   \lambda = \overset{u}{\operatorname{ind}} \binom{a_0 p}{\alpha\beta},

and call :math:`\alpha\beta` a unit pair. Every pair equivalent to :math:`\alpha\beta` for :math:`u` is a unit pair. For a non-zero index all unit pairs are equivalent for :math:`u`.

In the present section only elements of one and the same one-dimensional primitive form are taken into consideration. The equation

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = 0

then means that :math:`p` and :math:`q` coincide. The equation

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = 1

means that the pairs :math:`pq` and :math:`\alpha\beta` are equivalent for :math:`u`. Finally, the equation

.. math::

   \overset{u}{\operatorname{ind}} \binom{\alpha\gamma}{\alpha\beta} = -1

represents the harmonic position of the elements :math:`\beta\gamma\alpha u`. Throughout, :math:`\alpha\beta\gamma pq` are always distinct from :math:`u`, and :math:`\alpha` from :math:`\beta`.

*If three distinct elements* :math:`pqu` *are given, one can determine a unit pair* :math:`\alpha\beta` *such that the index of the pairs* :math:`pq, \alpha\beta` *for* :math:`u` *equals any arbitrary non-zero integer* :math:`\lambda`. Namely, one can determine :math:`r` so that :math:`q` becomes the :math:`\lambda^{\mathrm{th}}` element of the net :math:`upr`, and one then need only make :math:`\alpha\beta` equivalent to :math:`pr` for :math:`u`.

*If the pairs* :math:`pq, p'q'` *are equivalent for the limit element* :math:`u`, *and*

.. math::

   \lambda = \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta},

*then also*

.. math::

   \lambda = \overset{u}{\operatorname{ind}} \binom{p'q'}{\alpha\beta}.

For if one makes the pairs :math:`pr` and :math:`p'r'` equivalent to :math:`\alpha\beta` (and hence also to each other) for :math:`u`, then first

.. math::

   \lambda = \overset{u}{\operatorname{ind}} \binom{pq}{pr}.

This equation expresses a projective property of the figure :math:`upqr` and must therefore also hold for every projective figure. Now :math:`pp', qq', rr'` are pairs of homologous elements of an equivalence with the limit element :math:`u` (§ 16, p. 132), and consequently the forms :math:`upqr` and :math:`up'q'r'` are projective; therefore

.. math::

   \lambda = \overset{u}{\operatorname{ind}} \binom{p'q'}{p'r'} = \overset{u}{\operatorname{ind}} \binom{p'q'}{\alpha\beta}.

Conversely: *If the pairs* :math:`pq` *and* :math:`p'q'`, *referred to a certain unit pair, yield one and the same index for* :math:`u`, *then the pairs* :math:`pq` *and* :math:`p'q'` *are equivalent for* :math:`u`. For if one makes the pair :math:`pr` equivalent to the unit pair and the pair :math:`ps` equivalent to :math:`p'q'` for :math:`u`, there follows:

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{pr} = \overset{u}{\operatorname{ind}} \binom{p'q'}{pr} = \overset{u}{\operatorname{ind}} \binom{ps}{pr},

that is, the elements :math:`q` and :math:`s` have the same index in the net :math:`upr`; hence they cannot be distinct from each other.

Accordingly, in the index of the two pairs :math:`pq` and :math:`\alpha\beta` for :math:`u`, one may replace not only :math:`\alpha\beta`, but also :math:`pq`, by any pair equivalent to it for :math:`u`, and by no other. Thus, if one interchanges :math:`\alpha\beta` with :math:`\beta\alpha` or :math:`pq` with :math:`qp`, the index, if it is not zero, will undergo a change. Let, say,

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = \lambda

be positive. If one then makes the pairs :math:`a_1a_0, a_0b_1, b_1b_2, \ldots, b_{\lambda-1}b_\lambda` equivalent to :math:`\alpha\beta` for :math:`u`, so that

.. math::

   \lambda = \overset{u}{\operatorname{ind}} \binom{a_0 b_\lambda}{a_0 b_1} = \overset{u}{\operatorname{ind}} \binom{a_0 b_\lambda}{\alpha\beta},

and hence :math:`a_0b_\lambda` becomes equivalent to :math:`pq` for :math:`u`, while moreover :math:`b_\lambda b_{\lambda-1}, b_{\lambda-1}b_{\lambda-2}, \ldots, b_1a_0, a_0a_1` are equivalent to :math:`\beta\alpha` and :math:`b_\lambda a_0` to :math:`qp`, then :math:`b_\lambda` is the :math:`(-\lambda)^{\mathrm{th}}` point of the net :math:`ua_0a_1`, and :math:`a_0` is the :math:`\lambda^{\mathrm{th}}` point of the net :math:`ub_\lambda b_{\lambda-1}`, that is,

.. math::

   \overset{u}{\operatorname{ind}} \binom{a_0 b_\lambda}{a_0 a_1} = -\lambda, \quad \overset{u}{\operatorname{ind}} \binom{b_\lambda a_0}{b_\lambda b_{\lambda-1}} = \lambda,

or

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\beta\alpha} = -\lambda, \quad \overset{u}{\operatorname{ind}} \binom{qp}{\beta\alpha} = \lambda

and consequently

.. math::

   \overset{u}{\operatorname{ind}} \binom{qp}{\alpha\beta} = -\overset{u}{\operatorname{ind}} \binom{qp}{\beta\alpha} = -\lambda.

One obtains the same relations if one assumes

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = \lambda = -\mu

to be negative. Thus, whenever the pairs :math:`pq, \alpha\beta` possess an index for :math:`u`, we have

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = -\overset{u}{\operatorname{ind}} \binom{pq}{\beta\alpha} = \overset{u}{\operatorname{ind}} \binom{qp}{\beta\alpha},

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = -\overset{u}{\operatorname{ind}} \binom{qp}{\alpha\beta}.

The equation resulting from this,

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{qp}{\alpha\beta} = 0

can, upon adjoining an element :math:`r`, be extended to the following:

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{qr}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{rp}{\alpha\beta} = 0

provided such indices exist at all. In order to prove the new equation, observe first that it does not change if one permutes the elements :math:`pqr` cyclically or interchanges :math:`p` with :math:`q` (:math:`pqr` with :math:`qpr`), and therefore in general if one permutes :math:`pqr` arbitrarily. Now since at least two of the three addends have the same sign, I can arrange by a suitable assignment of the letters that the first two addends

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = m, \quad \overset{u}{\operatorname{ind}} \binom{qr}{\alpha\beta} = n

possess one and the same sign, and indeed the positive one, and need only prove the equation under this assumption. For that purpose make the pairs :math:`a_0a_1, a_1a_2, \ldots, a_{m-1}a_m, a_ma_{m+1}, \ldots, a_{m+n-1}a_{m+n}` equivalent to :math:`\alpha\beta` for :math:`u`; then :math:`a_0a_m` becomes equivalent to :math:`pq`, :math:`a_ma_{m+n}` to :math:`qr`, and consequently (by § 15, pp. 122 f.) :math:`a_0a_{m+n}` to :math:`pr`, that is,

.. math::

   \overset{u}{\operatorname{ind}} \binom{pr}{\alpha\beta} = m + n, \quad \overset{u}{\operatorname{ind}} \binom{rp}{\alpha\beta} = -m - n.

For every arrangement of the elements :math:`pqrsr_1r_2\ldots r_{n-1}` distinct from :math:`u`, we now have:

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = \overset{u}{\operatorname{ind}} \binom{pr}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{rq}{\alpha\beta}

and likewise:

.. math::

   \overset{u}{\operatorname{ind}} \binom{rp}{\alpha\beta} = \overset{u}{\operatorname{ind}} \binom{rs}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{sp}{\alpha\beta}, \quad \overset{u}{\operatorname{ind}} \binom{rq}{\alpha\beta} = \overset{u}{\operatorname{ind}} \binom{rs}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{sq}{\alpha\beta},

consequently also:

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{qr}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{rs}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{sp}{\alpha\beta} = 0

or

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = \overset{u}{\operatorname{ind}} \binom{pr}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{rs}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{sq}{\alpha\beta},

and in general

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = \overset{u}{\operatorname{ind}} \binom{pr_1}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{r_1r_2}{\alpha\beta} + \cdots + \overset{u}{\operatorname{ind}} \binom{r_{n-1}q}{\alpha\beta},

always under the assumption that the respective indices actually exist. It is moreover easy to see in this regard that the existence of

.. math::

   \overset{u}{\operatorname{ind}} \binom{pr}{\alpha\beta} \quad \text{and} \quad \overset{u}{\operatorname{ind}} \binom{rq}{\alpha\beta}

always entails the existence of an index of the pairs :math:`pq, \alpha\beta` for :math:`u`, and consequently the same holds from the existence of

.. math::

   \overset{u}{\operatorname{ind}} \binom{pr_1}{\alpha\beta}, \quad \overset{u}{\operatorname{ind}} \binom{r_1r_2}{\alpha\beta}, \ldots, \overset{u}{\operatorname{ind}} \binom{r_{n-1}q}{\alpha\beta}.

If the :math:`n` pairs :math:`pr_1, r_1r_2, \ldots, r_{n-1}q` are equivalent for :math:`u`, with :math:`p` distinct from :math:`r_1`, one obtains:

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = n \overset{u}{\operatorname{ind}} \binom{pr_1}{\alpha\beta}, \quad \overset{u}{\operatorname{ind}} \binom{pq}{pr_1} = n, \quad \overset{u}{\operatorname{ind}} \binom{pq}{r_1p} = -n,

and consequently:

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = \overset{u}{\operatorname{ind}} \binom{pq}{pr_1} \cdot \overset{u}{\operatorname{ind}} \binom{pr_1}{\alpha\beta} = \overset{u}{\operatorname{ind}} \binom{pq}{r_1p} \cdot \overset{u}{\operatorname{ind}} \binom{r_1p}{\alpha\beta}.

As often, therefore, as indices of the pairs :math:`pq, ab` and :math:`ab, \alpha\beta` exist for :math:`u`, the equation

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{ab} \cdot \overset{u}{\operatorname{ind}} \binom{ab}{\alpha\beta} = \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta}

holds.

*If indices of the pairs* :math:`pq, ab` *and* :math:`pq, \alpha\beta` *exist at all for* :math:`u`, *without* :math:`p` *and* :math:`q` *coinciding, then all three pairs determine indices for* :math:`u` *with a suitable unit pair*; for with a suitable choice of the elements :math:`a'b'\alpha'\beta'` we have

.. math::

   \overset{u}{\operatorname{ind}} \binom{ab}{a'b'} = \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta}, \quad \overset{u}{\operatorname{ind}} \binom{\alpha\beta}{\alpha'\beta'} = \overset{u}{\operatorname{ind}} \binom{pq}{ab},

consequently

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{a'b'} = \overset{u}{\operatorname{ind}} \binom{pq}{ab} \cdot \overset{u}{\operatorname{ind}} \binom{ab}{a'b'} = \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} \cdot \overset{u}{\operatorname{ind}} \binom{\alpha\beta}{\alpha'\beta'} = \overset{u}{\operatorname{ind}} \binom{pq}{\alpha'\beta'},

hence :math:`a'b'` is equivalent to :math:`\alpha'\beta'` for :math:`u`, and :math:`a'b'` is a pair of the required kind. If in addition indices of the pairs :math:`rs, ab` and :math:`rs, \alpha\beta` exist for :math:`u`, then with the meaning of :math:`a'b'` unchanged we have:

.. math::

   \overset{u}{\operatorname{ind}} \binom{rs}{ab} \cdot \overset{u}{\operatorname{ind}} \binom{ab}{a'b'} = \overset{u}{\operatorname{ind}} \binom{rs}{a'b'} = \overset{u}{\operatorname{ind}} \binom{rs}{\alpha\beta} \cdot \overset{u}{\operatorname{ind}} \binom{\alpha\beta}{a'b'}

or

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{ab} \cdot \overset{u}{\operatorname{ind}} \binom{rs}{\alpha\beta} = \overset{u}{\operatorname{ind}} \binom{rs}{ab} \cdot \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta},

that is, upon replacing :math:`ab` by :math:`\alpha\beta`, the ratio

.. math::

   \overset{u}{\operatorname{ind}} \binom{rs}{ab} : \overset{u}{\operatorname{ind}} \binom{pq}{ab}

remains unaltered and is therefore determined by :math:`rspqu` alone. By now calling this ratio the index of the pairs :math:`rs, pq` for the limit element :math:`u` and denoting it by

.. math::

   \overset{u}{\operatorname{ind}} \binom{rs}{pq},

we obtain as indices all finite rational numbers, without coming into contradiction with our previous conventions. Indeed, if the numerator equals :math:`mn` and the denominator equals :math:`m`, where :math:`m` and :math:`n` are integers with :math:`m` not zero, then :math:`n` is also in the earlier sense the index of the pairs :math:`rs, pq` for :math:`u`.

The theorems established above can readily be transferred to the extended concept of the index. In the proofs one makes use of the circumstance that, if the pairs :math:`cd, \alpha_1\beta_1` and the pairs :math:`cd, \alpha_2\beta_2` determine indices for :math:`u`, then for a suitable choice of the elements :math:`\alpha'\beta'` there exist indices of :math:`\alpha_1\beta_1, \alpha'\beta'` and of :math:`\alpha_2\beta_2, \alpha'\beta'`.

*If the pairs* :math:`pq, \alpha\beta` *possess an index for* :math:`u`, *and* :math:`\alpha\beta, \alpha'\beta'` *are equivalent for* :math:`u`, *then the pairs* :math:`pq, \alpha'\beta'` *have the same index. If the pairs* :math:`pq` *and* :math:`\alpha\beta` *possess the same non-zero index as the pairs* :math:`pq` *and* :math:`\alpha'\beta'`, *then* :math:`\alpha\beta` *and* :math:`\alpha'\beta'` *are equivalent.*

*If three distinct elements* :math:`pqu` *are given, one can determine* :math:`\alpha\beta` *such that the index of the pairs* :math:`pq, \alpha\beta`, *or likewise the index of the pairs* :math:`\alpha\beta, pq`, *for* :math:`u` *becomes equal to any arbitrary finite, non-zero rational number.*

*If the pairs* :math:`pq, \alpha\beta` *possess an index for* :math:`u`, *and* :math:`pq, p'q'` *are equivalent for* :math:`u`, *then the pairs* :math:`p'q', \alpha\beta` *possess the same index. If the pairs* :math:`pq` *and* :math:`\alpha\beta` *have the same index as the pairs* :math:`p'q'` *and* :math:`\alpha\beta`, *then* :math:`pq` *and* :math:`p'q'` *are equivalent.*

*If the pairs* :math:`pq` *and* :math:`\alpha\beta` *possess an index for* :math:`u`, *then*

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\beta\alpha} = \overset{u}{\operatorname{ind}} \binom{qp}{\alpha\beta} = -\overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta}.

To this are joined the equations:

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = \overset{u}{\operatorname{ind}} \binom{pr}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{rq}{\alpha\beta},

.. math::

   \overset{u}{\operatorname{ind}} \binom{pq}{\alpha\beta} = \overset{u}{\operatorname{ind}} \binom{pr_1}{\alpha\beta} + \overset{u}{\operatorname{ind}} \binom{r_1r_2}{\alpha\beta} + \cdots + \overset{u}{\operatorname{ind}} \binom{r_{n-1}q}{\alpha\beta},

which presuppose the existence of the indices standing on the right.

*If indices of* :math:`rs, pq` *and of* :math:`pq, ab` *exist for* :math:`u`, *then*

.. math::

   \overset{u}{\operatorname{ind}} \binom{rs}{pq} \cdot \overset{u}{\operatorname{ind}} \binom{pq}{ab} = \overset{u}{\operatorname{ind}} \binom{rs}{ab}.

*If* :math:`p, q` *are distinct and indices of* :math:`rs, ab` *and of* :math:`pq, ab` *exist for* :math:`u`, *then the ratio*

.. math::

   \overset{u}{\operatorname{ind}} \binom{rs}{ab} : \overset{u}{\operatorname{ind}} \binom{pq}{ab}

*is independent of* :math:`ab` *and equals the index of the pairs* :math:`rs, pq` *for* :math:`u`. —

Whenever the pairs :math:`bp, bc` possess an index for :math:`a`, we shall also call it the index of the element :math:`p` in the net :math:`abc` and write:

.. math::

   \overset{a}{\operatorname{ind}} \binom{bp}{bc} = \overset{abc}{\operatorname{ind}} p.

While :math:`a, b, c` are held fixed, this index runs through all finite rational values\ [#f0181_1]_, yet assumes each value only once. It remains unaltered if one replaces the figure :math:`abcp` by any projective figure :math:`a'b'c'p'` from the same or from another one-dimensional primitive form. Now as long as :math:`abcp` represent four distinct elements, the figures :math:`abcp, pcba, cpab, bapc` are projective (§ 16, p. 128); consequently we then have

.. math::

   \overset{abc}{\operatorname{ind}} p = \overset{pcb}{\operatorname{ind}} a = \overset{cpa}{\operatorname{ind}} b = \overset{bap}{\operatorname{ind}} c.

Only in the case of harmonic position can the four elements be permuted in still other ways without changing the index; *harmonic position is now expressed by the equation*

.. math::

   \overset{abc}{\operatorname{ind}} p = -1.

From the formula

.. math::

   \overset{a}{\operatorname{ind}} \binom{rp}{bc} = \overset{a}{\operatorname{ind}} \binom{rb}{bc} + \overset{a}{\operatorname{ind}} \binom{bp}{bc} = \overset{a}{\operatorname{ind}} \binom{bp}{bc} - \overset{a}{\operatorname{ind}} \binom{br}{bc},

which presupposes the existence of indices of the elements :math:`p` and :math:`r` in the net, it follows that:

.. math::

   \overset{abc}{\operatorname{ind}} p - \overset{abc}{\operatorname{ind}} r = \overset{a}{\operatorname{ind}} \binom{rp}{bc}.

If this assumption is further extended to an element :math:`q`, one has:

.. math::

   \overset{abc}{\operatorname{ind}} q - \overset{abc}{\operatorname{ind}} r = \overset{a}{\operatorname{ind}} \binom{rq}{bc}

and from this, in case :math:`pqr` are distinct from one another:

.. math::

   \frac{\overset{abc}{\operatorname{ind}} p - \overset{abc}{\operatorname{ind}} r}{\overset{abc}{\operatorname{ind}} q - \overset{abc}{\operatorname{ind}} r} = \overset{a}{\operatorname{ind}} \binom{rp}{rq} = \overset{arq}{\operatorname{ind}} p = \overset{pqr}{\operatorname{ind}} a = \overset{p}{\operatorname{ind}} \binom{qa}{qr}.

If finally an element :math:`s` distinct from :math:`p` is adjoined, which possesses an index in the net :math:`abc`, one also has:

.. math::

   \frac{\overset{abc}{\operatorname{ind}} q - \overset{abc}{\operatorname{ind}} s}{\overset{abc}{\operatorname{ind}} p - \overset{abc}{\operatorname{ind}} s} = \overset{a}{\operatorname{ind}} \binom{sq}{sp} = \overset{asp}{\operatorname{ind}} q = \overset{pqa}{\operatorname{ind}} s = \overset{p}{\operatorname{ind}} \binom{qs}{qa}

and thus, since the product

.. math::

   \overset{p}{\operatorname{ind}} \binom{qs}{qa} \cdot \overset{p}{\operatorname{ind}} \binom{qa}{qr} = \overset{p}{\operatorname{ind}} \binom{qs}{qr}

proves to be the index of :math:`s` in the net :math:`pqr`, one arrives at the important formula:

.. math::

   \overset{pqr}{\operatorname{ind}} s = \frac{\overset{abc}{\operatorname{ind}} p - \overset{abc}{\operatorname{ind}} r}{\overset{abc}{\operatorname{ind}} q - \overset{abc}{\operatorname{ind}} r} \frac{\overset{abc}{\operatorname{ind}} q - \overset{abc}{\operatorname{ind}} s}{\overset{abc}{\operatorname{ind}} p - \overset{abc}{\operatorname{ind}} s}.

We can also write:

.. math::

   \overset{pqr}{\operatorname{ind}} s = \overset{a}{\operatorname{ind}} \binom{rp}{rq} \overset{a}{\operatorname{ind}} \binom{sq}{sp} = \frac{\overset{a}{\operatorname{ind}} \binom{pr}{rq}}{\overset{a}{\operatorname{ind}} \binom{ps}{sq}}.

In Euclidean geometry, when :math:`pqrs` are proper points and :math:`a` is placed at the absolute point of their straight line, then in connection with the remark made on p. 165, the numerator of the foregoing fraction—that is, the ratio of the segments :math:`pr` and :math:`rq`—is called the ratio of division of the segment :math:`pq` at the point :math:`r`, and correspondingly the denominator is called the ratio of division of the segment :math:`pq` at the point :math:`s`. The number that we have introduced as the index of :math:`s` in the net :math:`pqr` appears here as a ratio of two ratios. It is from this that the name cross-ratio (*Doppelverhältniss*) has been bestowed upon it.

If :math:`d` is any element which in the arbitrary net …

.. note::

   **Archival Witness — Folio 0183 (p. 173):** Verbatim transcription of this printed page awaits manual review (automated text-filter block during initial capture; no wording has been fabricated or substituted). `Inspect original scan (GitHub) <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0183.png>`_ · `Read folio notes <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0183.notes.rst>`_.

Observe further: *If cross-ratios* :math:`(abp_1p_2)`, :math:`(abp_1p_3)` *exist, then* :math:`abp_2p_3` *also yield a cross-ratio, and indeed*

.. math::

   (abp_2p_3)(abp_3p_1)(abp_1p_2) = 1.

*If cross-ratios*

.. math::

   (abcp_1) = x_1,\quad (abcp_2) = x_2,\quad (abcp_3) = x_3,\quad (abcp_4) = x_4

*exist, then* :math:`p_1p_2p_3p_4` *also yield a cross-ratio*

.. math::

   (p_1p_2p_3p_4) = \frac{(x_1 - x_3)(x_2 - x_4)}{(x_2 - x_3)(x_1 - x_4)}.

From the sign of the cross-ratio :math:`(abcd)` one recognizes whether the pairs :math:`ab` and :math:`cd` are separated or not. If the cross-ratio :math:`(abcd)` is positive, then :math:`ab` are not separated by :math:`cd`; if it is negative, then :math:`ab` are separated by :math:`cd`. Namely, let :math:`m` and :math:`n` be positive integers, and for given :math:`a, b, c` let the elements :math:`e, d, d'` be constructed so that

.. math::

   (abce) = \frac{1}{n},\quad (abcd) = \frac{m}{n},\quad (abcd') = -\frac{m}{n};

since :math:`(abec) = n` and :math:`(abed) = (abec)(abcd) = m`, :math:`c` is the :math:`n^{\mathrm{th}}` and :math:`d` the :math:`m^{\mathrm{th}}` element of the net :math:`abe`; consequently (§ 15, p. 119) :math:`ae` are separated by :math:`bc` and by :math:`bd`, hence :math:`ab` are separated neither by :math:`ce` nor by :math:`de`, and finally :math:`ab` are not separated by :math:`cd`; since

.. math::

   (abdd') = (abdc)(abcd') = -1,

:math:`ab` are separated by :math:`dd'`, but not by :math:`dc`, and consequently :math:`ab` are separated by :math:`cd'`.

From three distinct elements :math:`abc` we can form the cross-ratios :math:`(abcb) = 0` and :math:`(abcc) = 1`. It is advisable, however, to admit cross-ratios in which any two elements are identical. In order to uphold the theorems just derived (even if partly with modifications), one must take :math:`(acbc) = (cacb) = 0`, :math:`(abcc) = (ccab) = 1`, :math:`(cabc) = (accb) = \infty`, and correspondingly

.. math::

   \overset{abc}{\operatorname{ind}} a = (abca) = \infty;

the twelve permutations of the elements :math:`abcc` yield the cross-ratios :math:`0, 1, \infty`, each occurring four times.

Now to every rational number :math:`\lambda`, including the number :math:`\infty`, there belongs one and only one element :math:`p` which forms with :math:`abc` a cross-ratio :math:`(abcp) = \lambda`, and which shall always be called an element of the net :math:`abc`. Any four elements :math:`p_1p_2p_3p_4` of the net :math:`abc`, distinct from one another and from :math:`a`, furnish a cross-ratio which is computed from their indices according to the formula given on p. 172. Yet even when one element is placed at :math:`a`, a cross-ratio results; for by a formula given on p. 172,

.. math::

   (p_1p_2p_3a) = \frac{(abcp_1) - (abcp_3)}{(abcp_2) - (abcp_3)}.

*If, therefore,* :math:`p_1p_2p_3` *denote any elements of the net* :math:`abc`, *then every element of the net* :math:`abc` *is an element of the net* :math:`p_1p_2p_3`, and conversely.

*If the elements* :math:`e` *and* :math:`f` *are distinct from* :math:`a`, *then there exist elements of the net* :math:`abc` *which are separated from* :math:`a` *by* :math:`e` *and* :math:`f`. Proof: If :math:`e` and :math:`f` are elements of the net :math:`abc`, look for an element :math:`u` that has a negative index in the net :math:`efa`; :math:`u` is also an element of the net :math:`abc`, and :math:`ef` are separated by :math:`au`. If :math:`e` is an element of the net :math:`abc`, but :math:`f` is not, then at least one of the elements :math:`b` and :math:`c` is distinct from :math:`e`, say :math:`b`; the case in which :math:`ef` are separated by :math:`ab` needs no further discussion; if, however, :math:`eb` are separated by :math:`af`, then by § 15, p. 120, one determines an element :math:`u` of the net :math:`eab` (and thus also of the net :math:`abc`) such that :math:`au` are separated by :math:`ef`; if finally :math:`ae` are separated by :math:`bf` (hence :math:`be` not by :math:`af`), then one determines an element :math:`t` of the net :math:`abe` such that :math:`bt` are separated by :math:`af` (hence :math:`et` by :math:`af`), and thereupon an element :math:`u` of the net :math:`eat` such that :math:`au` are separated by :math:`ef`. There remains the assumption that neither :math:`e` nor :math:`f` belongs to the net :math:`abc`. Make :math:`b\varphi` equivalent to :math:`ef` for :math:`a`, seek in the net :math:`abc` an element :math:`\beta` separated from :math:`a` by :math:`b` and :math:`\varphi`, and by p. 165 find in the net :math:`ab\beta` two elements :math:`\gamma` and :math:`u` such that the pairs :math:`\gamma u` and :math:`ae` are separated and the pairs :math:`b\beta` and :math:`\gamma u` are equivalent for :math:`a`; finally make :math:`\gamma g` and :math:`b\varphi` equivalent for :math:`a`. Then :math:`b\gamma`, :math:`\beta u`, :math:`\varphi g` become pairs of homologous elements of an equivalence with limit element :math:`a`, consequently :math:`ab\beta\varphi` and :math:`a\gamma ug` are projective, and :math:`\gamma g` are separated by :math:`au`, that is, for :math:`a`, :math:`u` lies between :math:`\gamma` and :math:`g`, while :math:`e` lies between :math:`\gamma` and :math:`u`; consequently :math:`e` lies between :math:`\gamma` and :math:`g` and :math:`u` between :math:`e` and :math:`g`; furthermore (§ 15, p. 122) :math:`aef\gamma g` and :math:`ag\gamma fe` are projective, and for :math:`a`, :math:`e` lies between :math:`g` and :math:`\gamma`, consequently :math:`g` lies between :math:`e` and :math:`f`, and thus also :math:`u` lies between :math:`e` and :math:`f`. The element :math:`u` belongs to the net :math:`abc` and is separated from :math:`a` by :math:`e` and :math:`f`.

*If the elements* :math:`efh` *are taken arbitrarily, then there exist elements of the net* :math:`abc` *which are separated from* :math:`h` *by* :math:`e` *and* :math:`f`. For if :math:`\alpha` denotes an element of the net :math:`abc` not separated from :math:`h` by :math:`e` and :math:`f`, :math:`\beta` and :math:`\gamma` two elements of the net :math:`abc` distinct from :math:`\alpha`, and :math:`u` an element of the net :math:`\alpha\beta\gamma` separated from :math:`\alpha` by :math:`e` and :math:`f`, then :math:`ef` are separated by :math:`uh`, and :math:`u` belongs to the net :math:`abc`. — *If* :math:`e` *and* :math:`f` *are proper points and* :math:`abc` *are arbitrary points of the straight line* :math:`ef`, *then there exist proper points of the net* :math:`abc` *that lie between* :math:`e` *and* :math:`f`.

*If* :math:`efu` *are elements of the net* :math:`abc`, *then the index of* :math:`u` *lies between the indices of* :math:`e` *and* :math:`f` *when* :math:`ef` *are separated by* :math:`au`, and conversely. For when :math:`ef` and :math:`au` are separated, the cross-ratio

.. math::

   (efua) = \frac{(abce) - (abcu)}{(abcf) - (abcu)}

is negative, so that numerator and denominator have opposite signs, and so forth. — *If* :math:`abc` *are points of a proper straight line,* :math:`efu` *are proper points of the net* :math:`abc`, *and* :math:`u` *lies between* :math:`e` *and* :math:`f`, *then the index of* :math:`u` *lies between the indices of* :math:`e` *and* :math:`f` *when* :math:`a` *does not belong to the segment* :math:`ef`, and conversely.

The cross-ratio of four points cut out from a straight line :math:`g` by four planes :math:`ABCD` is denoted by :math:`g(ABCD)`. The cross-ratio of four rays drawn in a plane from a point :math:`p` to four points :math:`abcd` is denoted by :math:`p(abcd)`. And so forth.

----

.. [#f0181_1] With the restriction that will be discussed in § 23.

.. toctree::
   :hidden:

   de
   summary
   notes
