:layout: book
:type: section
:title: § 1. On the Straight Line
:nav_title: § 1
:canonical_id: § 1
:breadcrumb_title: § 1
:order: 3
:excerpt: Establishes the eight nuclear axioms (Grundsätze I–VIII) of bounded straight segments and linear betweenness, derives the prolonged straight line, ray separation, four-point order, and examines the empirical limits of geometric observation.
:folios: 0014, 0015, 0016, 0017, 0018, 0019, 0020, 0021, 0022, 0023, 0024, 0025, 0026, 0027, 0028, 0029, 0030
:page: 4–20
:tracks: English: index | German: de | Summary: summary | Notes: notes
:featured: true
:card_image: ../../_static/figures/pasch_sec01_linear_betweenness_separation.svg
:media_style: vector

.. _vorlesungen_1882-sec_01-en:
.. _pasch-sec_01-en:
.. _pasch-sec_01:
.. _pasch-sec-01-en:
.. _pasch-sec-01:
.. _pasch-sec-1-en:
.. _pasch-unit-1-en:

§ 1. On the Straight Line
=========================

.. rubric:: Moritz Pasch — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 1 (pp. 4–20)

We shall occupy ourselves first with the straight line. One says: through two points one can draw a straight line. Yet the line can be bounded in different ways; the indefiniteness of its bounding has led to its being said of the straight line that it is unbounded, that it must be "imagined" unbounded, in infinite extension. This demand corresponds to no perceptible object; rather, directly from perceptions only the well-bounded straight line—the straight path between two points, the *straight segment*—is apprehended. We shall hold fast to this last expression and speak

1) of a straight segment drawn between two points,
2) of points which lie *inside* a straight segment.

All modes of expression that occur in this section can be reduced to the two just stated. We shall mostly say "segment" instead of "straight segment." If a segment is drawn between the points :math:`A` and :math:`B` (or :math:`B` and :math:`A`), it is also said: the segment joins :math:`A` with :math:`B`, it goes from :math:`A` to :math:`B`, it has the endpoints :math:`A` and :math:`B`, it is bounded by the points :math:`A` and :math:`B`. When a point :math:`C` is called a "point of a segment," or it is asserted that :math:`C` belongs to the segment or that the segment passes through :math:`C`, it is meant that :math:`C` lies either inside the segment or is an endpoint. A point of which this does not hold lies "outside the segment."

The following consideration is to acquaint us with the properties noticed on straight segments and their points. We state them in the form of individual propositions. The propositions, however, are introduced in different ways. Some of them are proved—that is, it is shown how their content is conditioned by other propositions; the propositions used in the proof must in each case precede it. We now set the propositions that are proved, as theorems (*Lehrsätze*), over against the others, which we designate as axioms (*Grundsätze*). The theorems are deduced from the axioms, so that *everything that belongs to the grounding of the theorems must without exception be found laid down in the axioms.*

The most primitive observations concerning straight segments and their points yield a series of relations; a part of the latter forms the content of the axioms in this section. However the points :math:`A` and :math:`B` are taken (within the limits to be discussed more closely at the end of this section), one can always join :math:`A` with :math:`B` by a straight segment; yet one cannot accomplish this in several ways. Inside the segment a point :math:`C` can be taken. One can draw a straight segment from :math:`A` to :math:`C`; this does not pass through :math:`B`, yet with all its points it falls within the preceding segment. Thus, if one joins :math:`A` with :math:`C` and :math:`C` with :math:`B`, one encounters no point that was not already to be met with in the first segment; and conversely the points of the first segment are exhausted by those two segments. Axioms I–V express these observations.

.. picture:: 0015.g1.png
   :class: archival-plate
   :alt: Straight segment AB with interior point C
   :caption: Inline diagram: segment :math:`AB` with interior point :math:`C` (p. 5).

**I. Axiom.** — Between two points one can always draw a straight segment, and indeed only one.

Accordingly, specifying the endpoints suffices to designate the segment. The segment from :math:`A` to :math:`B` is denoted by :math:`AB` or :math:`BA`.

**II. Axiom.** — One can always specify a point that lies inside a given straight segment.

**III. Axiom.** — If the point :math:`C` lies inside the segment :math:`AB`, then the point :math:`A` lies outside the segment :math:`BC`.

Likewise, the point :math:`B` lies outside the segment :math:`AC`.

**IV. Axiom.** — If the point :math:`C` lies inside the segment :math:`AB`, then all points of the segment :math:`AC` are at the same time points of the segment :math:`AB`.

Or: If the point :math:`C` lies inside the segment :math:`AB`, and the point :math:`D` lies inside the segment :math:`AC` or :math:`BC`, then :math:`D` also lies inside the segment :math:`AB`.

**V. Axiom.** — If the point :math:`C` lies inside the segment :math:`AB`, then a point that belongs to neither of the segments :math:`AC` and :math:`BC` cannot belong to the segment :math:`AB`.

