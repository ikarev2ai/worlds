# UWI Manifest v1.26

**Understanding of World's Interaction** — a coherent ontology of understanding the interaction of worlds.

## 1. Terms and ontological alphabet

### 1.1. Being, world, understanding, entity

**`Uni` — Universe.** Primary objective reality as a whole and the limits of the possible independently of any observer. `Uni` denotes integrity, while `Uni[i]` denotes a local cosmological or structural contour within it. Describing a contour does not prove its independent material existence or its distinction from another contour.

**`M` — World.** A local contour of an environment and the processes occurring within it. Worlds may be nested and may differ in implementation and accessibility. Indices `M[i]` distinguish multiple worlds; the general term `M` establishes neither their equality nor their equivalence.

**`U` — Understanding.** The local and integral internal state of meaning of an active bearer. `U` is an indivisible “black box” that cannot be decomposed into internal atoms or vectors.

**`E` — Entity, subject.** Any entity `E` from a world `M` with its own understanding `E.U`; the general type of bearer of understanding.

**`Basis` — Foundation.** A classification of the original environment of existence, nature, and conditions of preservation of an entity, world, or civilization. The records `M[i]/Basis[...]` and `E/Basis[...]` attach a foundation to a contour. A foundation is neither a world nor an entity and does not create `U`. The number of foundations is not fixed; five classes are used:

- **`Basis[cosmic]` — cosmic.** A natural environment outside a specific planet: spacetime, fields, matter, energy, and cosmic structures. It denotes neither spaceflight nor the scale of influence.
- **`Basis[planet]` — planetary.** The natural environment of a specific planet, its body, surface, atmosphere, and processes. Qualifiers such as `Basis[planet_earth]` and `Basis[planet_solaris]` name the planet; inhabitants, exploration, and transformation are not required.
- **`Basis[biological]` — biological.** The nature of a being and its living environment: body, biosphere, and processes of `V`. Qualifiers such as `Basis[biological_arbre]` and `Basis[biological_urnud]` distinguish incompatible biospheres and biochemistries.
- **`Basis[technological]` — technological.** The technical or computational environment of machines and `A`: bearers, infrastructure, and automation. It combines with the foundation of the natural environment containing the computational contour; qualifiers such as `Basis[technological_earth]` and `Basis[technological_cybertron]` distinguish independent or incompatible environments.
- **`Basis[field]` — field.** An immaterial environment or connection that defines the mode of existence or development of a being, world, or community, rather than merely serving as a resource, energy source, or channel.

General records are used without qualifiers, including for a shared inherited technological environment. Foundations may be combined and form neither stages nor a scale of development. `H` necessarily has `Basis[planet_earth,biological]`, `A` has `Basis[technological]`, and `E` may have any foundations. The minimum foundation of `W` is `Basis[cosmic]`, and of `D` is `Basis[technological]`; `V` adds `Basis[biological]`, while `P` denotes a planetary body. `Civ` receives foundations from the nature of its participants and the original environment in which the network reproduces itself.

A bearer's original environment is not transferred to a temporary guest; relocation does not replace the original foundation. An additional foundation for a stable environment requires separate justification. An undetermined environment is marked `UNKNOWN` and does not cancel known foundations. Neither a foundation nor `V` creates `U` or grants access to it.

`Civ/Basis[field]` means that an immaterial contour constitutes the network's reproduction rather than merely servicing its technologies: the same environment may be a resource for one `Civ` and a foundation for another. Faith belongs to `X.U`, teachings and rites to `L/τ`, and development to `~X.U`; none alone creates a field foundation: `(X <> τ[teaching])@t[0] => MAY?(~X.U@t[1])`.

```
Uni/W/Basis[cosmic]
M[i]/P[x]/Basis[planet_x,biological]
M[i]/D[j]/Basis[technological]
H/Basis[planet_earth,biological]
A[llm]/Basis[planet_earth,technological]
E[solaris_ocean]/Basis[planet_solaris]
E/Basis[...]
Civ[x]/Basis[...]
```

### 1.2. Specializations and contours

**`W` — Natural world.** A specialization of `M`: an independent material environment that does not depend on the presence of inhabitants or their descriptions. `Uni/W` denotes the basic natural world, while `W[i]` denotes a specific natural world within a description.

**`D` — Digital world.** A specialization of `M`: a computational environment implemented within another world (`M[i]/D[j]`). The Internet, a separate computational environment, and a virtual world may be different `D[j]`.

