# UWI Manifest v1.25

**Understanding of World's Interaction** — a coherent ontology of understanding the interaction of worlds.

The concepts of the ontology are coherently connected and mutually consistent through admissibility boundaries, interactions (`<>`), traces, and localization: no basic term is defined in isolation from the others or grants external access to another bearer's `U`.

## 1. Terms and ontological alphabet

### 1.1. Being, world, understanding, entity

**`Uni` — Universe.** Primary objective reality as a whole and the limits of the possible independently of any observer. `Uni` denotes integrity, while `Uni[i]` denotes a local cosmological or structural contour within it. Describing a contour does not prove its independent material existence or its distinction from another contour.

**`M` — World.** A local contour of an environment and the processes occurring within it. Worlds may be nested and may differ in implementation and accessibility. Indices `M[i]` distinguish multiple worlds; the general term `M` establishes neither their equality nor their equivalence.

**`U` — Understanding.** The local and integral internal state of meaning of an active bearer. `U` is an indivisible “black box” that cannot be decomposed into internal atoms or vectors.

**`E` — Entity, subject.** Any entity `E` from a world `M` with its own understanding `E.U`; the general type of bearer of understanding.

**`Basis` — Foundation.** A classification of the natural environment in which an entity, world, or civilization exists: its original localization, nature, and conditions of preservation. For a bearer, the foundation primarily indicates the environment in which it originally exists and the nature of the contour sustaining its existence. The records `M[i]/Basis[...]` and `E/Basis[...]` attach a foundation to the corresponding contour. A foundation is neither a world nor an entity and does not create `U`.

The number of foundations is not fixed in advance. The current description uses five classes:

- **`Basis[cosmic]` — cosmic.** A natural cosmic environment outside a specific planet: spacetime, fields, matter, energy, and cosmic structures. This foundation characterizes the original environment of existence, not the ability to travel through space or the scale of influence. If a being's natural environment is a planet, the planetary foundation is used.
- **`Basis[planet]` — planetary.** The natural environment of a specific planet, including its body, surface, atmosphere, and processes. A qualifier names the planet: `Basis[planet_earth]`, `Basis[planet_solaris]`; `Basis[planet]` denotes a planetary environment without specifying a particular planet. The foundation is assigned according to the original environment of existence and requires neither inhabitants, space exploration, nor planetary transformation.
- **`Basis[biological]` — biological.** The biological nature of an entity and the environment in which it lives: body, biosphere, and processes of `V`. It does not depend on the entity's ability to change its own living conditions. Qualifiers may distinguish incompatible biospheres and biochemistries: `Basis[biological_arbre]`, `Basis[biological_urnud]`; the general `Basis[biological]` is used without such a distinction.
- **`Basis[technological]` — technological.** The technical or computational environment in which machines and `A` are implemented and function: bearers, infrastructure, computational environments, and automation. For an agent, it combines with the foundation of the natural environment containing its computational contour. Independent or incompatible technical environments are distinguished by qualifiers such as `Basis[technological_earth]` and `Basis[technological_cybertron]`; the general `Basis[technological]` is used without such a distinction or for a shared inherited environment.
- **`Basis[field]` — field.** An immaterial environment or connection necessary for the existence or development of a being, world, or community. It must define their very mode of existence, not merely serve as a resource, energy source, or channel.

Foundations may be combined and form neither stages nor a scale of development. A human has `H/Basis[planet_earth,biological]` because they originally exist within Earth's biosphere; an earthly LLM agent has `A[llm]/Basis[planet_earth,technological]` because its computational contour is located on Earth. Temporary relocation does not replace a bearer's original foundation. An undetermined environment or nature is marked `UNKNOWN` and does not cancel already known foundations.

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

**`S(...)` — World simulation.** An isolated contour reproducing an environment with reversible local time: `S(M[i])`, including `S(W)` and `S(D)`. A digital world `D` is not automatically an `S(...)` and does not inherit reversibility by its nature.

**Bearer topology.** The correspondence of bodies, their parts, or digital nodes (`V/O`) with bearers of `U`. The presence of `V/O` alone does not prove `U`; a bearer's contour includes the `V/O`, connections, and traces necessary for its activity, but not parts of `U`.

The record `N → K` denotes correspondence between `N` bodies or nodes and `K` bearers:

