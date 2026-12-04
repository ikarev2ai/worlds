# Back to the Future Part II

**World:** [Back to the Future (trilogy)](../README.md)

**Author:** Robert Zemeckis, Bob Gale

**Type:** Film

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

Doc takes Marty and Jennifer to 2015 to prevent the arrest of Marty Jr. and the destruction of the family. Marty buys a sports almanac, and an elderly Biff steals it, steals DeLorean, and transfers the almanac to his own young version in 1955. Returning travelers discover an alternate 1985: Biff controls Hill Valley, George is killed, Lorraine is forced to be Biff's wife, and a version of Doc from this branch is placed in the hospital.

Marty and Doc return to the year 1955. Marty's second visit runs parallel to the events of the first film: he must not disrupt the actions of the previous version of himself. After the destruction of the almanac, traces of alternative history disappear from newspapers and photographs. Lightning sends Doc to 1885, and a letter from the past is immediately delivered to Marty in 1955. In one section of base time, Marty and Doc's personal fortunes are different.

## UWI contour

```
M[back_to_the_future]
[H[marty],H[doc],H[jennifer]]@t[1985] -> [H[marty],H[doc],H[jennifer]]@t[2015]
H[marty] <> H[griff] -> ~W@t[2015]
H[biff][old]@t[2015] -> H[biff][old]@t[1955]
W/O[almanac]@t[2015] -> W/O[almanac]@t[1955]
H[biff][old] <> H[biff][young] -> ~H[biff][young].U
W/O[almanac]@t[1955] -> W@t[1985][alternate]
!H[george]@t[1973][alternate]
H[marty] -> !W/O[almanac]
W@t[1985][alternate] -> W@t[1985][restored]
H[doc]@t[1955] -> H[doc]@t[1885]
W/O[letter]@t[1885] -> W/O[letter]@t[1955]
H[marty]@t[1955][visit_1]
H[marty]@t[1955][visit_2]
```

## Contribution to the overall stress test

Adds a trace from the future to the past, branching the whole world from one object, The irreversible death of George within an alternate story and revisiting the same bar while preserving different personal sequences of travelers.

## Differences from other sources

The speed of change is not uniform between the scenes: the elderly Biff manages to return DeLorean to 2015, while Marty and Doc later get into the already changed 1985. General analysis captures the observed branches and traces, but does not derive from them a single rule of delaying the change of time.
