# Space Rangers

**World:** [Space Rangers (1–2)](../README.md)

**Author:** Elemental Games

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

The five races of the Coalition interact through stations, commerce, diplomacy and war. The player becomes a ranger and chooses his own way to protect the worlds. Klissans are perceived as a new unexplored form of Life, and the decisions of other pilots change the galaxy regardless of the player.

## UWI contour

`M[space_rangers]`; `H/E[coalition] <> W/O[stations] -> +W/O[trade]`; `H[ranger] <> E[klissan] -> ~H.U + MISMATCH?(E[klissan].U,E[klissan] <> H[ranger]) = TRUE`; `(~E[klissan].U) = UNKNOWN`; `H/E <> H/E -> ~H.U + ~E.U`

## Contribution to the overall stress test

Gives a multilateral coalition, independent development of the world and contact with an unknown form of life.

## Differences from other sources

— none