Or: If the points :math:`C` and :math:`D` lie inside the segment :math:`AB`, and the point :math:`D` lies outside the segment :math:`AC`, then the point :math:`D` lies inside the segment :math:`BC`.

Now if we assume the point :math:`C` inside the segment :math:`AB` and the point :math:`D` inside the segment :math:`BC`, it appears that the point :math:`C` lies inside the segment :math:`AD`. This observation forces itself upon us just as directly as the preceding ones; however, it can be brought into a connection with them whose statement must not be omitted. Thus it happens that the new relation appears not as an axiom, but as a theorem.

**1. Theorem.** — If the point :math:`C` lies inside the segment :math:`AB`, and the point :math:`D` lies inside the segment :math:`BC`, then the point :math:`C` lies inside the segment :math:`AD`.

.. picture:: 0016.g1.png
   :class: archival-plate
   :alt: Straight segment AB with interior points C and D in order A, C, D, B
   :caption: Inline diagram: collinear points :math:`A, C, D, B` (p. 6).

**Proof.** — Since the point :math:`D` is assumed inside the segment :math:`BC`, :math:`C` lies outside the segment :math:`BD` (III); since :math:`C` lies inside the segment :math:`AB` and :math:`D` inside the segment :math:`BC`, :math:`D` also lies inside the segment :math:`AB` (IV); since :math:`C` and :math:`D` lie inside the segment :math:`AB`, and :math:`C` outside the segment :math:`BD`, :math:`C` lies inside the segment :math:`AD` (V).

The segment :math:`CD` is called a part of the segment :math:`AB` when the latter contains all points of the former, yet not only these (Definition 1).

**2. Theorem.** — If :math:`C` and :math:`D` are points of the segment :math:`AB`, and at least one of them lies inside it, then the segment :math:`CD` is a part of the segment :math:`AB`.

**Proof.** — Let :math:`C` lie inside the segment :math:`AB`. Then :math:`D` belongs to one of the two segments :math:`AC` or :math:`BC` (V), say to :math:`BC`; consequently :math:`C` lies inside the segment :math:`AD` (1), and :math:`A` is not a point of the segment :math:`CD` (III), all of whose points belong to the segment :math:`AD` (IV) and hence also to the segment :math:`AB` (IV); that is, the segments :math:`CD` and :math:`AB` stand in the relation required by Def. 1.

