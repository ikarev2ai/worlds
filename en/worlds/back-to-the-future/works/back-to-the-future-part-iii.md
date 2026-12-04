# Back to the Future Part III

**World:** [Back to the Future (trilogy)](../README.md)

**Author:** Robert Zemeckis, Bob Gale

**Type:** Film

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

Doc's letter from 1885 allows Marty and young Doc to find the hidden DeLorean. The tombstone reports that Doc died from a shot by Buford Tannen a few days after sending the letter. Marty travels to 1885 to prevent his death. Doc rescues Clara Clayton, who in the original branch was supposed to die in the gorge, and falls in love with her.

Marty endures a duel with Buford and returns to 1985 on a DeLorean overclocked by a locomotive. The car was then destroyed by the train. Doc stays with Clara and later builds a time machine from a locomotive. Marty gives up the race with Needles, changing his understanding and avoiding the accident that shaped his unhappy future. The resignation text disappears from Jennifer's fax, and Doc says the future hasn't been written yet.

## UWI contour

```
M[back_to_the_future]
W/O[letter]@t[1885] -> W/O[letter]@t[1955]
H[doc] <> W/O[tombstone] -> ~H[doc].U
H[marty]@t[1955] -> H[marty]@t[1885]
H[marty] <> H[doc] -> MAY?(!H[doc]@t[1885][saved]) = FALSE
H[doc] <> H[clara] -> MAY?(!H[clara]@t[1885][saved]) = FALSE
H[doc] <> H[clara] -> ~H[doc].U
H[doc] <> H[clara] -> ~H[clara].U
H[marty]@t[1885] -> H[marty]@t[1985]
!W/O[delorean]
H[marty] <> H[needles] -> ~H[marty].U
~W/O[fax]
+W/O[time_train]
```

## Contribution to the overall stress test

Shows the salvation of carriers through warnings from another branch, changing the personal future through one's own choice, the disappearance of the trace of the canceled event, and the creation of a new time machine after the destruction of the former.

## Differences from other sources

Doc's tombstone is a trace of a possible branch, not an immutable future: Marty's intervention reverses the death recorded on it. This is consistent with the final thesis of the undetermined future and does not create a separate continuity.
