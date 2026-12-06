# X-Men (original trilogy) — contact at the threat of mutual destruction

**Ontology version:** UWI v1.26

Humans and mutants remain carriers. `H.U`But fear of the abilities of another group breeds registration, weapons of mass change, and destruction projects. Telepathy does not replace trust.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| X-Men | Marvel / 20th Century Fox | [`x-men.md`](works/x-men.md) | UWI v1.26 | Magneto, registration and mutation machine |
| X2 | Marvel / 20th Century Fox | [`x2.md`](works/x2.md) | UWI v1.26 | Stryker and Cerebro as weapons |
| X-Men: The Last Stand | Marvel / 20th Century Fox | [`the-last-stand.md`](works/the-last-stand.md) | UWI v1.26 | The cure, Phoenix and the selection price |

## Main part

**Natural language.**

Mutants — people with hereditary abilities, not a single type `E`. Xavier builds a school and the contour of coexistence, Magneto sees in humanity the imminent threat of destruction. Both sides form understanding through personal experiences, messages, and actions, but Xavier’s telepathy conveys traces of thoughts and does not create an objective comparison of holistic `U`.

Fear of people leads to registration requirements and Stryker research. Magneto tries to massively change people with a mutation machine, Stryker uses Cerebro to destroy mutants, and the "medicine" in the third film raises the question of forced `~H`. Phoenix-shaped Jean Grey demonstrates a massive `C`, but its power does not make understanding available to allies.

The decisions of Wolverine, Jean, Xavier and others have irreversible consequences. Capacity suppression or body change does not roll back the experience, and the cessation of life of the carrier remains `!H`, even if it is aimed at preventing more destruction.

**UWI contour.**

```
M[x_men]
H[mutant] <> H[human][L,laws,joint_actions] -> ~H.U
C(H[xavier]) -> D/O[cerebro] <> H[1..n]
ACCESS?(H[xavier],H.U) = FALSE
C(H[magneto]) + W/O[machine] -> ~H
C(H[stryker]) -> MAY?(!H)
C(H[phoenix]) -> !V + ~W
W/O[cure] -> ~H[mutant]
MAY?(H[1] ∈ Civ[human] AND H[1] ∈ Civ[mutant])
C(H[magneto]) -> ~Civ[human]
Civ[human]/Basis[planet_earth,biological,technological]
Civ[mutant]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `H`, `C`, `D/O`, `W/O` and `<>` describe mutants. Telepathy and mass threats without a separate kind of subject.
- **Axiom 1** — is executed: telepathic messages do not make the whole `U` comparable. Xavier and Magneto do not have an objective measure of the good of others.
- **Axiom 2** — performed: Xavier's death, Gene's victims and other losses are irreversible. A change in ability and body does not roll back events.
- **Axiom 3** — is performed: learning, telepathy, machines and medicine act through interactions and traces. Ability does not copy ready-made understanding.
- **Axiom 4** — satisfied: natural and digital contours interact through subjects, objects, and traces; this does not imply interaction between every pair of worlds.

## Gods

— none. The phoenix and scale of mutant abilities don't make them `G`.

## Superbeings

`C(H[xavier])`, `C(H[magneto])`, `C(H[stryker])` and `C(H[phoenix])` through abilities, Cerebro, machines and mass circuits are able to change or destroy multiple carriers.

## Civilizations

- Humans and mutants form overlapping `Civ[human]` and `Civ[mutant]`, not necessarily two isolated societies. Registration, schools, and Genosha change the boundaries of participation; attempts to destroy mutants aim at `!E` and `!Civ[mutant]` without access to their `U`.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[human]`.** Earth is the original environment of humans and mutants, so `planet_earth` is assigned. Their biology justifies `biological`, while Cerebro, Magneto's machine, Stryker's laboratories, and the cure justify `technological`.
- **`Civ[mutant]`.** Xavier's school and Magneto's networks exist on Earth and have `planet_earth`. Inherited abilities justify `biological`, while means of training, communication, and protection justify `technological`; Phoenix's abilities do not create `field`.

**Ontology terms.**

- `Civ[human]/Basis[planet_earth,biological,technological]`
- `Civ[mutant]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** technologies enhance the abilities of individual carriers to affect the entire population without revealing the content of their understanding.

**→ Key question 2:** shared human nature does not guarantee trust. It requires protected contact, education, and joint actions, not telepathic control. Training and joint actions change mutants and humans, while telepathy transmits only traces of thoughts.

**→ Key question 3:** Registration, compulsory medicine and preventive destruction turn fear into a circuit `!H`. Resilience requires voluntary change and prohibition of collective threat attribution.

**→ Key question 4:** mutants remain `H`, while the machine and the cure change form without proving a change in the identity of `U`.

**→ Key question 5:** mutations and political crises do not create a separate model of time; the deaths of bearers and the destruction of communities retain irreversible consequences.

**→ Key question 6:** humans and mutants form overlapping `Civ[human]` and `Civ[mutant]`; registration, schools, and Genosha change the boundaries of participation without access to another's `U` and without two necessarily isolated societies.

**→ Key question 7:** `Civ[human]/Basis[planet_earth,biological,technological]`; `Civ[mutant]/Basis[planet_earth,biological,technological]`; a sustainable future requires recognizing bearers, not destroying them or forcibly registering them.

## Open questions

— none
