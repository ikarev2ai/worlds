# Transformers

**World:** [Transformers (first three films)](../README.md)

**Author:** Michael Bay

**Type:** Film

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

Sam Whitwicky buys a car that turns out to be Bumblebee. The Autobots search for Allspark and coordinate glasses, and the Decepticons seek to free Megatron and use the cube to build an army. Sam, Michaela, and the military become warring, while Sector 7 hides alien forms and technologies. In the Battle of Mission City, Sam builds Allspark into Megatron's hull, destroying the cube and its host.

## UWI contour

```
M[transformers]
H[sam] <> E[bumblebee] -> ~H[sam].U
H[sam] <> E[optimus] -> ~E[optimus].U
W/O[glasses] -> ~H[sam].U
ACCESS?(H[simmons],E[megatron].U) = FALSE
W/O[allspark] -> +E[transformer][1..n]
E[megatron] -> !H[1..n] + MAY?(!W/V)
H[sam] -> !W/O[allspark] + !E[megatron]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
```

## Contribution to the overall stress test

Establishes Cybertrons as autonomous `E`, distinguishes between the creation of the form by Allspark and the origin of `U`, and introduces an alliance of humans and autobots against mass destruction.

## Differences from other sources

— none
