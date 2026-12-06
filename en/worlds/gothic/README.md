# Gothic (1–3) — The choice of carrier in the war of gods and people

**Ontology version:** UWI v1.26

The unnamed hero goes from the prisoner of the magical Barrier to the participant of the war Innos, Adanos and Beliar; God’s purposes are available to him only through followers, artifacts, and the consequences of choice.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Gothic | Piranha Bytes | [`gothic.md`](works/gothic.md) | UWI v1.26 | Barrier, Camps and Sleeping |
| Gothic II | Piranha Bytes | [`gothic-2.md`](works/gothic-2.md) | UWI v1.26 | Xardas Eye of Innos and Dragons |
| Gothic 3 | Piranha Bytes | [`gothic-3.md`](works/gothic-3.md) | UWI v1.26 | War of the Gods and Three Outcomes |

## Main part

**Natural language.**

In the Horinis Valley, prisoners form the Old, New and Swamp Camps inside the magical Barrier. The nameless hero interacts with them through assignments, vows, exchanges, and violence. The sleeper receives the status of a god in the understanding of the Brotherhood, but is eventfully described as a powerful `E`, whose understanding is not available to followers.

After defeating the Sleeper, Xardas saves the hero and directs him against the army of evil. The Eye of Innos, runes, scrolls and ancient records transmit possibilities and knowledge through footprints. They do not directly open `G.U` and do not make the bearer of the artifact an unconditional representative of God.

In Worldtan, the hero meets the consequences of the war between humans and orcs and chooses between Innos, Beliar and the path of Adanos proposed by Xardas. The decision changes the fate of entire nations, but its relationship to the will of a particular god remains mediated by the reports and descriptions of the participants.

**UWI contour.**

```
M[gothic]
H[hero] <> H[camps][L,quests,exchange] -> ~H.U
E[sleeper] <> H[brotherhood] -> G[sleeper]
H[hero] <> M/O[eye_of_innos,runes] -> C(H[hero])
ACCESS?(H[hero],G.U) = FALSE
G[innos] + G[beliar] + G[adanos] -> H/E <> H/E -> !V
H[hero] -> ~M + ~H
W/O[barrier] -> +Civ[colony]
Civ[myrtana] <> Civ[orc] -> ~Civ[myrtana]
Civ[myrtana]/Basis[planet,biological_gothic,technological]
```

## Ontology applicability check

- **Sufficiency** — `H/E`, multiple `G`, `M/O`, `C` and tracks describe the camps, magic and choice of outcome; The attribution of divine action remains open.
- **Axiom 1** — performs: visions The runes and words of Xardas do not give a direct comparison of `H.U` and `G.U`; . Inconsistencies are discovered through actions and consequences.
- **Axiom 2** — is executed: death, destruction of the Barrier and choice of the fate of Worldtana are irreversible. Player's saves roll back a game simulation, but not his own experience `~H.U`.
- **Axiom 3** — performed: gods and magicians influence through followers, artifacts, spells and messages The power of an object does not copy the creator's understanding.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

Innos, Adanos, and Beliar form `G[1..3]` with different descriptions of order, balance, and power. The sleeper receives the local divine status of the Brotherhood, remaining `E` in the event circuit. `G.U` is inaccessible to the hero and followers, and the ability to change the world does not prove the correctness of God's purpose.

## Superbeings

`C(E[sleeper])` — influences the Barrier, the Brotherhood and the multitude of speakers through cult and magical powers. `C(H[hero])` In the finale of the war, it is realized through alliances and artifacts, changing the fate of Worldtana civilizations.

## Civilizations

- `Civ[myrtana]`, the society of the valley beneath the Barrier, and orc societies have different institutions and sources of continuity. The Barrier creates a new local network, while wars and cults cause `~Civ`; an individual hero's victory does not guarantee preservation of the previous civilization.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[myrtana]`.** Myrtana exists on a planet whose name is not established in the description, so `planet` is used. Humans and orcs justify `biological_gothic`, while forges, weapons, runes, and urban infrastructure justify `technological`; cults and magical practices do not prove `field`.

**Ontology terms.**

- `Civ[myrtana]/Basis[planet,biological_gothic,technological]`

## Answers to key questions

**→ Key question 1:** Magical objects and institutions link the divine and human contours, preserving action through multiple media.

**→ Key question 2:** Power and shared faith do not reveal a party's understanding. The Hero evaluates camps and the gods' followers through their actions. Training, quests, and runes change the Hero's understanding through contact and traces.

**→ Key question 3:** The victory of one side of the war of the gods does not guarantee the preservation of the carriers. The admissibility of an outcome should be judged by freedom and consequences for peoples, not by status. `G`.

**→ Key question 4:** Gods, their followers, and the undead differ in carrier status and identity of `U` after death.

**→ Key question 5:** Creating and destroying the Barrier are not a rollback of time; wars, deaths, and the chosen outcome retain irreversible consequences.

**→ Key question 6:** `Civ[myrtana]`, the colony beneath the Barrier, and orc societies reproduce themselves through different institutions; the Hero's victory changes conditions but does not guarantee preservation of previous networks.

**→ Key question 7:** `Civ[myrtana]/Basis[planet,biological_gothic,technological]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

The choice of hero is attributed to the will of Innos, Beliaar or Adanos, but the immediate `G.U` is not available. There is no way to confirm that the action and outcome belong to a particular `G`. Attached to [Question 6 "Attribution of action `G`"](../../ontology/questions.md#question-6-attribution-of-an-action-to-god-g-refined-in-v110) in the 'Open questions' section section "Open questions".

The undead is described as `E[undead_dragon]`: the subject with understanding in dead form. Modification and restoration of the body do not establish the identity of this `U` understanding of the carrier before death. Attached to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section section "Open questions".
