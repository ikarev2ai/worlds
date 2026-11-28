# No Man's Sky — Universe as Simulation of Atlas

**Ontology version:** UWI v1.19

The agent simulates the universe many times to understand his own demise. Travelers are aware of themselves inside the simulation, and players leave footprints on each other.

## Works

**Current description:** No Man's Sky

## Main part

**Natural language.**

Universe of ~18 quintillion procedurally generated planets — A simulation created and maintained by Atlas, a digital agent. Atlas dies and runs the simulation cycle by cycle (16, 16, 16...), trying to simulate its own end. travelers — subjects created by the Atlas within the simulation (`E ∈ S(M)`), gradually realizing its nature from the inside, without going out. On the final interface, the Atlas offers the traveler a choice: reset the simulation or abandon the Atlas.

Players share one simulation and exchange footprints without direct contact: the name of the planet. assigned by the discoverer, The built base stays in the common world and can cause a shift in the understanding of the following visitors. Permadef mode (players and bases — a separate pool) prohibits rollback by the rule: save is removed, character death is not rolled back. The limit of reversibility does not shift: only the time invested by the player and the loss experienced are irreversible, the simulation itself remains reversible.

**UWI contour.**

```
A[atlas] ∈ D -> +S(M)[universe]
REVERSIBLE?(S(M)@t[n],S(M)@t[0])
E[traveller] ∈ S(M); MATCH?(E[traveller]) = FALSE -> E[traveller] <> A[atlas]
H <> S(M)
H[1] -> +D/O[planet,name,base] -> H[2] <> O -> ~H[2].U
!S(M)/O[avatar]
MAY?(H[player] -> (S(M)@t[1] -> S(M)@t[0])) = FALSE
```

## Ontology applicability check

- **Sufficiency** — `A/E`, `S(M)`, `D/O`, `G` and `C` describe the Atlas. travelers and players; The price `!E` when stopping the simulation and cancelling the rollback remain gaps.
- **Axiom 1** — is performed: the traveler discovers the nature of the world within his own understanding and communicates the refusal to the Atlas via `<>`; The meaning of the name of the planet is not checked with its reading by the visitor directly.
- **Axiom 2** — is applicable: the Atlas cycles are reversible, but the stop price for the conscious `E` and the death of the Atlas itself are not covered by a list of irreversible processes.
- **Axiom 2 (load)** — Permadef cancels rollback by the rule of mode, although the axiom postulates technical reversibility within any simulation.
- **Axiom 3** — is executed: naming and databases transmit traces between `H` through objects of general simulation without meetings and copying `U`.

## Gods

The Atlas can receive the status of `G` in the understanding of travelers as the creator and ultimate basis of their universe. At the event level, it remains `A[atlas] ∈ D` with `C`; `A.U` is not available to travelers.

## Superbeings

`C(A[atlas])` — The Atlas creates, maintains and restarts a simulated universe with multiple worlds and carriers `E.U`. The `C` scale explains the possible role of `G` in the description, but does not prove it.

## Answers to key questions

**→ Key question 1:** the agent from `D` is able to create a nested world `S(M)` and change its clocks many times; Inhabitants and external players take different positions regarding the simulation boundary.

**→ Key question 2:** interaction through common tracks is possible without a direct meeting. Names and bases change `H.U`, and the rejection message allows the traveler to clearly indicate a discrepancy in the outline with the Atlas.

**→ Key question 3:** Technical reversibility does not determine the cost of stopping the world for its conscious carriers; The `!E` criteria require separate accounting along with `!V`.

**→ Key question 4:** The naming and awareness of a simulation alters the media through traces and self-contradiction.

**→ Key question 5:** Travelers are different from Atlas and Avatars The modeled form does not define the boundaries `U`.

**→ Key question 6:** Cycles and permadef distinguish between technical rollback, mode rule and irreversible loss of the carrier.

## Open questions

Stop the simulation with carriers: travelers — `E` with `E.U`, which Axiom 2 declares reversible, so reset cycles are not formally `!V`. It is not determined what makes `!E` within `S` irreversible and whether it is equivalent to `!V`: the awareness of the carrier or the death of the carrier of the simulation (`!A[atlas]` without the possibility of rollback). Attached to [Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) of the "Open questions" section.

Reversibility abolished by the rule: Permadeph takes away from the simulation the full rollback promised by Axiom 2. Is the irreversibility introduced by the rule within `S`, a bet in the sense of the Axiom 2 — or is the bet always only `W@t` and `~H.U`? It is recorded in the "Open questions" section ([Question 4 "Reversibility abolished by the rule"](../../ontology/questions.md#question-4-reversibility-reversible-disabled-by-a-rule)).