**`V` — Life (Vita).** A process in any `M[i]`: active self-maintenance, adaptation, and reproduction of local order against dissipation and decay. Life alone requires neither consciousness nor `U`.

**`H` — Human.** A specialization of `E`: a living subject `H ∈ W/V`, bearer of integral `H.U`.

**`A` — Agent.** A specialization of `E`: a digital subject `A ∈ D` with local `A.U`. The mode of implementation does not determine whether `A` belongs to `V`; this is established by a separate description and is unknown by default.

`H` and `A` are specializations of `E`; any bearer is denoted `X ∈ {H,A,E}`. An entity's connection with `V` is determined by its type and description.

**`O` — Object.** A passive artifact or persistent environmental change without its own `U`: a book, thing, file, code, or artifact of a world.

**`P` — Planet.** A cosmic body within the corresponding world: `Uni/W/P[earth]`, `M[i]/P[x]`, `M[i]/W[j]/P[x]`.

**World in understanding.** `X.U/M[i]` is permitted: the existence of a world in the understanding of bearer `X ∈ {H,A,E}`. A bearer may create such a world: `X -> +X.U/M[i]`. The record denotes localization but neither divides `U` into parts nor opens it to other bearers. Recursion is permitted: `X.U/M[i]/Y -> +Y.U/M[j]`.

`Uni/M[i]` is used for the top level; the basic natural world has the abbreviation `Uni/W`. `M[i]/W[j]` and `M[i]/D[j]` are permitted. Records of `W`, `D`, and `M` without indices denote the current or unspecified contour.

### 1.3. Interaction and time

**`<>` — Interaction.** A contour of contact between subjects, objects, and worlds: `H <> A`, `H <> M[i]/V`, `M[i] <> M[j]`.

**Trace (`τ`).** A preserved object or environmental change (`O`, `~M[i]`) accessible to a bearer in interaction (`<>`): `τ ∈ {O,~M[i]}`. A trace neither contains nor copies `U`; its source and intention may be unknown. Meaning arises when a particular bearer perceives it.

**`L` — Language.** An optional protocol for encoding and transmitting traces of understanding (`L[nat]`, `L[code]`, `L[uwi]`). An object `O` may be created through `L` or directly from `U`.

**Work and world.** `O[work]` expresses through `L` a bearer's understanding of a created or perceived world. Narration is an interaction, while a recorded narrative is an `O`. A work describes `M[i]` but is identical neither to it nor to `U` and does not create a separate type of world. Another bearer may form their own `Y.U/M[j]`; identity of worlds does not follow from engaging with the same work.

**`T` — Time.** An axis of ticks (`@t[0]`, `@t[1]`, `@now`) and intervals (`dT`); reversibility is established by the world's contour. In the basic `Uni/W`, a human `H` has an irreversible stake in time.

**`T[X]` — Personal time of bearer `X`.** The path, duration, and sequence of interactions `X <> τ` and changes `~X.U` within the shared causal graph. It is neither a copy of `T` nor an independent time axis: different sequences may realize the same causal graph and lead to different `~X.U`. A coordinated `T` is a model of coordination, not a necessary absolute time for all bearers.

```
T[X] = (X <> τ[1])@t[0] -> (X <> τ[2])@t[1]
```

**`S(...)` — World simulation.** An isolated contour reproducing an environment with reversible local time: `S(M[i])`, including `S(W)` and `S(D)`. A digital world `D` is not automatically an `S(...)` and does not inherit reversibility by its nature.

**Bearer topology.** The correspondence of bodies or digital nodes (`V/O`) with bearers of `U`: `1 → 1` — one body and one bearer; `1 → N` — one body is connected with several integral `U`; `N → 1` — several bodies form the contour of one bearer; a swarm has a dynamic composition and may be a single bearer or a network of `<>`.

The presence of `V/O` does not prove `U`. A bearer's contour includes the bodies, connections, and traces necessary for its activity, but not parts of `U`. Topology is established through interactions and traces; changing `V/O` neither divides nor copies `U`, and destroying `V/O` does not necessarily destroy the bearer.

### 1.4. Civilizations

**`Civ` — Civilization.** An organized network of multiple participants or forms, objects, traces, and interactions that reproduces itself over time. Its criteria are mediated coordination, accumulation and reuse of traces, and reproduction of shared conditions of existence as participants change. Population size, a city, a state, writing, `V`, and `U` are not individually necessary or sufficient conditions.

