# Story of Your Life — Language and foreknowledge without time back

**Ontology version:** UWI v1.26

Studying the writing of heptapods allows Louise Banks to experience the future of his own life, but does not give access to someone else’s understanding or the ability to cancel the past events.

## Works

**Current description:** Story of Your Life

## Main part

**Natural language.**

Heptapods are coming to Earth. Linguist Louise Banks and physicist Gary Donnelly participate in contact sessions and gradually discover that the spoken language of heptapods A and written B are not forms of the same code. In writing B, the meaning of a statement is given by a whole semagram: its elements do not line up in a sequence of sounds and words, but are created as a whole.

The joint study of language and physics shows the difference between the consistent perception of people and the simultaneous perception of heptapods. While learning B, Louise begins to experience episodes of her own future: her marriage to Gary, the birth of her daughter, their life together, and the death of her daughter. The story is addressed to this daughter and connects the work with the heptapods with memories of a life that has not yet come.

Anticipation does not become a tool for rewriting events. Louise lives a life known to her, and the death of her daughter remains a destruction of Life, not a scene to roll back. Heptapods complete contact and leave the Earth. The exchange itself does not make their motives and understanding directly available to people.

**UWI contour.**

```
M[story_of_your_life]
E[heptapod] ∈ W/P[x] <> H[louise] ∈ W/P[earth][L[heptapod][A]/B,semagrams] -> ~H[louise].U[W@t[0..n]]
H[louise] <> H[gary] -> ~H[louise].U + ~H[gary].U
W@t[0] -> W@t[1][+H[daughter]] -> W@t[2][!H[daughter],!V]
~H[louise].U@t[0][W@t[1..n]]
REVERSIBLE?(W@t[n],W@t[0]) = FALSE
Civ[earth] <> Civ[heptapod]
(H[louise] <> L[heptapod]) -> ~H[louise].U
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[heptapod]/Basis[planet,biological_heptapod,technological_heptapod]
```

## Ontology applicability check

- **Sufficiency** — `H`, `E`, `L`, `O`, `<>` and `T` describe the contact A shift in understanding and irreversible loss. Ontology does not yet distinguish between valid future experience, prediction and simulation: this requires an open question.
- **Axiom 1** — performed: Louise deduces a different mode of perception of heptapods from language and joint actions. Not from a direct comparison of `H.U` and `E.U`. The mismatch of understanding is discovered and communicated through new interactions.
- **Axiom 2** — is loaded: future episodes are experienced before they occur, but the carrier does not move back along `W@t` and does not roll back events. The shift of `~H[louise].U`, the birth and death of a daughter remain irreversible.
- **Axiom 3** — is executed: writing and semagrams become traces through which `H[louise].U`; changes; Understanding heptapods is not copied to Louise. Her premonition is also not a copy. n `U` A future version of yourself.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

— none. Simultaneous perception of time does not make heptapods `G` and does not open to people an external meter of meanings.

## Superbeings

— none. Precognition does not in itself produce operations `+`, `~`, `!` on a substantial part of the world, Life, or multiple carriers `U` and is therefore not denoted as `C`.

## Civilizations

- `Civ[earth]` and `Civ[heptapod]` exchange language and technical traces. Louise's changed temporal perception does not open a collective `U`; knowledge of the future affects personal decisions and intercivilizational contact without rolling back events.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is humanity's original environment, so `planet_earth` is assigned. Humans justify `biological`, while laboratories, communications, and technical contact sessions justify `technological`.
- **`Civ[heptapod]`.** The heptapods have a planetary origin without a named home planet, so `planet` is used. Their biology justifies `biological_heptapod`, while ships and means of exchange justify `technological_heptapod`; arriving from another world and their perception of time create neither `cosmic` nor `field`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[heptapod]/Basis[planet,biological_heptapod,technological_heptapod]`

## Answers to key questions

**→ Key question 1:** Earth and the heptapods interact within `W` through language, technical traces, and joint research; a new mode of perception is not a transfer of another's `U`.

**→ Key question 2:** Sustainable `H <> E` is possible through sequential language learning, testing meanings in joint actions, and recognizing mismatched modes of perception. A shared protocol provides no direct access to another's `U`. Heptapod writing changes Louise's perception through language and traces.

**→ Key question 3:** Interaction without annihilation does not require the same understanding of time. The parties may maintain contact and peacefully conclude it if the exchange of traces is not accompanied by coercion to the identity of understanding.

**→ Key question 4:** Louise retains her own carrier as her temporal perception changes; language changes her `U` but neither makes it the heptapods' understanding nor creates a collective carrier.

**→ Key question 5:** Experiencing the future without moving through time differs from forecasting, simulation, and time loops.

**→ Key question 6:** `Civ[earth]` and `Civ[heptapod]` exchange traces without establishing a shared civilization; language supports continuity of contact but does not open a collective `U`.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `Civ[heptapod]/Basis[planet,biological_heptapod,technological_heptapod]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

Experiencing future events without moving the carrier, traces from the future or a reversible simulation loads the boundary between `U`, `S(W)` and `T`. Also, the action of the carrier, to which the outcome is already known, is not formalized. It is recorded in the "Open questions" section ([Question 8](../../ontology/questions.md#question-8-foreknowledge-without-a-base-time-loop-uniwt) in the 'Open questions' section).
