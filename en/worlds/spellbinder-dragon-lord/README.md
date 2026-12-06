# Spellbinder: Land of the Dragon Lord — the interworld boat and rule through the Oracle

**Ontology version:** UWI v1.26

Kathy Morgan passes through several parallel worlds where identical people are not identical bearers, technological power is mistaken for magic, and a false message changes the political order without transferring or directly observing another bearer's understanding.

## Works

**Current description:** Spellbinder: Land of the Dragon Lord (1997 TV series)

## Main part

**Natural language.**

During a family holiday in Australia, Kathy Morgan finds the scientist Mek's bamboo boat and accidentally activates it. The boat transports Kathy and Mek from Kathy's world to the Spellbinder world, where they help the prisoner Ashka escape from a labour camp. All three then arrive in the Land of the Dragon Lord. Mek created the boat to travel between parallel natural worlds: these are neither simulations nor trips back through time.

The country's ruler turns out to be a boy named Sun. His apparent magic comes from the ancient Oracle, a computer system controlling the infrastructure and a giant protective warrior. The Oracle is described as `D/O`: the ability to speak and execute commands does not itself prove `A.U`. Sun first tries to keep Kathy with him, then finds himself in her world without guards, his accustomed status, or the Oracle. There he must understand the environment and other people anew.

Ashka abandons Sun in Kathy's world and tells his sister Aya that a monster has eaten the boy. Aya accepts the report and becomes the Dragon Lord: her `MISMATCH? = FALSE` means only that she detects no mismatch, not that Ashka's words are true. When Aya sees Sun alive, the new trace changes her understanding and the earlier report is detected as a mismatch. Ashka steals the jade interface and shuts down the Oracle, after which Sharak's army conquers the country.

The damaged boat takes Kathy and Mek to other worlds. In the Immortal World, everyone became infertile after taking a cure for an epidemic. Kathy is the only child, so inhabitants dispute the right to control her, while Doctor Elvo tries to use her and Mek to produce a new generation. In the Land of the Molochs, surviving humans hide from machines that destroy humanity. Kathy disables one Moloch and promises to return. The machines are described as `D/O[moloch]` because their local `U` is not established.

In another world, Kathy sees her own parallel family, while Josh meets his parallel self. Matching names, appearances, and planets of origin make the doubles neither one bearer nor copies of each other's `U`. After returning, the heroes restore the Oracle and stop Sharak's forcible seizure of power. The invaders and their families are resettled in the sparsely populated Land of the Molochs, whose inhabitants are willing to welcome them. The Morgans return home, while Ashka is left in a desolate world. These transitions preserve the consequences of events and do not roll back experienced changes in understanding.

**UWI contour.**

