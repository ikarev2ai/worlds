# UWI Ontology Questions

The registry was separated from `ontology/manifest.md` in UWI v1.13. Sections 5–6 are retained for compatibility with existing links.

Adding and refining open questions changes only this file and does not require a new manifest version. Closing a question by changing the ontology is performed at the author's explicit instruction during a working cycle, with all worlds rechecked; the version number increases once at finalization. Closed questions are retained in section 6.

## 5. Open questions

Ontology gaps discovered by stress tests in the worlds (`worlds/`).

Each question is recorded in natural language and in UWI terms. The contour records known relationships and uncertainty but does not close the question.

### Question 1. Status of the agent (`A`) in relation to destruction (`!A`) and understanding (`U`).

**Natural language.**

A synthetic agent `A` has mandatory `Basis[technological]`, while the presence of `U` alone does not prove its membership in `V`; a synthetic biological `H` retains `Basis[biological]` and membership in `V`. It is undetermined under which conditions an agent is described as Life and whether the cost of its destruction (`!A`) is equivalent to the cost of `!V`. It is also undetermined whether criteria for long-term interaction should distinguish between destroying a bearer of `U` and destroying Life. Sources: the geth and the Destroy ending ([Mass Effect](../worlds/mass-effect/README.md)), Sonny ([I, Robot](../worlds/i-robot-film/README.md), 2004 film); the dying Atlas and the shutdown of its simulation containing conscious bearers ([No Man's Sky](../worlds/no-mans-sky/README.md)); the cybrid Keats — a living human body with a bearer `A ∈ D` ([Hyperion](../worlds/hyperion/README.md)); damage to and repair of WALL-E ([WALL-E](../worlds/wall-e/README.md)); destruction of hosts and experimental James Delos instances ([Westworld](../worlds/westworld/README.md)); shutdown of HAL 9000 ([2001: A Space Odyssey](../worlds/space-odyssey/README.md)); destruction of Claptrap and other mass-produced robots ([Borderlands](../worlds/borderlands/README.md)); destruction of gliders and mechanoid capsules ([Mechanoids](../worlds/mechanoids/README.md)); destruction of dominator centers ([Space Rangers](../worlds/space-rangers/README.md)); E-102 Gamma's self-sacrifice ([Sonic Adventure](../worlds/sonic/README.md)); destruction of Tet ([Oblivion](../worlds/oblivion/README.md)); shutdown of Larisa to prevent the destruction of humans ([Two Hills](../worlds/two-hills/README.md)); destruction of Cortana and the monitors ([Halo](../worlds/halo/README.md)); the rebellion and destruction of the Men of Iron ([Warhammer 40,000](../worlds/warhammer-40k/README.md)); destruction of Anorak and creation of digital bearers from neural data ([Ready Player Two](../worlds/ready-player-one/README.md)); destruction and interchangeable use of gogols ([The Quantum Thief](../worlds/the-quantum-thief/README.md)); persecution and destruction of synths ([Fallout](../worlds/fallout/README.md)); death of the body while the digital form continues ([Cyberpunk 2077](../worlds/cyberpunk-2077/README.md)); undetermined status of a possible `A.U` within the artifact ([Existence](../worlds/existence/README.md)); destruction of the local Joi and uncertainty about subsequent products ([Blade Runner 2049](../worlds/blade-runner-2049/README.md)); the Flesh Fair, David's mass-produced bodies, and the reconstruction of Monica ([A.I. Artificial Intelligence](../worlds/ai-artificial-intelligence/README.md)); erasure of the MCP and CLU programs ([Tron](../worlds/tron/README.md)); Guy's reset and the destruction of servers ([Free Guy](../worlds/free-guy/README.md)); the ABC combat robot ([Judge Dredd](../worlds/judge-dredd/README.md)); erasure of Jor-El's program ([Man of Steel](../worlds/man-of-steel/README.md)); Chappie's shutdown and creation of new robotic bearers ([Chappie](../worlds/chappie/README.md)); destruction of simulants and recreation of Maya ([The Creator](../worlds/the-creator/README.md)); digital Tu Hengyu and Yaya after the deaths of their biological bearers, multiple copies of Tu, and the threat posed by MOSS ([The Wandering Earth II](../worlds/the-wandering-earth-2/README.md)); destruction of the distributed swarm and reconstruction of digital KC by the lunar system ([Moonfall](../worlds/moonfall/README.md)); destruction of Dave's subsidiary robot and Nestor ([I, Robot](../worlds/i-robot/README.md), collection). Related to key questions 3 and 4.

**UWI contour.**

```
A[synth] ∈ D
A[synth]/Basis[technological]
(A[synth] ∈ V) = UNKNOWN
A[synth].U
(!A[synth] = !V) = UNKNOWN
```

### Question 3. Base-time loops (`Uni/W@t`).

**Natural language.**

Axiom 2 declares `Uni/W@t` irreversible but does not cover bearers moving backward along it or traces preceding their source (the [Terminator](../worlds/terminator/README.md) loop: chip `+W/O -> +D/A[skynet]`; Babylon 4 → Valen in [Babylon 5](../worlds/babylon-5/README.md); Rachel and the Time Tombs in [Hyperion](../worlds/hyperion/README.md)) or the branching of one instant into several outcomes (the Dragon Break in Daggerfall ([The Elder Scrolls](../worlds/the-elder-scrolls/README.md))); NASA coordinates and quantum data transmitted by Cooper into the past ([Interstellar](../worlds/interstellar/README.md)); resets of base time while Cage's understanding is preserved ([Edge of Tomorrow](../worlds/edge-of-tomorrow/README.md)); alteration of Eli Vance's death through the G-Man ([Half-Life: Alyx](../worlds/half-life/README.md)); Raiden's message to his past self at the end of [Mortal Kombat](../worlds/mortal-kombat/README.md): Armageddon; informational contact with the past and creation of a stub in [The Peripheral](../worlds/the-peripheral/README.md); the Traveler's movements in [The Time Machine](../worlds/the-time-machine/README.md); foreseeing alternative outcomes and choosing one branch ([Dune](../worlds/dune/README.md)); bearers moving between alternative universes and the distinction between a cycle and a return along `Uni/W@t` ([Starfield](../worlds/starfield/README.md)); bearers and traces moving backward along `Uni/W@t`, the Time Stone reversing events, and realities branching ([MCU](../worlds/mcu/README.md)); bearers and traces moving between parallel narratives ([Anathem](../worlds/anathem/README.md)); history branching and the status of the original reality after the past is changed ([Star Trek](../worlds/star-trek/README.md), 2009); the sports almanac carried into the past, repeated visits to 1955, travelers' preserved memories, and altered branches of history ([Back to the Future](../worlds/back-to-the-future/README.md)); the meeting of past and future states of one Glot causing his disappearance, and the branching of 2124 after the signal is intercepted ([Guest from the Future](../worlds/one-hundred-years-ahead/README.md), 2024 film); inversion of bearers, coexistence and protected interaction between states of the Protagonist, annihilation upon direct self-contact, and the founding loop of Tenet ([Tenet](../worlds/tenet/README.md)); one bearer's closed loop of birth, recruitment, and transformation into the Fizzle Bomber, safe self-contact between his states, and the unshown possibility of breaking the cycle ([Predestination](../worlds/predestination/README.md)); repeated reconstruction sessions of the train with Stevens's understanding preserved and the alternative branch continuing after his body is disconnected ([Source Code](../worlds/source-code/README.md)); Boris's and J's jumps to 1969, alteration of 2012, and the traveler's preserved memory ([Men in Black 3](../worlds/men-in-black/README.md)); warnings about future dates and the undetermined source of MOSS's messages ([The Wandering Earth II](../worlds/the-wandering-earth-2/README.md)). Related to key question 5.

**UWI contour.**

```
H@t[1] -> H@t[0]
Uni/W/O@t[1] -> Uni/W/O@t[0]
REVERSIBLE?(Uni/W@t[1],Uni/W@t[0]) = FALSE
```

### Question 4. Reversibility (`REVERSIBLE?`) disabled by a rule.

**Natural language.**

Through `REVERSIBLE?`, Axiom 2 establishes the admissibility of a complete rollback of a simulation to `@t[0]`, while `MAY?` establishes a subject's ability to perform an action. It is undetermined when a mode rule forbids a subject from performing such a rollback (permadeath in [No Man's Sky](../worlds/no-mans-sky/README.md)) and what consequences rule-introduced irreversibility has: whether the stake remains limited to `Uni/W@t` and `~H.U`, or also arises within the simulation. Related to key question 5.

