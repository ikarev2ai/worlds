# Wolfram Physics Project — hypergraphs, causality, and multicomputation

**Authors and principal representatives:** Stephen Wolfram, Jonathan Gorard, and participants in the Wolfram Physics Project

**Type:** A computational and discrete model of fundamental physics; a multicomputational research program

**Description version:** UWI v1.26

## Original theory

The **Wolfram Physics Project** is an open research program publicly launched in 2020 under Stephen Wolfram's leadership. It develops ideas from *A New Kind of Science* and seeks minimal formal models capable of reproducing the foundations of physics. It is not a single completed theory with one established rule of the Universe, but a family of models, mathematical results, and research hypotheses.

### Hypergraphs and rewriting rules

In the basic model, the initial structure consists of discrete elements that are identical in nature but distinguishable by labels, together with relations between them. It is conveniently represented as a **hypergraph**: nodes correspond to elements, while hyperedges correspond to relations that can connect more than two nodes. Space is not specified in advance as a background; its geometry is expected to emerge from the large-scale structure of connections.

A rule finds a fragment matching a pattern and replaces it with another fragment. Successive application of such rules generates the model's evolution. Even simple rules can produce complex behavior, but the particular result depends on the initial structure, the rule, and the updating order.

### Time, the causal graph, and causal invariance

Each update is treated as an event. The **causal graph** links events through dependencies: which events are necessary for subsequent ones and which can occur independently. In this interpretation, time is associated with the order of causal dependencies, not only with the step number of an external computation.

Different orders of rule application generate different paths of development. **Causal invariance** means that all such paths ultimately yield isomorphic causal graphs regardless of updating order. It is related to confluence in rewriting systems but cannot be reduced to the coincidence of individual states on different branches: the causal structure as a whole is compared.

### Multisystems, branchial space, and rulial space

A **multisystem** tracks every permissible way of applying a rule. Branching corresponds to different possible continuations, while merging corresponds to different paths arriving at an equivalent state. A path through a multisystem defines a possible history, but need not be an observer's only history or a separate physical Universe.

Connections between states in a slice of a multisystem form the **branchial graph**, whose limiting geometry is called **branchial space**. The project relates it to the space of quantum states. **Rulial space** concerns not different paths of applying a selected rule, but the space of possible rules and ways of choosing them.

### Correspondences with physics

For certain classes of models and under additional assumptions, the project obtains mathematical correspondences with known physical structures:

- causal invariance is associated with discrete general covariance, and different updating orders with different reference frames;
- in a suitable continuous limit, analogues of special and general relativity are derived from properties of the hypergraph and causal graph, including conditions for obtaining a discrete form of the Einstein equations;
- multisystem causal structure and branchial geometry are related to quantum superposition, projective Hilbert space, interference, and other quantum results;
- the general structure of reasoning about space and branchial space offers a unified view of relativity and quantum mechanics.

These results concern formal models and their limits. They do not prove that our Universe implements a particular hypergraph rewriting. Physical confirmation requires selecting a rule and initial conditions, making quantitative predictions, and conducting experimental tests. Criticism of the project in 2020 focused primarily on the difference between qualitative correspondences and a tested physical theory; subsequent development of the formalism does not by itself eliminate that difference.

### The ruliad and the observer

The more recent concept of the **ruliad** denotes the entangled limit of all computationally possible processes: the application of every possible rule to every possible initial condition in every possible way, taken to an infinite limit. The ruliad is conceived as a formally necessary object encompassing all computations. The project's hypothesis is that both the physical Universe and observers can be considered within this limit. The author separately identifies the technical details of this infinite construction as ongoing work.

**Computational irreducibility** means that there is no way to obtain a result substantially more simply than by performing the computation itself. A limited observer can nevertheless isolate available slices of computational reducibility and construct approximate laws.

