# Pathfinder: Kingmaker

**World:** [Pathfinder (Owlcat)](../README.md)

**Author:** Owlcat Games

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

The hero is given the right to establish a barony in the Stolen Lands and governs it through laws, appointments and diplomacy. Nirissa destroys kingdoms for the purpose of the Lantern King. The curse binds the ruler, satellites and possessions. The decisions of the player determine the fate of Nirissa and the state.

## UWI contour

`M[pathfinder]`; `H/E[ruler] <> H/E[companion] -> +M/O[laws] + ~M`; `G[lantern_king] <> E[nyrissa][curse] -> !V`; `C(H[ruler]) -> ((!M) = FALSE OR ~M)`

## Contribution to the overall stress test

Gives a state trail as a means `~H[ruler].U + ~E[ruler].U`, a divine curse and the consequences of management for many carriers.

## Differences from other sources

Possible outcomes are alternative branches, not simultaneous events of a single history.
