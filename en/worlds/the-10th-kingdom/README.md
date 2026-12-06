# The 10th Kingdom — a mirror between worlds and the succession of fairy tales

**Ontology version:** UWI v1.26

Virginia and Tony pass from New York into the Nine Kingdoms, where a change of body does not create a new bearer, magical traces change understanding without copying it, and the salvation of civilizations depends on individual beings' decisions.

## Works

**Current description:** The 10th Kingdom (2000 miniseries)

## Main part

**Natural language.**

The Evil Queen escapes from the Fourth Kingdom's prison with the help of Relish, the Troll King. She turns Prince Wendell into a Golden Retriever and her own dog into his physical double, intending to substitute it at the coronation. Wendell, in the dog's body, escapes through a mirror into New York. The trolls and Wolf, a half-wolf released by the Queen, follow him.

Waitress Virginia Lewis and her father Tony encounter the arrivals. Virginia suspects that the dog is no ordinary animal, but Tony begins to understand him after the last of six magical wishes. This interaction does not give Tony access to Wendell's `U`: he perceives speech as a new trace. Wendell remains the same described bearer after the change of body, although his understanding changes through dependence on others and their shared journey.

Virginia and Tony pass through the mirror into the Nine Kingdoms and, together with Wendell and Wolf, search for the mirror removed from the prison so they can return home. Wolf gradually abandons the Queen's service for Virginia. Virginia meets Snow White's ghost, who tells her that she can save the Kingdoms. The ghost is described as a separate `E[snow_white]`; its identity with the living Snow White cannot be measured externally, and the word "spirit" does not require automatically introducing `An`.

Tony recognizes the Evil Queen as his missing wife Christine, Virginia's mother. After a mental breakdown, Christine tried to drown her daughter, then found a mirror, entered the Nine Kingdoms, and became an apprentice to the Swamp Witch, Snow White's former stepmother. The Earthly woman and the Queen are one bearer at different times, not two copies of `U`; her subsequent decisions and training changed her understanding through interactions and traces.

The Queen crowns the false Wendell and tries to poison the monarchs. Wolf replaces the poison with a sleeping potion, so the guests survive. Virginia kills her mother in self-defense. Wendell regains his human body and takes the throne, pardoning the trolls. Tony remains at court, while Virginia and Wolf, who are expecting a child, return to New York. The reversible transformation does not undo the experienced events, and Christine's death is irreversible.

**UWI contour.**

```
M[the_10th_kingdom]
W[earth],W[nine_kingdoms] ∈ Uni
(W[earth] = W[nine_kingdoms]) = FALSE
(W[earth] <> W[nine_kingdoms])@t[0]
C(H[christine]) -> ~E[wendell][dog] + ~E[queen_dog][wendell_body]
W[nine_kingdoms]/E[wendell]@t[0] -> W[earth]/E[wendell][dog]@t[1]
(E[wendell] = E[wendell][dog]) = TRUE
TRANSMIT?(E[wendell].U,E[wendell][dog].U) = FALSE
ACCESS?(H[virginia],E[wendell][dog].U) = FALSE
H[tony] <> W/O[wish] -> H[tony] <> E[wendell][dog] -> ~H[tony].U
H[virginia] + H[tony] <> W/O[traveling_mirror] -> W[nine_kingdoms]/H[virginia] + W[nine_kingdoms]/H[tony]
H[virginia] <> E[snow_white][ghost] -> ~H[virginia].U
(E[snow_white][living] = E[snow_white][ghost]) = UNKNOWN
W[earth]/H[christine]@t[0] -> W[nine_kingdoms]/H[christine][evil_queen]@t[1]
(H[christine] = H[christine][evil_queen]) = TRUE
H[tony] <> H[virginia] -> ~H[virginia].U
E[wolf] <> H[virginia] -> ~E[wolf].U
E[wolf] -> ~W/O[poison]
(!H[monarchs][1..n]) = FALSE
H[virginia] -> !H[christine][evil_queen]
!H[christine][evil_queen] -> ~E[wendell][human]
Civ[trolls] <> Civ[nine_kingdoms] -> ~Civ[trolls] + ~Civ[nine_kingdoms]
(!Civ[nine_kingdoms]) = FALSE
REVERSIBLE?(W[earth]@t[1],W[earth]@t[0]) = FALSE
H[virginia]/Basis[planet_earth,biological]
H[tony]/Basis[planet_earth,biological]
H[christine]/Basis[planet_earth,biological]
E[wendell]/Basis[planet,biological]
E[wolf]/Basis[planet,biological_wolf]
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[nine_kingdoms]/Basis[planet,biological,biological_wolf,biological_troll,technological]
Civ[trolls]/Basis[planet,biological_troll,technological]
```

## Ontology applicability check

- **Sufficiency** — `W[i]`, `E`, `C`, `ACCESS?`, `TRANSMIT?`, and `Civ` describe transitions, bodily changes, and political substitution. Snow White's ghost requires no new term, while the undetermined identity of her living and posthumous forms remains `UNKNOWN`.
- **Axiom 1** — holds: Tony's wish enables him to hear Wendell's speech but not observe his `U`. Mirrors, magical observation, and Snow White's advice transmit traces and images without objectively comparing understandings.
- **Axiom 2** — holds: restoring Wendell's body neither rolls back the world nor erases his changed understanding. The attempt to kill Virginia, the deaths, and the destruction retain their consequences; returning to New York does not reverse Christine's death.
- **Axiom 3** — holds: Wendell, Virginia, Tony, and Wolf change through interactions and traces. The change of body does not copy `U` between Wendell and the dog, while Christine's apprenticeship does not transfer the Swamp Witch's ready-made understanding to her.
- **Axiom 4** — holds: `W[earth] <> W[nine_kingdoms]` occurs through mirrors and moving bearers. Events in one world directly change bearers and political conditions in the other.

