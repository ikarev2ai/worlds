# Monday Begins on Saturday — constructed futures and contramotion

**Ontology version:** UWI v1.26

Privalov investigates magic as a working environment, but a constructed future does not become inevitable, and Janus's opposite movement through time does not roll back the shared history.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|------|--------|------|---------------------|---------------------------------|
| Monday Begins on Saturday | Arkady and Boris Strugatsky | [`monday-begins-on-saturday.md`](works/monday-begins-on-saturday.md) | UWI v1.26 | Work rhythm, constructed futures, and opposite directions of personal time |

## Main part

**Natural language.**

Programmer Alexander Privalov arrives at the Scientific Research Institute of Sorcery and Wizardry in Solovets. There, magical beings and artifacts are studied as working objects, while the Aldan computer is used to systematize them. Privalov learns about this contour through conversations, documents, and observable actions, but gains no direct access to the understanding of mages or artifacts.

In the second part, the employees return to their laboratories on New Year's Eve and continue their research. The motto “Monday begins on Saturday” describes a work rhythm rather than a rearrangement of calendar days. The calendar week repeats as a social reference, but biographies and accumulated research results do not roll back.

In the third part, Louis Sedlovoy's machine allows Privalov to visit a future constructed from literary descriptions. After he returns, the machine disappears. The constructed world is not proven to be Privalov's inevitable future or an isolated simulation with reversible time. U-Janus advances a different thesis: there is no single future because actions generate different variants. Constructed worlds therefore differ in origin, identity, and reversibility, and the machine's disappearance does not prove the destruction of the visited world.

Janus Poluektovich Nevstruev exists in two forms: A-Janus moves from the past into the future, while U-Janus moves from the future into the past. He is one bearer, not two copies of understanding. The reverse biography of Photon the parrot gives Privalov and his colleagues a model of contramotion: an ordinary feather precedes the burned body, while life and death diverge along the bearer's personal sequence. U-Janus's knowledge of the future comes from its being part of his past, not from direct access to another's understanding or to a single timeline shared by all participants.

**UWI contour.**

```
M[monday_begins_on_saturday]
M[niichavo] ∈ M[monday_begins_on_saturday]
M[niichavo]/D[aldan]
H[privalov] ∈ M[niichavo]
H[privalov] <> D[aldan]
(H[privalov] <> O[descriptions])@t[0] -> +M[described_future]@t[1]
M[niichavo] <> M[described_future]
H[privalov] <> M[described_future]
(M[described_future] = M[base_future]) = UNKNOWN
(M[described_future] = S(M[base_future])) = UNKNOWN
REVERSIBLE?(M[described_future]@t[1],M[described_future]@t[0]) = UNKNOWN
(!M[described_future]) = UNKNOWN
MAY?(M[future][a])
MAY?(M[future][b])
(M[future][a] = M[future][b]) = UNKNOWN
(M[future][a] <> M[future][b]) = UNKNOWN
H[janus][forward]@t[0] -> H[janus][forward]@t[1]
H[janus][backward]@t[1] -> H[janus][backward]@t[0]
(H[janus][forward] = H[janus][backward]) = TRUE
ACCESS?(H[privalov],H[janus].U) = FALSE
MISMATCH?(H[privalov].U,H[privalov] <> H[janus][backward]) = TRUE
(H[privalov] <> H[janus][backward]) => MAY?(~H[privalov].U)
TRANSMIT?(H[janus][forward].U,H[janus][backward].U) = FALSE
REVERSIBLE?(Uni/W@t[1],Uni/W@t[0]) = FALSE
REVERSIBLE?(Uni/W/H.U@t[1],Uni/W/H.U@t[0]) = FALSE
REVERSIBLE?(D[aldan]@t[1],D[aldan]@t[0]) = UNKNOWN
C(H[janus])
C(E[djinn])
Civ[earth] -> ~Civ[earth]
(Civ[described_future]) = UNKNOWN
Civ[earth]/Basis[planet_earth,biological,technological]
(Civ[earth]/Basis[field]) = UNKNOWN
(Civ[described_future]/Basis[planet_earth,biological,technological]) = UNKNOWN
```

## Ontology applicability check

