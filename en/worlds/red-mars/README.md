# Red Mars — irreversible transformation of the planet and the rights of its inhabitants

**Ontology version:** UWI v1.26

The First Hundred colonizes Mars and diverges between preserving the planet and terraforming it. The technical ability to create the conditions of Life intensifies political conflict, but does not give anyone an objective criterion for the right future world.

## Works

**Current description:** Red Mars

## Main part

**Natural language.**

The first Hundred will go to Mars in 2026 and will create the first permanent settlements. John Boone, Frank Chalmers, Maya Toitovna, Sax Russell, Nadia Chernyshevskaya, Hiroko Ai, and others offer incompatible models of relationships with the planet, Earth, and within the colony.

The Reds tend to limit the transformation of the original environment, while the Greens see terraforming as the path to a self-sustaining living planet. Before the discovery of local Life, Mars is described in `W/P[mars]` without the known `V`; . Heating, atmospheric change, and importation of organisms are written as `~W/P[mars]` and `+V`. The technical repeatability of individual operations does not make the entire planetary circuit reversible.

The expansion of settlements and the arrival of new groups reinforce differences in language, economy and political loyalty. Hiroko and her supporters form their own descriptions of Mars and its way of life. Earth corporations and states seek to maintain control over resources and infrastructure, while some colonists demand independence.

The assassination of John Boone opens up an acute phase of the conflict. Sabotage, repression, destruction of infrastructure and revolution are changing both society and the planetary environment. Preserving one model of the future through violence destroys the carriers and the possibility of further harmonization.

**UWI contour.**

```
M[red_mars]
H[first_hundred] <> W/P[mars] -> +W/O[settlements] + ~W/P[mars]
H[terraformer] -> ~W/P[mars] + +V
H[red] <> H[green][L,research,politics] -> ~H.U
ACCESS?(H[red],H[green].U) = FALSE
C(H[earth_corporation]) -> W/O[infrastructure] <> H[mars] -> ~H[mars]
H[revolution] <> H[earth] -> !H + !W/O + ~W/P[mars]
H[first_hundred] -> +W/O[settlements] -> +Civ[mars]
Civ[earth] <> Civ[mars]
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[mars]/Basis[planet_mars,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `H`, `W/P`, `V`, `O`, `C` and long `dT` describe colonization and terraforming without the need for `E` or `A`.
- **Axiom 1** — is implemented: scientific models and policy programs do not reveal holistic understandings of the parties. Inconsistency becomes known through speech, decisions, and violent consequences.
- **Axiom 2** — is performed: atmospheric change, loss of life and destruction of settlements are irreversible as events `W@t`. Creating a new `V` does not eliminate the loss of the original environment.
- **Axiom 3** — is accomplished: the interaction goes through research, training, infrastructure, policy decisions and a changed planet. The common work does not copy the understanding between the colonists.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

Hiroko's areophany and other practices may describe Mars as `G[mars]` — the ultimate basis and subject of religious relations. This description does not prove a planetary `G.U`; . The event circuit retains `W/P[mars]` and the variable environment.

## Superbeings

- `C(H[terraformer])` — through planetary engineering changes the conditions of the whole environment and the possibilities of the future Life.
- `C(H[earth_corporation])` — Through capital, transport and military infrastructure subordinates the development of Mars to earthly goals.
- `C(H[revolution])` — participants, through coordinated actions, destroy the existing control circuit and infrastructure without automatically forming a common `U`.

## Civilizations

- The First Hundred begins as an expedition within `Civ[earth]`, while permanent settlements, new generations, and independent institutions gradually form `Civ[mars]`. Terraforming and revolution cause `~Civ[mars]`; population size alone does not define when the civilization emerges.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earthly states and corporations have the original environment `planet_earth`. Humans justify `biological`, while technical infrastructure justifies `technological`; regular communication with Mars does not create `cosmic`.
- **`Civ[mars]`.** The Martian network forms on Mars and has `planet_mars`. Colonists and new generations justify `biological`, while settlements, ships, and technical systems justify `technological`; transforming the planet creates no additional foundation, and Hiroko's areophany does not prove `field`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[mars]/Basis[planet_mars,biological,technological]`

## Answers to key questions

**→ Key question 1:** Humans connect Earth and Mars through the transfer of carriers, resources and `V`. The created world continues to depend on traces of the original, even as it seeks independence.

**→ Key question 2:** A shared scientific task does not eliminate differences in understanding. Long-term contact requires institutions that allow mismatch to be communicated before disagreement turns into destruction. Research and political decisions change the colonists through joint work and the altered environment.

**→ Key question 3:** terraforming should be evaluated not only for the future `+V`, but also for the irreversible loss of the original environment and the rates of living media. The independence of the world is incompatible with the imposed project of its future.

**→ Key question 4:** New generations of Martians have their own `U`; shared origin and transmission of knowledge make them copies of neither the First Hundred nor Earth's carriers.

**→ Key question 5:** Terraforming and revolution are irreversible; memory and technical records preserve traces without rolling back `W@t` or restoring deceased carriers.

**→ Key question 6:** Permanent settlements and new generations gradually form `Civ[mars]` within the original terrestrial network; revolution changes boundaries without a moment of emergence defined by population size.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `Civ[mars]/Basis[planet_mars,biological,technological]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

— none
