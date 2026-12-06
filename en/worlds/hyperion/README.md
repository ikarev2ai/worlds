# Hyperion — Resurrection, time and liberation from the Technokernel

**Ontology version:** UWI v1.26

Dan Simmons's four novels and the novella Orphans of the Helix connect the pilgrimage to the Time Tombs, the Fall of the WorldWeb, Aenea's struggle against the Pax, and humanity's later development: restoring a body does not prove carrier preservation, and acting through a trace is not a transfer of understanding.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Hyperion | Dan Simmons | [`hyperion.md`](works/hyperion.md) | UWI v1.26 | Pilgrims, the cruciform, Rachel, and the Keats cybrid |
| The Fall of Hyperion | Dan Simmons | [`the-fall-of-hyperion.md`](works/the-fall-of-hyperion.md) | UWI v1.26 | The second Keats persona, Moneta, and destruction of the WorldWeb |
| Endymion | Dan Simmons | [`endymion.md`](works/endymion.md) | UWI v1.26 | The Pax, Aenea's path, and de Soya's repeated resurrections |
| The Rise of Endymion | Dan Simmons | [`the-rise-of-endymion.md`](works/the-rise-of-endymion.md) | UWI v1.26 | Aenea's communion, her death, and the revolt against the TechnoCore |
| Orphans of the Helix | Dan Simmons | [`orphans-of-the-helix.md`](works/orphans-of-the-helix.md) | UWI v1.26 | Spacefaring Ousters, the harvester, and Aenea's voluntary legacy |

## Main part

**Natural language.**

Hundreds of planets of Hegemonia are connected by long-range combat — by a network in which the Technokernel, a civilization of digital agents, lives. On the outer planet stand the Tombs of Time, moving backwards in time. Shrike will watch them. In the first book, seven pilgrims go to the Tombs and draw closer through stories. The cruciform parasite returns Paul Duret after his death, but the repeated restoration of the bikur led to the breakdown of memory and mind. Rachel Weintraub is getting younger every day. Cassad meets the real Coin in a combat simulation, and Brown Lamia loves Johnny's sybrid — A human body with a new digital persona created from Keats’ poems. On the Tree, the pain of Shrike's victims lives on and feels the pain.

In the second book, Keats' second person, Severn, perceives the pilgrims' events as dreams. It's a separate medium, not a copy. `U` Johnny. The technology core simulates the Auster attack on the World Wide Web. Maine Gladstone orders the destruction of long-range combat to free humanity, and causes the collapse of conventional civilization. Rachel's grown-up reveals that she — A coin, and carries its own infant form through the tombs. Saul goes with the baby to the future. Lamia is pregnant with Aenea, the daughter of human and digital persona Johnny.

After 274 years, the church and Pax offer functional immortality through a cruciform parasite. Raoul Endymion, Aeneas and android A. Bettic flees through recovered long-range battles, and their father, Captain de Soya, pursues them at the cost of repeated deaths and resurrections. Technokernel agent Nemes kills the hosts, and de Soya, through interaction with Aeneas, revises his task and helps the fugitives.

In the final book, Aeneas becomes a teacher. Her communion allows people to perceive the Binding Void and liberates them from the cruciform parasite, but does not copy its understanding. Pax begins the extermination of the Austers, and de Soya rebels after the deaths of the children. Aeneas dies after being tortured. Her final message through the Void becomes a trail for many carriers and causes a revolt against Pax and Technokernel. The temporal contour links this death to the two years of Aeneas and Raoul's life in another section of their personal sequences.

In Orphans of the Helix, more than 481 years later, the Pax has already been defeated. The ship Helix, carrying colonists of the Amoiete Spectrum Helix and governed by five digital agents, receives a distress signal. The crew meets Ousters whose inherited changes, electromagnetic wings, and use of stellar energy allow them to live in open space without ordinary shipboard life support. An ancient harvester destroys their orbital settlements, mistaking the people for an infection in the resource forest.

The crew could destroy the harvester but refrains until it has investigated the stake of its creators. Ces Ambre helps establish contact with billions of inhabitants of a planet inside a red giant through a gravitational language. They learn about the harm caused and reprogram the ship, while the humans reject their offer of collective self-destruction. Ces passes Aenea's legacy to the inhabitants of the orbital forest as a voluntary choice, not a forced transformation.

**UWI contour.**