In the more recent **observer theory**, observation is described as reducing the complexity of input data to a representation suitable for a finite observer. The central operation is equivalencing: many different configurations are combined into one perceived state. The observer is computationally bounded, located within the system being studied, and does not receive the complete ruliad from outside. A sequential thread of experience is considered an important feature of a humanlike observer, and the coherence of that sequence is associated with causal invariance.

The ruliad and observer theory extend the original physical program toward a general computational epistemology. Their propositions are neither a generally accepted model of consciousness nor empirical proof that reality is exhausted by computations.

## Concept correspondences

| Theory concept or thesis | UWI expression | Mapping status | Explanation |
|--------------------------|----------------|----------------|-------------|
| Hypergraph as a candidate foundation of the Universe | `Uni/W/Basis[cosmic]` | Partial | UWI denotes the natural world and the cosmic basis, but contains no hypergraphs, atoms of space, or their geometry |
| Rewriting rule | `~M[i]`, `@t` | Partial | A contour's change over time can be recorded, but not the rule's pattern, locality, or algorithm; a rule is not automatically `L` or `<>` |
| Events and the causal graph | `T`, `~M[i]`, possible `<>` | Partial | UWI defines ticks and interactions but does not reproduce the partial order and isomorphism of causal graphs; physical dependence is not always `<>` |
| Emergent space and time | `M[i]`, `T` | Partial | A world and a sequence of states can be denoted, but not metric, dimensionality, curvature, or a continuous limit |
| Branches and mergers of a multisystem | `M[i]@t[0] -> M[i]@t[1][a]`, `M[i]@t[0] -> M[i]@t[1][b]` | Partial | UWI permits different outcomes in a description, but a branch in a formal graph does not prove the emergence of an independent `M[i]` |
| Equivalence of states and causal invariance | `(M[i][a] = M[i][b]) = UNKNOWN` | Partial | Isomorphism establishes mathematical equivalence of representations but does not settle the ontological identity of worlds or understandings |
| Branchial and rulial spaces | Possible `M[i]` only after separate justification | Partial | Spaces of states and rules are not automatically worlds, `D`, `Uni`, or interacting branches |
| The ruliad | No separate term is introduced | Absent | The limit of all computations is not identical to objective `Uni`, digital `D`, `G`, or a world in someone's `X.U` |
| General relativity and quantum mechanics | `Uni/W/Basis[cosmic]`, `T` | Partial | UWI does not express equations, Hilbert space, amplitudes, or measurements of physical quantities |
| The observer and its representation of the world | `X ∈ {H,A,E}`, `X.U/M[i]`, `X <> τ`, `MAY?(~X.U)` | Partial | A bearer, a world in its understanding, and change through traces can be described; equivalencing and compression do not disclose the internal structure of `X.U` |
| Computational boundedness and irreducibility | No separate terms are introduced | Absent | Computational complexity neither measures `U` nor defines its boundaries; UWI does not classify observers by amount of computation |
| Software implementation of the model | `M[i]/D[j]/Basis[technological]`, under the conditions of `S(M[k])` | Partial | Implementation in a computational environment creates `D`, but the modeled universe itself does not automatically become digital or a simulation; `A` requires a separate bearer of `U` |
| Life, civilizations, and their sustainability | `V`, `Civ` | Absent | The basic physical model defines neither the self-maintenance of Life, the reproduction of `Civ`, nor criteria for coexistence |

## UWI contour

Formal development is denoted `~M[formal]` only at the level of a general change to the contour. Branches `[a]` and `[b]` are not declared independent worlds. Their equality and contact remain `UNKNOWN`, because mathematical isomorphism and connection within a multisystem do not replace UWI criteria. The ruliad is excluded from the contour because no correspondence exists.

