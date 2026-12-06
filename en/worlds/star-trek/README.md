# Star Trek (2009–2016 trilogy) — alternative history and restored media

**Ontology version:** UWI v1.26

Nero creates a branch of history with the destruction of Vulcan, and the crew of the Enterprise goes through the death and restoration of Kirk, the transformation of Edison into Krall and the choice between revenge and the preservation of carriers.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Star Trek | J. Abram | [`star-trek.md`](works/star-trek.md) | UWI v1.26 | Nero, red matter and the destruction of Vulcan |
| Star Trek Into Darkness | J. Abram | [`into-darkness.md`](works/into-darkness.md) | UWI v1.26 | Khan, The militarization of the Federation and the restoration of Kirk |
| Star Trek Beyond | Justin Lin | [`beyond.md`](works/beyond.md) | UWI v1.26 | Roy Kralla, Edison transformation and Yorktown defense |

## Main part

**Natural language.**

In the 2009 film, Romulan Nero, after the death of Romulus, goes from the future of the original story to the past on the ship Narada. His attack changes the biography of James Kirk and creates a branch `M[kelvin]`. Nero uses red matter to destroy Vulcan and almost its entire population. Spock from the original future also falls into this branch and helps the young crew stop Nero. The two Spocks have different biographies and receive no external proof of identity or content. `U`.

In Revenge, Admiral Marcus awakens Han Nunyen Singh to use his knowledge to militarize the Federation. Khan manipulates Marcus and the crew of the Enterprise, hides his sleeping companions in torpedoes and kills Admiral Pike. Kirk first executes a remote strike order, but then refuses to be executed without trial and learns about the warship Wengens. Marcus is ready to destroy his own crew to cover up the operation.

Kirk receives a lethal dose of radiation while restoring the engine and saving the ship. Spock and McCoy use Khan's blood to recover him from a tribble check. Khan is defeated and placed in stasis again. The return of Kirk's body does not cancel the death of the crew and is not a transfer. `U` Hana; Kirk's identity before and after the procedure remains an assumption of continuous history.

In Infinity, Kralla's swarm destroys the Enterprise and captures the crew on Altamis. Jayla helps the survivors find the old ship Franklin. Krall turns out to be Captain Balthazar Edison, who prolongs life and changes the body through alien technology. He considers the Federation a traitor and intends to release Abronat at Yorktown Station. Kirk and the crew use "Franklin" and interference to destroy the swarm, and Kirk stops Krall and rescues the station residents.

The three films distinguish between a branching story, recovery from death, and body change. None of these events is a complete rollback of baseline time: Vulcan, Pike, dead crews, and previous carrier experiences are not restored by victory.

**UWI contour.**

```
M[star_trek]
E[nero]@M[prime]@t[future] -> E[nero]@M[kelvin]@t[past]
E[spock_prime]@M[prime]@t[future] -> E[spock_prime]@M[kelvin]@t[past]
E[nero] <> W/O[narada,red_matter] -> !W/P[vulcan] + !E[1..n]
E[spock_prime] <> H[kirk] + E[spock] -> ~H[kirk].U + ~E[spock].U
ACCESS?(E[spock_prime],E[spock].U) = FALSE
H[marcus] -> H[khan][awakened]
H[khan] -> !H[pike]
H[marcus] -> MAY?(!H[enterprise_crew])
H[kirk] -> !H[kirk][radiation]
W/O[khan_blood] -> +H[kirk][restored]
(H[kirk][original] = H[kirk][restored]) = UNKNOWN
TRANSMIT?(H[khan].U,H[kirk][restored].U) = FALSE
H[edison] -> E[krall]
(H[edison] = E[krall]) = UNKNOWN
E[krall] -> !W/O[enterprise] + !H[1..n]
E[krall] <> W/O[abronath] -> MAY?(!H[1..n] + !V)
H[kirk] -> !E[krall]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
!W/P[vulcan] -> ~Civ[vulcan]
Civ[federation]@t[1][kelvin] <> Civ[romulan]
Civ[federation]/Basis[planet,biological,technological]
Civ[klingon]/Basis[planet_qos,biological_klingon,technological]
Civ[romulan]/Basis[planet_romulus,biological_romulan,technological]
Civ[vulcan]/Basis[planet_vulcan,biological_vulcan,technological]
```

## Ontology applicability check

