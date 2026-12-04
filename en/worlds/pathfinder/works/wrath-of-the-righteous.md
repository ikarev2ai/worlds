# Pathfinder: Wrath of the Righteous

**World:** [Pathfinder (Owlcat)](../README.md)

**Author:** Owlcat Games

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

A Crusade commander gains mythical power and fights the demons of World Anthrax. Choosing a mythical path changes its form and possibilities. Arelelu Vorles, Descari, gods and companions offer different explanations of the strength and method of closing the Ulcer. Final decisions determine the fate of entire nations.

## UWI contour

`M[pathfinder]`; `H[commander] <> M/O[mythic,power] -> C(H[commander]) + ~H`; `G[1..n] <> H[commander][visions,messengers]`; `H[commander] <> H[companion] + E[demon] -> ~H[commander].U + ~H[companion].U + ~E[demon].U + ~M`

## Contribution to the overall stress test

Adds media change through mythical source and large-scale selection without direct access to the will of the gods.

## Differences from other sources

Mythical paths and endings are alternative branches of the game circuit.
