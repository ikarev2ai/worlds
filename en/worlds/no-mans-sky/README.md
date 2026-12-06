# No Man's Sky — Universe as Simulation of Atlas

**Ontology version:** UWI v1.26

The agent simulates the universe many times to understand his own demise. Travelers are aware of themselves inside the simulation, and players leave footprints on each other.

## Works

**Current description:** No Man's Sky

## Main part

**Natural language.**

The universe of approximately 18 quintillion procedurally generated planets is the simulation `S(M/Uni[atlas])`, created and maintained by the Atlas, a digital agent. Its many planets exist within one `Uni`, so a planet and the simulated universe occupy different levels of description. The Atlas is dying and runs the simulation cycle after cycle (16, 16, 16…), attempting to model its own end; Travelers are subjects created by the Atlas within the simulation (`E ∈ S(M)`), gradually realizing its nature from within without escaping it. On the final interface, the Atlas offers the Traveler a choice: reset the simulation or abandon the Atlas.

Players share one simulation and exchange footprints without direct contact: the name of the planet. assigned by the discoverer, The built base stays in the common world and can cause a shift in the understanding of the following visitors. Permadef mode (players and bases — a separate pool) prohibits rollback by the rule: save is removed, character death is not rolled back. The limit of reversibility does not shift: only the time invested by the player and the loss experienced are irreversible, the simulation itself remains reversible.

**UWI contour.**

```
M[no_mans_sky]
A[atlas] ∈ D -> +S(M/Uni[atlas])
REVERSIBLE?(S(M/Uni[atlas])@t[n],S(M/Uni[atlas])@t[0])
E[traveller] ∈ S(M/Uni[atlas]); MISMATCH?(E[traveller].U,E[traveller] <> S(M/Uni[atlas])) = TRUE -> E[traveller] <> A[atlas]
(~E[traveller].U) = UNKNOWN
H <> S(M/Uni[atlas])
H[1] -> +D/O[planet,name,base] -> H[2] <> O -> ~H[2].U
!S(M/Uni[atlas])/O[avatar]
MAY?(H[player] -> (S(M/Uni[atlas])@t[1] -> S(M/Uni[atlas])@t[0])) = FALSE
!S(M/Uni[atlas]) -> !Civ[simulated]
(Civ[simulated][restored]) = UNKNOWN
Civ[simulated]/Basis[planet,biological_simulated,technological]
```

## Ontology applicability check

- **Sufficiency** — `A/E`, `S(M)`, `D/O`, `G` and `C` describe the Atlas. travelers and players; The price `!E` when stopping the simulation and cancelling the rollback remain gaps.
- **Axiom 1** — is performed: the traveler discovers the nature of the world within his own understanding and communicates the refusal to the Atlas via `<>`; The meaning of the name of the planet is not checked with its reading by the visitor directly.
- **Axiom 2** — is applicable: the Atlas cycles are reversible, but the stop price for the conscious `E` and the death of the Atlas itself are not covered by a list of irreversible processes.
- **Axiom 2 (load)** — Permadef cancels rollback by the rule of mode, although the axiom postulates technical reversibility within any simulation.
- **Axiom 3** — is executed: naming and databases transmit traces between `H` through objects of general simulation without meetings and copying `U`.
- **Axiom 4** — satisfied: natural and digital contours interact through subjects, objects, and traces; this does not imply interaction between every pair of worlds.

## Gods

The Atlas can receive the status of `G` in the understanding of travelers as the creator and ultimate basis of their universe. At the event level, it remains `A[atlas] ∈ D` with `C`; `A.U` is not available to travelers.

## Superbeings

`C(A[atlas])` — The Atlas creates, maintains and restarts a simulated universe with multiple worlds and carriers `E.U`. The `C` scale explains the possible role of `G` in the description, but does not prove it.

## Civilizations

- The game's races form `Civ[simulated]` within the Atlas's world, while their trade and languages maintain continuity of traces. Restarting the simulation may mean `!Civ[simulated]`, but neither makes its carriers copies of a single `U` nor erases the player's already experienced history.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[simulated]`.** The simulated races originally exist on planets within the Atlas and therefore have the generalized `planet`. Their biological forms justify `biological_simulated`, while the Atlas's technological environment, ships, bases, and trading stations justify `technological`; interstellar travel does not create `cosmic`.

**Ontology terms.**

- `Civ[simulated]/Basis[planet,biological_simulated,technological]`

## Answers to key questions

**→ Key question 1:** the agent from `D` is able to create a nested world `S(M)` and change its clocks many times; Inhabitants and external players take different positions regarding the simulation boundary.

**→ Key question 2:** Interaction through shared traces is possible without a direct meeting; names and bases change `H.U`, while the message of refusal allows the Traveler to explicitly communicate mismatch within the contour with the Atlas. Naming and recognizing the simulation change carriers through traces and independently communicated mismatch.

**→ Key question 3:** Technical reversibility does not determine the cost of stopping the world for its conscious carriers; The `!E` criteria require separate accounting along with `!V`.

**→ Key question 4:** Travelers are distinct from the Atlas and the avatars; a simulated form does not define the boundaries of `U`.

**→ Key question 5:** Cycles and permadeath distinguish technical rollback, a mode rule, and irreversible loss of a carrier.

**→ Key question 6:** `Civ[simulated]` reproduces itself through languages, trade, and traces within the Atlas; a restart may destroy the network's conditions, but neither makes carriers copies of one `U` nor erases the external player's experience.

**→ Key question 7:** `Civ[simulated]/Basis[planet,biological_simulated,technological]`; development depends on preserving their contours, not on the Atlas's endless restarts.

## Open questions

Stop the simulation with carriers: travelers — `E` with `E.U`, which Axiom 2 declares reversible, so reset cycles are not formally `!V`. It is not determined what makes `!E` within `S` irreversible and whether it is equivalent to `!V`: the awareness of the carrier or the death of the carrier of the simulation (`!A[atlas]` without the possibility of rollback). Attached to [Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) in the 'Open questions' section of the "Open questions" section.

Reversibility abolished by the rule: Permadeph takes away from the simulation the full rollback promised by Axiom 2. Is the irreversibility introduced by the rule within `S`, a bet in the sense of the Axiom 2 — or is the bet always only `W@t` and `~H.U`? It is recorded in the "Open questions" section ([Question 4 "Reversibility abolished by the rule"](../../ontology/questions.md#question-4-reversibility-reversible-disabled-by-a-rule) in the 'Open questions' section).
