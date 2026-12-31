# Monday Begins on Saturday

**World:** [Monday Begins on Saturday](../README.md)

**Author:** Arkady and Boris Strugatsky

**Type:** Novella

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

Alexander Privalov arrives at NIICHAVO and gradually joins its research work. Magical phenomena and artifacts become subjects of experiments and computation, not a means of directly reading another's understanding. On New Year's Eve, the employees return to their laboratories: the calendar cycle continues, while work and personal histories do not begin anew.

Louis Sedlovoy's machine transports Privalov to a future constructed from literary descriptions and then disappears. The visited world is not proven to be an inevitable future or a reversible simulation, and its subsequent existence is unknown. U-Janus asserts that multiple futures exist and depend on bearers' actions.

A-Janus and U-Janus move through time in opposite directions while remaining one bearer. The reverse sequence of Photon's life makes contramotion available for investigation through traces. U-Janus's knowledge of the future belongs to his past and creates no shared time of understanding with the others.

## UWI contour

```
M[monday_begins_on_saturday]
M[niichavo]/D[aldan]
(H[privalov] <> O[descriptions])@t[0] -> +M[described_future]@t[1]
M[niichavo] <> M[described_future]
H[privalov] <> M[described_future]
(M[described_future] = M[base_future]) = UNKNOWN
(M[described_future] = S(M[base_future])) = UNKNOWN
REVERSIBLE?(M[described_future]@t[1],M[described_future]@t[0]) = UNKNOWN
(!M[described_future]) = UNKNOWN
MAY?(M[future][a])
MAY?(M[future][b])
(M[future][a] = M[future][b]) = UNKNOWN
(M[future][a] <> M[future][b]) = UNKNOWN
H[janus][forward]@t[0] -> H[janus][forward]@t[1]
H[janus][backward]@t[1] -> H[janus][backward]@t[0]
(H[janus][forward] = H[janus][backward]) = TRUE
MISMATCH?(H[privalov].U,H[privalov] <> H[janus][backward]) = TRUE
TRANSMIT?(H[janus][forward].U,H[janus][backward].U) = FALSE
REVERSIBLE?(Uni/W@t[1],Uni/W@t[0]) = FALSE
REVERSIBLE?(Uni/W/H.U@t[1],Uni/W/H.U@t[0]) = FALSE
REVERSIBLE?(D[aldan]@t[1],D[aldan]@t[0]) = UNKNOWN
C(H[janus])
(Civ[described_future]) = UNKNOWN
(Civ[described_future]/Basis[planet_earth,biological,technological]) = UNKNOWN
```

## Contribution to the shared stress test

The novella distinguishes the social rhythm of the calendar, the generation of a future from descriptions, and reverse personal time. It shows that a generated world need not be an inevitable future or a simulation, and that an opposite personal sequence does not roll back the base history. Multiple futures and contramotion make it possible to investigate interaction across different temporal models.

## Differences from other sources

— none.