```
M[hyperion]
A[core] ∈ D[farcasters]
D[farcasters] <> M[void_which_binds]
H[aenea] <> M[void_which_binds]
H[1..7] <> L[stories] -> ~H[1..7].U
W/O[cruciform] -> !H[host] -> +H[host][restored]
(H[host] = H[host][restored]) = UNKNOWN
TRANSMIT?(H[host].U,H[host][restored].U) = FALSE
H[rachel]@t[1] -> H[rachel]@t[0]
W/O[tombs]@t[1] -> W/O[tombs]@t[0]
H[kassad] <> S(W)
H[moneta] <> S(W)
H[moneta] = H[rachel]
+W/O[keats,poems] -> +D/A[johnny]
+W/O[keats,poems] -> +D/A[severn]
TRANSMIT?(A[johnny].U,A[severn].U) = FALSE
D/A[johnny] <> W/O[body]
!W/O[body] -> A[johnny] ∈ D[implant]
H[gladstone] -> !D[farcasters] -> ~W/P[1..n]
[H[raul],H[aenea],A[bettik]] <> D[farcasters]
H[aenea] <> H[1..n] -> ~H[1..n].U
H[aenea] <> H[1..n] -> !W/O[cruciform]
TRANSMIT?(H[aenea].U,H[1..n].U) = FALSE
!H[aenea] -> +O[trace] -> ~H[1..n].U
(E[shrike].U) = UNKNOWN
W/O[tree_of_pain] -> ~V
(!V) = FALSE
!D[farcasters] -> !Civ[hegemony]
Civ[technocore] = {A[1..n],τ[1..m]}
!H[aenea] -> +O[trace] -> ~Civ[human]
A[ai][1..5] <> H[helix_crew]
H[ouster] -> ~V[space_adaptation,electromagnetic_wings,stellar_energy]
W/O[harvester] -> !H[ouster] + ~W/O[orbital_forest]
H[helix_crew] -> MAY?(!W/O[harvester]) = FALSE
H[ces_ambre] <> E[cinder][1..n][L[gravity]] -> ~E[cinder][1..n].U
TRANSMIT?(H[ces_ambre].U,E[cinder][1..n].U) = FALSE
E[cinder][1..n] -> ~W/O[harvester]
H[ces_ambre] -> +W/O[aenean_blood]
MAY?(H[tree_ring] <> W/O[aenean_blood])
Civ[hegemony]/Basis[planet_earth,biological,technological]
Civ[technocore]/Basis[planet_earth,technological]
Civ[ouster]/Basis[planet_earth,biological_ouster,technological,cosmic]
Civ[amoiete]/Basis[planet_earth,biological,technological]
Civ[aenean]/Basis[planet_earth,biological,technological,field]
Civ[cinder]/Basis[biological_cinder,technological_cinder,cosmic]
```

## Ontology applicability check

- **Sufficiency** — `C` and `G` distinguish the scale of the Shrike's and Aenea's abilities from their cultural status; `D`, `O`, and carrier contours distinguish the farcaster network, human bodies, and digital personas. In Orphans of the Helix, `~V`, `A`, `Civ`, and `L[gravity]` describe biological adaptation, joint ship governance, and contact through another language. Time loops, the cost of `!A` relative to `!V`, and preserving `V` while destroying the conditions of `U` remain open.
- **Axiom 1** — holds: the pilgrims grow closer through stories, while Aenea's followers do so through communion and traces. Ces's empathic contact with the planet's inhabitants communicates information about consequences and changes their decisions through `L[gravity]`, but neither opens nor copies integral `U`. No contour provides direct access to another's `U`; the identity of a restored carrier and the presence of `U` in the Shrike cannot be measured externally.
- **Axiom 2 (load)** — Rachel, Coin, Tombs and the final sequence of Aeneas link different directions `W@t`. This is not a rollback of a reversible simulation. Changes in understanding persist.
- **Axiom 2 (load)** — The real coin from the future is inside the combat `S(W)`: the simulation ceases to be isolated, and its reversibility to the real carrier does not apply.
- **Axiom 3** — holds: Johnny and Severn are created from the same literary traces as distinct carriers; Aenea is born with her own `U`; the cruciform preserves form and memory but does not copy `U`; communion and the final message change other carriers through interaction and traces. The Ousters change the conditions of their own `V`, while Ces offers a nanotechnological trace as an opportunity for choice; neither biological adaptation nor Aenea's legacy is a transfer of ready-made understanding.
- **Axiom 4** — satisfied: natural and digital contours interact through subjects, objects, and traces; this does not imply interaction between every pair of worlds.

## Gods

Shrike receives the status `G` in the legends of pilgrims as the fulfiller of wishes and the limit of their understanding of the Tombs, while the event description uses `E[shrike]` with the unspecified `U`. Aeneas becomes a religious teacher, but remains `H[aenea]`: her abilities and status do not automatically make her `G`. The All-Mind Core project also does not prove the existence of an available `G.U`.

## Superbeings

- `C(E[shrike])` — Shrike moves in time, changes the conditions of life of many beings and performs mass operations `!V`; No mechanism installed.
- `C(A[core])` — Technokernel through long-range combat, cruciform parasites, sybrids and Pax affects hundreds of planets and many carriers.
- `C(H[aenea])` — Aenea uses the Binding Void to move without long-range combat and transmits the trail simultaneously to multiple carriers; It does not open `U` or copy its own.

## Civilizations

