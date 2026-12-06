# Sliders — Contact with Alternative Earths

**Ontology version:** UWI v1.26

A group of travelers travel between parallel Earths, where the same people and cities have a different history. Doubles are not copies of understanding, and sliding technology can support both saving and conquering worlds.

## Works

**Current description:** Sliders

## Main part

**Natural language.**

Queen Mallory creates a timer that opens the vortex between parallel worlds. Together with Professor Arturo, Wade Wells and Rembrandt Brown, he goes to another Earth, but loses the opportunity to immediately return home. In five seasons, the lineup changes: Maggie Beckett, Colin Mallory and other hosts join the journey, and the original Earth remains the target of the search.

Each parallel Earth is designated `W/Uni[i]/P[earth]`: the `Uni` index distinguishes cosmological contours, not merely versions of a planet. Doubles of the travelers may exist there with different decisions, status, and history. Identical bodies, names, or initial circumstances create no shared `U`: `H[quinn][i]` and `H[quinn][j]` remain separate carriers. Their meeting changes understanding through conversation and joint actions.

Sliding transfers the form and the carrier, rather than copying its understanding into the next world. The timer and records are `W/O` and `D/O`; . Loss of device or coordinates changes travel conditions, but does not destroy `U`. Later transformations and integrations of carriers, including the story of Queen and Mallory, allow the description by changing the topology, However, an external observer cannot ascertain the identity or number of surviving understandings.

Cromaggi — civilization `E[kromagg]`, mastered sliding and using it to capture parallel Earths. People of different worlds respond with weapons, closing worlds and trying to destroy the enemy. Technology connects worlds without a common order: each side can declare an alien Earth a resource or threat.

**UWI contour.**

```
M[sliders]
H[quinn] -> +W/O[timer] -> H <> W/Uni[1..n]/P[earth]
H[traveler]@W/Uni[i] -> H[traveler]@W/Uni[j]
H[traveler] <> H[double][i][L,joint,actions] -> ~H.U
TRANSMIT?(H[double][i].U,H[traveler].U) = FALSE
C(E[kromagg]) -> W/O[sliding] -> ~W/Uni[i]/P[earth] + !V
H[traveler] <> E[kromagg] -> MISMATCH?(H[traveler].U,H[traveler] <> E[kromagg]) = TRUE + ~H.U + ~E.U
(~H[traveler].U) = TRUE
~W/O[timer] -> ~H[traveler]
(!H[traveler]) = UNKNOWN
Civ[kromagg] <> Civ[earth][1..n] -> ~Civ[earth][1..n]
(Civ[earth][1] = Civ[earth][2]) = FALSE
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[kromagg]/Basis[planet_earth,biological_kromagg,technological]
```

## Ontology applicability check

- **Sufficiency** — set `W/Uni[i]/P[earth]` local `H.U`, `E`, `O` and variable topologies describe slip and twins. The identity of carriers after the merger remains undetectable under the already accepted restrictions.
- **Axiom 1** — is performed: the external similarity of the twins and memories of a parallel history do not give a comparison of integral `U`. Travelers test each other through messages and actions.
- **Axiom 2** — is executed: the other Earth is not a rollback of the original `S(W)`. Deaths, conquests, and changes experienced remain events of the respective worlds, even if the traveler leaves them.
- **Axiom 3** — is executed: the timer creates a material channel, and knowledge about the worlds acts through records, language and interactions. Sliding does not convey ready-made understanding to the double.
- **Axiom 4** — satisfied: the timer opens parallel Earths `W/Uni[1..n]`, and travelers `H[traveler]` interact with their doubles; this does not imply interaction between every pair of worlds.

## Gods

— none. Being able to discover many worlds and change their history doesn't make Queen or Cromaggi. `G`.

## Superbeings

`C(E[kromagg])` — Through mass sliding, fleets and suppression systems alter the conditions of Life on many Earths. Individual travelers get access to the same environment, but owning a timer does not provide a large-scale `C`.

## Civilizations

- Parallel Earths contain variants of `Civ[earth]` with a shared origin but different institutions and traces. `Civ[kromagg]` uses sliding for expansion, so contact causes war and `~Civ`; similarity between worlds does not establish their civilizational identity.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** People from parallel Earths have the original foundation `planet_earth`. Their biology justifies `biological`, while the timer, records, transport, and weapons justify `technological`; sliding between `Uni` does not create `cosmic`.
- **`Civ[kromagg]`.** The Kromaggs originate from a parallel Earth and have `planet_earth`. Their biology justifies `biological_kromagg`, while sliding devices, fleets, and suppression systems justify `technological`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[kromagg]/Basis[planet_earth,biological_kromagg,technological]`

## Answers to key questions

**→ Key question 1:** worlds interact through media transfer and devices that leave local consequences. Alternative history is not a simulation and does not devalue its inhabitants.

**→ Key question 2:** A double is another participant in contact, not an accessible copy of a familiar person. Trust cannot be transferred between carriers solely on the basis of external similarity. Encountering other versions of the world changes travelers through new interactions.

**→ Key question 3:** stability requires that the rate of the inhabitants of each Earth be recognized. Closing or destroying a foreign world for the sake of one’s own security reproduces the conquering logic of the Cromaggi.

**→ Key question 4:** Doubles have independent `U`; external similarity and later mergers do not establish identity.

**→ Key question 5:** Transitions between parallel Earths differ from returning along `W@t`.

**→ Key question 6:** Parallel Earths contain variants of `Civ[earth]` with different institutions and traces; shared origin does not establish identity, while `Civ[kromagg]` expansion changes boundaries through war.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `Civ[kromagg]/Basis[planet_earth,biological_kromagg,technological]`; sliding multiplies possible trajectories but guarantees neither sustainable contact nor merged understanding between doubles.

## Open questions

— none
