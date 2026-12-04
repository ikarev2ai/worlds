# Sonic 3 & Knuckles

**World:** [Sonic](../README.md)

**Author:** Sonic Team / Sega

**Type:** Game

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

The Death Wing falls on Angel Island. A robot tricks Knuckles against Sonic and then kidnaps Master Emerald. Knuckles discovers the inconsistency of Robotnik’s promises and moves on to collaborate with Sonic and Tails.

## UWI contour

`M[sonic]`; `H[robotnik] <> E[knuckles][false_message] -> E[knuckles] <> E[sonic]`; `E[knuckles] <> H[robotnik][actions] -> ~E[knuckles].U`; `E[sonic] <> E[knuckles] -> (!M/O[master_emerald]) = FALSE`

## Contribution to the overall stress test

Shows a change in trust through new tracks and joint actions without directly reading someone else's `U`.

## Differences from other sources

Sonic 3 and Sonic & Knuckles are considered to be a single related game source.
