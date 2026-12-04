# Men in Black

**World:** [Men in Black (trilogy)](../README.md)

**Author:** Barry Sonnenfeld

**Type:** Film

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

James Edwards is selected and becomes Agent J under K. The alien Beetle kills Edgar and uses his skin, then kills the Arquillian prince and searches for a galaxy hidden on the cat's collar. J and K rescue the artifact and destroy the Beetle. After completing the mission, K chooses to return to his former life, and J neutralizes his memory of the service.

## UWI contour

```
M[men_in_black]
H[j] <> H[k] -> ~H[j].U
E[bug] -> !H[edgar] + !E[rosenberg]
E[bug] -> MAY?(!W/V)
H[j] + H[k] -> !E[bug]
W/O[galaxy] <> E[arquillian][1..n]
W/O[neuralyzer] -> ~H[k][memory]
ACCESS?(H[j],H[k].U) = FALSE
REVERSIBLE?(W/H[j].U@t[1],W/H[j].U@t[0]) = FALSE
```

## Contribution to the overall stress test

Introduces the hidden coexistence of `H` and `E`, the galaxy as a bet of a local artifact and the neutralizer as a change in memory without destroying the carrier.

## Differences from other sources

— none