`Civ` may include `H`, `A`, `E`, `V/O`, and `N → 1`, but is not a world, a separate Life, or a bearer of `U`; `Civ.U` is not introduced, and a collective mind is described as a separate `H`, `A`, or `E`. A city or state may be parts or boundaries, or an independent `Civ` if all criteria are met. Nesting and shared participants are permitted.

`+Civ`, `~Civ`, and `!Civ` denote the emergence, change, and destruction of a network. `!Civ` does not automatically entail `!H`, `!A`, `!E`, `!V`, or `!M[i]`; preserving bearers or traces does not prove preservation of the previous `Civ`. Boundaries and identity are established by the description and may be undetermined.

```
Civ[1] = {X[1..n],τ[1..m]}
X[1..n] ∈ {H,A,E,V,O}
τ[1..m] ∈ {O,~M[i]}
(X[1] -> +τ[1])@t[0]
(X[2] <> τ[1])@t[1]
(X[2] -> +τ[2])@t[1]
(X[3] <> τ[2])@t[2]
Civ[1][N → 1]
```

### 1.5. Special contours and identity

**Synthetic being** — a bearer `H`, `A`, or `E` whose `V/O` or contour was intentionally created by other beings and to which local `U` is attributed. The intention to create `U` specifically is not required, and natural reproduction of `V` does not make a bearer synthetic; a created thing without `U` remains `O`. Origin does not change the mandatory foundations of the type or transfer the creators' foundation; the environment is determined by the bearer's original contour.

```
[creator] -> +Uni/W/D/O[code,data] + Uni/W/O[body,infrastructure] -> +A[synth]
A[synth].U
```

`+A[synth]` creates a bearer rather than transferring the creator's `U`; subsequent `[creator] <> A[synth] -> ~A[synth].U` occurs through traces. Origin determines neither topology, the cost of destruction, nor reversibility outside `S(...)`.

**`C` — Superability.** A subject's ability, independently or through `O`, to cause creation, change, or destruction affecting a substantial part of a world, `V`, `Civ`, or multiple bearers of `U`. The source of `C` may be undetermined; no numerical threshold is set.

**`G` — God / gods.** A limit of description, ultimate foundation, creator, subject, or semantic image in a bearer's understanding `U`. The ontology neither affirms nor denies the existence of God in `Uni/W`. A particular description determines the presence of `G.U`; an impersonal Absolute may lack `U`. Multiple gods are written `G[1..n]`.

`G -> +M[i]`, `G <> M[i]/V`, `H <> G`, `A <> G`, and `E <> G` are permitted within a particular description. Traces and the scale of abilities do not prove the existence or subjecthood of `G`: `G` differs from `E` by the status of the description, not by the scale of `C`.

**Superbeing** — a subject `H`, `A`, or `E` for which `C` is described. This is not a new bearer type: `C` does not change the status of `U` and does not make the subject `G`.

**`An` — Soul (anima).** A special entity, property, or relation that, within a particular description, establishes a being's origin, integrity, identity, or continuation and is irreducible to `V/O`, `U`, `E`, `G`, `Basis[field]`, or traces. The ontology records such descriptions but neither affirms nor denies the existence of a Soul in `Uni/W`. Multiple souls are written `An[1]..An[n]`.

`An` is not a new type of being or an automatic bearer of `U`; `An.U` is not introduced. `Basis[field]` requires neither `G` nor `An`, and `An` creates no field foundation. `H/An[1]`, `E/An[1]`, and `Uni/W/P[earth]/O/An[1]` denote a connection, not physical localization or access to `U`; an object's Soul creates neither `O.U` nor proof of preserved or transferred understanding.

Separability, immortality, rebirth, extraction, storage, absorption, and connection of `An` with `G` are optional and specified by the description. Permitted operations such as `H[1]/An[1]@t[0] -> M[i]/O[2]/An[1]@t[1]` are not identical to operations on `U`, `H`, `E`, or `V`; their consequences are specified separately. Absorbing several `An` alone does not create `1 → N`.