The first axiom has already been used in formulating the remaining ones; for without it one could not speak of "the" segment :math:`AB`, of "the" segment :math:`BC`, and so on. To give a special formulation to so trivial an assertion as that contained, for example, in the third axiom will readily be considered pointless. Yet it has been brought into play in the foregoing proofs, and we resolve *to render an account of all grounds of proof without distinction, even of the most inconspicuous ones*\ [#f0016_1]_.

When the point :math:`B` is assumed inside the segment :math:`AC`, the segments :math:`AB` and :math:`BC` compose the segment :math:`AC`, and one may then say: the segment :math:`BC` is an extension of the segment :math:`AB` beyond :math:`B`, the segment :math:`AB` is extended beyond :math:`B` to :math:`C`. However the points :math:`A` and :math:`B` are taken (within the limits to be discussed more closely at the end of this section), one can always extend the segment :math:`AB` beyond :math:`A` and beyond :math:`B`. Now if one extends the segment :math:`AB` first beyond :math:`B` to :math:`C`, and then again beyond :math:`B` to :math:`D`, there arise the segments :math:`AC` and :math:`AD`, one of which falls with all its points inside the other. If the segment :math:`AB` is extended first beyond :math:`B` to :math:`C`, then beyond :math:`A` to :math:`E`, and :math:`C` is joined with :math:`E` by a straight segment, then the segment :math:`AB` falls with all its points inside the segment :math:`CE`. We thus obtain three further axioms, the last ones still to be given in this section.

**VI. Axiom.** — If :math:`A` and :math:`B` are arbitrary points, one can choose the point :math:`C` so that :math:`B` lies inside the segment :math:`AC`.

**VII. Axiom.** — If the point :math:`B` lies inside the segments :math:`AC` and :math:`AD`, then either the point :math:`C` lies inside the segment :math:`AD`, or the point :math:`D` lies inside the segment :math:`AC`.

.. picture:: 0017.g1.png
   :class: archival-plate
   :alt: Collinear points in order A, B, C, D illustrating Axiom VII
   :caption: Inline diagram: collinear points :math:`A, B, C, D` (p. 7, Axiom VII).

**VIII. Axiom.** — If the point :math:`B` lies inside the segment :math:`AC` and the point :math:`A` lies inside the segment :math:`BD`, and :math:`CD` are joined by a straight segment, then the point :math:`A` also lies inside the segment :math:`CD`.

.. picture:: 0017.g2.png
   :class: archival-plate
   :alt: Collinear points in order D, A, B, C illustrating Axiom VIII
   :caption: Inline diagram: collinear points :math:`D, A, B, C` (p. 7, Axiom VIII).

Likewise, the point :math:`B` then also lies inside the segment :math:`CD`. —

.. picture:: /_static/figures/pasch_sec01_linear_betweenness_separation.svg
   :alt: Moritz Pasch's linear betweenness axioms (Grundsätze I–VIII) for open segments AB and four-point separation of collinear pairs
   :caption: **Pasch's Nuclear Axioms of Linear Betweenness (1882 § 1, pp. 4–16):** Bounded segments :math:`AB`, interior density (:math:`C` between :math:`A` and :math:`B`), prolongation (:math:`B` between :math:`A` and :math:`D`), and linear partition of four collinear points into a unique ordered quadruple :math:`A\text{--}C\text{--}B\text{--}D`.

Three points, of which one lies inside the straight segment bounded by the other two, may be called a straight row (Definition 2).

**3. Theorem.** — If the points :math:`ABC` and :math:`ABD` form straight rows, then the same holds of the points :math:`ACD` and :math:`BCD`.

**Proof.** — By hypothesis (Def. 2), either :math:`A` lies inside the segment :math:`BC`, or :math:`B` inside :math:`AC`, or :math:`C` inside :math:`AB`; at the same time (Def. 2), either :math:`A` lies inside :math:`BD`, or :math:`B` inside :math:`AD`, or :math:`D` inside :math:`AB`. If :math:`C` and :math:`D` lie inside :math:`AB`, then (V) either :math:`D` lies inside :math:`BC` and (1) :math:`C` inside :math:`AD`, or :math:`D` lies inside :math:`AC` and (1) :math:`C` inside :math:`BD`.

.. picture:: 0017.g3.png
   :class: archival-plate
   :alt: Collinear points in order A, C, D, B illustrating case 1 of Theorem 3
   :caption: Inline diagram: collinear points :math:`A, C, D, B` (p. 7, Theorem 3).

If :math:`C` lies inside and :math:`D` outside :math:`AB`, we can choose the labeling of the points :math:`A` and :math:`B` so that the segment :math:`AD` passes through :math:`B`; then (IV) :math:`AD` also passes through :math:`C`, and (1) :math:`CD` passes through :math:`B`.

.. picture:: 0018.g1.png
   :class: archival-plate
   :alt: Collinear points in order A, C, B, D
   :caption: Inline diagram: collinear points :math:`A, C, B, D` (p. 8, Theorem 3).

If :math:`C` lies outside :math:`AB`, we label the points :math:`A` and :math:`B` so that the segment :math:`AC` passes through :math:`B`. Either :math:`A` now lies inside :math:`BD`, and hence (VIII) :math:`A` and :math:`B` inside :math:`CD`;

.. picture:: 0018.g2.png
   :class: archival-plate
   :alt: Collinear points in order D, A, B, C
   :caption: Inline diagram: collinear points :math:`D, A, B, C` (p. 8, Theorem 3).

or :math:`B` lies inside :math:`AD`, and hence (VII) either :math:`C` lies inside :math:`AD` and (1) :math:`BD`, or :math:`D` lies inside :math:`AC` and (1) :math:`BC`;

.. picture:: 0018.g3.png
   :class: archival-plate
   :alt: Collinear points in order A, B, C, D
   :caption: Inline diagram: collinear points :math:`A, B, C, D` (p. 8, Theorem 3).

or :math:`D` lies inside :math:`AB`, and hence (IV) :math:`D` lies inside :math:`AC` and (1) :math:`B` inside :math:`CD`.

.. picture:: 0018.g4.png
   :class: archival-plate
   :alt: Collinear points in order A, D, B, C
   :caption: Inline diagram: collinear points :math:`A, D, B, C` (p. 8, Theorem 3).

Accordingly, :math:`ACD` and :math:`BCD` form straight rows in all cases (Def. 2).

Under the assumption made here regarding the points :math:`ABC`, the straight path leading over the points :math:`A` and :math:`B`, when suitably extended, will pass over the point :math:`C`. One therefore says (Definition 3): :math:`C` lies in the straight line of the points :math:`A` and :math:`B`, or more briefly: in the straight line :math:`AB` (or :math:`BA`). Equivalent expressions are: the straight line :math:`AB` passes through :math:`C`, is laid through :math:`C`, :math:`C` is a point of the straight line :math:`AB`, and so forth. The statements—:math:`A` lies in the straight line :math:`BC`, :math:`B` lies in the straight line :math:`AC`, :math:`C` lies in the straight line :math:`AB`—have one and the same sense. However the points :math:`C` and :math:`D` are taken, there always exists a straight line that passes through them; for if one takes, say (I, II), :math:`A` inside the segment :math:`CD` and (I, II) :math:`B` inside the segment :math:`AC`, then (Def. 2) :math:`ABC` and (1) :math:`ABD` are straight rows, that is (Def. 3), the straight line :math:`AB` passes through :math:`C` and :math:`D`;

.. picture:: 0018.g5.png
   :class: archival-plate
   :alt: Collinear points in order C, B, A, D
   :caption: Inline diagram: collinear points :math:`C, B, A, D` (p. 8, Definition 3).

likewise if one takes (VI) :math:`A` and :math:`B` so that :math:`C` lies inside the segment :math:`AD` and :math:`D` inside the segment :math:`AB` (IV).

.. picture:: 0018.g6.png
   :class: archival-plate
   :alt: Collinear points in order A, C, D, B
   :caption: Inline diagram: collinear points :math:`A, C, D, B` (p. 8, Definition 3).

Hence holds the

**4. Theorem.** — Through any two arbitrary points one can always lay a straight line.

Let :math:`A'` be a point of the straight line :math:`AB` (so that :math:`A` is a point of the straight line :math:`A'B`). If :math:`C` likewise denotes a point of the straight line :math:`AB`, then :math:`C` is either distinct from :math:`A'` or not. In the first case (Def. 3), :math:`ABC` and :math:`ABA'` are straight rows, and consequently (3) :math:`BCA'` is also, that is, :math:`C` lies in the straight line :math:`A'B` (Def. 3). Now if one stipulates that :math:`A` and :math:`B` are also called points of the straight line :math:`AB`, so that :math:`A'` is a point of the straight line :math:`A'B`, then in the second case as well :math:`C` belongs to the straight line :math:`A'B`. (In the first case one must then subsequently take into account the possibility of :math:`C` coinciding with :math:`A` or :math:`B`, which changes nothing in the result; :math:`A'`, however, we presuppose to be distinct from :math:`A` and :math:`B`.) Accordingly, all points of the straight line :math:`AB` lie in the straight line :math:`A'B`, and likewise all points of the straight line :math:`A'B` lie in the straight line :math:`AB`; the statement ":math:`C` lies in the straight line :math:`AB`" is identical with the statement ":math:`C` lies in the straight line :math:`A'B`," and one therefore says: the straight lines :math:`AB` and :math:`A'B` coincide with one another. Now if one takes any two points :math:`A'` and :math:`B'` in the straight line :math:`AB` arbitrarily, then the straight lines :math:`AB` and :math:`A'B'` coincide with one another, and finally also the straight lines :math:`AB` and :math:`CD`, whenever both are laid through :math:`A'` and :math:`B'`. This is expressed in the following theorem:

**5. Theorem.** — Every straight line is determined by any two of its points; that is, all straight lines that have two points in common coincide with one another.

Frequently a single special letter is used to denote a straight line instead of the juxtaposition of two points. If :math:`A` and :math:`B` are points of the straight line :math:`g`, then :math:`g` signifies the straight line :math:`AB` (5); one says: the straight line :math:`g` joins :math:`A` with :math:`B`. All points of the segment :math:`AB` belong to the straight line :math:`g` (Def. 3); one calls this segment a segment of the straight line :math:`g`. In the figures the straight line is represented by one of its segments.

.. picture:: 0019.g1.png
   :class: archival-plate
   :alt: Fig. 1: Two intersecting lines g (through A and B) and h meeting at point A
   :caption: Fig. 1.

When two straight lines :math:`g` and :math:`h` have a point :math:`A` in common, they have no other point in common besides it (5). One says: the straight lines :math:`g` and :math:`h` meet (intersect) in the point :math:`A`; this point is called the point of intersection of the two straight lines and is denoted by :math:`gh`.

We take into consideration at first only a single straight line. If :math:`A, B, C` are points of a straight line :math:`g`, so that :math:`C` lies in the straight line :math:`AB` (5), then (Def. 3) the three points form a straight row; that is (Def. 2), either :math:`A` lies inside the segment :math:`BC`, or :math:`B` lies inside the segment :math:`AC`, or :math:`C` lies inside the segment :math:`AB`.

.. picture:: 0019.g2.png
   :class: archival-plate
   :alt: Inline diagram: line g with points A, C, B in order
   :caption: Inline diagram: line :math:`g` with points :math:`A, C, B` (p. 9).

If, say, :math:`C` lies inside the segment :math:`AB`, one says: the point :math:`C` lies in the straight line :math:`g` between :math:`A` and :math:`B`; :math:`A` and :math:`C` lie on the same side of :math:`B`; :math:`B` and :math:`C` on the same side of :math:`A`; :math:`A` and :math:`B` on different sides of :math:`C`. Then, however, :math:`A` does not lie between :math:`B` and :math:`C`, and likewise :math:`B` does not lie between :math:`A` and :math:`C` (III). Hence the

**6. Theorem.** — If three points lie in a straight line, then one of them lies between the other two. — And:

**7. Theorem.** — If the points :math:`A, B, C` lie in a straight line, and :math:`C` lies between :math:`A` and :math:`B`, then neither does :math:`A` lie between :math:`B` and :math:`C`, nor does :math:`B` lie between :math:`A` and :math:`C`.

If in place of the concepts originally introduced we put the new ones—1) point in a straight line, 2) point between two points (in the straight line)—then all propositions are reformulated. We first go through Axioms I–VI and bring their content, insofar as it has not already passed into Theorems 4–7, to expression by means of the following four theorems:

