# Mortal Kombat (original continuity) — Worlds Tournament and Armageddon

**Ontology version:** UWI v1.26

The tournament should limit the capture of some worlds by others, but Shang Zong, Shao Kang, Shinnok, Onaga and other media use its rules, souls and artifacts to submit; The build-up of power leads to Armageddon and Raiden's trail into the past.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Mortal Kombat | Midway Games | [`mortal-kombat.md`](works/mortal-kombat.md) | UWI v1.26 | Tenth tournament and victory of Liu Kang |
| Mortal Kombat II | Midway Games | [`mortal-kombat-2.md`](works/mortal-kombat-2.md) | UWI v1.26 | Outer World Tournament and Shao Kahn |
| Mortal Kombat 3 | Midway Games | [`mortal-kombat-3.md`](works/mortal-kombat-3.md) | UWI v1.26 | Sindel. fusion of worlds and invasion |
| Mortal Kombat 4 | Midway Games | [`mortal-kombat-4.md`](works/mortal-kombat-4.md) | UWI v1.26 | Shinnock. Kuan Chi and Edenia |
| Mortal Kombat: Deadly Alliance | Midway Games | [`deadly-alliance.md`](works/deadly-alliance.md) | UWI v1.26 | The death of Liu Kang and Onaga's army |
| Mortal Kombat: Deception | Midway Games | [`deception.md`](works/deception.md) | UWI v1.26 | Shujinko Kamidogu and the return of Onaga |
| Mortal Kombat: Armageddon | Midway Games | [`armageddon.md`](works/armageddon.md) | UWI v1.26 | Blaze, Taven and Raiden's message |

The description covers the original game continuity from the first tournament to Armageddon. Subsequent restarts, movies and standalone offshoots are not included; The post-Rayden story is another continuity.

## Main part

**Natural language.**

The earthly kingdom is described as `W/P[earth]`, and the Outer World, the Underworld, Edenia and other spaces — as `M[realm][i]`. Portals, tournaments and magic connect them in a permanent loop. The rule of ten wins is supposed to govern invasion, but the forte many times changes conditions and applies direct violence.

People are `H`; Shocatans, Tarcatans, Edenians, demons and other non-human carriers — `E`. Cybernetic changes of Lin Kuei members do not automatically create a new `A`: it is `~H` while saving the medium in the description. Milina, created by Shang Tsung from different biological conditions, is described as synthetic `E[mileena]` with local `U`, rather than a copy of Kitana's understanding.

Raiden acts eventfully as `E[raiden]` with `C`, at the same time receiving the status of god-protector `G[raiden]` in the description of people. Shinnok — is a fallen Elder God, whose actions can also be recorded through `E[shinnok]` and `C` operations without access to divine understanding by others. The Elder Gods set rules and intervene through Raiden, artifacts and signs, but do not provide a measure of the good of the worlds.

Souls are denoted `An`: Shang Tsung absorbs them, and sorcerers use them to revive the Dragon King's army. Extraction, absorption, and use for resurrection are local properties of `An` in this continuity, not universal operations on a soul. The resurrections of Sindel, Scorpion, and Noob Saibot are described as changes to the bearer's contour; preservation of `An`, memory, or appearance does not prove preservation of the former `U`. Extraction and absorption of souls are not identical to `!E`, `!V`, or direct comparison of understandings.

Liu Kang defeats Goro, Shang Zong, Shao Kang and Shinnok, but each victory leaves existing power infrastructures. The Deadly Alliance kills Liu Kang and resurrects the Dragon King's army. Shujinko spent decades collecting Kamidoga, mistaking the image of Damasha for the voice of the Elder Gods, but this helps to bring Onaga back. A trace of a false message changes his understanding only after a discrepancy is discovered.

The growing number of powerful warriors leads to Armageddon. Blaze must transfer power to the winner, and Taven and Dagon are given the opposite paths to avert disaster. The plan ends with Shao Kahn's victory over Blaze and his reign. Raiden sends a trail back to his own past, but the baseline does not reverse the devastation that has already occurred.

**UWI contour.**

```
M[mortal_kombat]
W/P[earth] <> M[outworld] + M[netherrealm] + M[edenia][portals,tournament]
C(E[shao_kahn]) -> ~M + !V
H[liu_kang] <> E[shang_tsung] + E[shao_kahn] + E[shinnok] -> (!W/P[earth]) = FALSE
E[shang_tsung] + E[quan_chi] -> !H[liu_kang] + ~V[army]
E[onaga][false_damashi] <> H[shujinko] -> ~H.U + +W/M/O[kamidogu]
C(E[blaze]) -> ~E + MAY?(!M/W)
E[raiden]@t[1] -> +O[message]@t[0]
Civ[earthrealm] <> Civ[outworld]
C(E[shao_kahn]) -> ~Civ[earthrealm]
Civ[earthrealm]/Basis[planet_earth,biological,technological]
Civ[outworld]/Basis[biological_outworld,technological]
Civ[netherrealm]/Basis[biological_netherrealm,technological]
```

## Ontology applicability check

