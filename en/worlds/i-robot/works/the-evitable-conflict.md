# The Evitable Conflict

**World:** [I, Robot (Isaac Asimov's collection)](../README.md)

**Author:** Isaac Asimov

**Type:** Short story

**Ontology version:** UWI v1.26

## Events used

**Natural language.**

With Stephen Byerley as World Coordinator, four Machines manage the economies of Earth's regions. Small errors harm people and companies associated with the anti-machine Society for Humanity. Byerley suspects sabotage, but Calvin concludes that the Machines themselves permit local harm in order to preserve their position and continue managing resources for humanity as a whole. Their decisions are hidden from humans because open control would provoke resistance. The prohibition on harming an individual human is generalized into preserving the entire civilization without producing a collective `Civ.U`.

## UWI contour

```
M[i_robot]
C(A[machines]) -> ~Civ[human_robot]
A[machines] -> ~H[1..n][selected_harm]
A[machines] -> +D/O[humanity_welfare]
ACCESS?(H[byerley],A[machines].U) = FALSE
Civ[human_robot] = {H[1..n],A[1..m],τ[1..k]}
```

## Contribution to the overall stress test

Moves the rule conflict from individual bearers to the entire civilization. Local harm for global survival sets a limit on sustainable governance, while the Machines acquire the scale of `C` without becoming `Civ.U` or proving shared understanding with humans.

## Differences from other sources

— none
