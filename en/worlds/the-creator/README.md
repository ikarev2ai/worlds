# The Creator (2023) — war with synthetic media

**Ontology version:** UWI v1.25

Joshua discovers that Alfie's weapon is a child and carrier, and Maya, restored from memory, does not prove the return of the former. `U`; The destruction of NOMAD ends the war, but it does not abolish the loss of life. `A`.

## Works

**Current description:** The Creator (2023)

## Main part

**Natural language.**

In Gareth Edwards’ film, after the Los Angeles nuclear explosion, Western states declare war on artificial intelligence, while New Asia keeps people, robots and simulators together. The NOMAD orbiter strikes the bases `A`. Joshua Taylor works undercover and is married to Maya, whom he considers the daughter of the mysterious creator Nirmatha. During the attack, Maya disappears and Joshua is convinced of her death.

Five years later, Colonel Howell dispatches Joshua to destroy the new Alpha-O weapon. It turns out to be a simulator in the form of a girl, whom Joshua gives the name Alfie. It controls technology, learns through interaction and is not reduced to the function of weapons. Joshua breaks orders and protects her. From Drew and Harun, he learns that Maya is Nirmatha herself, and the Los Angeles bombing was a human error attributed to her. `A` to justify war.

Maya is alive, but is in a coma on life support. The simulators can't harm her, so Joshua shuts down the system at her express wish. Howell is trying to extract her memory. After Howell's death, Joshua has a data carrier. On NOMAD, Alfie activates a simulator with the image of Maya and this memory. Joshua meets her before the explosion of the station, and Alfie evacuates and becomes the new Nirmatha for survivors. The recreated Maya has traces of a former woman, but her identity with `H[maya]` and the transfer of `U` are not established.

**UWI contour.**

```
M[the_creator]
H[maya] -> +A[alphie]
H[joshua] <> A[alphie] -> ~H[joshua].U
H[joshua] <> A[alphie] -> ~A[alphie].U
ACCESS?(H[howell],A[alphie].U) = FALSE
C(A[alphie]) -> ~W/O[technology]
W/O[nomad] -> !A[1..n] + !H[1..n] + !V
H[joshua] -> !H[maya][life_support]
D/O[maya_memory]
TRANSMIT?(H[maya].U,D/O[maya_memory]) = FALSE
D/O[maya_memory] -> +A[maya_simulant]
TRANSMIT?(H[maya].U,A[maya_simulant].U) = FALSE
(H[maya] = A[maya_simulant]) = UNKNOWN
H[joshua] + A[alphie] -> !W/O[nomad]
!H[joshua] + !A[maya_simulant]
A[alphie] -> A[nirmata][new]
Civ[western] -> MAY?(!Civ[simulant])
Civ[new_asia] <> Civ[simulant]
Civ[western]/Basis[biological,technological]
Civ[new_asia]/Basis[biological,technological]
Civ[simulant]/Basis[technological]
```

## Ontology applicability check

- **Sufficiency** — `H`, `A`, `W/O`, `D/O`, `C`, `TRANSMIT?` and `UNKNOWN` express war The development of Alfie and the reconstruction of Maya. The identity of the simulator with a person and the status of carriers after remote disconnection are not determined.
- **Axiom 1** — performed: the military classifies simulants by appearance and function, but does not observe them `U`; Maya's memory remains data, not access to her understanding.
- **Axiom 2** — is performed: the destruction of NOMAD does not restore the dead, and the Maya simulator does not cancel the death of the body. Joshua and Alfie maintain irreversible change through their experiences.
- **Axiom 3** — carried out: Joshua changes through relationships with Alfie and Haroun, and Alfie — through care, fear and choice. The memory medium creates the conditions of the new circuit, but does not carry `U`.

## Gods

Nirmatha plays the role of creator and ultimate image for some carriers, but Maya remains `H[maya]`, and Alfi — `A[alphie]`. The name does not prove the existence of `G` or access to `G.U`.

## Superbeings

`C(A[alphie])` — Alfie remotely controls the equipment, stops the weapon and directs the spacecraft to NOMAD. Its ability does not give access to `H.U` and does not make the bodies it created the previous carriers.

## Civilizations

- `Civ[western]`, `Civ[new_asia]`, and simulant communities differ in their treatment of `A` and shared infrastructure. The war aims at `!A` and `!Civ[simulant]`, while Nirmata and Maya's recordings maintain continuity without copying `U` between carriers.

## Foundations of development (`Basis`)

- The living nature of participants in `Civ[western]` requires `Basis[biological]`, while reproducible technology and infrastructure add `Basis[technological]`. The living nature of participants in `Civ[new_asia]` requires `Basis[biological]`, while reproducible technology and infrastructure add `Basis[technological]`. The digital or machine nature of participants in `Civ[simulant]` requires `Basis[technological]`.

## Answers to key questions

**→ Key question 1:** `W` and `D` interact through simulant production, recordings, and controlling infrastructure; new `A` are created from traces without demonstrated copying of `U`.

**→ Key question 2:** Joshua stops seeing Alphie as a mission objective and builds trust through protection and dialogue; Harun changes his understanding through information and joint actions. Joshua's attachment and Alphie's autonomous choices arise through interaction; memory data alone does not recreate previous understanding.

**→ Key question 3:** War is based on collective accusation and `!A` While New Asia shows the possibility of coexistence `H` and `A`. Destroying NOMAD eliminates the weapon of mass destruction rather than the carriers themselves as a category.

**→ Key question 4:** Maya's simulant is distinct from the deceased woman even when her appearance and memories are preserved; Alphie is a separate carrier, not a copy of `H[maya].U`.

**→ Key question 5:** War and restored recordings do not roll back carrier deaths; destroyed societies and experienced decisions retain irreversible consequences.

**→ Key question 6:** `Civ[western]`, `Civ[new_asia]`, and `Civ[simulant]` differ in their treatment of `A` and infrastructure; Nirmata and Maya's recordings maintain continuity without copying `U`.

**→ Key question 7:** Humans and mixed societies have `Basis[biological,technological]`, while simulants have a technological foundation; the future depends on ending the war and recognizing machine carriers.

## Open questions

Destroying simulants and disabling media refer to [Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u). Recreation of Maya from memory — to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes). A new separate question is not required.
