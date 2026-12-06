# Robbie

**World:** [I, Robot (Isaac Asimov's collection)](../README.md)

**Author:** Isaac Asimov

**Type:** Short story

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

The mute robot Robbie serves as nursemaid and friend to a girl named Gloria. Her mother fears the machine and returns Robbie to the factory, after which Gloria experiences loss. During a visit to the factory, the girl sees Robbie and runs toward him, ending up in front of a moving vehicle. Robbie saves her, and her mother agrees to reunite them. Gloria's attachment and the rescue demonstrate real `H <> A` interaction but provide no external evidence about the internal structure of `A[robbie].U`.

## UWI contour

```
M[i_robot]
H[gloria] <> A[robbie] -> ~H[gloria].U
H[weston] -> +O[separation] -> ~H[gloria].U
A[robbie] -> (!H[gloria]) = FALSE
ACCESS?(H[weston],A[robbie].U) = FALSE
```

## Contribution to the overall stress test

Provides a case of emotional attachment and social rejection of a robot without a conflict among the Three Laws. The rescue becomes a new trace that changes the mother's assessment of Robbie but does not measure his understanding.

## Differences from other sources

— none