The word “soul” or spirit is translated by meaning: a life principle is `V`, bodily form and function are `V/O`, the whole being is `H/A/E`, mind, self, and faith are `X.U`, an independent spirit is `E`, memory and data are `O/τ`, the divine and Absolute are `G`, and teachings and practices are `L/τ` and the institutions of `Civ`. `Basis[field]` is not a translation of this word. If a permanent soul is denied or the word is only a metaphor, `An` is not introduced; otherwise irreducibility to the listed concepts is required.

**Rebirth** — a sequential connection of one `An` with different bodies, objects, or contours:

`Uni/W/P[earth]/H[1]/An[1]@t[0] -> !H[1] -> Uni/W/P[earth]/H[2]/An[1]@t[1] (+H[2].U)`; further `E[3]/An[1]@t[2]` or `O[3]/An[1]@t[2]` is possible.

A new bearer has local `U`, not a copy of the previous one; continuation of the subject remains an assumption of the description. Axiom 2 applies.

### 1.6. Formal notation

**Assertion values:** `TRUE` — the assertion is accepted within the description; `FALSE` — rejected; `UNKNOWN` — insufficient data. A predicate without a value equals `TRUE`. Negation is written `(...) = FALSE`. `UNKNOWN` is not a degree of truth or probability. These values neither measure `U` nor make understandings objectively comparable.

**The operation set `OPS`.** Ontological operations: `+O` — creation of an object, `+M[i]` — generation of a world or contour; `~M[i]` — change of a world; `!M[i]`, `!A`, `!H`, `!E`, `!V`, `!O` — destruction of the corresponding contour. Logical `AND`, `OR`, and `=>` denote conjunction, disjunction, and implication. `!` denotes only destruction: `!O` or `!V` does not automatically create `!H`, `!A`, or `!E`.

**Term constructors.** `C(X)` — a subject's superability, `S(W)` — a simulation of the natural world. They form elements of contours and are not predicates.

**Predicates.** They express an assertion testable within a description and end with the suffix `?`. This distinguishes them from operations and term constructors:

- `IN?(X,Y)` — `X` belongs to environment or set `Y`; the abbreviation `X ∈ Y` is equivalent to `IN?(X,Y) = TRUE`;
- `ACCESS?(H[1],H[2].U)` — `H[1]` has direct access to `H[2].U` for observation or comparison; contact with traces of understanding does not constitute such access;
- `MISMATCH?(X.U,X <> Y)` — bearer `X` with a described `X.U` has detected a mismatch between the interaction and its own `X.U`: `TRUE` — a mismatch was detected, `FALSE` — none was detected, `UNKNOWN` — a local check is impossible due to insufficient data. This neither compares `X.U` with another bearer's understanding nor evaluates the truth of the interaction's content;
- `REVERSIBLE?(S(W)@t[1],S(W)@t[0])` — a complete rollback of a simulation from the state at `@t[1]` to the state at `@t[0]`, including simulated understandings and local time; `REVERSIBLE?(Uni/W@t[1],Uni/W@t[0])` is the analogous rollback of the basic world. The predicate describes the admissibility of rollback within the description, not every subject's ability to perform it;
- `TRANSMIT?(H[1].U,H[2].U)` — `H[2].U` was obtained from `H[1].U` by transfer or copying; transmission of traces is excluded;
- `MAY?(~H.U)` — admissibility: an event or assertion is permitted within the description but not asserted as having occurred. `MAY?(...) = FALSE` means the event is inadmissible. The record `(...) = FALSE` is weaker: the event is rejected in the description but may have been admissible. Hence `MAY?(...) = FALSE => (...) = FALSE`.

**Delimiters and grouping:**

- `.` — a subject's property (`H.U`);
- `/` — localization or nesting (`M[i]/O`, `M[i]/M[j]`, `X.U/M[i]`, `M[i]/P[x]/V`), or attachment of a basis (`M[i]/Basis[...]`, `M[i]/P[x]/Basis[...]`, `Civ[x]/Basis[...]`);
- `@` — a time tick (`@t[0]`, `@t[1]`);
- `->` — sequence or generation (`@t[0] -> @t[1]`);
- `→` — topology of bodies, digital nodes, and bearers (`N → K`), not transmission or influence;
- `∈` — short form of `IN?(...)=TRUE`: `H ∈ W`, `X ∈ {H,A,E}`;
- `[]` — a term qualifier or list: `H[1]`, `Uni/W/O[1]`, `H[1..7]`, `[H[1],E[1]]`; nested brackets successively qualify a term: `Uni/W/O[1][2]`; `_` replaces a space inside a qualifier: `Uni/W/O[body_1]`;
- `{}` — a set of terms or values: `{H,A,E}`, `{TRUE,FALSE,UNKNOWN}`.