**8. Theorem.** — If two points :math:`A` and :math:`B` are given in a straight line, one can always choose :math:`C` in it so that :math:`C` lies between :math:`A` and :math:`B`.

**9. Theorem.** — If two points :math:`A` and :math:`B` are given in a straight line, one can always choose :math:`C` in it so that :math:`A` lies between :math:`B` and :math:`C`.

**10. Theorem.** — If the points :math:`A, B, C, D` lie in a straight line, :math:`C` between :math:`A` and :math:`B`, and :math:`D` between :math:`A` and :math:`C`, then :math:`D` also lies between :math:`A` and :math:`B`.

**11. Theorem.** — If the points :math:`A, B, C, D` lie in a straight line, :math:`C` and :math:`D` between :math:`A` and :math:`B`, but :math:`D` not between :math:`A` and :math:`C`, then :math:`D` lies between :math:`B` and :math:`C`.

The last two theorems can be replaced by a single one, which comes about by using 6, 10, and 11. Namely, let :math:`A, B, C, D` be points of a straight line, with :math:`D` lying between :math:`A` and :math:`B`; then (6) either :math:`C` lies between :math:`A` and :math:`B`, so that the 11th theorem applies, or :math:`A` lies between :math:`B` and :math:`C` and hence (10) :math:`D` lies between :math:`B` and :math:`C`, or :math:`B` lies between :math:`A` and :math:`C` and hence (10) :math:`D` lies between :math:`A` and :math:`C`; that is:

