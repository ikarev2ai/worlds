# The Fall of Hyperion

**World:** [Hyperion](../README.md)

**Author:** Dan Simmons

**Type:** Book

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

Keats' second person, Joseph Severn, sees the pilgrimage events in dreams and relays them to Maine Gladstone. It is a new medium, not a continuation or copy. `U` Johnny. The technology core simulates the Auster attack on the worlds of Hegemony. Upon learning that the Technokernel is inside a long-range network, Gladstone orders the network to be destroyed: The World Wide Web is disintegrating, and the planets are left without the usual infrastructure.

On Hyperion, Brown Lamia frees Martin Silenus from the Tree of Pain. An adult Rachel emerges from the Tombs with an infant — in her former form — and reveals that she is the Coin. Saul goes with the baby to the future. Lamia is pregnant with Aeneas, the daughter of human and digital persona Johnny. The future carrier is not a copy of the father's understanding.

## UWI contour

```
M[hyperion]
+W/O[keats,poems] -> +D/A[severn]
TRANSMIT?(A[johnny].U,A[severn].U) = FALSE
A[core] <> D[farcasters] -> ~W/P[1..n]
A[core] <> D[farcasters] -> !H[1..n]
H[gladstone] -> !D[farcasters] -> ~W/P[1..n]
H[moneta] = H[rachel]
H[rachel]@t[1] -> H[rachel]@t[0]
[H[sol],H[rachel][infant]] -> W@t[1]
H[lamia] + A[johnny] -> +H[aenea]
TRANSMIT?(A[johnny].U,H[aenea].U) = FALSE
```

## Contribution to the overall stress test

Adds two independently created personas on one literary footprint, The destruction of digital infrastructure as a change in the conditions of many worlds. The identity of Rachel and Coins through the opposite directions of time and the birth of Aeneas with his own `U`.

## Differences from other sources

The first book leaves the pilgrimage open. Here Coin is directly identified with adult Rachel, and the attack on the World Wide Web is revealed as a Technokernel operation. General synthesis uses these refinements as a continuation of the same continuity.
