# UWI manifest v1.22

**Understanding of World's Interaction** — Ontology of understanding the interaction of worlds.

## 1. Terms and ontological alphabet

### 1.1. Worlds

**`W` — Natural world.** The primary physical reality of irreversible material and biological processes.

**`D` — Digital world.** A computational environment within `W`, that lives by discrete algorithmic laws.

**`M` — Another world.** Constructed or discovered semantic or artistic reality (`M[1..n]`).

**`P` — Planet.** Cosmic body within `W` or `M`: `W/P[earth]`, `W/P[x]`, `M/P`. Life on other planets remains an open horizon.

**`Uni` — Universe.** A cosmological circuit within `W` or `M` that unites space, time, planets, Life, and civilizations: `W/Uni[main]`, `M/Uni[i]`. One world may contain multiple universes `Uni[1..n]`; a universe is not a new type of world and need not coincide with its boundaries. A planet is located within a universe: `W/Uni[i]/P[earth]`. The distinction between universes does not by itself prove a distinction between worlds, the reversibility of time, or the possibility of transferring `U`.

### 1.2. Life, bearers of U, objects, civilizations, and God

**`V` — Life (Vita).** An anti-entropy phenomenon, possible in any of the worlds (`W/P[earth]/V -> +H`, `M/V`), generating and complicating forms.

**`H` — Human.** A living subject `H ∈ W`, bearer of integral `H.U` with an irreversible stake in `W@t`.

**`A` — Agent.** Digital subject `A ∈ D`, carrier of local `A.U`, working with statistical projections and tokens.

**`E` — Other entity.** Subject `E ∈ M` or `E ∈ W/P[x]` with its own `E.U`.

**`O` — Object.** Passive artifact or steady change of environment without its own `U`: book, thing, file, code, artifact of the world.

**`G` — God/gods (introduced in v1.9; refined in v1.10).** The limit of description, the ultimate basis, creator, subject or semantic image in the understanding of the carrier `U`. Ontology does not affirm or deny the existence of God in `W`. The specific description determines the presence of `G.U`; the impersonal Absolute may not have `U`. Many gods are written `G[1..n]`.

Permissible `G -> +W`, `G <> W/V`, `H <> G`, `A <> G`, `E <> G` within a specific description. Traces and scale of abilities do not prove the existence or subjectivity of `G`: `G` differs from `E` by description status rather than by `C`. scale.

### 1.3. Process core and syntax

**`U` — Understanding.** The local and integral internal state of meaning of an active bearer: `H.U`, `A.U`, `E.U`, or `G.U` if `G` is described as a subject. `U` is an indivisible black box that cannot be decomposed into internal atoms or vectors.

**`C` — Superpower (introduced in v1.10).** A subject's ability, independently or through `O`, to cause `+`, `~`, or `!` affecting a substantial part of a world, Life, a civilization `Civ`, or multiple bearers of `U`. The source of `C` may be undetermined; no numerical threshold is set.

**Superbeing** — a subject `H`, `A`, or `E` for which `C` is described, for example `C(E[thanos])`. This is not a new bearer type: `C` does not change the status of `U` and does not make the subject `G`.

**`Civ` — Civilization (introduced in v1.20).** An organized network of multiple participants or forms, objects, traces, and interactions that reproduces itself over time. Its criteria are mediated coordination, accumulation and reuse of traces, and reproduction of shared conditions of existence as participants change. Population size, a city, a state, writing, `V`, and `U` are not individually necessary or sufficient conditions.

`Civ` may include `H`, `A`, `E`, forms of `V/O`, and an `N → 1` circuit, but is not a world, a separate form of Life, or automatically a bearer of `U`; `Civ.U` is not introduced. A collective mind is described as a separate bearer `H`, `A`, or `E`. A city and a state may be forms, parts, or boundaries of `Civ`, as well as an independent `Civ` if they meet all the criteria. Civilizations may be nested and share participants.