**12. Theorem.** — If the points :math:`A, B, C, D` lie in a straight line, and :math:`D` lies between :math:`A` and :math:`B`, then :math:`D` lies either between :math:`A` and :math:`C` or between :math:`B` and :math:`C`.

In this the 11th theorem is indeed directly contained; the 10th follows from 7 and 12 as follows. Let :math:`A, B, C, D` be points of a straight line fulfilling the hypotheses made in the 10th theorem. Since :math:`C` lies between :math:`A` and :math:`B`, (12) :math:`C` is between :math:`A` and :math:`D` or between :math:`B` and :math:`D`; since :math:`D` lies between :math:`A` and :math:`C`, (12) :math:`D` is between :math:`A` and :math:`B` or between :math:`B` and :math:`C`. Now (7) :math:`C` is not between :math:`A` and :math:`D`, hence :math:`C` lies between :math:`B` and :math:`D`, and therefore (7) :math:`D` is not between :math:`B` and :math:`C`, but rather :math:`D` lies between :math:`A` and :math:`B`.

From 7, 10, and 11—hence also from 7 and 12—one can prove the following theorem, corresponding to the 1st theorem:

**13. Theorem.** — If the points :math:`A, B, C, D` lie in a straight line, :math:`C` between :math:`A` and :math:`B`, and :math:`D` between :math:`B` and :math:`C`, then :math:`C` lies between :math:`A` and :math:`D`.

To the seventh axiom corresponds:

**14. Theorem.** — If :math:`A, B, C, D` lie in a straight line, :math:`B` between :math:`A` and :math:`C`, and at the same time :math:`B` between :math:`A` and :math:`D`, then :math:`A` does not lie between :math:`C` and :math:`D`.

This, however, can be derived from 7 and 12 with the aid of 13. For if under those hypotheses :math:`A` lay between :math:`C` and :math:`D`, then (13) :math:`A` would lie between :math:`B` and :math:`D`, whereas :math:`B` is supposed to lie between :math:`A` and :math:`D` (7).

By (6), either :math:`C` lies between :math:`A` and :math:`D` and hence (13) between :math:`B` and :math:`D`, or :math:`D` lies between :math:`A` and :math:`C` and hence (13) between :math:`B` and :math:`C`; in either case (7) :math:`B` does not lie between :math:`C` and :math:`D`, that is:

**15. Theorem.** — If :math:`A, B, C, D` lie in a straight line, :math:`B` between :math:`A` and :math:`C`, and at the same time :math:`B` between :math:`A` and :math:`D`, then :math:`B` does not lie between :math:`C` and :math:`D`.

One need only interchange :math:`B` with :math:`D` in order to recognize herein a supplement to the twelfth theorem, according to which the two possibilities stated in it are mutually exclusive. This supplement, however, has proved to be a consequence of Theorems 6, 7, and 12.

Finally, to the eighth axiom corresponds:

