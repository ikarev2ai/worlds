# Avatar

**World:** [Avatar (all released films)](../README.md)

**Author:** James Cameron

**Type:** Film

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

Jake Sully receives the Na'vi body as an avatar, learns from Neytiri and changes his understanding of Pandora. The RDA destroys the Tree of the House for access to resources. In the transition to a permanent life in the Na'vi body, Jake's mind is transferred, and his understanding continues to change through a new bodily circuit and interactions, rather than being copied as a ready-made `U`.

## UWI contour

```
M[avatar]
H[jake] ∈ W; X ∈ {H,A,E}; X ≠ H[jake]
H[jake] <> D/O[avatar] <> W/O[body_navi] -> ~H[jake].U
H[rda] -> !W/P[pandora]/V
H[jake]@t[0] -> ~H[jake]@t[1] -> ~H[jake].U@t[1]
TRANSMIT?(H[jake].U,X.U) = FALSE
(H[jake]@t[0] = H[jake]@t[1]) = UNKNOWN
```

## Contribution to the overall stress test

Gives body-avatar, changing understanding through learning and differentiating carrier transfer and copying `U`.

## Differences from other sources

— none