- **Sufficiency** — `M[i]`, `D`, `T[X]`, `<>`, `O`, `MAY?`, `REVERSIBLE?`, and `UNKNOWN` distinguish the work rhythm, the generation of worlds, opposite personal sequences, and undetermined reversibility. The formulas do not disclose the mechanism of magic or Janus's internal structure.
- **Axiom 1** — satisfied: Privalov and the employees infer contramotion from traces and contradictions in the parrot's biography, not by directly comparing `U`. U-Janus knows the future as his own past but does not open it to others.
- **Axiom 2** — satisfied: the constructed world does not automatically acquire the status of `S(M[i])`, and `D[aldan]` does not acquire reversibility. Contramotion changes the direction of a personal sequence but does not roll back base `W@t` or experienced `~H.U`.
- **Axiom 3** — satisfied: Privalov forms his understanding through documents, conversations, and visited worlds. Janus's two forms remain one bearer without any transfer of `U`.
- **Axiom 4** — satisfied: the institute interacts with the nested colony and the constructed world through bearers, objects, and traces; this does not assert contact between every pair of worlds.

## Gods

— none. Djinns and magical beings have special capabilities but do not automatically become `G`. U-Janus predicts the future as his own past, not as an external measure of meanings.

## Superbeings

- `C(H[janus])` — Janus changes the direction of his personal movement through time and uses knowledge of the future as the past. This proves neither access to another's `U` nor reversibility of the base world.
- `C(E[djinn])` — the djinn grants wishes and moves material objects. Granting a wish operates through changes to the contour and traces, not by copying understanding.

## Civilizations

- `Civ[earth]` encompasses humans and other beings, their organizations, documents, teaching, and accumulated traces. NIICHAVO is a research organization within this network rather than an independent civilization. Privalov's arrival, new discoveries, and contacts with other contours change the institute and, through it, produce `~Civ[earth]`, but not `+Civ` or `!Civ`.
- `Civ[described_future]` remains `UNKNOWN`: constructed societies are shown, but their self-reproduction and continuity after the machine's disappearance are not established. The absence of such evidence is not equivalent to `!Civ`.

## Bases of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is the original environment of humans, magical beings, and computing infrastructure, including NIICHAVO as an organization. Humans and magical biological beings justify `biological`, while Aldan, laboratories, computational methods, and technical artifacts justify `technological`. The mechanism of magic is not described as a necessary immaterial environment, so `field` remains `UNKNOWN`.
- **Possible `Civ[described_future]`.** The constructed societies originate from earthly literary descriptions, but their actual environment and mode of reproduction are not established. Therefore, `planet_earth` and `technological` are marked `UNKNOWN`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `(Civ[earth]/Basis[field]) = UNKNOWN`
- `(Civ[described_future]/Basis[planet_earth,biological,technological]) = UNKNOWN`

## Answers to key questions

**→ Key question 1:** the institute nests the colony and the constructed world within its own contour and interacts with them. The identity of the constructed future with Privalov's inevitable future and its status as a simulation remain `UNKNOWN`; no single future is predetermined.

**→ Key question 2:** Privalov's understanding changes through conversations, documents, visited worlds, and contradictory traces. There is no access to another's `U`; Janus's two forms neither transfer nor copy it.

**→ Key question 3:** sustainable research requires recognizing the bearers of constructed worlds rather than expending them as harmless models. Employees must not be forced into continuous work, nor may a future be chosen at the cost of destroying other bearers.

**→ Key question 4:** A-Janus and U-Janus are one bearer in two temporal forms, not two `U`. Contramotion creates no new bearer, and artificial models and artifacts prove neither the presence nor the transfer of their creator's understanding.

**→ Key question 5:** a constructed future need not be `S(M[i])`, and its reversibility and destruction remain `UNKNOWN`. Contramotion reverses a personal sequence but does not roll back the base world or experienced changes.

**→ Key question 6:** `Civ[earth]` encompasses researchers, documents, and laboratories, while NIICHAVO remains an organization within it rather than an independent `Civ`. Contact with other contours causes `~Civ[earth]` but not `Civ.U`; `Civ[described_future]` remains `UNKNOWN` because reproduction and continuity are unestablished.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `(Civ[described_future]/Basis[planet_earth,biological,technological]) = UNKNOWN`. Sustainable development depends on preserving bearers and the conditions of contact, not on choosing a single future.

## Open questions

No new ontology gaps were found. Contramotion and the generation of future variants belong to [Question 3, “Base-time loops”](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the “Open questions” section. The identity of constructed worlds belongs to [Question 14, “Identity and equivalence of worlds in bearers' understanding”](../../ontology/questions.md#question-14-identity-and-equivalence-of-worlds-in-bearers-understanding) in the “Open questions” section. No new separate question is required.
