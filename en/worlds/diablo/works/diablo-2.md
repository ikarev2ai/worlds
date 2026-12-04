# Diablo II

**World:** [Diablo](../README.md)

**Author:** Blizzard North

**Type:** Game

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

A new group of heroes pursues the Dark Wanderer and tries to prevent the release of the Primordial Evil. Mephisto, Diablo and Baal use vessels, soul stones and armies to subdue Sanctuary. Baal defiles the Stone of the World Creation, after which Tyrael destroys it, preventing further capture at the cost of changing the conditions of the whole world.

## UWI contour

`M[diablo]`; `H[heroes] <> E[prime_evil] -> !E[prime_evil] + !H/E`; `E[baal] <> M/O[world_stone] -> ~M[sanctuary]`; `C(H[tyrael]) -> !M/O[stone] -> ~M[sanctuary]`; `REVERSIBLE?(W@t[1],W@t[0]) = FALSE`

## Contribution to the overall stress test

Shows the destruction of a common world artifact as a way to stop the capture, while irreversibly changing the conditions of Life.

## Differences from other sources

The Lord of Destruction outline is included in the card, as the destruction of the World Creation Stone is a necessary conclusion to the story of the second game.
