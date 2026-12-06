# Man of Steel (2013) — The legacy of Krypton and the choice of Earth

**Ontology version:** UWI v1.26

Kal-El preserves the biological and digital traces of the deceased Krypton, but chooses to protect terrestrial carriers. Jor-El's interactive model does not prove the transfer of it `U`.

## Works

**Current description:** Man of Steel (2013)

## Main part

**Natural language.**

In Zack Snyder's film, Krypton dies due to core depletion and a systemic crisis. Jor-El and Lara send their naturally born son Kal-El to Earth with a codex containing the genetic potential of the people. The military leader Zod attempts to seize power and kills Jor-El, but is subsequently imprisoned in the Phantom Zone along with his supporters.

Kal-El grows up as Clark Kent in the family of Jonathan and Martha Kent. Solar radiation and the Earth's environment give it exceptional powers. Jonathan fears disclosure and dies in a tornado, preventing his son from saving himself openly. Adult Clark searches for origins, finds a Kryptonian ship and activates Jor-El's interactive program. Journalist Lois Lane learns his story and becomes an ally.

Freed Zod demands Kal-El and the codex. He plans to use the World Engine to transform Earth into a new Krypton, destroying humans and Earthly Life. Jor-El's program helps Clark and Lois resist the plan, but Zod erases it from the ship. Clark teams up with the army, destroys terraforming devices and ultimately kills Zod to stop the immediate destruction of the family.

Digital Jor-El contains the knowledge and behavior of the father, but is not a proven continuation of his `U`. Clark is not restoring Krypton through the destruction of the Earth: the heritage of the people is preserved in their own choices and interactions, not in copying the understanding of ancestors.

**UWI contour.**

```
M[man_of_steel]
~W/P[krypton][core] -> !W/P[krypton] + !E[1..n]
E[jor_el] + E[lara] -> +E[kal_el]
E[jor_el] -> E[kal_el]@W/P[earth]
E[jor_el] -> +A[jor_el_ai]
TRANSMIT?(E[jor_el].U,A[jor_el_ai].U) = FALSE
(E[jor_el] = A[jor_el_ai]) = UNKNOWN
E[zod] -> !E[jor_el]
E[kal_el] -> E[clark][earth_identity]
E[clark] <> H[jonathan] + H[martha] -> ~E[clark].U
E[clark] <> A[jor_el_ai] -> ~E[clark].U
E[zod] -> !A[jor_el_ai]
E[zod] <> W/O[world_engine] -> ~W/P[earth] + MAY?(!W/V)
E[clark] + H[lois] + H[1..n] -> !W/O[world_engine]
E[clark] -> !E[zod]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
!W/P[krypton] -> !Civ[krypton]
E[zod] -> MAY?(!Civ[earth])
Civ[krypton]/Basis[planet_krypton,biological_krypton,technological_krypton]
Civ[earth]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `E`, `H`, `A`, `W/P`, `W/O`, `C`, `TRANSMIT?` and `UNKNOWN` describe the change of the planet. heritage and the digital model. The identity of Jor-El and his program has not been established.
- **Axiom 1** — is executed: Clark hears the program's messages and gains knowledge, but does not compare it `U` with the understanding of the deceased father. Zod doesn't get access to Clark's understanding.
- **Axiom 2** — is executed: the death of Krypton, Jonathan, Jor-El and Zod is irreversible. Preserving the code and program does not restore lost hosts or the planet.
- **Axiom 3** — is executed: Clark changes through parenting, loss, discovery, and choice. The code contains the biological capabilities, not the ready-made `U` of the people.
- **Axiom 4** — satisfied: the program `A[jor_el_ai]` interacts with `E[clark]` and helps him and Lois in the natural world through created contours and traces.

## Gods

— none. Jor-El is the father and creator of the digital model, and Kal-El is perceived as a supernatural figure, but both remain `E`, not `G`.

## Superbeings

- `C(E[clark])` — The solar environment gives Clark strength, flight and protection of the planet. The ability does not reveal someone else's `U`.
- `C(E[zod])` — through the military circuit and the World Engine Zod is able to destroy Earth Life and rebuild the planet.

## Civilizations

- `Civ[krypton]` perishes with the planet, leaving behind the Codex, the ark, and Jor-El's digital traces. Zod's plan requires `!Civ[earth]` to create a new `Civ[krypton]`; restoring carriers and conditions does not restore already destroyed `U`.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[krypton]`.** Krypton is the original planet of the Kryptonian network, so `planet_krypton` is assigned. Kryptonians justify `biological_krypton`, while the Codex, artificial reproduction, ships, and digital agents justify `technological_krypton`; exploring worlds and the World Engine do not add `cosmic`.
- **`Civ[earth]`.** Earth is humanity's original environment, so `planet_earth` is assigned. Humans justify `biological`, while aviation, communications, and military technology justify `technological`; capturing Kryptonian devices does not create a new foundation.

**Ontology terms.**

- `Civ[krypton]/Basis[planet_krypton,biological_krypton,technological_krypton]`
- `Civ[earth]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** Ships, Codex and World Engine link the fate of Krypton and Earth. The legacy of one planet could be a threat. `V` The other.

**→ Key question 2:** Clark and Lois build trust by revealing traces and protecting each other; humanity accepts him through his actions, not through access to `E.U`. His Earth family and his father's traces change Clark's understanding through interaction; Jor-El's program transmits knowledge, but not `U`.

**→ Key question 3:** Zod's plan preserves the form of Kryptonian civilization at a price `!W/V`. Clark chooses to protect existing media, and Zod's murder remains an extreme local `!E`, that does not cancel the conflict.

**→ Key question 4:** Digital Jor-El does not prove continuation of his father, while the genetic codex is not a collection of preserved understandings.

**→ Key question 5:** Krypton's destruction and the restoration of digital traces do not roll back time; restoring carriers or conditions does not bring back already destroyed `U`.

**→ Key question 6:** `Civ[krypton]` disappears with the planet, leaving the Codex and traces, while Zod's plan requires destroying `Civ[earth]` for a new network; this is new continuity, not restoration of former carriers.

**→ Key question 7:** `Civ[krypton]/Basis[planet_krypton,biological_krypton,technological_krypton]`; `Civ[earth]/Basis[planet_earth,biological,technological]`; terraforming does not justify destroying an existing world.

## Open questions

Erasing Jor-El's program refers to [Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) in the 'Open questions' section, a its connection with the deceased Jor-El — to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section. A new separate question is not required.