```
H[wolfram]/Basis[planet_earth,biological]
H[wolfram] -> +O[wolfram_physics_project]
(H[reader] <> O[wolfram_physics_project])@t[0] => MAY?(~H[reader].U@t[1])
H[reader].U/M[interpreted]
Uni/W/Basis[cosmic]
(M[formal] = Uni/W) = UNKNOWN
M[formal]@t[0] -> ~M[formal]@t[1]
M[formal]@t[1] -> M[formal]@t[2][a]
M[formal]@t[1] -> M[formal]@t[2][b]
(M[formal]@t[2][a] = M[formal]@t[2][b]) = UNKNOWN
(M[formal]@t[2][a] <> M[formal]@t[2][b]) = UNKNOWN
MAY?(M[implementation]/D[formal]/Basis[technological])
REVERSIBLE?(S(M[formal])@t[1],S(M[formal])@t[0])
REVERSIBLE?(Uni/W@t[1],Uni/W@t[0]) = FALSE
X,Y ∈ {H,A,E}; X ≠ Y
τ ∈ {O,~M[i]}
(X <> τ)@t[0] => MAY?(~X.U@t[1])
ACCESS?(X,Y.U) = FALSE
TRANSMIT?(Y.U,X.U) = FALSE
```

The line containing `S(M[formal])` applies only to an explicitly defined isolated simulation. It does not assign reversibility to an arbitrary computation, multisystem, or model claiming to be a physical foundation.

## Ontology applicability check

- **Sufficiency** — UWI expresses the work, its perception, a world in the reader's understanding, changes to a formal contour, different outcomes, computational implementation, and interaction among bearers through traces. Hypergraph algebra, causal and multisystem graphs, geometry, continuous limits, quantum amplitudes, and computational complexity require the project's own mathematical language.
- **Axiom 1** — observer theory can be mapped only with a restriction: equivalencing configurations and a reduced representation neither open another's `U` nor make understandings objectively comparable. A shared causal graph or coherent physical picture does not measure the coincidence of understandings. The sequence of experience remains a thesis of the original theory, not a permitted decomposition of `X.U` into threads or components.
- **Axiom 2** — rerunning a rule, choosing another branch, and merging states do not constitute a complete rollback of `Uni/W@t`. A software implementation does not automatically inherit reversibility: it must be separately described as `S(...)`; the base world and experienced `~H.U` retain UWI irreversibility.
- **Axiom 3** — perceiving a model and constructing a representation can be described as `X <> τ` with possible `~X.U`, but not as copying a ready-made understanding. The fact that different observers equivalence the same input configurations does not prove transmission or identity of their `U`.
- **Axiom 4** — causal connections within a hypergraph and relations among multisystem branches do not automatically establish interaction between distinct `M[i]`. Such worlds and contact between them require a separate description; `UNKNOWN` for the selected pair does not negate the axiom.
- **Translation assumptions** — the model's computational nature does not turn the physical Universe it claims to describe into `D`, or hypergraph nodes into `A`, `E`, or bearers of `U`. The ruliad is not equated with `Uni`, mathematical equivalence with ontological identity, or observer theory with a description of the internal structure of `X.U`. `S(...)` is used only when the definition of a simulation is satisfied.

## UWI key questions

**→ Key question 1:** the project proposes a formal mechanism for the emergence of space, time, and possible histories from the rewriting of relations. A multisystem provides a language of branching and equivalence, but no criteria for the independence and interaction of worlds `M[i]`. The ruliad is broader than an individual universe in the original theory but does not coincide with `Uni` by definition. Moving from equivalence of states to identity of worlds belongs to the already open [Question 14](../../ontology/questions.md).

**→ Key question 2:** observer theory describes the emergence of a reduced representation through equivalencing and computational constraints. UWI can record only the bearer, `X.U/M[i]`, contact with traces, and possible `~X.U`; it neither confirms the compression mechanism nor makes different bearers' representations comparable.

**→ Key question 3:** — there are no criteria for the long-term coexistence of bearers, Life, civilizations, and worlds without destruction. Physical evolution of a hypergraph does not define such normative restrictions.

**→ Key question 4:** preservation of the observer's structure and a single thread of experience belong to the original model of identity, but do not settle the identity of a bearer of `U` when its contour is created, branched, copied, or destroyed. Coincidence of reduced representations also does not establish a previous bearer.