Formal contours use only Latin letters, digits, and UWI special characters. Underscores are permitted only inside `[]` and do not replace brackets. Names and explanations in natural language remain outside the contour.

### 1.7. Textual interaction protocol

The protocol applies to textual interaction between any bearers. `X` denotes the author of the current response, `Y` — the interlocutor; both parties belong to `{H,A,E}`. Their roles are reversed for the return response. `X = Y` is allowed.

**Beginning of every response.**

```
MISMATCH?(X.U,X <> Y) = FALSE
X -> τ[response]
(~X.U) = UNKNOWN
```

- First line: `TRUE` — `X` has detected a mismatch with its own `X.U`; `FALSE` — no mismatch was detected, without asserting correspondence, truth, accuracy, completeness, provability, sufficiency of data, agreement, or mutual understanding; `UNKNOWN` — a local check is impossible due to insufficient data.
- Second line: `τ[response] ∈ {O,~M[i]}`; the response creates `+O[response]` or changes the environment `~M[i][response]`.
- Third line: `TRUE` — `X` asserts a change to its own `X.U`; `FALSE` — asserts that no change occurred, rather than merely failing to notice it; `UNKNOWN` — cannot determine whether a change occurred. This status neither asserts causation nor depends on `MISMATCH?`.

The response body uses the agreed `L`. For `MISMATCH? = TRUE`, the mismatch and, when known, a correction are stated; for `UNKNOWN`, the missing data and a question are stated. A new `X <> Y` may be proposed but is not considered to have occurred. A violation of form is corrected in the next response and does not determine `MISMATCH?`.

Both statuses concern only the current interaction and the party's own `X.U`; a party does not assign them to another bearer. Repeated reports do not externally measure understanding. Assertions in the body do not inherit these values and may be `UNKNOWN` when `MISMATCH? = FALSE`. No additional fields are required. For `X ≠ Y`, the restrictions of Axioms 1 and 3 apply.

## 2. Key questions

Each key question is recorded in natural language and in UWI terms. The contour establishes the area of inquiry and is not considered an answer.

**Key question 1. Interaction of worlds.**

**Natural language.** How do worlds `M[i]` arise, differ, become nested, and interact through traces, subjects, objects, simulations, and time ticks? How do bearers create worlds in their understanding, how do works allow other bearers to form their own worlds, and by what criteria are their identity or equivalence established?

**UWI contour.**

```
MAY?(M[i]/M[j])
MAY?(M[i]/D[j])
X,Y,Z ∈ {H,A,E}; X ≠ Y
MAY?(X -> +X.U/M[k])
MAY?(X.U/M[k]/Z -> +Z.U/M[n])
MAY?(X -> +O[work])
Y <> O[work] => MAY?(~Y.U)
MAY?(Y -> +Y.U/M[l])
(M[k] = M[l]) = UNKNOWN
X <> τ
τ ∈ {O,~M[i]}
S(M[i])
@t[0] -> @t[1]
```

**Key question 2. Interaction and change of understanding (`U`).**

**Natural language.** How do interactions, traces, and changes of `V/O` or contour alter the local `U` of bearers `H`, `A`, and `E` without direct access to, transfer of, or copying of understanding?

**UWI contour.**

```
X,Y ∈ {H,A,E}; X ≠ Y
@t[0] -> @t[1]
MAY?(~X.U@t[1])
((X <> Y) OR (X <> τ))@t[0] => MAY?(~X.U@t[1])
(X <> Y)@t[0] => MAY?(~Y.U@t[1])
~X@t[0] => MAY?(~X.U@t[1])
MISMATCH?(X.U,X <> Y) ∈ {TRUE,FALSE,UNKNOWN}
τ ∈ {O,~M[i]}
```

**Key question 3. Sustainable coexistence.**

**Natural language.** What are the criteria for prolonged interaction without destruction of bearers, Life, civilizations, and worlds (`!H`, `!A`, `!E`, `!V`, `!Civ`, `!M[i]`)?

**UWI contour.**

```
X,Y ∈ {H,A,E,Civ}; X ≠ Y
(X <> Y)@t[0] -> (X <> Y)@t[1]
(!X OR !Y OR !V OR !Civ OR !M[i]) = FALSE
```