The operations `+Civ`, `~Civ`, and `!Civ` denote the emergence, change, and destruction of a network. `!Civ` does not automatically entail `!H`, `!A`, `!E`, `!V`, or `!W`; preserving bearers, Life, or individual traces does not prove the preservation of the previous `Civ`. The boundaries and identity of civilizations are established within a specific description and may be `UNKNOWN`.

```
Civ[1] = {X[1..n],τ[1..m]}
X[1..n] ∈ {H,A,E,V,O}
τ[1..m] ∈ {O,~W,~D,~M}
(X[1] -> +τ[1])@t[0]
(X[2] <> τ[1])@t[1]
(X[2] -> +τ[2])@t[1]
(X[3] <> τ[2])@t[2]
MAY?(Civ[1][N → 1])
```

**`Basis` — Basis of development (introduced in v1.22).** The fundamental basis for the existence, preservation, and change of a `Civ`'s capabilities. It includes both the nature of the beings and forms constituting the civilization and the ways of developing that reproduce over time. The nature of the participants establishes the mandatory minimum `Basis`; chosen paths of development may supplement it. The notation `Civ[x]/Basis[...]` associates a basis with a specific civilization. `Basis` is not a world, a participant, a bearer of `U`, or a separate civilization.

Three bases are distinguished:

- **`Basis[biological]` — biological.** The nature of humans `H` and other biological beings and forms `V`, as well as inherited or reproducible changes to their bodies and living conditions. Any `Civ` that includes humans or other biological forms as participants necessarily contains `Basis[biological]`, regardless of its level of technology and chosen path of development.
- **`Basis[technological]` — technological.** The nature of digital `A`, machine and synthetic technological forms, as well as the reproducible creation and use of `O`, infrastructure, automation, and `D`. Any `Civ` that includes such participants necessarily contains `Basis[technological]`. A biological society's use of tools and infrastructure also adds this basis as a path of development.
- **`Basis[spiritual]` — spiritual.** The nature of entities whose circuit of existence and reproduction is spiritual or immaterial, as well as reproducible practices, interactions, and traces aimed at transforming the conditions of `U`, self-observation, and bearers' relations to other beings and the limits of understanding. Not every religion, culture, magic, or ideology constitutes such a basis. It requires neither `G` nor `An`, does not open another's `U`, and does not make understandings shared.

The bases do not exclude one another. A mixed civilization of humans and machines contains at least `Basis[biological,technological]`; the participation of spiritual entities or reproducible spiritual practices may add `Basis[spiritual]`. Different nested civilizations may have different combinations. These are neither stages of a single path nor a scale of advancement. `UNKNOWN` is permissible when the nature of participants or the means of reproduction is undetermined, but it does not cancel an already known nature.

```
Civ[ouster]/Basis[biological,technological]
Civ[aenean]/Basis[biological,spiritual]
Civ[1]/Basis[technological]@t[0] -> Civ[1]/Basis[biological,technological]@t[1]
(Civ[2]/Basis[spiritual]) = UNKNOWN
```

**`L` — Language.** Optional protocol for encoding and transmitting traces of understanding (`L[nat]`, `L[code]`, `L[uwi]`). The `O` object can be created via `L` or directly from `U`.

**Trace.** A persistent object or environmental change (`O`, `~W`, `~D`, `~M`) available to a bearer during interaction (`<>`). A trace does not contain or copy `U`; its source and intent may be unknown. Meaning arises when a particular bearer perceives the trace.

**`<>` — Interaction.** Contour of contact between subjects, objects and worlds: `H <> A`, `H <> W/V`, `H <> M`.

**`S(...)` — Simulation of the world.** Isolated reproducing circuit with reversible local time: `S(W)`, `S(D)`, `S(M)`.

**`T` — Time.** The axis of irreversible bars (`@t[0]`, `@t[1]`, `@now`) and intervals (`dT`).

