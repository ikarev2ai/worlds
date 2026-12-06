# Starfield — Unity and Repeatability of Worlds

**Ontology version:** UWI v1.26

Researchers collect artifacts and discover the transition between universes. Repetitive search enhances media, but does not make their understanding identical to alternative versions.

## Works

**Current description:** Starfield

## Main part

**Natural language.**

Constellation explores the Settled Systems and finds unknown artifacts. Combining them and contacting the temples grants abilities and opens a path to the Unity—a contour for crossing into another universe. A carrier who passes through the Unity becomes Starborn and may repeat the search in another version of the world. The shared fictional world `M` contains multiple universes `M/Uni[1..n]`; passage through the Unity connects precisely these universes.

The Hunter and the Emissary show two ways to use repetitiveness: to accumulate power through successive cycles, or to limit its appropriation. Alternative versions of the same person have different biographies and relationships, so body-memory matching does not provide external evidence of identity. `U`.

**UWI contour.**

```
M[starfield]
H[constellation] <> M/O[artifacts,temples] -> ~H.U + C(H)
H[player] <> M/O[unity] -> H[starborn]@M/Uni[i] -> H[starborn]@M/Uni[j]
H[hunter] <> H[emissary] -> MISMATCH?(H[hunter].U,H[hunter] <> H[emissary]) = TRUE
(~H[hunter].U) = UNKNOWN
O@M/Uni[i] -> O@M/Uni[j]
Civ[united_colonies] <> Civ[freestar]
(Civ[1] = Civ[2]) = UNKNOWN
Civ[united_colonies]/Basis[planet_jemison,biological,technological]
Civ[freestar]/Basis[planet_akila,biological,technological]
(Civ[starborn]/Basis[planet,biological,technological,field]) = UNKNOWN
```

## Ontology applicability check

- **Sufficiency** — `C`, `M/Uni[1..n]`, `O` and traces describe artifacts and Stars. Alternative people are described by separate topologies `1 → 1`, and their identity is not established by an external dimension. The difference between the transition from the rollback of time remains open.
- **Axiom 1** — is performed: alternative versions of a person do not receive direct comparison `U`; Knowledge of another version of the world is transmitted through messages and actions.
- **Axiom 2** — is loaded: the transition through Unity is not a rollback `S(M)@t[0]`; Death and consequences within each universe are not negated by the beginning of the next cycle.
- **Axiom 3** — executed: artifacts and temples change media through contact Knowledge and abilities are not automatically copied between alternative people.
- **Axiom 4** — satisfied: the description contains interaction between distinct cosmological or nested contours; this does not imply interaction between every pair of worlds.

## Gods

Unity can be given the status `G` as the limit of understanding the origin of worlds and the ability to transition. However, the available transition loop does not prove subjectivity or `G.U`; Stars remain `H` with `C`, not gods.

## Superbeings

- `C(H[starborn])` — the carrier passes between universes and accumulates capabilities through repeated contours with artifacts.
- `C(H[hunter])` — uses multiple cycles to amplify and influence versions of worlds.
- `C(H[emissary])` — has a comparable contour and attempts to control other media access to `C`.

## Civilizations

- `Civ[united_colonies]`, `Civ[freestar]`, and other settlements reproduce political differences through spacecraft, cities, and archives. Artifacts and the Unity connect universes, but a carrier's transition does not prove that civilizations in different branches are identical.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[united_colonies]`.** The United Colonies formed around New Atlantis on Jemison and therefore have `planet_jemison`. Humans justify `biological`, while ships, cities, and archives justify `technological`; settlements on other worlds do not create `cosmic`.
- **`Civ[freestar]`.** The Freestar Collective formed around Akila City and has `planet_akila`. Humans justify `biological`, while ships, cities, and technical systems justify `technological`.
- **Possible `Civ[starborn]`.** The Starborn retain human bodies and use ships, but their shared original planet, self-reproducing network, and connection to the Unity are not established. Therefore `planet`, `biological`, `technological`, and `field` remain `UNKNOWN`.

**Ontology terms.**

- `Civ[united_colonies]/Basis[planet_jemison,biological,technological]`
- `Civ[freestar]/Basis[planet_akila,biological,technological]`
- `(Civ[starborn]/Basis[planet,biological,technological,field]) = UNKNOWN`

## Answers to key questions

**→ Key question 1:** worlds are connected by the transfer of the carrier through Unity and traces of artifacts; A repeatable circuit does not erase the differences of the universes.

**→ Key question 2:** Meeting an alternative version of oneself requires new interaction rather than an assumption of shared `U`; trust depends on the particular carrier's biography and actions. Successive cycles accumulate the Starborn's experience and change their understanding.

**→ Key question 3:** Repetitiveness increases the temptation to accumulate `C`; Sustainability requires limiting the appropriation of power and maintaining independent carriers in each world.

**→ Key question 4:** Alternative versions of a person are not identical to each other by virtue of body or memory.

**→ Key question 5:** The Unity moves a carrier into another universe and differs from returning along `W@t`.

**→ Key question 6:** `Civ[united_colonies]`, `Civ[freestar]`, and other settlements reproduce differences through spacecraft and archives; passage through the Unity does not prove that civilizations in different universes are identical.

**→ Key question 7:** `Civ[united_colonies]/Basis[planet_jemison,biological,technological]`; `Civ[freestar]/Basis[planet_akila,biological,technological]`; `(Civ[starborn]/Basis[planet,biological,technological,field]) = UNKNOWN`; a new cycle does not undo the previous one's consequences.

## Open questions

The transition of carriers between alternate universes and the difference of the cycle from the return by `W@t` refers to [Question 3 "Hinges of base time"](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the 'Open questions' section of the "Open questions" section.