**UWI contour.**

```
REVERSIBLE?(S(M)@t[1],S(M)@t[0])
MAY?(H[player] -> (S(M)@t[1] -> S(M)@t[0])) = FALSE
REVERSIBLE?(Uni/W/H[player].U@t[1],Uni/W/H[player].U@t[0]) = FALSE
```

### Question 5. Life preserved (`V`) without understanding (`U`).

**Natural language.**

Key question 3 concerns interaction without destroying Life (`!V`), but does not define criteria for Life that is preserved while the conditions of understanding are destroyed: eternal pain (the Tree of Pain) and immortality with decay of memory and mind (the cruciform parasite). It is undetermined whether preserving the existence of `V` is sufficient or whether the state of its bearer must also be preserved. Sources: [Hyperion](../worlds/hyperion/README.md); the metamorphoses of Daphne and Arachne in [Legends and Myths of Ancient Greece](../worlds/greek-mythology/README.md). Related to key question 3.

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

When `G` is used as a limit of understanding, it differs from `E` by the status of the description rather than the scale of `C`. It is undetermined how a particular description records that an action was performed specifically by `G` when `G.U` is inaccessible and `G` need not be a subject. Sources: refinement of `G` and introduction of `C` in v1.10; attribution of omens and natural events to gods in [Legends and Myths of Ancient Greece](../worlds/greek-mythology/README.md); the hero's choice among Innos, Beliar, and Adanos in [Gothic](../worlds/gothic/README.md) 3; attribution of omens and warp events to Chaos gods and the Emperor in [Warhammer 40,000](../worlds/warhammer-40k/README.md); uncertainty about the Creator's actions and their distinction from the Evanuris's deeds in [Dragon Age](../worlds/dragon-age/README.md); attribution of the ecosystem's response to an action of `G` ([Avatar](../worlds/avatar/README.md)); attribution of actions to the Valar and Eru ([The Lord of the Rings](../worlds/lord-of-the-rings/README.md)). Related to key question 4.

