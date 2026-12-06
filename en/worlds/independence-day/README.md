# Independence Day — Planetary defense and traces of alien technology

**Ontology version:** UWI v1.26

People respond to the destruction of cities by combined interaction and the use of someone else's signal. Victory saves part of `W/V`, but does not restore the dead and does not prove access to `E.U`.

## Works

**Current description:** Independence Day

## Main part

**Natural language.**

In Roland Emmerich's film, an alien flotilla approaches Earth, and large ships take positions over cities. David Levinson detects a hidden countdown in a satellite signal and warns of an attack. Attempts at contact do not stop the aliens: they destroy cities and use people as an obstacle to the development of the planet's resources. President Thomas Whitmore is evacuated and pilot Steven Hiller delivers the captured alien to Area 51.

Studies show that aliens have already visited Earth and possess protective fields that make conventional weapons ineffective. Direct contact with the prisoner takes place through telepathic influence. The president perceives images of the destruction of other worlds. These are traces and changes in his understanding through `<>`, not direct observation or copying `E.U`.

David proposes to introduce a computer virus into the alien network through a captured fighter. Hiller delivers him to the mother ship, and Whitmore is personally involved in an air battle and unites the surviving pilots. Russell Case, whose plane has run out of missiles, directs the car into the ship's weapons and destroys it at the cost of his life. Disabling the shields allows the agreed plan to be transferred to other countries and destroy the remaining ships.

Liberating the Earth does not negate mass death and destruction. It arises from the joint actions of carriers and altered technical traces, not from a sudden understanding of the parties.

**UWI contour.**

```
M[independence_day]
E[harvester][1..n]@W/P[earth]
E[harvester] -> !H[1..n] + !V + ~W/P[earth]
H[david] <> W/O[satellite_signal] -> ~H[david].U
H[hiller] <> E[harvester] -> W/O[captured_ship]
H[whitmore] <> E[harvester] -> ~H[whitmore].U
ACCESS?(H[whitmore],E[harvester].U) = FALSE
TRANSMIT?(E[harvester].U,H[whitmore].U) = FALSE
H[david] -> +D/O[computer_virus]
H[david] + H[hiller] <> W/O[alien_network] -> ~W/O[shields]
H[russell] -> !W/O[city_destroyer] + !H[russell]
H[1..n] -> !W/O[mothership] + !E[harvester][1..n]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
Civ[earth] <> Civ[harvester]
!E[queen] -> !W/O[harvester_fleet]
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[harvester]/Basis[planet,biological_harvester,technological_harvester]
```

## Ontology applicability check

- **Sufficiency** — `H`, `E`, `W/O`, `D/O`, `<>`, `!` and `REVERSIBLE?` express intrusion protection and technical trace. The exact nature of telepathy requires no additional concept.
- **Axiom 1** — is executed: the president receives images through interaction, but does not get access to someone else's `U`; Alien motives are tested by actions and tracks.
- **Axiom 2** — is performed: the destruction of the fleet does not roll back the death of cities, people and the biosphere. Russell's self-sacrifice is irreversible.
- **Axiom 3** — is executed: the understanding of David, Whitmore and the coalition changes through signals, meetings and joint actions, without transmitting the finished `U`.
- **Axiom 4** — satisfied: natural and digital contours interact through subjects, objects, and traces; this does not imply interaction between every pair of worlds.

## Gods

— none. Naval scale and alien telepathy don't make them `G`; They remain `E` with a technically reinforced circuit.

## Superbeings

`C(E[harvester])` — Through the fleet, shields and telepathic influence, aliens destroy civilizations and change the planets. Their capabilities do not include proven access to `H.U`.

## Civilizations

- The national societies of `Civ[earth]` coordinate against `Civ[harvester]`, whose fleet is connected to the queen through a telepathic contour. The destruction of cities causes `~Civ[earth]`, while the queen's death stops the expedition without proving that the entire alien civilization has disappeared.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is the original environment of humans and the biosphere, so `planet_earth` is assigned. The biosphere justifies `biological`, while satellites, aviation, Area 51, and the computer virus justify `technological`; flying to the mothership does not create `cosmic`.
- **`Civ[harvester]`.** The aliens have a planetary origin without a named home planet, so `planet` is used. Their bodies justify `biological_harvester`, while the fleet and technical systems justify `technological_harvester`; successive extermination of worlds does not create `cosmic`, and the telepathic contour does not prove a necessary `field`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[harvester]/Basis[planet,biological_harvester,technological_harvester]`

## Answers to key questions

**→ Key question 1:** Worldwide impact occurs through ships, signals and technical networks. People use the same circuits to reverse.

**→ Key question 2:** Contact does not lead to agreement when one side chooses extermination. Protecting humanity requires judging actions rather than assuming shared understanding. David's warning and Whitmore's speech change carriers' actions through traces and interaction; a telepathic image does not transmit `U`.

**→ Key question 3:** Coexistence is not possible within the alien strategy shown. The planetary coalition stops `!V` and `!H`, but Russell's sacrifice and war losses remain the price.

**→ Key question 4:** The aliens' telepathic contour does not prove shared `U`; the queen, individual forms, and humans remain distinct carriers, while destroying a form is not equivalent to the disappearance of the entire civilization.

**→ Key question 5:** The invasion and the queen's death do not roll back the destruction of cities; the world introduces no separate model of loops or foreknowledge.

**→ Key question 6:** `Civ[earth]` coordinates survival through shared traces and institutions, while `Civ[harvester]` does so through the fleet and queen; the expedition's destruction does not prove the disappearance of the entire alien civilization.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `Civ[harvester]/Basis[planet,biological_harvester,technological_harvester]`; a sustainable future requires ending resource-driven destruction.

## Open questions

— none. Contact, mass destruction and technical virus are described in the existing alphabet without a new separate question.