- **Sufficiency** — `H/E/G`, `M`, `V`, `O`, `C` and `@t` describe worlds. souls Artifacts and Armageddon. The Raiden trail refers to the already open question of base time loops.
- **Axiom 1** — is fulfilled: the divine status, soul absorption, body change and false image of the Lady do not reveal the integral `U`. Shujinko discovers inconsistency through consequences and new interactions.
- **Axiom 2** — is loaded: Deaths and mergers of worlds are irreversible in the original story, but Raiden's message precedes its departure. Creating another continuity is not described as a complete rollback of the original `S(M)`.
- **Axiom 3** — is performed: Tournaments, souls, Kamidogu and messages act through tracks and interactions. The creation of Milina prepares a new medium without copying `E[kitana].U`.
- **Axiom 4** — satisfied: the description contains interaction between distinct cosmological or nested contours; this does not imply interaction between every pair of worlds.

## Gods

The One Being can be described as the source of worlds without obligatory subjectivity. Senior Gods — set `G[1..n]` with postulated `G.U`, inaccessible to media directly. Raiden, Argus and other gods of specific worlds at the event level allow description as `E` with `C`; The `G` status depends on the description chosen, not just the scale of the force.

## Superbeings

- `C(E[raiden])` — Through magic, portals and the guidance of the defenders changes the fate of several worlds and leaves a mark on the past.
- `C(E[shao_kahn])` — through tournaments, armies and the merging of spaces subordinates the worlds and destroys the carriers.
- `C(E[shinnok])` — Through the Underworld, Kuan Chi and invasions threaten the gods and the people of the worlds.
- `C(E[onaga])` — Through Kamidoga, Shudzhinko and the reborn army gets the opportunity to destroy worlds.
- `C(E[blaze])` — concentrates a force capable of changing or destroying the contour of all warring worlds.

## Civilizations

- `Civ[earthrealm]`, `Civ[outworld]`, and `Civ[netherrealm]` persist through rulers, tournaments, relics, and interworld passages. The merging of worlds and Armageddon cause `~Civ` or `!Civ`, but resurrecting warriors neither rolls back the destruction of their societies nor merges `U`.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earthrealm]`.** Earthrealm has the original environment `planet_earth`. Humans and other peoples justify `biological`, while the Lin Kuei, weapons, and technology justify `technological`; practices and operations on souls do not prove a necessary `field`.
- **`Civ[outworld]`.** Outworld is described as a separate realm, but not as an established planet, so no planetary foundation is added. Shokans, Tarkatans, and Edenians justify `biological_outworld`, while weapons, fortresses, and artifacts justify `technological`.
- **`Civ[netherrealm]`.** The Netherrealm likewise receives no planetary foundation without a described planet. Its inhabitants justify `biological_netherrealm`, while weapons and artifacts justify `technological`; portals do not create `cosmic`, and cults do not prove `field`.

**Ontology terms.**

- `Civ[earthrealm]/Basis[planet_earth,biological,technological]`
- `Civ[outworld]/Basis[biological_outworld,technological]`
- `Civ[netherrealm]/Basis[biological_netherrealm,technological]`

## Answers to key questions

**→ Key question 1:** Worlds are connected by portals, tournament rules and media transfer. Even the norm of limiting invasion becomes an instrument of conquest if its execution is controlled by the interested party.

**→ Key question 2:** Power, souls, and divine status do not reveal understanding. Cooperation among defenders is possible through joint actions, while a false message can direct a carrier for decades without direct control of `U`. Damashi's false image changes Shujinko through a trace's prolonged action and subsequent mismatch.

**→ Key question 3:** The winning cycle does not eliminate the structure of mutual destruction. Resilience requires independent control of the rules, limiting the use of souls and stopping the transfer of the entire fate of worlds to the winner of a single duel.

**→ Key question 4:** Absorbing `An` and restoring a body prove neither preservation of the former carrier nor of its `U`.

**→ Key question 5:** Raiden's message precedes its source and connects the original timeline with another continuity.

**→ Key question 6:** `Civ[earthrealm]`, `Civ[outworld]`, and `Civ[netherrealm]` persist through rulers, relics, and tournaments; the merging of worlds changes network boundaries, while resurrecting warriors restores neither destroyed societies nor shared `U`.

**→ Key question 7:** `Civ[earthrealm]/Basis[planet_earth,biological,technological]`; `Civ[outworld]/Basis[biological_outworld,technological]`; `Civ[netherrealm]/Basis[biological_netherrealm,technological]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

The Raiden message creates a trace that precedes its source and connects the original line to a different continuity. The example is attached to [Question 3 "Basic Time Loops"](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the 'Open questions' section of the "Open Questions" section; No new question is required.

Resurrections and Undead: Restoring the Bodies of Sindel, Scorpio, Nuba Saibot and the Dragon King's Army Does Not Prove Preservation `U`; A new carrier is possible in the restored form. Attached to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section section "Open questions".

The identity of the Soul and the vehicle: absorbed, withdrawn or returned `An` does not prove the preservation of the former `U` in either the resurrected or the undead. Attached to [Question 12 "Identity of the Soul and the Carrier in Rebirth and Operations with It"](../../ontology/questions.md#question-12-identity-of-the-soul-an-and-bearer-of-understanding-u-during-rebirth-and-operations-on-it-opened-in-v115-refined-in-v116) in the 'Open questions' section section "Open questions".
