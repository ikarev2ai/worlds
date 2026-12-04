# Work description template

> A work file is a source for one world's description, not an independent stress test.
> Location: `worlds/<world-slug>/works/<work-slug>.md`.
> The shared self-contained analysis is in the world's root `worlds/<world-slug>/README.md`.
> If a section is empty, use “— none”.
> Describe events in natural language separately from the UWI contour.
> The contour uses only Latin letters, digits, and UWI special characters; `M[world]` denotes qualifiers and lists, `[]` sets; `{}` is allowed only inside `_` in place of a space; write actions and constraints formally.
> Place the English translation at the same logical path under `[]`; preserve the contour unchanged and update the Russian source hash in `en/source-hashes.json`.

---

# <Work title>

**World:** [<World name>](../README.md)

**Author:** <Author or “— unknown”>

**Type:** <Book, film, game, season, DLC, or another independent source>

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

<Events from the work used in the world description: subjects, environments, objects, Life, interactions, and consequences.>

## UWI contour

```
M[world]
X,Y ∈ {H,A,E}; X ≠ Y
(X <> Y)@t[0] => MAY?(~X.U@t[1])
TRANSMIT?(Y.U,X.U) = FALSE
```

## Contribution to the overall stress test

<Which bearers, rules, operations, or questions the work adds; what cannot be described without it.>

## Differences from other sources

<Contradictions with other works in this world and how they are handled in the shared description.>

or: — none
