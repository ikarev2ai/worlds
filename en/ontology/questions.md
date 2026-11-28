# UWI ontology questions

The registry was separated from `ontology/manifest.md` in UWI v1.13. Sections 5–6 are retained for compatibility with existing links.

Adding and clarifying open questions changes only this file and does not require a new manifest version. Closing a question by changing the ontology is done at the author's explicit instruction, with a new manifest version and rechecking of all worlds. Closed questions are retained in section 6.

## 5. Open questions

Ontology gaps discovered by stress tests in the worlds (`worlds/`).

Each question is written in natural language and in UWI terms. The contour records known relationships and uncertainty but does not close the question.

### Question 1. Status of the agent (`A`) in relation to destruction (`!A`) and understanding (`U`).

**Natural language.**

Synthetics are not `V`, but if they are recognized as `U`, the price of their destruction (`!A`) in structure can be equivalent to `!V`. It is not clear whether the criteria for long-term interaction should distinguish between the destruction of the carrier `U` and the destruction of Life. Sources: Getas and the finale of Mass Effect, Sonny (I, Robot, 2004 film) Dying Atlas and stopping its simulation with conscious hosts (No Man's Sky) Kitts sybrid — living human body with carrier `A ∈ D` ("Hyperion"); damage and repair of WALL-E (WALL-E); The destruction of the masters and experimental specimens of James Delos (World Wild West); Shutting down HAL 9000 (2001: A Space Odyssey) the destruction of iron and other mass robots (Borderlands); destruction of gliders and capsules of mechanoids ("Mechanoids"); Destruction of Dominant Centers ("Space Rangers") E-102 Gamma (Sonic Adventure) The destruction of Theta (Oblivion); stop Larissa to prevent the destruction of people ("Two Hills"); destruction of Cortana and monitors (Halo); Rebellion and destruction of the Iron Men (Warhammer 40,000) Destruction of Anornak and creation of digital media on neural data (Ready Player Two); Destruction and interchangeable use of gogols (“Quantum Thief”) pursuit and destruction of synths (Fallout); Death of the body by continuing digital form (Cyberpunk 2077) Unspecified status of possible `A.U` within the artifact (Existence) Destruction of local Joy and uncertainty of subsequent products (Blade Runner 2049) Flesh Fair, David's Mass Bodies and Monica's Reconstruction (Artificial Intelligence) erasure of MCP and CLU ("Tron") programs; restarting Guy and destroying servers ("The protagonist"); ABC Combat Robot (Judge Dredd) erasing the Jor-El program (Man of Steel) Disabling Chappie and creating new robotic media (a robot named Chappie) The destruction of the simulators and the re-creation of Maya (the Creator). Related to key issues 3 and 5.

**UWI contour.**

```
A[synth] ∈ D
(A[synth] ∈ V) = FALSE
A[synth].U
(!A[synth] = !V) = UNKNOWN
```

### Question 3. Base-time loops (`W@t`).

**Natural language.**

Axiom 2 declares `W@t` irreversible, but does not cover the movement of media back along it and traces preceding its source (Terminator Loop: chip `+W/O -> +D/A[skynet]`; ); Babylon-4 → Valenus in Babylon 5 Rachel and the Tombs of Time in Hyperion and the branching of one bar into several outcomes (Dragon Rupture in Daggerfall (The Elder Scrolls)); NASA coordinates and quantum data transmitted by Cooper in the past (Interstellar); Resetting baseline time while maintaining Cage’s understanding (the “Edge of the Future”); Modifying Eli Vance's death through G-Man (Half-Life: Alyx) Raiden's message to himself in the finale of Mortal Kombat: Armageddon. informational contact with the past and the creation of a tab in “Peripheral devices”; the traveler in the "Time Machine"; anticipation of alternative outcomes and selection of one branch ("Dune"); the transition of carriers between alternate universes and the difference of the cycle from the return by `W@t` (Starfield); Moving media and traces back along `W@t`, turning events by the Time Stone and branching realities (MCU); Transition of media and traces between parallel narratives ("Anathem") The branching of history and the status of the original reality after a change in the past (Star Trek, 2009). transferring the sports almanac to the past, repeat visits to 1955, preserving the memory of travelers and changing the branches of history (“Back to the Future”); The meeting of the past and future states of one Glot, causing its disappearance, and the branching of 2124 after the interception of the signal ("One Hundred Years Ahead", film 2024); inversion of carriers, coexistence and protected interaction of the states of the Protagonist, annihilation during direct self-contact and a loop of the base of the "Argument" ("Argument"); closed birth, recruitment and transformation into a subversive of one carrier, safe self-contact of his states and the unshowed possibility of breaking the cycle ("Time Patrol"); Repeated sessions of remodeling the train while retaining Stevens' understanding and continuing the alternate branch after his body is turned off ("Source Code"); The jump of Boris and J in 1969, the change of 2012 and the preservation of the traveler's memory ("Men in Black 3"). Related to key issue 6.

**UWI contour.**

```
H@t[1] -> H@t[0]
W/O@t[1] -> W/O@t[0]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
```

### Question 4. Reversibility (`REVERSIBLE?`) disabled by a rule.

**Natural language.**

Axiom 2 via `REVERSIBLE?` allows a complete rollback of the simulation to `@t[0]`, but it doesn't define when the regime rule can take away this kickback from the subject (permadef in No Man's Sky) and whether the rule becomes an irreversibility bet in the sense of the Axiom 2 — or whether the bet is always only `W@t` and `~H.U`. Related to key issue 6.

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

