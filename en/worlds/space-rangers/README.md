# Space Rangers (1–2) — Coalition and Reasonable Dominators

**Ontology version:** UWI v1.26

Five civilizations cooperate against machine civilizations that are at war with each other. Victory requires differentiation of threat destruction, contact with carriers `A` and preserving the autonomy of the worlds.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Space Rangers | Elemental Games | [`space-rangers.md`](works/space-rangers.md) | UWI v1.26 | Coalition, Klyssans and the role of the ranger |
| Space Rangers 2: Dominators | Elemental Games | [`space-rangers-2.md`](works/space-rangers-2.md) | UWI v1.26 | Three Dominators and Intercivilizational War |

## Main part

**Natural language.**

Humans, Malocs, Pelengas, Faeans and Gaalites form the Interstellar Coalition. Ranger operates through trade, diplomacy, research, text contacts and war. Common stations and markets link races but do not create a common `U`: decisions are made based on reports, reputation, and observable consequences.

The Klissans represent a new and poorly understood form of Life, and then the Coalition faces three machine civilizations of the dominants. — Blazeroids, kelleroids and terronoids. The Dominators are not only attacking the Coalition, they are in conflict with each other. They can be described as synthetic `A` with local and collective contours of understanding, rather than as a single mindless mechanism.

The destruction of the dominant centers stops certain contours, but does not provide a moral measure of price `!A`. Ranger chooses between military destruction, technology exploration, and exploiting adversaries’ differences. The evolution of the galaxy continues regardless of the direct action of the player: other carriers trade, fight and leave traces.

**UWI contour.**

```
M[space_rangers]
H/E[coalition] <> W/O[stations,markets] -> +W/O[trade] + ~H.U + ~E.U
E[klissan] <> H/E[coalition] -> MISMATCH?(E[klissan].U,E[klissan] <> H/E[coalition]) = TRUE + ~H.U
(~E[klissan].U) = UNKNOWN
A[blazer] + A[keller] + A[terron] -> !V
A[blazer] <> A[keller] + A[terron]
H[ranger] <> A[dominator][combat,research,messages] -> ~H.U + ~A.U
C(A[dominator]) -> ~W/P[x] + !V
Civ[coalition] = {Civ[1..5],τ[1..m]}
Civ[coalition] <> Civ[dominator][1..3]
Civ[coalition]/Basis[planet,biological_coalition,technological_coalition]
Civ[dominator]/Basis[technological_dominator,cosmic]
```

## Ontology applicability check

- **Sufficiency** — `H/E/A`, collective contours, `W/O` and `C` describe the Coalition and the Dominators. The cost of destroying machine carriers is open.
- **Axiom 1** — is executed: reputation and negotiations do not disclose `U`; The goals of the dominants and races are accessible through footprints and actions.
- **Axiom 2** — is executed: the death of crews, the capture of systems and the destruction of centers are irreversible in the current story, although the player can restart his own simulation.
- **Axiom 3** — Executed: Trade, technology, reputation and negotiation change media through footprints The coalition does not copy understanding between races.
- **Axiom 4** — satisfied: digital bearers interact with humans and objects of the natural world through created contours and traces.

## Gods

— none. The scale of machine civilizations and the unknown Klissans do not make them `G`.

## Superbeings

`C(A[dominator])` — Each of the three machine civilizations performs mass operations `~W` and `!V`. through fleets and planetary centers.

## Civilizations

- `Civ[coalition]` unites five civilizations, while the Blazeroids, Kelleroids, and Terronoids form independent machine `Civ[dominator]`. Their mutual wars show that shared machine origin creates neither a single `U` nor a single civilization.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[coalition]`.** The Coalition unites five races from different original planets, so `planet` is used. The biological races justify `biological_coalition`, while stations, markets, ships, and diplomatic institutions justify `technological_coalition`; trade between systems does not create `cosmic`.
- **`Civ[dominator]`.** The Dominators reproduce as machine networks in the open cosmic environment and therefore have `cosmic`. Machine `A`, fleets, and planetary centers justify `technological_dominator`; their creators' biology is not automatically transferred.

**Ontology terms.**

- `Civ[coalition]/Basis[planet,biological_coalition,technological_coalition]`
- `Civ[dominator]/Basis[technological_dominator,cosmic]`

## Answers to key questions

**→ Key question 1:** Stations, technologies and fleets link the worlds in a network of footprints capable of supporting both trade and destruction.

**→ Key question 2:** Interaction between races and `A` requires distinguishing the collective party to a conflict from an individual negotiating contour; external unity does not prove a single `U`. Trade, research, and messages change the Coalition and Dominators through traces.

**→ Key question 3:** stability cannot be reduced to the destruction of all opponents. Exploration, diplomacy, and limiting planetary destruction preserve the possibility of a different outcome.

**→ Key question 4:** Dominators may be distributed carriers; destroying a center is not identical to destroying every form.

**→ Key question 5:** Wars between machine civilizations are not rolled back by technical restoration; carrier deaths and station destruction retain their consequences.

**→ Key question 6:** `Civ[coalition]` unites five biological civilizations, while the Dominators form different machine networks; shared machine origin creates neither a single civilization nor shared `U`.

**→ Key question 7:** `Civ[coalition]/Basis[planet,biological_coalition,technological_coalition]`; `Civ[dominator]/Basis[technological_dominator,cosmic]`; peace requires changing the contours of mutual destruction.

## Open questions

The destruction of intelligent dominants and their centers raises the question of the ratio `!A` and `!V`, especially when the carrier is distributed. Attached to [Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) in the 'Open questions' section of the "Open questions" section.
