# Half-Life: Alyx

**World:** [Half-Life](../README.md)

**Author:** Valve

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

Five years before Gordon's return, Alix and Eli are involved in the resistance. After capturing his father, Alix walks through the quarantine zone and opens the vault, waiting to find the Alliance's weapons. Inside is a held G-Man. He shows Alix Eli's future death and suggests changing it. Alix saves his father, after which G-Man declares her a carrier necessary for further work, and removes her from the previous circuit.

## UWI contour

`M[half_life]`; `H[alyx] <> E[combine] -> (!H[eli]) = FALSE`; `H[alyx] <> E[combine] -> (!E[gman]) = FALSE`; `E[gman] -> +S(W)[future,!H[eli]] -> ~H[alyx].U`; `C(E[gman]) -> ~W@t[H[eli]]`; `E[gman] -> ~H[alyx]`

## Contribution to the overall stress test

Separates the display of a possible event and the actual change in base time. It gives an example of saving a carrier, which is accompanied by a forced change in the conditions of another carrier.

## Differences from other sources

The finale changes Eli's death from Episode Two. The general analysis attributes this to Question 3 about loops and branching and does not consider Episode Two to be just a failed simulation.
