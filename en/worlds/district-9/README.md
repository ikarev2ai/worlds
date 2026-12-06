# District 9 — alienation

**Ontology version:** UWI v1.26

Vicus changes biological form and position in society through contact with alien technology, and Christopher Johnson tries to preserve his people. The identity of Vikus after transformation remains an admission of description.

## Works

**Current description:** District 9

## Main part

**Natural language.**

In Neil Blomkamp's film, an alien ship stops over Johannesburg. The starving creatures, nicknamed "shrimps," are housed in isolated District 9. The MNU Corporation uses their work and investigates weapons that only respond to alien biology. The new camp should strengthen control, not ensure harmony and coexistence.

MNU employee Vicus van de Merwe is in charge of the eviction and treats the aliens as the subject of the procedure. While inspecting Christopher Johnson's home, he comes into contact with the fluid needed to launch the command module. Vikus begins to transform: the hand and then the rest of the body acquire alien characteristics. The corporation tries to use him to activate the weapon and conduct experiments, after which he flees to District 9.

Christopher agrees to help Vikus regain his human form in exchange for fluid. Wicus learns about Christopher's son, MNU's experiments and the alien's goal to leave Earth and return with help. When Christopher learns the scale of his people's extermination, the priority is to save the people, not immediately treat Vikus. Vicus helps him launch the ship and stays on Earth, continuing his transformation.

The final metal rose connects Vicus with his former life and relationship with his wife, but does not measure his identity. `U`. Body change is not a transference or copying of understanding. It changes the conditions of subsequent interactions and the social status of the carrier.

**UWI contour.**

```
M[district_9]
E[christopher]@W/P[earth]
H[1..n][mnu] -> ~W/P[earth]/E[prawn][camp]
H[1..n][mnu] -> !E[prawn][1..n]
H[wikus][human] <> W/O[fluid] -> E[wikus][prawn]
(H[wikus][human] = E[wikus][prawn]) = UNKNOWN
TRANSMIT?(H[wikus][human].U,E[wikus][prawn].U) = FALSE
H[wikus] <> E[christopher] -> ~H[wikus].U
H[wikus] <> E[christopher] -> ~E[christopher].U
ACCESS?(H[1..n][mnu],E[christopher].U) = FALSE
H[wikus] + E[christopher] -> W/O[command_module]
E[christopher]@W/P[earth] -> E[christopher]@W/P[home]
W/O[metal_rose] -> ~H[wikus].U
REVERSIBLE?(W/H[wikus].U@t[1],W/H[wikus].U@t[0]) = FALSE
Civ[earth] <> Civ[prawn]
E[christopher] <> O[command_module] -> MAY?(~Civ[prawn])
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[prawn]/Basis[planet,biological_prawn,technological_prawn]
```

## Ontology applicability check

- **Sufficiency** — `H`, `E`, `W/P`, `W/O`, `~U`, `TRANSMIT?` and `UNKNOWN` describe transformation and contact. The external criterion for the identity of the carrier with a complete change in biological form is not defined.
- **Axiom 1** — performed: MNU examines bodies and reactions, but does not observe `E.U` Vicus recognizes aliens through cooperative action, not through an internal comparison of understanding.
- **Axiom 2** — is performed: the transformation, experiments and death of aliens are irreversible. The promise of future treatment does not reverse changes already made.
- **Axiom 3** — is executed: Vicus changes through infection, harassment, cooperation, and traces of a previous life. The fluid changes the body, but does not give it the finished `E.U`.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

— none. The aliens' technological superiority and ship don't make them `G`; Christopher remains a carrier within the world.

## Superbeings

`C(E[christopher])` — through the command module and the ship Christopher is able to leave the planet and organize the rescue of the people. The ability depends on `W/O` and does not open another `U`.

## Civilizations

- `Civ[earth]` acts through MNU, states, and the camp, while surviving aliens preserve a remnant of `Civ[prawn]` through language, technology, and the command module. Isolating the district is not equivalent to complete `!Civ[prawn]`; Christopher's return may change both civilizations.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is the original environment of the earthly network, so `planet_earth` is assigned. Humans and Wikus's transformation justify `biological`, while MNU, weapons, and laboratories justify `technological`; using an alien ship does not create `cosmic`.
- **`Civ[prawn]`.** The aliens have a planetary origin, but their home planet is not named in the description, so `planet` is used. Their biology justifies `biological_prawn`, while the command module, ship, and weapons justify `technological_prawn`; the return flight does not add `cosmic`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[prawn]/Basis[planet,biological_prawn,technological_prawn]`

## Answers to key questions

**→ Key question 1:** The ship connects the alien planet and Earth, and biologically limited devices make the body a condition for access to the interplanetary circuit.

**→ Key question 2:** Trust between Wikus and Christopher emerges after coercion and mutual exploitation; it is tested by completing a joint task, not by identical `U`. Transformation and new relationships change Wikus's understanding; the metal flower preserves a connection with the past through a trace.

**→ Key question 3:** MNU strips the aliens of the status of a party for the sake of resources and weapons. Rescuing Christopher's people requires stopping experiments and ensuring the return, not just moving the camp.

**→ Key question 4:** Wikus's human and alien forms provide no external proof of carrier identity; preserved attachment is a trace, not a measurement of `U`.

**→ Key question 5:** Biological transformation and the aliens' return do not roll back time; isolation, death, and experienced changes to carriers persist.

**→ Key question 6:** `Civ[earth]` and the remnant of `Civ[prawn]` differ in institutions and reproduction; isolating the District does not mean complete `!Civ[prawn]`, while Christopher's return may change both networks.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `Civ[prawn]/Basis[planet,biological_prawn,technological_prawn]`; sustainable contact depends on ending exploitation, not on technical superiority.

## Open questions

The transformation of Vikus and the uncertainty of his identity refer to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section. A new separate question is not required.
