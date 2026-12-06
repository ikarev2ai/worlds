# Valerian and the City of a Thousand Planets — Coexistence after the hidden destruction of the world

**Ontology version:** UWI v1.26

Alpha unites thousands of civilizations through common tracks and infrastructure, but its leadership hides the destruction of the planet Mule. Survivors recover the possibility of their own world without copying lost understandings.

## Works

**Current description:** Valerian and the City of a Thousand Planets

## Main part

**Natural language.**

alpha — A space station where many species share knowledge, culture and technology. Its districts and common services create a stable loop `H <> E`, but the diversity of speakers does not reveal their understanding of each other: cooperation is supported by language, rules, objects and joint actions.

The planet Mule dies during a battle commanded by human officer Philitt. He uses planetary weapons and hides the consequences. Few surviving pearls retain records, biological samples, and skills as they attempt to restore the environment of their civilization. Their memories and records are traces of the dead, not a continuation of them. `U`.

Valerian and Laureline discover survivors and a mismatch in the official story. A converter capable of reproducing matter, an energy gem, and the remaining technologies become the material conditions of recovery. Philitt seeks to destroy witnesses in order to preserve Alpha's managed order. Valerian and Laureline choose to protect the pearls and uncover the trail of the crime.

**UWI contour.**

```
M[valerian]
H + E[1..n] <> W/O[alpha] -> +L + +O + ~H.U + ~E.U
C(H[filitt]) <> W/O[weapon] -> !W/P[mul] + !V
E[pearl_survivor] <> W/O[records,technology] -> +W/P[mul]/V
H[valerian] + H[laureline] <> E[pearl] -> ~H.U + ~E.U
(!E[pearl]) = FALSE
Civ[alpha] = {Civ[1..n],O[1..m],τ[1..k]}
!W/P[mul] -> !Civ[mul]
E[pearl_survivor] <> O[records,technology] -> MAY?(+Civ[mul][new])
Civ[alpha]/Basis[planet,biological_alpha,technological_alpha]
Civ[mul]/Basis[planet_mul,biological_mul,technological_mul]
```

## Ontology applicability check

- **Sufficiency** — `H/E`, `W/O`, `C`, `V` and traces describe Alpha. The death of the mules and the restoration of the pearls; No additional concepts are required.
- **Axiom 1** — performed: official history and survivor experiences cannot be verified by direct measurement `U` Nonconformity is disclosed through evidence, reports, and actions.
- **Axiom 2** — is accomplished: the destruction of the Mule and its Life is irreversible. Restoring the environment and preserving records does not return dead media or roll back `W@t`.
- **Axiom 3** — is performed: knowledge and memories are transmitted through records, objects, learning and interaction. Copying a substance by a converter is not copying an understanding.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

— none. The ability to create or destroy the environment of an entire planet does not make Philitta or the pearls. `G`.

## Superbeings

`C(H[filitt])` — Through command and weapons destroys the planetary environment and its life. The scale of `C` depends on the infrastructure and does not give it an objective criterion for the welfare of Alpha or other worlds.

## Civilizations

- `Civ[alpha]` is simultaneously a city-station and a network containing many nested civilizations. `!W/P[mul]` is accompanied by the destruction of `Civ[mul]`, but the surviving Pearls preserve traces and create the conditions for a new `Civ`, not a copy of the lost understandings.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[alpha]`.** Alpha unites species from different original planets, so `planet` is used. Biological species justify `biological_alpha`, while robots, ships, and institutions justify `technological_alpha`; the station's artificial environment does not create `cosmic`.
- **`Civ[mul]`.** Mül is the Pearls' original planet, so `planet_mul` is assigned. Their biology justifies `biological_mul`, while records, energy pearls, and converters justify `technological_mul`; restoring the ecosystem and memory rites create no additional foundations.

**Ontology terms.**

- `Civ[alpha]/Basis[planet,biological_alpha,technological_alpha]`
- `Civ[mul]/Basis[planet_mul,biological_mul,technological_mul]`

## Answers to key questions

**→ Key question 1:** The common station connects worlds through media, objects and the exchange of tracks, and hidden weapons can break these ties irreversibly.

**→ Key question 2:** the coexistence of species requires not only shared infrastructure but also access to evidence that makes it possible to communicate a mismatch with the official account. Records of the destroyed civilization and contact with the Pearls change the heroes' understanding through traces.

**→ Key question 3:** An order based on the hidden `!V`, is not a stable interaction. Recognising survivors and protecting their ability to rebuild their own environment is more important than preserving the reputation of the control circuit.

**→ Key question 4:** the surviving Pearls have their own `U`, and restoring bodies and memories does not prove the return of the dead; alternative forms of bearers remain distinguishable only through interaction.

**→ Key question 5:** the destruction of Mül is irreversible; restoring conditions and preserving memory do not roll back the deaths of the planet and its bearers.

**→ Key question 6:** `Civ[alpha]` contains nested societies, while the survivors of `!Civ[mul]` create a new network from preserved traces; this is continuity without copying lost understandings.

**→ Key question 7:** `Civ[alpha]/Basis[planet,biological_alpha,technological_alpha]`; `Civ[mul]/Basis[planet_mul,biological_mul,technological_mul]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

— none
