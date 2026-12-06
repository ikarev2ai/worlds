# Greek Myths and Legends — Interaction between humans and many gods

**Ontology version:** UWI v1.26

People, heroes, titans and Olympians connect through signs, prophecies, artifacts and metamorphoses. Divine power does not reveal the understanding of the other side and does not make the consequences of actions reversible.

## Works

**Current description:** Greek Myths and Legends

## Main part

**Natural language.**

The description should be translated by Nikolai Kuna. Some versions of myths do not add up to additional independent facts: the book sets the general sequence of the creation of the world, the change of generations of gods, the deeds of heroes and the emergence of sacred traces.

The world emerges from chaos. Gaia and Uranus, the Titans, Kron and Olympians form changing contours of power. Zeus and the other Olympian gods control natural processes, interfere in the destinies of people and come into conflict with each other. It is a set `G[1..n]`, not a single impersonal absolute: specific gods are described as subjects, but their `G.U` remains inaccessible to people, heroes and other carriers.

Prometheus gives people fire and knowledge. Its action changes the conditions of human civilization through the material footprint. `+M/O` and learning, not by copying divine understanding. The gift of fire empowers people while creating new risks. The story of Pandora and her vessel shows a different contour: the created object becomes a source of consequences that cannot simply be returned to its original state.

Gods communicate with humans through oracles, dreams, signs, prophecies, transformations, and natural phenomena. The Delphic oracle requires interpretation: the message received is not a direct reading of `G.U`, and an incorrect or incomplete understanding is discovered by a person through subsequent events and new interactions. Prayer, sacrifice, and vows create a `H <> G`, contour, but do not guarantee alignment.

Heroes Perseus, Hercules, Theseus, Odysseus and others remain mortal carriers. `H.U`Even with divine origin or help. Their power manifests itself through deeds, weapons, alliances, and traces of adventure. Odysseus returns home through a series of meetings and decisions. The stories of his wanderings become traces on which other carriers build their own understanding.

Metamorphosis separates the preservation of the form of Life from the preservation of the vehicle. Daphne turns into laurel, Arachne — into spider: a new form `V`, arises, but the presence and conditions of the former `H.U` do not become externally observable. Such a transformation cannot automatically be regarded as either the salvation of man or his complete destruction.

Death and return from Hades also do not constitute general reversibility. Orpheus gets the opportunity to withdraw Eurydice under the condition, but violates it and loses it. Persephone's cyclical return from the underworld is due to the change of seasons, not to the rollback of base time or the cancellation of all deaths.

**UWI contour.**