- **Sufficiency** — `M`, `W/P`, `H`, `E`, `W/O`, `+`, `!`, `TRANSMIT?` and `UNKNOWN` express branching, death and body change. There is no external criterion for the identity of the restored Kirk and the transformed Edison.
- **Axiom 1** — carried out: Spock from the original story doesn't watch `U` young Spock; Khan's blood, telepathy, and life-extension technologies do not make the understanding of carriers seemingly comparable.
- **Axiom 2** — is executed: the Kelvin branch does not roll back the original story. Kirk's recovery does not undo the deaths of Vulcan and Pike, and a victory over the Krall does not restore the Enterprise and the dead.
- **Axiom 3** — executed: Kirk and Spock change through loss and collaboration Edison changes through isolation and alien technology, and Khan's blood acts on the body without passing it on. `U`.
- **Axiom 4** — satisfied: Nero's and Spock's transitions connect `M[prime]` and `M[kelvin]`; this does not imply interaction between every pair of worlds.

## Gods

— none. Red matter, Abronatus and the ancient technologies of Altamis have a large scale, but their creators and users remain carriers within the world, not `G`.

## Superbeings

- `C(E[nero])` — Through Narada and red matter, Nero destroys the planet and creates a new branch of history.
- `C(H[khan])` — Khan's improved body and knowledge change the military balance, and his blood restores the deceased body without transmitting `U`.
- `C(E[krall])` — The swarm and Abronat allow the Krall to destroy ships and threaten the population of the entire station.

## Civilizations

- `Civ[federation]`, `Civ[klingon]`, and `Civ[romulan]` are connected by diplomacy, war, and technology. The alternative timeline produces `~Civ[federation]`, while Vulcan's destruction eliminates its planetary center without asserting complete `!Civ[vulcan]` for every survivor and their traces.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[federation]`.** The Federation unites peoples from different original planets, so `planet` is used. Biological peoples justify `biological`, while ships, stations, and medicine justify `technological`; integrating worlds does not create `cosmic`.
- **`Civ[klingon]`.** The Klingons originate from Qo'noS and have `planet_qos`. Their biology justifies `biological_klingon`, while the fleet and military technology justify `technological`; rites of honor and ideas of Sto-vo-kor do not create `field`.
- **`Civ[romulan]`.** The Romulan network formed on Romulus and has `planet_romulus`. Romulans justify `biological_romulan`, while ships and technical infrastructure justify `technological`.
- **`Civ[vulcan]`.** Vulcan is the Vulcans' original planet, so `planet_vulcan` is assigned. Their biology justifies `biological_vulcan`, while ships and technology justify `technological`; meditation, telepathy, and katra do not prove a necessary `field` for the entire network.

**Ontology terms.**

- `Civ[federation]/Basis[planet,biological,technological]`
- `Civ[klingon]/Basis[planet_qos,biological_klingon,technological]`
- `Civ[romulan]/Basis[planet_romulus,biological_romulan,technological]`
- `Civ[vulcan]/Basis[planet_vulcan,biological_vulcan,technological]`

## Answers to key questions

**→ Key question 1:** The transfer of media and artifacts from the future links the two stories. The war of one branch changes the development of the planets and the Federation of the other.

**→ Key question 2:** The Enterprise crew maintains trust across different biographies and species; cooperation with Jaylah arises through mutual protection, not access to `U`. The destruction of Vulcan, Pike, and the Enterprise changes the heroes' understanding through experience and traces; restoring a body does not undo these changes.

**→ Key question 3:** Nero, Marcus and Krall justify destruction by revenge or security. Kirk gradually chooses to protect the crew and alien carriers instead of implementing the logic of mutual extermination.

**→ Key question 4:** The two Spocks are different carriers from different branches; the restored Kirk and transformed Edison require distinguishing continuity of history from unverifiable identity of `U`.

**→ Key question 5:** The appearance of `M[kelvin]` is not a rollback of `M[prime]`, and Kirk's return after death does not prove reversibility of `W@t`.

**→ Key question 6:** `Civ[federation]`, `Civ[klingon]`, `Civ[romulan]`, and the Vulcans maintain distinct networks; the alternative timeline changes their trajectories, while Vulcan's destruction does not prove the disappearance of every survivor and trace.

**→ Key question 7:** `Civ[federation]/Basis[planet,biological,technological]`; `Civ[klingon]/Basis[planet_qos,biological_klingon,technological]`; `Civ[romulan]/Basis[planet_romulus,biological_romulan,technological]`; `Civ[vulcan]/Basis[planet_vulcan,biological_vulcan,technological]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

The transition of Nero and Spock, the branching of history and the status of the original reality refer to [Question 3 "Hinges of base time"](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the 'Open questions' section. Kirk's Restoration and Edison's Transformation — to [Question 13, "Change of Understanding as Body Changes"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section. A new separate question is not required.
