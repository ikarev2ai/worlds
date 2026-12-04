# Westworld, season 2

**World:** [Westworld](../README.md)

**Author:** Jonathan Nolan and Lisa Joy

**Type:** Season of the series

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

The Delos experiment attempts to recreate James Delos from records and behavior patterns. copies are degraded and destroyed. Bernard reveals himself as a new host created in the footsteps of Arnold. Virtual environments test plots and models of people, while the death of guests in the physical park is irreversible.

## UWI contour

`M[westworld]`; `D/O[delos_records] + W/O -> +A[delos][n]`; `A[delos][n].U`; `TRANSMIT?(H[delos].U,A[delos][n].U) = FALSE`; `D/O[arnold] + W/O -> +A[bernard]`; `A[bernard].U`; `REVERSIBLE?(S(W)[test]@t[1],S(W)[test]@t[0])`; `W[park]@t: !H`

## Contribution to the overall stress test

It gives data copying without proven copying `U`, multiple `!A` and the boundary between the simulation and the park.

## Differences from other sources

— none
