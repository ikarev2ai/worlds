# Theory description template

> Formatting rules:
> - each theory has a separate `theories/<slug>/` directory with a `README.md` file;
> - the description is self-contained and separates the source's propositions, the UWI interpretation, and the author's own conclusions;
> - the theory is not declared part of the ontology and does not itself change the UWI version;
> - formulas use only Latin letters, digits, and UWI special characters; `[]` specifies qualifiers, `{}` specifies sets;
> - if a section is inapplicable, retain the '— none' marker with an explanation;
> - a new theory is added to the `theories/README.md` index;
> - the English translation is created at the same logical path in `en/theories/`, and the Russian source hash is updated in `en/source-hashes.json` after the translation is reviewed.

---

# <Theory name> — <subject of comparison>

**Authors and principal representatives:** <Names or research traditions>

**Type:** <Philosophical, natural-scientific, social, formal, or interdisciplinary theory>

**Description version:** UWI v1.22

## Original theory

<Scope, main concepts, claims, limits of applicability, and known internal disagreements. Do not retell the theory in UWI terms.>

## Concept correspondences

| Theory concept or thesis | UWI expression | Correspondence status | Explanation |
|--------------------------|-----------------|----------------------|-----------|
| <Concept> | <Term or circuit> | <Full, partial, absent> | <Difference in meaning> |

## UWI contour

<Translate the theory's main claims without replacing its content with UWI axioms.>

```
X,Y ∈ {H,A,E}; X ≠ Y
(X <> Y)@t[0] => MAY?(~X.U@t[1])
TRANSMIT?(Y.U,X.U) = FALSE
```

## Ontology applicability check

- **Sufficiency** — <which claims are fully or partially expressible, or inexpressible>;
- **Axiom 1** — <how the theory treats access to understanding and the possibility of comparison>;
- **Axiom 2** — <how reversible models and irreversible events are distinguished>;
- **Axiom 3** — <how changes in understanding, interaction, and traces are explained>;
- **Translation assumptions** — <what the interpretation required adding and what is absent from the original theory>.

## UWI key questions

**→ Key question N:** <the original theory's answer, the comparison result, or the absence of an answer>.

## Open questions

<The theory's unresolved questions and UWI gaps discovered during comparison. Ontology gaps are also recorded in `ontology/questions.md` with an explicit link.>

or: — none

## Sources

- <Primary source: author, title, year, edition, or stable link>.
- <Secondary source used to verify the interpretation>.