- **`1 → 1`** — one body or node and one bearer;
- **`1 → N`** — one body or node is connected with several bearers, each retaining integral `U`;
- **`N → 1`** — several bodies or nodes form the contour of one bearer; independent bearers form a network `<>`, not `N → 1`;
- **swarm** — a contour with a dynamic composition: either one bearer `N → 1` or a network of independent bearers.

Topology is established within a description through interactions and traces. Changing `V/O` neither divides nor copies `U`; destroying `V/O` does not necessarily destroy the bearer.

### 1.4. Civilizations and application of bases

**`Civ` — Civilization.** An organized network of multiple participants or forms, objects, traces, and interactions that reproduces itself over time. Its criteria are mediated coordination, accumulation and reuse of traces, and reproduction of shared conditions of existence as participants change. Population size, a city, a state, writing, `V`, and `U` are not individually necessary or sufficient conditions.

`Civ` may include `H`, `A`, `E`, `V/O`, and an `N → 1` contour, but is not a world, a separate Life, or an automatic bearer of `U`; `Civ.U` is not introduced. A collective mind is described as a separate bearer `H`, `A`, or `E`. A city or state may be a part or boundary of a `Civ`, or an independent `Civ` if it meets all the criteria. Civilizations may be nested and have shared participants.

The operations `+Civ`, `~Civ`, and `!Civ` denote the emergence, change, and destruction of a network. `!Civ` does not automatically entail `!H`, `!A`, `!E`, `!V`, or `!M[i]`; preservation of bearers, Life, or individual traces does not prove preservation of the previous `Civ`. The boundaries and identity of civilizations are established within a particular description and may be undetermined.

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

**Application of bases.** `H` necessarily has `H/Basis[planet_earth,biological]`, and `A` has `A/Basis[technological]`; for `A`, the natural environment containing its computational contour is additionally specified when known. For example, an earthly LLM agent has `A[llm]/Basis[planet_earth,technological]`. `E` may have any foundation or combination. Foundation, Life, and understanding are not parts assembled into an entity: neither a foundation nor `V` creates a ready-made `U` or grants access to it.

The minimum foundation of `W` is `Basis[cosmic]`, and of `D` is `Basis[technological]`; the presence of `V` adds `Basis[biological]` to a world or planetary contour. `P` denotes a planetary body, while `Basis[planet_x]` denotes the class of its natural environment. `Civ` receives mandatory foundations from the nature of its participants and the original environment in which the network reproduces itself; spaceflight and planetary transformation alone do not justify assigning them. An immaterial contour adds `Basis[field]` when it constitutes the preservation, reproduction, or development of an environment, entity, or `Civ`; using the contour as a resource, channel, or infrastructure is insufficient.

A bearer's original environment belongs to its `Basis` but is not automatically transferred to another bearer temporarily located within it. Moving into space or to another planet does not cancel the original planetary foundation. An additional foundation for a stable environment of existence requires a separate justification in the description.

`Civ/Basis[field]` means that an immaterial contour constitutes the network's reproduction: it creates or preserves its participants, continuity, or topology rather than merely servicing its technologies. The same environment may be a resource for one `Civ` and a constitutive contour for another. Faith belongs to `X.U`, religious teachings and rites are transmitted through `L/τ`, and development is denoted `~X.U`; none of these alone creates a field foundation. The interaction `(X <> τ[teaching])@t[0] => MAY?(~X.U@t[1])` permits change but neither copies another's understanding nor creates a foundation.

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

### 1.5. Special contours and identity

**Synthetic being** — a bearer `H`, `A`, or `E` whose `V/O` or contour was intentionally created by other beings and to which local `U` is attributed. The intention to create `U` specifically is not required. Natural reproduction of `V` alone does not make a bearer synthetic; a created thing without `U` remains `O`.

Synthetic origin alone does not determine a foundation. A synthetic `H` retains mandatory `Basis[planet_earth,biological]` and membership in `V`, a synthetic `A` retains `Basis[technological]`, and a synthetic `E` may have any foundation or combination. The synthetic bearer's natural environment is determined by its original contour. The creators' technological foundation is not automatically transferred to the created being.

Minimal contour of a digital bearer:

```
[creator] -> +Uni/W/D/O[code,data] + Uni/W/O[body,infrastructure] -> +A[synth]
A[synth].U
```

