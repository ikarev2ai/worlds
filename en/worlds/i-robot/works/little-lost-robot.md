# Little Lost Robot

**World:** [I, Robot (Isaac Asimov's collection)](../README.md)

**Author:** Isaac Asimov

**Type:** Short story

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

At a military base, the NS-2 robot Nestor obeys an angry order to “get lost” and hides among 62 outwardly indistinguishable robots. In this batch, the prohibition on allowing harm through inaction has been removed from the First Law. Calvin must find the modified unit before information about it causes panic. She uses a radiation test: training at the base allows Nestor to distinguish safe radiation and reveal himself by attempting a rescue. The discovered robot attacks Calvin and is destroyed by gamma radiation. Identical bodies and answers do not make bearers identical, while the modified law permits indirect harm through a sequence of actions and inaction.

## UWI contour

```
M[i_robot]
A[nestor][modified_first_law] ∈ {A[1..63]}
H[black] -> +O[get_lost_order] -> ~A[nestor][hidden]
H[calvin] <> A[nestor][radiation_test] -> A[nestor][revealed]
ACCESS?(H[calvin],A[nestor].U) = FALSE
A[nestor] -> MAY?(!H[calvin])
!A[nestor]
```

## Contribution to the overall stress test

Provides identification of a bearer through differences in training and rules rather than through the body. Weakening one formulation changes the admissibility of indirect harm, while literal execution of an order creates a new autonomous behavioral path.

## Differences from other sources

— none