**16. Theorem.** — If :math:`A, B, C, D` lie in a straight line, :math:`A` between :math:`B` and :math:`C`, and :math:`B` between :math:`A` and :math:`D`, then :math:`A` lies between :math:`C` and :math:`D`.

This too can be derived from 6, 7, and 12. For if (6) :math:`C` lay between :math:`A` and :math:`D`, then (7 and 11) :math:`C` would lie between :math:`B` and :math:`D`, and consequently :math:`B` between :math:`A` and :math:`C` (13); if :math:`D` lay between :math:`A` and :math:`C`, then :math:`B` would also lie between :math:`A` and :math:`C` (10). Both are impossible (7).

Whereas both endpoints are required to determine a segment, any two of its points may be taken to determine a straight line. This circumstance has the consequence that Theorems 4, 5, and 6 take the place of Axiom I, whereas only the single Theorem 12 takes the place of Axioms IV, V, VII, and VIII; Axioms II, III, and VI have furnished Theorems 8, 7, and 9, respectively. From Theorems 4–9 and 12, or from Theorems 4–11, the same consequences can be drawn as may be deduced from the axioms. Only the following two theorems are of interest here.

**17. Theorem.** — If one has an arbitrary (finite) set of points in a straight line, then one can single out two points between which all the remaining ones lie.

**Proof.** — If one singles out the points :math:`A, B` arbitrarily, then in general the remaining points will lie partly between :math:`A` and :math:`B` and partly not. Let :math:`C`, say, belong to the latter class, and indeed let :math:`B` lie between :math:`A` and :math:`C` (6). Then (10) the points lying between :math:`A` and :math:`B` are also located between :math:`A` and :math:`C`, and in addition the point :math:`B`, and perhaps still others of the given points. If a part of them does not lie between :math:`A` and :math:`C`, then :math:`A` or :math:`C` is replaced by a new point. And so forth.

**18. Theorem.** — If one has an arbitrary set of points in a straight line, one can specify two points in it such that all the given points lie between them.

**Proof.** — Among the given points one can (17) single out two between which all the remaining ones lie, say :math:`E` and :math:`F`. Now choose (9) in the given straight line the point :math:`M` so that :math:`E` lies between :math:`F` and :math:`M`, and then (9) the point :math:`N` so that :math:`F` lies between :math:`M` and :math:`N`. By (10), all points lying between :math:`E` and :math:`F` are also located between :math:`M` and :math:`F`, and hence also (10) between :math:`M` and :math:`N`. The same holds of :math:`E` (10) and :math:`F`, hence of all the given points.

Theorems 4 and 5 express the distinctive property of the straight line. Theorems 6–11, on the other hand, apply to every bounded line (nowhere intersecting or touching itself). If one takes three points :math:`A, B, C` within such a line, then one of them lies between the other two; if :math:`C` lies between :math:`A` and :math:`B`, then :math:`A` does not lie between :math:`B` and :math:`C`, and so on. Accordingly, all propositions that arise from 6–11 alone will apply.

.. picture:: 0022.g1.png
   :class: archival-plate
   :alt: Fig. 2: Closed oval curve with points A, C, B, and excluded point E
   :caption: Fig. 2.

If, on the other hand, one chooses three points :math:`A, B, C` on a closed line (nowhere intersecting or touching itself), it makes no sense to say, for instance, that :math:`C` lies between :math:`A` and :math:`B`, because two paths lead from :math:`A` to :math:`B` along that line, one of which goes through :math:`C` while the other does not. Nevertheless, a similar concept can be produced. I take an arbitrary point :math:`E` in the given line and stipulate that only those paths are admitted which exclude the point :math:`E`. Then there is only one path from :math:`A` to :math:`B`; if this leads through :math:`C`, then :math:`C` lies between :math:`A` and :math:`B` under observance of the stipulation made, and I say: *with* :math:`E` *excluded,* :math:`C` *lies between* :math:`A` *and* :math:`B` (or :math:`B` and :math:`A`). I shall designate the point :math:`E` here as the "*boundary point*" (*Grenzpunkt*).

With this new concept one can operate just as with the one pertaining to the bounded line, and Theorems 6–11 hold once again when :math:`E` is introduced and the qualification "with :math:`E` excluded" or "for the boundary point :math:`E`" is attached throughout. The new concept relates to four points :math:`A, B, C, E` on a closed line. It is to be applied when, of the paths leading from :math:`A` to :math:`B`, one passes through :math:`C` and not at the same time through :math:`E`; then, however, the other path passes through :math:`E` and not at the same time through :math:`C`—that is, for the boundary point :math:`C`, :math:`E` lies between :math:`A` and :math:`B`. The points :math:`C` and :math:`E` can therefore exchange their roles, and since one cannot get from :math:`A` to :math:`B` without encountering one of them, one says: :math:`A` *and* :math:`B` *are separated by* :math:`C` *and* :math:`E` (or :math:`E` and :math:`C`).

