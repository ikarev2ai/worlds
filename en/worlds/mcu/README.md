# Marvel Cinematic Universe (MCU) — Interaction of Worlds and Super Beings

**Ontology version:** UWI v1.26

A single network of interconnected films: Earth, other planets, cosmic civilizations, divine descriptions and alternate realities influence each other through subjects, artifacts and time travel.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| The Avengers | Marvel Studios | [`the-avengers.md`](works/the-avengers.md) | UWI v1.26 | Tesseract and Worldwide Portal |
| Avengers: Age of Ultron | Marvel Studios | [`avengers-age-of-ultron.md`](works/avengers-age-of-ultron.md) | UWI v1.26 | Ultron and Vision |
| Doctor Strange | Marvel Studios | [`doctor-strange.md`](works/doctor-strange.md) | UWI v1.26 | Time Stone and Dormammu |
| Guardians of the Galaxy Vol. 2 | Marvel Studios | [`guardians-of-the-galaxy-vol-2.md`](works/guardians-of-the-galaxy-vol-2.md) | UWI v1.26 | Ego and planetary `C` |
| Avengers: Infinity War | Marvel Studios | [`avengers-infinity-war.md`](works/avengers-infinity-war.md) | UWI v1.26 | Destroying half of Life |
| Avengers: Endgame | Marvel Studios | [`avengers-endgame.md`](works/avengers-endgame.md) | UWI v1.26 | Time and branch travel |
| Eternals | Marvel Studios | [`eternals.md`](works/eternals.md) | UWI v1.26 | Celestials and the cost of creating Life |
| WandaVision | Marvel Studios | [`wandavision.md`](works/wandavision.md) | UWI v1.26 | Local reality and loss |
| Doctor Strange in the Multiverse of Madness | Marvel Studios | [`doctor-strange-multiverse-of-madness.md`](works/doctor-strange-multiverse-of-madness.md) | UWI v1.26 | Alternative media and worlds |
| Thor: Love and Thunder | Marvel Studios | [`thor-love-and-thunder.md`](works/thor-love-and-thunder.md) | UWI v1.26 | Pantheon and Cultural Status `G` |

## Main part

**Natural language.**

In the MCU, humans, digital agents, and other entities operate: Jarvis, Ultron, and Vision have their own `A.U`; Asgardians, Titans, Celestials, and inhabitants of other worlds interact with humans as `E`. Earth, Asgard, other planets, and the Quantum Realm are connected by space technologies, portals, and artifacts. The fictional world `M` contains multiple universes `M/Uni[1..n]`. Planets are localized within a specific universe, while contact and the transfer of traces between alternate realities connect different `Uni`.

The Infinity Stones, the Glove, the Tesseract, and the Eye of Agamotto allow subjects to change their environment, move between worlds, and influence life and time. The culmination of the conflict with Thanos — The destruction of half of Life as an attempt to “balance” the universe. Thanos' mistake — Relation to the living world as a reversible simulation: resource equilibrium cannot be restored at the price of a `!V`.

Time travel and the reversal of the Time Stone create a different type of load: traces and carriers are in the past, and events receive alternative outcomes. This is different from a reversible rollback inside an isolated simulation.

**UWI contour.**

```
M[mcu]
M/Uni[1..n]: [M/Uni[i]/P[earth],M/Uni[i]/P[asgard],M/Uni[i]/P[x]]
H <> [A[jarvis],A[ultron],A[vision]]
H <> [E[asgardian],E[thanos],E[celestial]]
H/E <> M/O[infinity_stones,portals] -> [~W,~M,~V]
E[thanos] <> M/O[gauntlet] -> !M/Uni[i]/V[half]
M/O[time_stone] -> W@t[1] -> W@t[0]
H/E <> M/Uni[i] -> +O[trace]@M/Uni[j]
Civ[earth] <> Civ[asgard] + Civ[kree]
!W/V[half] -> ~Civ[1..n]
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[asgard]/Basis[planet_asgard,biological_asgard,technological_asgard]
Civ[kree]/Basis[planet_hala,biological_kree,technological_kree]
```

## Ontology applicability check

