# Transformers: Dark of the Moon

**World:** [Transformers (first three films)](../README.md)

**Author:** Michael Bay

**Type:** Film

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

The ship "Ark" with Sentinel Prime and the pillars of the space bridge discovered on the moon. Optimus restores Sentinel, but he uncovers a contract with Megatron, kills Ironhide and helps the Decepticons take over Chicago. The plan is to move Cybertron to Earth and use humans to rebuild the planet. Autobots and humans destroy the bridge. Cybertron is dying. Optimus destroys the weakened Megatron and refuses to accept the power of Sentinel, then kills him.

## UWI contour

```
M[transformers]
H[1..n] <> W/O[ark] -> +E[sentinel][restored]
E[sentinel] -> !E[ironhide]
E[sentinel] + E[megatron] <> W/O[space_bridge]
W/O[space_bridge] -> W/P[cybertron]@W/P[earth]
E[decepticon][1..n] -> !H[1..n] + MAY?(!W/V)
H[sam] + E[autobot][1..n] -> !W/O[space_bridge] + !W/P[cybertron]
E[optimus] -> !E[megatron] + !E[sentinel]
REVERSIBLE?(W/P[cybertron]@t[1],W/P[cybertron]@t[0]) = FALSE
```

## Contribution to the overall stress test

Shows the conflict of preserving the native world and the rights of the carriers of the other: the salvation of Cybertron through the enslavement of people is rejected, and its final death is not rolled back by the victory of the Autobots.

## Differences from other sources

— none