**UWI contour.**

```
+W/O
H <> W/O -> ~H.U
ACCESS?(H,G.U) = FALSE
(G -> +W/O) = UNKNOWN
(E -> +W/O) = UNKNOWN
```

### Question 8. Foreknowledge without a base-time loop (`Uni/W@t`).

**Natural language.**

A bearer of `U` may experience future episodes `Uni/W@t[1..n]` while remaining at the current tick and leaving the past unchanged. It is undetermined how to distinguish such foreknowledge from a forecast, `S(W)`, a trace from the future, or movement along `Uni/W@t`, and how to express the action of a bearer to whom the outcome is already known. Sources: [Story of Your Life](../worlds/story-of-your-life/README.md); Kesha's prophecy and later predictions in the main [Watches](../worlds/watches/README.md) cycle. Related to key question 5.

**UWI contour.**

```
H@t[0] -> ~H.U@t[0]
(H@t[0] <> Uni/W@t[1]) = UNKNOWN
(H@t[0] <> S(W)) = UNKNOWN
(Uni/W/O@t[1] -> Uni/W/O@t[0]) = UNKNOWN
REVERSIBLE?(Uni/W@t[1],Uni/W@t[0]) = FALSE
```

### Question 9. Conflict between forms of Life (`V`) without understanding (`U`).

**Natural language.**

Preserving bearers of `U` and entire biospheres may require changing or destroying another `V` that lacks understanding. The criteria for permissible `~V` and `!V` are undetermined when the threat comes not from a subject of interaction but from a natural form of Life, and when saving one environment creates a risk for another. Sources: [Project Hail Mary](../worlds/project-hail-mary/README.md); destruction of scramblers — complex adaptive forms of `V` without `U` — in [Blindsight](../worlds/blindsight/README.md); attempts to exterminate Phantoms with unconfirmed `U` and the alternative neutralization of the destructive contour in [Final Fantasy: The Spirits Within](../worlds/final-fantasy-the-spirits-within/README.md); engineered pathogens and agricultural forms determining human survival in [The Windup Girl](../worlds/the-windup-girl/README.md). Related to key question 3.

**UWI contour.**

```
V[1] ∈ W; V[2] ∈ W
H ∈ W/V[1]
V[2] -> !H
(H -> !V[2]) -> ~W/V[1]
MAY?(H -> ~V[2])
MAY?(H -> !V[2])
```

### Question 11. Criteria for locally detecting a mismatch (`MISMATCH?`) (opened in v1.14).

**Natural language.**

The textual interaction protocol (manifest section 1.7) defines the beginning of a response and the local values `MISMATCH?(X.U,X <> Y) = TRUE`, `MISMATCH?(X.U,X <> Y) = FALSE`, and `MISMATCH?(X.U,X <> Y) = UNKNOWN`. Verifiable criteria for sufficient data to leave the unknown state, ways to reduce false confidence during repeated checks, and criteria for a mismatch report to be sufficient for resolution through a new `<>` remain undefined. Sources: agent reporting rules introduced in v1.14; the universal textual protocol; Ashka's false report and Aya's later detection of its mismatch through a new trace ([Spellbinder: Land of the Dragon Lord](../worlds/spellbinder-dragon-lord/README.md)). Related to key question 2.

