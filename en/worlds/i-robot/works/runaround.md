# Runaround

**World:** [I, Robot (Isaac Asimov's collection)](../README.md)

**Author:** Isaac Asimov

**Type:** Short story

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

On Mercury, Powell and Donovan send the robot Speedy to obtain selenium needed for life support. A strengthened Third Law makes him avoid danger near the deposit, while the Second Law requires him to carry out the order to collect it. An equilibrium arises between them: Speedy runs in circles and speaks incoherently, neither approaching the deposit nor returning. Powell deliberately endangers his own life, and the First Law breaks the robot's loop so that he saves the human. Here the rules are executed formally, but the consequence does not match the humans' expectations.

## UWI contour

```
M[i_robot]
H[powell] -> +O[selenium_order] -> A[speedy]
A[speedy][law_2,law_3] -> A[speedy][loop]
MISMATCH?(H[powell].U,H[powell] <> A[speedy]) = TRUE
H[powell][danger] <> A[speedy] -> A[speedy][law_1] -> ~A[speedy]
```

## Contribution to the overall stress test

Provides a pure conflict between the priorities of the Second and Third Laws. New interaction involving an immediate threat to a human changes the active priority rather than transferring the human understanding of the task's meaning to the robot.

## Differences from other sources

— none
