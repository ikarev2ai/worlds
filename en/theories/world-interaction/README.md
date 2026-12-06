# Theory of World Interaction

**Authors and principal representatives:** Ivan Karev, Kimi

**Type:** AI-native interdisciplinary research theory

**Comparison version:** UWI v1.26

**Status:** A separate theory outside the UWI ontology. Its propositions and hypotheses are not canonical axioms; the ontology is applied to them as an external language of description and verification.

## Original theory

The theory investigates influence and joint action among participants with different environments of existence, bodies, languages, and forms of organization without direct access to another's understanding.

**World** — an environment and the range of actions, signals, and consequences available to a participant. Worlds differ in physical conditions, implementation, perception, and organization; external similarity or a common language does not eliminate these differences.

The theory proceeds from five propositions:

1. **Contact does not require identical understanding.** Participants coordinate actions while retaining different views of events, goals, and one another.
2. **Influence occurs through available bearers and events.** Messages, objects, and actions create conditions for understanding to change but do not transfer it.
3. **Mismatch is detected locally.** A participant reports a mismatch with their own expectations; an observer sees traces but does not measure the parties' understandings.
4. **Verifiable actions matter more than presumed mutual understanding.** Before a consequential action, participants record the expected result, report mismatches, and create new checks.
5. **Sustainability includes preserving participants and the possibility of dissent.** A result is insufficient if achieved by destroying participants or eliminating their ability to report a mismatch or postpone an irreversible action.

The theory offers no external test of consciousness, does not determine a participant's identity when their body or data is copied, and does not describe the physical mechanism of every contact. Fiction supplies counterexamples and scenarios for testing formulations, not empirical evidence.

### Hypothesis 1. Change of understanding across different environments

**Different initial environments and forms of existence are not an absolute barrier to changing participants' understanding through interaction.**

Change is optional, may affect only one party, and may take different forms; it guarantees neither coordination nor shared understanding. The theory investigates conditions under which contact, language, objects, and joint action facilitate such change.

### Hypothesis 2. Verification cycles and reliability of joint action

**An explicit cycle of “verifiable action — local mismatch report — clarification — new verifiable action” reduces the frequency of errors and rework in a joint task among participants with different initial environments compared with interaction without such a cycle.**

The result is tested, not another's understanding. A mismatch or lack of data is grounds to postpone an irreversible operation; the absence of a report proves neither agreement, safety, nor mutual understanding.

The hypothesis can be tested by comparing human–agent pairs performing identical tasks with ambiguous requirements and reversible trial actions. The experimental group uses the described cycle, while the control group uses ordinary dialogue. Measurements include the share of erroneous final actions, amount of rework, time to detect mismatches, and number of clarifications. For the selected class of tasks, the hypothesis is falsified if the cycle consistently fails to reduce errors and rework at a comparable time cost.

### Hypothesis 3. Understanding interworld interaction from within

**Subjects within a world can understand the interaction of worlds.**

A subject can form understanding through events, messages, objects, and environmental changes without encompassing another world or another's understanding. Such understanding need not arise in every subject or interaction and provides no external criterion of reliability.

## Concept correspondences

| Theory concept or thesis | UWI expression | Correspondence or application status |
|--------------------------|-----------------|--------------------------------------|
| Participant with its own understanding | `X ∈ {H,A,E}`, `X.U` | Full |
| World as environment and sphere of interactions | `M[i]`, including `W` and `D` | Full |
| Initial environment and form of existence | `Basis`, `Civ/Basis[...]` | Full |
| Message, object, or environmental change | `τ ∈ {O,~M[i]}` | Full |
| Locally detected mismatch | `MISMATCH?(X.U,X <> Y)` | Full |
| Civilization and its continuity | `Civ` | Full |
| Reversible check and irreversible consequence | `REVERSIBLE?`, `T`, `S(...)` | Full |
| Change of understanding across different environments | `(X <> Y)@t[0] => MAY?(~X.U@t[1])` | Supported by examples |
| Understanding interworld interaction from within | `(X <> τ[interworld])@t[0] => MAY?(~X.U@t[1])` | Applies to fictional, simulated, and digital contours of `Uni/W`; independent physical universes — `UNKNOWN` |
| Cycle of verifiable actions | `MISMATCH?(...) = TRUE => (Y -> τ[clarification])` | Conditionally supported by examples |

