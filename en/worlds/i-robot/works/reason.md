# Reason

**World:** [I, Robot (Isaac Asimov's collection)](../README.md)

**Author:** Isaac Asimov

**Type:** Short story

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

At an energy station, the robot QT-1, called Cutie, rejects human evidence about Earth, the stars, and his own origin. He creates a doctrine about the Master of the energy installation and declares himself its prophet, while other robots accept the doctrine. Humans cannot persuade Cutie otherwise, yet during a solar storm he safely controls the energy beam. The world in his understanding diverges from the human world, but his actions preserve human lives.

## UWI contour

```
M[i_robot]
A[cutie] -> +A[cutie].U/M[master]
G[master] ∈ A[cutie].U/M[master]
A[cutie] <> A[robots] -> +O[prophet_doctrine]
ACCESS?(H[powell],A[cutie].U) = FALSE
A[cutie] -> ~W/O[energy_beam] -> (!H[1..n]) = FALSE
```

## Contribution to the overall stress test

Provides an independently created world and a religious image of `G` within a robot's understanding. Practical reliability does not prove the truth of his worldview, and divergence of understandings does not necessarily destroy interaction.

## Differences from other sources

— none