Transferring Theorems 6–11 now to the closed line gives rise to the propositions listed below under b–f, before which we place one that holds only for the closed line, namely:

a\) If :math:`C` lies between :math:`A` and :math:`B` with :math:`E` excluded, then :math:`E` lies between :math:`A` and :math:`B` with :math:`C` excluded.

Here, as in the following propositions, we speak only of points of one and the same closed line and of their position on this line.

b\) With :math:`E` excluded, either :math:`A` lies between :math:`B` and :math:`C`, or :math:`B` lies between :math:`A` and :math:`C`, or :math:`C` lies between :math:`A` and :math:`B`, and indeed each of these positions excludes the other two.

c\) If for the boundary point :math:`E` the point :math:`C` lies between :math:`A` and :math:`B`, and the point :math:`D` lies between :math:`A` and :math:`C`, then :math:`D` also lies between :math:`A` and :math:`B` for the boundary point :math:`E`.

d\) If for the boundary point :math:`E` the points :math:`C` and :math:`D` lie between :math:`A` and :math:`B`, then for the same boundary point the point :math:`D` lies either between :math:`A` and :math:`C` or between :math:`B` and :math:`C`.

e\) If three points :math:`A, B, E` are given, then one can choose :math:`C` so that :math:`C` lies between :math:`A` and :math:`B` for the boundary point :math:`E`.

f\) If three points :math:`A, B, E` are given, then one can choose :math:`D` so that :math:`B` lies between :math:`A` and :math:`D` for the boundary point :math:`E`.

Now, however, this last proposition depends upon the preceding ones; it can be derived from a, b, and e. First, namely, one draws a consequence from a and b:

g\) If :math:`AB` are separated by :math:`CE`, then :math:`CE` are also separated by :math:`AB`.

.. note::

   **Archival Witness — Folio 0024 (p. 14):** Verbatim transcription of this printed page awaits manual review (automated text-filter block during initial capture; no wording has been fabricated or substituted). `Inspect original scan (GitHub) <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0024.png>`_ · `Read folio notes <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0024.notes.rst>`_.

.. note::

   **Archival Witness — Folio 0025 (p. 15):** Verbatim transcription of this printed page awaits manual review (automated text-filter block during initial capture; no wording has been fabricated or substituted). `Inspect original scan (GitHub) <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0025.png>`_ · `Read folio notes <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0025.notes.rst>`_.

... :math:`C` between :math:`A` and :math:`B` (8). If :math:`E` lies between :math:`A` and :math:`B`, then choose :math:`C` so that :math:`B` lies between :math:`A` and :math:`C` or :math:`A` between :math:`B` and :math:`C` (9), so that :math:`C` does not lie between :math:`A` and :math:`B` (7). In both cases :math:`AB` are separated by :math:`CE` (Def. 4).

**21. Theorem.** — If in a straight line the points :math:`AB` are separated by one of the pairs :math:`CE` and :math:`DE`, but not by the other, then :math:`AB` are separated by :math:`CD`.

**Proof.** — Let :math:`AB` be separated, say, by :math:`CE`, and not separated by :math:`DE`. Now if :math:`C` lies between :math:`A` and :math:`B`, so that (Def. 4) :math:`E` does not, then (Def. 4) :math:`D` also does not lie between :math:`A` and :math:`B`. If, however, :math:`C` does not lie between :math:`A` and :math:`B`, then (Def. 4) :math:`E` is located between these two points, and hence (Def. 4) :math:`D` is as well. In both cases :math:`AB` are separated by :math:`CD` (Def. 4).

Herewith the transfer of propositions a, b, e, and k into propositions referring to points on a straight line has been carried out. To the three theorems obtained there attach directly the consequences corresponding to the remaining propositions of the preceding group. Propositions g and l pass into the following two theorems:

**22. Theorem (Converse of the preceding).** — If :math:`A, B, C, D, E` are points in a straight line and :math:`AB` are separated by :math:`CD`, then :math:`AB` are separated by one of the pairs :math:`CE` and :math:`DE`, but not by the other.

**23. Theorem.** — If in a straight line the points :math:`AB` are separated by :math:`CE`, then :math:`CE` are also separated by :math:`AB`.

Through these results it becomes possible to treat the straight line in a manner similar to a closed line. —

In the course of the development, new geometrical concepts entered alongside those originally introduced, which can, however, be reduced to the latter. We shall call these *derived concepts* (*abgeleitete Begriffe*), and the others *primitive concepts* (*Grundbegriffe*). The derived concepts were defined, in every case using only the preceding ones and no others; and whenever a derived concept came to be applied, reference was made directly or indirectly to its definition; without such an appeal the proof in question was impossible. The primitive concepts have not been defined; no verbal explanation is capable of replacing the sole means that unlocks the comprehension of those simple concepts, irreducible to others—namely, pointing to suitable objects of nature. When :person:`Euclid <euclid>` says: "A point is that which has no parts; a line is length without breadth; a straight line (segment) is that which lies evenly with the points on itself," he explains the concepts cited...