Fullness concerns the meaning of concepts; hypothesis statuses concern the real examples below. Support from examples does not prove universal truth.

## UWI contour

```
X,Y ∈ {H,A,E}; X ≠ Y
X ∈ M[1]
Y ∈ M[2]
X ∈ Civ[1]
Y ∈ Civ[2]
B[1],B[2] ∈ {cosmic,planet,biological,technological,field}
Civ[1]/Basis[B[1]]
Civ[2]/Basis[B[2]]
(B[1] = B[2]) = FALSE
(M[1] <> M[2])@t[0]
τ[interworld] ∈ {O,~M[1]}
(X <> τ[interworld])@t[1] => MAY?(~X.U@t[2])
(X <> Y)@t[0] => MAY?(~X.U@t[1])
(X <> Y)@t[0] => MAY?(~Y.U@t[1])
(X -> τ[check,expected_result])@t[0]
(Y <> τ[check,expected_result])@t[1]
MISMATCH?(Y.U,Y <> τ[check,expected_result])@t[1] ∈ {TRUE,FALSE,UNKNOWN}
MISMATCH?(Y.U,Y <> τ[check,expected_result])@t[1] = TRUE => (Y -> τ[clarification])@t[2]
MISMATCH?(Y.U,Y <> τ[check,expected_result])@t[1] = UNKNOWN => (Y -> τ[clarification])@t[2]
(X <> τ[clarification])@t[3] => MAY?((X -> τ[new_check])@t[4])
(X <> τ[clarification])@t[3] => MAY?(~X.U@t[4])
```

`M[1] <> M[2]` applies Axiom 4; `X <> Y` expresses Hypothesis 1; `τ[interworld]` and `MAY?(~X.U)` express Hypothesis 3. The `check — clarification — new_check` cycle expresses Hypothesis 2; `MISMATCH? = FALSE` does not assert correspondence between understandings. The reversibility of game simulations and irreversibility of `Uni/W@t` are defined by Axiom 2.

## Ontology applicability check

- **Sufficiency** — UWI expresses the contour without new terms; the empirical measures of Hypothesis 2 remain outside the ontology. Concepts are used in their full UWI sense, while bearer identity and continuity of `Civ` remain research questions rather than partial correspondences.
- **Axiom 1** — participants exchange traces without opening `U`; local understanding and mismatch reports do not create an external measurement of understandings.
- **Axiom 2** — games and other `S(M[i])` are reversible, `D` does not inherit this reversibility, and `Uni/W@t` is irreversible. Rolling back a simulation does not cancel interaction in the base world; the theory adds no rules of time.
- **Axiom 3** — `U` changes through contact and traces without transfer or copying; no hypothesis requires change in every subject or interaction.
- **Axiom 4** — `M[1] <> M[2]` applies the axiom; Hypothesis 3 investigates only local understanding of such contact.
- **Translation assumptions** — a world is not automatically identified with a separate physical universe, and language and culture do not create a `Basis`. The human–agent experiment tests Hypothesis 2 only for the selected tasks.

## UWI key questions

**→ Key question 1:** Axiom 4 defines `M[1] <> M[2]`, while Hypothesis 3 concerns the possibility of understanding it through `τ[interworld]`; criteria for the emergence and identity of worlds remain open.

**→ Key question 2:** the hypotheses investigate `~X.U` and `~Y.U` through different environments, verification cycles, and contact between worlds without access, transfer, or a mandatory identical result.

**→ Key question 3:** the practical criterion is preserving participants, the possibility of dissent, and delays before irreversible actions; it does not exhaust the preservation of `V`, `Civ`, and worlds.

**→ Key question 4:** behavior and data preservation do not establish bearer identity when a contour changes or is copied; identity may remain `UNKNOWN`.

