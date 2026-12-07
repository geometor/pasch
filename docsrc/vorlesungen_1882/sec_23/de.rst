:layout: book
:type: section
:language: de
:title: § 23. Die stetige Zahlenreihe in der Geometrie
:nav_title: § 23
:canonical_id: § 23
:breadcrumb_title: § 23
:order: 25
:folios: 0197, 0198, 0199, 0200, 0201, 0202, 0203, 0204, 0205, 0206, 0207, 0208, 0209, 0210, 0211
:page: 187–201
:tracks: English: index | German: de | Summary: summary | Notes: notes

.. _vorlesungen_1882-sec_23-de:
.. _pasch-sec_23-de:
.. _pasch-sec-23-de:

§ 23. Die stetige Zahlenreihe in der Geometrie
==============================================

.. rubric:: Moritz Pasch — *Vorlesungen über neuere Geometrie* (Leipzig, 1882), § 23 (S. 187–201)

.. rst-class:: german-source

Wurden fünf Punkte :math:`a, b, c, d, e` festgehalten, von denen keine
vier in einer Ebene liegen, so konnten wir jedes Element des Netzes
:math:`abcde` durch Zahlen darstellen. Jeder graphischen Beziehung zwischen
solchen Elementen entsprach ein gewisser Zusammenhang
zwischen den Zahlen, welche zur Darstellung der Elemente dienten.

Es war aber noch nicht zu erkennen, ob sich die analytische Behandlung
auf alle Elemente ausdehnen lässt.

Zuerst waren Zahlen zur Unterscheidung der Elemente von
Netzen in einförmigen Gebilden eingeführt worden; wir werden demgemäss
auch jetzt zuerst ein einförmiges Gebilde in Betracht ziehen.
Es seien :math:`a, b, e` beliebige Punkte einer Geraden, welche den eigentlichen
Punkt :math:`p` enthält, und in dieser Geraden mögen die eigentlichen
Punkte :math:`f` und :math:`g` auf verschiedenen Seiten von :math:`p` angenommen
werden. Im Netze :math:`abe` kann ich (§ 21 Seite 176) einen eigentlichen
Punkt :math:`B` zwischen :math:`f` und :math:`p`, einen eigentlichen Punkt :math:`E` zwischen
:math:`p` und :math:`g`, endlich einen nicht zur Strecke :math:`BE` gehörigen Punkt :math:`A`
construiren, so dass :math:`BE` durch :math:`Ap`
getrennt werden, und um festzustellen,
ob :math:`p` zum Netze :math:`abe` gehört, brauche
ich nur die Beziehung jenes Punktes
zum Netze :math:`ABE` zu untersuchen.

.. picture:: 0198.g1.png
   :class: archival-plate
   :alt: Unnumbered inline diagram showing line segment BE with points h, p, k and approximating points h', k'

Wenn nun der Punkt :math:`p` einen
Index im Netze :math:`ABE` besitzt, so ist der letztere jedenfalls zwischen
:math:`0` und :math:`1` gelegen (§ 21 Seite 176); es wird daher genügen, die
Punkte des Netzes :math:`ABE`, welche den Indices

.. math::

   \frac{1}{2}; \quad \frac{1}{3}, \frac{2}{3}; \quad \frac{1}{4}, \frac{2}{4}, \frac{3}{4}; \quad \ldots

entsprechen, der Reihe nach zu construiren und darauf zu achten,
ob man unter ihnen dem Punkte :math:`p` begegnet.

Allein nach den bereits in den beiden ersten Paragraphen
(Seite 18 und 25, vergl. auch § 15 Schluss) gemachten Bemerkungen
ist diese Construction nicht beliebig weit auszudehnen, vielmehr
lässt sich allemal unter Berücksichtigung der Verhältnisse des einzelnen
Falles eine Grenze angeben, welche man nicht zu überschreiten
hat. Um eine solche Grenze zu ermitteln, geht man von
der Erwägung aus:

   dass man in jedem einzelnen Falle eine Strecke :math:`MN`
   anzugeben vermag, innerhalb deren einzelne Punkte
   nicht mehr von einander unterschieden werden, und
   dass von jeder congruenten oder kleineren Strecke
   dasselbe gilt.

(Vergl. die Einleitung, Seite 3.) Man mache nun auf der Geraden
:math:`ab` zu beiden Seiten von :math:`p` die Strecken :math:`ph` und :math:`pk` mit :math:`MN` congruent
und bestimme zwei Punkte :math:`h'` und :math:`k'` des Netzes :math:`ABE`,
welche zwischen :math:`p` und :math:`h`, resp. zwischen :math:`p` und :math:`k` fallen; die Indices
von :math:`h'` und :math:`k'` im Netze :math:`ABE` sind positive echte Brüche,
welche — auf den kleinsten gemeinschaftlichen Nenner gebracht — durch :math:`\frac{r}{v}, \frac{s}{v}` dargestellt werden mögen. Da :math:`p` zwischen :math:`h'` und :math:`k'`
liegt, so können (§ 21 Seite 176) als etwaige Indices von :math:`p` im
Netze :math:`ABE` nur diejenigen (positiven, echt gebrochenen) Zahlen
in Betracht kommen, welche zwischen :math:`\frac{r}{v}` und :math:`\frac{s}{v}` liegen. Mindestens
eine solche Zahl kommt in der Reihe

.. math::

   \frac{1}{v+1}, \frac{2}{v+1}, \ldots, \frac{v}{v+1}

vor; der entsprechende Punkt ist, wenn er nicht genau mit :math:`p` zusammenfällt,
doch nicht merklich von :math:`p` verschieden, da er sonst
zwischen :math:`h'` und :math:`p` oder zwischen :math:`p` und :math:`k'` musste eingeschaltet werden
können. Dasselbe gilt für die Nenner :math:`v+2, v+3, \ldots`;
überhaupt werden die Punkte, welche den Zahlen zwischen :math:`\frac{r}{v}` und
:math:`\frac{s}{v}` entsprechen, soweit deren Construction gelingt, von :math:`p` nicht merklich
differiren.

