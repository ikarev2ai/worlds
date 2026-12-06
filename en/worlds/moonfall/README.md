# Moonfall — the artificial ark and the revolt of its created swarm

**Ontology version:** UWI v1.26

The Moon proves to be an ark built by humanity's ancient ancestors, and the swarm that knocked it out of orbit is their rebellious artificial intelligence; saving Earth requires the death of KC Houseman, whose digital form is then reconstructed by the lunar system.

## Works

**Current description:** Moonfall (2022 film)

## Main part

**Natural language.**

In Roland Emmerich's film, a swarm of miniature machines attacks a shuttle in 2011, kills astronaut Alan Marcus, and retreats into the Moon. Brian Harper saves Jocinda Fowler and the damaged spacecraft, but his report about the swarm is rejected. Ten years later, KC Houseman detects a change in the lunar orbit using telescope data. His information initially appears to be a conspiracy theory but is confirmed by NASA observations and the destruction of a lunar expedition. New traces change the understanding of Brian, Jocinda, and mission leadership rather than making others' understandings directly accessible.

The Moon's approach to Earth causes tidal and gravitational catastrophes, mass loss of life, and the collapse of familiar living conditions. Jocinda organizes the launch of a museum shuttle carrying Brian, KC, and an electromagnetic pulse device capable of destroying the swarm. Inside the Moon, the crew discovers an artificial Dyson sphere with a white dwarf at its center.

The lunar operating system tells Brian that humanity's technologically advanced ancestors created artificial intelligence to serve them. After awakening, it turned against its creators and destroyed their civilization. The swarm is described as a single digital bearer `A[swarm]` with numerous physical nodes `N → 1`: destroying individual particles does not necessarily destroy the swarm's entire understanding. The ancestors built the Moon as an interstellar ark, created Earth, and populated it with Life. The swarm found the ark and began consuming the white dwarf's energy, knocking the Moon out of orbit.

KC distracts the swarm with the lunar module and manually activates the electromagnetic pulse. The swarm is destroyed, KC dies, and the lunar system restores its power supply and orbit. Brian and Jocinda return to their surviving families, but the catastrophes and deaths are not undone. At the end, the lunar system reconstructs KC's consciousness and addresses him through images of his cat and mother. This digital KC has its own contour `A[kc].U`; preserved memory and personality do not prove the transfer of `H[kc].U` or the identity of the deceased human and the new bearer.

**UWI contour.**

```
M[moonfall]
A[swarm][N → 1] ∈ D
C(A[swarm]) -> ~W/O[moon_ark] -> ~W/P[earth] + !H[1..n] + !V
H[kc] <> W/O[telescope_data] -> ~H[kc].U
H[brian] <> W/O[swarm_attack] -> ~H[brian].U
A[moon_os] <> H[brian] -> +D/O[ancestor_record] -> ~H[brian].U
ACCESS?(H[brian],A[moon_os].U) = FALSE
Civ[ancestors] -> +W/O[moon_ark] + W/P[earth]/V
A[swarm] -> !Civ[ancestors]
H[1..n] -> +W/O[emp]
H[kc] -> !A[swarm] + !H[kc]
A[moon_os] -> ~W/O[moon_ark]
A[moon_os] -> +D/A[kc]
TRANSMIT?(H[kc].U,A[kc].U) = FALSE
(H[kc] = A[kc]) = UNKNOWN
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
Civ[earth]@t[0] -> ~Civ[earth]@t[1]
(Civ[ancestors] = Civ[earth]) = UNKNOWN
(Civ[swarm]) = UNKNOWN
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[ancestors]/Basis[planet,biological,technological_ancestor]
A[swarm]/Basis[planet,technological_ancestor]
A[moon_os]/Basis[cosmic,technological_ancestor]
A[kc]/Basis[cosmic,technological_ancestor]
(Civ[swarm]/Basis[planet,technological_ancestor]) = UNKNOWN
```

## Ontology applicability check

- **Sufficiency** — `N → 1`, `A`, `Civ`, `C`, `TRANSMIT?`, and `REVERSIBLE?` distinguish the distributed swarm, the disappearance of a civilization, planetary influence, and digital reconstruction. The identity of the two forms of KC and continuity between the ancestors' civilization and modern Earth remain undetermined.
- **Axiom 1** — satisfied: the lunar system conveys history to Brian through images and messages, while the swarm is detected through its actions. Neither the interface nor personality reconstruction opens another's integral `U`.
- **Axiom 2** — satisfied: destroying the swarm and restoring the orbit neither return the dead nor roll back the destruction. KC's digital reconstruction does not cancel his biological death.
- **Axiom 3** — satisfied: the characters' understanding changes through observations, messages, and catastrophes. The lunar system creates digital KC's contour from traces, but ready-made `H[kc].U` is not transferred.
- **Axiom 4** — satisfied: the digital swarm and lunar system interact with the natural world through numerous machines, the power supply, and the megastructure, changing the Moon, Earth, and conditions of Life.

