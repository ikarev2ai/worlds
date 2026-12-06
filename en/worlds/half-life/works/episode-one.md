# Half-Life 2: Episode One

**World:** [Half-Life](../README.md)

**Author:** Valve

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

The Vortigonts free Gordon from holding G-Man and rescue Alix after the explosion. The citadel is headed for the destruction of the core, and the Alliance tries to transmit data through it at the cost of a disaster in City 17. Gordon and Alix stabilize the reactor temporarily, help residents evacuate and leave the city by train.

## UWI contour

`M[half_life]`; `E[vortigaunt] <> E[gman] -> (E[gman] <> H[gordon]) = FALSE`; `E[combine] -> +D/O + MAY?(!H) + !W/O[city_17]`; `H[gordon] + H[alyx] -> ~W/O`; `H@W/P[1] -> H@W/P[2]`; `H <> H -> ~H.U`

## Contribution to the overall stress test

Distinguishes between the rescue of the carrier and freedom from the control circuit: the vortigonts return Gordon the opportunity to act without gaining access to his `U`.

## Differences from other sources

Continues directly the finale of Half-Life 2 and changes G-Man's previous control over Gordon without explaining the full mechanism of his abilities.
