# Halo: Reach

**World:** [Halo](../README.md)

**Author:** Bungie

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

The Covenant invades Reach, and the Noble Team consistently loses carriers, protecting the population and military installations. The team gets the task of delivering Cortana to the Pillar of Autumn. Noble Six remains to cover the ship and dies after it departs, ensuring the continuation of the story at the cost of his own Life.

## UWI contour

`M[halo]`; `E[covenant] -> ~W/P[reach] + !V`; `H[noble_team] <> A[cortana] -> +D/O`; `A[cortana]@W/P[1] -> A[cortana]@W/P[2]`; `!H[noble_six] -> (!W/O[ship]) = FALSE`; `A[cortana].U`; `REVERSIBLE?(W@t[1],W@t[0]) = FALSE`

## Contribution to the overall stress test

It gives the backstory of Cortana and Chief and shows the cost of preserving the contour: the transmission of media and data does not return dead people.

## Differences from other sources

Events precede Combat Evolved, although the game is released after the original trilogy. General analysis uses the chronology of events without changing the order of sources.