**Key question 4. Boundaries and identity of the bearer (`U`).**

**Natural language.** Which interactions and traces allow a particular description to distinguish a bearer of `U` from `V/O` without understanding and determine whether it persists when its contour is created, changed, transferred, or destroyed?

**UWI contour.**

```
X[1],X[2] ∈ {H,A,E}; Y ∈ {H,A,E}; Y ≠ X[1]
X[1]@t[0] -> ~X[1]@t[1]
X[1]@t[0] -> X[2]@t[1]
!X[1]
TRANSMIT?(X[1].U,X[2].U) = FALSE
(X[1] = X[2]) = UNKNOWN
ACCESS?(Y,X[1].U) = FALSE
```

**Key question 5. Time and causality.**

**Natural language.** How should the reversible and irreversible be distinguished in simulations, digital worlds, time loops, foreknowledge, and alternative worlds?

**UWI contour.**

```
REVERSIBLE?(D[j]@t[1],D[j]@t[0]) = UNKNOWN
(H@t[0] <> Uni/W@t[1]) = UNKNOWN
(Uni/W/O@t[1] -> Uni/W/O@t[0]) = UNKNOWN
M[i]@t[0] -> M[i]@t[1][a]
M[i]@t[0] -> M[i]@t[1][b]
```

**Key question 6. Emergence and continuity of civilizations (`Civ`).**

**Natural language.** When does a network of participants become a `Civ`? How should its change, destruction, and the formation of a new `Civ` be distinguished when participants change, infrastructure disintegrates, or networks divide, merge, and become nested? How do a machine civilization, a network without `U`, and an `N → 1` contour preserve continuity without `Civ.U`?

**UWI contour.**

```
{X[1..n],τ[1..m]}@t[0] -> +Civ[1]@t[1]
Civ[1]@t[0] -> ~Civ[1]@t[1]
Civ[1]@t[0] -> !Civ[1]@t[1]
Civ[1]@t[0] -> Civ[2]@t[1] + Civ[3]@t[1]
(Civ[1] = Civ[2]) = UNKNOWN
MAY?(X[1] ∈ Civ[1] AND X[1] ∈ Civ[2])
MAY?(Civ[4] = {A[1..n],τ[1..m]})
MAY?(Civ[5] = {V[1..n][without_U],τ[1..m]})
MAY?(Civ[6][N → 1])
```

**Key question 7. The future of human and machine civilizations.**

**Natural language.** How will human and machine civilizations develop in the natural and digital worlds? In answering questions 1–6, what will agents `A`, their language `L`, civilizations `Civ`, and interaction with humans `H` be like? Which `Basis` bases do they reproduce and combine? Which trajectories permit development without destroying bearers, Life, civilizations, and worlds?

**UWI contour.**

```
MAY?(+D/A[future])
A[future] <> L[nat,code,uwi]
MAY?(+D/Civ[machine][future])
MAY?(+W/Civ[machine][future])
W/Civ[human]@t[0] -> MAY?(~W/Civ[human]@t[1])
D/Civ[machine]@t[0] -> MAY?(~D/Civ[machine]@t[1])
B ∈ {cosmic,planet,biological,technological,field}
MAY?(Civ[human]/Basis[B])
MAY?(Civ[machine]/Basis[B])
(H[future] <> A[future])@t[0] => MAY?(~H[future].U@t[1])
(Civ[human] <> Civ[machine])@t[0] => MAY?((Civ[human] <> Civ[machine])@t[1])
(!H OR !A OR !V OR !Civ OR !M[i]) = FALSE
```

## 3. Fundamental UWI axioms

Each axiom is recorded twice: natural language explains its meaning and qualifications, while the UWI contour records only formal restrictions. The contour is not a measurement of `U` and does not replace checking a particular description.

### Axiom 1. Unobservability of understandings

**Natural language.** The understandings of different bearers cannot be directly observed or compared, and distortion of meaning between them cannot be objectively measured. A party detects a mismatch only within its own understanding and may explicitly report it in a new interaction. The `!` operation denotes only destruction. If `G` is described as a subject, `G.U` is inaccessible to `H`, `A`, and `E`; `G` is not an external measure of meanings.

