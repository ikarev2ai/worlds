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
> - the main part is divided into 'Natural language' and one shared fenced 'UWI circuit' block; formulas for all cases, including civilizations, are added to this block; a world page must contain exactly one UWI circuit;
> - formulas use only Latin letters, digits, and UWI special characters (`ontology/manifest.md`); `[]` denotes qualifiers and lists, `{}` sets; `_` is allowed only inside `[]` in place of a space; write actions and constraints with `+`, `~`, `!`, `<>`, `->`, `@t`, `TRUE/FALSE/UNKNOWN`, and predicates;
> - use `TRANSMIT?`, `ACCESS?`, `REVERSIBLE?`, and `UNKNOWN` instead of the phrases “without copying/transferring U”, “without access to/comparing U”, “without rollback”, and “identity not established”;
> - the 'Civilizations' section is mandatory: identify specific `Civ`, their role in the plot, the operations `+Civ`, `~Civ`, `!Civ`, and effects on boundaries or continuity; explicitly record negative and undetermined cases; include `Civ` formulas in the main part's single circuit and do not create a separate circuit in this section;
> - the 'Bases of development (`Basis`)' section is mandatory: first state the mandatory minimum determined by participants' nature — `biological` for humans and other biological forms, `technological` for `A`, machine and synthetic technological forms, and `spiritual` for spiritual or immaterial entities; then add reproducible paths of development — `cosmic` for exploration of cosmic environments and `planet` for exploration or transformation of planetary-scale processes. Environmental bases are not transferred to `Civ` automatically; mixed composition requires all corresponding bases; an undetermined nature or path is marked `UNKNOWN`; include `Basis` formulas in the main part's single circuit and do not create a separate circuit or language division in this section;
> - answers to key questions appear in ascending order and include all seven questions exactly once; if a world provides no new criterion or answer, state this explicitly without skipping a number;
> - key-question connections and open questions belong only in their respective sections;
> - if a section is empty, use “— none”, except for “Works” in a world without `works/`;
> - add each new world to `worlds/README.md`;
> - create the English translation at the same logical path under `en/worlds/`, add it to `en/worlds/README.md`, and synchronize `en/source-hashes.json`; do not translate UWI contours.

---

# <World name> — <one-sentence summary>

**Ontology version:** UWI v1.24

## Works

<For a world with `works/`, provide a table of sources and their contributions; resolve contradictions between sources explicitly in the shared description. For a world without `works/`, use `**Current description:** <World name>`: this marks the root description rather than the absence of a source work.>

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| <Title> | <Author or “— unknown”> | [`work-slug.md`](works/work-slug.md) | UWI v1.24 | <What the work adds> |

## Main part

**Natural language.**

<Free description of the world: subjects (H, A, E), environments (W, D, M, P), objects (O), life (V), souls (An), where used. What happens, and who interacts with whom.>

**UWI contour.**

```
X,Y ∈ {H,A,E}; X ≠ Y
(X <> Y)@t[0] => MAY?(~X.U@t[1])
TRANSMIT?(Y.U,X.U) = FALSE
Civ[1] <> Civ[2]
(Civ[1] <> O[trace])@t[0] => MAY?(~Civ[1]@t[1])
Civ[1]/Basis[technological,spiritual]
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

## Civilizations

<Specific `Civ`: participants, `V/O`, accumulated traces, infrastructure, and means of reproduction. How civilizations influence events and how events cause `+Civ`, `~Civ`, or `!Civ`. If no civilization is established, explain the negative case or `UNKNOWN`. Add formulas for these events to the main part's single circuit.>

## Foundations of development (`Basis`)

<For subjects, state mandatory `H/Basis[biological]` and `A/Basis[technological]`; do not infer the connection of `A` with `V` from `A.U`, and use `UNKNOWN` when data are insufficient. For specific `Civ`, first state the mandatory bases determined by participants' nature: humans and other biological forms — `Basis[biological]`; `A`, machines, and synthetic technological forms — `Basis[technological]`; spiritual or immaterial entities — `Basis[spiritual]`. Then identify additional reproducible paths of development: exploration of cosmic environments — `Basis[cosmic]`; exploration or transformation of planetary-scale processes — `Basis[planet]`. Do not attribute world or planetary bases to `Civ` solely by localization, and do not create a basis through a single impact of the corresponding scale. A mixed civilization contains all bases of its participants' nature. If the nature or path is undetermined, use `UNKNOWN` without excluding already known bases. Add the formulas to the main part's single circuit.>

## Answers to key questions

**→ Key question 1:** <interaction of `W`, `D`, and `M` through circuits, traces, objects, simulations, and time>.

**→ Key question 2:** <change in local `U` through interaction and traces without `ACCESS?` and `TRANSMIT?`>.

**→ Key question 3:** <criteria for sustainable coexistence without destroying bearers, Life, civilizations, and worlds>.

**→ Key question 4:** <boundaries and identity of the bearer `U` when its `V/O` and circuit are created, changed, transferred, or destroyed>.

**→ Key question 5:** <distinction between reversible and irreversible in simulations, time loops, foreknowledge, and alternative worlds>.

**→ Key question 6:** <emergence, boundaries, identity, and continuity of `Civ` without `Civ.U`>.

**→ Key question 7:** <development trajectories of humans and machines, combinations of `Basis`, and sustainable coexistence>.

## Open questions

<Record every open question and ontology gap exposed by the world. Also add each new question to section 5 “Open questions” in `ontology/questions.md`, in natural language and with a UWI contour, linking to this world. Reference it with an explicit Markdown link containing the question anchor and section name, without a filename: [Question N “Title”](../../ontology/questions.md#question-anchor) in “Open questions”.>

or: — none
