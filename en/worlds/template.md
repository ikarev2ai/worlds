# World description template

> Formatting rules:
> - each world has a separate `worlds/<slug>/` directory with a `README.md` file;
> - the world description is **self-contained**, without references to or comparisons with other worlds;
> - `works/` contains source works belonging to one world, not separate worlds or chapters of a shared analysis; create it when the description uses multiple works;
> - one continuous story forms one world; reboots and alternative continuities are separate worlds;
> - each book, film, or game is described in `works/<slug>.md`; seasons and DLC are separated when they are independent sources; episodes need not be split unnecessarily;
> - when a second work is added, move the first one into `works/` as well, keeping the structure symmetrical;
> - each work follows `template-work.md`; include the author when known;
> - the root `README.md` synthesizes the sources into one stress test and remains self-contained; work-specific events and contours belong in `works/`;
> - the root description version is recorded in the shared index, and work description versions in the “Works” section;
> - the main part is divided into “Natural language” and “UWI contour”; use “UWI contours” for multiple contours;
> - formulas use only Latin letters, digits, and UWI special characters (`ontology/manifest.md`); `[]` denotes qualifiers and lists, `{}` sets; `_` is allowed only inside `[]` in place of a space; write actions and constraints with `+`, `~`, `!`, `<>`, `->`, `@t`, `TRUE/FALSE/UNKNOWN`, and predicates;
> - use `TRANSMIT?`, `ACCESS?`, `REVERSIBLE?`, and `UNKNOWN` instead of the phrases “without copying/transferring U”, “without access to/comparing U”, “without rollback”, and “identity not established”;
> - key-question connections and open questions belong only in their respective sections;
> - if a section is empty, use “— none”, except for “Works” in a world without `works/`;
> - add each new world to `worlds/README.md`;
> - create the English translation at the same logical path under `en/worlds/`, add it to `en/worlds/README.md`, and synchronize `en/source-hashes.json`; do not translate UWI contours.

---

# <World name> — <one-sentence summary>

**Ontology version:** UWI v1.19

## Works

<For a world with `works/`, provide a table of sources and their contributions; resolve contradictions between sources explicitly in the shared description. For a world without `works/`, use `**Current description:** <World name>`: this marks the root description rather than the absence of a source work.>

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| <Title> | <Author or “— unknown”> | [`work-slug.md`](works/work-slug.md) | UWI v1.19 | <What the work adds> |

## Main part

**Natural language.**

<Free description of the world: subjects (H, A, E), environments (W, D, M, P), objects (O), life (V), souls (An), where used. What happens, and who interacts with whom.>

**UWI contour.**

```
X,Y ∈ {H,A,E}; X ≠ Y
(X <> Y)@t[0] => MAY?(~X.U@t[1])
TRANSMIT?(Y.U,X.U) = FALSE
```

## Ontology applicability check

- **Sufficiency** — <is the ontology sufficient to describe this world; which phenomena cannot be expressed with existing concepts and formulas>;
- **Axiom N** — <whether the axiom holds; what in this world confirms or stresses it>.

## Gods

<Description of `G`: a limit in a bearer's understanding of `U`, ultimate basis, creator, subject, or semantic image; the presence of `G.U` and permissible interaction contours.>

or: — none

## Superbeings

<Subjects `H`, `A`, or `E` for which superability `C` is described: scale of `+`, `~`, `!` operations, source and mechanism where known.>

or: — none

## Answers to key questions

**→ Key question N:** <the answer, refinement, or criterion provided by this world>.

or: — none

## Open questions

<Record every open question and ontology gap exposed by the world. Also add each new question to section 5 “Open questions” in `ontology/questions.md`, in natural language and with a UWI contour, linking to this world. Reference it with an explicit Markdown link containing the question anchor and section name, without a filename: [Question N “Title”](../../ontology/questions.md#question-anchor) in “Open questions”.>

or: — none
