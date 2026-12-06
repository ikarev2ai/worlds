# Pacific Rim — drift and protection of the common world

**Ontology version:** UWI v1.26

Ranger pilots link neural tracks for joint control of the machine, and Newton contacts the brain of the kaiju; drift changes understanding through interaction, but does not make `U` copyable or common.

## Works

**Current description:** Pacific Rim

## Main part

**Natural language.**

In Guillermo del Toro's film, a breach at the bottom of the Pacific Ocean connects Earth with the Anteverse—the Precursors' universe `M/Uni[anteverse]`. Giant kaiju arrive through it, destroying cities and changing living conditions. Humans create Jaegers, enormous machines controlled by two pilots through a neural drift. Sharing the load requires trust and coordination of memories but does not unite the pilots into one carrier `U`.

Roly Beckett loses his brother Yancey during a fight with Knifehead, remaining connected to him at the time of his death. Experience becomes an irreversible part of your understanding. Stecker Pentecost returns Raleigh to service and connects with Mako Mori. During the first drift, both are immersed in memories: Role survives the death of her brother, Mako — attack on Tokyo and rescue Pentecost. Correspondence is achieved by accepting traces of each other, not by accessing someone else's `U`.

Scientist Newton Geisler drifts with a preserved Kaiju brain and receives information about the targets of the invasion. Herman Gottlieb helps repeat the contact and learn that the fault recognizes the DNA of the kaiju. Knowledge is transmitted through neural events and images, but Creators also receive information about people. Interaction has a price for both parties.

Pentecost sacrifices himself in battle, Raleigh and Mako guide the Gypsy Tramp through the fault and destroy it with a reactor. Raleigh rescues Mako and returns in a rescue pod. Closing the fault terminates the intrusion channel, but does not restore the dead or make the memories reversible.

**UWI contour.**

```
M[pacific_rim]
M/Uni[anteverse]/E[precursor] -> +W/O[breach]
W/O[breach] -> M/E[kaiju]@W/P[earth]
M/E[kaiju] -> !H[1..n] + !V + ~W/P[earth]
H[raleigh] + H[yancy] <> W/O[gipsy_danger]
(H[raleigh] <> H[yancy])[drift] -> ~H[raleigh].U
M/E[kaiju] -> !H[yancy]
REVERSIBLE?(W/H[raleigh].U@t[1],W/H[raleigh].U@t[0]) = FALSE
H[raleigh] + H[mako] <> W/O[gipsy_danger]
(H[raleigh] <> H[mako])[drift] -> ~H[raleigh].U
(H[raleigh] <> H[mako])[drift] -> ~H[mako].U
ACCESS?(H[raleigh],H[mako].U) = FALSE
H[newton] <> M/E[kaiju][brain] -> ~H[newton].U
TRANSMIT?(M/E[kaiju].U,H[newton].U) = FALSE
H[stacker] -> !H[stacker] + !M/E[kaiju]
H[raleigh] + H[mako] -> !W/O[breach]
Civ[earth] <> Civ[precursor]
!W/O[portal] -> ~Civ[earth]
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[precursor]/Basis[planet,biological_precursor,technological_precursor]
```

## Ontology applicability check

- **Sufficiency** — `M/E`, `W/P`, `W/O`, `<>`, `~U`, `ACCESS?` and `TRANSMIT?` describe a fault drift and casualties. The internal model of neural data is not specified, which corresponds to the status of `U` as a black box.
- **Axiom 1** — is executed: pilots perceive memories as traces, but do not get direct access to `U`; Newton sees Kaiju images without copying their understanding.
- **Axiom 2** — is performed: the death of Yancey and Pentecost, the destruction of cities and the experienced drift are irreversible. Fault closure does not roll back `W@t`.
- **Axiom 3** — is performed: Roles, Mako and Newton change through interactions and tracks. The machine and the brain of the kaiju do not transmit the finished `U`.
- **Axiom 4** — satisfied: the description contains interaction between distinct cosmological or nested contours; this does not imply interaction between every pair of worlds.

## Gods

— none. Kaiju creators have developed biotechnology, but remain `M/E[precursor]`, not the limit `G`.

## Superbeings

- `C(M/Uni[anteverse]/E[precursor])` — The creators produce kaiju and guide them through the fault to change the Earth.
- `C(H[raleigh])` and `C(H[mako])` — through the ranger and drift pilots destroy the interworld channel; Their strength depends on the agreed circuit and `W/O`.

## Civilizations

- `Civ[earth]` creates a shared defense and Jaeger network, while `Civ[precursor]` reproduces its expansion through kaiju and the portal. The drift transmits traces of experience without access to integral `U`; closing the Breach stops the invasion but does not prove `!Civ[precursor]`.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is the original environment of humans and the planetary defense, so `planet_earth` is assigned. Humans and kaiju justify `biological`, while Jaegers, the drift, laboratories, and global defense justify `technological`.
- **`Civ[precursor]`.** The Precursors have an original planetary environment in the Anteverse without an established planet name, so `planet` is used. Their biology justifies `biological_precursor`, while kaiju reproduction and biotechnology justify `technological_precursor`; the Breach does not create `cosmic`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[precursor]/Basis[planet,biological_precursor,technological_precursor]`

## Answers to key questions

**→ Key question 1:** the fault connects `M` and `W` through carriers and biological traces; The destruction of the channel stops the concrete interaction of the worlds.

**→ Key question 2:** The drift requires trust without guaranteeing identical `U`; Raleigh and Mako learn to act together by accepting each other's traces. Memories in the drift change participants' understanding through experience, not by copying `U`.

**→ Key question 3:** Earth defense requires stopping the source of the invasion, rather than endlessly destroying individual kaijus. Pilot sacrifices do not become reversible resources.

**→ Key question 4:** Two pilots remain two carriers, while connecting to a kaiju brain does not create a new hybrid carrier.

**→ Key question 5:** The drift transmits traces of experience but does not roll back time; destroyed cities, pilot deaths, and closure of the Breach have irreversible consequences.

**→ Key question 6:** `Civ[earth]` creates a shared defense, while `Civ[precursor]` reproduces expansion through kaiju; closing the Breach stops the invasion but does not prove destruction of the Precursor civilization.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `Civ[precursor]/Basis[planet,biological_precursor,technological_precursor]`; jointly operating Jaegers develops bearers without a shared `U`.

## Open questions

— none. Drift and fault are described by interactions, footprints, and existing boundaries `U`; . A new separate question is not required.
