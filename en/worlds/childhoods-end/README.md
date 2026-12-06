# Childhood's End (novel) — Managed World and the End of Individual Humanity

**Ontology version:** UWI v1.26

Overlords end wars and create a safe civilization, but serve to transfer children to the Superintelligence. The preservation of life and order does not coincide with the preservation of independent carriers. `U`.

## Works

**Current description:** Childhood's End (novel)

## Main part

**Natural language.**

In Arthur C. Clarke’s novel, over the largest cities of the Earth, the ships of the Overlords appear. Their representative Karellen, through UN Secretary-General Ricky Stormgren, declares control, ends wars and prevents the self-destruction of humanity. The overlords do not show the shape of half a century, but ensure peace, abundance, and the development of science. Some people support them, others see security as a loss of freedom.

After revealing the horned and winged appearance, the Lords continue to govern, and human culture gradually loses some of the creative tension. The overlords have vast knowledge, but they cannot make the next evolutionary transition. They serve Superintelligence. — A cosmic contour that is inaccessible to human understanding and not reducible to the sum of technology.

The change begins with the children of Jeffrey and Jennifer Gregson. Then children around the world gain the ability to telepathy, control matter and collective action. They cease to develop as former individuals and separate from their parents. Overlords protect this process and limit adult intervention. The birth of a new contour means the end of a familiar human history, not its preservation in an improved body.

Ian Rodrix secretly travels to the Lords home planet and returns to Earth after a long relativistic journey. He becomes the last observer of humanity and gives Karellen information about the final transformation of children. The children merge with the Supermind, the Earth is destroyed, and Yang dies. Overlords leave, retaining knowledge of the people, but not restoring their bodies. `U`.

**UWI contour.**

```
M[childhoods_end]
E[overlord][1..n]@W/P[earth]
E[karellen] <> H[stormgren] -> ~H[stormgren].U
E[overlord] -> ~W/P[earth][peace] + ~H[1..n].U
ACCESS?(E[karellen],H[stormgren].U) = FALSE
G[overmind]
ACCESS?(H[1..n],G[overmind].U) = FALSE
ACCESS?(E[overlord],G[overmind].U) = FALSE
E[overlord] <> G[overmind]
H[child][1..n] -> ~H[child][1..n][transformed]
C(H[child][1..n][transformed]) -> ~W/P[earth]
(H[child][1..n].U@t[1]) = UNKNOWN
TRANSMIT?(H[child][1..n].U,G[overmind].U) = FALSE
H[jan] -> E[overlord][home_planet] -> H[jan]@W/P[earth][future]
H[jan] <> E[karellen] -> ~E[karellen].U
H[child][1..n][transformed] -> !W/P[earth] + !W/V + !H[jan]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
Civ[human]@t[0] -> !Civ[human]@t[1]
!Civ[human] -> +O[overlord_records]
M/E[transformed]/Basis[field]
Civ[human]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `H`, `E`, `G`, `C`, `~U`, `TRANSMIT?`, `UNKNOWN` and `!W` distinguish between management The transition and death of the planet. It is not ascertained whether individual `U` children remain after connection with the Supermind.
- **Axiom 1** — is executed: Overlords read the tracks and control events, but do not gain access to `H.U`; . Even they cannot directly observe `G[overmind].U`.
- **Axiom 2** — is fulfilled: utopia and subsequent transition do not roll back the past history. Knowledge preserved by the Lords does not restore Earth, Life, or Jan.
- **Axiom 3** — is performed: people change through management, culture and relationships, and children — through a new circuit of interaction. Merging with Supermind is not described as transmitting or copying ready-made `U`.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

Superintelligence is denoted `G[overmind]` as the limit of understanding of men and masters and as the subject of transition described. Its `G.U` is not available `H/E`; The scale of the action does not make the Lords gods, as they remain servants. `E`.

## Superbeings

- `C(E[overlord])` — Overlords control the entire planet, end wars, and ensure the transition of children, but are unable to make it themselves.
- `C(H[child][1..n][transformed])` — Children control matter and destroy the planet when connected to a new circuit. This does not allow external access to their previous `U`.

## Civilizations

- `Civ[human]` undergoes a `~Civ` managed by the Overlords and then ceases to exist as a network of autonomous humans when the children make their transition. The Overlords' records preserve traces without `Civ.U`; merging with the Overmind proves neither the continuation of human civilization nor that of individual `U`.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[human]`.** Earth is humanity's original environment, so `planet_earth` is assigned. Humans justify `biological`, while cities, science, and infrastructure in the Overlords' era justify `technological`; Jan's flight does not create `cosmic`.
- **Transformed children.** Their new mode of existence and collective development necessarily depend on merging with the Overmind as an immaterial environment. This justifies `M/E[transformed]/Basis[field]` but proves neither a new `Civ` nor the preservation of individual `U`.

**Ontology terms.**

- `M/E[transformed]/Basis[field]`
- `Civ[human]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** Overlord ships connect the Earth with another civilization, and the Supermind creates a circuit that transcends the human world and understanding.

**→ Key question 2:** `H <> E` contact eliminates war but remains asymmetric: the Overlords know the purpose of the transition and do not allow humans to decide the children's fate. Control and cultural conditions change human understanding through interaction; the Overmind does not transmit a ready-made `U` to them.

**→ Key question 3:** A world without violence does not equal long-term coexistence if adults are deprived of choice and humanity ends up as a form of independent carriers. Maintaining order does not justify the hidden `!W/V`.

**→ Key question 4:** The children's collective transition does not prove that individual carriers survive. The Overlords' records preserve humanity's traces, but not its understanding.

**→ Key question 5:** Jan's relativistic journey connects different epochs without a reversible rollback; Earth's destruction is irreversible.

**→ Key question 6:** `Civ[human]` ceases to exist as an independent network when the children make their transition, despite the preserved Overlord records; merging with the Overmind proves neither continuation of human civilization nor of individual `U`.

**→ Key question 7:** `M/E[transformed]/Basis[field]`; `Civ[human]/Basis[planet_earth,biological,technological]`; neither a new `Civ` nor the preservation of individual `U` is asserted.

## Open questions

The transformation of children and the uncertainty of their individual `U` refer to [Question 13, "Changing understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section. A new separate question is not required.
