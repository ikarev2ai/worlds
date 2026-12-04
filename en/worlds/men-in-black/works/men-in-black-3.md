# Men in Black 3

**World:** [Men in Black (trilogy)](../README.md)

**Author:** Barry Sonnenfeld

**Type:** Film

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

Boris escapes prison and kills K in 1969, creating 2012 without ArkNet. J retains the memory of the past history and follows it. In the past, J has collaborated with young K and Griffin, who can perceive possible outcomes. They install ArkNet on Apollo 11 and stop Boris. Father J dies defending K, and K neutralizes little J and later becomes his mentor.

## UWI contour

```
M[men_in_black]
E[boris]@t[2012] -> E[boris]@t[1969]
H[j]@t[2012] -> H[j]@t[1969]
E[boris] -> !H[k]@t[1969]
W@t[2012][without_k] -> W@t[2012][protected]
E[griffin] <> W@t[future][1..n] -> ~H[j].U
H[k][young] <> W/O[arcnet] -> W/P[earth][protected]
E[boris] -> !H[james_sr]
H[k][young] -> !E[boris][past]
REVERSIBLE?(W@t[2012][protected],W@t[2012][without_k]) = FALSE
```

## Contribution to the overall stress test

Adds a branch of history, the preservation of the traveler's memory, Griffin's foresight and the irreversible death of Father J as the foundation of J and K's future partnership.

## Differences from other sources

— none