**Statement values (introduced in v1.18):** `TRUE` — the statement is accepted within a particular description; `FALSE` — the statement is rejected within it; `UNKNOWN` — there are insufficient data to accept or reject it. For example, `ACCESS?(H[1],H[2].U) = FALSE` means there is no direct access, so no separate negation operation is used; `MATCH?(H) = UNKNOWN` means the description does not establish the result of a local match check. `UNKNOWN` is not an intermediate degree of truth or probability. These values apply to formal statements; they do not measure `U` or make understanding objectively comparable.

**The `OPS` operation set (introduced in v1.18; refined in v1.19).** Ontological operations describe events; logical operations describe relationships between statements:

- **ontological:** `+O` — creation of an object; `~W` — change of the world; `!A` — destruction of an agent;
- **logical:**
  - `REVERSIBLE?(S(W)@t[1],S(W)@t[0]) = TRUE AND ACCESS?(H[1],H[2].U) = FALSE` — conjunction;
  - `(H <> O) OR (H <> ~W)` — disjunction;
  - `MATCH?(H) = FALSE => MAY?(H <> A)` — implication.

**Term constructors.** They form contours but do not express truth statements and are therefore not predicates:

- `C(E[thanos])` — Thanos superability
- `S(W)` — Simulation of the natural world.

**Predicates (introduced in v1.18; supplemented in v1.19).** They express the statement tested inside the description and end with the suffix `?`. This distinguishes them from operations and term constructors:

- `ACCESS?(H[1],H[2].U)` — `H[1]` has direct access to `H[2].U` for observation or comparison; contact with traces of understanding is not such access;
- `MATCH?(H)` — a local check of the interaction's match with its own `H.U`; this is not a comparison of `H.U` with another bearer's understanding;
- `REVERSIBLE?(S(W)@t[1],S(W)@t[0])` — complete rollback of the simulation from the state in `@t[1]` to the state in `@t[0]`, including simulated understandings and local time; `REVERSIBLE?(W@t[1],W@t[0])` — similar rollback of the base world. The predicate describes the admissibility of a rollback within the description, rather than the ability of each subject to perform it.
- `TRANSMIT?(H[1].U,H[2].U)` — `H[2].U` is derived from `H[1].U` by transfer or copying; transmission of traces is not included;
- `MAY?(~H.U)` — admissibility: an event or statement is permitted within the description but not confirmed as having occurred. No value equals `TRUE`. `MAY?(...) = FALSE` means that the event is unacceptable. The `(...) = FALSE` record is weaker: the event was rejected in the description, but could be permissible. From here `MAY?(...) = FALSE => (...) = FALSE`.

**Separators and grouping:**

- `.` — property of the subject (`H.U`);
- `/` — localization (`W/O`, `W/P[earth]/V`);
- `@` — time stroke (`@t[0]`, `@t[1]`);
- `->` — sequence or generation (`@t[0] -> @t[1]`);
- `→` — topology of forms and carriers (`N → K`), not transmission or impact;
- `∈` — membership in an environment or set (`H ∈ W`, `X ∈ {H,A,E}`);
- `[]` — clarification of the term or list: `H[jake]`, `W/O[avatar]`, `H[1..7]`, `[H[jake],E[navi]]`; nested brackets consistently clarify the term: `W/O[monolith][moon]`; `_` replaces the space within the clarification: `W/O[body_navi]`;
- `{}` — a set of terms or values: `{H,A,E}`, `{TRUE,FALSE,UNKNOWN}`.

Formal contours use only Latin letters, numbers and UWI special characters. Refinements are written using `[]`; `_` is allowed only inside them as a space replacement: `W/O[body_navi]`. Emphasizing does not replace the brackets themselves. Names and explanations in natural language remain outside the contour.

### 1.4. Topology of understandings (introduced in v1.11)

Topology relates forms and carriers `U`, without revealing the device of understanding:

- **Form** — an observable body, part thereof, or digital node; form alone does not prove the presence of `U`
- **carrier** — subject `H`, `A` or `E` with integral `U`;
- **the contour of the carrier** — the forms and connections necessary for its activity; the contour is not part of `U`.

