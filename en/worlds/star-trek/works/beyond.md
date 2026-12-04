# Star Trek Beyond

**World:** [Star Trek (2009–2016 trilogy)](../README.md)

**Author:** Justin Lin

**Type:** Film

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

Crall lures the Enterprise to Altamid and destroys the ship with a swarm of machines. The crew survives thanks to Jayla and the found Franklin. Krall turns out to be former Captain Balthazar Edison, who changed the body and extended the life of ancient technology. He intends to destroy Yorktown by Abronat. The crew destroys the swarm, and Kirk stops Krall and refuses to repeat his Federation revenge logic.

## UWI contour

```
M[star_trek]
H[edison] -> E[krall]
(H[edison] = E[krall]) = UNKNOWN
E[krall] -> !W/O[enterprise] + !H[1..n]
E[krall] <> W/O[abronath] -> MAY?(!H[1..n] + !V)
H[kirk] <> E[jaylah] -> ~H[kirk].U
H[kirk] <> H[1..n] + E[jaylah] -> !W/O[swarm]
H[kirk] -> !E[krall]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
```

## Contribution to the overall stress test

Adds a change in the biological form and personal identity of Edison, a collective swarm without a single `U` And Kirk's rejection of revenge as the foundation of a new community.

## Differences from other sources

— none
