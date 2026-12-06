# Evidence

**World:** [I, Robot (Isaac Asimov's collection)](../README.md)

**Author:** Isaac Asimov

**Type:** Short story

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

Politician Stephen Byerley runs for mayor, and his opponent claims that he is a humanoid robot. The absence of witnesses to his sleeping or eating, a bitten apple, and his refusal to undergo an X-ray do not settle the question. Compliance with the Three Laws likewise does not prove machine nature: a moral human could follow them. At a public appearance, Byerley strikes a man, after which Calvin declares him human. However, she allows that the man struck could also have been a robot and that Byerley's creator could have used such a scene as proof for the public. Even an action observed by many people does not remove uncertainty about the bearer's nature.

## UWI contour

```
M[i_robot]
E[byerley] ∈ {H,A}
(E[byerley] = H[byerley]) = UNKNOWN
E[byerley] -> ~E[heckler]
H[calvin] -> +O[human_verdict]
ACCESS?(H[calvin],E[byerley].U) = FALSE
```

## Contribution to the overall stress test

Provides a limiting case of externally identifying `H` or `A`: an action causing visible harm does not prove human nature without establishing the other party's nature. Rights and the ability to govern do not follow from the result of such a public test.

## Differences from other sources

— none
