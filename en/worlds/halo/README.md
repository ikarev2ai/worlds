# Halo (main games) — Ancient weapons, synthetic carriers and legacy of destruction

**Ontology version:** UWI v1.26

Humans, the Covenant, the Flood, and created minds fight for the legacy of the Forerunners. Halo rings are capable of destroying intelligent life in the galaxy, and Cortana and the Weapon show that a common digital prototype does not create a common understanding.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Halo: Combat Evolved | Bungie | [`combat-evolved.md`](works/combat-evolved.md) | UWI v1.26 | First ring, Flood and 343 Guilty Spark |
| Halo 2 | Bungie | [`halo-2.md`](works/halo-2.md) | UWI v1.26 | Arbitrator, Tomb and disintegration of the Covenant |
| Halo 3 | Bungie | [`halo-3.md`](works/halo-3.md) | UWI v1.26 | Ark and Ring Launch Stop |
| Halo: Reach | Bungie | [`reach.md`](works/reach.md) | UWI v1.26 | Noble Team victim and Cortana delivery |
| Halo 4 | 343 Industries | [`halo-4.md`](works/halo-4.md) | UWI v1.26 | Didact, Composer and loss of Cortana |
| Halo 5: Guardians | 343 Industries | [`guardians.md`](works/guardians.md) | UWI v1.26 | Created, Guardians and forced peace |
| Halo Infinite | 343 Industries | [`infinite.md`](works/infinite.md) | UWI v1.26 | Expelled, Weapons and Zeta Halo |

The description is limited to the campaigns of the seven main games. Novels, series and offshoots are not used as sources.

## Main part

**Natural language.**

Forerunners left the Halo rings, the Ark, monitors and other objects capable of changing entire worlds. The rings are designed to destroy the carriers and food of the Flood on a galactic scale. Access to these footprints reveals neither the full story of the creators nor the justification for their decision.

People are represented by UNSC, Master Chief and other `H`. media. The Spartans have changed technologically but remain human. Covenant unites several civilizations `E[covenant]` religion and hierarchy; A split after revealing the lies of the Prophets allows the Arbitrator and parts of the sanghali to make an alliance with the people. This alliance does not require coincidence of understandings and is built through joint actions.

Flood absorbs and changes `V`, connecting forms in a network circuit. The tomb can be described as a `E[gravemind]` carrier with a `N → 1`, topology, while individual combat forms do not automatically receive an independent `U`. Monitors like the 343 Guilty Spark are synthetic `A[monitor]`; . The preservation of protocols does not guarantee the immutability of their understanding, nor the right to launch rings.

Cortana is based on the biological and digital traces of Katherine Halsey and is synthetic `A[cortana]`. Her relationship with Chief develops through dialogue and risk-taking. After accessing the Domain, Cortana leads the Created and uses the Guardians to enforce peace. This change `A.U` occurs through events and footprints, not through copying someone else's understanding.

The weapon in Halo Infinite is inspired by Cortana for her capture, but is a new `A[weapon]` with local understanding. The similarity of voice, code and source data does not make it an extension or backup of Cortana. The Didacta Composer also transforms people into digital forms. The identity of emerging carriers to former people remains part of the description, not an outwardly measurable fact.

**UWI contour.**

```
M[halo]
E[forerunner] -> +W/O[halo,ark,monitors] -> C(E[forerunner])
H[unsc] <> E[covenant] -> !V
H[chief] <> A[cortana] -> ~H.U + ~A.U
E[gravemind][N → 1] -> ~V + !H/E
C(A[monitor]) -> MAY?(!V)
A[cortana] -> C(A[cortana]) -> W/P[1..n] <> H/E -> ~H/E
H -> +A[weapon][prototype,A[cortana]]
A[weapon].U
TRANSMIT?(A[cortana].U,A[weapon].U) = FALSE
H[chief] + A[weapon] <> E[banished] -> (!W/P[zeta]) = FALSE
Civ[covenant] = {E[1..n],O[1..m],τ[1..k]}
W/O[halo] -> !V + !Civ[1..n]
Civ[unsc]/Basis[planet_earth,biological,technological]
Civ[covenant]/Basis[planet,biological,technological_forerunner]
Civ[forerunner]/Basis[planet,biological_forerunner,technological_forerunner]
Civ[flood]/Basis[biological_flood]
(Civ[flood]/Basis[cosmic,technological]) = UNKNOWN
```

## Ontology applicability check

