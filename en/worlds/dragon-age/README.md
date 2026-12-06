# Dragon Age (main games) — Veils, perfumes and false descriptions of gods

**Ontology version:** UWI v1.26

Thedas is connected with the Shadow through dreams, magic and the Veil. The religious descriptions of the Creator, the Ancient Gods, and the Elvish pantheon collide with the actions of specific bearers, and the destruction of the Veil endangers both worlds.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Dragon Age: Origins | BioWare | [`origins.md`](works/origins.md) | UWI v1.26 | Mor, Grey Guardians and Archidemon |
| Dragon Age II | BioWare | [`dragon-age-2.md`](works/dragon-age-2.md) | UWI v1.26 | Hawk. Kirkwall and the war of magicians with temples |
| Dragon Age: Inquisition | BioWare | [`inquisition.md`](works/inquisition.md) | UWI v1.26 | Corifeius Anchor and Solas |
| Dragon Age: The Veilguard | BioWare | [`the-veilguard.md`](works/the-veilguard.md) | UWI v1.26 | Evanouris Hand and destruction of the veil |

The description is limited to four main games. Player choices are saved as possible outcomes of one world, not as a mandatory fixed history.

## Main part

**Natural language.**

Thedas are inhabited by people `H`, elves, dwarves, kunari and other carriers `H/E`. Sorcerers communicate with the Shadow `M[fade]`, where spirits and demons dwell `E[spirit]`. Some creatures help people, others take shape. The complexity of the spirit and human fear do not provide an external measure of its understanding.

The creatures of darkness form a changing `V` contour, and the Archdemon connects them at the time of Mor. A swarm can be described as a network of forms with a control carrier `E[archdemon]`, without attributing each individual an independent `U` without additional grounds. The Grey Guardians destroy the governing center, but the price of victory includes the life of the host and irreversible land changes.

The conflict of sorcerers and temple dwellers turns the danger of settlement into the basis of mass control. Hawke and his allies in Kirkwall see violence on both sides intensifying mutual annihilation. Red lyrium, ancient artifacts, and hidden plans retain their effects regardless of the researchers’ intentions.

In Inquisition, the gaps link Thedas and Shadow. The corifeius uses the sphere and anchor to gain divine power, and the Inquisitor gains the ability to close the gaps. Solas first helps, then reveals himself as Fen'Harel and intends to destroy the Veil he created to restore the old world of the Elves at the cost of the present.

In The Veilguard, Rook and the Allies confront Elgar'nan, Gilan'Nein and Solas' plans. The Evanuris are powerful ancient `E`, not automatically limit `G`. Their myths govern the understanding of descendants through preserved descriptions. Stopping the destruction of the Veil requires a new contour of responsibility, not a return to an unchanging past.

**UWI contour.**

```
M[dragon_age]
E[mage] <> M[fade] + E[spirit] -> C(E[mage]) + MAY?(~E[mage])
E[archdemon] -> E/V[darkspawn_swarm] -> !V + ~M
H[templar] <> E[mage] -> ~E[mage] + !H
C(E[corypheus]) -> M/O[sfera] -> M[fade] <> M[thedas]
C(E[solas]) -> !M/O[veil] -> MAY?(!V)
H[rook] + companions <> E[evanuris] -> (!M[thedas]) = FALSE
V[darkspawn] -> ~Civ[1..n]
Civ[ferelden] <> Civ[orlais]
E[mage]/Basis[planet,biological_thedas,field]
Civ[ferelden]/Basis[planet,biological_thedas,technological]
Civ[orlais]/Basis[planet,biological_thedas,technological]
Civ[tevinter]/Basis[planet,biological_thedas,technological]
```

## Ontology applicability check

- **Sufficiency** — `H/E`, `M`, `V`, `O`, `G`, `C` and the swarm describe the Shadow, More and Evanuris. Attribution of actions to the Creator remains an open question.
- **Axiom 1** — is fulfilled: dreams, indwelling, magic and divine titles do not make `U` comparable. The motives of Solas and the spirits are learned through messages and actions.
- **Axiom 2** — is executed: The sea, the death of carriers, the destruction of the Veil and the change of the world are irreversible. The restoration of the previous era is not a rollback `S(M)`.
- **Axiom 3** — is performed: magic, religion, lyrium and prophecies act through interactions and traces. Spirits and gods do not copy understanding into captured bodies or followers.
- **Axiom 4** — satisfied: the description contains interaction between distinct cosmological or nested contours; this does not imply interaction between every pair of worlds.