When `G` is used as a limit of comprehension, it differs from `E` by the status of the description rather than by the scale of `C`. It is not specified how within a particular description it is fixed that the action is performed exactly `G`, if `G.U` is not available, and `G` itself does not have to be a subject. Sources: refine `G` and enter `C` into v1.10; Attribution of signs and natural events to the gods in Legends and Myths of Ancient Greece. Choosing a hero between Innos, Beliar and Adanos in Gothic 3 Attribution of Warp signs and events to the gods of Chaos and the Emperor in Warhammer 40,000 Uncertainty of the Creator’s actions and their difference from the actions of Evanuris in Dragon Age. Attribution of ecosystem response to `G` ("Avatar") Attribution of Valar and Eru (Lord of the Rings). Related to key question 5.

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

The carrier `U` can experience future episodes `W@t[1..n]`, remaining in the current beat and not changing the past. It is not defined how to distinguish such a prediction from a prediction, `S(W)`, a trace from the future, or a movement along `W@t`, nor how to express the action of a carrier to which the outcome is already known. Sources: “The Story of Your Life” Kesha's prophecy and later predictions in the main Watch cycle. Related to key issue 6.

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

It is not defined which interactions and traces allow `An` to be considered identical when forms of `H/E/O` change, or during removal, absorption, or enclosure in an artifact; nor when such identity means continuation of the former subject rather than a new bearer with local `U`. Preservation of Soul, memory, body, and understanding can diverge. Operations on `An` are not identical to operations on `U`, but criteria for relating them are not defined. Sources: Soul (Pixar), Mortal Kombat, Diablo, Final Fantasy: The Spirits Within, Cloud Atlas; rebirth contours in section 1.6 of the manifest. Related to key question 5.

**UWI contour.**

```
H[1]/An[a]@t[0] -> !H[1] -> H[2]/An[b]@t[1]
(An[a] = An[b]) = UNKNOWN
TRANSMIT?(H[1].U,H[2].U) = FALSE
(H[1] = H[2]) = UNKNOWN
```

### Question 13. Change in understanding (`U`) when the body changes.

**Natural language.**

It is not defined how the change, replacement or restoration of the body affects `U` and when the carrier is considered the same. The transfer of mind, memory or data and the change of form `V/O` are not the transfer of the finished `U`: the subsequent `~U` occur through `<>` and traces, and the identity of the carrier remains an assumption of the description according to Axiom 1. In Avatar, Jake’s mind is transferred to the Na’vi body, and his understanding continues to change through a new bodily circuit and interaction. Other examples include a change in the biological form of the Pekeninos (“Voice for the Dead”). Infection with Kerrigan (StarCraft) The transformation of Summer II ("God Emperor of Dune") Alita's cybernetic bodies, metamorphosis of Daphne and Arachne, Recreation of Lilu ("Fifth Element") Return of carriers (Hyperion), "Lord of the Rings," "Soul" Pixar, Reincarnation ("Cloud Atlas") Resurrection and the Undead (Mortal Kombat) DOOM, Path of Exile, Gothic); The posthumous ghosts and obsession of Dana and Louis (Ghostbusters) Sean Fentress' body and Stevens' alternate branch ("Source Code"); implanted K memory and Joy instances (Blade Runner 2049) Transformation of Vikus (District 9); Carter's Earthly and Barsoum Bodies (John Carter) Imprinting by David and recreating Monica (Artificial Intelligence) restart of Guy ("The main hero"); Digital Jor-El (Man of Steel) The transfer of Chappie, Deon and Yolandi (a robot named Chappie) Maya Simulator ("Creator") obsessed with intermediaries residents of Radiogorsk ("Radar"); Optimus and Megatron recovery (Transformers) The restoration of Kirk and the transformation of Edison (Star Trek) Transformation of children and connection with the Supermind ("End of Childhood"). Related to Key Questions 4 and 5 and Questions 7 and 12.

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

**Question 2. Collective bearers of understanding (`U`) (closed in v1.11).** Topology `N → 1` localizes a collective `U` in a contour of forms; `1 → N` describes multiple bearers in one form. A dynamic swarm distinguishes changes in membership from loss of a bearer. Death of an individual form is `!V` or `!O` and a change of contour while the bearer persists; `!H/A/E` occurs when the contour as a bearer is irreversibly lost. The solution is tested on the Tines, Geth, Overmind and Zerg, Formics, Dur and Hoyt, the personalities of Alia, Wee and Johnny Silverhand, and the Keats cybrid. The swarm in The Invincible is a negative control: coordination of forms without `U` does not create a collective bearer. Identity of bearers during transfer or branching is not externally established under Axiom 1. Related to key question 5.

**Question 7. Physical basis of the bearer of understanding (`U`) (opened in v1.10, closed in v1.11).** The physical basis is the bearer's form or contour (`V/O`, nodes and connections in `D`), while `U` remains an indivisible property of the bearer. Observing, copying, or transferring the basis changes only the bearer's conditions; it does not observe, copy, or transfer `U`. The solution is consistent with `aiua`, Cyberpunk 2077 engrams, the cruciform parasite's memory in Hyperion, the creation of Hari in Solaris, and bearer transfer in Avatar. Related to key question 5.

**Question 10. Understanding (`U`) of a new bearer (closed in v1.11).** Axiom 3 distinguishes creating a bearer from changing an existing `U`. A new bearer has its own understanding, not a copy or transfer of the creator's or former bearer's understanding. A contour and traces can be prepared for a synthetic being, but not its `U`. This is confirmed by the creation of Sonny, the Geth and the Catalyst, GAIA, Ultron and Vision, the Keats persona, and the simulated bearers of Atlas and The Thirteenth Floor. Cyberpunk 2077 engrams can be described as a new bearer or continuation of the former one, but do not require direct copying of `U`. Related to key question 4.