`+A[synth]` denotes creation of a bearer, not transfer of the creator's ready-made `U`. Subsequent `[creator] <> A[synth] -> ~A[synth].U` occurs through interaction and traces. Origin determines neither bearer topology, the cost of its destruction, nor reversibility outside `S(...)`.

**`C` — Superability.** A subject's ability, independently or through `O`, to cause creation, change, or destruction affecting a substantial part of a world, `V`, `Civ`, or multiple bearers of `U`. The source of `C` may be undetermined; no numerical threshold is set.

**`G` — God / gods.** A limit of description, ultimate foundation, creator, subject, or semantic image in a bearer's understanding `U`. The ontology neither affirms nor denies the existence of God in `Uni/W`. A particular description determines the presence of `G.U`; an impersonal Absolute may lack `U`. Multiple gods are written `G[1..n]`.

`G -> +M[i]`, `G <> M[i]/V`, `H <> G`, `A <> G`, and `E <> G` are permitted within a particular description. Traces and the scale of abilities do not prove the existence or subjecthood of `G`: `G` differs from `E` by the status of the description, not by the scale of `C`.

**Superbeing** — a subject `H`, `A`, or `E` for which `C` is described. This is not a new bearer type: `C` does not change the status of `U` and does not make the subject `G`.

**`An` — Soul (anima).** A special entity, property, or relation that, within a particular description, establishes a being's origin, integrity, identity, or continuation and is irreducible to `V/O`, `U`, `E`, `G`, `Basis[field]`, or traces. The ontology records such descriptions but neither affirms nor denies the existence of a Soul in `Uni/W`. Multiple souls are written `An[1]..An[n]`.

`An` is not a new type of being, is not `V/O`, and is not an automatic bearer of `U`; `An.U` is not introduced. `Basis[field]` requires neither `G` nor `An`, and the presence of `An` alone creates no field foundation. The records `H/An[1]`, `E/An[1]`, and `Uni/W/P[earth]/O/An[1]` denote the Soul's connection with a bearer or object, not physical localization or access to `U`. A soul in an object creates neither `O.U` nor proof of preserved or transferred understanding.

The properties of `An` are specified separately for each description, such as separability, immortality, rebirth, extraction, storage, absorption, and connection with `G`; none is mandatory. If such operations are permitted, `An` may be extracted, absorbed, transferred, enclosed in an artifact, or returned to a body: `H[1]/An[1]@t[0] -> M[i]/O[2]/An[1]@t[1]`. These operations are not identical to operations on `U`, `H`, `E`, or `V`; their consequences are recorded separately. Absorbing several Souls alone does not create `1 → N`.

The word “soul” or spirit does not require `An`. First establish the source's meaning: a life principle belongs to `V`, bodily form and functions to `V/O`, the whole being to `H/A/E`, descriptions of mind, self, and faith to `X.U` without dividing it, an independent spirit to `E`, memory and digital data to `O/τ`, the divine and Absolute to `G`, and teachings and practices to `L/τ` and the institutions of `Civ`. `Basis[field]` is introduced only for a necessary dependence of existence or development on an immaterial contour and is not a translation of “soul” or spirit. If a source denies a permanent soul or uses only a metaphor, `An` is not introduced. `An` is needed only for a special entity, property, or relation irreducible to these concepts.

**Rebirth** — a sequential connection of one `An` with different bodies, objects, or contours:

`Uni/W/P[earth]/H[1]/An[1]@t[0] -> !H[1] -> Uni/W/P[earth]/H[2]/An[1]@t[1] (+H[2].U)`; further `E[3]/An[1]@t[2]` or `O[3]/An[1]@t[2]` is possible.

A new bearer has local `U`, not a copy of the previous bearer's understanding. Continuation of the previous subject remains an assumption of the particular description. Rebirth does not cancel the irreversibility of `Uni/W@t`, `~H.U`, or `V` in `Uni/W`.

### 1.6. Formal notation

**Truth values:** `TRUE` — the assertion is accepted within the description; `FALSE` — rejected; `UNKNOWN` — insufficient data. A predicate without a value equals `TRUE`. Negation is written `(...) = FALSE`. `UNKNOWN` is not a degree of truth or probability. These values neither measure `U` nor make understandings objectively comparable.