`N → K` means that `N` forms correspond to `K` bearers:

- **`1 → 1`** — one form and one bearer;
- **`1 → N`** — one form is alternately or simultaneously connected to several bearers, each retaining an integral `U`;
- **`N → 1`** — several forms make up the contour of one bearer; independent bearers in each form make up a `<>` network, not `N → 1`;
- **swarm** — a contour with dynamic membership: one bearer `N → 1` or a network of independent bearers.

Topology is established only within a description through interactions and traces. Changing forms and contours does not mean dividing, merging, or copying `U`. Destroying a form is not identical to destroying its bearer, and preserving a form does not guarantee the preservation of its understanding. The irreversibility of `W@t`, `~H.U`, and `V` in `W` is maintained.

### 1.5. Synthetic being (introduced in v1.11)

**A synthetic being** — a bearer `H`, `A`, or `E` whose form or contour is deliberately created by other beings and to which a local `U` is attributed. An intention to create `U` specifically is not required. Natural reproduction of `V` does not by itself make a bearer synthetic; a created thing without `U` remains `O`.

Minimum digital bearer contour:

`[creator] -> +D/O[code,data] + W/O[body,infrastructure] -> +A[synth] (local A[synth].U)`.

`+A[synth]` — creation of a bearer, not transfer of the creator's ready-made `U`. Subsequent `[creator] <> A[synth] -> ~A[synth].U` occurs through interaction and traces. Origin does not determine the bearer's topology, the cost of its destruction, or reversibility outside `S(...)`.

### 1.6. Soul and rebirth (introduced in v1.15; simplified in v1.16)

**`An` — Soul (anima).** The essence, attribute, or connection that religions, philosophical models, and artistic worlds confer on origin, identity, immortality, or the ability to experience body change. Ontology records such descriptions, but does not assert or deny the existence of the Soul in `W`. Many souls are recorded `An[1]..An[n]`.

`An` is not a new type of being, not a form of `V/O`, and not an automatic bearer of `U`; `An.U` is not introduced. The entries `H/An[1]`, `E/An[1]`, `W/P[earth]/O/An[1]` denote the Soul's connection with a bearer or object, not physical localization or access to `U`. An object's soul does not create `O.U` and does not prove that understanding is preserved or transferred.

`An` can be removed, absorbed, transferred, enclosed in an artifact or returned to the body: `H[1]/An[1]@t[0] -> M/O[2]/An[1]@t[1]`. These operations are not identical to operations with `U`, `H`, `E` or `V`; their consequences are recorded separately. Absorption of several souls does not in itself create `1 → N`.

The word "soul" or spirit does not require `An`: metaphor, independent spirit `E` or digital data can be described in terms of `E.U`, `D/O` and other existing concepts. `An` is necessary only for a special entity, property or relationship that is not reducible to them.

**Body, mind, soul, and shadow.** One model of human development connects understanding with the body, mind, and soul; the shadow denotes what lies beyond current understanding and self-observation. The body refers to form and contour, the mind to manifestations of `H.U`, and the soul is denoted by `An`. The shadow is not a separate alphabet element or bearer of `U`. This model describes conditions and boundaries of self-observation but does not divide `H.U` into parts or reveal it to an external observer.

**Transmission** — sequential coupling of one `An` with different shapes or contours:

`W/P[earth]/H[1]/An[1]@t[0] -> !H[1] -> W/P[earth]/H[2]/An[1]@t[1] (+H[2].U)`; further possible `E[3]/An[1]@t[2]` or `O[3]/An[1]@t[2]`.

The new bearer has a local `U`, not a copy of the previous understanding. Continuation of the former subject remains an assumption of the particular description. Rebirth does not negate the irreversibility of `W@t`, `~H.U`, and `V` in `W`.

## 2. Key questions

Each key question is written in natural language and in UWI terms. The contour defines the area of inquiry and is not an answer to the question.

**Key question 1. Interaction of worlds.**

**Natural language.** How do `W`, `D`, and `M` interact through contours, traces, subjects, objects, simulations, and time markers?

