# Halo Infinite

**World:** [Halo](../README.md)

**Author:** 343 Industries

**Type:** Game

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

After the defeat of Infinity, Chief meets a surviving pilot and a new AI weapon created to capture Cortana. On Zeta Halo, they battle the Exiled Esharum, find Cortana's recordings, and face the Harbinger. Weapons gradually learn their origin, but form independent decisions. Cortana leaves the last message and no longer continues the previous outline of the Created.

## UWI contour

`M[halo]`; `H -> +A[weapon][prototype,A[cortana]]`; `A[weapon].U`; `TRANSMIT?(A[cortana].U,A[weapon].U) = FALSE`; `H[chief] <> A[weapon] -> ~H.U + ~A.U`; `E[banished] <> H[unsc] -> !H/E + ~W/P[zeta]`; `A[cortana] -> +D/O[final_message] -> ~A[weapon].U + ~H[chief].U`

## Contribution to the overall stress test

Distinguishes a new synthetic carrier and its prototype: familiar data and voice do not cancel the independence of the weapon and the irreversibility of the loss of Cortana.

## Differences from other sources

Events continue the line of Created from the Guardians, but part of the confrontation is relayed through records and aftermath. General analysis doesn't count the Gun as Cortana recovered.
