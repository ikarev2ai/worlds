# The Elder Scrolls — Sleeper's Sleep and Reversible Errors

**Ontology version:** UWI v1.26

World, which is a dream (simulation): its inhabitants can realize it from the inside, the player on the outside makes reversible mistakes for the sake of irreversible understanding, and Numidium branches time itself.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| The Elder Scrolls II: Daggerfall | Bethesda Game Studios | [`daggerfall.md`](works/daggerfall.md) | UWI v1.26 | Numidium and the Dragon Rupture |
| The Elder Scrolls III: Morrowind | Bethesda Game Studios | [`morrowind.md`](works/morrowind.md) | UWI v1.26 | CHIM, Lorhan's heart and player kickbacks |

## Main part

**Natural language.**

World TES is claimed to be a Sleeper's Dream — that is, a simulation. CHIM — the state of the inhabitant who has realized the nature of the world from within without going out, and has maintained himself ("I am"): the awareness of the reversibility of the medium without destroying the medium (Vivek). From the outside, the player receives the same circuit technically: save and download — literal rollback of the local simulation time (`S(M)@t[1] -> !S(M)[error] -> S(M)@t[0]`), Reversible errors for the sake of an irreversible shift in the understanding of the player.

The heart of Lorhan — the trace of a dead god, an object that changes carriers: the Tribunal and Dagoth Ur received divinity through contact with him; The missing two dimensions left only traces (ruins, Numidium). Activation of Numidium causes the Dragon Rupture — baseline time of the world is branching: one event gets several conflicting outcomes at once.

Lore adds destruction: the Tribunal's power is based on the murder of Nerevar and the appropriation of the power of the Heart.

**UWI contour.**

```
M[the_elder_scrolls]
E[vivec] <> S(M); E[vivec].U
H[player] <> S(M); !S(M)[error] -> S(M)@t[0]
REVERSIBLE?(S(M)@t[1],S(M)@t[0])
REVERSIBLE?(W/H[player].U@t[1],W/H[player].U@t[0]) = FALSE
E <> M/O[heart] -> C(E) + ~E.U
M/O[numidium] -> W@t[0] -> W@t[1][a] AND W@t[0] -> W@t[1][b]
Civ[empire]@t[0] -> Civ[empire]@t[1][a]
Civ[empire]@t[0] -> Civ[empire]@t[1][b]
Civ[empire]/Basis[planet_nirn,biological_nirn,technological_nirn]
Civ[dwemer]/Basis[planet_nirn,biological_nirn,technological_dwemer]
```

## Ontology applicability check

- **Sufficiency** — `S(M)`, `M/O`, `G` and `C` describe the dream of the Sleeper. Traces of a Dead God and Obtaining Divine Status Multiple outcomes of one `W@t` current notation does not cover.
- **Axiom 1** — is performed: awareness of the world by the inhabitant does not open `U` Sleeping does not make Vivek's understanding of the player comparable directly.
- **Axiom 2** — is performed for downloads: the simulated states and `E.U` are reversible. The experience of the player `~H.U` is irreversible. CHIM describes the awareness of this asymmetry from within, not the transformation of `E` into `G` per se.
- **Axiom 2 (load)** — Dragon rupture will branch the base time, not being the usual rollback of a local simulation.
- **Axiom 3** — is executed: The heart as a trace changes carriers through contact; Disappeared two dimensions continue to influence through the ruins and Numidium without copying `U`.
- **Axiom 4** — satisfied: Vivec `E[vivec]` and the player `H[player]` interact with the simulation `S(M)`: the former recognizes the world’s nature from within, while the latter rolls it back by loading a save.

## Gods

The dead Lorhan and the inhabitants of the Tribunal are given the status `G` in the descriptions of the carriers `U`. At the event level, Vivek, the remaining members of the Tribunal and Dagot Ur remain `E` with `C`, acquired through `M/O[heart]`; Divinity is not derived only from the scale of power.

## Superbeings

- `C(E[tribunal])` — The Tribunal through the Heart changes the laws and destinies of a substantial part of the world.
- `C(E[dagothur])` — Dagot Ur uses the same source for large-scale effects on carriers and the environment.
- `C(E[vivec])` — combines influence on the world with awareness of its simulated nature. `C` and CHIM describe different properties and are not identified.

## Civilizations

- `Civ[empire]`, provincial societies, and the Aldmeri Dominion are connected by religion, magic, and written traces. The vanished `Civ[dwemer]` survives only in ruins, automatons, and Numidium, without continuation of its bearers. The Dragon Break permits incompatible histories of `Civ` within one event; the identity of their previous and subsequent states remains a matter for the description.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[empire]`.** Nirn is the Empire's original planet, so `planet_nirn` is assigned. Humans, mer, and beastfolk justify `biological_nirn`, while cities, forges, and ordinary mechanisms justify `technological_nirn`; temples, CHIM, and awareness of the simulation do not prove `field`.
- **Vanished `Civ[dwemer]`.** The Dwemer shared the planetary environment `planet_nirn` and the biological nature of other peoples, but their ruins, automatons, the Heart of Lorkhan, and Numidium form an independent technical tradition `technological_dwemer`. Other peoples use their preserved objects, but this does not erase the difference in origin.

**Ontology terms.**

- `Civ[empire]/Basis[planet_nirn,biological_nirn,technological_nirn]`
- `Civ[dwemer]/Basis[planet_nirn,biological_nirn,technological_dwemer]`

## Answers to key questions

**→ Key question 1:** sleep or simulation allows both the inner contour of the inhabitant and the outer contour of the player; Their attitude towards reversibility differs.

**→ Key question 2:** Contact with a divine description occurs through artifacts and traces; it changes `E.U` and a carrier's capabilities without opening `G.U` to objective observation. CHIM and recognizing the simulation's error change understanding through realization and lived experience.

**→ Key question 3:** The acquisition of `C` through murder remains `!V`; . The divine status does not make the destruction of the carrier a stable basis of interaction.

**→ Key question 4:** Vivec remains `E` even with divine status; recognizing the simulation does not make him `G`.

**→ Key question 5:** Reloading and the Dragon Break distinguish rollback of `S(M)` from branching of base time.

**→ Key question 6:** `Civ[empire]` and provincial societies persist through religion, magic, and written traces; the Dragon Break permits incompatible histories without automatically identifying previous and subsequent states.

**→ Key question 7:** `Civ[empire]/Basis[planet_nirn,biological_nirn,technological_nirn]`; `Civ[dwemer]/Basis[planet_nirn,biological_nirn,technological_dwemer]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

Branching of base time (Dragon Rupture): Several contradictory outcomes of a single bar `W@t` — are related to time loops, but without moving media. Attached to [Question 3 "Hinges of base time"](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the 'Open questions' section of the "Open questions" section as an extension of the case.
