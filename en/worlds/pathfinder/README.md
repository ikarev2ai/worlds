# Pathfinder (Owlcat) — The vehicle between power, myth and gods

**Ontology version:** UWI v1.19

The ruler of the Stolen Lands and the Commander of the Crusade are empowered to change entire nations, but their decisions remain local choices of the bearers, not direct fulfillment of the available will of the gods.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Pathfinder: Kingmaker | Owlcat Games | [`kingmaker.md`](works/kingmaker.md) | UWI v1.19 | Baronship Nirissa and the Lantern King |
| Pathfinder: Wrath of the Righteous | Owlcat Games | [`wrath-of-the-righteous.md`](works/wrath-of-the-righteous.md) | UWI v1.19 | World Ulcer, Mythical Paths and Areel |

## Main part

**Natural language.**

In Golarion, humans and other beings interact through states, religions, magic and ancient artifacts. In Kingmaker, the player builds a barony on Stolen Lands: appointments, laws, diplomacy, and satellite assignments create footprints that change entire communities. Nirissa and the Lantern King show the contour of a curse in which the bearer and his possessions become the material of someone else's design.

In Wrath of the Righteous, the Commander takes part in a war with the demons of World Ulcer. Mythical pathways change the body, abilities, and position of the host, but do not make understanding a copy of a god or demon. Areelou Worlesh, Descari and others offer different explanations for the source of the strength and the price of closing the Ulcer.

Gods like Desna, Jomeda, and Farasma operate through visions, messengers, sacred objects, and followers. These circuits do not open `G.U`. The decisions of the satellites and the ruler have irreversible consequences within the story, although an external player can reboot the preservation and preserve its own shift of understanding.

**UWI contour.**

```
H/E[ruler] <> H/E[companion][L,laws,quests] -> ~H[ruler].U + ~E[ruler].U + ~M
G[lantern_king] <> E[nyrissa][curse] -> ~H/E + !V
H[commander] <> M/O[mythic,power] -> C(H[commander]) + ~H
G[1..n] <> H/E[visions,messengers,O]
ACCESS?(H/E,G.U) = FALSE
H[player] <> S(M)
REVERSIBLE?(S(M)@t[1],S(M)@t[0])
REVERSIBLE?(~H[player].U@t[1],H[player].U@t[0]) = FALSE
```

## Ontology applicability check

- **Sufficiency** — `H/E/G`, `M/O`, `C`, `S(M)` and `<>` describe the state mythical power and gods; No additional concepts are required.
- **Axiom 1** — performed: visions and mythical power do not give a direct comparison `U`; The decisions of gods and companions are accessible through messages and deeds.
- **Axiom 2** — is performed when distinguishing between the player and the world: saves are reversible for a game simulation, but death and decisions within the story and the experience `~H[player].U` are not canceled.
- **Axiom 3** — is performed: magic, curses, laws and learning operate through traces and interactions. The mythical force does not copy `G.U` into the Commander.

## Gods

Desna, Jomedea, Farasma and other gods form `G[1..n]`; The lantern king may act as the ultimate carrier in his sphere, but is eventfully described through his specific status and contour. Divine support does not reveal `G.U` and does not guarantee the moral correctness of the choice.

## Superbeings

`C(H[ruler])` and `C(H[commander])` — through the state, army, mythical forces and artifacts change the conditions of existence of peoples and entire regions. The scale depends on the contour and does not give a special status of their `U`.

## Answers to key questions

**→ Key question 1:** Laws, magical objects, and religious institutions transmit influences between worlds and generations of hosts.

**→ Key question 2:** Satellites and gods do not become transparent to the ruler. Trust requires dialogue and the possibility of disagreement, not shared strength or faith.

**→ Key question 3:** The salvation of the people at the cost of forced change of other media preserves the problem of price. Sustainable solutions must consider autonomy and consequences for all parties, not just winning a war.

**→ Key question 4:** Decisions, training and satellites change the understanding of the ruler through interaction and consequences.

**→ Key question 6:** Download returns the `S(M)`, state, but not experienced by the player `~H.U`.

## Open questions

— none
