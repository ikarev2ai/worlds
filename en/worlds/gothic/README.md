# Gothic (1–3) — The choice of carrier in the war of gods and people

**Ontology version:** UWI v1.19

The unnamed hero goes from the prisoner of the magical Barrier to the participant of the war Innos, Adanos and Beliar; God’s purposes are available to him only through followers, artifacts, and the consequences of choice.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Gothic | Piranha Bytes | [`gothic.md`](works/gothic.md) | UWI v1.19 | Barrier, Camps and Sleeping |
| Gothic II | Piranha Bytes | [`gothic-2.md`](works/gothic-2.md) | UWI v1.19 | Xardas Eye of Innos and Dragons |
| Gothic 3 | Piranha Bytes | [`gothic-3.md`](works/gothic-3.md) | UWI v1.19 | War of the Gods and Three Outcomes |

## Main part

**Natural language.**

In the Horinis Valley, prisoners form the Old, New and Swamp Camps inside the magical Barrier. The nameless hero interacts with them through assignments, vows, exchanges, and violence. The sleeper receives the status of a god in the understanding of the Brotherhood, but is eventfully described as a powerful `E`, whose understanding is not available to followers.

After defeating the Sleeper, Xardas saves the hero and directs him against the army of evil. The Eye of Innos, runes, scrolls and ancient records transmit possibilities and knowledge through footprints. They do not directly open `G.U` and do not make the bearer of the artifact an unconditional representative of God.

In Worldtan, the hero meets the consequences of the war between humans and orcs and chooses between Innos, Beliar and the path of Adanos proposed by Xardas. The decision changes the fate of entire nations, but its relationship to the will of a particular god remains mediated by the reports and descriptions of the participants.

**UWI contour.**

```
H[hero] <> H[camps][L,quests,exchange] -> ~H.U
E[sleeper] <> H[brotherhood] -> G[sleeper]
H[hero] <> M/O[eye_of_innos,runes] -> C(H[hero])
ACCESS?(H[hero],G.U) = FALSE
G[innos] + G[beliar] + G[adanos] -> H/E <> H/E -> !V
H[hero] -> ~M + ~H
```

## Ontology applicability check

- **Sufficiency** — `H/E`, multiple `G`, `M/O`, `C` and tracks describe the camps, magic and choice of outcome; The attribution of divine action remains open.
- **Axiom 1** — performs: visions The runes and words of Xardas do not give a direct comparison of `H.U` and `G.U`; . Inconsistencies are discovered through actions and consequences.
- **Axiom 2** — is executed: death, destruction of the Barrier and choice of the fate of Worldtana are irreversible. Player's saves roll back a game simulation, but not his own experience `~H.U`.
- **Axiom 3** — performed: gods and magicians influence through followers, artifacts, spells and messages The power of an object does not copy the creator's understanding.

## Gods

Innos, Adanos, and Beliar form `G[1..3]` with different descriptions of order, balance, and power. The sleeper receives the local divine status of the Brotherhood, remaining `E` in the event circuit. `G.U` is inaccessible to the hero and followers, and the ability to change the world does not prove the correctness of God's purpose.

## Superbeings

`C(E[sleeper])` — influences the Barrier, the Brotherhood and the multitude of speakers through cult and magical powers. `C(H[hero])` In the finale of the war, it is realized through alliances and artifacts, changing the fate of Worldtana civilizations.

## Answers to key questions

**→ Key question 1:** Magical objects and institutions link the divine and human contours, preserving action through multiple media.

**→ Key question 2:** Power and common faith do not disclose the understanding of the party. The hero checks the camps and followers of the gods through actions.

**→ Key question 3:** The victory of one side of the war of the gods does not guarantee the preservation of the carriers. The admissibility of an outcome should be judged by freedom and consequences for peoples, not by status. `G`.

**→ Key question 4:** Learning, assignments and runes change the understanding of the hero through contact and footprints.

**→ Key question 5:** Gods, their followers and the undead differ in carrier status and `U` identity after death.

## Open questions

The choice of hero is attributed to the will of Innos, Beliaar or Adanos, but the immediate `G.U` is not available. There is no way to confirm that the action and outcome belong to a particular `G`. Attached to [Question 6 "Attribution of action `G`"](../../ontology/questions.md#question-6-attribution-of-an-action-to-god-g-refined-in-v110) section "Open questions".

The undead is described as `E[undead_dragon]`: the subject with understanding in dead form. Modification and restoration of the body do not establish the identity of this `U` understanding of the carrier before death. Attached to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) section "Open questions".