## Gods

The Creator, Ancient Gods, and Elf Gods occupy different places in the religious descriptions of Thedas. Evanuris happens to be `E` with `C`, while the existence and actions of the Creator remain unproven through accessible traces. `G.U` not available; Religious truth is not established by the scale of force.

## Superbeings

- `C(E[archdemon])` — Through a swarm of creatures of darkness, the Mor leads and destroys the population of countries.
- `C(E[corypheus])` — Through the sphere, red lyrium and breaks tends to subdue Thedas and Shadow.
- `C(E[solas])` — created the Veil and is able to destroy it, changing both worlds and the fate of their carriers.
- `C(E[evanuris])` — Elgar'nan and Gilan'nein through ancient magic, armies and More change the conditions of existence of Thedas.

## Civilizations

- `Civ[ferelden]`, `Civ[orlais]`, `Civ[tevinter]`, and elven, dwarven, and Qunari societies differ in institutions and historical traces. Blights, the Veil, and wars change their boundaries; a shared pantheon or origin proves neither a single `Civ` nor shared `U`.

## Foundations of development (`Basis`)

**Natural language.**

- **Mages.** Their original environment is the planet of Thedas's world, whose name is not established, so `planet` is used. The mages' biological nature justifies `biological_thedas`, while the necessary connection of their abilities and training to the Fade justifies `field`.
- **`Civ[ferelden]`.** Ferelden exists on the same unnamed planet and has `planet`. Humans, elves, and other peoples justify `biological_thedas`, while cities, forges, and weapons justify `technological`; individual mages' contacts with the Fade do not transfer `field` to the entire network.
- **`Civ[orlais]`.** Orlais has the shared planetary environment `planet`. Its peoples justify `biological_thedas`, while crafts, fortresses, and military technology justify `technological`; church institutions do not create a necessary immaterial connection.
- **`Civ[tevinter]`.** Tevinter has `planet` as a shared original environment. Its population justifies `biological_thedas`, while magical and technical infrastructures justify `technological`; ritual magic alone does not determine `field`.

**Ontology terms.**

- `E[mage]/Basis[planet,biological_thedas,field]`
- `Civ[ferelden]/Basis[planet,biological_thedas,technological]`
- `Civ[orlais]/Basis[planet,biological_thedas,technological]`
- `Civ[tevinter]/Basis[planet,biological_thedas,technological]`

## Answers to key questions

**→ Key question 1:** Shadow and Thedas interact through dreams, magicians, artifacts and the Veil. Changing the boundaries of worlds has bodily and political consequences.

**→ Key question 2:** A spirit or mage is not defined solely by the capacity for possession. Safe contact requires distinguishing the carrier, form, and contour of subordination rather than declaring an entire group a threat. Dreams, magic, and religious descriptions change understanding without access to `G.U`.

**→ Key question 3:** Restoring the lost world through the destruction of the present is not a sustainable solution. It is necessary to preserve the existing media and to challenge the divine or historical project.

**→ Key question 4:** A spirit, a possessed form, the Evanuris, and the Maker differ in carrier status rather than scale of power.

**→ Key question 5:** Magic, prophecies, and breaches in the Veil do not cancel historical consequences; carrier deaths and Blights do not become a reversible simulation.

**→ Key question 6:** `Civ[ferelden]`, `Civ[orlais]`, `Civ[tevinter]`, and other societies persist through distinct institutions and traces; wars change boundaries, but a shared pantheon or origin does not create a single `Civ`.

**→ Key question 7:** `E[mage]/Basis[planet,biological_thedas,field]`; `Civ[ferelden]/Basis[planet,biological_thedas,technological]`; `Civ[orlais]/Basis[planet,biological_thedas,technological]`; `Civ[tevinter]/Basis[planet,biological_thedas,technological]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

The traces available to the media do not distinguish the Creator's action from the action `E`, an accidental event, or late religious attribution. The example is attached to [Question 6 "Attribution of action `G`"](../../ontology/questions.md#question-6-attribution-of-an-action-to-god-g-refined-in-v110) in the 'Open questions' section section "Open questions"; No new question is required.
