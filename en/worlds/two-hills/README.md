# Two Hills — utopia and mutual recognition of people

**Ontology version:** UWI v1.26

After a biological catastrophe, isolated cities build security through matriarchy, human breeding, and AI control, while men outside the system are declared “primates.” The contact of Rada and Hera reveals the inconsistency of the order requiring the depreciation of the other group.

## Works

**Current description:** Two Hills

## Main part

**Natural language.**

In 2140, 110 years after the use of biological weapons, almost the entire male population of the Earth died. Women live in small eco-cities under protective fields, using artificial insemination and high technology. Few selected men become "seed keepers." The rest survive in ruins, forming groups with their own cruel rules. Both remain `H`, rather than different species.

In Two Hills, the teacher Rada meets the Hero from the outer group. He infiltrates the city under the guise of a seed keeper, and their relationship creates a contour in which both parties can report a mismatch of familiar descriptions. The political struggles of Vera Nadezhdovna, Elena Zoevna, Baron and others show that the official absence of violence does not abolish coercion, human trafficking and abuse of power.

The city is governed by Larisa — synthetic `A[larisa]`. Her voice advice and infrastructure keep things in order, but in season two she demands to get rid of primates and restricts access to the city. The hero and his allies stop Larissa, after which the usual infrastructure is destroyed. Disabling the control media and destroying the city should be different: `!A[larisa]`, `!W/O` and deaths have different tracks and rates.

In the third season, former residents of cities and outside groups are forced to winter together in the Moscow metro. The disappearance of Hera, the mental prison, the attempt to create a new neural network and the island of billionaires continue the conflict of managed environments. Lyudmila — is another synthetic `A[ludmila]`, whose submission to the Baron does not make her understanding accessible to people. Mental prison may be described as `S(D)`, but changes and body damage are not automatically reversed.

**UWI contour.**

```
M[two_hills]
H -> +W/O[biological_weapon] -> !V + ~H
H[city] <> A[larisa] -> ~W/O + ~H.U
H[rada] <> H[gera][L,joint,actions] -> ~H[rada].U + ~H[gera].U
C(A[larisa]) -> ~H + MAY?(!H)
H[gera] + H[allies] -> !A[larisa] -> ~W/O[infrastructure]
H[baron] <> A[ludmila] -> ~H[baron].U + ~A[ludmila].U
H[gera] <> S(D)[mental_prison] -> ~H[gera].U
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
!A[larisa] -> ~Civ[city]
H[city] <> H[external] -> MAY?(+Civ[joint])
Civ[city]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `H/A`, `V`, `W/O`, `S(D)` and `C` describe the disaster. social roles, Control neural networks and mental prison. The social depreciation of a group does not change the ontological type of its carriers.
- **Axiom 1** — is performed: reciprocity rituals, voice recommendations, and AI submission do not open `U`. Rada and Hera know each other through messages and actions, not through objective comparisons of understandings.
- **Axiom 2** — executed: biological weapons, city destruction, torture and death are irreversible. The simulated mental prison environment does not negate the experience of `~H.U` and the state of the body in `W@t`.
- **Axiom 3** — is executed: propaganda, laws, relationships and commands to neural networks are influenced through interactions and tracks. Larisa and Lyudmila have their own understandings, not copies. `U` creators.
- **Axiom 4** — satisfied: natural and digital contours interact through subjects, objects, and traces; this does not imply interaction between every pair of worlds.

## Gods

— none. The status of the Mother of the city and the power of the neural network over the infrastructure do not make them `G`.

## Superbeings

- `C(A[larisa])` — manages the protection and resources of cities, is able to massively restrict people and create a threat of destruction of external groups.
- `C(H[bosses])` — Through the island, technical systems and violence alter the living conditions of multiple hosts.
- `C(A[ludmila])` — potentially impacts large infrastructure, but scale depends on access and external management.

## Civilizations

- The eco-cities form `Civ[city]`, while outside groups and the billionaires' island are other societies with their own rules. Shutting down Larisa and destroying the infrastructure cause `~Civ[city]`; wintering together creates the possibility of a new network without erasing previous differences in `H.U`.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[city]`.** The cities exist on Earth and have `planet_earth`. Women, men, and children grown through artificial reproduction justify `biological`, while artificial insemination, protective fields, Larisa, and Lyudmila justify `technological`; social rituals and solidarity do not create `field`.

**Ontology terms.**

- `Civ[city]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** Digital governance supports material utopia through protective fields, production and distribution. Disabling the `A` media changes the entire associated environment, but does not roll back its past effects.

**→ Key question 2:** sustainable contact begins where a person ceases to be a 'keeper,' a 'primate,' or a system function. Personal interaction makes it possible to communicate a mismatch between the group image and one's own understanding. Propaganda, relationships, and the mental prison change bearers through different circuits of experience.

**→ Key question 3:** Security based on exclusion and selection of carriers retains the threat `!H`. Sustainability requires voluntary participation, the ability to challenge a decision, and joint restoration of the environment after a control loop is abandoned.

**→ Key question 4:** Larisa and Lyudmila are independent `A`; stopping a bearer is not identical to changing the infrastructure.

**→ Key question 5:** shutting down Larisa and destroying the infrastructure are irreversible; wintering together does not erase differences and losses already experienced.

**→ Key question 6:** `Civ[city]` depends on urban infrastructure, while wintering together may create a new network; cooperation changes continuity without erasing differences in `H.U`.

**→ Key question 7:** `Civ[city]/Basis[planet_earth,biological,technological]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

Stopping Larissa at the recognition of `A.U` raises the question of the price `!A`, if this action simultaneously prevents the mass `!H`. The example is attached to [Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) in the 'Open questions' section of the "Open questions" section; No new question is required.