## Gods

— none. Magical beings, wishes, and Snow White's ghost do not automatically constitute `G`. Snow White acts as an `E` with her own description; her posthumous form proves neither divinity nor the accessibility of `G.U`.

## Superbeings

`C(H[christine])` is realized through magic, mirrors, transformations, and royal infrastructure: she changes bearers' bodies, substitutes the ruler, and attempts to destroy the monarchs of the Nine Kingdoms. These capabilities neither grant access to another bearer's `U` nor make her a new entity type.

## Civilizations

- `Civ[earth]` is the modern network of New York and Earth from which Virginia, Tony, and Christine enter the other world. Contact changes individual bearers but does not prove an automatic change to the whole Earthly civilization.
- `Civ[nine_kingdoms]` reproduces itself through monarchies, settlements, fairy-tale memory, crafts, and magical objects. Wendell's substitution and the Queen's plan cause `~Civ`, while replacing the poison prevents mass `!H`. The survival of participants and institutions allows succession to be restored without `!Civ[nine_kingdoms]`.
- `Civ[trolls]` has its own kingdom, families, and accumulated traces. The alliance with the Queen and invasion of the Fourth Kingdom change both networks. Relish's death does not destroy the troll civilization, while the participants' return and pardon preserve its continuity.

## Foundations of development (`Basis`)

**Natural language.**

- **`H[virginia]` and `H[tony]`.** Their original environment is Earth, and their biological human bodies are confirmed by everyday life in New York. They therefore receive `planet_earth` and `biological`; staying in the Nine Kingdoms does not replace their original foundation.
- **`H[christine]`.** Christine originates on Earth and remains human after the transition, so she retains `planet_earth` and `biological`. Magical apprenticeship and the role of Queen neither transfer the Swamp Witch's foundation to her nor add `field`.
- **`E[wendell]`.** His original planet is not named, so `planet` is used, while his human origin justifies `biological`. The temporary dog's body changes his current contour but not the bearer's original foundation.
- **`E[wolf]`.** Wolf originates in the Nine Kingdoms' environment on an unnamed planet and has a half-wolf's biological nature, so he receives `planet` and `biological_wolf`. Love, speech, and social behaviour make him neither human nor a bearer of `planet_earth`.
- **`Civ[earth]`.** Earth justifies `planet_earth`, humans justify `biological`, and urban infrastructure, transport, restaurants, and communications justify `technological`. The mirror's existence does not prove that the whole civilization depends on `field`.
- **`Civ[nine_kingdoms]`.** The Kingdoms are located on an unnamed planet and receive `planet`. Humans, half-wolves, trolls, and other Life justify `biological`, `biological_wolf`, and `biological_troll`; crafts, castles, weapons, and infrastructure justify `technological`. Magic provides mechanisms for individual objects and actions, but its necessity as the whole network's immaterial environment is not established, so `field` is not added.
- **`Civ[trolls]`.** The trolls share the other Kingdoms' planetary environment `planet`, have their own biological nature `biological_troll`, and possess technological traces in weapons, construction, and royal infrastructure `technological`.

**Ontology terms.**

- `H[virginia]/Basis[planet_earth,biological]`
- `H[tony]/Basis[planet_earth,biological]`
- `H[christine]/Basis[planet_earth,biological]`
- `E[wendell]/Basis[planet,biological]`
- `E[wolf]/Basis[planet,biological_wolf]`
- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[nine_kingdoms]/Basis[planet,biological,biological_wolf,biological_troll,technological]`
- `Civ[trolls]/Basis[planet,biological_troll,technological]`

## Answers to key questions

**→ Key question 1:** the mirror creates `W[earth] <> W[nine_kingdoms]` and allows bearers to move between distinct worlds. Fairy tales in Earthly culture form worlds in readers' understanding, but this does not prove their identity with the actual history of the Nine Kingdoms.

**→ Key question 2:** Tony understands Wendell after a magical wish, while Virginia changes through Snow White's advice, her father's disclosure, and Wolf's actions. In each case, understanding changes through new traces and interactions without `ACCESS?` or copying `U`.

**→ Key question 3:** seizing power through bearer substitution and mass destruction undermines coexistence. Wolf saves the monarchs, Virginia stops the immediate threat, and the restored Wendell pardons the trolls instead of destroying their civilization.

**→ Key question 4:** Wendell in human and dog bodies is one described bearer, although his `U` changes. Christine and the Evil Queen are likewise one person at different times; conversely, the identity of the living Snow White and her ghost remains `UNKNOWN`.

**→ Key question 5:** Wendell's reverse transformation is not a rollback of time: his experience, his allies' decisions, and Christine's death remain. The mirror transitions form no demonstrated loop and do not undo events in the other world.

**→ Key question 6:** the Nine Kingdoms preserve continuity through participants, institutions, and traces after the ruler changes. Relish's death is not identical to `!Civ[trolls]`, while the political inclusion of trolls changes relations between networks without forming a proven single civilization.

**→ Key question 7:** Earthly visitors retain `Basis[planet_earth,biological]`, while bearers in the Kingdoms have their own planetary and biological foundations. Magic and technology can combine within one `Civ`, but sustainable development depends on pardon, responsibility, and recognition of bearers regardless of their form.

## Open questions

Wendell's change of body and the undetermined identity of the posthumous Snow White belong to [Question 13 "Change in understanding when the body changes"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the "Open questions" section. The world distinguishes bearer continuity stipulated by the description from externally unproven identity with another form, but provides no general criterion for all cases.