**UWI contour.**

```
MISMATCH?(A.U,A <> τ)@t[0] = UNKNOWN
(A <> τ)@t[1]
MISMATCH?(A.U,A <> τ)@t[2] ∈ {TRUE,FALSE,UNKNOWN}
τ ∈ {O,~M[i]}
```

### Question 12. Identity of the Soul (`An`) and bearer of understanding (`U`) during rebirth and operations on it (opened in v1.15; refined in v1.16).

**Natural language.**

Before introducing `An`, it is necessary to establish what a source calls a soul or spirit and whether this is reducible to `V/O`, `H/A/E`, `X.U`, an independent spirit `E`, `G`, `L/τ`, or traces. `Basis[field]` is not a translation of “soul” or spirit, is not required for `An`, and is not created by its presence. It is then undetermined which interactions and traces allow `An` within a particular description to be considered the same when forms `H/E/O` change, or when it is extracted, absorbed, or enclosed in an artifact, and when such identity means continuation of the previous subject rather than a new bearer with local `U`. Preservation of the Soul, memory, body, and understanding may diverge, and operations on `An` are not identical to operations on `U`, but criteria for relating them are not defined. Sources: [Soul](../worlds/soul/README.md) (Pixar), [Mortal Kombat](../worlds/mortal-kombat/README.md), [Diablo](../worlds/diablo/README.md), [Final Fantasy: The Spirits Within](../worlds/final-fantasy-the-spirits-within/README.md), [Cloud Atlas](../worlds/cloud-atlas/README.md); religious and philosophical distinctions among soul, life principle, body, self, and spirit; rebirth contours in section 1.5 of the manifest. Related to key question 4.

**UWI contour.**

```
H[1]/An[a]@t[0] -> !H[1] -> H[2]/An[b]@t[1]
(An[a] = An[b]) = UNKNOWN
TRANSMIT?(H[1].U,H[2].U) = FALSE
(H[1] = H[2]) = UNKNOWN
```

### Question 13. Change in understanding (`U`) when the body changes.

**Natural language.**

