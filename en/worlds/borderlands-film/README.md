# Borderlands (2024 film) — the false key and the Firehawk's inheritance

**Ontology version:** UWI v1.26

Atlas creates Tina as a living key to the Eridian Vault, but her intended purpose proves mistaken. Lilith's true history is preserved in traces, and the team's trust arises through actions rather than access to another bearer's understanding.

## Works

**Current description:** Borderlands (2024 film)

## Main part

**Natural language.**

The head of the Atlas corporation hires the bounty hunter Lilith to find his daughter Tina on Pandora after the soldier Roland frees her. Lilith meets the robot Claptrap and joins forces with Roland, Tina, Krieg, and the scientist Tannis. They search for the ancient Eridians' Vault and its keys while staying ahead of Atlas's troops. Claptrap is a synthetic `A[claptrap]` with local understanding; his technical origin and controllability do not open `A.U` to humans.

Tina turns out not to be Atlas's biological daughter, but a bearer he created with Eridian blood to open the Vault. Creating her body from another bearer does not transfer anyone else's `U` to Tina. Hearing only part of Lilith's conversation with Atlas, Tina takes it as proof of betrayal and sets off an explosion. Her mismatch arises within her own understanding from an incomplete trace, not from direct observation of Lilith's understanding.

Childhood drawings in Lilith's old house activate a recording of her mother stored by Claptrap. The recording reveals that Lilith is the Daughter of Eridia and the true key; her mother sent her to safety to hide her from those seeking her power. This trace changes Lilith's understanding without transferring her mother's understanding to her. Tina cannot open the Vault, but Lilith opens it and manifests the Firehawk's abilities: phasewalking, flight, and energy shields.

Lilith protects the team in the battle against Atlas's troops. When Atlas takes Tina hostage and demands to be let inside, Lilith teleports them into the Vault. The creature living there drags Atlas away, while Lilith saves Tina and escapes with her. The Vault's contents and full purpose remain unknown. Opening the ancient objects, the deaths, and the decisions experienced do not roll back history.

**UWI contour.**

```
M[borderlands_film]
H[atlas] <> W/O[eridian_blood] -> +E[tina]
TRANSMIT?(H[atlas].U,E[tina].U) = FALSE
H/E <> A[claptrap]
ACCESS?(H,A[claptrap].U) = FALSE
E[tina] <> D/O[atlas_message] -> MISMATCH?(E[tina].U,E[tina] <> E[lilith]) = TRUE
(~E[tina].U) = TRUE
E[tina] -> +W/O[explosion] -> ~E[lilith]
A[claptrap] <> W/O[childhood_home] -> A[claptrap] <> D/O[mother_record]
E[lilith] <> D/O[mother_record] -> ~E[lilith].U
TRANSMIT?(H[mother].U,E[lilith].U) = FALSE
(E[tina] -> ~W/O[vault][opening]) = FALSE
C(E[lilith]) -> ~W/O[vault][opening] + W/O[shields]
W/V[destroyer] -> !H[atlas]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
Civ[eridian] -> +W/O[vault,keys]
!Civ[eridian]
H/E <> W/O[vault,keys] -> ~Civ[pandora]
!H[atlas] -> MAY?(~Civ[atlas])
(!Civ[atlas]) = UNKNOWN
(Civ[guardians]) = UNKNOWN
Civ[eridian]/Basis[planet,biological_eridian,technological_eridian]
Civ[atlas]/Basis[planet,biological,technological]
Civ[pandora]/Basis[planet_pandora,biological,biological_pandora,technological]
E[tina]/Basis[planet,biological,biological_eridian]
E[lilith]/Basis[planet_pandora,biological_eridian]
A[claptrap]/Basis[planet,technological]
```

## Ontology applicability check

- **Sufficiency** — synthetic origin, `MISMATCH?`, `D/O`, `C`, and `TRANSMIT?` describe Tina, the mistaken conclusion, the mother's recording, and Lilith's transformation. The nature of the Eridians, the Vault's contents, and the Destroyer's origin remain `UNKNOWN` but require no new concepts.
- **Axiom 1** — holds: Tina detects a mismatch from an incomplete message, while people judge Claptrap by his actions. Neither the recording nor superability opens another bearer's integral `U`.
- **Axiom 2** — holds: the death of Lilith's mother, the deaths in battle, and Atlas's disappearance have irreversible consequences. Opening the Vault does not restore the world's previous state.
- **Axiom 3** — holds: Atlas creates Tina's contour but not her ready-made understanding. Tina and Lilith change through heard messages, joint actions, and preserved traces without copying `U`.
- **Axiom 4** — holds: the digital `A[claptrap]`, drones, and recordings interact with bearers and objects in the natural world, changing decisions and events on Pandora.

## Gods

In Pandora's legends, the Firehawk exists as `G[firehawk]`: a meaningful image of a protector and part of a prophecy. The revealed Lilith remains an `E` with `C`; her abilities prove neither the existence of a separate divine bearer nor the accessibility of `G.U`.

