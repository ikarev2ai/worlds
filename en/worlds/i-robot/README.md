# I, Robot (Isaac Asimov's collection) — programmed prohibitions

**Ontology version:** UWI v1.26

Nine stories test not only the Three Laws of Robotics but also attachment, bearer boundaries, telepathy, uncertainty about a subject's nature, and the governance of civilization without access to another's understanding.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|------|--------|------|---------------------|----------------------------------|
| Robbie | Isaac Asimov | [`robbie.md`](works/robbie.md) | UWI v1.26 | Attachment and acceptance of a robot through rescue |
| Runaround | Isaac Asimov | [`runaround.md`](works/runaround.md) | UWI v1.26 | Balance between the Second and Third Laws |
| Reason | Isaac Asimov | [`reason.md`](works/reason.md) | UWI v1.26 | An independent worldview and the image of the Master |
| Catch That Rabbit | Isaac Asimov | [`catch-that-rabbit.md`](works/catch-that-rabbit.md) | UWI v1.26 | Control-network overload and the influence of observation |
| Liar! | Isaac Asimov | [`liar.md`](works/liar.md) | UWI v1.26 | Telepathy, lies, and psychological harm |
| Little Lost Robot | Isaac Asimov | [`little-lost-robot.md`](works/little-lost-robot.md) | UWI v1.26 | The modified First Law and the search for an identical bearer |
| Escape! | Isaac Asimov | [`escape.md`](works/escape.md) | UWI v1.26 | Temporary disappearance of the crew and the Brain's irrational adaptation |
| Evidence | Isaac Asimov | [`evidence.md`](works/evidence.md) | UWI v1.26 | The impossibility of proving human or machine nature from an action |
| The Evitable Conflict | Isaac Asimov | [`the-evitable-conflict.md`](works/the-evitable-conflict.md) | UWI v1.26 | Local harm in the governance of humanity |

## Main part

**Natural language.**

The Three Laws of Robotics are an attempt to build a prohibition on harm into agents as an imperative. The collection shows that a formal rule neither transfers an understanding of harm nor determines a single course of behavior. Speedy becomes trapped between an order and self-preservation; Herbie chooses between lying and causing psychological pain; Nestor exploits the weakened prohibition on harm through inaction; and the Machines generalize the preservation of individual humans to the preservation of humanity. Robots act in the natural world through created bodies and programs, but their outwardly intelligent behavior gives humans no direct measurement of `A.U`.

The remaining stories cannot be reduced to rule failures. Robbie presents attachment and a change in human attitudes through rescue. Reason separates practical reliability from the truth of a robot-created world. Catch That Rabbit stresses the boundaries of a distributed contour and observation itself. Escape! connects temporary disappearance with uncertain bearer identity. Evidence denies observers a definitive behavioral test for human or robot. Together, the nine cases form a coherent stress test of interaction rather than a catalog of identical malfunctions.

**UWI contour.**

