# The Rise of Endymion

**World:** [Hyperion](../README.md)

**Author:** Dan Simmons

**Type:** Book

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

Aeneas becomes a Master and gives communion, after which the carriers can perceive the Binding Void and lose the ability to wear the cruciform parasite. A change in understanding occurs through contact and biological trace, but Aenea's understanding is not copied by other people. Its ability to move freely through the Void allows it to bypass the long-range infrastructure.

Pax begins a crusade against the Austers. De Soya refuses to participate in the destruction of children and rebels. Aenea and Raul are arrested, and Aenea dies after being tortured. At the moment of her death, her message becomes accessible to many people through the Void as a trail, causing a change of understanding and rebellion against Pax and the Technokernel. The timeline of the finale connects Aenea's death with her two years of life alongside Raul in another stretch of personal sequence.

## UWI contour

```
M[hyperion]
H[aenea] <> H[1..n] -> ~H[1..n].U
H[aenea] <> H[1..n] -> !W/O[cruciform]
TRANSMIT?(H[aenea].U,H[1..n].U) = FALSE
C(H[aenea]) -> [H[aenea],H[raul]] <> W/P[1..n]
A[core] <> H[pax] -> !H[ousters][1..n]
H[desoya] <> H[ousters][children] -> ~H[desoya].U
!H[aenea] -> +O[trace] -> ~H[1..n].U
H[1..n] <> A[core] -> ~D[core]
H[aenea]@t[1] -> H[aenea]@t[0]
```

## Contribution to the overall stress test

Completes the outline of mass resurrection as an infrastructure of power. contrasts it with a change of understanding through a trace without copying `U` and distinguishes between the irreversible death of the Aenea carrier, the continuation of its impact and the personal temporal sequence of meetings with Raul.

## Differences from other sources

The cruciform parasite, in the first book a local bikur phenomenon, is disclosed here as part of the hidden infrastructure of the Technokernel. General synthesis retains both scales and does not consider the distribution of participle as the transfer of the finished `H[aenea].U`.