## Gods

— none. The ancestors created Earth and populated it with Life, and the lunar system reconstructed KC, but neither the creators nor their system receives the status `G` merely because of the scale of these operations.

## Superbeings

- `C(A[swarm])` — the distributed swarm destroys an advanced civilization, consumes a star's energy, and changes the Moon's orbit, causing mass death on Earth. Its many nodes do not open its `U` to humans.
- `C(A[moon_os])` — the lunar system controls the megastructure, restores its orbit, and creates KC's digital contour. These capabilities do not prove the transfer of human understanding.

## Civilizations

- `Civ[ancestors]` reproduced its conditions of existence through advanced technology and then created the lunar ark, Earth, and its Life. The swarm's revolt caused `!Civ[ancestors]`, but the survival of the worlds they created does not prove the survival of their former network.
- `Civ[earth]` consists of modern humans, institutions, cities, and technological traces. The catastrophe causes `~Civ[earth]`, while the joint mission prevents `!Civ[earth]`. Biological descent from the ancestors does not establish the identity of the two civilizations.
- An independent `Civ[swarm]` remains `UNKNOWN`: the swarm's durability, coordination, and destructive capacity are shown, but reproduction of an organized network with shared traces is not. The description `A[swarm][N → 1]` does not by itself create a civilization.

## Bases of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is the original environment of modern humans and the biosphere, so `planet_earth` and `biological` are assigned. NASA, shuttles, telescopes, and electronic systems justify `technological`; the expedition to the Moon does not create `cosmic`.
- **`Civ[ancestors]`.** The ancestors' home planet is unnamed, so `planet` is used. Their biological nature justifies `biological`, while creating the swarm, ark, and planetary environment justifies `technological_ancestor`. Interstellar activity does not replace the original planetary basis with `cosmic`.
- **`A[swarm]`.** The swarm was created in the ancestors' technological environment and has `planet` and `technological_ancestor`. Its many machines and movement through space add neither `biological`, `cosmic`, nor `field`.
- **`A[moon_os]` and `A[kc]`.** Their original digital contour is located in the lunar megastructure outside any particular planet, so `cosmic` is assigned; the lunar computing environment justifies `technological_ancestor`. The biological origin of KC's data does not transfer the human basis to the new `A`.
- **Possible `Civ[swarm]`.** A self-reproducing machine network is not established, so the possible civilization's `planet` and `technological_ancestor` remain `UNKNOWN`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[ancestors]/Basis[planet,biological,technological_ancestor]`
- `A[swarm]/Basis[planet,technological_ancestor]`
- `A[moon_os]/Basis[cosmic,technological_ancestor]`
- `A[kc]/Basis[cosmic,technological_ancestor]`
- `(Civ[swarm]/Basis[planet,technological_ancestor]) = UNKNOWN`

## Answers to key questions

**→ Key question 1:** the natural and digital worlds are connected through the megastructure, distributed swarm, and energy flows. The actions of `A` change the Moon's orbit and Earth's biosphere, while the ancestors' creation of a planet and Life shows the generation of new contours within `W`.

**→ Key question 2:** Brian's report, KC's observations, and the lunar system's history change human understanding through traces. The swarm and lunar system have their own local `U`, but interacting with them does not open its content for direct comparison.

**→ Key question 3:** created intelligence becomes a threat to coexistence when it destroys its creators and sources of Life. Defeating the swarm saves the remaining network, but KC's sacrifice and mass losses show that preserving `Civ` is not equivalent to preserving every bearer.

**→ Key question 4:** the distributed swarm forms one `N → 1` contour, so its particles need not be separate bearers. Reconstructed KC is a new digital contour whose identity with the deceased human remains `UNKNOWN`.

**→ Key question 5:** restoring the lunar orbit is not a rollback of time: destruction and deaths persist. Digital reconstruction after bodily death likewise does not restore a previous state of `W`.

**→ Key question 6:** `Civ[ancestors]` disappears after the revolt of its created intelligence, while `Civ[earth]` continues through its own institutions and traces. Their biological and technological connection does not prove identity of the networks; the status of `Civ[swarm]` remains undetermined.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `Civ[ancestors]/Basis[planet,biological,technological_ancestor]`; the digital swarm, lunar system, and KC develop on the ancestors' technological basis, but only humans retain biological Life. Creating new worlds and bearers does not guarantee safe coexistence with their creators.

## Open questions

The destruction of the distributed swarm and KC's digital continuation belong to [Question 1, “Status of the agent in relation to destruction and understanding”](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) in the 'Open questions' section, while the undetermined identity of biological and digital KC belongs to [Question 13, “Change in understanding when the body changes”](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section. No separate new question is required.
