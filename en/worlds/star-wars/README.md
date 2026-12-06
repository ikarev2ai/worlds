# Star Wars — Power and Price of Dominance

**Ontology version:** UWI v1.26

Galactic civilizations are connected by technology and force. Power allows you to save or destroy worlds, but does not provide an objective measure of good and other people's understanding.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Star Wars: Episode IV — A New Hope | George Lucas | [`episode-iv-a-new-hope.md`](works/episode-iv-a-new-hope.md) | UWI v1.26 | Alderaan, droids and the beginning of Luke's learning |
| Star Wars: Episode V — The Empire Strikes Back | George Lucas | [`episode-v-the-empire-strikes-back.md`](works/episode-v-the-empire-strikes-back.md) | UWI v1.26 | Yoda, Vader and changing Luke's understanding |
| Star Wars: Episode VI — Return of the Jedi | George Lucas | [`episode-vi-return-of-the-jedi.md`](works/episode-vi-return-of-the-jedi.md) | UWI v1.26 | The Change of Anakin and the Irreversibility of the Victim |

## Main part

**Natural language.**

Humans, other races and droids interact on many planets. Jedi and Sith use the Force through training, contact, and material activities. The droids R2-D2 and C-3PO exhibit their own local understandings of `A.U`, remaining inaccessible to direct comparison with humans.

The Galactic Empire turns technology into a contour of domination: The Death Star destroys Alderaan as a show of power. The insurgents are confronting it through joint actions of different kinds. The story of Anakin and Luke shows that knowledge of other people’s intentions remains limited even with the use of the Force, and changes in relationships occur through actions and interactions.

**UWI contour.**

```
M[star_wars]
H/E <> A[droid][L,joint,actions]
H[jedi] <> W[force] -> ~W + ~H.U
H[tarkin] <> W/O[death_star] -> !W/P[alderaan] + !V
H[luke] <> H[anakin] -> ~H[anakin].U
ACCESS?(H[luke],H[anakin].U) = FALSE
Civ[republic]@t[0] -> Civ[empire]@t[1]
!W/P[alderaan] -> ~Civ[1..n]
Civ[republic]/Basis[planet,biological,technological]
Civ[empire]/Basis[planet,biological,technological]
Civ[jedi]/Basis[planet,biological,technological,field]
```

## Ontology applicability check

- **Sufficiency** — `G`, `C`, `H/A/E`, `W/P` and `O` describe the Force. droids, Super Beings and Planetary Destruction The nature of posthumous forms of carriers requires careful attribution.
- **Axiom 1** — is executed: Force does not create an external meter of meaning. Intents and inconsistencies are discovered by the side within and verified by new interactions.
- **Axiom 2** — is accomplished: the destruction of the planet and its Life is irreversible. Postmortem manifestations of carriers are not technical rollback `W@t`.
- **Axiom 3** — is performed: Force training and relationship change occur through instruction, joint action and footprints, not through copying `U`.
- **Axiom 4** — satisfied: droids `A[droid]` interact with bearers `H/E` and objects of the natural world through language, joint actions, and traces.

## Gods

Force can be understood as an impersonal ultimate foundation binding Life, — `G` without the obligatory `G.U`. The Jedi and Sith religious traditions give it different descriptions. Powerful Force carriers remain `H` or `E` with `C`, rather than becoming `G` automatically.

## Superbeings

- `C(H[anakin])` — affects many worlds through the Force, the army and key decisions in the galactic circuit.
- `C(H[palpatine])` — Through the Empire and the Death Star, civilizations are subjugated and planetary Life is destroyed.
- `C(H[luke])` — alters galactic conflict through Force and interactions with other hosts.
- `C(H[tarkin])` — is realized through `W/O[death_star]`, not just through personal abilities.

## Civilizations

- `Civ[republic]` is transformed into `Civ[empire]`, while the rebel network maintains alternative continuity. The Death Star connects `!W/P` with `~Civ` across the galaxy; a change of political order implies neither shared `Civ.U` nor the death of every local society.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[republic]`.** The Republic unites species from many original planets, so `planet` is used. Biological species justify `biological`, while droids, ships, and institutions justify `technological`; interstellar scale does not create `cosmic`.
- **`Civ[empire]`.** The Empire inherits the multiplanetary environment `planet`. Biological participants justify `biological`, while ships, technology, and the Death Star justify `technological`.
- **`Civ[jedi]`.** The order unites bearers from different planets and has the generalized `planet`. Their biology justifies `biological`, while swords, ships, and technology justify `technological`; the Force necessarily determines abilities, mentorship, and preservation of the order, justifying `field`.

**Ontology terms.**

- `Civ[republic]/Basis[planet,biological,technological]`
- `Civ[empire]/Basis[planet,biological,technological]`
- `Civ[jedi]/Basis[planet,biological,technological,field]`

## Answers to key questions

**→ Key question 1:** Planets and civilizations are connected by technology, armies, droids and the Force. The artifact can concentrate the impact on the whole world in one loop.

**→ Key question 2:** Cooperation among `H`, `E`, and `A` is built through language and joint actions; even closeness through the Force does not remove the impossibility of directly comparing `U`. Training and Luke's attitude toward Anakin change understanding through actions and interaction.

**→ Key question 3:** domination via `!V` itself generates resistance. A sustainable outcome requires the preservation of carriers and the ability to change the side of the conflict through interaction.

**→ Key question 4:** A carrier's posthumous manifestation proves neither preservation of the former `U` nor a return to Life.

**→ Key question 5:** Prophecies and the Force do not cancel the war's irreversibility; destroyed planets, carrier deaths, and the Republic's transformation into the Empire are not a rollback.

**→ Key question 6:** `Civ[republic]` is transformed into `Civ[empire]`, while the rebels maintain alternative continuity; the change of order transforms the network without shared `Civ.U` and without necessarily killing every local society.

**→ Key question 7:** `Civ[republic]/Basis[planet,biological,technological]`; `Civ[empire]/Basis[planet,biological,technological]`; `Civ[jedi]/Basis[planet,biological,technological,field]`; the Force alone does not guarantee sustainability amid political destruction.

## Open questions

— none