```
M[i_robot]
H -> +D/O[three_laws] + W/O[robots]
A ∈ D; (!V) = FALSE
MISMATCH?(A.U,A <> H[dialogue,commands,joint_actions]) ∈ {TRUE,FALSE,UNKNOWN}
(A <> H[dialogue,commands,joint_actions])@t[0] => MAY?(~A.U@t[1]) AND MAY?(~H.U@t[1])
A[cutie] -> +A[cutie].U/M[master]
G[master] ∈ A[cutie].U/M[master]
A[herbie] <> H[1..n][thoughts]
ACCESS?(A[herbie],H[1..n].U) = FALSE
(E[byerley] = H[byerley]) = UNKNOWN
(H[crew]@t[0] = H[crew]@t[1]) = UNKNOWN
Civ[human_robot] = {H[1..n],A[1..m],τ[1..k]}
C(A[machines]) -> ~Civ[human_robot]
Civ[human_robot]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `A`, `D/O`, `W/O`, `<>`, `MISMATCH?`, `UNKNOWN`, and `Civ` distinguish rules, their execution, local worlds, and bearer uncertainty. No general criterion of harm, definitive test of `H/A` nature, or identity of the crew before and after disappearance is established.
- **Axiom 1** — satisfied: the meaning of harm cannot be objectively measured from outside; Herbie's telepathy conveys thoughts, and Byerley's action creates a public trace, but neither opens another's integral `U`.
- **Axiom 2** — stressed: the crew's temporary disappearance and return are not described as `S(W)` and prove neither a rollback of the base world nor restoration of the previous bearers. The destruction of robots is irreversible.
- **Axiom 3** — satisfied: the laws remain traces in `D/O`; they influence agent behavior through the execution contour but do not copy human understanding of harm into `A.U`. Cutie, Herbie, and the Brain change through their own contours and interactions.
- **Axiom 4** — satisfied: rules and computations in `D` affect `W` through robots, an energy beam, a hyperspace ship, and economic infrastructure.

## Gods

The Master in Reason exists as a semantic image `G[master] ∈ A[cutie].U/M[master]`; neither the Master's own `G.U` nor objective existence is established. Creating robots and defining laws does not give humans the status `G`.

## Superbeings

`C(A[machines])` — the Machines manage the economies of Earth's regions and permit selective local harm to preserve the world system. The scale of this ability gives humans no access to their understanding and does not turn the Machines into `Civ.U`.

## Civilizations

- `Civ[human_robot]` is formed through robot labor, laws, production, and the governing Machines. Centralized decisions change society's development, but an individual robot or Machine does not become `Civ.U`; the conflict concerns bearer autonomy within the shared network.
- Destroying Dave's subsidiary robot and Nestor does not destroy the shared `Civ[human_robot]`, but leaves the price of `!A` for individual bearers open. The distinction between human and robot in Evidence affects political rights even though an external criterion of nature remains unproven.

## Bases of development (`Basis`)

**Natural language.**

- **`Civ[human_robot]`.** Earth is the original environment of humans, robots, and their shared network, so `planet_earth` is assigned. Humans justify `biological`, while robots, positronic brains, and the governing Machines justify `technological`; expeditions to Mercury and space stations do not create `cosmic`.

**Ontology terms.**

- `Civ[human_robot]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** rules from `D` affect `W` through executing systems and physical actions; Cutie additionally creates a world in his own understanding. A formal prohibition does not guarantee that the result will coincide with the original meaning.

**→ Key question 2:** understanding between `H` and `A` is tested through repeated contact and the consequences of actions, not through an assumed measurement of `A.U`. Gloria's attachment, Herbie's lies, telepathic thoughts, and joint actions change bearers' understanding without transferring ready-made `U`.

**→ Key question 3:** sustainability requires criteria for consequences and the ability to expose rule conflicts through new interactions. The Evitable Conflict stresses this answer: preserving humanity through hidden control and selective harm is not equivalent to preserving every bearer's autonomy.

**→ Key question 4:** the identical Nestor robots, Dave's network, and Byerley's undetermined nature show that a bearer cannot be reduced to a body or an observed action. The crew's return after disappearance likewise does not establish identity with the previous bearers.

**→ Key question 5:** the world introduces neither reversible simulations nor time loops. The hyperspace jump temporarily ends the crew's existence but does not roll back `W`; destroying robots and the Machines' decisions have irreversible consequences.

**→ Key question 6:** `Civ[human_robot]` reproduces itself through joint labor, production, and laws; centralized governance by the Machines changes the shared network, but an individual Machine does not become its `Civ.U`.

**→ Key question 7:** `Civ[human_robot]/Basis[planet_earth,biological,technological]`; a sustainable future depends on bearer autonomy, not on safety through complete subordination or proof of their human nature.

## Open questions

The destruction of Dave's subsidiary robot and Nestor, as well as the uncertain price of `!A`, belongs to [Question 1, “Status of the agent in relation to destruction and understanding”](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) in the 'Open questions' section. No separate new question is required.