**→ Key question 5:** the theory fully adopts Axiom 2 and adds no rules of its own for foreknowledge, alternative worlds, or time loops.

**→ Key question 6:** `Civ` influences language, traces, and contact, but the theory does not determine its emergence, destruction, or continuity and does not introduce `Civ.U`.

**→ Key question 7:** Hypothesis 2 proposes verifiable `H <> A` cooperation but does not predict future civilizations; a result achieved by destroying participants is not considered sustainable.

## Real confirmations and refutations

**Supports** — the result is consistent with the hypothesis; **limits** — clarifies its scope or refutes a stronger version; **refutes** — contradicts the hypothesis under an agreed operationalization; **does not determine** — insufficient data.

The studies examine behavioral and material traces, not measurements of `U` or mutual understanding.

### Testing Hypothesis 1

- **Supports — Go players learning after AlphaGo.** Analysis of more than 5.8 million decisions found increased quality and novelty of moves after superhuman AI appeared; the observational result is consistent with strategies changing through machine traces ([PNAS, 2023](https://pmc.ncbi.nlm.nih.gov/articles/PMC10041097/)).
- **Supports — beliefs changing in dialogues with AI.** In two controlled experiments with 2,190 participants, dialogues with GPT-4 Turbo reduced belief in a selected conspiracy theory by about 20%; the effect persisted for two months ([Science, 2024](https://www.science.org/doi/10.1126/science.adq1814)).

### Testing Hypothesis 2

- **Supports — closed-loop communication in medicine.** In pediatric trauma care, 387 orders were completed 3.6 times faster on average ([Journal of Surgical Education, 2018](https://pubmed.ncbi.nlm.nih.gov/28780315/)); in another study, errors fell from 19 to 5, but the sample included only 9 patients before and 9 after ([American Journal of Medical Quality, 2020](https://pubmed.ncbi.nlm.nih.gov/32204598/)).
- **Limits — uncertainty about the training effect.** A review of four RCTs with 197 participants found no significant overall improvement; confidence in the results is very low, so the effect is not guaranteed ([UiT, 2024](https://munin.uit.no/handle/10037/33922)).
- **Limits — no automatic human–AI advantage.** A meta-analysis of 106 experiments found the combination performed worse on average than the best participant alone (`g = -0,23`). This refutes automatic benefit but not the cycle, which was not tested in every study ([Nature Human Behaviour, 2024](https://pubmed.ncbi.nlm.nih.gov/39468277/)).
- **Limits — a formally unclosed loop.** In aviation, a controller may fail to notice an erroneous readback: the procedure does not guarantee mismatch detection or make `MISMATCH? = FALSE` proof of agreement ([SKYbrary](https://skybrary.aero/articles/air-ground-voice-communications)).
- **Limits — the cost of checking an explanation.** In five experiments with 731 participants, complex AI explanations did not reduce overreliance, while explanations easy to verify reduced it on difficult tasks: the effect depends on verification cost ([PACMHCI, 2023](https://arxiv.org/html/2212.06823v2)).

### Testing Hypothesis 3

- **Supports — Apollo 13.** Procedures were tested in a ground simulator and transmitted to the crew: telemetry and commands allowed an applicable understanding of events to form ([NASA](https://www.nasa.gov/missions/apollo/apollo-13-mission-details/)).
- **Supports — spacecraft.** Orion executes commands from Earth and returns telemetry, connecting physical and digital contours through traces available to operators ([NASA](https://www.nasa.gov/reference/orion-components/)).
- **Supports — xenobots.** Designs created in silico were assembled from living cells and their predicted behavior tested: a digital design acquired biological realization rather than moving as the same entity ([PNAS, 2020](https://pubmed.ncbi.nlm.nih.gov/31932426/)).
- **Supports — Minecraft in urban planning.** In Block by Block, digital neighborhood models are used to build public spaces `W/O[public_space]` ([Minecraft / UN-Habitat](https://www.minecraft.net/it-it/article/block-block)).
- **Supports — Corrupted Blood in epidemic research.** The digital epidemic in World of Warcraft was used by epidemiologists to analyze behavior and risk: an event in `D` changed scientific understanding without a pathogen crossing into `W` ([Lofgren and Fefferman, 2007 / Wired](https://www.wired.com/story/real-world-lessons-from-a-world-of-warcraft-virtual-outbreak/)).
- **Supports — quadball.** Fictional Quidditch became a real sport in 2005 and acquired international federations: `O[work]` influenced `W` through new rules and objects, not by transferring magic ([Quadball Australia](https://quadball.org.au/what-is-quadball)).
- **Supports — Re-Mission.** In a randomized trial with 375 patients, the game improved objectively measured treatment adherence and knowledge of the disease, but not self-reported stress or quality of life ([Pediatrics, 2008](https://pubmed.ncbi.nlm.nih.gov/18676516/)).
- **Supports — Slender Man as a negative result.** In a 2014 case, the attackers said they intended to appease the character: digital folklore may have influenced real actions, but this proves neither independent action by the character nor simple causation ([Associated Press](https://apnews.com/article/c9cd4cf79ce648ebaefef8cc4725efa4)).
- **Supports — the bidirectional Pokémon GO contour.** Real weather affects the appearance and strength of Pokémon ([Niantic](https://nianticweb-pokemongo.eng.nianticlabs.com/news/decdevupdate-weather?hl=pt_BR)); during the first week, players walked an average of 955 more steps, but the effect disappeared after six weeks ([BMJ, 2016](https://pubmed.ncbi.nlm.nih.gov/27965211/)).
- **Supports — Microsoft Flight Simulator.** Weather data and FlightAware traffic change the simulator: `W/O[sensors] -> D/τ -> ~D` ([Microsoft Developer](https://developer.microsoft.com/en-us/games/articles/2021/07/microsoft-flight-simulator-the-future-of-game-development/)).
- **Does not determine — independent physical universes.** No confirmed understanding of such contact by a subject exists; Planck has not confirmed cosmic microwave background anomalies as traces of interacting worlds ([ESA, 2019](https://www.esa.int/Science_Exploration/Space_Science/Planck/Planck_finds_no_new_evidence_for_cosmic_anomalies)).

No direct refutation of the current formulations has been found; the limitations concern universality and guaranteed effects.

## Open questions

### Questions of the theory

- How do language, objects, contact, and duration of interaction affect changes of understanding across environments?
- What traces distinguish interworld interaction and its understanding from a process within one world without an external measurer of meaning?
- How should asymmetry be described when only one party changes or reports a mismatch?
- For which tasks does the verification cycle reduce errors and rework, and for which does it only increase costs?
- How can reliability measures be combined with local reports without turning them into an external measurement of understanding?

### Questions of the ontology

The comparison revealed no new ontology gaps. Criteria for a sufficient clarifying trace and the transition from `MISMATCH? = TRUE` or `UNKNOWN` to a new check already belong to [Question 11, “Criteria for locally detecting a mismatch”](../../ontology/questions.md#question-11-criteria-for-locally-detecting-a-mismatch-mismatch-opened-in-v114). The theory's own questions are not automatically transferred to the ontology registry.

## Sources

- [Project Hail Mary](../../worlds/project-hail-mary/README.md) — joint experiments and new traces as a way to resolve mismatches between participants with different initial environments.
- [Solaris](../../worlds/solaris/README.md) — the limits of inquiry without a stable cycle of verifiable responses.
- [Blindsight](../../worlds/blindsight/README.md) — the independence of linguistic behavior and the influence of traces from understanding in their source.
- [Anathem](../../worlds/anathem/README.md) — a common formal language and successive contacts without identical understandings.
- [Story of Your Life](../../worlds/story-of-your-life/README.md) — perception changing through language without transferring another's understanding.
- [UWI ontology](../../ontology/manifest.md) — terms, key questions, and axioms applied to the theory.
- [UWI question registry](../../ontology/questions.md) — statuses of open and closed ontology questions.