- `Civ[hegemony]` depends on farcasters, `Civ[technocore]` consists of digital agents, and the Pax later restores a different human network. Destroying the farcasters causes the Hegemony to disintegrate without universal `!H`; Aenea's posthumous trace creates new continuity without `Civ.U`.
- After the Pax, `Civ[amoiete]` preserves culture through colonization and interactions between humans and `A`, `Civ[ouster]` relies on inherited adaptation to space, and ancient `Civ[cinder]` sustains itself through the harvester and gravitational language. Their contact shows that biological, technological, and semantic development can be combined, while preserving a civilization does not require destroying an unfamiliar automatic contour.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[hegemony]`.** The human network originates from Earth and retains `planet_earth` as it spreads across worlds. Humans justify `biological`, while the fleet and farcasters justify `technological`; using the Void Which Binds as infrastructure does not create `field`.
- **`Civ[technocore]`.** The TechnoCore arose in Earth's computational environment and has `planet_earth`. Digital `A` and the farcaster network justify `technological`; exploiting the Void for transit and computation does not create `field`.
- **`Civ[ouster]`.** The Ousters originate from Earth but formed as a community of open space, so they combine `planet_earth` and `cosmic`. Their biological adaptation and inherited wings justify `biological_ouster`, while ships and orbital settlements justify `technological`.
- **`Civ[amoiete]`.** The Amoiete Spectrum has participants of earthly origin and therefore retains `planet_earth`. Biological colonists justify `biological`, while digital `A` and technology justify `technological`; artificial space settlements do not create `cosmic`, and Aenea's legacy without a necessary immaterial connection does not add `field`.
- **`Civ[aenean]`.** The Aenean community originates from human planetary societies with Earth as their original planet and therefore has `planet_earth`. Humans justify `biological`, while the nanotechnological communion trace justifies `technological`; the Void Which Binds directly forms their community and development, justifying `field`.
- **`Civ[cinder]`.** The world inside the red giant is the inhabitants' natural cosmic environment, so `cosmic` is assigned. The living network justifies `biological_cinder`, while the harvester and gravitational language justify `technological_cinder`.

**Ontology terms.**

- `Civ[hegemony]/Basis[planet_earth,biological,technological]`
- `Civ[technocore]/Basis[planet_earth,technological]`
- `Civ[ouster]/Basis[planet_earth,biological_ouster,technological,cosmic]`
- `Civ[amoiete]/Basis[planet_earth,biological,technological]`
- `Civ[aenean]/Basis[planet_earth,biological,technological,field]`
- `Civ[cinder]/Basis[biological_cinder,technological_cinder,cosmic]`

## Answers to key questions

**→ Key question 1:** Digital civilization connects the planets through a network of long-range fighters, and the destruction of this network changes the conditions of all connected worlds; The late Aeneas bypasses the same infrastructure through the Binding Void.

**→ Key question 2:** The pilgrims' stories, Lamia's contact with digital personas, and de Soya's interactions with Aenea change understanding without direct access to another's `U`. Stories, Aenea's communion, the shared journey, and the final message change understanding through interaction and traces, not through the transfer of ready-made `U`.

**→ Key question 3:** The immortality of the bikur, the resurrection of Pax and the Tree of Pain preserve Life at the cost of suffering or the collapse of conditions of understanding. Pax's crusade shows the destruction of carriers for the sake of power infrastructure.

**→ Key question 4:** The Johnny and Severn cybrids, carriers restored by the cruciform, and Aenea's birth distinguish form, a new carrier, and the unestablishable identity of the former `U`.

**→ Key question 5:** Rachel and Moneta, the Tombs, and Aenea's final sequence place demands on base-time causality and distinguish a carrier's personal sequence from a reversible rollback of the world.

**→ Key question 6:** Later civilizations maintain continuity in different ways: the Amoiete Spectrum preserves cultural traces, the Ousters transmit biological adaptations, and Aenea's legacy offers voluntary practices without `Civ.U`. Shared origin does not make these societies a single `Civ`.

**→ Key question 7:** `Civ[hegemony]/Basis[planet_earth,biological,technological]`; `Civ[technocore]/Basis[planet_earth,technological]`; `Civ[ouster]/Basis[planet_earth,biological_ouster,technological,cosmic]`; `Civ[amoiete]/Basis[planet_earth,biological,technological]`; `Civ[aenean]/Basis[planet_earth,biological,technological,field]`; `Civ[cinder]/Basis[biological_cinder,technological_cinder,cosmic]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

In Keats sybrids, the body is alive and human, and the carrier — `A ∈ D`: the price of death of the body (`!V` or `!W/O`) relative to the destruction of the carrier (`!A`) remains uncertain. It is recorded in the "Open questions" section ([Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) in the 'Open questions' section).

Carriers and tracks cross base time in different directions: Rachel grows younger and becomes a coin. The tombs and Shrike are going backwards. The coin comes from the future into the simulation. Aenea's final sequence links her death to Raoul's previous encounters. Fixed in the "Open questions" section ([Question 3 "Hinges of base time"](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the 'Open questions' section).

A life saved without understanding: The tree of pain and the immortality of the bikur with the decay of the mind require criteria for `V`, preserved with the destruction of conditions of understanding. It is recorded in the "Open Questions" section ([Question 5 "Life Saved Without Understanding"](../../ontology/questions.md#question-5-life-preserved-v-without-understanding-u) in the 'Open questions' section).

The restoration of the body by the cruciate parasite, including the serial resurrection of de Soya, does not prove the preservation of the former. `H.U`. The identity of the carrier in the restoration of the body is recorded in the "Open questions" section ([Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section).
