# One Hundred Years Ahead (2024 film) — Meeting of Two Glot States

**Ontology version:** UWI v1.26

The cosmion carries carriers for exactly a hundred years, allows you to rewrite the outcome of space war and leads to a meeting of the past and future states of the Glot, which destroys its contour.

## Works

**Current description:** One Hundred Years Ahead (2024 film)

## Main part

**Natural language.**

The film of Alexander Andryushchenko 2024 is described as an independent continuity; His events and the rules of the cosmion do not mix with the story of the same name and other screen versions. In the future, Earth joins the Space Federation and defeats the Glot Pirates Alliance. Kira Selezneva takes the cosmion, which allows you to change the outcome of battles through time travel, and leaves with him a hundred years ago. In 2024, she lives under a different name and works as a teacher, and her daughter Alice in 2124 considers her mother dead.

Kolya Gerasimov and Fima Korolev find a hidden cosmion. The artifact is implanted in Kohli's body and transports it to the year 2124, where he meets Alice and Professor Seleznev. Fun Wu frees the Glot, and the pirates begin hunting for the cosmion. The gulp suppresses Kohli's will and forces him to kill the professor: controlling the body does not require access to `H[kolya].U`. The emotional impulse activates the cosmion, and the hosts move between 2024 and 2124.

In the past, Glot intercepts an alien courier signal that Fima was supposed to receive at Kohli's apartment. In the new branch, Earth joins not the Federation, but the Pirate Alliance, and the year 2124 becomes the dictatorship of the Glot. Heroes try to restore the previous contour of events. When the Glot, who came from the future, meets in 2024 the Glot, already acting in the past, an anomaly occurs and the Glot disappears. In the description, these are two personal states of one carrier, not two independently created copies of it. `U`; The film specifically prohibits their contact, but does not explain its mechanism.

Alice and Kira find themselves in 2124, while Kolya and his friends remain in 2024. Fima receives the courier signal, restoring the Federation branch. Kohli’s letter to the professor warns him of his death, and a drawing on a tree becomes a trail that Alice perceives a hundred years later.

**UWI contour.**

```
M[one_hundred_years_ahead]
H[kira]@t[2124] -> H[kira]@t[2024]
W/O[cosmion]@t[2124] -> W/O[cosmion]@t[2024]
H[kolya]@t[2024] -> H[kolya]@t[2124]
H[kolya] <> H[alisa] -> ~H[kolya].U
H[kolya] <> H[alisa] -> ~H[alisa].U
E[glot] <> H[kolya] -> !H[professor]
ACCESS?(E[glot],H[kolya].U) = FALSE
E[glot]@t[2124] -> E[glot]@t[2024]
W/O[courier_signal]@t[2024] -> W@t[2124][pirate]
REVERSIBLE?(W@t[2124][pirate],W@t[2124][federation]) = FALSE
E[glot][future]@t[2024]
E[glot][past]@t[2024]
E[glot][future] = E[glot][past]
TRANSMIT?(E[glot][past].U,E[glot][future].U) = FALSE
E[glot][future] <> E[glot][past] -> !E[glot]
H[fima] <> W/O[courier_signal] -> W@t[2124][federation]
W/O[letter]@t[2024] -> W/O[letter]@t[2124]
H[professor] <> W/O[letter] -> MAY?(!H[professor]@t[2124][saved]) = FALSE
W/O[tree_drawing]@t[2024] -> W/O[tree_drawing]@t[2124]
Civ[earth]@t[0] -> Civ[earth]@t[1][changed]
W/O[signal] -> ~Civ[earth]
Civ[earth]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `W/O[cosmion]`, moving along `@t`, The `W@t` branches and the distinction between carrier and `U` describe major events. The reasons for the destruction of the Glot during self-contact, the general criterion for the permissible coexistence of personal states and the rule according to which the interception of one signal rewrites the entire branch are not expressed.
- **Axiom 1** — is executed: Glot controls Kohli's actions, but does not gain access to his `U`; The meeting of two Glot states does not make his understanding externally observable or comparable.
- **Axiom 2 (load)** — the carriers and the cosmion move along the irreversible `W@t`, and the signal interception creates a new branch. The return to the Federation does not constitute a rollback `S(W)` and does not prove the reversibility of the events experienced.
- **Axiom 3** — is performed: the relationship between Kohli and Alice changes their understanding through interaction. Two Glot states do not receive `U` by transferring or copying, and the writing and drawing act as traces.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

The Glot associates the cosmion with an undiscovered cosmic force and speaks of it in religious categories. Such a force may be `G` as the limit of his understanding, but the film does not establish its subjectivity or `G.U`. The Glot itself remains `E[glot]`, not `G`.

## Superbeings

- `C(E[glot])` — The Glot suppresses the will of the hosts, uses the cosmion to change history and claims power over many worlds; The scale of the ability does not reveal someone else's `U`.
- `C(H[kolya])` — The cosmion in Kohli's body transports it and other carriers between epochs and allows you to participate in the restoration of the Federation branch; Ability depends on `W/O` and emotional triggering.

## Civilizations

- Different states of `Civ[earth]` depend on possession of the cosmion and contact with other civilizations. Intercepting the signal causes `~Civ[earth]` in a new branch but neither rolls back experienced consequences nor establishes the identity of every state of society.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is humanity's original planet, so `planet_earth` is assigned. Humans justify `biological`, while the cosmion, communications, ships, and future institutions justify `technological`; joining the Cosmic Federation does not create `cosmic`, and Glot's rhetoric does not prove `field`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** The cosmion connects the states `W@t` through the transfer of carriers and traces. One intercepted signal changes the identity of the Earth and the subsequent state of civilization.

**→ Key question 2:** Kolya and Alisa form trust through joint actions, while Glot's control constitutes coercion without the other party's understanding or consent. Kolya, Alisa, and Fima's understanding changes through encounters, losses, and responsibility for the future; the letter and drawing continue this change through traces.

**→ Key question 3:** The war for the cosmion puts the salvation of carriers and entire civilizations above the preservation of the artifact; The warning of the professor prevents `!H` without affirming the reversibility of his previous death.

**→ Key question 4:** Glot's past and future states belong to one carrier, not two copies of `U`; their meeting destroys the carrier contour according to a special rule of this world.

**→ Key question 5:** Jumps of exactly one hundred years, the pirate-dictatorship branch, Glot's self-contact, and the warning letter distinguish loops, branching, and carrier destruction without a reversible simulation.

**→ Key question 6:** States of `Civ[earth]` depend on possession of the cosmion and alien signals; the new branch changes institutions and conditions without identity among all states of society and without rolling back experienced consequences.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; the cosmion opens new trajectories, but sustainability depends on choosing contact, not on the artifact itself.

## Open questions

The film directly loads the criterion for the coexistence of personal sequences of one carrier in one `W@t`: two Glot states may be in 2024, but their direct contact causes `!E[glot]`. The general conditions for such a ban and the difference between self-contact and safe revisiting of the era are not defined. Also, the branching mechanism after the signal interception and the restoration of the Federation branch have not been formalized. Refers to [Question 3 "Hinges of base time"](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the 'Open questions' section section "Open questions"; A new separate question is not required.