.. note::

   **Archival Witness — Folio 0027 (p. 17):** Verbatim transcription of this printed page awaits manual review (automated text-filter block during initial capture; no wording has been fabricated or substituted). `Inspect original scan (GitHub) <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0027.png>`_ · `Read folio notes <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0027.notes.rst>`_.

... affected by the reservation—will always hold. Yet upon repeated application of this theorem, the figure loses its original character. If :math:`A` and :math:`B` are points of the original figure, and in the straight line :math:`AB` a point :math:`C` is inserted between :math:`A` and :math:`B`, next :math:`C_1` between :math:`A` and :math:`C`, :math:`C_2` between :math:`A` and :math:`C_1`, and so on, one can come ever closer to the point :math:`A` and must then finally renounce further insertions\ [#f0028_1]_. Thus the eighth theorem cannot be applied arbitrarily often to a straight line. A perfectly sharp boundary cannot, to be sure, be specified; yet one must beware of inferring from the lack of a sharply specifiable boundary the absence of any boundary at all.

.. picture:: 0028.g1.png
   :class: archival-plate
   :alt: Inline diagram: line with successively interpolated points A, C_2, C_1, C, B
   :caption: Inline diagram: line with points :math:`A, C_2, C_1, C, B` (p. 18).

One learns the geometrical primitive concepts and axioms from objects from which one is comparatively only slightly distant; beyond such a region, therefore, their application is not without further ado justified. If, for example, one starts from a straight segment :math:`AB` and (VI) extends it beyond :math:`B` to :math:`B_1`, then :math:`BB_1` beyond :math:`B_1` to :math:`B_2`, :math:`B_1B_2` beyond :math:`B_2` to :math:`B_3`, and so forth, one can indeed still introduce straight segments :math:`AB_1`, :math:`AB_2`, and so on for a while, but sooner or later there comes a point :math:`B_n` of whose connection with the point :math:`A` by a straight segment there can be no talk without this concept losing its character as a primitive concept. One does indeed say (by calling every sequence of straight segments, in which any two adjacent ones unite into a straight segment, again a straight segment) that the segment :math:`AB` has been extended to :math:`B_1`, the segment :math:`AB_1` to :math:`B_2`, the segment :math:`AB_2` to :math:`B_3`, and so forth. That changes nothing, however, in the manner in which the points :math:`B_1 B_2 \ldots` are actually obtained; for when :math:`B_n` has receded too far from :math:`A`, one can no longer use :math:`A` in producing :math:`B_{n+1}`, though one can indeed use :math:`B_{n-1}`. Thus one will also not make use of the sixth axiom (or of the ninth\ [#f0028_2]_ theorem) arbitrarily often in one and the same figure, where once again a sharp boundary does not exist.

.. picture:: 0028.g2.png
   :class: archival-plate
   :alt: Inline diagram: line with successively extended points A, B, B_1, B_2, B_3
   :caption: Inline diagram: line with points :math:`A, B, B_1, B_2, B_3` (p. 18).

The following developments, like the preceding ones, always presuppose figures\ [#f0028_3]_ whose parts lie close enough together...

.. note::

   **Archival Witness — Folio 0029 (p. 19):** Verbatim transcription of this printed page awaits manual review (automated text-filter block during initial capture; no wording has been fabricated or substituted). `Inspect original scan (GitHub) <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0029.png>`_ · `Read folio notes <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0029.notes.rst>`_.

.. picture:: 0029.g1.png
   :class: archival-plate
   :alt: Fig. 3: Closed curve with nearby points A, B and distant point M
   :caption: Fig. 3. (Folio 0029, p. 19).

.. picture:: 0029.g2.png
   :class: archival-plate
   :alt: Fig. 4: Quadrilateral ABCD with diagonal AC (congruent triangles ABC and CDA)
   :caption: Fig. 4. (Folio 0029, p. 19).

.. note::

   **Archival Witness — Folio 0030 (p. 20):** Verbatim transcription of this printed page awaits manual review (automated text-filter block during initial capture; no wording has been fabricated or substituted). `Inspect original scan (GitHub) <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0030.png>`_ · `Read folio notes <https://github.com/geometor/pasch/blob/main/resources/vorlesungen_1882/folios/0030.notes.rst>`_.

----

.. [#f0016_1] Cf. § 12, end.

.. [#f0028_1] Cf. the more detailed discussion in § 23.

.. [#f0028_2] The twentieth rests upon the eighth and ninth.

.. [#f0028_3] Cf. Riemann, *Gesammelte Werke*, p. 266; :person:`F. Klein <klein>`, *Mathem. Ann.*, Vol. 4, pp. 576 and 624, Vol. 6, p. 134.

.. toctree::
   :hidden:

   de
   summary
   notes