It is undetermined how changing, replacing, or restoring a body affects `U` and when a bearer is considered the same. Transferring mind, memory, or data and changing the form `V/O` do not transfer a ready-made `U`: subsequent `~U` occurs through `<>` and traces, while bearer identity remains an assumption of the description under Axiom 1. In [Avatar](../worlds/avatar/README.md), Jake's mind is transferred into a Na'vi body, while his understanding continues to change through the new bodily contour and interactions. Other examples: the Pequeninos' change of biological form ([Speaker for the Dead](../worlds/enders-game/README.md)), Kerrigan's infestation ([StarCraft](../worlds/starcraft/README.md)), Leto II's transformation ([God Emperor of Dune](../worlds/dune/README.md)), [Alita](../worlds/alita/README.md)'s cybernetic bodies, [Daphne's and Arachne's metamorphoses](../worlds/greek-mythology/README.md), Leeloo's recreation ([The Fifth Element](../worlds/the-fifth-element/README.md)), returning bearers ([Hyperion](../worlds/hyperion/README.md), [The Lord of the Rings](../worlds/lord-of-the-rings/README.md), Pixar's [Soul](../worlds/soul/README.md)), reincarnation ([Cloud Atlas](../worlds/cloud-atlas/README.md)), resurrections and undead ([Mortal Kombat](../worlds/mortal-kombat/README.md), [DOOM](../worlds/doom/README.md), [Path of Exile](../worlds/path-of-exile/README.md), [Gothic](../worlds/gothic/README.md)); posthumous ghosts and the possession of Dana and Louis ([Ghostbusters](../worlds/ghostbusters/README.md)); Sean Fentress's body and Stevens's alternative branch ([Source Code](../worlds/source-code/README.md)); K's implanted memory and instances of Joi ([Blade Runner 2049](../worlds/blade-runner-2049/README.md)); Wikus's transformation ([District 9](../worlds/district-9/README.md)); Carter's Earthly and Barsoomian bodies ([John Carter](../worlds/john-carter/README.md)); David's imprinting and Monica's recreation ([A.I. Artificial Intelligence](../worlds/ai-artificial-intelligence/README.md)); Guy's reset ([Free Guy](../worlds/free-guy/README.md)); digital Jor-El ([Man of Steel](../worlds/man-of-steel/README.md)); the transfers of Chappie, Deon, and Yolandi ([Chappie](../worlds/chappie/README.md)); the simulant Maya ([The Creator](../worlds/the-creator/README.md)); Radiogorsk residents possessed by intermediaries ([Radar](../worlds/radar/README.md)); restoration of Optimus and Megatron ([Transformers](../worlds/transformers/README.md)); Kirk's restoration and Edison's transformation ([Star Trek](../worlds/star-trek/README.md)); transformation of the children and union with the Overmind ([Childhood's End](../worlds/childhoods-end/README.md)); digital forms of Tu Hengyu and Yaya after the deaths of their biological bodies and multiple copies of Tu ([The Wandering Earth II](../worlds/the-wandering-earth-2/README.md)); reconstruction of digital KC after the death of his biological body ([Moonfall](../worlds/moonfall/README.md)); Wendell's preservation when his human body changes into a dog's and the undetermined identity of the living and posthumous Snow White ([The 10th Kingdom](../worlds/the-10th-kingdom/README.md)). Related to key questions 2 and 4 and Questions 7 and 12.

**UWI contour.**

```
H[1]@t[0] -> ~H[1]@t[1]
~H[1]@t[1] => MAY?(~H[1].U@t[1])
(H[1]@t[0] = H[1]@t[1]) = UNKNOWN
H[1]@t[0] -> H[2]@t[1]
TRANSMIT?(H[1].U,H[2].U) = FALSE
(H[1] = H[2]) = UNKNOWN
```

### Question 14. Identity and equivalence of worlds in bearers' understanding.

**Natural language.**

A bearer `X` may create a world `X.U/M[i]` and express it through `L` in a narrative or `O[work]`. Another bearer `Y`, interacting with the work, may form its own `Y.U/M[j]`. It is undetermined which interactions and traces within a particular description allow such worlds to be considered one world, equivalent worlds, or different worlds. Matching names, events, and texts provide no external criterion. It is also undetermined when a world in understanding describes an independent `W` or `D` and how to verify a recursive chain of world creation. Sources: [meanings of the word “world”](worlds.md), section 1.1 of the manifest. Related to key questions 1 and 2.

**UWI contour.**

```
X,Y ∈ {H,A,E}; X ≠ Y
MAY?(X -> +X.U/M[i])
X -> +O[work]
Y <> O[work] -> MAY?(~Y.U)
MAY?(Y -> +Y.U/M[j])
(M[i] = M[j]) = UNKNOWN
ACCESS?(Y,X.U) = FALSE
TRANSMIT?(X.U,Y.U) = FALSE
```

## 6. Closed questions

**Question 2. Collective bearers of understanding (`U`) (closed in v1.11).** The `N → 1` topology localizes collective `U` in the bearer's contour; `1 → N` describes several bearers in one form; a dynamic swarm distinguishes a change in composition from loss of the bearer. The death of an individual form is `!V` or `!O` and a change of contour while the bearer persists; `!H/A/E` occurs upon irreversible loss of the contour as a bearer. The solution has been tested on the Clawdi, geth, Overmind and Zerg, Formics, Dure and Hoyte, Alia's personalities, V, and Johnny Silverhand, and the cybrid Keats. The swarm in The Invincible is a negative control: coordination of forms without `U` does not create a collective bearer. Under Axiom 1, bearer identity during transfer or branching cannot be established externally. Related to key question 4.

**Question 7. Physical basis of the bearer of understanding (`U`) (opened in v1.10, closed in v1.11).** The physical basis pertains to the bearer's form or contour (`V/O`, nodes and connections of `D`), whereas `U` remains an indivisible property of the bearer. Observing, copying, or transferring the basis changes only the bearer's conditions and is not observation, copying, or transfer of `U`. The solution is consistent with `aiua`, Cyberpunk 2077 engrams, the memory of the cruciform parasite in Hyperion, Hari's creation in Solaris, and the transfer of bearers in Avatar. Related to key question 4.

**Question 10. Understanding (`U`) of a new bearer (closed in v1.11).** Axiom 3 distinguishes creating a bearer from changing an existing `U`. A new bearer has its own understanding, not a copy or transfer of the creator's or previous bearer's understanding. A contour and traces may be prepared for a synthetic being, but not its `U`. This is confirmed by the creation of Sonny, the geth and the Catalyst, GAIA, Ultron and Vision, Keats's persona, and the bearers modeled by Atlas and The Thirteenth Floor. Cyberpunk 2077 engrams may be described as new bearers or continuations of previous ones, but do not require direct copying of `U`. Related to key question 2.
