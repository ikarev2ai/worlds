# John Carter — double-planet

**Ontology version:** UWI v1.26

The medallion creates for John Carter an active outline on Barsoum, while his earthly body remains in the cave. Travel between planets does not prove copying or transferring `U`.

## Works

**Current description:** John Carter

## Main part

**Natural language.**

In Andrew Stanton's film, former military John Carter hides from the army in an Arizona cave, where he meets Tern and receives his medallion. Carter unexpectedly finds himself on Mars, known locally as Barsum. His terrestrial body remains in a cave, and on the planet there is a body with great strength and jumping power due to a different gravity. The mechanism binds the two forms, but does not provide an external measurement of their `U`.

Carter goes to the green Martians and gets the name Dotar Sojat. Tarsus becomes his ally, and Sola becomes his daughter. The Red Martians Helium and Zodangi are at war. Deja Toris is looking for a way to stop Sab Tan, to whom Tern Matai Shang transmits the destructive technology of the ninth ray. The Terns not only observe, but for centuries direct the conflicts of civilizations through covert interventions.

Carter only wants to return to Earth at first, but his relationship with Dejay, Tarsus and the people of Barsum changes his choices. He helps Helium, reveals the role of thorns and marries Deje. Matai Shang uses the medallion and returns it to Earth. For years, Carter has been searching for a way back, staged his own death, made the thorn manifest, reclaimed the medallion, and returned to Deje.

The return of the body and memories is not proof of the identity of the earthly and Barsoum carrier. Within the story, Carter maintains a single personal sequence, and UWI records that `U` is not copied or transmitted by the medallion as an object.

**UWI contour.**

```
M[john_carter]
H[carter][earth] <> W/O[medallion] -> H[carter][barsoom]@W/P[barsoom]
H[carter][earth]@W/P[earth][cave]
(H[carter][earth] = H[carter][barsoom]) = UNKNOWN
TRANSMIT?(H[carter][earth].U,H[carter][barsoom].U) = FALSE
H[carter][barsoom] <> E[tars_tarkas] -> ~H[carter][barsoom].U
H[carter][barsoom] <> E[dejah_thoris] -> ~H[carter][barsoom].U
ACCESS?(E[matai_shang],H[carter].U) = FALSE
E[matai_shang] -> ~W/P[barsoom][wars]
E[matai_shang] <> E[sab_than] -> ~W/P[barsoom]
H[carter][barsoom] + E[helium] -> ~W/P[barsoom][war]
E[matai_shang] <> W/O[medallion] -> H[carter][earth]@W/P[earth]
H[carter] -> +W/O[funeral_trace]
W/O[funeral_trace] -> E[thern] <> H[carter]
H[carter] <> W/O[medallion] -> H[carter][barsoom]@W/P[barsoom]
E[thern] -> ~Civ[barsoom][1..n]
Civ[helium] <> Civ[zodanga]
Civ[barsoom]/Basis[planet_barsoom,biological_barsoom,technological]
Civ[thern]/Basis[planet_barsoom,biological_barsoom,technological]
```

## Ontology applicability check

- **Sufficiency** — `W/P`, `H`, `E`, `W/O`, `~U`, `TRANSMIT?` and `UNKNOWN` distinguish between planets. Carter's Forms and the Hidden Actions of the Thorns. There is no criterion of identity when two bodies exist simultaneously.
- **Axiom 1** — is performed: the terns control events and assume appearances, but do not observe `U` other media; Carter recognizes allies through his actions.
- **Axiom 2** — performed: The return of the medallion does not roll back war, death, and a change in Carter's relationship. Body transfer is not a reversible rollback `W`.
- **Axiom 3** — performed: Carter's understanding changes through attachment and responsibility. The medallion creates contour conditions rather than transferring ready-made understanding between carriers.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

Issi — `G[issa]` as a religious limit in the understanding of the inhabitants of Barsum. The Terns use faith to govern, but their technology and long lives don't make them `G` They do not confirm the actions of the goddess.

## Superbeings

- `C(H[carter])` — Carter's body on Barsoum has exceptional strength and mobility, and the medallion connects him with two planets.
- `C(E[matai_shang])` — through the ninth ray, the change of appearance and medallions of thorns control wars and the movement of carriers between worlds without access to `U`.

## Civilizations

- Green and Red Martians, Helium, Zodanga, and the Therns form different `Civ[barsoom]`. For centuries, the Therns cause `~Civ` through concealed technologies and conflicts; Carter's alliance changes the boundaries of societies without merging their understandings.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[barsoom]`.** Barsoom is the original planet of the red and green Martians, so `planet_barsoom` is assigned. Their biology justifies `biological_barsoom`, while Helium, Zodanga, the fleet, and the ninth ray justify `technological`; pilgrimage to Issa does not create `field`.
- **`Civ[thern]`.** The Therns also have the original environment `planet_barsoom`. Their biology justifies `biological_barsoom`, while medallions, shapeshifting, and the ninth ray justify `technological`; interplanetary interventions do not add `cosmic`, and Issa's institutions do not create `field`.

**Ontology terms.**

- `Civ[barsoom]/Basis[planet_barsoom,biological_barsoom,technological]`
- `Civ[thern]/Basis[planet_barsoom,biological_barsoom,technological]`

## Answers to key questions

**→ Key question 1:** The medallion connects the Earth and Barsum through the carrier and tracks; The influence of thorns spreads between civilizations through hidden contours.

**→ Key question 2:** Carter's cooperation with Tars and Dejah overcomes species differences through joint actions, not proof of identical understanding. His desire to return home gives way to responsibility through relationships and events, not through the implantation of ready-made `U`.

**→ Key question 3:** The thorns support perpetual war as a controlled process. Carter breaks the local contour of violence to save the people of Barsoum.

**→ Key question 4:** Carter's two bodies and preserved memory do not settle the external question of identity; the medallion does not copy `U`.

**→ Key question 5:** Travel between Earth and Barsoom is not a rollback of time; wars, death, and changed relationships among carriers retain their consequences.

**→ Key question 6:** Helium, Zodanga, the Green Martians, and the Therns form different societies within `Civ[barsoom]`; Carter's alliance changes network boundaries without merging understandings or automatically eliminating previous institutions.

**→ Key question 7:** `Civ[barsoom]/Basis[planet_barsoom,biological_barsoom,technological]`; `Civ[thern]/Basis[planet_barsoom,biological_barsoom,technological]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

Simultaneous existence of the earthly and barsum body, The return of the medallion and the uncertainty of identity refer to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section. A new separate question is not required.
