# The Time Machine — travel through base time and the collapse of the world

**Ontology version:** UWI v1.26

The traveler observes the possible future of mankind, divided into Eloi and Morlocks. The machine allows you to cross `W@t`, but does not turn evolution, death and experienced changes into a reversible simulation.

## Works

**Current description:** The Time Machine

## Main part

**Natural language.**

The traveler demonstrates a model of a time machine and then travels to the year 802701. He meets the Alois. — Peaceful, physically weak descendants of people living among the ruins of the former civilization. At night, Morlocks appear, living underground and supporting hidden infrastructure.

Eloies and Morlocks do not form different ontological types merely because of evolution: both groups are descendants of `H` and carriers of local `U`. Their separation shows the disintegration of the general contour of humanity into relations of dependence and predation. The traveler evaluates them through limited observations and his own cultural model, with no direct access to their understanding.

Friendship with Wine and trying to save her creates a personal stake in the future. Fire, death of Guilt and battles with Morlocks are irreversible. Time machine as `W/O` allows you to leave the era, but does not cancel what happened for the remaining media.

The traveler visits a more distant future with a fading Life, after which he returns to his contemporaries and tells about events. His message is a new trail that can change `H.U` They do not prove the future through direct observation. The subsequent departure leaves the carrier's outcome unknown.

**UWI contour.**

```
M[the_time_machine]
H[traveller] <> W/O[machine] -> W@t[0] -> W@t[future]
H[traveller] <> H[eloi] + H[morlock] -> ~H.U
MISMATCH?(H[traveller].U,H[traveller] <> H[eloi]) = TRUE
MISMATCH?(H[traveller].U,H[traveller] <> H[morlock]) = TRUE
(~H[traveller].U) = TRUE
H[traveller] <> H[weena] -> ~H.U
!H[weena]
W/O[machine] -> H[traveller]@t[future] -> H[traveller]@t[0]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
H[traveller] -> +W/O/L[story] -> ~H[listener].U
Civ[human]@t[0] -> (Civ[eloi] + Civ[morlock])@t[future]
Civ[eloi] <> Civ[morlock]
Civ[human]/Basis[planet_earth,biological,technological]
Civ[eloi]/Basis[planet_earth,biological]
Civ[morlock]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `H`, `V`, `W/O`, Traces and `@t` describe the journey and change of humanity. The rule of return of the carrier by base time remains an open question.
- **Axiom 1** — is performed: the observation of the Eloi and Morlocks does not directly compare their understanding with the understanding of the traveler. His conclusions depend on the traces and his own model.
- **Axiom 2** — is loaded: moving along `W@t` is not `S(W)`. The return of the traveler does not roll back the death of Guilt, the evolution of species and the experience `~H.U`.
- **Axiom 3** — is executed: the future affects contemporaries through the return of the medium and its story. Travel does not copy the understanding of future people into the past.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

— none. The ability to travel through time and watch the destruction of the world does not make a traveler. `G`.

## Superbeings

— none. The machine alters the carrier's access to the time bars, but does not itself perform mass operations on a substantial portion of the world or Life.

## Civilizations

- The shared human `Civ[human]` disintegrates, while the Eloi and Morlocks form the interdependent societies `Civ[eloi]` and `Civ[morlock]`. Ruins and concealed infrastructure maintain continuity, but shared origin proves neither the survival of one civilization nor mutual understanding between the groups.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[human]`.** The Traveller's contemporaries have the original environment `planet_earth`. Their biology justifies `biological`, while the time machine, written traces, and infrastructure justify `technological`; moving through `W@t` creates no new foundation.
- **`Civ[eloi]`.** The Eloi are descendants of earthly humans and have `planet_earth`. Their biology justifies `biological`; the absence of reproducible complex technology does not add `technological`.
- **`Civ[morlock]`.** The Morlocks also have `planet_earth` and `biological` as descendants of humans. Their underground machines and hidden infrastructure justify `technological`.

**Ontology terms.**

- `Civ[human]/Basis[planet_earth,biological,technological]`
- `Civ[eloi]/Basis[planet_earth,biological]`
- `Civ[morlock]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** One medium and a technical object are capable of connecting epochs. The return trail affects the past without restoring the destroyed future.

**→ Key question 2:** Shared origin does not guarantee mutual understanding among descendants. Contact requires observing concrete actions and recognizing the limits of an external model. Observing epochs and his relationship with Weena change the Traveller, while his account changes his listeners.

**→ Key question 3:** Long-term inequality can turn coexistence into hidden predation. Technological progress without preserving the interaction of groups does not ensure the survival of the common world.

**→ Key question 4:** The Eloi and Morlocks are new carriers, not continuations of the original humans' `U`; shared origin and ancient ruins establish no identity.

**→ Key question 5:** Movement along `W@t` preserves the carrier's experience and does not roll back events in the epochs visited.

**→ Key question 6:** The shared `Civ[human]` disintegrates, while the Eloi and Morlocks form interdependent societies with different continuity; shared origin preserves neither a single civilization nor mutual understanding.

**→ Key question 7:** `Civ[human]/Basis[planet_earth,biological,technological]`; `Civ[eloi]/Basis[planet_earth,biological]`; `Civ[morlock]/Basis[planet_earth,biological,technological]`; division into species is not progress and does not ensure sustainable coexistence.

## Open questions

The traveler moves back and forth in base time, preserving his own experience and not canceling the events of the visited eras. The example is attached to [Question 3 "Basic Time Loops"](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the 'Open questions' section of the "Open Questions" section; No new question is required.
