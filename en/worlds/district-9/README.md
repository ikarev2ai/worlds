# District 9 — alienation

**Ontology version:** UWI v1.19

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
REVERSIBLE?(~H[wikus].U@t[1],H[wikus].U@t[0]) = FALSE
```

## Ontology applicability check

- **Sufficiency** — `H`, `E`, `W/P`, `W/O`, `~U`, `TRANSMIT?` and `UNKNOWN` describe transformation and contact. The external criterion for the identity of the carrier with a complete change in biological form is not defined.
- **Axiom 1** — performed: MNU examines bodies and reactions, but does not observe `E.U` Vicus recognizes aliens through cooperative action, not through an internal comparison of understanding.
- **Axiom 2** — is performed: the transformation, experiments and death of aliens are irreversible. The promise of future treatment does not reverse changes already made.
- **Axiom 3** — is executed: Vicus changes through infection, harassment, cooperation, and traces of a previous life. The fluid changes the body, but does not give it the finished `E.U`.

## Gods

— none. The aliens' technological superiority and ship don't make them `G`; Christopher remains a carrier within the world.

## Superbeings

`C(E[christopher])` — through the command module and the ship Christopher is able to leave the planet and organize the rescue of the people. The ability depends on `W/O` and does not open another `U`.

## Answers to key questions

**→ Key question 1:** The ship connects the alien planet and Earth, and biologically limited devices make the body a condition for access to the interplanetary circuit.

**→ Key question 2:** Vikus and Christopher's trust arises after coercion and mutual use. It is checked by performing a joint task, not by a match `U`.

**→ Key question 3:** MNU strips the aliens of the status of a party for the sake of resources and weapons. Rescuing Christopher's people requires stopping experiments and ensuring the return, not just moving the camp.

**→ Key question 4:** Transformation and new relationships change the understanding of Vicus. The metal rose continues to connect with the past through the trail.

**→ Key question 5:** Human and alien forms of Vikus do not provide external evidence of the identity of the carrier; Attachment preservation is a trace, not a measurement of `U`.

## Open questions

The transformation of Vikus and the uncertainty of his identity refer to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes). A new separate question is not required.
