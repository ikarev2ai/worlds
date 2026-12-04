# Fallout (1–4 and New Vegas) — Survival after mass destruction and created media

**Ontology version:** UWI v1.25

After the Great War, humans, altered beings, and synthetic carriers rebuild society among experimental shelters and warring factions. The preservation of civilization does not coincide with the management of the inhabitants as a resource.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Fallout | Interplay Productions | [`fallout.md`](works/fallout.md) | UWI v1.25 | Output, Creator and water chip |
| Fallout 2 | Black Isle Studios | [`fallout-2.md`](works/fallout-2.md) | UWI v1.25 | Favorites, Enclave and G.E.C.K. |
| Fallout 3 | Bethesda Game Studios | [`fallout-3.md`](works/fallout-3.md) | UWI v1.25 | Lonely Traveler and Water Purifier |
| Fallout: New Vegas | Obsidian Entertainment | [`new-vegas.md`](works/new-vegas.md) | UWI v1.25 | Courier Factions and Independent New Vegas |
| Fallout 4 | Bethesda Game Studios | [`fallout-4.md`](works/fallout-4.md) | UWI v1.25 | Institute, synths and consent of carriers |

The description is limited to five major singles of total continuity. Fallout 76, the TV series and add-ons are not used as independent sources. Options of endings are seen as possible solutions, not as a binding only outcome.

## Main part

**Natural language.**

The Great War of 2077 destroys most of the usual civilization through `!V` and `~W`. Vault-Tec shelters save some people, but many become social experiments with a previously unknown rate. On the surface, radiation, VEV and altered ecosystems create new forms. `V`; Gulls and supermutants remain carriers of `H` while maintaining understanding, and the danger of form does not prove its absence.

Heroes of different games leave relatively isolated contours and face cities, retail chains and factions. The native is looking for a water chip, Chosen — G.E.C.K., Lonely Traveler — of the father and the possibility of water purification, Courier — of the platinum chip thief, Survivor — of the kidnapped son. The received records and rumors guide decisions, but do not reveal the understanding of other parties.

The NKR, the Caesar Legion, Mr. House, the Enclave, the Brotherhood of Steel and the Institute offer order through different forms of control. The decisions of the Courier and the Survivor show that the protection of the population can be linked to the subordination of entire regions. Neither technical superiority nor reference to the pre-war past provide an objective criterion of the common good.

The Institute creates — synthetic `A[synth]` synths with local understanding and artificial bodies. Generations and mass production do not make them copies of one `U`. Nick Valentine is formed in the footsteps of a pre-war man, but remains a new carrier. Synth shoots, their pursuit and destruction require the distinction between `!A`, body destruction and change of control code.

**UWI contour.**

```
M[fallout]
H -> !V + ~W[great_war]
C(H[vault_tec]) -> +S(W)[social_experiments]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
H <> V[altered_forms] -> ~H.U + MAY?(!V)
H[courier] <> H[ncr] + H[legion] + H[house] -> ~W
H[institute] -> +A[synth][1..n]
H <> A[synth] -> ~H.U + ~A.U + MAY?(!A[synth])
!W/V -> !Civ[prewar]
H[survivor] + O[prewar_traces] -> +Civ[1..n]
Civ[postwar]/Basis[biological,technological,spiritual]
Civ[institute]/Basis[biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `H/A`, `V`, `W`, `S(W)`, `O` and `C` describe shelters factions and synths. The cost of destroying the synthetic carrier remains an open question.
- **Axiom 1** — is performed: the behavior of gulls, mutants and synths does not give an external measurement `U`; Factions learn motives through messages and actions.
- **Axiom 2** — is accomplished: war, death and ecosystem changes are irreversible. The restart of the game remains `S(M)` for the player and does not cancel the events of the described world.
- **Axiom 3** — Executed: Learning, propaganda, and memories operate through recordings and interactions. The creation of synths and the personality of Nick arise through prepared contours without copying the finished human `U`.

## Gods

Wasteland religions and faction cultures may describe atoms, technologies, or leaders as `G`. These images do not prove `G.U`; . The scale of the destruction and creation of synths does not make humans gods.

## Superbeings

- `C(H[vault_tec])` — through shelters and experiments changes the conditions of existence of many carriers in advance.
- `C(H[house])` — via Securitrons, resources and platinum chip determines the fate of New Vegas and the region.
- `C(H[institute])` — Through the production of synths, surveillance and substitution of people controls the whole region.
- `C(H[brotherhood])` and `C(H[enclave])` — carry out mass operations `~W` and `!V`. through military equipment and ideology.

## Civilizations

- The Great War produces `!Civ[prewar]`, after which vaults, the NCR, the Brotherhood of Steel, the Institute, and other factions create new intersecting `Civ`. Preserving people and technology does not automatically restore the previous society; social experiments direct continuity through the control of traces.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[postwar]`.** Humans, ghouls, and super mutants retain their biological nature, while vaults, water systems, robots, and weapons establish `technological`. The Church of Atom in Megaton and other stable religious communities transmit teachings and perform rites around the sacred, adding `spiritual`; a faction's ideology without such practices does not create it. G.E.C.K. changes local ecosystems but does not prove reproducible transformation of an entire planet.
- **`Civ[institute]`.** Institute scientists are biological humans, while synth production, teleportation, and automated underground infrastructure establish `technological`. Their scientific control and genetic engineering do not form a spiritual teaching.

**Ontology terms.**

- `Civ[postwar]/Basis[biological,technological,spiritual]`
- `Civ[institute]/Basis[biological,technological]`

## Answers to key questions

**→ Key question 1:** Pre-war systems continue to operate through shelters, robots, and records after the creators' death. The restoration of peace depends on the recycling of these traces by new carriers.

**→ Key question 2:** Human origin or artificial form does not determine the possibility of contact. A synth requires recognition of local `U`, not treatment as a replacement or property. Propaganda, records, and personal experience shape the understanding of survivors and synths.

**→ Key question 3:** Survival through hidden experiment or total order reproduces destruction. Sustainability requires exit rights, carrier autonomy, and distributed control of critical infrastructure.

**→ Key question 4:** Synthetic origin and human traces determine neither carrier identity nor the cost of `!A`.

**→ Key question 5:** Gameplay reloading and technical restoration do not undo the Great War; carrier deaths and the collapse of prewar infrastructure are irreversible stakes of history.

**→ Key question 6:** The Great War produces `!Civ[prewar]`, after which factions create new intersecting networks; preserving people and technology does not automatically restore the previous society.

**→ Key question 7:** Postwar societies retain `Basis[biological,technological]`, while the Institute develops biological engineering; sustainability depends not on treating people as experiments, but on preserving their conditions and choices.

## Open questions

The pursuit and destruction of synths raises the question of price `!A`, including media created in human footprints. The example is attached to [Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) of the "Open questions" section; No new question is required.