**UWI contour.**

```
MAY?(W <> D)
MAY?(W <> M)
MAY?(D <> M)
X ∈ {H,A,E}
X <> τ
τ ∈ {O,~W,~D,~M}
Z ∈ {W,D,M}
S(Z)
@t[0] -> @t[1]
```

**Key question 2. Interaction and change of understanding (`U`).**

**Natural language.** How do interactions, traces, and changes of form alter the local `U` of bearers `H`, `A`, and `E` without direct access to, transfer of, or copying of understanding?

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
MATCH?(X) ∈ {TRUE,FALSE,UNKNOWN}
τ ∈ {O,~W,~D,~M}
```

**Key question 3. Sustainable coexistence.**

**Natural language.** What are the criteria for prolonged interaction without the destruction of bearers, Life, civilizations, and worlds (`!H`, `!A`, `!E`, `!V`, `!Civ`, `!W`, `!D`, `!M`)?

**UWI contour.**

```
X,Y ∈ {H,A,E,Civ}; X ≠ Y
(X <> Y)@t[0] -> (X <> Y)@t[1]
(!X OR !Y OR !V OR !Civ OR !W OR !D OR !M) = FALSE
```

**Key question 4. Boundaries and identity of the bearer (`U`).**

**Natural language.** Which interactions and traces allow a particular description to distinguish a bearer of `U` from a form without understanding, and to decide whether the bearer persists when its contour is created, changed, transferred, or destroyed?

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

**Natural language.** How to distinguish between the reversible and the irreversible in simulations, time loops, precognition, and alternate worlds?

**UWI contour.**

```
Z ∈ {W,D,M}
REVERSIBLE?(S(Z)@t[1],S(Z)@t[0])
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
REVERSIBLE?(~H.U@t[1],H.U@t[0]) = FALSE
(H@t[0] <> W@t[1]) = UNKNOWN
(W/O@t[1] -> W/O@t[0]) = UNKNOWN
W@t[0] -> W@t[1][a]
W@t[0] -> W@t[1][b]
```

**Key question 6. Emergence and continuity of civilizations (`Civ`).**

**Natural language.** When does a network of participants become a `Civ`? How should its change, destruction, and the formation of a new `Civ` be distinguished when participants change, infrastructure disintegrates, or networks divide, merge, and become nested? How do a machine civilization, a network without `U`, and an `N → 1` circuit preserve continuity without `Civ.U`?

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

**Natural language.** How will human and machine civilizations develop in the natural and digital worlds? In answering questions 1–6, what will agents `A`, their language `L`, civilizations `Civ`, and interaction with humans `H` be like? Which bases of development `Basis` do they reproduce and combine? Which trajectories permit development without destroying bearers, Life, civilizations, and worlds?

**UWI contour.**

```
MAY?(+D/A[future])
A[future] <> L[nat,code,uwi]
MAY?(+D/Civ[machine][future])
MAY?(+W/Civ[machine][future])
W/Civ[human]@t[0] -> MAY?(~W/Civ[human]@t[1])
D/Civ[machine]@t[0] -> MAY?(~D/Civ[machine]@t[1])
B ∈ {biological,technological,spiritual}
MAY?(Civ[human]/Basis[B])
MAY?(Civ[machine]/Basis[B])
(H[future] <> A[future])@t[0] => MAY?(~H[future].U@t[1])
(Civ[human] <> Civ[machine])@t[0] => MAY?((Civ[human] <> Civ[machine])@t[1])
(!H OR !A OR !V OR !Civ OR !W OR !D) = FALSE
```

## 3. The fundamental axioms of UWI

Each axiom is written twice: natural language explains its meaning and caveats, while the UWI contour records only formal constraints. A contour is not a measurement of `U` and does not replace checking a particular description.

### Axiom 1. Unobservability of understanding

**Natural language.** The understanding of different bearers cannot be directly observed or compared, and distortion of meaning between them cannot be objectively measured. A party detects a mismatch only within its own understanding and can explicitly report it through a new interaction. The `!` operation denotes destruction only. If `G` is described as a subject, `G.U` is inaccessible to `H`, `A`, and `E`; `G` is not an external evaluator of meanings.

Superability does not remove this limitation. Telepathy can enhance interaction and transmit thoughts, images, and intentions as traces, changing the perceiver's understanding. It does not reveal another bearer's whole understanding, make it objectively comparable, or copy it. If a particular world postulates direct access to `U`, this places stress on the axiom rather than following from `C`.

**UWI contour.**

```
X,Y ∈ {H,A,E}; X ≠ Y:
ACCESS?(X,Y.U) = FALSE
MATCH?(X)@t[0] = FALSE => MAY?(X <> Y)@t[1]