```
M[greek_mythology]
G[chaos] -> +M
G[gaia] + G[uranus] -> G[titans] -> G[olympians]
G[prometheus] -> +M/O[fire] + L -> H <> O -> ~H.U
H <> G[oracles,dreams,sacrifices,omens] -> ~H.U
ACCESS?(H,G.U) = FALSE
G -> ~H[daphne] + ~H[arachne] -> +M/V
(H[daphne].U) = UNKNOWN
(H[arachne].U) = UNKNOWN
H[orpheus] <> G[hades] + G[persephone] -> MAY?(H[eurydice]@M -> H[eurydice]@W)
MISMATCH?(H[orpheus].U,H[orpheus] <> G[hades]) = TRUE -> !H[eurydice]
(~H[orpheus].U) = UNKNOWN
E[prometheus] -> +M/O[fire,knowledge] -> ~Civ[human]
Civ[hellenic] = {H[1..n],O[1..m],τ[1..k]}
Civ[human]/Basis[planet_earth,biological,technological]
Civ[hellenic]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — multiple `G`, `H`, `E`, `M/O`, `L` and `<>` describe the gods. heroes, monsters, oracles and artifacts. The criteria for the preservation of the carrier during metamorphosis and the method of attribution of a natural event to the action of a specific `G`. are not defined.
- **Axiom 1** — is fulfilled: prophecies and signs do not give a direct comparison of `H.U` and `G.U`. Even the personal appearance of God is an interaction, not a revelation of his understanding. The meaning of the message is verified through new tracks and actions.
- **Axiom 2** — is fulfilled: the death of Eurydice, the consequences of the violated condition and the deeds of the heroes are irreversible. Seasonal cycles and returns from Hades are not declared a general rollback of base time, and metamorphosis does not automatically restore the former form of the carrier.
- **Axiom 3** — is performed: the gods change people through fire, artifacts, dreams, oracles, transformations and other traces. Prometheus training and oracle messages do not copy `G.U` into humans.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

The Greek pantheon requires `G[1..n]`: Gaia, Uranus, Titans, Zeus, Hera, Poseidon, Athena, Apollo, Artemis, Hermes, Demeter, Hades, Persephone and others occupy different positions in the descriptions of carriers. Chaos and Gaia can be the ultimate foundations of the world. Olympians — personal gods and sources of individual powers; Local cults give their own accents.

The presence of a name, a temple, a myth of origin and ability to act makes it possible to describe a particular god as a subject with `G.U`, but does not make this understanding available `H/A/E`. Gods are neither omniscient nor omnipotent: their conflicts, errors, and limitations do not create an objective measure of meaning. The divine title does not in itself prove the existence of a subject outside the specific description.

## Superbeings

— none. `C` is only attributed to `H`, `A` or `E`, so the planetary and cosmic actions of the gods are described in `G`, rather than in the category of super-being. The exploits of mortal heroes are large-scale in consequences for individual carriers, but in the selected episodes do not require a general `C`.

## Civilizations

- City-states and shared cults form intersecting `Civ[hellenic]`. Prometheus's gift changes the material conditions of `Civ[human]`, while myths transmit norms through traces; gods participate in these contours but do not automatically form a single civilization with humans.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[human]`.** Earth is humanity's original environment, so `planet_earth` is assigned. Biological reproduction justifies `biological`, while the knowledge, crafts, weapons, and construction received from Prometheus justify `technological`.
- **`Civ[hellenic]`.** City-states exist on Earth and have `planet_earth`. Humans justify `biological`, while crafts, construction, and written traces justify `technological`; temples, mysteries, and oracles do not establish a necessary `field`.

**Ontology terms.**

- `Civ[human]/Basis[planet_earth,biological,technological]`
- `Civ[hellenic]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** The world and its bearers are connected to the divine contours through natural processes, sacred places, objects, texts and rituals. A trace can maintain contact across generations without revealing its source completely.

**→ Key question 2:** Unequal power and the possibility of a personal manifestation do not remove the inaccessibility of another's `U`. Interaction with a god or another being requires verifiable messages, actions, and the ability to communicate mismatch. Myths, oracles, and transformations change understanding through descriptions and events.

**→ Key question 3:** Victims, vows, hospitality and prohibitions of breaches of these terms support long-term contours but do not guarantee safety. Resilience also depends on limiting vengeance and recognizing the autonomy of the bearers, not just on worshiping the stronger side.

**→ Key question 4:** Metamorphosis creates a new form `V` but does not establish the fate of the former `H.U`.

**→ Key question 5:** Metamorphoses, returns from Hades, and seasonal cycles are not a general rollback of `W@t`; death and violations of conditions retain irreversible consequences.

**→ Key question 6:** City-states and cults form intersecting `Civ[hellenic]`; myths transmit norms between generations, while divine participation does not create a single civilization with humans.

**→ Key question 7:** `Civ[human]/Basis[planet_earth,biological,technological]`; `Civ[hellenic]/Basis[planet_earth,biological,technological]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

The metamorphoses of Daphne and Arachna preserve or create `V`, but do not determine the fate of the former carrier `H.U`. It is not ascertained whether this saving of Life is sufficient or how to assess the loss of the conditions of understanding. Attached to [Question 5 "Saved Life Without Understanding"](../../ontology/questions.md#question-5-life-preserved-v-without-understanding-u) in the 'Open questions' section of the "Open Questions" section.

A change of body during metamorphosis does not prove either the preservation of the former `H.U`, or the emergence of a new carrier. The criterion of identity refers to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section of the "Open questions" section.

Signs, diseases, victories and natural phenomena are attributed to the action of specific gods, however, `G.U` is not available, and one event can receive different religious explanations. The external method of attribution of the action `G`. is not defined. Attached to [Question 6 "Attribution of action `G`"](../../ontology/questions.md#question-6-attribution-of-an-action-to-god-g-refined-in-v110) in the 'Open questions' section section "Open questions"; No new question is required.
