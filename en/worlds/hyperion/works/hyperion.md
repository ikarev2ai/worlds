# Hyperion

**World:** [Hyperion](../README.md)

**Author:** Dan Simmons

**Type:** Book

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

Seven pilgrims travel to the Tombs of Time and tell their stories along the way. Paul Duret discovers that the cruciform parasite restores the body after death, but repeated returns destroy the memory and mind of the bikur. He dies for seven years and is resurrected on an electric tree. Rachel Weintraub, after contact with Shrike, becomes younger in spite of the normal course of time. Fedman Kassad encounters a real coin inside a combat simulation. Brown Lamia loves Johnny's sybrid — A human body controlled by a new digital persona created in the footsteps of John Keats. After the death of the body, the person continues in the Lamia implant.

The consul talks about the destruction of the ecology and culture of Maui Covenant after connecting to a network of long-range fighters. His history shows that interplanetary unification can be paid for by the destruction of local Life and the independence of the hosts.

## UWI contour

```
M[hyperion]
H[1..7] <> L[stories] -> ~H[1..7].U
W/O[cruciform] -> !H[dure] -> +H[dure][restored]
(H[dure] = H[dure][restored]) = UNKNOWN
TRANSMIT?(H[dure].U,H[dure][restored].U) = FALSE
H[rachel]@t[1] -> H[rachel]@t[0]
H[kassad] <> S(W)
H[moneta] <> S(W)
+W/O[keats,poems] -> +D/A[johnny]
D/A[johnny] <> W/O[body]
!W/O[body] -> A[johnny] ∈ D[implant]
W/O[farcasters] -> ~W/P[maui_covenant]
W/O[farcasters] -> !V
```

## Contribution to the overall stress test

Introduces the main distinctions of the world: a story as a trail without access to someone else's `U`, restoration of the body without proof of preservation of the former carrier, backwards in baseline time, The real media inside the simulation and the digital persona in the human body.

## Differences from other sources

— none. The meeting of the pilgrims with Shrike and the opening of the Tombs continued in The Fall of Hyperion.
