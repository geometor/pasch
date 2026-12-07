:layout: book
:type: section
:language: de
:title: § 22. Coordinaten
:nav_title: § 22
:canonical_id: § 22
:breadcrumb_title: § 22
:order: 24
:folios: 0186, 0187, 0188, 0189, 0190, 0191, 0192, 0193, 0194, 0195, 0196, 0197
:page: 176–187
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_22-de:
.. _pasch-sec_22-de:
.. _pasch-sec-22-de:

§ 22. Coordinaten
=================

.. rubric:: Moritz Pasch — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 22 (S. 176–187)\ [#f0186_1]_

.. rst-class:: german-source

Werden in einem einförmigen Gebilde drei Elemente :math:`abe` festgehalten, und wird unter :math:`p` ein beliebiges Element des Netzes :math:`abe`, unter :math:`x` der Index von :math:`p` in dem Netze verstanden, so durchläuft :math:`x = (abep)` alle rationalen Werthe\ [#f0186_2]_, mit Einschluss der Zahl :math:`\infty`, und es wird durch den Werth von :math:`x` das Element :math:`p` im Netze :math:`abe` ebenso vollständig bestimmt, wie umgekehrt :math:`x` durch :math:`p`. Nach dem Sprachgebrauch der analytischen Geometrie können wir daher die Zahl :math:`x` eine Coordinate des Elementes :math:`p` nennen. Da

.. math::

   (abea) = \infty,\quad (abeb) = 0,\quad (abee) = 1,

so haben :math:`a, b, e` die Coordinaten resp. :math:`\infty, 0, 1`; es wird :math:`a` das Unendlichkeitselement oder erste Fundamentalelement, :math:`b` das Nullelement oder zweite Fundamentalelement, :math:`e` das Einheitselement, :math:`x` die Coordinate von :math:`p` in dem durch :math:`a` als
erstes, :math:`b` als zweites Fundamentalelement und :math:`e` als Einheitselement
definirten Coordinatensysteme, kürzer die Coordinate von :math:`p`
im Netze :math:`abe` heissen.

Jede Zahl kann man als Quotient zweier endlichen Zahlen
:math:`x_1 : x_2` schreiben; :math:`x_1` und :math:`x_2` nehmen unabhängig von einander alle
endlichen Werthe an, nur dürfen sie nicht gleichzeitig :math:`= 0` angenommen
werden. Jedes derartige Werthepaar :math:`(x_1, x_2)` kann als Repräsentant
einer bestimmten Zahl, nämlich des Quotienten :math:`x_1 : x_2`,
gelten; aber umgekehrt hat diese Zahl nicht einen, sondern unendlich
viele Repräsentanten, nämlich alle Werthepaare von der Form
:math:`(\varrho x_1, \varrho x_2)`, wo :math:`\varrho` eine beliebige endliche und von Null verschiedene
Zahl bedeutet. Diejenigen Werthepaare, deren Glieder in rationalem
Verhältniss stehen, werden die Coordinaten aller Elemente eines
Netzes repräsentiren und dürfen deshalb als Repräsentanten der Elemente
selbst angesehen werden. Ist im Netze :math:`abe` das Paar :math:`(x_1, x_2)`
der Repräsentant des Elementes :math:`p` mit der Coordinate :math:`x`, so heissen
:math:`x_1, x_2` der (gewöhnlichen) Coordinate :math:`x = \frac{x_1}{x_2}` entsprechende
homogene Coordinaten oder homogene Coordinaten des
Elementes :math:`p` im Netze :math:`abe`, und man bezeichnet das Element :math:`p`
durch :math:`(x_1, x_2)`. Bei endlichem :math:`x` kann man :math:`x_1 = x, x_2 = 1`, bei
:math:`x = \infty` kann man :math:`x_1 = 1, x_2 = 0` nehmen. Die Fundamentalelemente
werden durch :math:`(1, 0)` und :math:`(0, 1)`, das Einheitselement durch
:math:`(1, 1)` dargestellt.

Die homogenen Coordinaten erweisen sich als zweckmässig schon
bei der Lösung der Aufgabe: Das Doppelverhältniss von vier
Elementen :math:`pqrs` zu berechnen, welche im Netze :math:`abe` durch
:math:`(x_1, x_2)`, :math:`(y_1, y_2)`, :math:`(z_1, z_2)`, :math:`(t_1, t_2)` repräsentirt werden. Sind
zuerst :math:`pqrs` von einander und von :math:`a` verschieden, so kommt:

.. math::

   (pqrs) &= \frac{\left(\frac{x_1}{x_2} - \frac{z_1}{z_2}\right)\left(\frac{y_1}{y_2} - \frac{t_1}{t_2}\right)}{\left(\frac{y_1}{y_2} - \frac{z_1}{z_2}\right)\left(\frac{x_1}{x_2} - \frac{t_1}{t_2}\right)} = \frac{(x_1 z_2 - x_2 z_1)(y_1 t_2 - y_2 t_1)}{(y_1 z_2 - y_2 z_1)(x_1 t_2 - x_2 t_1)} \\
          &= (srqp) = (rspq) = (qpsr),

.. math::

   (pqra) = \frac{\frac{x_1}{x_2} - \frac{z_1}{z_2}}{\frac{y_1}{y_2} - \frac{z_1}{z_2}} = \frac{(x_1 z_2 - x_2 z_1)(y_1 \cdot 0 - y_2 \cdot 1)}{(y_1 z_2 - y_2 z_1)(x_1 \cdot 0 - x_2 \cdot 1)}.

Demnach bleibt die Formel

.. math::

   (pqrs) = \frac{(x_1 z_2 - x_2 z_1)(y_1 t_2 - y_2 t_1)}{(y_1 z_2 - y_2 z_1)(x_1 t_2 - x_2 t_1)}

noch gültig, wenn eines der Elemente nach :math:`a` fällt, und schliesslich auch dann, wenn zwei Elemente identisch sind. — Diese
Formel lässt nochmals erkennen, dass :math:`pqrs` in :math:`srqp`, :math:`rspq`, :math:`qpsr`
permutirt werden dürfen. Sie ändert sich nicht, wenn man :math:`x_1` und
:math:`x_2` durch :math:`\varrho x_1` und :math:`\varrho x_2` ersetzt, oder :math:`y_1` und :math:`y_2` durch :math:`\varrho y_1` und :math:`\varrho y_2`,
u. s. w., — wie vorherzusehen war.

.. picture:: 0188.g1.png
   :class: archival-plate
   :alt: Fig. 68
   :caption: Fig. 68.

Zu den Gebilden zweiter Stufe übergehend, nehmen wir zuerst
auf einer Ebene vier feste Punkte :math:`abce` an, von denen keine drei
in gerader Linie liegen, und projiciren :math:`e` aus den Punkten :math:`a, b, c` auf die
Geraden resp. :math:`bc, ca, ab` nach :math:`e_1, e_2, e_3`. Ist :math:`p_1` ein Punkt des Netzes :math:`bce_1`,
:math:`p_2` ein Punkt des Netzes :math:`cae_2`, :math:`p` der
Durchschnittspunkt der Strahlen :math:`ap_1`
und :math:`bp_2`, endlich :math:`p_3` die Projection
von :math:`p` aus :math:`c` auf :math:`ab`, so sind die Büschel :math:`b(caep)` und :math:`p(e_1aeb)` perspectiv, folglich

.. math::

   (cae_2p_2) &= b(caep) = p(e_1aeb), \\
   (bce_1p_1) &= p(bce_1a) = p(e_1abc);

es existirt also auch ein Doppelverhältniss

.. math::

   p(e_1ace) = c(bape) = (bap_3e_3) = (abe_3p_3),

d. h. :math:`p_3` ist ein Punkt des Netzes :math:`abe_3`. Jeder Punkt :math:`p` der Ebene
:math:`abc`, welcher sich aus :math:`a, b, c` auf resp. :math:`bc, ca, ab` nach Punkten
der Netze :math:`bce_1, cae_2, abe_3` projicirt, wird ein Punkt des Netzes
:math:`abce` genannt; insbesondere sind alle Punkte der Netze :math:`bce_1, cae_2, abe_3`
Punkte des Netzes :math:`abce`. Bezeichnet man mit :math:`v_1, v_2` die
Coordinaten von :math:`p_1` im Netze :math:`bce_1`, mit :math:`w_1, w_2` die von :math:`p_2` im Netze
:math:`cae_2`, mit :math:`x_1, x_2` die von :math:`p_3` im Netze :math:`abe_3`, so ist

.. math::

   \frac{v_1}{v_2}\frac{w_1}{w_2}\frac{x_1}{x_2} = (bce_1p_1)(cae_2p_2)(abe_3p_3) = p(e_1aeb)\, p(e_1abc)\, p(e_1ace) = 1.

Bezeichnet man ferner den gemeinschaftlichen Werth der Quotienten

.. math::

   \frac{x_2 v_2}{v_1} = \frac{x_1 w_1}{w_2}

mit :math:`x_3`, so ist

.. math::

   x_2 : x_3 = v_1 : v_2, \qquad x_3 : x_1 = w_1 : w_2.

Es giebt also drei Zahlen :math:`x_1, x_2, x_3` von der Beschaffenheit, dass

.. math::

   \frac{x_2}{x_3} = (bce_1p_1) = a(bcep), \qquad \frac{x_3}{x_1} = (cae_2p_2) = b(caep), \\
   \frac{x_1}{x_2} = (abe_3p_3) = c(abep).

Dies bleibt auch dann richtig, wenn :math:`p` auf einer Seite des Dreiecks
:math:`abc`, aber nicht in einer Ecke liegt. Fällt :math:`p` z. B. in die :math:`ab`, aber
nicht nach :math:`a` oder :math:`b` selbst, so fallen :math:`p_1 p_2 p_3` resp. nach :math:`bap`, und
man hat :math:`x_3 = 0`, während :math:`x_1` und :math:`x_2` von Null verschieden sind.
Liegt :math:`p` aber in einer Ecke jenes Dreiecks, so wird einer der Punkte
:math:`p_1 p_2 p_3` unbestimmt, wenn :math:`p` sich z. B. mit :math:`a` deckt, so wird :math:`p_1` unbestimmt,
:math:`p_2` und :math:`p_3` fallen nach :math:`a`, man nimmt :math:`x_2 = 0, x_3 = 0` und
für :math:`x_1` eine beliebige endliche, von Null verschiedene Zahl.

Da von den Quotienten :math:`x_2 : x_3, x_3 : x_1, x_1 : x_2` höchstens einer
unbestimmt werden kann, so liefern die Zahlen :math:`x_1, x_2, x_3` mindestens
für zwei von den Punkten :math:`p_1, p_2, p_3` oder von den Strahlen :math:`ap_1`,
:math:`bp_2, cp_3` bestimmte Lagen und also stets den Punkt :math:`p` als Durchschnittspunkt
dieser Strahlen. Umgekehrt werden durch :math:`p` die drei
Zahlen nicht vollkommen bestimmt, vielmehr sind mit dem Werthsystem
:math:`(x_1, x_2, x_3)` als Repräsentanten des Punktes :math:`p` allemal unendlich
viele andere gleichberechtigt, nämlich alle Systeme :math:`(\varrho x_1, \varrho x_2, \varrho x_3)`,
wo :math:`\varrho` eine beliebige endliche, von Null verschiedene Zahl
bedeutet. Wenn wir daher :math:`x_1, x_2, x_3` Coordinaten des Punktes
:math:`p` im Netze :math:`abce` nennen, so sind diese Coordinaten als homogene
zu bezeichnen. Abgesehen davon, dass sie nicht gleichzeitig
Null werden können, unterliegen die Coordinaten noch der Beschränkung,
dass ihre Verhältnisse rationale Zahlen sein müssen,
können jedoch im Uebrigen beliebig angenommen werden.

Für alle Punkte der Netze :math:`bce_1, cae_2, abe_3` — aber nur für
diese — ist beziehungsweise :math:`x_1 = 0, x_2 = 0, x_3 = 0`. Die Punkte
:math:`a, b, c` haben der Reihe nach die Repräsentanten :math:`(1, 0, 0), (0, 1, 0)`,
:math:`(0, 0, 1)` und heissen der erste, zweite, dritte Fundamentalpunkt.
Der Punkt :math:`e` hat die Coordinaten :math:`(1, 1, 1)` und heisst
der Einheitspunkt. Die drei Fundamentalpunkte (in fester
Reihenfolge) bestimmen mit dem Einheitspunkte das Coordinatensystem.

Nimmt man jetzt auf einer Ebene vier feste Geraden :math:`ABCE`
an, von denen keine drei durch einen Punkt laufen, und nennt jede
Gerade :math:`G`, für welche zwei von den Doppelverhältnissen :math:`A(BCEG)`,
:math:`B(CAEG)`, :math:`C(ABEG)` existiren, eine Gerade des Netzes
:math:`ABCE`, so kann man für die Geraden dieses Netzes homogene
Coordinaten :math:`u_1, u_2, u_3` derart einführen, dass im Allgemeinen

.. math::

   \frac{u_2}{u_3} = A(BCEG), \qquad \frac{u_3}{u_1} = B(CAEG), \qquad \frac{u_1}{u_2} = C(ABEG).

Existiren zwei von diesen Doppelverhältnissen, so existirt auch das
dritte, ausser wenn :math:`G` eine der Geraden :math:`ABC` ist. Für :math:`A` nimmt
man als Coordinaten :math:`(1, 0, 0)` oder :math:`(\varrho, 0, 0)`, für :math:`B` :math:`(0, 1, 0)` oder :math:`(0, \varrho, 0)`, für :math:`C` :math:`(0, 0, 1)` oder :math:`(0, 0, \varrho)`, :math:`E` wird durch :math:`(1, 1, 1)`
oder :math:`(\varrho, \varrho, \varrho)` dargestellt. Die Geraden :math:`ABCE` bestimmen, die
drei ersten als Fundamentallinien, die letzte als Einheitslinie,
das Coordinatensystem.

Man pflegt in der Ebene Punkt- und Liniencoordinaten gleichzeitig
einzuführen, indem man in ihr ein Dreieck und ein Paar
Elemente, welche in Bezug auf das Dreieck Pol und Polare (§ 11
Seite 91) sind, festhält. Es seien :math:`abc` die Ecken des Dreiecks,
:math:`ABC` ihre Gegenseiten, der Punkt :math:`e` Pol der Geraden :math:`E` für :math:`abc`;
von den Punkten :math:`abce` sollen keine drei auf einer Geraden, also
auch von den Strahlen :math:`ABCE` keine drei in einem Büschel liegen.
(Die Figuren :math:`abce\, ABCE` und :math:`ABCE\, abce` sind polarreciprok.)
Nehmen wir einen Punkt :math:`p(x_1, x_2, x_3)` im Netze :math:`abce` und eine
Gerade :math:`G(u_1, u_2, u_3)` im Netze :math:`ABCE`, dann wird :math:`G` von den
Strahlen :math:`A, B, C, ap, bp, cp` resp. in :math:`\gamma_1, \gamma_2, \gamma_3, p_1, p_2, p_3` so
getroffen, dass

.. math::

   (\gamma_2 \gamma_3 \gamma_1 p_1) = -\frac{x_3 u_3}{x_2 u_2}, \qquad (\gamma_3 \gamma_1 \gamma_2 p_2) = -\frac{x_1 u_1}{x_3 u_3}, \qquad (\gamma_1 \gamma_2 \gamma_3 p_3) = -\frac{x_2 u_2}{x_1 u_1},

oder

.. math::

   (\gamma_1 \gamma_2 \gamma_3 p_1) = \frac{x_2 u_2}{x_2 u_2 + x_3 u_3}, \qquad (\gamma_1 \gamma_2 \gamma_3 p_2) = \frac{x_1 u_1 + x_3 u_3}{x_1 u_1}, \\
   (\gamma_1 \gamma_2 \gamma_3 p_3) = -\frac{x_2 u_2}{x_1 u_1};

denn bedeutet für einen Augenblick :math:`\varepsilon` den Punkt :math:`AE`, so ist

.. math::

   a(bcep) = \frac{x_2}{x_3}, \qquad A(BCEG) = (cb\varepsilon\gamma_1) = \frac{u_2}{u_3}, \qquad a(cbe\varepsilon) = -1, \\
   -\frac{x_2 u_2}{x_3 u_3} = a(cbpe) \cdot a(cbe\varepsilon) \cdot a(cb\varepsilon\gamma_1) = a(cbp\gamma_1) = (\gamma_2 \gamma_3 p_1 \gamma_1) \text{ u. s. w.}

Liegt :math:`p` auf :math:`G`, so fällt :math:`p` mit :math:`p_1, p_2, p_3` zusammen, die Doppelverhältnisse
:math:`(\gamma_1 \gamma_2 \gamma_3 p_1)`, :math:`(\gamma_1 \gamma_2 \gamma_3 p_2)`, :math:`(\gamma_1 \gamma_2 \gamma_3 p_3)` werden identisch, die
Summe :math:`x_1 u_1 + x_2 u_2 + x_3 u_3` wird Null, und umgekehrt. Man überzeugt
sich leicht, dass dies auch dann richtig bleibt, wenn eine
oder mehrere Coordinaten verschwinden.

Sind nun :math:`q(y_1, y_2, y_3)` und :math:`r(z_1, z_2, z_3)` Punkte des Netzes
:math:`abce`, und macht man

.. math::

   v_1 = y_2 z_3 - y_3 z_2, \qquad v_2 = y_3 z_1 - y_1 z_3, \qquad v_3 = y_1 z_2 - y_2 z_1,

so verhalten sich :math:`v_1, v_2, v_3` wie ganze Zahlen, ohne gleichzeitig
verschwinden zu können, und stellen, da

.. math::

   y_1 v_1 + y_2 v_2 + y_3 v_3 = 0, \qquad z_1 v_1 + z_2 v_2 + z_3 v_3 = 0,

eine Gerade dar, welche zum Netze :math:`ABCE` gehört und die Punkte
:math:`qr` enthält, d. h.: *Verbindet man zwei Punkte des Netzes* :math:`abce`, *so* *erhält man eine Gerade des Netzes* :math:`ABCE`; *sucht man den Durchschnittspunkt
zweier Geraden des Netzes* :math:`ABCE`, *so erhält man einen
Punkt des Netzes* :math:`abce`. Nennen wir daher solche Geraden auch
„Geraden des Netzes :math:`abce`“, ihre Coordinaten auch „Coordinaten
im Netze :math:`abce`“, jene Punkte auch „Punkte des Netzes
:math:`ABCE`“ u. s. w., *so sind alle Punkte und Geraden, welche aus den
Punkten* :math:`abce` *oder aus den Geraden* :math:`ABCE` *dadurch hervorgehen,
dass man in der Ebene* :math:`abc` *nur Punkte durch Geraden verbindet
und Durchschnittspunkte von Geraden aufsucht, Elemente des Netzes*
:math:`abce` *oder nach Belieben* :math:`ABCE` *zu nennen. Und nach § 15
(Seite 120 f.) lassen sich alle Elemente des Netzes aus den Punkten*
:math:`abce` *oder aus den Geraden* :math:`ABCE` *durch jene Constructionen allein
herstellen.*

Die Gleichung :math:`x_1 u_1 + x_2 u_2 + x_3 u_3 = 0` ist die nothwendige
und hinreichende Bedingung für das Aneinanderliegen
der Elemente :math:`(x_1, x_2, x_3)` und :math:`(u_1, u_2, u_3)`, von denen
das eine ein Punkt, das andere eine Gerade des Netzes
:math:`abce` ist.

Das Element :math:`(x_1, x_2, x_3)` werde mit :math:`x` bezeichnet, das Element
:math:`(p_1, p_2, p_3)` mit :math:`p` u. s. w. Durch den Punkt :math:`x` des Netzes :math:`abce`
kann man vier zum Netze gehörige Strahlen ziehen, indem man :math:`x`
mit vier Punkten :math:`pqrs` des Netzes verbindet. Der Strahl :math:`xp` hat
die Coordinaten

.. math::

   x_2 p_3 - x_3 p_2, \qquad x_3 p_1 - x_1 p_3, \qquad x_1 p_2 - x_2 p_1.

Folglich ist das Doppelverhältniss

.. math::

   A(B, C, E, xp) = \frac{x_3 p_1 - x_1 p_3}{x_1 p_2 - x_2 p_1}, \qquad \text{ebenso } A(B, C, E, xq) = \frac{x_3 q_1 - x_1 q_3}{x_1 q_2 - x_2 q_1} \text{ u. s. w.}

Daraus ergibt sich aber auch für die Strahlen :math:`xp`, :math:`xq`, :math:`xr`, :math:`xs` ein
Doppelverhältniss

.. math::

   \frac{(x_3 p_1 - x_1 p_3)(x_1 r_2 - x_2 r_1) - (x_1 p_2 - x_2 p_1)(x_3 r_1 - x_1 r_3)}{(x_3 q_1 - x_1 q_3)(x_1 r_2 - x_2 r_1) - (x_1 q_2 - x_2 q_1)(x_3 r_1 - x_1 r_3)} \times \\
   \frac{(x_3 q_1 - x_1 q_3)(x_1 s_2 - x_2 s_1) - (x_1 q_2 - x_2 q_1)(x_3 s_1 - x_1 s_3)}{(x_3 p_1 - x_1 p_3)(x_1 s_2 - x_2 s_1) - (x_1 p_2 - x_2 p_1)(x_3 s_1 - x_1 s_3)},

und wenn z. B. :math:`(xpr)` die Determinante :math:`\Sigma \pm x_1 p_2 r_3` bedeutet, so ist

.. math::

   x(pqrs) = \frac{(xpr)(xqs)}{(xqr)(xps)}.

War :math:`x_1 = 0`, so musste man :math:`ABC` durch :math:`BCA` oder :math:`CAB` ersetzen.

Auf der Geraden :math:`u` des Netzes :math:`abce` kann man vier Punkte
des Netzes bestimmen, indem man :math:`u` mit vier Strahlen :math:`\alpha\beta\gamma\delta` des
Netzes zum Schneiden bringt. Für diese Punkte ergiebt sich das
Doppelverhältniss

.. math::

   u(\alpha\beta\gamma\delta) = \frac{(u\alpha\gamma)(u\beta\delta)}{(u\beta\gamma)(u\alpha\delta)}

Sind also :math:`xpqrs` gleichartige Elemente des Netzes :math:`abce`, und
liegen von den vier Elementen :math:`pqrs` keine drei in einem einförmigen
Gebilde, so existiren mindestens zwei von den Doppelverhältnissen

.. math::

   p(qrsx), \qquad q(rpsx), \qquad r(pqsx),

d. h. :math:`x` ist ein Element des Netzes :math:`pqrs`, und überhaupt alle Punkte
und Geraden des Netzes :math:`abce` gehören zum Netze :math:`pqrs`, insbesondere
:math:`abce\, ABCE` selbst. *Bezeichnet man mit* :math:`pqrs` *vier Punkte des
Netzes* :math:`abce`, *von denen keine drei in gerader Linie liegen, oder vier
Geraden des Netzes* :math:`abce`, *von denen keine drei sich in einem Punkte
treffen, so gehören alle Elemente des Netzes* :math:`abce` *auch zum Netze*
:math:`pqrs` *und umgekehrt.*

Die vorstehenden planimetrischen Betrachtungen lassen sich sofort
auf centrische Figuren übertragen. Durch einen beliebigen
Punkt ziehe man drei Strahlen :math:`abc`, welche durch drei Ebenen :math:`ABC`
verbunden werden, und ausserhalb dieser Ebenen einen Strahl :math:`e`
nebst der (nach § 11 Seite 92) als Polare für :math:`abc` zu :math:`e` gehörigen
Ebene :math:`E`. Diejenigen Strahlen und Ebenen des Bündels :math:`abc`, welche
aus den Strahlen :math:`abce` oder aus den Ebenen :math:`ABCE` dadurch hervorgehen,
dass man nur Strahlen durch Ebenen verbindet und
Durchschnittslinien von Ebenen aufsucht, werden Elemente des
Netzes :math:`abce` oder :math:`ABCE` genannt. Sind :math:`pqrs` vier Strahlen
oder vier Ebenen des Netzes :math:`abce`, von denen keine drei in einem
Büschel liegen, so gehören alle Elemente des Netzes :math:`abce` auch
zum Netze :math:`pqrs` und umgekehrt. Diese Elemente haben je drei
homogene Coordinaten im Netze :math:`abce` oder :math:`ABCE`; :math:`abc`
heissen Fundamentalstrahlen, :math:`e` Einheitsstrahl, :math:`ABC`
Fundamentalebenen, :math:`E` Einheitsebene des Coordinatensystemes.
Sind :math:`x_1 x_2 x_3` die Coordinaten des Strahles :math:`x`, :math:`u_1 u_2 u_3` die der
Ebene :math:`u` im Netze :math:`abce`, so hat man:

.. math::

   \frac{x_2}{x_3} = a(bcex) \text{ u. s. w.,} \qquad \frac{u_2}{u_3} = A(BCEu) \text{ u. s. w.}

Der Strahl :math:`x` und die Ebene :math:`u` liegen dann und nur dann aneinander,
wenn

.. math::

   x_1 u_1 + x_2 x_2 + x_3 u_3 = 0.

Sind :math:`xpqrs` Strahlen oder Ebenen des Netzes, so hat man:

.. math::

   x(pqrs) = \frac{(xpr)(xqs)}{(xqr)(xps)}

Damit verlassen wir die Gebilde zweiter Stufe. Wir nehmen
jetzt fünf feste Punkte an, :math:`abcde`, von denen keine vier auf einer Ebene liegen, und projiciren :math:`e` aus den Punkten :math:`a, b, c, d` auf die
Ebenen resp. :math:`bcd, cda, dab, abc` nach :math:`e_1, e_2, e_3, e_4`. Die Ebene
:math:`abe` mag die Gerade :math:`cd` im Punkte :math:`e_{12}` schneiden, die Ebene :math:`ace`
die Gerade :math:`bd` im Punkte :math:`e_{13}` u. s. w. Sind :math:`p_{12}, p_{23}, p_{34}` Punkte
resp. der Netze :math:`cde_{12}, ade_{23}, abe_{34}`, ist :math:`p` der Durchschnittspunkt
der Ebenen :math:`abp_{12}, bcp_{23}, cdp_{34}`, und werden die Geraden :math:`ac, ad`,
:math:`bd` resp. von den Ebenen :math:`bdp, bcp, acp` in den Punkten :math:`p_{24}, p_{23}`,
:math:`p_{13}` getroffen, so sind :math:`p_{24}, p_{23}, p_{13}` Punkte resp. der Netze :math:`ace_{24}`,
:math:`ade_{23}, bde_{13}`; denn wenn man noch :math:`p` aus :math:`a, b, c, d` resp. auf :math:`bcd`,
:math:`cda, dab, abc` nach :math:`p_1, p_2, p_3, p_4` projicirt, so ist in der Ebene
:math:`cda` der Punkt :math:`e_2` aus :math:`c, d, a` auf resp. :math:`da, ac, cd` nach :math:`e_{23}, e_{24}`,
:math:`e_{12}` projicirt, ebenso :math:`p_2` nach :math:`p_{23}, p_{24}, p_{12}`, folglich liegt :math:`p_{24}` im Netze
:math:`ace_{24}` u. s. w.; und man bemerkt, dass die Punkte :math:`p_1, p_2, p_3, p_4`
resp. zu den Netzen :math:`bcde_1, cdae_2, dabe_3, abce_4` gehören. Jeder
Punkt :math:`p`, welcher sich aus :math:`a, b, c, d` auf resp. :math:`bcd, cda, dab, abc`
nach Punkten der Netze :math:`bcde_1, cdae_2, dabe_3, abce_4` projicirt, wird
ein Punkt des Netzes :math:`abcde` genannt; die Gerade :math:`cd` wird von
der Ebene :math:`abp` in einem Punkte :math:`p_{12}` des Netzes :math:`cde_{12}` getroffen
u. s. w. Insbesondere sind alle Punkte der Netze :math:`bcde_1, cdae_2`,
:math:`dabe_3, abce_4` zum Netze :math:`abcde` zu rechnen.

Es seien :math:`x_1 x_2 x_3` die Coordinaten von :math:`p_4` im Netze :math:`abce_4`, also

.. math::

   \frac{x_2}{x_3} = (bce_{14}p_{14}), \qquad \frac{x_3}{x_1} = (cae_{24}p_{24}), \qquad \frac{x_1}{x_2} = (abe_{34}p_{34}).

Dann kann man die Zahl :math:`x_4` so hinzufügen, dass :math:`x_2 x_3 x_4` die Coordinaten
von :math:`p_1` im Netze :math:`bcde_1` werden, dass also noch

.. math::

   \frac{x_3}{x_4} = (cde_{12}p_{12}), \qquad \frac{x_4}{x_2} = (dbe_{13}p_{13}).

Aus den Werthen von :math:`(ace_{24}p_{24})` und :math:`(cde_{12}p_{12})`, oder von
:math:`(abe_{34}p_{34})` und :math:`(bde_{13}p_{13})` folgt:

.. math::

   \frac{x_4}{x_1} = (dae_{23}p_{23}).

Die Zahlen :math:`x_1 x_2 x_3 x_4` haben also die Eigenschaft, dass :math:`x_2 x_3 x_4` die
Coordinaten von :math:`p_1` im Netze :math:`bcde_1`, :math:`x_3 x_4 x_1` die von :math:`p_2` im Netze
:math:`cdae_2`, :math:`x_4 x_1 x_2` die von :math:`p_3` im Netze :math:`dabe_3`, :math:`x_1 x_2 x_3` die von :math:`p_4` im
Netze :math:`abce_4` vorstellen. Solche Zahlen sind auch dann vorhanden,
wenn :math:`p` mit zweien der Punkte :math:`abcd` in gerader Linie liegt, aber
in keinen dieser Punkte fällt. Liegt :math:`p` z. B. in der :math:`ab`, aber nicht
in :math:`a` oder :math:`b`, so fallen :math:`p_1 p_2 p_3 p_4` nach resp. :math:`bapp`, und man hat
:math:`x_3 = 0, x_4 = 0`, aber :math:`x_1, x_2` nicht Null. Vereinigt sich :math:`p` mit einem
der Punkte :math:`abcd`, so wird eine der Projectionen :math:`p_1 p_2 p_3 p_4` unbestimmt;
fällt :math:`p` z. B. nach :math:`a`, so wird :math:`p_1` unbestimmt, :math:`p_2 p_3 p_4` fallen nach :math:`a`, man nimmt :math:`x_2 = 0, x_3 = 0, x_4 = 0` und für :math:`x_1` irgend eine
endliche, von Null verschiedene Zahl.

Die Zahlen :math:`x_1 x_2 x_3 x_4` bestimmen den Punkt :math:`p` als Durchschnittspunkt
der Ebenen :math:`abp_{12}`, :math:`acp_{13}` u. s. w. und heissen Coordinaten
von :math:`p` im Netze :math:`abcde`; man kann statt ihrer auch :math:`\varrho x_1`, :math:`\varrho x_2`,
:math:`\varrho x_3`, :math:`\varrho x_4` nehmen, wenn :math:`\varrho` weder :math:`0` noch :math:`\infty` ist. Diese Coordinaten
sind wieder als homogene zu bezeichnen; sie können nicht gleichzeitig
Null werden, ihre Verhältnisse sind rationale Zahlen, andere
Beschränkungen bestehen nicht. Für alle Punkte des Netzes :math:`bcde_1`
ist :math:`x_1 = 0`, für alle Punkte des Netzes :math:`cde_{12}` ist :math:`x_1 = x_2 = 0`, u. s. w.
Die Punkte :math:`a, b, c, d, e` haben der Reihe nach die Repräsentanten
:math:`(1, 0, 0, 0)`, :math:`(0, 1, 0, 0)`, :math:`(0, 0, 1, 0)`, :math:`(0, 0, 0, 1)`, :math:`(1, 1, 1, 1)` und
heissen der erste, zweite, dritte, vierte Fundamentalpunkt,
beziehungsweise der Einheitspunkt. Die vier Fundamentalpunkte
(in fester Reihenfolge) bestimmen mit dem Einheitspunkte das
Coordinatensystem.

Analog werden nach dem Gesetze von der Reciprocität zwischen
Punkt und Ebene, wenn von den fünf festen Ebenen :math:`ABCDE`
keine vier in einem Bündel liegen, die Ebenen des Netzes
:math:`ABCDE` und ihre Coordinaten definirt; :math:`ABCD` werden die Fundamentalebenen,
:math:`E` die Einheitsebene des Coordinatensystemes.
Ist :math:`P` eine Ebene des Netzes :math:`ABCDE` mit den Coordinaten
:math:`u_1 u_2 u_3 u_4`, so hat man im Allgemeinen:

.. math::

   \frac{u_1}{u_2} &= (CDA, CDB, CDE, CDP), \\
   \frac{u_1}{u_3} &= (BDA, BDC, BDE, BDP), \quad \text{u. s. w.}

Man pflegt Punkt- und Ebenencoordinaten gleichzeitig einzuführen,
indem man vier feste Punkte :math:`a, b, c, d`, welche durch vier
Ebenen :math:`A, B, C, D` (nämlich :math:`bcd, cda, dab, abc`) verbunden werden,
und ausserhalb dieser Ebenen einen Punkt :math:`e` nebst seiner Polarebene
:math:`E` für :math:`abcd` (§ 11 Schluss) annimmt, so dass :math:`abcde\, ABCDE`
und :math:`ABCDE\, abcde` polarreciprok werden. Der Punkt :math:`e_1`, in welchem
die Gerade :math:`ae` der Ebene :math:`A` begegnet, ist dann der Pol der
Geraden :math:`AE` für :math:`bcd`. Es sei :math:`p(x_1, x_2, x_3, x_4)` ein Punkt im Netze
:math:`abcde`, :math:`P(u_1, u_2, u_3, u_4)` eine Ebene im Netze :math:`ABCDE`; von den
Ebenen :math:`A, B, C, D` werde :math:`P` in den Geraden :math:`g_1, g_2, g_3, g_4`, von
den Strahlen :math:`ap, bp, cp, dp` in den Punkten :math:`p_1, p_2, p_3, p_4` getroffen.
Im Netze :math:`bcde_1` hat die Gerade :math:`g_1` die Coordinaten :math:`u_2 u_3 u_4`,
die Projection :math:`p'` des Punktes :math:`p` aus :math:`a` auf :math:`A` die Coordinaten
:math:`x_2 x_3 x_4`. Bezeichnet man den Punkt :math:`g_1 g_2` d. i. :math:`ABP` (also den
Durchschnittspunkt der Geraden :math:`cd` mit der Ebene :math:`P`) mit :math:`\gamma_{12}` u. s. w., so liegen :math:`\gamma_{12} p_3 p_4` auf einer Geraden (nämlich auf den Ebenen :math:`P`
und :math:`cdp`) u. s. w.

Wenn von den Geraden :math:`g_1 g_2 g_3 g_4` keine drei durch einen Punkt
gehen (d. h. wenn :math:`P` keinen Fundamentalpunkt enthält, oder wenn
:math:`u_1 u_2 u_3 u_4` von Null verschieden sind), so kann man auf der Ebene
:math:`P` etwa von :math:`g_1` den Pol :math:`\varepsilon` in Bezug auf :math:`g_2 g_3 g_4` (oder :math:`\gamma_{34}\gamma_{24}\gamma_{23}`) construiren
und findet

.. math::

   x_2 u_2, \qquad x_3 u_3, \qquad x_4 u_4

als Coordinaten von :math:`p_2` im Netze :math:`g_2 g_3 g_4 g_1` (oder :math:`\gamma_{34}\gamma_{24}\gamma_{23}\varepsilon`),

.. math::

   -x_1 u_1 - x_3 u_3 - x_4 x_4, \qquad x_3 u_3, \qquad x_4 u_4

als Coordinaten von :math:`p_1` in demselben Netze, u. s. w. Wird nämlich
in der Ebene :math:`A` der Punkt :math:`p'` aus :math:`b` auf die Gerade :math:`cd` nach :math:`p''`
projicirt, so erhält man nach einer oben (Seite 180) gemachten Bemerkung,
wenn man noch berücksichtigt, dass :math:`p'' p_2 \gamma_{34}` auf einer
Geraden (nämlich auf den Ebenen :math:`P` und :math:`abp`) liegen, und dass die
Indices permutirt werden dürfen:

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

Liegt :math:`p` auf :math:`P`, so fällt :math:`p` mit :math:`p_1, p_2, p_3, p_4` zusammen, die
Summe :math:`x_1 u_1 + x_2 u_2 + x_3 u_3 + x_4 u_4` wird Null, und umgekehrt. Von
der Beschränkung, dass :math:`P` keinen Fundamentalpunkt enthalten
soll, kann man sich leicht befreien. Sind daher :math:`q(y_1 y_2 y_3 y_4)`,
:math:`r(z_1 z_2 z_3 z_4)`, :math:`s(t_1 t_2 t_3 t_4)` Punkte des Netzes :math:`abcde`, und setzt man
die Determinanten

.. math::

   \begin{vmatrix} y_2 & y_3 & y_4 \\ z_2 & z_3 & z_4 \\ t_2 & t_3 & t_4 \end{vmatrix} = v_1, \qquad
   \begin{vmatrix} y_3 & y_1 & y_4 \\ z_3 & z_1 & z_4 \\ t_3 & t_1 & t_4 \end{vmatrix} = v_2, \\
   \begin{vmatrix} y_1 & y_2 & y_4 \\ z_1 & z_2 & z_4 \\ t_1 & t_2 & t_4 \end{vmatrix} = v_3, \qquad
   -\begin{vmatrix} y_1 & y_2 & y_3 \\ z_1 & z_2 & z_3 \\ t_1 & t_2 & t_3 \end{vmatrix} = v_4,

so verschwinden die Summen

.. math::

   y_1 v_1 + y_2 v_2 + y_3 v_3 + y_4 v_4, \qquad z_1 v_1 + z_2 v_2 + z_3 v_3 + z_4 v_4, \\
   t_1 v_1 + t_2 v_2 + t_3 v_3 + t_4 v_4,

und es stellen :math:`v_1 v_2 v_3 v_4` eine Ebene dar, welche zum Netze :math:`ABCDE`
gehört und die Punkte :math:`q, r, s` enthält, d. h.: *Verbindet man drei
Punkte des Netzes* :math:`abcde`, *so erhält man eine Ebene des Netzes*
:math:`ABCDE`; *sucht man den Durchschnittspunkt dreier Ebenen des
Netzes* :math:`ABCDE`, *so erhält man einen Punkt des Netzes* :math:`abcde`.
Demnach fallen die Geraden, welche je zwei Punkte des Netzes
:math:`abcde` verbinden, mit den Geraden, in welchen je zwei Ebenen
des Netzes :math:`ABCDE` sich schneiden, zusammen. Diese Geraden
sollen „Geraden des Netzes :math:`abcde`“ oder „Geraden des
Netzes :math:`ABCDE`“, die Ebenen des Netzes :math:`ABCDE` auch „Ebenen
des Netzes :math:`abcde`“, ihre Coordinaten auch „Coordinaten
im Netze :math:`abcde`“, die Punkte des Netzes :math:`abcde` auch „Punkte
des Netzes :math:`ABCDE`“, ihre Coordinaten auch „Coordinaten im
Netze :math:`ABCDE`“ heissen. *Alle Punkte, Geraden und Ebenen,
welche aus den Punkten* :math:`abcde` *oder aus den Ebenen* :math:`ABCDE`
*durch graphische Constructionen hervorgehen, sind Elemente des Netzes*
:math:`abcde` *(oder des Netzes* :math:`ABCDE`). *Und alle Elemente des Netzes
werden aus den Punkten* :math:`abcde` *oder aus den Ebenen* :math:`ABCDE`
*durch graphische Constructionen hergestellt.*

Die Gleichung :math:`x_1 u_1 + x_2 u_2 + x_3 u_3 + x_4 u_4 = 0` ist die
nothwendige und hinreichende Bedingung für das Aneinanderliegen
der Elemente :math:`(x_1 x_2 x_3 x_4)` und :math:`(u_1 u_2 u_3 u_4)`,
von denen das eine ein Punkt, das andere eine Ebene
des Netzes :math:`abcde` ist.

Das Element :math:`(x_1 x_2 x_3 x_4)` werde mit :math:`x` bezeichnet, das Element
:math:`(y_1 y_2 y_3 y_4)` mit :math:`y` u. s. w. Durch die Punkte :math:`x` und :math:`y` des Netzes
:math:`abcde` kann man vier zum Netze gehörige Ebenen legen, indem
man die Gerade :math:`xy` mit vier Punkten :math:`pqrs` des Netzes verbindet.
Die Ebene :math:`xyp` hat die Coordinaten :math:`\Sigma \pm x_2 y_3 p_4`, :math:`\Sigma \pm x_3 y_1 p_4`
u. s. w., so dass

.. math::

   CD(A, B, E, xyp) = \frac{\Sigma \pm x_2 y_3 p_4}{\Sigma \pm x_3 y_1 p_4},

ebenso

.. math::

   CD(A, B, E, xyq) = \frac{\Sigma \pm x_2 y_3 q_4}{\Sigma \pm x_3 y_1 q_4}

u. s. w. Folglich bestimmen die Ebenen :math:`xyp, xyq, xyr, xys` ein
Doppelverhältniss

.. math::

   &\frac{\Sigma \pm x_2 y_3 p_4 \cdot \Sigma \pm x_3 y_1 r_4 - \Sigma \pm x_3 y_1 p_4 \cdot \Sigma \pm x_2 y_3 r_4}{\Sigma \pm x_2 y_3 q_4 \cdot \Sigma \pm x_3 y_1 r_4 - \Sigma \pm x_3 y_1 q_4 \cdot \Sigma \pm x_2 y_3 r_4} \\
   \times\ &\frac{\Sigma \pm x_2 y_3 q_4 \cdot \Sigma \pm x_3 y_1 s_4 - \Sigma \pm x_3 y_1 q_4 \cdot \Sigma \pm x_2 y_3 s_4}{\Sigma \pm x_2 y_3 p_4 \cdot \Sigma \pm x_3 y_1 s_4 - \Sigma \pm x_3 y_1 p_4 \cdot \Sigma \pm x_2 y_3 s_4}

Bedeutet daher z. B. :math:`(xypr)` die Determinante :math:`\Sigma \pm x_1 y_2 p_3 r_4`, so ist

.. math::

   xy(pqrs) = \frac{(xypr)(xyqs)}{(xyqr)(xyps)}

Im Falle :math:`x_3 y_4 - x_4 y_3 = 0`, d. i. :math:`x_3 : x_4 = y_3 : y_4`, ersetzt man :math:`ABCD`
durch eine Permutation.

Auf der Durchschnittslinie zweier Ebenen :math:`u` und :math:`v` des Netzes
:math:`abcde` werden vier Punkte des Netzes bestimmt, indem man die
Gerade :math:`uv` mit vier Ebenen :math:`\alpha\beta\gamma\delta` des Netzes durchschneidet. Für
diese Punkte ergiebt sich das Doppelverhältniss

.. math::

   uv(\alpha\beta\gamma\delta) = \frac{(uv\alpha\gamma)(uv\beta\delta)}{(uv\beta\gamma)(uv\alpha\delta)}.

Sind also :math:`xypqrs` gleichartige Elemente des Netzes :math:`abcde`, und
liegen von den fünf Elementen :math:`pqrsx` keine vier in einem Gebilde
zweiter Stufe, so existiren mindestens drei von den Doppelverhältnissen

.. math::

   rs(pqxy), \qquad qs(prxy), \qquad qr(psxy) \quad \text{u. s. w.,}

d. h. :math:`y` ist ein Element des Netzes :math:`pqrsx`, und überhaupt alle Elemente
des Netzes :math:`abcde` gehören zum Netze :math:`pqrsx`, insbesondere
:math:`abcde\, ABCDE` selbst. *Bezeichnet man mit* :math:`pqrsx` *fünf Punkte des
Netzes* :math:`abcde`, *von denen keine vier in einer Ebene liegen, oder fünf
Ebenen des Netzes* :math:`abcde`, *von denen keine vier durch einen Punkt
gehen, so sind alle Elemente des Netzes* :math:`abcde` *auch Elemente des
Netzes* :math:`pqrsx` *und umgekehrt.*

----

.. [#f0186_1] Vergl. zu diesem Paragraphen Möbius, der barycentrische Calcul, zweiter Abschnitt, sechstes Capitel; Staudt, Beiträge zur Geometrie der Lage § 29, Lüroth, Mathem. Annalen Bd. 8 S. 207 ff., Sturm, ebendas. Bd. 9 S. 343 ff., Fiedler, darstellende Geometrie II. Aufl. S. 523 ff. und S. 739 f. — Der Inhalt dieses und des vorhergehenden Paragraphen stammt im Wesentlichen aus einer im Wintersemester 1873/74 gehaltenen Vorlesung.

.. [#f0186_2] Mit der Einschränkung, welche in § 23 zur Sprache kommt.
