# Diablo

**World:** [Diablo](../README.md)

**Author:** Blizzard North

**Type:** Game

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

Archbishop Lazarus liberates Diablo near Tristram, and Prince Albrecht becomes his vessel. The hero passes through the cathedral and labyrinths, defeats Diablo and extracts the soul stone. Trying to hold Evil, the hero places the stone in his own body, creating the conditions for the subsequent capture of the form and path of the Dark Wanderer.

## UWI contour

`M[diablo]`; `E[lazarus] -> +E[diablo] + ~H[albrecht]`; `H[hero] -> !E[diablo]`; `H[hero] <> M/O[soul_stone] -> ~H[hero]`; `TRANSMIT?(E[diablo].U,H[hero].U) = FALSE`

## Contribution to the overall stress test

Introduces the vessel, the soul stone and the difference of victory over the body, the expulsion of the demon and the preservation of the human carrier.

## Differences from other sources

Subsequent games are called the hero of the Dark Wanderer Aiden, the son of Leoric. General analysis uses this continuation without changing the original contour.
