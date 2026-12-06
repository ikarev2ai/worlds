# Planet of the Apes (1968 film) — Earth after the change of civilizations

**Ontology version:** UWI v1.26

Taylor takes advanced apes for an alien civilization, but discovers traces of a lost human world on his own Earth. The change of forms of life and domination does not make others `U` observable.

## Works

**Current description:** Planet of the Apes (1968 film)

## Main part

**Natural language.**

In Franklin Schaffner's film, astronaut George Taylor and his team spend a long flight in suspended animation. Because of the relativistic effect, less time passes for them than for the Earth. After an emergency landing, they meet mute people and are controlled by armed gorillas. In ape society, orangutans hold religious and administrative power, chimpanzees do science, and gorillas provide power.

Taylor suffers a throat injury and is unable to speak immediately. Chimpanzees Zira and Cornelius notice his difference from other people, help him and risk his position. Zaev, the keeper of official history, hides information about ancient human civilization and sees Taylor as a threat to order. Silent Nova stays with Taylor. The difference in speech and behavior does not give anyone direct access to its understanding.

In the Forbidden Zone, traces of human artifacts and intelligent life predating monkey society have been found. Leaving the pursuit, Taylor discovers the destroyed Statue of Liberty and realizes that all this time he was on Earth of the distant future. Humans have destroyed their own civilization, and the new order has built the boundaries of knowledge on the cover-up of that past. The journey is not a rollback `W@t`, but the objects found — are traces that change `H[taylor].U`.

**UWI contour.**

```
M[planet_of_the_apes]
H[taylor]@t[0] -> H[taylor]@t[future]
W/P[earth]@t[0] -> W/P[earth]@t[future]
W/P[earth]/E[ape]@t[future]
!W/P[earth][human_civilization] + !H[1..n]
H[taylor] <> E[zira] -> ~H[taylor].U
H[taylor] <> E[cornelius] -> ~E[cornelius].U
ACCESS?(E[zaius],H[taylor].U) = FALSE
E[zaius] <> W/O[records] -> MAY?(H[taylor] <> W/O[records]) = FALSE
W/O[artifacts]@t[past] -> W/O[artifacts]@t[future]
H[taylor] <> W/O[artifacts] -> ~H[taylor].U
H[taylor] <> W/O[statue_of_liberty] -> ~H[taylor].U
REVERSIBLE?(W@t[future],W@t[past]) = FALSE
REVERSIBLE?(W/H[taylor].U@t[1],W/H[taylor].U@t[0]) = FALSE
Civ[human]@t[0] -> !Civ[human]@t[1] -> +Civ[ape]@t[2]
O[forbidden_zone] -> ~Civ[ape]
Civ[human]/Basis[planet_earth,biological,technological]
Civ[ape]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `W/P`, `H`, `E`, `W/O`, `@t`, `~U` and `REVERSIBLE?` express the jump in time. Changing civilizations and the importance of footprints. The exact mechanism of evolution is not required to test the axioms.
- **Axiom 1** — performed: Zira and Cornelius draw conclusions from Taylor's speech and actions, but do not compare it `U` with their own. Silent people are not deprived of inner understanding because of the external classification of monkeys.
- **Axiom 2** — is fulfilled: arrival in the future does not roll back the destruction of human civilization, and knowledge of the past does not restore the world automatically.
- **Axiom 3** — is executed: understanding of Taylor and his allies changes through interactions, artifacts and hidden records, without transmitting the finished `U`.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

The religious teaching of orangutans contains `G` as a limit to the description of the origin of the world, but Zaev also uses it to control knowledge. Artifacts do not confirm the action of `G` or the availability of `G.U`.

## Superbeings

— none. The power of Zaev and the military power of the gorillas are not `C` the scale of world change; They operate through the world's normal institutions and weapons.

## Civilizations

- `Civ[human]` perishes as the dominant network, while `Civ[ape]` reproduces itself through castes, laws, and concealment of ancient traces. Artifacts in the Forbidden Zone and the Statue of Liberty connect the two epochs but restore neither the previous civilization nor the understandings of the dead.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[human]`.** Ancient humanity originates from Earth and has `planet_earth`. Humans justify `biological`, while ships, hibernation, and recovered technical artifacts justify `technological`; Taylor's flight does not create `cosmic`.
- **`Civ[ape]`.** Ape society arose on Earth and has `planet_earth`. Evolved apes justify `biological`, while weapons, clothing, writing, and urban infrastructure justify `technological`; the religious caste and rites do not create `field`.

**Ontology terms.**

- `Civ[human]/Basis[planet_earth,biological,technological]`
- `Civ[ape]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** The world is limited primarily to `W`: humans and apes interact through a shared planet, artifacts, and traces without separate `D` or `M` interaction.

**→ Key question 2:** Zira and Cornelius recognize Taylor as a party before fully understanding his origin; trust arises through assistance and shared risk. The Statue of Liberty and artifacts change Taylor's understanding as traces; official concealment limits such changes in other carriers.

**→ Key question 3:** Ape society is stable through the suppression of humans and the prohibition of knowledge, not through coexistence. The ancient loss of human life shows the irreversible cost of self-destruction of civilization.

**→ Key question 4:** Biological and linguistic classification determines neither the presence nor the content of `U`; humans and apes remain separate carriers.

**→ Key question 5:** Relativistic travel into the future differs from a loop and a reversible simulation; Taylor does not return to Earth's original state.

**→ Key question 6:** The former `Civ[human]` disappears as the dominant network, while `Civ[ape]` reproduces itself through castes and laws; ancient artifacts connect epochs but restore neither previous societies nor understandings.

**→ Key question 7:** `Civ[human]/Basis[planet_earth,biological,technological]`; `Civ[ape]/Basis[planet_earth,biological,technological]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

— none. The uncertainty of the past is expressed through traces and irreversibility. `W@t`; A new separate question is not required.
