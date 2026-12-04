# Dragon Age: Origins

**World:** [Dragon Age](../README.md)

**Author:** BioWare

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

The Guardian becomes one of the few survivors of Ostagar and gathers allies under the ancient treaties of the Grey Guardians. Logaine and political factions prevent unification. The Fifth Mor is led by the Archidemon, and defeating him requires a decision about the life of the bearer performing the final blow. War ends at the cost of irreversible casualties and changes in alliances.

## UWI contour

`M[dragon_age]`; `E[archdemon] -> V/E[darkspawn_blight] -> !V`; `H[warden] <> H/E[allies][N → N]`; `H[loghain] <> H[warden] -> MISMATCH?(H[loghain].U,H[loghain] <> H[warden]) = TRUE`; `(~H[loghain].U) = UNKNOWN`; `H[warden] -> !E[archdemon] + MAY?(!H[warden])`

## Contribution to the overall stress test

Introduces More, the swarm's controlling carrier and the cost of destroying the center without reversible recovery of the dead.

## Differences from other sources

The choice of the bearer of the last blow and political decisions remain options. General analysis does not capture one ending.