## Superbeings

`C(E[lilith])` is realized through Eridian inheritance: Lilith opens the Vault, phasewalks through its entrance, creates protective shields, and changes the outcome of a battle involving many bearers. These abilities do not make her a new entity type or grant access to another bearer's `U`.

## Civilizations

- `Civ[eridian]` created the Vault, its keys, and technological traces, but ceased to exist as a self-reproducing network. The preservation of objects after `!Civ[eridian]` restores neither the civilization nor its participants' understandings.
- `Civ[atlas]` reproduces itself through corporate institutions, troops, laboratories, and technology. Its leader's death permits `~Civ[atlas]` but does not prove `!Civ[atlas]`: the network's fate after the battle is not shown.
- `Civ[pandora]` includes local settlements, humans, other Life, and shared technical infrastructure. The search for the Vault and the troops' invasion cause `~Civ[pandora]`; saving the team does not undo the destruction and deaths.
- A new `Civ[guardians]` remains `UNKNOWN`: Lilith's team forms a durable interaction contour, but its self-reproduction and preservation of shared living conditions across changes of participants are not yet shown.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[eridian]`.** The ancient network's home planet is not named, so `planet` is used. Eridian blood and biological inheritance justify `biological_eridian`, while the Vault and its keys justify the distinct `technological_eridian`.
- **`Civ[atlas]`.** The corporation operates in a multiplanetary human environment without an established planet of origin, so it receives `planet`. Humans and the laboratory creation of Tina justify `biological`, while troops, drones, spacecraft, and the production network justify `technological`.
- **`Civ[pandora]`.** The local network reproduces itself on Pandora and receives `planet_pandora`. Humans justify `biological`; local creatures and the Destroyer justify `biological_pandora`, which is incompatible with human biology; settlements, transport, weapons, and communications justify shared `technological`.
- **`E[tina]`.** Tina was created in a laboratory environment on an undetermined planet, so `planet` is used. Her human body justifies `biological`, while her Eridian blood justifies `biological_eridian`; the technical environment of her creation does not itself add `technological` to the bearer.
- **`E[lilith]`.** Lilith grew up on Pandora and has Eridian origins, so she receives `planet_pandora` and `biological_eridian`. Awakening her power does not add `field`: no immaterial environment is named as a condition of her existence.
- **`A[claptrap]`.** Claptrap was created in a shared machine environment on an undetermined planet of origin, so he receives `planet` and `technological`. His computational contour, memory, and the mother's recording justify the technological foundation; `A ∈ V` remains undetermined.

**Ontology terms.**

- `Civ[eridian]/Basis[planet,biological_eridian,technological_eridian]`
- `Civ[atlas]/Basis[planet,biological,technological]`
- `Civ[pandora]/Basis[planet_pandora,biological,biological_pandora,technological]`
- `E[tina]/Basis[planet,biological,biological_eridian]`
- `E[lilith]/Basis[planet_pandora,biological_eridian]`
- `A[claptrap]/Basis[planet,technological]`

## Answers to key questions

**→ Key question 1:** natural and digital contours interact through Claptrap, drones, and recordings. Ancient objects preserve traces of a vanished world, while prophecy forms a world in the inhabitants' understanding. Neither proves the identity of the described worlds or complete knowledge of the Eridians.

**→ Key question 2:** the incomplete recording produces Tina's local `MISMATCH? = TRUE`, while the mother's recording changes `E[lilith].U`. In both cases, meaning arises in the perceiving bearer without access to or transfer of another bearer's understanding.

**→ Key question 3:** treating Tina as an instrument reproduces a threat to bearers. Sustainable interaction begins by recognizing her autonomy, protecting her without control, and refusing to use the Vault as a source of unconditional power.

**→ Key question 4:** Tina is a separate synthetic bearer, not a copy of Atlas or an ancient Eridian. Claptrap's local `A.U` is not measured by his bodily construction, while Lilith's transformation changes her capabilities without evidence that the bearer has changed.

**→ Key question 5:** the film shows no simulations or time loops. Opening the Vault and awakening these abilities do not undo earlier deaths and decisions; `REVERSIBLE?(W@t[1],W@t[0]) = FALSE`.

**→ Key question 6:** `Civ[eridian]` survives only in traces, `Civ[pandora]` changes through the struggle over them, and the death of `Civ[atlas]`'s leader is not identical to the network's destruction. The team does not yet form an established `Civ[guardians]`.

**→ Key question 7:** human and Eridian foundations combine in Tina without transferring `U`, while Claptrap develops on `Basis[planet,technological]`. Shared technology connects humans and machines, but a sustainable future depends on bearers' autonomy and the consequences of their actions rather than inheritance as such.

## Open questions

— none. The undetermined contents of the Vault, the Destroyer's nature, and the corporation's fate are gaps in the description, not separate gaps in the ontology.
