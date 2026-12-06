# Noon Universe — contact without right of alteration

**Ontology version:** UWI v1.26

The terrestrial civilization of the future observes other worlds through progressives: technological superiority faces the impossibility of objectively determining the correct path of alien life.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Hard to Be a God | Arkady and Boris Strugatsky | [`hard-to-be-a-god.md`](works/hard-to-be-a-god.md) | UWI v1.26 | Arcanar and the limit of progression |
| Inhabited Island | Arkady and Boris Strugatsky | [`inhabited-island.md`](works/inhabited-island.md) | UWI v1.26 | Saraksh and alien immersion |
| The Time Wanderers | Arkady and Boris Strugatsky | [`the-time-wanderers.md`](works/the-time-wanderers.md) | UWI v1.26 | Ludens and Traces of Wanderers |
| Beetle in the Anthill | Arkady and Boris Strugatsky | [`beetle-in-the-anthill.md`](works/beetle-in-the-anthill.md) | UWI v1.26 | Abalkin and Uncertainty Management |

## Main part

**Natural language.**

Worlds Noon unites the Earth of the era of communism, planets with other societies and mysterious Wanderers. On Arkanar, Saraksha, and other planets, Earth progressors covertly observe societies in an effort to reduce violence and preserve opportunities for development. Their actions run through artifacts, individuals and cultural footprints, but each intervention changes the world irreversibly.

Wanderers have opportunities unavailable to Earthlings, and their motives remain closed. Ludens represent a different stage of human development, but their superiority does not create an external meter of meaning. Local religions and cults can ascribe divine status to aliens without changing their actual localization `H` or `E`.

**UWI contour.**

```
M[noon_universe]
H[progressor] ∈ W/P[earth] <> E ∈ W/P[x] -> +O[intervention,trace] -> ~E.U + ~W/P[x]
E[wanderers] <> W/P[x][traces]
ACCESS?(H,E[wanderers].U) = FALSE
H <> E[luden]
ACCESS?(H,E[luden].U) = FALSE
H[progressor] <> Civ[other] -> ~Civ[other]
C(E[wanderers]) -> ~Civ[1..n]
Civ[earth]/Basis[planet_earth,biological,technological]
(Civ[wanderers]/Basis[planet,biological,technological,field]) = UNKNOWN
```

## Ontology applicability check

- **Sufficiency** — `W/P[x]`, `H/E`, `O`, `C` and `G` describe the observation Hidden interference and cultural attribution of divinity The Wanderers' motives remain accessible only through traces.
- **Axiom 1** — is performed: the technological or biological level does not reveal `U` another civilization. The progressor cannot objectively measure the correctness of his conception of the good.
- **Axiom 2** — is performed: interference with living history is irreversible, even if its technical means are repeatable.
- **Axiom 3** — is executed: culture and understanding change through people, objects, learning and institutions, not through direct transmission `U`.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

Aliens and Wanderers can receive the status of `G` in local cults and mythologies. This is the limit of the description of carriers `U`, and not the proof of the divinity of progressors, ludens or Wanderers; The event loop stores them as `H` or `E`.

## Superbeings

- `C(E[wanderers])` — Wanderers influence many worlds and civilizations through incompletely known mechanisms.
- `C(H[progressor])` — An individual progressor through technology and cultural traces can change the trajectory of an entire society. `C` depends on the contour of the intervention, not just on personal abilities.

## Civilizations

- `Civ[earth]` interacts with many planetary societies through progressors and the Wanderers. Covert interventions cause `~Civ`, but technological superiority provides no objective knowledge of the right path for another civilization.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is the Earthlings' original planet, so `planet_earth` is assigned. Humans justify `biological`, while ships, communications, and progressor institutions justify `technological`; working on other planets does not create `cosmic`.
- **Possible `Civ[wanderers]`.** The Wanderers' traces reveal neither their original planet, bodily nature, technology, nor a possible immaterial connection. Therefore `planet`, `biological`, `technological`, and `field` remain `UNKNOWN`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `(Civ[wanderers]/Basis[planet,biological,technological,field]) = UNKNOWN`

## Answers to key questions

**→ Key question 1:** Worlds interact through observers, artifacts and cultural institutions. Even a hidden trail can change the direction of civilization.

**→ Key question 2:** `H <> E` provides no external criterion of maturity or goodness; contact requires recognizing the inaccessibility of another's `U`, especially under technological inequality. Progressor intervention and contact with the Ludens change understanding through people, institutions, and traces.

**→ Key question 3:** Long-term intervention should preserve the possibility of independent development. The prevention of violence does not justify subjecting the world to others' understanding.

**→ Key question 4:** Progressors and local carriers retain their own `U`; similarity of form or education proves no identity, and covert intervention provides no access to another's understanding.

**→ Key question 5:** Forecasting and intervention do not roll back planetary histories; decisions and destruction retain irreversible consequences.

**→ Key question 6:** `Civ[earth]` and planetary societies change through progressors and Wanderers, but technical superiority does not define an objectively correct continuity for another civilization.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `(Civ[wanderers]/Basis[planet,biological,technological,field]) = UNKNOWN`; progressor practice requires abandoning an imposed single path.

## Open questions

— none
