# Radar (Okko series) — mediators in the human body

**Ontology version:** UWI v1.26

Aliens connect to residents of Radiogorsk and use their bodies to transmit coordinates of the Earth. Children find the frequency of liberation, but the final Ark shows that the destruction of the local circuit does not complete the invasion.

## Works

**Current description:** Radar (Okko series)

## Main part

**Natural language.**

In the series by Konstantin Smirnov, based on the story of Alexander Worlder “Main Noon”, in 1988, an unknown object falls near Radiogorsk. Leha, Tolya and Sema go looking for him in the woods. After the disappearance of Leha and the beginning of the search, local residents come into contact with aliens, and people with unnatural behavior appear in the city. Children first assume sabotage, but gradually discover an alien contour.

Parasitic mediators connect to the nervous system of adults and control the body. The person is described as being in a state of sleep, and the alien uses his memory, speech and social connections. In one form, two `U`, carriers arise, but control of the body does not imply direct access of the intermediary to `H.U`. Children and people with some mental characteristics are resistant to primary zombification, although the invaders try to plant intermediaries and them.

The aliens capture the police, administration and missile defense radar, isolate the city under the guise of quarantine and prepare a signal with Earth coordinates. Their way is to search for worlds and summon the Ark for subsequent colonization. Capiton kills the possessed Evzyutin along with the mediator Angle 5, showing that the destruction of the common form can destroy both carriers. An Afghan and teenagers organize resistance, and Sema gets to the outside military.

Released engineer Igor creates an audible signal, displacing the intermediaries. Children transmit it through a radar radio node, freeing residents and forcing the military to cancel the bombing. The scout ship is destroyed, but Zheka remains obsessed outside the signal zone until the last battle. In the finale, the Ark appears above the Earth, and Igor reports that the mediator was satisfied with the task before leaving. The signal has therefore already reached its target. No further outcome is shown.

**UWI contour.**

```
M[radar]
E[mediator][1..n]@W/P[earth]
E[mediator] <> H[host] -> H[host][possessed]
H[host][1 → N] + E[mediator]
ACCESS?(E[mediator],H[host].U) = FALSE
TRANSMIT?(H[host].U,E[mediator].U) = FALSE
E[angle_5] <> H[evzyutin] -> H[evzyutin][possessed]
H[kapiton] -> !H[evzyutin] + !E[angle_5]
E[mediator][1..n] <> W/O[radar] -> +W/O[earth_coordinates]
H[igor] <> W/O[infrasound] -> ~H[igor].U
W/O[infrasound] -> E[mediator][1..n][expelled]
W/O[infrasound] -> H[1..n][released]
H[1..n] -> !W/O[scout_ship]
E[ark]@W/P[earth]@t[final]
(W/P[earth]@t[1]) = UNKNOWN
REVERSIBLE?(W/H[1..n].U@t[1],W/H[1..n].U@t[0]) = FALSE
E[mediator] <> W/O[radar] -> Civ[path] <> Civ[earth]
(Civ[earth]@t[1]) = UNKNOWN
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[path]/Basis[planet,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — topology `1 → N` `H`, `E`, `W/O`, `~U`, `ACCESS?` and `!` distinguish the body. Two carriers and behavior management. It is not known exactly how the sleep of the carrier relates to his previous `U` after release.
- **Axiom 1** — is performed: intermediaries use memory and body speech as interaction conditions, but do not gain proven access to `H.U`; Children deduce obsession by behavior, not internal observation.
- **Axiom 2** — is performed: expelling intermediaries does not roll back murder, trauma and fear. The arrival of the Ark does not cancel the destruction of the scout ship.
- **Axiom 3** — is accomplished: Children change through investigation, loss and cooperation. Obsessed individuals gain new experiences through body control, but `U` is not transmitted between hosts.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

The way — is the collective principle and ultimate goal of the aliens, but the series does not show it as a subject `G`. The Ark is a technical or biological contour of arrival, not a proven god.

## Superbeings

`C(E[mediator])` — Intermediaries connect to the human nervous system, use the infrastructure of the planet and call the Ark. The ability controls the body, but does not copy or measure the `U` of the carrier.

## Civilizations

- `Civ[earth]` and the distant `Civ[path]` are connected through intermediaries, the radar, and the coordinate signal. Seizure of urban institutions causes local `~Civ[earth]`, while destroying the scouts does not prevent the Ark's arrival or prove `!Civ[path]`.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Radiogorsk and the earthly network exist on Earth and therefore have `planet_earth`. Humans justify `biological`, while the radar, radio facility, infrasound installation, and military technology justify `technological`; the arrival of alien ships does not create `cosmic`.
- **`Civ[path]`.** The mediators have a planetary origin without a named home planet, so `planet` is used. Their biological forms justify `biological`, while scout ships, the radar, and the Ark justify `technological`; searching for worlds does not create `cosmic`, and a collective goal does not prove `field`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[path]/Basis[planet,biological,technological]`

## Answers to key questions

**→ Key question 1:** radar turns local contact into a signal for the interplanetary circuit. The technical trace connects the Earth with a distant civilization.

**→ Key question 2:** The children build resistance through trust and verifiable traces, while the aliens replace consent with bodily control. Contact without freedom for either party does not form sustainable coexistence. Photographs, rumors, the cassette, and direct contact change the heroes' understanding through traces; using bodily memory is not a transfer of `U`.

**→ Key question 3:** Killing the possessed destroys both the person and the intermediary, so infrasound is the best strategy: it breaks the coercion without mass `!H`.

**→ Key question 4:** A possessed human and an intermediary form `1 → N` within one form, not one hybrid carrier; liberation restores the human's autonomous contour.

**→ Key question 5:** The signals and the Ark's arrival create no rollback of time; seizure of institutions and the scouts' deaths retain irreversible consequences.

**→ Key question 6:** `Civ[earth]` and `Civ[path]` are connected through intermediaries and the radar; local seizure changes Earth's network, while destroying the scouts does not prove destruction of the distant civilization.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `Civ[path]/Basis[planet,biological,technological]`; the future of contact depends on examining signals and preserving bearer autonomy.

## Open questions

Body sharing, The state of a person in a dream and his identity after the expulsion of the mediator refer to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section. A new separate question is not required.