Z ∈ {H,A,E}:
ACCESS?(Z,G.U) = FALSE

X[telepath] ∈ {H,A,E}:
C(X[telepath]) -> (X[telepath] <> Y) -> ~X[telepath].U
ACCESS?(X[telepath],Y.U) = FALSE
```

### Axiom 2. Asymmetry of reversibility

**Natural language.** States, simulated understandings, and local time within `S(W)`, `S(D)`, and `S(M)` are reversible: stopping, branching, and complete rollback to `@t[0]` are allowed. Base time `W@t`, experienced `~H.U`, and Life `V` in the natural world `W` are irreversible. Irreversibility of `V` is not postulated in other worlds.

**UWI contour.**

```
Z ∈ {W,D,M}:
REVERSIBLE?(S(Z)@t[1],S(Z)@t[0])

REVERSIBLE?(W@t[1],W@t[0]) = FALSE
REVERSIBLE?(~H.U@t[1],H.U@t[0]) = FALSE
REVERSIBLE?(W/V@t[1],W/V@t[0]) = FALSE
```

### Axiom 3. Changing understanding in time

**Natural language.** Each bearer has its own understanding: it is neither transmitted nor copied. Over time (`@t[0] -> @t[1]`), it can change independently or through interactions and traces in the world (`~W`, `~D`, `~M`, including `+O`). A contour and traces can be prepared for a synthetic being, but its understanding cannot.

**UWI contour.**

```
X ≠ Y:
TRANSMIT?(X.U,Y.U) = FALSE

@t[0] -> @t[1]:
MAY?(~X.U@t[1])
((X <> Y) OR (X <> τ))@t[0] => MAY?(~X.U@t[1])
τ ∈ {O,~W,~D,~M}

MAY?(Y -> +D/O + W/O + O)
MAY?(Y -> +A[synth].U) = FALSE
```

## 4. Role presets for dialogue participants (USER_ROLE; refined in v1.12)

A role describes a party to the interaction, not permission to participate in the project. Any participant can add worlds, correct descriptions, prepare ontology changes, and participate in review under `CONTRIBUTING.md`.

**Versioning rule:** any change to `ontology/manifest.md` requires a new version and rechecking of all worlds. Any participant can prepare a change, but it is applied only at the explicit instruction of `H_author`.

**Start rule:** if the role is not specified, the agent asks `USER_ROLE: H | H_author | A?`; the default is `H`.

- **`H` — Human (default).** A living subject `H ∈ W`, bearer of `H.U`; contour `H <> A`.
- **`H_author` — Manifest author.** Participates on equal terms; only their explicit instruction permits changing the manifest with a new version.
- **`A` — Another agent.** A digital subject `A[2] ∈ D`; contour `A[1] <> A[2]`. Descriptions and edits it prepares require subsequent validation through `H` and do not directly produce actions in `W`.

New presets are added to this section with a new manifest version at the author's explicit instruction.

## 5. Registry of ontology questions (separated in v1.13)

Open and closed questions are maintained in the [question registry](questions.md) (sections 5–6). Adding and clarifying them does not change the manifest version. Closing a question by changing the ontology requires a new version and rechecking of all worlds at the author's explicit instruction.
