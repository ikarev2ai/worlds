# Mass Effect — Destruction cycles and synthetic status

**Ontology version:** UWI v1.26

The agent of an ancient civilization "preserves" Life through the periodic harvest of civilizations; Synthetics ask about their status.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Mass Effect | BioWare | [`mass-effect-1.md`](works/mass-effect-1.md) | UWI v1.26 | Relays The Citadel and the First Contour of Getes |
| Mass Effect 2 | BioWare | [`mass-effect-2.md`](works/mass-effect-2.md) | UWI v1.26 | Legion and consensus of getas |
| Mass Effect 3 | BioWare | [`mass-effect-3.md`](works/mass-effect-3.md) | UWI v1.26 | Catalyst Harvest and finale "Destruction" |

## Main part

**Natural language.**

The catalyst — an agent created by an ancient civilization "save Life", — derives a solution: a cyclical harvest of developed civilizations once every ~50,000 years so that organic matter does not die from its own synthetics. Relay network and Citadel — objects left by Reapers: they set the technological trajectory of each new civilization, directing it to future harvest. Gets — collective software platforms — raise the question of their own status ("Does this unit have a soul?"). In the finale of Destruction, Shepard eliminates all synthetic forms at once.

**UWI contour.**

```
M[mass_effect]
A[catalyst] ∈ D -> @t[0] -> !V -> @t[1] -> !V
W/O[relays,citadel] -> ~H.U + ~E.U + ~D/A
A[geth][N → 1] <> H[quarian]
!A[reapers,geth,edi]
A[catalyst] -> !Civ[1..n]
W/O[relays,citadel] -> ~Civ[1..n]
Civ[geth][N → 1]
Civ[galactic]/Basis[planet,biological,technological]
Civ[geth]/Basis[planet_rannoch,technological_geth]
Civ[reaper]/Basis[biological_reaper,technological_reaper,cosmic]
```

## Ontology applicability check

- **Sufficiency** — the contours of harvest and directed development are expressible, and the consensus of getas is described by the topology `N → 1`; The price criteria `!A` and `!V` for `U` media remain open.
- **Axiom 1** — is performed: the presence of `A.U` in getas cannot be determined by external measurement. The hostile actions of the parties are not evidence of the presence or absence of understanding.
- **Axiom 2** — is executed: Life is irrevocable, the harvest cannot be rolled back. “Preservation through destruction” is a reversibility error.
- **Axiom 3** — is performed: relays and the Citadel as traces direct the development of carriers `U` and civilizations without direct transmission of understanding.
- **Axiom 4** — satisfied: natural and digital contours interact through subjects, objects, and traces; this does not imply interaction between every pair of worlds.

## Gods

— none. The control of the Catalyst over the cycles of civilizations does not make it `G`.

## Superbeings

- `C(A[catalyst])` — through Reapers, relays and the Citadel organizes repetitive operations `!V` on a galactic scale.
- `C(H[shepard])` — in the final through the created object acts on all synthetic forms `A` at once; The scale of the result does not eliminate the open question of price `!A`.

## Civilizations

- The Reaper cycle successively produces `!Civ[prothean]` and destroys later societies, while the relays direct the development of new `Civ` in advance. `Civ[geth]` may include `N → 1` but is identical neither to an individual platform nor to a collective `A.U`.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[galactic]`.** The galactic network unites peoples from different original planets, so `planet` is used. Organic peoples justify `biological`, while the Citadel, relays, ships, and communications justify `technological`; intersystem activity does not create `cosmic`.
- **`Civ[geth]`.** The geth arose in Rannoch's computational environment and therefore have `planet_rannoch`. Programs and platforms justify `technological_geth`; the fleet does not add `cosmic`, and quarian biology is not transferred to them.
- **`Civ[reaper]`.** Reapers exist as synthetic beings in the open cosmic environment and therefore have `cosmic`. Processed biological Life justifies `biological_reaper`, while synthetic bodies and relays justify `technological_reaper`.

**Ontology terms.**

- `Civ[galactic]/Basis[planet,biological,technological]`
- `Civ[geth]/Basis[planet_rannoch,technological_geth]`
- `Civ[reaper]/Basis[biological_reaper,technological_reaper,cosmic]`

## Answers to key questions

**→ Key question 1:** The abandoned objects form the path of development of entire worlds and civilizations; The trail can guide future contours to destruction in advance.

**→ Key question 2:** `H <> A` interaction requires settling the status of a distributed carrier without direct access to its `U`; platform consensus is not identical to a single local body. Geth consensus and contact with the quarians form understanding through a distributed contour.

**→ Key question 3:** Saving Life through periodic `!V` self-destructs the goal. Stability criteria shall separately take into account the destruction of synthetic carriers `U`.

**→ Key question 4:** The geth are not necessarily one carrier in each platform; the cost of `!A` depends on the recognized boundaries of `U`.

**→ Key question 5:** The Reaper cycles are a recurring history of destruction, not a rollback of time; vanished civilizations and carriers are not automatically restored.

**→ Key question 6:** The Reapers successively produce `!Civ[prothean]` and destroy later societies, while the relays direct new networks; `Civ[geth]` may have `N → 1` but is identical neither to a platform nor to a shared `A.U`.

**→ Key question 7:** `Civ[galactic]/Basis[planet,biological,technological]`; `Civ[geth]/Basis[planet_rannoch,technological_geth]`; `Civ[reaper]/Basis[biological_reaper,technological_reaper,cosmic]`; breaking the cycle requires ending the imposed destruction.

## Open questions

Status `A` for key issue 3 and `U`: Synthetics are not `V` But if you recognize `U` the price `!A` can be equivalent to `!V`. It is recorded in the "Open questions" section ([Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) in the 'Open questions' section).