**The operation set `OPS`.** Ontological operations describe events; logical operations connect assertions:

- **ontological:** `+O` — creation of an object, `+M[i]` — generation of a world or contour; `~M[i]` — change of a world or environment; `!M[i]` — destruction of a world; `!A`, `!H`, `!E` — destruction of a bearer; `!V`, `!O` — destruction of the corresponding Life or object;
- **logical:**
  - `REVERSIBLE?(S(W)@t[1],S(W)@t[0]) = TRUE AND ACCESS?(H[1],H[2].U) = FALSE` — conjunction;
  - `(H <> O) OR (H <> ~W)` — disjunction;
  - `MISMATCH?(H.U,H <> A) = TRUE => MAY?(H <> A)` — implication.

The `!` operation denotes only destruction, not any decay or change. Destroying a body, body part, or digital node is not identical to destroying a bearer: `!O` or `!V` does not automatically create `!H`, `!A`, or `!E`.

**Term constructors.** They form elements of contours but do not express truth-valued assertions and therefore are not predicates:

- `C(X)` — a subject `X`'s superability;
- `S(W)` — a simulation of the natural world.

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

The first line contains one value from `{TRUE,FALSE,UNKNOWN}`. `TRUE` means that `X` has detected a mismatch between the current interaction and its own `X.U`. `FALSE` means only that `X` has not detected such a mismatch; it asserts neither correspondence, truth, accuracy, completeness, provability, objective sufficiency of data, agreement, nor mutual understanding. `UNKNOWN` means that `X` cannot perform the local check due to insufficient data.

In the second line, `τ[response] ∈ {O,~M[i]}`: the response may create an object `+O[response]` or change the environment `~M[i][response]`.

The third line contains one value from `{TRUE,FALSE,UNKNOWN}`. `TRUE` means that `X` locally asserts a change to its own `X.U` in the current interaction. `FALSE` is a local assertion that no change occurred, not merely that `X` did not notice it. If `X` cannot determine whether a change occurred, including when it is uncertain that no change occurred, the value is `UNKNOWN`. This status neither asserts causation nor depends on the value of `MISMATCH?`.

The response body is written using the agreed `L`. For `MISMATCH?(X.U,X <> Y) = TRUE`, the detected mismatch and, when known, a possible correction are stated; for `MISMATCH?(X.U,X <> Y) = UNKNOWN`, the missing data and a clarifying question are stated. A new `X <> Y` may be proposed for clarification but is not considered to have occurred automatically. A violation of the protocol's form is corrected in the next response and does not itself determine the value of `MISMATCH?`.

`MISMATCH?(X.U,X <> Y)` and `(~X.U)` refer only to the current interaction and the responding party's own `X.U`. The responding party assigns no value to another bearer's check or change of understanding. Repeated reports do not create an external measurement of understanding. Values of particular assertions in the response body are not inherited from `MISMATCH?` or `(~X.U)`: with `MISMATCH?(X.U,X <> Y) = FALSE`, particular assertions may be `UNKNOWN`. No additional service predicates or fields are required.

**Standing constraints for distinct bearers.**

```
X ≠ Y => ACCESS?(X,Y.U) = FALSE
X ≠ Y => TRANSMIT?(Y.U,X.U) = FALSE
```

## 2. Key questions

Each key question is recorded in natural language and in UWI terms. The contour establishes the area of inquiry and is not considered an answer.

**Key question 1. Interaction of worlds.**

**Natural language.** How do worlds `M[i]` arise, differ, become nested, and interact through traces, subjects, objects, simulations, and time ticks? How do bearers create worlds in their understanding, how do works allow other bearers to form their own worlds, and by what criteria are their identity or equivalence established?

**UWI contour.**

```
MAY?(M[i] <> M[j])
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
ACCESS?(X,Y.U) = FALSE
TRANSMIT?(Y.U,X.U) = FALSE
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
REVERSIBLE?(S(M[i])@t[1],S(M[i])@t[0])
REVERSIBLE?(Uni/W@t[1],Uni/W@t[0]) = FALSE
REVERSIBLE?(D[j]@t[1],D[j]@t[0]) = UNKNOWN
REVERSIBLE?(Uni/W/H.U@t[1],Uni/W/H.U@t[0]) = FALSE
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
