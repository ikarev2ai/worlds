# Hancock — closeness

**Ontology version:** UWI v1.26

Hancock and Mary retain superpowers only away from each other, so care requires separation. Loss of memory and change of power do not reveal them `U` They don't cancel the relationship.

## Works

**Current description:** Hancock

## Main part

**Natural language.**

In Peter Berg's film, John Hancock rescues the residents of Los Angeles, but destroys property and irritates citizens. After saving public relations specialist Ray Embry, he proposes to change the image of the hero. Hancock voluntarily goes to prison, learns to apologize and control the consequences of his actions, and then returns to saving people with greater responsibility.

Ray's wife Mary hides that she has the same abilities and has known Hancock for thousands of years. Such pairs were created as connected carriers, but when they approached, they lost their invulnerability and became mortal. Hancock doesn't remember the past from a head injury he suffered eighty years ago when he and Mary were together. Mary retains her memory, but she can't give him a ready understanding or restore it. `U` The story.

When Hancock discovers the truth, his desire to stay close to him conflicts with the survival conditions of both. After being attacked by criminals, Mary is mortally wounded and Hancock loses power. He moves away from her, and the rupture of intimacy restores their abilities and healing. Hancock continues to protect people in another city, maintaining friendships with Ray and Mary across the distance.

The film connects long-term interaction not with a permanent presence, but with the choice of conditions under which the other side remains alive. Changes in body and memory affect behavior and relationships, but do not provide an external criterion for `U`.

**UWI contour.**

```
M[hancock]
E[hancock] <> H[ray] -> ~E[hancock].U
E[hancock] <> H[ray] -> ~H[ray].U
E[hancock] <> E[mary] -> ~E[hancock][mortal]
E[hancock] <> E[mary] -> ~E[mary][mortal]
E[hancock][amnesia]
E[mary] <> E[hancock] -> ~E[hancock].U
TRANSMIT?(E[mary].U,E[hancock].U) = FALSE
ACCESS?(E[mary],E[hancock].U) = FALSE
H[1..n] -> ~E[mary][fatal]
E[hancock]@W/P[earth][near] -> ~E[hancock][weak]
E[hancock]@W/P[earth][far] -> C(E[hancock])
E[hancock]@W/P[earth][far] -> E[mary][healed]
E[hancock] <> H[ray] -> ~E[hancock].U
REVERSIBLE?(W/E[hancock].U@t[1],W/E[hancock].U@t[0]) = FALSE
(Civ[superhuman]) = FALSE
H[hancock] <> H[1..n] -> ~Civ[earth]
E[hancock]/Basis[planet_earth,biological]
E[mary]/Basis[planet_earth,biological]
Civ[earth]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `E`, `H`, `C`, `<>`, `~` and `TRANSMIT?` express the relationship of force and distance. The origin of the carriers is not described, but the film leaves it outside the necessary contour.
- **Axiom 1** — carried out: Mary knows the common past, but she doesn't observe or copy. `U` Hancock? Ray recognizes him through his actions and conversations.
- **Axiom 2** — is performed: healing does not roll back trauma, memory loss, and relationship changes. The basic story remains irreversible.
- **Axiom 3** — is executed: Hancock changes through Ray's help, conflict with Mary, and choice of distance. The story of the past acts as a trail, not a transference. `U`.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

Hancock and Mary were formerly called gods and angels, but in the actual outline are `E` with special `C`, rather than `G`. The name does not give them any available `G.U` or external power over understanding.

## Superbeings

`C(E[hancock])` and `C(E[mary])` — Flight, strength and invulnerability allow many people to be saved. The convergence of the pair temporarily removes abilities and makes carriers vulnerable to `!E`.

## Civilizations

- `Civ[earth]` remains the only established civilization; Hancock and Mary are individual carriers, not a society. Public stories, helping people, and relationships change their place within `Civ[earth]` without forming a separate `Civ[superhuman]`.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is humanity's original environment, so `planet_earth` is assigned. Humans justify `biological`, while urban technology, transport, communications, and medicine justify `technological`.
- **Hancock and Mary.** Earth is their original environment, so both have `planet_earth`. Bleeding, healing, and mortality when close together justify `biological`; longevity and superpowers alone do not create `field`.

**Ontology terms.**

- `E[hancock]/Basis[planet_earth,biological]`
- `E[mary]/Basis[planet_earth,biological]`
- `Civ[earth]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** The world is limited primarily to `W`: superpowers change people's material conditions and interactions without a separate `D` or `M` contour, so no new interworld rule appears.

**→ Key question 2:** Hancock and Ray develop trust through honest feedback and joint actions, not through sharing the same nature. Hancock's responsibility emerges through interaction and the consequences of his actions; memory loss does not deprive him of the capacity for new `~U`.

**→ Key question 3:** Mary's retention requires her to end her intimacy, although the emotional bond continues. Long-term interaction involves choosing a safe distance.

**→ Key question 4:** Superpowers, mortality, and amnesia change a carrier's conditions but do not measure the identity or content of its `U`.

**→ Key question 5:** Weakening and regaining abilities are not movement through time; past decisions, relationships, and consequences of destruction persist.

**→ Key question 6:** `Civ[earth]` remains the only established civilization, while Hancock and Mary do not form `Civ[superhuman]`; individual carriers and their stories do not create a self-reproducing network.

**→ Key question 7:** `E[hancock]/Basis[planet_earth,biological]`; `E[mary]/Basis[planet_earth,biological]`; `Civ[earth]/Basis[planet_earth,biological,technological]`; individual beings' abilities define no new path for humanity, while sustainability depends on their responsible inclusion in society.

## Open questions

— none. Amnesia and force change are described as `~E` and `~U` without validation of the transfer of understanding. A new separate question is not required.