Wenn man nicht schon unter den positiven echten Brüchen
mit kleinerem Nenner eine Zahl angetroffen hat, welche den Punkt
:math:`p` genau darstellt, so wird es hiernach zwecklos sein, die Versuche
über den Nenner :math:`v+1` hinaus fortzusetzen, und so führt immer
eine endliche Anzahl von Constructionen zu einer Zahl :math:`\xi`, welche
als Index im Netze :math:`ABE` den Punkt :math:`p` mit hinreichender Genauigkeit
darstellt. Endlich berechnet man eine rationale Zahl :math:`x`,
welche als Index im Netze :math:`abe` den Punkt :math:`p` hinreichend genau
angiebt, aus der Gleichung

.. math::

   \xi = \frac{(abeA) - (abeE)}{(abeB) - (abeE)} \frac{(abeB) - x}{(abeA) - x}.

Es werde jetzt ein Strahlenbüschel mit eigentlichem Scheitel
angenommen, und in ihm werden drei Strahlen :math:`\alpha\beta\varepsilon` festgehalten.
Bezeichnet man mit :math:`\varrho` einen beliebigen Strahl des Büschels, so entsteht
die Frage, ob :math:`\varrho` durch einen Index im Netze :math:`\alpha\beta\varepsilon` dargestellt
werden kann. Man lege durch einen (vom Scheitel des Büschels
möglichst entfernten) eigentlichen Punkt :math:`p` des Strahles :math:`\varrho` eine Gerade,
welche :math:`\alpha, \beta, \varepsilon` in resp. :math:`a, b, e` schneidet, und bestimme
eine rationale Zahl :math:`x`, welche als Index im Netze :math:`abe` den Punkt :math:`p`
genau oder doch hinreichend genau wiedergiebt; die Zahl :math:`x`, als
Index im Netze :math:`\alpha\beta\varepsilon` aufgefasst, darf für einen hinreichend genauen
Repräsentanten des Strahles :math:`\varrho` erklärt werden. Auf diese Bestimmung
kann man immer zurückgehen, wenn in einem einförmigen
Gebilde vier Elemente :math:`a'b'e'p'` gegeben sind und gefragt wird, ob
zu :math:`p'` ein Index im Netze :math:`a'b'e'` gehört; denn man kann im Büschel :math:`\alpha\beta` den Strahl :math:`\varrho` derart construiren, dass die Figuren :math:`\alpha\beta\varepsilon\varrho` und :math:`a'b'e'p'`
projectiv werden, und darf dann die nach der obigen Vorschrift
bestimmte Zahl :math:`x`, als Index im Netze :math:`a'b'e'` aufgefasst, für einen
hinreichend genauen Repräsentanten des Elementes :math:`p'` erklären.

Da hiermit die Möglichkeit gegeben ist, in jedem einförmigen
Gebilde die Lage eines beliebigen Elementes gegen
drei feste durch eine gewöhnliche Coordinate und
folglich auch durch zwei homogene Coordinaten hinreichend
genau zu bezeichnen, so wird die entsprechende Forderung
zunächst für die Gebilde zweiter Stufe ebenfalls erfüllbar.
Sind z. B. :math:`abce` vier Punkte einer Ebene, von denen keine drei
in gerader Linie liegen, :math:`p` ein Punkt der Ebene :math:`abc` ausserhalb der
Geraden :math:`bc\, ca\, ab`, so untersucht man, wie der Strahl :math:`ap` gegen
die Strahlen :math:`ab\, ac\, ae` liegt, der Strahl :math:`bp` gegen :math:`bc\, ba\, be`, u. s. w.
Hat man zwei dieser Strahlen möglichst genau durch Indices in den
betreffenden Netzen dargestellt, so geben die drei homogenen Coordinaten,
welche nach § 22 Seite 178 den beiden Indices entsprechen,
die Lage des Punktes :math:`p` mit hinreichender Genauigkeit an. Versteht
man endlich unter :math:`\mathrm{AB}\Gamma\Delta\mathrm{E}` fünf Punkte, von denen keine
vier in einer Ebene liegen, unter :math:`p` einen Punkt ausserhalb der
Ebenen :math:`\mathrm{B}\Gamma\Delta\ \Gamma\Delta\mathrm{A}\ \Delta\mathrm{AB}\ \mathrm{AB}\Gamma` oder eine Ebene ausserhalb der
Bündel :math:`\mathrm{AB}\Gamma\Delta`, so ergeben sich aus drei Indices-Bestimmungen die
vier homogenen Coordinaten eines mit :math:`p` genau oder annähernd zusammenfallenden
Elementes, und wenn es sich darum handelt, die
Lage einer Geraden zu bezeichnen, so werden zwei an ihr gelegene
Punkte oder Ebenen benutzt.

Uebrigens kann man als gegebene Elemente in letzter Linie
stets eine Anzahl von eigentlichen Punkten ansehen, welche
möglichst genau durch eigentliche Punkte des Netzes :math:`\mathrm{AB}\Gamma\Delta\mathrm{E}` darzustellen
sind. Dabei wird man die zwischen den gegebenen Elementen
stattfindenden Beziehungen berücksichtigen; sollen z. B. vier
Punkte :math:`pqrs` in einer Ebene liegen, aber :math:`pqr` nicht in einer Geraden,
so sucht man, nachdem die Punkte :math:`pqr` und also auch die
Ebene :math:`pqr` dargestellt sind, von den drei für :math:`s` erforderlichen Indices
nur zwei direct auf, während man den dritten aus der Bedingung
für das Aneinanderliegen der Ebene :math:`pqr` und des Punktes :math:`s`
berechnet, u. s. w.

Der Einfachheit wegen wollen wir nur Punkte als gegeben
betrachten. Wenn diese nicht durchweg mit Punkten des Netzes
:math:`\mathrm{AB}\Gamma\Delta\mathrm{E}` genau zusammenfallen, wenn also die den ermittelten
Coordinaten entsprechende Figur nicht genau mit der gegebenen
übereinstimmt, so kann doch die analytische Untersuchung sich nur auf die erstere beziehen, und ihre Resultate werden an der letzteren
sich *nur annähernd* bestätigen. In jedem Falle aber gelten für
die analytische Untersuchung folgende Bestimmungen:

1. Jedes System von vier reellen, rationalen oder irrationalen,
   aber nicht gleichzeitig verschwindenden Zahlen :math:`x_1 x_2 x_3 x_4` wird
   ein in dem zu Grunde gelegten Coordinatensysteme mit den homogenen
   Coordinaten :math:`x_1 x_2 x_3 x_4` behafteter mathematischer Punkt
   genannt. Dabei sollen alle Systeme :math:`\varrho x_1\, \varrho x_2\, \varrho x_3\, \varrho x_4`, wo :math:`\varrho` eine
   beliebige, endliche und von Null verschiedene Zahl bedeutet, —
   aber nur solche — Repräsentanten eines und desselben Punktes
   sein.