**→ Key question 5:** the causal graph, updating order, foliations, and causal invariance provide a developed formal model of time and branching. However, a branch, a repeated computation, and equivalence of causal graphs are not equal to `REVERSIBLE?`; a digital implementation does not automatically become a simulation.

**→ Key question 6:** — there is no theory of the emergence, destruction, and continuity of `Civ`. Computation graphs and observers do not form `Civ` without a self-reproducing network of participants, traces, and interactions; a shared ruliad does not create `Civ.U`.

**→ Key question 7:** the project permits formal consideration of different observers and computational systems but does not describe future `A`, machine `Civ`, combinations of `Basis`, or sustainable `H <> A`. A computational Universe is not a scenario for a machine civilization.

## Open questions

— no new ontology gaps. The distinction between mathematical equivalence, identity of worlds, and worlds in understanding is already recorded in Question 14 of the registry. The inability to express hypergraphs, continuous limits, and computational complexity in UWI reflects the different subject matters of physics, computer science, and the ontology of understanding.

For the project itself, open questions include choosing particular rules and initial conditions, justifying continuous limits, covering the full content of physics, new quantitative tests, formalizing the ruliad, and testing the general claims of observer theory. These research tasks are not automatically transferred to the UWI registry.

## Sources

- Wolfram, S. [A Class of Models with the Potential to Represent Fundamental Physics](https://arxiv.org/abs/2004.08210) // *Complex Systems*. 2020. Vol. 29, No. 2. P. 107–536. DOI: [10.25088/ComplexSystems.29.2.107](https://doi.org/10.25088/ComplexSystems.29.2.107) — the project's principal paper.
- [Wolfram Physics Project — Basic Structure](https://www.wolframphysics.org/technical-introduction/basic-form-of-models/basic-structure/) — elements, relations, and the hypergraph representation.
- Gorard, J. [Some Relativistic and Gravitational Properties of the Wolfram Model](https://arxiv.org/abs/2004.14810) // *Complex Systems*. 2020. Vol. 29, No. 2. P. 599–654. DOI: [10.25088/ComplexSystems.29.2.599](https://doi.org/10.25088/ComplexSystems.29.2.599) — causal invariance, relativity, and conditions for deriving gravitational correspondences.
- Gorard, J. [Some Quantum Mechanical Properties of the Wolfram Model](https://www.complex-systems.com/abstracts/v29_i02_a02/) // *Complex Systems*. 2020. Vol. 29, No. 2. P. 537–598. DOI: [10.25088/ComplexSystems.29.2.537](https://doi.org/10.25088/ComplexSystems.29.2.537) — the multisystem, branchial geometry, and quantum correspondences.
- Wolfram, S. [The Wolfram Physics Project: A One-Year Update](https://writings.stephenwolfram.com/2021/04/the-wolfram-physics-project-a-one-year-update/) — the state of the program, branchial space, computational irreducibility, and slices of reducibility.
- Wolfram, S. [The Concept of the Ruliad](https://writings.stephenwolfram.com/2021/11/the-concept-of-the-ruliad/) — the ruliad, equivalence, branching, and the internal observer.
- Wolfram, S. [Observer Theory](https://writings.stephenwolfram.com/2023/12/observer-theory/) — equivalencing, reduced representations, and the computationally bounded observer.
- Becker, A. [Physicists Criticize Stephen Wolfram’s ‘Theory of Everything’](https://www.scientificamerican.com/article/physicists-criticize-stephen-wolframs-theory-of-everything/) // *Scientific American*, 2020 — criticism of the difference between qualitative correspondences and a testable physical theory.
- [UWI ontology](../../ontology/manifest.md) — the canonical terms, key questions, and axioms used in the mapping.
- [UWI question registry](../../ontology/questions.md) — the open question about identity and equivalence of worlds.
