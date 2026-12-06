# Path of Exile (1–2) — spoilage, gods and worlds of the Atlas

**Ontology version:** UWI v1.26

Reclass and Oriath use ancient artifacts, gods and spoilage as a source of power. Exiles gain strength through the stones and traces of previous civilizations, but playful repetition does not make the death of worlds reversible.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Path of Exile | Grinding Gear Games | [`path-of-exile.md`](works/path-of-exile.md) | UWI v1.26 | Reclass Kitawa and Atlas |
| Path of Exile 2 | Grinding Gear Games | [`path-of-exile-2.md`](works/path-of-exile-2.md) | UWI v1.26 | Consequences of the death of Kitawa and the restoration of society |

The description of the first game takes into account the campaign and the main outline of the Atlas. The second is limited to published early access content. Announced but not yet issued acts are not used.

## Main part

**Natural language.**

Reclass — the land of ancient civilizations, catastrophes and damage. Exiles arrive from Oriata and encounter altered forms of life, the undead, gods, and human rulers. People are described `H`, gods and other independent entities — `E`; monstrous forms can be `V` without the obligatory `U`.

Skill stones, ancient devices and the remains of the gods are `M/O`. They change the capabilities of the carrier through contact, but do not copy someone else's understanding. Death and return in gameplay refer to the player's `S(M)`. If the bearer is resurrected within the story, this requires a separate description and does not follow from the possibility of repeating the fight.

The first campaign links the power of Oriath, corruption, the Beast and the gods to bodies and public order. The exile conquers Dominus, Malahai, Kitawa, and other carriers, but the destruction of the control centers does not return victims or eliminate the changed environment. In the Atlas, maps reveal connected spaces `M[1..n]`, where Ancient, Maven, and other forces use explorers and worlds in their own contours.

Twenty years after the death of Kitawa, a new story shows a society recovering from the remains of bodies, corruption and shattered institutions. The disappearance of the former gods does not negate their traces. The new exile regains power through objects and interactions, without inheriting a ready-made understanding of the hero of the first game.

**UWI contour.**

```
M[path_of_exile]
H[exile] <> M/O[stones,ancient,devices] -> C(H[exile])
E[god] <> H[cults,bodies,corruption] -> ~H.U + !V
H[exile] -> !E[kitava]
REVERSIBLE?(W/V@t[1],W/V@t[0]) = FALSE
H[exile] <> M/O[atlas] -> M[1..n]
C(E[elder]) + C(E[maven]) -> ~M + ~H/E
H[exile][2] <> M/O[traces]@t[1] -> ~H.U
!Civ[vaal] -> +O[gems,temples]
O[gems,temples] -> ~Civ[oriath]
Civ[oriath]/Basis[planet,biological_path_of_exile,technological]
```

## Ontology applicability check

- **Sufficiency** — `H/E`, `V`, `M`, `O`, `C` and `S(M)` distinguish in-game deaths. Destruction and repetition of the game. No additional concepts are required.
- **Axiom 1** — is fulfilled: cults, visions and the power of the gods do not reveal the integral `U`. The exile receives information through speech, records and consequences of actions.
- **Axiom 2** — is fulfilled: the death of civilizations and changes in corruption are irreversible in history. Revival of the player as a mechanic `S(M)` It does not cancel the events of the described world.
- **Axiom 3** — is executed: stones, maps, remains and prophecies act as footprints. The power of God does not copy his understanding into the bearer of the artifact.
- **Axiom 4** — satisfied: through the Atlas, exiles interact with the connected spaces `M[1..n]`; this does not imply interaction between every pair of worlds.

## Gods

The Gods of Reclass and Oriata receive the status `G` in cults, but act as `E` with `C`, capable of dying and changing the contour. The Beast and Ancient Powers May Be the Limit of Describing Without Proven Subjectivity `G.U`. Killing God does not reveal his understanding to the victor.

## Superbeings

- `C(E[kitava])` — Through the corruption and absorption of Life destroys cities and changes the conditions of whole countries.
- `C(E[elder])` and `C(E[maven])` — through the Atlas and related spaces subordinate worlds and carriers.
- `C(H[exile])` — Through stones, artifacts and the Atlas destroys large-scale carriers and changes the balance of worlds.

## Civilizations

- `Civ[oriath]` and Wraeclast's ancient societies leave behind stones, temples, prophecies, and ruins. Catastrophes produce `!Civ`, while exiles use accumulated traces under new conditions; gameplay resurrection does not undo civilizational losses in the world's history.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[oriath]`.** Oriath and Wraeclast exist on a planet whose name is not established in the description, so `planet` is used. Humans justify `biological_path_of_exile`, while weapons, Vaal devices, skill gems, and temples justify `technological`; cults, prophecies, and corruption do not prove `field`.

**Ontology terms.**

- `Civ[oriath]/Basis[planet,biological_path_of_exile,technological]`

## Answers to key questions

**→ Key question 1:** Maps and ancient devices link spaces, and the remains of the gods continue to influence after their death. Access to these tracks creates new worlds of action without revealing their goals.

**→ Key question 2:** Divine status guarantees neither shared understanding nor goodness. Contact through a cult or artifact requires testing consequences and preserving carrier autonomy. Stones, prophecies, and maps change carriers through artifacts and interactions.

**→ Key question 3:** The destruction of the current enemy does not automatically restore society. Sustainability requires removing the infrastructure of corruption and preserving the ability to live without a new divine domination.

**→ Key question 4:** The undead permit a former, new, or absent `U`; a risen form alone does not settle identity.

**→ Key question 5:** Gameplay resurrection of exiles does not undo ancient catastrophes; destroyed civilizations and lost carriers remain in the world's history.

**→ Key question 6:** `Civ[oriath]` and ancient societies persist through stones, temples, and ruins; new exiles use traces under different conditions without automatically restoring previous networks.

**→ Key question 7:** `Civ[oriath]/Basis[planet,biological_path_of_exile,technological]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

Undead and monstrous forms do not prove the preservation of the former `U` after the change of the body, nor the appearance of a new carrier. A form without `U` is also acceptable. Refers to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section section "Open questions".