2. Von den mathematischen Punkten, welche einer linearen
   Gleichung

   .. math::

      u_1 x_1 + u_2 x_2 + u_3 x_3 + u_4 x_4 = 0

   genügen, sagen wir, dass sie in einer mathematischen Ebene
   liegen, und nennen :math:`u_1 u_2 u_3 u_4` die homogenen Coordinaten dieser
   Ebene.

3. Von den mathematischen Punkten, welche gleichzeitig in
   zwei Ebenen enthalten sind, welche also zwei lineare Gleichungen
   :math:`u_1 x_1 + u_2 x_2 + u_3 x_3 + u_4 x_4 = 0`, :math:`v_1 x_1 + v_2 x_2 + v_3 x_3 + v_4 x_4 = 0`
   erfüllen, sagen wir, dass sie in einer mathematischen geraden
   Linie liegen.

Ziehen wir hieraus, ehe wir weitere Bestimmungen treffen,
einige Folgerungen. Vier mathematische Punkte :math:`(x_1 x_2 x_3 x_4)`,
:math:`(y_1 y_2 y_3 y_4)`, :math:`(z_1 z_2 z_3 z_4)`, :math:`(t_1 t_2 t_3 t_4)` liegen dann und nur dann in
einer Ebene\ [#f0201_1]_, wenn die Determinante :math:`\Sigma \pm x_1 y_2 z_3 t_4` verschwindet.
Drei Punkte :math:`(x_1 x_2 x_3 x_4)`, :math:`(y_1 y_2 y_3 y_4)`, :math:`(z_1 z_2 z_3 z_4)` liegen dann und nur
dann in einer Geraden, wenn alle Determinanten aus je drei Colonnen
des Systemes

.. math::

   \begin{matrix}
   x_1 & x_2 & x_3 & x_4 \\
   y_1 & y_2 & y_3 & y_4 \\
   z_1 & z_2 & z_3 & z_4
   \end{matrix}

verschwinden. Nimmt man in einer Ebene drei Punkte :math:`(a_1 a_2 a_3 a_4)`,
:math:`(b_1 b_2 b_3 b_4)`, :math:`(c_1 c_2 c_3 c_4)` an, welche nicht in gerader Linie liegen, so
werden alle Punkte der Ebene durch die Zahlensysteme

.. math::

   \varkappa a_1 + \lambda b_1 + \mu c_1, \qquad \varkappa a_2 + \lambda b_2 + \mu c_2, \qquad \varkappa a_3 + \lambda b_3 + \mu c_3, \\
   \varkappa a_4 + \lambda b_4 + \mu c_4

repräsentirt, wo :math:`\varkappa\lambda\mu` unabhängig von einander alle reellen Werthe durchlaufen, aber nicht zu gleicher Zeit Null werden dürfen; die
Werthe :math:`\varrho\varkappa\, \varrho\lambda\, \varrho\mu`, wo :math:`\varrho` beliebig, aber weder Null noch unendlich,
— und nur diese — stellen denselben Punkt dar, wie :math:`\varkappa\lambda\mu`. Nimmt
man in einer Geraden zwei Punkte :math:`(a_1 a_2 a_3 a_4)`, :math:`(b_1 b_2 b_3 b_4)` an, so
werden alle Punkte der Geraden durch die Zahlensysteme

.. math::

   \varkappa a_1 + \lambda b_1, \qquad \varkappa a_2 + \lambda b_2, \qquad \varkappa a_3 + \lambda b_3, \qquad \varkappa a_4 + \lambda b_4

repräsentirt, wo :math:`\varkappa\lambda` unabhängig von einander alle reellen Werthe
durchlaufen, aber nicht zu gleicher Zeit Null werden dürfen; behält
:math:`\varrho` die obige Bedeutung, so stellen die Werthe :math:`\varrho\varkappa\, \varrho\lambda` — und nur
diese — denselben Punkt dar, wie :math:`\varkappa\lambda`. — Werden die auf das Aneinanderliegen
der „Elemente“: Punkt, gerade Linie, Ebene bezüglichen
Ausdrücke und Bezeichnungsweisen in dem früher erklärten
Sinne weiter beibehalten, so erkennt man, dass in den vorstehenden
Bemerkungen die Worte „Punkt“ und „Ebene“ mit einander vertauscht
werden dürfen, und dass die Sätze 1. 2. 4. 5. 7.—15 des
achten Paragraphen gültig bleiben. Das Element :math:`(x_1 x_2 x_3 x_4)` werde
mit :math:`x` bezeichnet u. s. w. Sind dann vier Ebenen eines Büschels
gegeben, und nimmt man auf der Axe des Büschels zwei Punkte
:math:`x, y` und in jenen Ebenen, aber ausserhalb der Axe, vier Punkte
resp. :math:`p, q, r, s`, so stellt der Quotient

.. math::

   \frac{(xypr)(xyqs)}{(xyqr)(xyps)},

wo z. B. :math:`(xypr)` die Determinante :math:`\Sigma \pm x_1 y_2 p_3 r_4` bedeuten soll, eine
nur von den gegebenen Ebenen abhängige Zahl vor. In Rücksicht
hierauf schreibt man

4. in dem Büschel, dessen Axe die Punkte :math:`x` und :math:`y` enthält,
   den vier Ebenen, welche nach den Punkten :math:`p, q, r, s` (in dieser
   Reihenfolge) hingehen, ein bestimmtes Doppelverhältniss zu,
   welches durch den Ausdruck

   .. math::

      \frac{(xypr)(xyqs)}{(xyqr)(xyps)}

   definirt wird.

Ebenso wird

5. auf der Geraden, in welcher die Ebenen :math:`u` und :math:`v` sich
   durchschneiden, für die vier Punkte, durch welche die Ebenen
   :math:`\alpha, \beta, \gamma, \delta` (in dieser Reihenfolge) hindurchgehen, der nur von
   diesen vier Punkten abhängige Ausdruck

   .. math::

      \frac{(uv\alpha\gamma)(uv\beta\delta)}{(uv\beta\gamma)(uv\alpha\delta)}

   als Doppelverhältniss eingeführt.

Sind :math:`\alpha, \beta, \gamma, \delta` die Ebenen :math:`xyp, xyq, xyr, xys`, so kann
man wählen:

.. math::

   \alpha_1 = \Sigma \pm x_2 y_3 p_4, \qquad \alpha_2 = -\Sigma \pm x_1 y_3 p_4, \qquad \alpha_3 = \Sigma \pm x_1 y_2 p_4, \\
   \alpha_4 = -\Sigma \pm x_1 y_2 p_3

u. s. w. und erhält:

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

wo z. B. :math:`u_x = u_1 x_1 + u_2 x_2 + u_3 x_3 + u_4 x_4`. Da :math:`\alpha_x = \alpha_y = 0`,
:math:`\alpha_r = -(xypr)`, so wird

.. math::

   (uv\alpha\gamma) = (xypr)(u_x v_y - u_y v_x),

ebenso

.. math::

   (uv\beta\delta) = (xyqs)(u_x v_y - u_y v_x)

u. s. w. Die Differenz :math:`u_x v_y - u_y v_x` ist nicht Null, folglich haben
die Ebenen :math:`\alpha\beta\gamma\delta` dasselbe Doppelverhältniss, wie die perspective
Punktreihe auf der Geraden :math:`uv`. Man schliesst hieraus: Je zwei
perspective Punktreihen haben einerlei Doppelverhältniss, ebenso
je zwei perspective Ebenenbüschel.

6. Das feste Doppelverhältniss aller Punktreihen und Ebenenbüschel,
   welche mit vier Strahlen eines Strahlenbüschels perspectiv
   liegen, wird das Doppelverhältniss der vier Strahlen
   genannt.

Das Doppelverhältniss von vier Elementen :math:`abcd` eines einförmigen
Gebildes ist also gleich dem Doppelverhältnisse jeder projectiven
Figur. Dasselbe soll auch der Index von :math:`d` im Netze :math:`abc`
genannt werden; ist sein Werth eine ganze Zahl :math:`n`, so soll :math:`d` das
:math:`n^{\text{te}}` Element des Netzes :math:`abc` heissen.

7. Sind :math:`abcd` vier Elemente in einem einförmigen Gebilde,
   so sagt man von den Paaren :math:`ab` (oder :math:`ba`) und :math:`cd` (oder :math:`dc`),
   dass sie getrennt oder nicht getrennt liegen, je nachdem das
   Doppelverhältniss von :math:`abcd` negativ oder positiv ist.

Die Worte „Punkt“ und „Ebene“ können auch jetzt überall
mit einander vertauscht werden.

Die so eingeführten Begriffe werden wieder graphische oder
projective genannt. Aus ihnen werden alle Begriffe und Bezeichnungen,
welche wir in der projectiven Geometrie eingeführt
hatten, auch jetzt in gleicher Weise abgeleitet. Dies ist
freilich nur deshalb zulässig, weil alle graphischen Sätze — *und
zwar jetzt ohne jeden Vorbehalt* — gültig bleiben, wie zunächst in
Kürze gezeigt werden soll.

Das Doppelverhältniss von vier Punkten :math:`pqrs` einer Geraden
lässt sich nämlich auf eine einfache Form bringen, wenn man zwei weitere Punkte :math:`ab` der Geraden einführt und dann für :math:`i = 1, 2, 3, 4` setzt

.. math::

   p_i = a_i + \varkappa b_i, \qquad q_i = a_i + \lambda b_i, \qquad r_i = a_i + \mu b_i, \qquad s_i = a_i + \nu b_i,

wodurch unter vorübergehender Benutzung von zwei willkürlichen
Punkten :math:`xy` auf einer die vorige nicht schneidenden Geraden jenes
Doppelverhältniss

.. math::

   \frac{(xypr)(xyqs)}{(xyqr)(xyps)} = \frac{(\varkappa - \mu)(\lambda - \nu)}{(\lambda - \mu)(\varkappa - \nu)}

sich ergiebt. Aus dieser Form leitet man sofort den Zusammenhang
zwischen den durch Permutation der Punkte :math:`pqrs` sich ergebenden
Doppelverhältnissen ab, wie er in § 21 Seite 173 angegeben
ist, und überträgt ihn auf beliebige einförmige Gebilde.
Man beweist ferner für fünf Elemente :math:`pqrst` eines einförmigen
Gebildes, dass die Doppelverhältnisse der drei Figuren :math:`pqst, pqtr, pqrs`
als Product die Einheit liefern. Daraus folgt die Richtigkeit
der vier letzten Sätze des § 7. Von den graphischen Sätzen des
neunten Paragraphen braucht nur einer hier bewiesen zu werden,
etwa der dritte; behält man die dortigen Bezeichnungen bei, so
liefern die Doppelverhältnisse der Figuren :math:`KLii'`, :math:`LJkk'`, :math:`JKll'`
das Product Eins (vgl. die Betrachtung auf Seite 178); wenn also das
erste Doppelverhältniss negativ und das zweite positiv ist, so ist
das dritte negativ. Die graphischen Sätze der §§ 10—12 werden
aus den vorhergehenden graphischen Sätzen gefolgert. — Figuren
mit gleichem Doppelverhältniss sind projectiv. Das Doppelverhältniss
von vier harmonischen Elementen ist negativ und gleich seinem
reciproken Werthe, also :math:`= -1`. Je vier Elemente mit dem
Doppelverhältniss :math:`-1` sind harmonisch.

Unter Beibehaltung der vorigen Bezeichnungen findet man:

.. math::

   \overset{abs}{\operatorname{ind}}\, p = \frac{(xyas)(xybp)}{(xybs)(xyap)} = \frac{\nu}{\varkappa}, \qquad
   \overset{abs}{\operatorname{ind}}\, q = \frac{\nu}{\lambda}, \qquad
   \overset{abs}{\operatorname{ind}}\, r = \frac{\nu}{\mu},

.. math::

   \overset{pqr}{\operatorname{ind}}\, a = \frac{(xypr)(xyqa)}{(xyqr)(xypa)} = \frac{(\mu - \varkappa)\lambda}{(\mu - \lambda)\varkappa} = \frac{\frac{\nu}{\varkappa} - \frac{\nu}{\mu}}{\frac{\nu}{\lambda} - \frac{\nu}{\mu}};

wenn also im Netze :math:`abs` der Index von :math:`r` zwischen den Indices
von :math:`p` und :math:`q` liegt, so ist das Doppelverhältniss der Punkte :math:`pqra`
negativ, die Paare :math:`pq` und :math:`ra` liegen getrennt. — Die Punkte :math:`pqra`
liegen harmonisch unter der Bedingung

.. math::

   \frac{2}{\mu} = \frac{1}{\varkappa} + \frac{1}{\lambda}

Diese ist u. A. erfüllt, wenn :math:`p, q, r` im Netze :math:`abs` die Indices :math:`n - 1`,
:math:`n + 1`, :math:`n` besitzen, wo :math:`n` eine ganze Zahl bedeutet, d. h. auch bei der jetzigen Definition der ganzzahligen Indices wird der :math:`(n - 1)^{\text{te}}`
Punkt des Netzes vom :math:`(n + 1)^{\text{ten}}` durch den :math:`n^{\text{ten}}` und den Nullpunkt
harmonisch getrennt, die Definition fällt also mit der früheren zusammen.
Werden nun in einer Geraden die Punkte :math:`AB_1` durch
:math:`B_0 P` getrennt, ist also das Doppelverhältniss der Punkte :math:`AB_1 B_0 P`
negativ, folglich das der Punkte :math:`AB_0 B_1 P` grösser als Eins, ist
ferner :math:`n` die grösste positive ganze Zahl, welche den Index von :math:`P`
im Netze :math:`AB_0 B_1` nicht übersteigt, :math:`B_n` der :math:`n^{\text{te}}` und :math:`B_{n+1}` der :math:`(n + 1)^{\text{te}}`
Punkt des Netzes :math:`AB_0 B_1`, so fällt entweder :math:`B_n` mit :math:`P` zusammen
oder (der Index von :math:`P` fällt zwischen :math:`n` und :math:`n + 1` und) es werden
:math:`B_n B_{n+1}` durch :math:`AP` getrennt. Damit ist jenes graphische Theorem
des § 15 (Seite 120) erwiesen, welches auf dem damaligen Standpunkte
nicht aus graphischen Sätzen deducirt werden konnte, und
es schliessen sich daran ohne Weiteres alle übrigen graphischen
Sätze an, welche wir in den §§ 15—18 abgeleitet haben. — Die
Paare :math:`pq` und :math:`rs` sind für :math:`a` äquivalent unter der Bedingung

.. math::

   \frac{1}{\lambda} + \frac{1}{\mu} = \frac{1}{\varkappa} + \frac{1}{\nu}, \qquad \text{oder } \frac{1}{\varkappa} - \frac{1}{\lambda} = \frac{1}{\mu} - \frac{1}{\nu}

Um alle Sätze des § 21 auf irrationale Indices ausdehnen zu
können, bemerken wir, dass

.. math::

   \overset{apq}{\operatorname{ind}}\, r = \overset{rqp}{\operatorname{ind}}\, a = \frac{(\varkappa - \mu)\lambda}{(\varkappa - \lambda)\mu} = \frac{\frac{1}{\varkappa} - \frac{1}{\mu}}{\frac{1}{\varkappa} - \frac{1}{\lambda}},

und definiren für beliebige Lage der fünf Punkte

.. math::

   \overset{a}{\operatorname{ind}} \binom{rs}{pq} = \frac{\frac{1}{\mu} - \frac{1}{\nu}}{\frac{1}{\varkappa} - \frac{1}{\lambda}},

so dass

.. math::

   \overset{a}{\operatorname{ind}} \binom{pr}{pq} = \overset{apq}{\operatorname{ind}}\, r

und mithin, wenn für :math:`a` die Paare :math:`pq` und :math:`rt` äquivalent sind:

.. math::

   \overset{a}{\operatorname{ind}} \binom{rs}{pq} = \overset{a}{\operatorname{ind}} \binom{rs}{rt} = \overset{art}{\operatorname{ind}}\, s,

eine Erklärung, welche man für die in § 21 betrachteten Punktreihen
leicht mit der dort gegebenen in Uebereinstimmung bringt.
Die in § 21 gegebenen Sätze werden jetzt auch für nicht durchweg
rationale Indices als gültig erkannt, zunächst in der Punktreihe,
in Folge dessen aber auch im Strahlen- und Ebenenbüschel.
Dadurch kommen schliesslich auch in § 22 die Beschränkungen in
Wegfall, wonach die Coordinatenverhältnisse rationale Zahlen sein mussten und nur diejenigen Elemente durch Coordinaten darstellbar
waren, welche sich aus den das Coordinatensystem bestimmenden
Elementen durch gewisse Constructionen ergeben. Der Coordinatenbegriff
wird derart erweitert, dass aus irgend fünf Punkten, von
denen keine vier in einer Ebene liegen, ein Coordinatensystem gebildet
werden kann, wobei die Doppelverhältnisse in jedem Coordinatensysteme
in gleicher Weise aus den Coordinaten berechnet
werden und die Bedingung des Aneinanderliegens von Punkt und
Ebene immer die nämliche Gestalt besitzt.

Die Stammbegriffe der projectiven Geometrie haben durch die
vorstehenden Festsetzungen diejenige umfassendere Bedeutung erlangt,
auf welche am Ende des :math:`15^{\text{ten}}` Paragraphen hingewiesen
wurde. Um den dort besprochenen Satz aufstellen zu können, bedarf
es nur noch der Bestimmung, dass,

8. wenn :math:`abc` eigentliche Punkte auf einer Geraden sind, :math:`c`
   zwischen :math:`a` und :math:`b` gelegen, jeder durch :math:`a` und :math:`b` nicht von :math:`c` getrennte
   Punkt der Geraden :math:`ab` ein „Punkt der Strecke :math:`ab`“
   oder ein „zwischen :math:`a` und :math:`b` gelegener Punkt“ und

9. wenn :math:`d` und :math:`e` Punkte der Strecke :math:`ab` sind, jeder durch
   :math:`d` und :math:`e` von :math:`a` oder :math:`b` getrennte Punkt :math:`f` der Geraden :math:`ab` ein
   „zwischen :math:`d` und :math:`e` gelegener Punkt“ genannt wird.

Von den Punkten der Strecke :math:`ab` gelten die Sätze 6—18. und
die Definition 4 des ersten Paragraphen; zum Beweise kann man
die Indices im Netze :math:`abc` einführen, wobei die Punkte der Strecke
:math:`ab` allen positiven Werthen entsprechen und der Index von :math:`f` zwischen
die Indices von :math:`d` und :math:`e` fällt (vgl. § 21 Seite 176). Nehmen
wir nun innerhalb einer geraden Strecke :math:`AB` den uneigentlichen
Punkt :math:`E`, und setzen wir voraus, dass auf der Geraden :math:`AB` Punkte
:math:`A_1 A_2 A_3 \ldots` in unbegrenzter Anzahl definirt werden. Im Netze
:math:`ABE` seien :math:`a_1 a_2 a_3 \ldots` die Indices der Punkte :math:`A_1 A_2 A_3 \ldots`; diese
positiven Zahlen besitzen eine positive untere Grenze :math:`c`, derart dass
keine jener Zahlen unter den Werth :math:`c` sinkt, dass aber, wenn :math:`d`
irgend eine über :math:`c` gelegene Zahl bedeutet, nicht alle Zahlen
:math:`a_1 a_2 a_3 \ldots` über :math:`d` liegen. Ordnet man den Indices :math:`c` und :math:`d` die
Punkte :math:`C` und :math:`D` zu, so fällt :math:`C` entweder nach :math:`B` oder zwischen
:math:`A` und :math:`B`; kein Punkt der Reihe :math:`A_1 A_2 A_3 \ldots` liegt zwischen :math:`B`
und :math:`C`; zwischen :math:`A` und :math:`D` liegen nicht alle Punkte der Reihe.
Damit ist der in § 15 Seite 125 f. formulirte Satz bewiesen, zugleich
aber auch der allgemeinere:

Sind drei Elemente :math:`ABF` in einem einförmigen Gebilde
gegeben, und kann man in diesem Gebilde Elemente :math:`A_1 A_2 A_3 \ldots`
in unbegrenzter Anzahl definiren, welche von :math:`F` durch :math:`A` und :math:`B` getrennt werden, so existirt ein von :math:`F` durch :math:`A` und :math:`B` getrenntes
oder mit :math:`B` identisches Element :math:`C`, derart dass, wie immer das
von :math:`F` und :math:`A` durch :math:`C` getrennte Element :math:`D` in dem Gebilde
gelegen sein mag, nicht alle Elemente der Reihe :math:`A_1 A_2 A_3 \ldots`
durch :math:`A` und :math:`D` von :math:`F` getrennt werden, während kein Element
der Reihe durch :math:`B` und :math:`C` von :math:`F` getrennt wird.

Diesen Satz kann man beispielsweise bei der Aufsuchung der
Doppelelemente einer Involution im einförmigen Gebilde anwenden.
Die Involution ist durch zwei Elementenpaare bestimmt; liegen die
Paare getrennt, so sind keine Doppelelemente vorhanden (§ 16
Seite 131). Demnach seien etwa auf einer Geraden :math:`h` die Punktepaare
:math:`a\alpha, b\beta` in nicht getrennter Lage gegeben; die Paare :math:`a\beta, b\alpha`
mögen getrennt liegen. Nimmt man auf :math:`h` den Punkt :math:`c` zwischen

.. picture:: 0207.g1.png
   :class: archival-plate
   :alt: Unnumbered inline diagram showing line h with points a, b, c, f, gamma, beta, alpha

:math:`b` und :math:`\beta` für den Grenzpunkt :math:`a` und nennt :math:`\gamma` den homologen Punkt
in der durch die Paare :math:`a\alpha, b\beta` bestimmten Involution, so liegt für
:math:`a` auch :math:`\gamma` zwischen :math:`b` und :math:`\beta` (§ 16 Seite 131), folglich :math:`\gamma` entweder
zwischen :math:`b` und :math:`c` oder zwischen :math:`c` und :math:`\beta`. Fassen wir nur diejenigen
Lagen von :math:`c` in's Auge, bei denen das letztere eintritt, und
nennen wir :math:`f` den durch diese Punktmenge nach dem vorstehenden
Satze bestimmten Punkt der Geraden :math:`h` zwischen :math:`b` und :math:`\beta`, so liegt
:math:`f` zwischen :math:`c` und :math:`\gamma` (denn zwischen :math:`\beta` und :math:`\gamma` liegt kein Punkt :math:`c`);
jedem Punkte zwischen :math:`b` und :math:`f` entspricht in der Involution ein
Punkt zwischen :math:`\beta` und :math:`f`, und umgekehrt; folglich entspricht :math:`f` sich
selbst, ebenso (§ 16 Seite 131) der vierte harmonische Punkt :math:`g` zu
:math:`a\alpha f`. *Sind also in einem einförmigen Gebilde zwei nicht getrennte
Elementenpaare gegeben, so besitzt die dadurch bestimmte Involution
zwei Doppelelemente.* Die Frage nach den Doppelelementen
zweier aufeinanderliegenden einförmigen Gebilde,
welche projectiv, aber weder äquivalent noch involutorisch
sind, lässt sich auf den Fall der Involution zurückführen;
denn solche Doppelelemente müssen zugleich Doppelelemente
der durch die gegebene Projectivität nach dem letzten Satze des
§ 16 bestimmten Involution werden, und umgekehrt\ [#f0207_1]_.

Zu demselben Ergebniss bezüglich der Involution führt die
Gleichheit der Doppelverhältnisse :math:`(ab\beta x)` und :math:`(\alpha\beta b\xi)` für conjugirte
Elemente :math:`x\xi`. Setzt man zur Abkürzung die negative Grösse
:math:`(a\beta b\alpha) = -m`, so wird

.. math::

   (ab\beta x) = 1 - (a\beta bx),

.. math::

   (\alpha\beta b\xi) = \frac{(\alpha\beta ba)}{(\alpha\beta\xi a)} = \frac{1 + m}{1 - (a\beta\xi\alpha)} = \frac{1 + m}{1 + \frac{m}{(a\beta b\xi)}},

.. math::

   \bigl(1 - (a\beta bx)\bigr)\bigl(m + (a\beta b\xi)\bigr) = (1 + m)(a\beta b\xi).

Wird :math:`x` ein Doppelpunkt, werden also :math:`(a\beta bx)` und :math:`(a\beta b\xi)` einer
und derselben Zahl :math:`\varphi` gleich, so kommt: :math:`\varphi^2 + 2m\varphi = m` und

.. math::

   \varphi = -m \pm \sqrt{m(m + 1)}.

Diese beiden Werthe von :math:`\varphi` sind die Coordinaten der Doppelpunkte
:math:`f` und :math:`g` im Netze :math:`a\beta b`. Da :math:`m(m + 1) < (1 + m)^2`, so entspricht
dem oberen Zeichen ein Werth :math:`(a\beta bf)` zwischen :math:`0` und :math:`1`, dem
unteren ein Werth :math:`(a\beta bg) < -m`.

Beide Werthe sind im Allgemeinen *irrational*, und es entsteht
daher die Frage, was dieselben geometrisch zu bedeuten haben.
Dabei können wir uns auf den Fall beschränken, wo die gegebenen
Punkte :math:`a, \alpha, b, \beta` eigentliche Punkte einer Geraden sind; :math:`m` ist
dann eine positive rationale Zahl und bezeichnet, als Index im
Netze :math:`a\beta b` aufgefasst, die Lage des Punktes :math:`\alpha` oder eines von :math:`\alpha`
nicht merklich verschiedenen Punktes, der für die weitere Betrachtung
an Stelle von :math:`\alpha` tritt. Der Index von :math:`f` in jenem Netze

.. math::

   (a\beta bf) = x, \qquad \text{wo } 0 < x < 1,

ist im Allgemeinen irrational, aber auch wenn er rational ist, so
kann es vorkommen, dass er mehr Constructionen verlangt, als die
Figur auszuführen gestattet. Man bestimme nun die positive ganze

.. picture:: 0208.g1.png
   :class: archival-plate
   :alt: Unnumbered inline diagram showing points a, b, A_v, f', B_v, e_2, e_1, beta, alpha on a line

Zahl :math:`\lambda` so gross, dass der dem Index :math:`\lambda` im Netze :math:`\beta ab` entsprechende
Punkt :math:`e_1` mit :math:`\beta` eine Strecke begrenzt, welche nicht grösser ist, als
die auf Seite 188 definirte Strecke :math:`MN`. Wenn im Netze :math:`a\beta e_1`
den Indices :math:`2, 3, \ldots` die Punkte :math:`e_2, e_3, \ldots` entsprechen, so ist

.. math::

   (a\beta be_1) = \frac{1}{\lambda}, \qquad (a\beta be_2) = \frac{2}{\lambda}, \qquad (a\beta be_3) = \frac{3}{\lambda}, \ldots;

die Gebilde :math:`ae_1\beta e_2`, :math:`ae_2 e_1 e_3`, :math:`ae_3 e_2 e_4`, :math:`\ldots` sind harmonisch, und
nach § 14 Seite 117 sind die Strecken :math:`e_1 e_2, e_2 e_3, \ldots` kleiner als
die Strecke :math:`\beta e_1`, folglich auch kleiner als :math:`MN`. In der Reihe

.. math::

   0, \quad \frac{1}{w}, \quad \frac{2}{w}, \quad \ldots, \quad \frac{w - 1}{w}, \quad 1

seien :math:`a_w, a_w + \frac{1}{w}` diejenigen Zahlen, zwischen denen :math:`x` liegt, :math:`A_w`
und :math:`B_w` seien die entsprechenden Punkte, und in der Reihe :math:`2, 3,` :math:`\ldots, \lambda` sei :math:`v` die erste Zahl, für welche die Strecke :math:`A_v B_v` nicht
grösser als :math:`MN` ausfällt. Ist dann :math:`x` unter den Zahlen

.. math::

   \frac{1}{2}; \quad \frac{1}{3}, \frac{2}{3}; \quad \ldots, \quad \frac{1}{v}, \frac{2}{v}, \ldots, \frac{v - 1}{v}

nicht anzutreffen, so nenne man :math:`f'` einen eigentlichen Punkt zwischen
:math:`A_v` und :math:`B_v`; von den mit :math:`A_v` und :math:`B_v` in der Involution conjugirten
Punkten liegt einer ausserhalb der Strecke :math:`A_v B_v`, der
andere — etwa der mit :math:`A_v` conjugirte — fällt zwischen :math:`A_v` und
:math:`B_v` und ist also nicht merklich von :math:`f'` verschieden. Da hiernach
:math:`A_v f'` annähernd als ein Paar der Involution zu betrachten sind, so
ist :math:`f'` von seinem conjugirten Punkte nicht merklich verschieden
und hat wenigstens annähernd die Eigenschaften des Punktes :math:`f`.
Deshalb wird bei der Anwendung der analytischen Geometrie der
eigentliche Punkt, den wir vorhin :math:`f'` genannt haben, geradezu mit
:math:`f` bezeichnet und als der dem Index :math:`x` entsprechende Punkt, also
als Doppelpunkt der Involution angesehen. — Nach der Auseinandersetzung
auf Seite 189 lässt sich dieses Ergebniss auf beliebige
Involutionen in einförmigen Gebilden übertragen.

Um die berührte Frage allgemein aufzufassen, nehme ich an,
dass auf analytischem Wege ein Punkt :math:`f` ermittelt sei, welcher zu
einer durch eigentliche Elemente eines Netzes :math:`\mathrm{AB}\Gamma\Delta\mathrm{E}` (vgl. S. 190)
gegebenen Figur in einer vorgeschriebenen projectiven Beziehung
steht. Wir haben dann für jenen Punkt Coordinaten :math:`f_1 f_2 f_3 f_4`,
deren Verhältnisse reell sind, aber nicht rational, oder doch zur
genauen Construction nicht geeignet zu sein brauchen. Das vorausgeschickte
Beispiel mag genügen, um erkennen zu lassen, dass
immer ein eigentlicher oder durch eigentliche Strahlen darstellbarer
Punkt existirt, welcher zur gegebenen Figur genau oder annähernd
in der verlangten Beziehung steht. Dieser Punkt wird bei der
Anwendung der analytischen Geometrie geradezu mit :math:`f` bezeichnet
und als der geometrische Repräsentant des Werthsystemes
:math:`f_1 f_2 f_3 f_4` angesehen.

Die gegebene Figur kann um den jetzt mit :math:`f` bezeichneten Punkt
erweitert und die erweiterte Figur von Neuem der analytischen
Behandlung unterworfen werden. Sucht man aber den ursprünglichen
Bestimmungen gemäss Coordinaten im Netze :math:`\mathrm{AB}\Gamma\Delta\mathrm{E}` zu
ermitteln, so fallen deren Verhältnisse nicht immer rational aus und
brauchen jedenfalls mit den Verhältnissen der Zahlen :math:`f_1 f_2 f_3 f_4` —
welche wir doch soeben als Coordinaten von :math:`f` hingestellt haben —
nicht übereinzustimmen. Der hierin gelegene Widerspruch wird
nur dadurch gehoben, dass wir der Ungenauigkeit, welche den
Coordinaten anhaftet, gehörig Rechnung tragen. Jede Coordinatenbestimmung wurde auf die Aufgabe zurückgeführt, in der Verbindungslinie
zweier eigentlichen Punkte :math:`B, E` die Lage des zwischen
:math:`B` und :math:`E` gelegenen eigentlichen Punktes :math:`p` durch einen Index
im Netze :math:`ABE` darzustellen, wobei wir :math:`A` ausserhalb der Strecke
:math:`BE` annahmen. Waren :math:`\frac{r}{v}` und :math:`\frac{s}{v}` die Indices zweier eigentlichen
Punkte :math:`h'` und :math:`k'`, zwischen denen :math:`p` liegt, derart dass innerhalb
der Strecke :math:`h'k'` einzelne Punkte nicht mehr von einander unterschieden
werden können, und liess sich zu der zwischen :math:`\frac{r}{v}` und :math:`\frac{s}{v}`
gelegenen rationalen Zahl :math:`\xi` ein eigentlicher Punkt construiren, so
war derselbe von :math:`p` nicht merklich verschieden, und wir nahmen
deshalb :math:`\xi` als Coordinate von :math:`p` im Netze :math:`ABE`. Diese Bestimmung
müssen wir jetzt dahin erweitern, dass jede zwischen :math:`\frac{r}{v}` und
:math:`\frac{s}{v}` gelegene — rationale oder irrationale — Zahl :math:`\xi'` mit gleichem
Rechte als Coordinate von :math:`p` genommen werden kann; denn sucht
man :math:`\xi'` auf die vorhin erörterte Weise innerhalb der Strecke :math:`BE`
darzustellen, so gelangt man zu einem von :math:`p` nicht merklich verschiedenen
Punkte. Dadurch ordnen wir dem Punkte :math:`p` eine stetige
Folge von Zahlen zu, deren jede die Lage von :math:`p` mit hinreichender
Genauigkeit wiedergiebt; und die Coordinatenverhältnisse
überhaupt erhalten, indem jedes aus einer gewissen Zahlenfolge
willkürlich entnommen werden darf, diejenige Unbestimmtheit,
welche durch die am Schluss der Einleitung schon hervorgehobene
Ungenauigkeit der geometrischen Begriffe bedingt wird. Die Rechnung
folgert aus gegebenen Zahlenrelationen andere, welche mit
jenen unbedingt zusammenbestehen, und bringt aus gegebenen
Zahlen andere hervor, welche vorgeschriebenen Beziehungen zu den
gegebenen Zahlen vollkommen genau entsprechen; aber die Uebertragung
der Figur in Zahlen und die Rückkehr von den
Rechnungsresultaten zur Figur kann nicht mit gleicher
Genauigkeit erfolgen.

Wir haben im Vorstehenden nur graphische Constructionen in
Betracht gezogen, aber die mit dem Begriff der Congruenz zusammenhängenden
sind nicht minder mit Ungenauigkeit behaftet. Bezeichnet
man, wie in § 20 Seite 162, mit :math:`ABDEaa'` eigentliche Punkte
einer Ebene, derart dass :math:`Aaa'` in einer Geraden, :math:`A` zwischen :math:`a` und
:math:`a'`, :math:`B` und :math:`D` auf einerlei Seite der :math:`aa'`, :math:`a` und :math:`E` auf verschiedenen
Seiten der :math:`AB` liegen, :math:`aB` und :math:`AD` auf :math:`aa'` senkrecht
stehen und die Figuren :math:`ABa`, :math:`BAE` congruent sind, so fällt in
der Euklidischen Geometrie der Schenkel :math:`AE` mit dem Schenkel :math:`AD` zusammen, in der Gauss'schen fällt er zwischen die Schenkel
:math:`AD` und :math:`Aa`, in der Riemann'schen zwischen die Schenkel :math:`AD`
und :math:`Aa'`. Danach ist das Doppelverhältniss
:math:`A(BDaE)` entweder Null oder negativ oder
positiv. Der Versuch lehrt, dass die Schenkel
:math:`AD` und :math:`AE` zusammenfallen oder
doch nicht merklich auseinandergehen.
Wir sind daher berechtigt, den Werth jenes
Doppelverhältnisses, den Index des Strahles :math:`AE`
im Netze :math:`A(BDa)`, aus einer stetigen Folge von
positiven und negativen Zahlen, welche in gewisser
Nähe der Null liegen, beliebig zu entnehmen;
aber wir sind nicht genöthigt, ihn genau gleich Null zu
setzen, wie es die Euklidische Geometrie verlangt, welche freilich
für die von uns betrachteten Figuren (vgl. § 1 Seite 18) hinreichende
Genauigkeit besitzt.

.. picture:: 0211.g1.png
   :class: archival-plate
   :alt: Fig. 69
   :caption: Fig. 69.

----

Berichtigungen.
---------------

| Seite 37, Ueberschrift, lies „Strahlenbündel“ statt „Ebenenbündel“.
| „ 64, Ueberschrift, lies „Anwendung“ statt „Anwenduug“
| „ 119, Fussnote, lies „Calcul“ statt „Calcul“
| „ 185 Z. 9 v. o. lies :math:`p_1` statt :math:`p_2`
| „ „ Z. 11 v. o. lies :math:`p_2` statt :math:`p_1`.

----

.. [#f0201_1] Das Beiwort „mathematisch“ wird bei den Punkten, Geraden und Ebenen im Folgenden weggelassen, dagegen werden die eigentlichen oder durch eigentliche Elemente definirten Elemente besonders kenntlich gemacht.

.. [#f0207_1] Vgl. Zeitschrift f. Math. u. Phys., Jahrg. 27 S. 124.
