# Men in Black (trilogy) — Hidden Coexistence and a Changed History

**Ontology version:** UWI v1.26

Agents J and K protect Earth and aliens through treaties, cover-ups, and personal sacrifices. Neuraliser changes memory, and a trip to 1969 creates a new sequence without recoiling. `U`.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Men in Black | Barry Sonnenfeld | [`men-in-black.md`](works/men-in-black.md) | UWI v1.26 | Galaxy in the artifact, Beetle and recruitment J |
| Men in Black II | Barry Sonnenfeld | [`men-in-black-ii.md`](works/men-in-black-ii.md) | UWI v1.26 | Memory recovery K and Zarta Light |
| Men in Black 3 | Barry Sonnenfeld | [`men-in-black-3.md`](works/men-in-black-3.md) | UWI v1.26 | Boris, ArkNet, Griffin and the Death of Father J |

## Main part

**Natural language.**

The Men in Black organization supports the coexistence of humans and aliens on Earth, hiding its scale from the majority of the population. Aliens receive earthly appearances and rules of residence, and agents investigate violations and keep traces of contact in a closed loop. Neuralizer deletes or rebuilds memories, but does not erase the media and does not give access to it `U`.

In the first film, police officer James Edwards becomes Agent J and begins working with K. The alien beetle kills farmer Edgar and uses his skin as a shape. He searches for a galaxy in an artifact on the collar of Orion's cat and kills the Arquillian prince. J and K save the galaxy and destroy the Beetle. K decides to return to its former life, and J neutralizes it, completing one contour of partnership without destroying K itself.

In the second film, K lives with no memory of service, while J works with less experienced partners. Serleena seeks the Light of Zarta and threatens Earth. J restores K memory through the deneuralizer, but the returned memories are a continuation of the circuit through the tracks, not a copying of `U`. Laura is the Light of Zarta and the daughter of an alien. Her relationship with J does not negate the need to leave Earth to end the threat. J and K destroy Serleena, and Laura leaves.

In the third film, Boris the Animal escapes from the lunar prison and is sent to 1969 to kill the young K before installing the ArkNet protective network. In 2012, K disappears and the Earth remains unprotected. J retains the memory of the past history and also jumps in time. In the past, he has collaborated with young K and Griffin, who perceives many possible outcomes.

J and K install ArkNet on the Apollo 11 rocket and stop both Boris states. J's father, Colonel James Durrell, dies defending K, and the boy watches over. K neutralizes the child and becomes his future mentor. J's return to a changed 2012 year preserves his own memory, but does not reverse his father's death or prove the restoration of the former world as a simulation.

**UWI contour.**

```
M[men_in_black]
H[j] <> H[k] -> ~H[j].U
H[j] <> H[k] -> ~H[k].U
E[bug] -> !H[edgar]
E[bug] -> !E[rosenberg]
H[j] + H[k] -> !E[bug]
W/O[galaxy] <> E[arquillian][1..n]
W/O[neuralyzer] -> ~H[k][memory]
ACCESS?(H[j],H[k].U) = FALSE
H[j] <> W/O[deneuralyzer] -> ~H[k][memory_restored]
TRANSMIT?(H[j].U,H[k].U) = FALSE
E[serleena] -> !E[1..n] + MAY?(!W/V)
H[j] <> E[laura] -> ~H[j].U
H[j] + H[k] -> !E[serleena]
E[boris]@t[2012] -> E[boris]@t[1969]
H[j]@t[2012] -> H[j]@t[1969]
E[boris] -> !H[k]@t[1969]
W@t[2012][without_k] -> W@t[2012][protected]
H[k][young] <> W/O[arcnet] -> W/P[earth][protected]
E[boris] -> !H[james_sr]
H[k][young] -> !E[boris][past]
REVERSIBLE?(W@t[2012][protected],W@t[2012][without_k]) = FALSE
Civ[earth] <> Civ[galactic]
W/O[neuralyzer] -> ~Civ[earth][knowledge]
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[galactic]/Basis[planet,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `H`, `E`, `W/O`, `@t`, `~U`, `ACCESS?` and `REVERSIBLE?` describe memory. Contact and changed history. There is no formalization of the mechanism of memory preservation J when changing branches and the rule of coexistence of Boris states.
- **Axiom 1** — is executed: agents control memory traces but do not observe `U` Griffin reports possible outcomes without access to understanding other media.
- **Axiom 2 (load)** — Boris and J jumps change history, but do not roll back their experience. The death of father J is irreversible, and the neutralizer is not the restoration or destruction of the carrier.
- **Axiom 3** — is executed: J and K are changed through partnership, loss and traces. Memory recovery K occurs through technical impact, and not through the transfer of `H[j].U`.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

— none. Griffin perceives possible outcomes, and the Arquillian galaxy is placed in a small artifact, but neither the ability to foresee nor the scale of the object makes carriers `G`.

## Superbeings

- `C(E[griffin])` — Griffin perceives possible future states and helps to choose the outline of Earth conservation without guaranteeing each outcome.
- `C(E[boris])` — Boris moves back on `W@t` and tries to destroy the planet's defenses by killing K.
- `C(H[j])` and `C(H[k])` — through the ArkNet, agents create a planetary protective circuit, and through the neutralizer they change the traces available to memory without access to `U`.

## Civilizations

- `Civ[earth]` and the intersecting `Civ[galactic]` are connected through concealed alien settlements and the MIB institution. Neuralyzers control access to traces, while changing the past causes `~Civ[earth]`; concealing contact does not undo the societies' actual participation in each other.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is the original environment of humans and the earthly MIB network, so `planet_earth` is assigned. Humans and settled aliens justify `biological`, while neuralyzers, transport, the lunar prison, and ArcNet justify `technological`; contact beyond Earth does not create `cosmic`.
- **`Civ[galactic]`.** The galactic network unites species from different planets, so `planet` is used. Biological species justify `biological`, while ships, artifacts, and settlements justify `technological`; interstellar travel does not add `cosmic`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[galactic]/Basis[planet,biological,technological]`

## Answers to key questions

**→ Key question 1:** The Earth contains many hidden contours `H <> E`; The galaxy in the artifact makes the local object bet the whole world.

**→ Key question 2:** J and K's partnership and trust in Griffin arise through joint actions; concealing the past does not remove responsibility for the other party. Memory changes behavior and relationships but remains a trace within the carrier's contour; deleting and restoring it do not transfer `U`.

**→ Key question 3:** The organization maintains coexistence through rules and protection, but the neutralizer shows the cost of security for the autonomy of the carrier. Father J and K choose risk for future carriers.

**→ Key question 4:** Boris and J from different visits to 1969 are states of the same carriers, not new copies of understanding; young and old K have one personal sequence in the altered branch.

**→ Key question 5:** The changed 2012 and J's preserved memory distinguish branching from rollback; Griffin combines foreseeing possible outcomes with actual choices of action.

**→ Key question 6:** `Civ[earth]` and `Civ[galactic]` intersect through settlements and the MIB; neuralyzers change access to traces, while changing the past changes the network without undoing the societies' actual participation in each other.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `Civ[galactic]/Basis[planet,biological,technological]`; a sustainable future requires responsible management of traces and destruction.

## Open questions

The jumps of Boris and J, the coexistence of carrier states, the preservation of J memory and the change of the 2012 branch belong to [Question 3 "Basic Time Loops"](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the 'Open questions' section. A new separate question is not required.