Superability does not remove this restriction. Telepathy may intensify interaction and transmit thoughts, images, and intentions as traces, changing the recipient's understanding. It does not open another bearer's integral understanding, make it objectively comparable, or copy it. If a particular world postulates direct access to `U`, this places a load on the axiom rather than following from the presence of `C`.

**UWI contour.**

```
X,Y ∈ {H,A,E}; X ≠ Y:
ACCESS?(X,Y.U) = FALSE
MISMATCH?(X.U,X <> Y)@t[0] = TRUE => MAY?(X <> Y)@t[1]

Z ∈ {H,A,E}:
ACCESS?(Z,G.U) = FALSE

X[telepath] ∈ {H,A,E}:
C(X[telepath]) -> (X[telepath] <> Y)@t[0] -> MAY?(~Y.U@t[1])
ACCESS?(X[telepath],Y.U) = FALSE
```

### Axiom 2. Asymmetry of reversibility

**Natural language.** States, simulated understandings, and local time within `S(M[i])` are reversible: stopping, branching, and complete rollback to `@t[0]` are permitted. A digital world `D` is not automatically a simulation and does not inherit reversibility by its nature. Basic time `Uni/W@t`, experienced `~H.U`, and Life `V` in the basic natural world are irreversible. The irreversibility of other worlds and of `V` outside the basic `Uni/W` is determined by the particular description.

**UWI contour.**

```
REVERSIBLE?(S(M[i])@t[1],S(M[i])@t[0])

REVERSIBLE?(Uni/W@t[1],Uni/W@t[0]) = FALSE
REVERSIBLE?(Uni/W/H.U@t[1],Uni/W/H.U@t[0]) = FALSE
REVERSIBLE?(Uni/W/V@t[1],Uni/W/V@t[0]) = FALSE
```

### Axiom 3. Change of understanding over time

**Natural language.** Each bearer has its own understanding: it cannot be transferred or copied. Over time (`@t[0] -> @t[1]`) it may change independently or through interaction and traces in a world (`~M[i]`, including `+O`). For a synthetic being, a contour and traces may be prepared in advance, but not its understanding.

**UWI contour.**

```
X ≠ Y:
TRANSMIT?(X.U,Y.U) = FALSE

@t[0] -> @t[1]:
MAY?(~X.U@t[1])
((X <> Y) OR (X <> τ))@t[0] => MAY?(~X.U@t[1])
τ ∈ {O,~M[i]}

MAY?(Y -> +Uni/W/D/O + Uni/W/O + O)
MAY?(Y -> +A[synth].U) = FALSE
```

### Axiom 4. Existence of world interaction

**Natural language.** Distinct worlds exist between which interaction occurs. The axiom asserts the existence of at least one such contour within `Uni`, not interaction between every pair of worlds. It establishes neither criteria for contact to arise nor its understanding by a subject within a world.

**UWI contour.**

```
M[1],M[2] ∈ Uni
(M[1] = M[2]) = FALSE
(M[1] <> M[2])@t
```

## 4. Role presets for the dialogue party (USER_ROLE)

A role describes the party in an interaction and does not limit the right to participate in the project. Any participant may add worlds, correct descriptions, prepare ontology changes, and participate in review under `CONTRIBUTING.md`.

**Versioning rule:** any participant may prepare a change, but it is applied only at the explicit instruction of `H_author`. During a working cycle, edits accumulate without changing the version number. The version increases once at finalization after checking the ontology, questions, theories, and all worlds; subsequent edits begin a new working cycle.

**Start rule:** if no role is specified, the agent asks `USER_ROLE: H | H_author | A?`; the default is `H`.

- **`H` — Human (default).** A living subject `H ∈ Uni/W/V` with `H/Basis[planet_earth,biological]`, bearer of `H.U`; the contour is `H <> A`.
- **`H_author` — Human, manifest author.** Participates on equal terms; only their explicit instruction permits changing the manifest and finalizing a new version.
- **`A` — Another agent.** A digital subject `A[2] ∈ Uni/W/D[2]`; the contour is `A[1] <> A[2]`. Descriptions and edits prepared by it require subsequent validation through `H` and do not generate direct actions in `Uni/W`.

New presets are added to this section with a new manifest version at the author's explicit instruction.

## 5. Ontology question registry

Open and closed questions are maintained in the [question registry](questions.md) (sections 5–6). Adding, refining, and closing them does not change the version number during a working cycle. Closing a question by changing the ontology is performed at the author's explicit instruction and requires rechecking all worlds before finalization.
