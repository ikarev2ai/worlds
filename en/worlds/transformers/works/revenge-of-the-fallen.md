# Transformers: Revenge of the Fallen

**World:** [Transformers (first three films)](../README.md)

**Author:** Michael Bay

**Type:** Film

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

The Allspark shard leaves unfamiliar symbols in Sam's understanding and makes him a target of the Decepticons. The Megatron returns after the body is restored, and the Fallen One searches for the Matrix to launch an ancient device that will destroy the Sun. Optimus dies defending Sam. Sam makes his way to the Matrix, restores Optimus, after which Optimus destroys the device and defeats Fallen with the help of parts transferred by Jetfire.

## UWI contour

```
M[transformers]
W/O[allspark_shard] -> ~H[sam].U
E[decepticon][1..n] -> +E[megatron][restored]
E[megatron] -> !E[optimus]
E[fallen] <> W/O[sun_harvester] -> MAY?(!W/V)
H[sam] <> W/O[matrix] -> +E[optimus][restored]
(E[optimus][original] = E[optimus][restored]) = UNKNOWN
TRANSMIT?(E[optimus][original].U,E[optimus][restored].U) = FALSE
E[optimus][restored] -> !W/O[sun_harvester] + !E[fallen]
```

## Contribution to the overall stress test

Adds the death and restoration of Optimus, traces of knowledge outside the language of people and the threat of destroying the star as the stakes of all earthly life.

## Differences from other sources

— none
