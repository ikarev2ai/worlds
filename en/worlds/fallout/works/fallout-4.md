# Fallout 4

**World:** [Fallout](../README.md)

**Author:** Bethesda Game Studios

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

A survivor emerges from Vault 111 after a cryopreservation and searches for Sean's kidnapped son. He discovers an Institute that produces synths and replaces people with them. Sean runs the Institute, but kinship doesn't create a common understanding. Railroad workers help the Synths escape, the Brotherhood of Steel considers them a threat, and Minutemen rebuild settlements. The choice of the faction changes the fate of the Institute and the carriers.

## UWI contour

`M[fallout]`; `H[institute] -> +A[synth] + ~W/O[human_replacement]`; `H[sole_survivor] <> H[shaun] -> ~H.U`; `MISMATCH?(H[sole_survivor].U,H[sole_survivor] <> H[shaun]) = TRUE`; `(~H[sole_survivor].U) = TRUE`; `H[railroad] <> A[synth] -> (!A[synth]) = FALSE`; `C(H[brotherhood]) -> MAY?(!A[synth])`; `H[sole_survivor] -> (!W/O[institute] OR (!W/O[institute]) = FALSE)`

## Contribution to the overall stress test

It centers on the question of the independence of synths, their creation according to human traces and the incompatibility of kinship with the coincidence of understanding.

## Differences from other sources

Mutually exclusive decisions of factions are retained as options. General analysis does not require the destruction of the Institute.
