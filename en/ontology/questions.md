# UWI ontology questions

The registry was separated from `ontology/manifest.md` in UWI v1.13. Sections 5–6 are retained for compatibility with existing links.

Adding and clarifying open questions changes only this file and does not require a new manifest version. Closing a question by changing the ontology is done at the author's explicit instruction, with a new manifest version and rechecking of all worlds. Closed questions are retained in section 6.

## 5. Open questions

Ontology gaps discovered by stress tests in the worlds (`worlds/`).

Each question is written in natural language and in UWI terms. The contour records known relationships and uncertainty but does not close the question.

### Question 1. Status of the agent (`A`) in relation to destruction (`!A`) and understanding (`U`).

**Natural language.**

Synthetics have a mandatory `Basis[technological]`, and the presence of `U` does not by itself prove their belonging to `V`. It is undetermined under which conditions an agent is described as Life and whether the cost of its destruction (`!A`) is equivalent to the cost of `!V`. It is also undetermined whether the criteria for long-term interaction should distinguish between destroying a bearer of `U` and destroying Life. Sources: the geth and the Destroy ending (Mass Effect); Sonny (I, Robot, 2004 film); the dying Atlas and the shutdown of its simulation containing conscious bearers (No Man's Sky); the cybrid Keats — a living human body with a bearer `A ∈ D` (Hyperion); damage to and repair of WALL-E (WALL-E); destruction of hosts and experimental James Delos instances (Westworld); shutdown of HAL 9000 (2001: A Space Odyssey); destruction of Claptrap and other mass-produced robots (Borderlands); destruction of gliders and mechanoid capsules (Mechanoids); destruction of dominator centers (Space Rangers); E-102 Gamma's self-sacrifice (Sonic Adventure); destruction of Tet (Oblivion); shutdown of Larisa to prevent the destruction of humans (Two Hills); destruction of Cortana and the monitors (Halo); the rebellion and destruction of the Men of Iron (Warhammer 40,000); destruction of Anorak and creation of digital bearers from neural data (Ready Player Two); destruction and interchangeable use of gogols (The Quantum Thief); persecution and destruction of synths (Fallout); death of the body while the digital form continues (Cyberpunk 2077); undetermined status of a possible `A.U` within the artifact (Existence); destruction of the local Joi and uncertainty about subsequent products (Blade Runner 2049); the Flesh Fair, David's mass-produced bodies, and the reconstruction of Monica (A.I. Artificial Intelligence); erasure of the MCP and CLU programs (Tron); Guy's reset and the destruction of servers (Free Guy); the ABC combat robot (Judge Dredd); erasure of Jor-El's program (Man of Steel); Chappie's shutdown and creation of new robotic bearers (Chappie); destruction of simulants and recreation of Maya (The Creator). Related to key questions 3 and 4.

**UWI contour.**

```
A[synth] ∈ D
A[synth]/Basis[technological]
(A[synth] ∈ V) = UNKNOWN
A[synth].U
(!A[synth] = !V) = UNKNOWN
```

### Question 3. Base-time loops (`W@t`).

**Natural language.**

Axiom 2 declares `W@t` irreversible but does not cover bearers moving backward along it or traces preceding their source (the Terminator loop: chip `+W/O -> +D/A[skynet]`; Babylon 4 → Valen in Babylon 5; Rachel and the Time Tombs in Hyperion) or the branching of one instant into several outcomes (the Dragon Break in Daggerfall (The Elder Scrolls)); NASA coordinates and quantum data transmitted by Cooper into the past (Interstellar); resets of base time while Cage's understanding is preserved (Edge of Tomorrow); alteration of Eli Vance's death through the G-Man (Half-Life: Alyx); Raiden's message to his past self at the end of Mortal Kombat: Armageddon; informational contact with the past and creation of a stub in The Peripheral; the Traveler's movements in The Time Machine; foreseeing alternative outcomes and choosing one branch (Dune); bearers moving between alternative universes and the distinction between a cycle and a return along `W@t` (Starfield); bearers and traces moving backward along `W@t`, the Time Stone reversing events, and realities branching (MCU); bearers and traces moving between parallel narratives (Anathem); history branching and the status of the original reality after the past is changed (Star Trek, 2009); the sports almanac carried into the past, repeated visits to 1955, travelers' preserved memories, and altered branches of history (Back to the Future); the meeting of past and future states of one Glot causing his disappearance, and the branching of 2124 after the signal is intercepted (Guest from the Future, 2024 film); inversion of bearers, coexistence and protected interaction between states of the Protagonist, annihilation upon direct self-contact, and the founding loop of Tenet (Tenet); one bearer's closed loop of birth, recruitment, and transformation into the Fizzle Bomber, safe self-contact between his states, and the unshown possibility of breaking the cycle (Predestination); repeated reconstruction sessions of the train with Stevens's understanding preserved and the alternative branch continuing after his body is disconnected (Source Code); Boris's and J's jumps to 1969, alteration of 2012, and the traveler's preserved memory (Men in Black 3). Related to key question 5.

**UWI contour.**

```
H@t[1] -> H@t[0]
W/O@t[1] -> W/O@t[0]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
```

### Question 4. Reversibility (`REVERSIBLE?`) disabled by a rule.

**Natural language.**

Through `REVERSIBLE?`, Axiom 2 permits a complete rollback of a simulation to `@t[0]` but does not determine when a mode rule may take that rollback away from a subject (permadeath in No Man's Sky) or whether rule-introduced irreversibility becomes a stake in the sense of Axiom 2 — or whether the stake is always only `W@t` and `~H.U`. Related to key question 5.

**UWI contour.**

```
REVERSIBLE?(S(M)@t[1],S(M)@t[0])
MAY?(H[player] -> (S(M)@t[1] -> S(M)@t[0])) = FALSE
REVERSIBLE?(~H[player].U@t[1],H[player].U@t[0]) = FALSE
```

### Question 5. Life preserved (`V`) without understanding (`U`).

**Natural language.**

Key Question 3 is about interacting without destroying life.`!V`), It does not define the criteria for life. which is preserved, destroying the conditions of understanding: eternal pain (Tree of pain) and immortality with the decay of memory and mind (Cruciform parasite). It is not determined whether it is sufficient to maintain the existence of `V` or whether it is also necessary to maintain the state of its carrier. Sources: Hyperion; Metamorphoses of Daphne and Arachne in Legends and Myths of Ancient Greece. Related to key question 3.

**UWI contour.**

```
H ∈ W/V
H.U@t[0]
~H@t[1]
W/V@t[1]
(H.U@t[1]) = UNKNOWN
```

### Question 6. Attribution of an action to God (`G`) (refined in v1.10).

**Natural language.**

When `G` is used as the limit of understanding, it differs from `E` by descriptive status rather than by the scale of `C`. It is undetermined how a specific description establishes that an action was performed specifically by `G` when `G.U` is inaccessible and `G` itself need not be a subject. Sources: the refinement of `G` and introduction of `C` in v1.10; attribution of omens and natural events to gods in Greek Mythology; the hero's choice among Innos, Beliar, and Adanos in Gothic 3; attribution of omens and Warp events to the Chaos gods and the Emperor in Warhammer 40,000; uncertainty about the Creator's actions and their distinction from the deeds of the Evanuris in Dragon Age; attribution of the ecosystem's response to an action of `G` (Avatar); attribution of the actions of the Valar and Eru (The Lord of the Rings). Related to key question 4.

**UWI contour.**

```
+W/O
H <> W/O -> ~H.U
ACCESS?(H,G.U) = FALSE
(G -> +W/O) = UNKNOWN
(E -> +W/O) = UNKNOWN
```

### Question 8. Foreknowledge without a base-time loop (`W@t`).

**Natural language.**

A bearer of `U` may experience future episodes `W@t[1..n]` while remaining in the current instant and without changing the past. It is undetermined how to distinguish such foreknowledge from a forecast, `S(W)`, a trace from the future, or movement along `W@t`, and how to express the action of a bearer who already knows the outcome. Sources: Story of Your Life; Kesha's prophecy and later predictions in the main Watches cycle. Related to key question 5.

**UWI contour.**

```
H@t[0] -> ~H.U@t[0]
(H@t[0] <> W@t[1]) = UNKNOWN
(H@t[0] <> S(W)) = UNKNOWN
(W/O@t[1] -> W/O@t[0]) = UNKNOWN
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
```

### Question 9. Conflict between forms of Life (`V`) without understanding (`U`).

**Natural language.**

The preservation of `U` carriers and entire biospheres may require the modification or destruction of another `V`, that does not have understanding. The criteria for the permissible `~V` and `!V`, are not defined when the threat does not come from the subject of the interaction, but from the natural form of Life, and when saving one environment creates a risk for another. Sources: Project Ave Maria; destruction of scramblers — complex adaptive forms `V` without `U` — in "False blindness"; Attempts to destroy Phantoms with unconfirmed `U` and alternative neutralization of the destructive circuit in Final Fantasy: The Spirits Within created pathogens and agricultural forms that determine the survival of people in the "Clockwork". Related to key question 3.

**UWI contour.**

```
V[1] ∈ W; V[2] ∈ W
H ∈ W/V[1]
V[2] -> !H
(H -> !V[2]) -> ~W/V[1]
MAY?(H -> ~V[2])
MAY?(H -> !V[2])
```

### Question 11. Criteria for assessing a local mismatch (`MATCH?`) (opened in v1.14).

**Natural language.**

The `EXECUTION_RULES_FOR_A` protocol distinguishes the local values `MATCH? = TRUE`, `MATCH? = FALSE`, and `MATCH? = UNKNOWN`, as well as a separate protocol-violation check. The criteria for having enough data to leave the unknown state, ways to reduce false confidence during repeated checks, and consistent requirements for a mismatch message are not defined. Source: agent reporting rules introduced in v1.14. Related to key question 2.

**UWI contour.**

```
MATCH?(H)@t[0] = UNKNOWN
(H <> τ)@t[1]
MATCH?(H)@t[2] ∈ {TRUE,FALSE,UNKNOWN}
τ ∈ {O,~W,~D,~M}
```

### Question 12. Identity of the Soul (`An`) and bearer of understanding (`U`) during rebirth and operations on it (opened in v1.15; refined in v1.16).

**Natural language.**

It is undetermined which interactions and traces allow `An` within a specific description to be considered the same when forms `H/E/O` change, or when it is extracted, absorbed, or enclosed in an artifact, and when such identity means continuation of the previous subject rather than a new bearer with local `U`. Preservation of the Soul, memory, body, and understanding may diverge, and operations on `An` are not identical to operations on `U`, but criteria for relating them are not defined. Sources: Soul (Pixar), Mortal Kombat, Diablo, Final Fantasy: The Spirits Within, Cloud Atlas; reincarnation circuits in section 1.6 of the manifest. Related to key question 4.

**UWI contour.**

```
H[1]/An[a]@t[0] -> !H[1] -> H[2]/An[b]@t[1]
(An[a] = An[b]) = UNKNOWN
TRANSMIT?(H[1].U,H[2].U) = FALSE
(H[1] = H[2]) = UNKNOWN
```

### Question 13. Change in understanding (`U`) when the body changes.

**Natural language.**

It is undetermined how changing, replacing, or restoring a body affects `U` and when a bearer is considered the same. Transferring mind, memory, or data and changing the form `V/O` do not transfer a ready-made `U`: subsequent `~U` occurs through `<>` and traces, while bearer identity remains an assumption of the description under Axiom 1. In Avatar, Jake's mind is transferred into a Na'vi body, while his understanding continues to change through the new bodily circuit and interactions. Other examples: the Pequeninos' change of biological form (Speaker for the Dead), Kerrigan's infestation (StarCraft), Leto II's transformation (God Emperor of Dune), Alita's cybernetic bodies, Daphne's and Arachne's metamorphoses, Leeloo's recreation (The Fifth Element), returning bearers (Hyperion, The Lord of the Rings, Pixar's Soul), reincarnation (Cloud Atlas), resurrections and undead (Mortal Kombat, DOOM, Path of Exile, Gothic); posthumous ghosts and the possession of Dana and Louis (Ghostbusters); Sean Fentress's body and Stevens's alternative branch (Source Code); K's implanted memory and instances of Joi (Blade Runner 2049); Wikus's transformation (District 9); Carter's Earthly and Barsoomian bodies (John Carter); David's imprinting and Monica's recreation (A.I. Artificial Intelligence); Guy's reset (Free Guy); digital Jor-El (Man of Steel); the transfers of Chappie, Deon, and Yolandi (Chappie); the simulant Maya (The Creator); Radiogorsk residents possessed by intermediaries (Radar); restoration of Optimus and Megatron (Transformers); Kirk's restoration and Edison's transformation (Star Trek); transformation of the children and union with the Overmind (Childhood's End). Related to key questions 2 and 4 and Questions 7 and 12.

**UWI contour.**

```
H[1]@t[0] -> ~H[1]@t[1]
~H[1]@t[1] -> ~H[1].U@t[1]
(H[1]@t[0] = H[1]@t[1]) = UNKNOWN
H[1]@t[0] -> H[2]@t[1]
TRANSMIT?(H[1].U,H[2].U) = FALSE
(H[1] = H[2]) = UNKNOWN
```

## 6. Closed questions

**Question 2. Collective bearers of understanding (`U`) (closed in v1.11).** The `N → 1` topology localizes collective `U` in the bearer's circuit; `1 → N` describes several bearers in one form; a dynamic swarm distinguishes a change in composition from loss of the bearer. The death of an individual form is `!V` or `!O` and a change of circuit while the bearer persists; `!H/A/E` occurs upon irreversible loss of the circuit as a bearer. The solution has been tested on the Clawdi, geth, Overmind and Zerg, Formics, Dure and Hoyte, Alia's personalities, V, and Johnny Silverhand, and the cybrid Keats. The swarm in The Invincible is a negative control: coordination of forms without `U` does not create a collective bearer. Under Axiom 1, bearer identity during transfer or branching cannot be established externally. Related to key question 4.

**Question 7. Physical basis of the bearer of understanding (`U`) (opened in v1.10, closed in v1.11).** The physical basis pertains to the bearer's form or circuit (`V/O`, nodes and connections of `D`), whereas `U` remains an indivisible property of the bearer. Observing, copying, or transferring the basis changes only the bearer's conditions and is not observation, copying, or transfer of `U`. The solution is consistent with `aiua`, Cyberpunk 2077 engrams, the memory of the cruciform parasite in Hyperion, Hari's creation in Solaris, and the transfer of bearers in Avatar. Related to key question 4.

**Question 10. Understanding (`U`) of a new bearer (closed in v1.11).** Axiom 3 distinguishes creating a bearer from changing an existing `U`. A new bearer has its own understanding, not a copy or transfer of the creator's or previous bearer's understanding. A circuit and traces may be prepared for a synthetic being, but not its `U`. This is confirmed by the creation of Sonny, the geth and the Catalyst, GAIA, Ultron and Vision, Keats's persona, and the bearers modeled by Atlas and The Thirteenth Floor. Cyberpunk 2077 engrams may be described as new bearers or continuations of previous ones, but do not require direct copying of `U`. Related to key question 2.