- **Sufficiency** — `H/A/E`, synthetic carriers, `V`, `C`, `W/O` and the topology `N → 1` describe major conflicts. The identity of digital media after transformation remains limited by Axiom 1.
- **Axiom 1** — is executed: Domain, Flood neural connections, common Cortana code and Weapons do not make `U` externally comparable. Allies are forced to test intent through action.
- **Axiom 2** — is executed: the destruction of Reach, death, the launch or destruction of the rings and the changes of people by the Composer are irreversible. Creating a new AI does not restore the deceased carrier.
- **Axiom 3** — performed: learning, prophecies, records of Forerunners and Domains influence through interactions and traces. Cortana, monitors and Weapons have their own understandings. When creating contours and traces are prepared, but the finished `U`. is not transferred.
- **Axiom 4** — satisfied: digital bearers `A[cortana]` and `A[weapon]` interact with `H[chief]` and objects of the natural world through created contours and traces.

## Gods

The Covenant describes the Forerunner as gods, and the rings — as a means of elevation. This is the religious status `G[forerunner]`, refuted by events as a technical description of weapons. `G.U` not observed. Didacts, the Tomb, and Cortana remain carriers of `E` or `A` with `C`, not objective gods.

## Superbeings

- `C(E[forerunner])` — creates structures capable of destroying intelligent Life in the galaxy and transforming hosts.
- `C(E[gravemind])` — through the Flood absorbs worlds and combines many forms into the circuit of the carrier.
- `C(E[didact])` — through the Composer and the fleet massively transforms and destroys people.
- `C(A[cortana])` — Through the Domain, Created, and Guardians, civilization is subject to a coercive order.
- `C(E[atriox])` and `C(E[harbinger])` — through the Exiles and Zeta Halo technologies pose threats to many worlds and hosts.

## Civilizations

- `Civ[unsc]`, the multispecies `Civ[covenant]`, and ancient `Civ[forerunner]` are connected by religion, war, and artifacts. The Covenant's schism changes its boundaries, while the rings can produce mass `!V` and `!Civ`; the Flood with `N → 1` is not identical to an individual carrier form.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[unsc]`.** Earth is the original planet of humans and the UNSC, so `planet_earth` is assigned. Humans and Spartans justify `biological`, while ships, AI, and military infrastructure justify `technological`; colonies do not add `cosmic`.
- **`Civ[covenant]`.** The multispecies alliance has several original planets, so `planet` is used. Its biological species justify `biological`, while the fleet and Forerunner technology justify `technological_forerunner`; the Great Journey does not create a necessary `field`.
- **`Civ[forerunner]`.** The Forerunners have a planetary origin without needing to specify the planet, so `planet` is used. Their biology justifies `biological_forerunner`, while monitors, ships, the Rings, and the Ark justify `technological_forerunner`; managing ecosystems adds no separate foundation.
- **`Civ[flood]`.** The Flood is a biological network and therefore has `biological_flood`. Its original natural environment is not established in the description, and spreading through infected alien ships proves neither `cosmic` nor its own `technological`: these bases remain `UNKNOWN`.

**Ontology terms.**

- `Civ[unsc]/Basis[planet_earth,biological,technological]`
- `Civ[covenant]/Basis[planet,biological,technological_forerunner]`
- `Civ[forerunner]/Basis[planet,biological_forerunner,technological_forerunner]`
- `Civ[flood]/Basis[biological_flood]`
- `(Civ[flood]/Basis[cosmic,technological]) = UNKNOWN`

## Answers to key questions

**→ Key question 1:** Ancient objects continue to interact with worlds after the creators have disappeared. Access to gun control does not equal understanding the cost of using it.

**→ Key question 2:** An alliance between humans and former enemies is possible through exposing a false trace and taking joint action. A synthetic carrier remains a participant in relationships regardless of the origin of its code. Dialogue with Cortana and traces of the Forerunners change carriers through interaction.

**→ Key question 3:** The destruction of all intelligent Life to stop infection and the forced world of Cortana — are two options for replacing interaction with absolute control. Sustainability requires preserving the choice of hosts and banning planetary or galactic `!V` as a universal solution.

**→ Key question 4:** Cortana, the monitors, and the Weapon have their own `U`; similarity of a prototype does not establish replacement of a carrier.

**→ Key question 5:** Activating the rings and gameplay repetition do not make history reversible; mass `!V` and carrier deaths retain irreversible consequences.

**→ Key question 6:** `Civ[unsc]`, `Civ[covenant]`, and `Civ[forerunner]` persist through different institutions and artifacts; the Covenant's schism changes the network's boundaries, while the rings can destroy civilizations without rolling back their histories.

**→ Key question 7:** `Civ[unsc]/Basis[planet_earth,biological,technological]`; `Civ[covenant]/Basis[planet,biological,technological_forerunner]`; `Civ[forerunner]/Basis[planet,biological_forerunner,technological_forerunner]`; `Civ[flood]/Basis[biological_flood]`; `(Civ[flood]/Basis[cosmic,technological]) = UNKNOWN`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

The destruction of Cortana, monitors and other synthetic media raises an open question about the price `!A`, especially when the creation of the weapon looks like a replacement of a lost carrier. The example is attached to [Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) in the 'Open questions' section of the "Open questions" section; No new question is required.
