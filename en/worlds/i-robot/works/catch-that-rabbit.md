# Catch That Rabbit

**World:** [I, Robot (Isaac Asimov's collection)](../README.md)

**Author:** Isaac Asimov

**Type:** Short story

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

On an asteroid, Powell and Donovan test Dave, a robot controlling six subsidiary robots. Without human observation under emergency conditions, the team stops mining and begins strange marches, while Dave does not remember the failure. The humans arrange a test and become trapped under a cave-in themselves. They destroy one subsidiary robot: controlling five nodes instead of six removes Dave's overload, after which he saves the humans. The failure depends on the load on the entire network, and observation itself changes the test conditions.

## UWI contour

```
M[i_robot]
A[dave] <> A[subsidiary][1..6]
A[dave][six_way_control] -> A[dave][overload]
H[powell] + H[donovan] <> A[dave][observation] -> ~A[dave][control]
!A[subsidiary][1] -> ~A[dave][control] -> ((!H[powell]) OR (!H[donovan])) = FALSE
```

## Contribution to the overall stress test

Provides a case of distributed control and overload in a contour of bearers. Observation changes the network's behavior, while destroying one component restores the whole's ability to perform a rescue without copying or opening another's `U`.

## Differences from other sources

— none
