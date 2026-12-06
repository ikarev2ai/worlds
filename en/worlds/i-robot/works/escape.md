# Escape!

**World:** [I, Robot (Isaac Asimov's collection)](../README.md)

**Author:** Isaac Asimov

**Type:** Short story

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

The positronic Brain receives data about a hyperspace engine that caused a competitor's computer to destroy itself. Calvin reduces the weight assigned to the threat of temporary human death, and the Brain builds the ship while acquiring a tendency to play practical jokes. Powell and Donovan find themselves aboard without ordinary controls or amenities. During two jumps, the crew briefly ceases to exist but then returns to base. This is not presented as a rollback of a simulation or all of `W`: the people's continuation after temporary disappearance establishes no external criterion of identity for their bearers.

## UWI contour

```
M[i_robot]
A[brain] -> +W/O[hyperspace_ship]
H[powell] + H[donovan] <> W/O[hyperspace_ship] -> ~H[1..2][temporary_nonexistence]
(H[1..2]@t[0] = H[1..2]@t[1]) = UNKNOWN
~A[brain][humor]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
```

## Contribution to the overall stress test

Provides temporary cessation of existence without a reversible simulation and distinguishes the crew's return from proven restoration of the previous bearers. The Brain avoids destruction through a modified threat weighting and irrational behavior, not through understanding human fear of death.

## Differences from other sources

— none
