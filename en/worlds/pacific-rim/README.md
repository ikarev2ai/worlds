# Pacific Rim — drift and protection of the common world

**Ontology version:** UWI v1.19

Ranger pilots link neural tracks for joint control of the machine, and Newton contacts the brain of the kaiju; drift changes understanding through interaction, but does not make `U` copyable or common.

## Works

**Current description:** Pacific Rim

## Main part

**Natural language.**

In Guillermo del Toro's film, a fault at the bottom of the Pacific Ocean connects Earth to the Creators' world. Giant kaijus arrive through it, destroying cities and changing living conditions. Humans create gamekeepers — huge machines controlled by two pilots through neural drift. Joint loading requires trust and coordination of memories, but does not unite pilots into one carrier `U`.

Roly Beckett loses his brother Yancey during a fight with Knifehead, remaining connected to him at the time of his death. Experience becomes an irreversible part of your understanding. Stecker Pentecost returns Raleigh to service and connects with Mako Mori. During the first drift, both are immersed in memories: Role survives the death of her brother, Mako — attack on Tokyo and rescue Pentecost. Correspondence is achieved by accepting traces of each other, not by accessing someone else's `U`.

Scientist Newton Geisler drifts with a preserved Kaiju brain and receives information about the targets of the invasion. Herman Gottlieb helps repeat the contact and learn that the fault recognizes the DNA of the kaiju. Knowledge is transmitted through neural events and images, but Creators also receive information about people. Interaction has a price for both parties.

Pentecost sacrifices himself in battle, Raleigh and Mako guide the Gypsy Tramp through the fault and destroy it with a reactor. Raleigh rescues Mako and returns in a rescue pod. Closing the fault terminates the intrusion channel, but does not restore the dead or make the memories reversible.

**UWI contour.**

```
M/E[precursor] -> +W/O[breach]
W/O[breach] -> M/E[kaiju]@W/P[earth]
M/E[kaiju] -> !H[1..n] + !V + ~W/P[earth]
H[raleigh] + H[yancy] <> W/O[gipsy_danger]
(H[raleigh] <> H[yancy])[drift] -> ~H[raleigh].U
M/E[kaiju] -> !H[yancy]
REVERSIBLE?(~H[raleigh].U@t[1],H[raleigh].U@t[0]) = FALSE
H[raleigh] + H[mako] <> W/O[gipsy_danger]
(H[raleigh] <> H[mako])[drift] -> ~H[raleigh].U
(H[raleigh] <> H[mako])[drift] -> ~H[mako].U
ACCESS?(H[raleigh],H[mako].U) = FALSE
H[newton] <> M/E[kaiju][brain] -> ~H[newton].U
TRANSMIT?(M/E[kaiju].U,H[newton].U) = FALSE
H[stacker] -> !H[stacker] + !M/E[kaiju]
H[raleigh] + H[mako] -> !W/O[breach]
```

## Ontology applicability check

- **Sufficiency** — `M/E`, `W/P`, `W/O`, `<>`, `~U`, `ACCESS?` and `TRANSMIT?` describe a fault drift and casualties. The internal model of neural data is not specified, which corresponds to the status of `U` as a black box.
- **Axiom 1** — is executed: pilots perceive memories as traces, but do not get direct access to `U`; Newton sees Kaiju images without copying their understanding.
- **Axiom 2** — is performed: the death of Yancey and Pentecost, the destruction of cities and the experienced drift are irreversible. Fault closure does not roll back `W@t`.
- **Axiom 3** — is performed: Roles, Mako and Newton change through interactions and tracks. The machine and the brain of the kaiju do not transmit the finished `U`.

## Gods

— none. Kaiju creators have developed biotechnology, but remain `M/E[precursor]`, not the limit `G`.

## Superbeings

- `C(M/E[precursor])` — The creators produce kaiju and guide them through the fault to change the Earth.
- `C(H[raleigh])` and `C(H[mako])` — through the ranger and drift pilots destroy the interworld channel; Their strength depends on the agreed circuit and `W/O`.

## Answers to key questions

**→ Key question 1:** the fault connects `M` and `W` through carriers and biological traces; The destruction of the channel stops the concrete interaction of the worlds.

**→ Key question 2:** drift requires trust without matching guarantee `U` Raleigh and Mako learn to act together by taking someone else's footprints.

**→ Key question 3:** Earth defense requires stopping the source of the invasion, rather than endlessly destroying individual kaijus. Pilot sacrifices do not become reversible resources.

**→ Key question 4:** memories in drift change participants' understanding through experience rather than copying `U`.

**→ Key question 5:** two pilots remain two carriers, and communication with the Kaiju brain does not create a new mixed carrier.

## Open questions

— none. Drift and fault are described by interactions, footprints, and existing boundaries `U`; . A new separate question is not required.