- **Sufficiency** — `H/A/E` `M/Uni[1..n]`, `O`, `C` and `G` are sufficient to describe civilizations. artifacts, Divine statuses and large-scale influences. Base time travel and alternative outcomes require clarification `T`.
- **Axiom 1** — is executed: the interactions of people, agents and other entities do not give the parties a direct comparison `U`; Even a common goal does not guarantee coincidence of understanding.
- **Axiom 2** — is loaded: `V` and the experience `~H.U` is irreversible. But the Time Stone, Traveling into the past and branching realities go beyond the simple rollback model `S(...)@t[0]`.
- **Axiom 3** — executed: artifacts and footprints change worlds and understanding through `<>` They do not copy `U` between media.
- **Axiom 4** — satisfied: the description contains interaction between distinct cosmological or nested contours; this does not imply interaction between every pair of worlds.

## Gods

Asgardians and the inhabitants of the universal pantheon can receive the status `G` in the descriptions of carriers `U`. At the level of the event circuit One, Thor and Zeus remain `E` with superpowers `C`: the divine title and scale of force do not prove the status of the ultimate base. `G` here denotes a position in a cultural description, not the objective apex of a hierarchy of beings.

## Superbeings

- `C(E[thanos])` — through `M/O[gauntlet]` affects the Life of the Universe. The `C` source is in the artifact.
- `C(E[ego])` and `C(E[celestial])` — change planets and cosmic forms of Life. The mechanisms are related to their nature, but are not the `G`. criterion.
- `C(E[dormammu])` — affects the whole reality through the absorption of worlds.
- `C(H[wanda])` — A person with the superpower to change reality and influence multiple media `U`.
- `C(H[doctor_strange])` — is realized through magical practices and `M/O[eye_of_agamotto]`, including exposure to time.

## Civilizations

- `Civ[earth]`, `Civ[asgard]`, `Civ[kree]`, and other cosmic societies are connected by artifacts, migration, and wars. Thanos's snap causes mass `!V` and `~Civ`, but not a single `!Civ` for all worlds; the destruction of Asgard does not automatically destroy all its carriers and traces.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is the original environment of humans and the earthly network, so `planet_earth` is assigned. Humans and transformed beings justify `biological`, while AI, ships, and technology justify `technological`; expeditions and mystical arts add neither `cosmic` nor `field` to the entire network.
- **`Civ[asgard]`.** Asgard is the original environment of the Asgardian network, so `planet_asgard` is used. Asgardians justify `biological_asgard`, while the Bifrost, ships, and technology justify `technological_asgard`; rites and ideas of Valhalla do not create `field`.
- **`Civ[kree]`.** Hala is the Kree's original planet, so `planet_hala` is assigned. The Kree justify `biological_kree`, while military and technical infrastructure justifies `technological_kree`; interstellar scale does not create `cosmic`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[asgard]/Basis[planet_asgard,biological_asgard,technological_asgard]`
- `Civ[kree]/Basis[planet_hala,biological_kree,technological_kree]`

## Answers to key questions

**→ Key question 1:** Worlds interact through portals, artifacts, subject journeys and transportable tracks. The interconnectedness of realities does not eliminate their difference and irreversibility of consequences.

**→ Key question 2:** Joint actions by `H`, `A`, and `E` are possible without direct access to another's `U`: trust and conflict arise through language, actions, and shared traces. Artifacts and interworld contacts change carriers through traces and joint actions.

**→ Key question 3:** the `C` scale does not justify the destruction of `U` or `V`; media; Sustainable interaction requires alignment of goals and joint protection of the conditions of existence of worlds.

**→ Key question 4:** Jarvis, Ultron, and Vision are distinct digital carriers, and alternate people do not share a single `U`.

**→ Key question 5:** The Time Stone, time travel, and the branching of realities distinguish the reversal of an event from a new history.

**→ Key question 6:** `Civ[earth]`, `Civ[asgard]`, `Civ[kree]`, and other societies maintain distinct networks through artifacts and institutions; the snap causes mass `!V` and `~Civ`, but not a single destruction of all civilizations.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `Civ[asgard]/Basis[planet_asgard,biological_asgard,technological_asgard]`; `Civ[kree]/Basis[planet_hala,biological_kree,technological_kree]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

The movement of carriers and traces back along `W@t`, the reversal of events by the Time Stone and the branching of realities load Axiom 2. Refers to [Question 3 "Hinges of base time"](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the "Open questions" section.