```
M[spellbinder_dragon_lord]
W[kathy],W[spellbinder],W[dragon_lord],W[immortal],W[moloch],W[kathy_2] ∈ Uni
(W[kathy] = W[kathy_2]) = FALSE
H[mek] -> +W/O[transdimensional_boat]
W[kathy]/H[kathy]@t[0] -> W[spellbinder]/H[kathy]@t[1]
(W[kathy] <> W[spellbinder])@t[0]
W[spellbinder]/H[kathy]@t[1] -> W[dragon_lord]/H[kathy]@t[2]
H[sun] <> W[kathy] -> ~H[sun].U
C(H[sun]) -> H[sun] <> D/O[oracle] -> ~W[dragon_lord]
(H[aya] <> H[ashka])@t[0] -> MISMATCH?(H[aya].U,H[aya] <> H[ashka])@t[0] = FALSE
(H[aya] <> H[sun])@t[1] -> MISMATCH?(H[aya].U,H[aya] <> H[ashka])@t[1] = TRUE
(~H[aya].U)@t[1] = TRUE
H[ashka] -> ~D/O[oracle]
Civ[sharak] -> ~Civ[dragon_lord]
H[kathy] <> Civ[immortals] -> ~Civ[immortals]
D/O[moloch] -> !H[1..n] + ~Civ[moloch_survivors]
H[kathy] -> ~D/O[moloch]
H[kathy] <> W/O[parallel_family] -> ~H[kathy].U
(H[kathy] = H[kathy_2]) = FALSE
TRANSMIT?(H[kathy].U,H[kathy_2].U) = FALSE
ACCESS?(H[kathy],H[kathy_2].U) = FALSE
H[josh] <> H[josh_2]
TRANSMIT?(H[josh].U,H[josh_2].U) = FALSE
Civ[dragon_lord]@t[0] -> ~Civ[dragon_lord]@t[1]
(!Civ[dragon_lord]) = FALSE
Civ[sharak] -> ~W[moloch] + ~Civ[sharak]
REVERSIBLE?(W[kathy]@t[1],W[kathy]@t[0]) = FALSE
H[kathy]/Basis[planet_earth,biological]
H[kathy_2]/Basis[planet_earth,biological]
Civ[kathy]/Basis[planet_earth,biological,technological]
Civ[dragon_lord]/Basis[planet,biological,technological]
Civ[immortals]/Basis[planet,biological,technological]
Civ[moloch_survivors]/Basis[planet,biological,technological]
Civ[sharak]/Basis[planet,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `W[i]`, `D/O`, `MISMATCH?`, `TRANSMIT?`, `C`, and `Civ` express transitions, rule through the Oracle, Aya's error, the doubles, and the machine threat. The undetermined subjecthood of the Oracle and Molochs does not require assigning `U` to them.
- **Axiom 1** — holds: Aya initially detects no mismatch in the false report, then detects one after a new trace. `FALSE` does not confirm truth; neither Sun's power nor the doubles' similarity opens another bearer's `U`.
- **Axiom 2** — holds: the boat moves bearers between distinct `W[i]` rather than rolling back `W@t`. Human deaths, destroyed settlements, and experienced decisions retain their consequences.
- **Axiom 3** — holds: Sun, Kathy, and Aya change their understanding through unfamiliar environments, interactions, and new traces. Doubles have their own `U`, while the Oracle transmits commands and images without copying understanding.
- **Axiom 4** — holds: distinct natural worlds interact through the boat and the bearers it moves. Actions in one `W[i]` change bearers, objects, and civilizations in another.

## Gods

The title Dragon Lord denotes Sun's and Aya's political role, not `G`. Villagers mistake Josh in a wetsuit for the water spirit `G[water_spirit]`, but this is an image in their understanding; Josh himself remains `H`. The Oracle and its warrior likewise do not prove the existence of a divine bearer.

## Superbeings

`C(H[sun])` is realized through `D/O[oracle]`: the ruler controls an entire country's infrastructure and summons a giant protective warrior. Disconnecting the interface removes his accustomed scale of action but destroys neither the bearer nor his `U`. The interworld boat does not itself create `C` while its consequences are limited to moving individual bearers.

## Civilizations

- `Civ[kathy]` is the modern Australian network of family, city, technology, and media. Sun's arrival in this environment demonstrates his power's dependence on another civilization's infrastructure rather than automatically changing the entire network.
- `Civ[dragon_lord]` has reproduced shared living conditions for four hundred years through the ruler, palace, settlements, and Oracle. The seizure of the interface and Sharak's invasion cause `~Civ[dragon_lord]` but not `!Civ[dragon_lord]`: participants, traces, and the ability to restore the network survive.
- `Civ[immortals]` survives for centuries without children through durable institutions, knowledge, and technology. Kathy's arrival exposes the impossibility of the population's former reproduction and causes `~Civ[immortals]`, but no lasting resolution of this crisis is shown.
- `Civ[moloch_survivors]` continues through surviving people, underground shelters, and preserved technological traces. The Molochs cause `!H` and `~Civ`, while disabling one machine does not restore the settlement already destroyed.
- `Civ[sharak]` connects warriors and their families through shared living conditions and traces. The invasion changes `Civ[dragon_lord]`, while the agreed resettlement to the Land of the Molochs causes `~Civ[sharak]` without necessarily destroying its participants. The identity of the resulting shared network with the local inhabitants is not established.

## Foundations of development (`Basis`)

**Natural language.**

- **`H[kathy]` and `H[kathy_2]`.** Both girls live in human environments in parallel versions of Earth and have biological bodies, so they receive `planet_earth` and `biological`. Matching foundations make neither the worlds nor the bearers identical.
- **`Civ[kathy]`.** Earth is the original environment, justifying `planet_earth`; humans justify `biological`, while cars, computers, digital cameras, and television justify `technological`.
- **`Civ[dragon_lord]`.** The country's home planet is not named, so `planet` is used. Humans and the agricultural environment justify `biological`, while the Oracle, palace infrastructure, and Mek's boat justify `technological`; antiquity and apparent magic do not create `field`.
- **`Civ[immortals]`.** Their planet is not named, so `planet` is used. Biological bodies, the epidemic, and immortality justify `biological`, while the cure, laboratories, robots, and institutions preserving knowledge justify `technological`. Immortality itself adds neither `cosmic` nor `field`.
- **`Civ[moloch_survivors]`.** Their undetermined planet is denoted `planet`; human bodies and population reproduction justify `biological`; mines, preserved machines, and the mirrored shield justify `technological`, despite the prohibition on using some technology.
- **`Civ[sharak]`.** The network formed on the same unnamed planet as the Land of the Dragon Lord, so it receives `planet`. People, their families, and rice cultivation justify `biological`, while weapons, the adopted jeep, and the power suit justify `technological`; resettlement does not replace the original foundation with that of the Land of the Molochs.

**Ontology terms.**

- `H[kathy]/Basis[planet_earth,biological]`
- `H[kathy_2]/Basis[planet_earth,biological]`
- `Civ[kathy]/Basis[planet_earth,biological,technological]`
- `Civ[dragon_lord]/Basis[planet,biological,technological]`
- `Civ[immortals]/Basis[planet,biological,technological]`
- `Civ[moloch_survivors]/Basis[planet,biological,technological]`
- `Civ[sharak]/Basis[planet,biological,technological]`

## Answers to key questions

**→ Key question 1:** parallel `W[i]` differ in events and living conditions, while the boat creates `<>` between them. Shared names and `Basis[planet_earth]` do not establish the identity of worlds; damage to the boat leads not to the original world, but to `W[kathy_2]`.

**→ Key question 2:** Aya accepts a false report without detecting a mismatch, but seeing Sun alive changes her `U` and turns the check of the earlier report to `TRUE`. Sun and Kathy likewise change through unfamiliar environments and interactions without access to other bearers' understandings.

**→ Key question 3:** sustainability breaks down when power depends on a single technological node and bearers become property or means of reproduction. Restoring the Oracle is accompanied by joint rule, while resettling the invaders demonstrates a solution through environmental change without exterminating their families.

**→ Key question 4:** Kathy and Kathy-2, Josh and Josh-2 are distinct bearers with local `U`. Their similarity is not a transfer or copying of understanding; disconnecting the Oracle changes Sun's capabilities but not his bearer's identity.

**→ Key question 5:** travel between parallel worlds is not equivalent to reversible time. The heroes return home after irreversible deaths, destruction, and changes in `U`; moving the boat to another world does not erase these consequences.

**→ Key question 6:** `Civ[dragon_lord]` survives the conquest because participants and traces remain; `Civ[immortals]` demonstrates reproduction of a network without new generations but exposes a limit to such sustainability. Resettlement changes `Civ[sharak]`'s conditions, while the identity of the new joint civilization remains undetermined.

**→ Key question 7:** all the human civilizations combine biological and technological foundations in different planetary environments. The Oracle and Molochs neither form an established machine `Civ` nor automatically receive `A.U`; safe development depends on who uses technology and with what consequences.

## Open questions

Aya's change of judgement after a new trace belongs to [Question 11 "Criteria for locally detecting a mismatch"](../../ontology/questions.md#question-11-criteria-for-locally-detecting-a-mismatch-mismatch-opened-in-v114) in the "Open questions" section: the world shows a transition from false confidence to a detected mismatch but provides no general criterion for sufficient data.
