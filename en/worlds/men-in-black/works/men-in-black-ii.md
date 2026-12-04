# Men in Black II

**World:** [Men in Black (trilogy)](../README.md)

**Author:** Barry Sonnenfeld

**Type:** Film

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

K lives a normal life with no memory of organization. Serleena searches for the Light of Zarta and threatens Earth, so J restores his partner's memory with a deneuralizer. Laura turns out to be the Light of Zarta, and her relationship with J conflicts with the need to leave the planet. J and K destroy Serleena, and Laura leaves, ending the threat.

## UWI contour

```
M[men_in_black]
H[j] <> W/O[deneuralyzer] -> ~H[k][memory_restored]
TRANSMIT?(H[j].U,H[k].U) = FALSE
E[serleena] -> !E[1..n] + MAY?(!W/V)
H[j] <> E[laura] -> ~H[j].U
H[j] <> E[laura] -> ~E[laura].U
H[j] + H[k] -> !E[serleena]
E[laura]@W/P[earth] -> E[laura]@M[zartha]
REVERSIBLE?(W/H[j].U@t[1],W/H[j].U@t[0]) = FALSE
```

## Contribution to the overall stress test

Adds memory recovery without copying `U`, the personal cost of planetary protection and the refusal to hold the carrier for your own desire.

## Differences from other sources

— none
