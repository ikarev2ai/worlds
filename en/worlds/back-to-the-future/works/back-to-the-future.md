# Back to the Future

**World:** [Back to the Future (trilogy)](../README.md)

**Author:** Robert Zemeckis, Bob Gale

**Type:** Film

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

In 1985, Marty McFly accidentally flies away in a DeLorean time machine created by Doc Brown in 1955. He prevents his parents from meeting for the first time: Lorraine gets carried away by Marty, and George remains under Biff's control. The change in the future manifests itself through the fading photos of family members and the gradual disappearance of Marty himself. To preserve his own birth, he helps George confront Biff and restores the contour of George and Lorraine's relationship.

The 1955 Doc uses a lightning flyer to bring Marty home. Marty's letter warning of Doc's death leaves a trace of the future: The 1985 doc recovers a torn letter and puts on a body armor. Marty returns to 1985, where his parents and brothers have other biographies, and George has become a confident writer.

## UWI contour

```
M[back_to_the_future]
H[marty]@t[1985] -> H[marty]@t[1955]
H[marty] <> H[george] -> ~H[george].U
H[marty] <> H[lorraine] -> ~H[lorraine].U
~W/O[family_photo]
W@t[1985][original] -> W@t[1985][changed]
H[doc] <> W/O[letter] -> ~H[doc].U
H[marty] <> H[doc] -> MAY?(!H[doc]@t[1985][saved]) = FALSE
H[marty]@t[1955] -> H[marty]@t[1985][changed]
```

## Contribution to the overall stress test

Introduces the change of the future through personal interactions, traces renewed with history, threats to the existence of the traveler and the preservation of his memory. `U` A family with a different biography.

## Differences from other sources

— none. The improved 1985 of the first film becomes the starting point for travel in 2015 in the second part.
