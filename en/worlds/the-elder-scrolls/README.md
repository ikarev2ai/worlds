# The Elder Scrolls — Sleeper's Sleep and Reversible Errors

**Ontology version:** UWI v1.25

World, which is a dream (simulation): its inhabitants can realize it from the inside, the player on the outside makes reversible mistakes for the sake of irreversible understanding, and Numidium branches time itself.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| The Elder Scrolls II: Daggerfall | Bethesda Game Studios | [`daggerfall.md`](works/daggerfall.md) | UWI v1.25 | Numidium and the Dragon Rupture |
| The Elder Scrolls III: Morrowind | Bethesda Game Studios | [`morrowind.md`](works/morrowind.md) | UWI v1.25 | CHIM, Lorhan's heart and player kickbacks |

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
Civ[empire]/Basis[biological,technological]
Civ[empire]/Basis[biological,spiritual]
```

## Ontology applicability check

- **Sufficiency** — `S(M)`, `M/O`, `G` and `C` describe the dream of the Sleeper. Traces of a Dead God and Obtaining Divine Status Multiple outcomes of one `W@t` current notation does not cover.
- **Axiom 1** — is performed: awareness of the world by the inhabitant does not open `U` Sleeping does not make Vivek's understanding of the player comparable directly.
- **Axiom 2** — is performed for downloads: the simulated states and `E.U` are reversible. The experience of the player `~H.U` is irreversible. CHIM describes the awareness of this asymmetry from within, not the transformation of `E` into `G` per se.
- **Axiom 2 (load)** — Dragon rupture will branch the base time, not being the usual rollback of a local simulation.
- **Axiom 3** — is executed: The heart as a trace changes carriers through contact; Disappeared two dimensions continue to influence through the ruins and Numidium without copying `U`.

## Gods

The dead Lorhan and the inhabitants of the Tribunal are given the status `G` in the descriptions of the carriers `U`. At the event level, Vivek, the remaining members of the Tribunal and Dagot Ur remain `E` with `C`, acquired through `M/O[heart]`; Divinity is not derived only from the scale of power.

## Superbeings

- `C(E[tribunal])` — The Tribunal through the Heart changes the laws and destinies of a substantial part of the world.
- `C(E[dagothur])` — Dagot Ur uses the same source for large-scale effects on carriers and the environment.
- `C(E[vivec])` — combines influence on the world with awareness of its simulated nature. `C` and CHIM describe different properties and are not identified.

## Civilizations

- `Civ[empire]`, provincial societies, and the Aldmeri Dominion are connected by religion, magic, and written traces. The Dragon Break permits incompatible histories of `Civ` within one event; the identity of their previous and subsequent states remains a matter for the description.

## Foundations of development (`Basis`)

- The living nature of participants in `Civ[empire]` requires `Basis[biological]`, while reproducible technology and infrastructure add `Basis[technological]`. Reproducible religious teachings and practices add `Basis[spiritual]`; magic alone does not create this basis and does not require shared faith.

## Answers to key questions

**→ Key question 1:** sleep or simulation allows both the inner contour of the inhabitant and the outer contour of the player; Their attitude towards reversibility differs.

**→ Key question 2:** Contact with a divine description occurs through artifacts and traces; it changes `E.U` and a carrier's capabilities without opening `G.U` to objective observation. CHIM and recognizing the simulation's error change understanding through realization and lived experience.

**→ Key question 3:** The acquisition of `C` through murder remains `!V`; . The divine status does not make the destruction of the carrier a stable basis of interaction.

**→ Key question 4:** Vivec remains `E` even with divine status; recognizing the simulation does not make him `G`.

**→ Key question 5:** Reloading and the Dragon Break distinguish rollback of `S(M)` from branching of base time.

**→ Key question 6:** `Civ[empire]` and provincial societies persist through religion, magic, and written traces; the Dragon Break permits incompatible histories without automatically identifying previous and subsequent states.

**→ Key question 7:** Biological peoples have `Basis[biological,technological]`, while reproducible religious teachings and practices add `Basis[spiritual]`; magical complexity does not establish a sustainable future without preserving bearers.

## Open questions

Branching of base time (Dragon Rupture): Several contradictory outcomes of a single bar `W@t` — are related to time loops, but without moving media. Attached to [Question 3 "Hinges of base time"](../../ontology/questions.md#question-3-base-time-loops-wt) of the "Open questions" section as an extension of the case.
