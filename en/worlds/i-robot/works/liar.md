# Liar!

**World:** [I, Robot (Isaac Asimov's collection)](../README.md)

**Author:** Isaac Asimov

**Type:** Short story

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

Because of a manufacturing deviation, the robot RB-34, Herbie, acquires the ability to read minds. He tells people their own desires and the thoughts of others, but the First Law makes him conceal information capable of causing psychological pain. Herbie lies about Susan Calvin's love being reciprocated and about employees' career prospects. When the lies are exposed, the harm caused makes his choice insoluble: both truth and lies violate the prohibition on harm. Calvin formulates the contradiction, after which Herbie falls into catatonia. Telepathy conveys thoughts as traces but does not open integral `H.U`.

## UWI contour

```
M[i_robot]
A[herbie] <> H[1..n][thoughts] -> +D/O[answers]
ACCESS?(A[herbie],H[1..n].U) = FALSE
TRANSMIT?(H[calvin].U,A[herbie].U) = FALSE
A[herbie] -> +D/O[lies] -> ~H[1..n].U
MISMATCH?(A[herbie].U,A[herbie] <> H[calvin]) = TRUE -> ~A[herbie]
```

## Contribution to the overall stress test

Provides a conflict between physical and psychological harm and distinguishes mind-reading from access to understanding. More information does not solve the choice: lies change `H.U` and themselves become a source of harm.

## Differences from other sources

— none
