# Source Code — repeatable simulation and new branch

**Ontology version:** UWI v1.26

Colter Stevens repeatedly enters the reconstructed eight minutes of a train passenger's life, but discovers within the repeatable circuit a distinct branch of the world, not just a record of the past.

## Works

**Current description:** Source Code

## Main part

**Natural language.**

In the Duncan Jones film, pilot Colter Stevens is on life support after being seriously injured. Source Code connects him to the last eight minutes of the memory of the deceased Sean Fentress. On the train, Stevens is perceived as Fentress' body and must find terrorist Derek Frost before a second explosion in Chicago. Captain Goodwin and Rutledge operate the sessions but do not have direct access to `H[stevens].U`.

Each session begins with a single carriage condition, but Stevens retains the experience of previous attempts. He changes the actions of passengers, finds a bomb and weapons, learns about his own body and dies inside the circuit several times. The death of a seance avatar does not destroy the host in the laboratory, but the experience irreversibly changes his understanding. Explaining a program as a memory trace does not exhaust the observed freedom of action.

In the final session, Stevens neutralizes Frost, rescues passengers, says goodbye to his father and asks Goodwin to turn off life support after eight minutes. In the original world, his body dies, and information about Frost helps prevent the next terrorist attack. Inside the circuit, time continues: Stevens remains in Fentress' body, and Goodwin receives his message about the program's future capabilities. This is not a rollback of the original `W`, but a new branch with independent carriers.

**UWI contour.**

```
M[source_code]
H[stevens] <> D/O[source_code] -> H[stevens][fentress]
S(W)[train]@t[0] -> S(W)[train]@t[1]
H[stevens][fentress] <> S(W)[train] -> ~H[stevens].U
REVERSIBLE?(W/H[stevens].U@t[1],W/H[stevens].U@t[0]) = FALSE
!H[stevens][fentress] -> H[stevens]
ACCESS?(H[goodwin],H[stevens].U) = FALSE
TRANSMIT?(H[fentress].U,H[stevens][fentress].U) = FALSE
H[stevens][fentress] -> +W/O[message]
H[goodwin] -> !H[stevens][life_support]
H[stevens][fentress]@W[alternate]
W/O[message]@W[alternate] -> ~H[goodwin][alternate].U
REVERSIBLE?(W[alternate]@t[1],W@t[0]) = FALSE
S(W)[source_code]@t[0] -> +W[source_branch]@t[1] -> +Civ[source_branch]
Civ[earth]/Basis[planet_earth,biological,technological]
Civ[source_branch]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — `S(W)`, `W[alternate]`, `D/O`, `~U` and `!H` distinguish between session repetition retention of experience, death of the body and continuation of the branch. The transition from memory reconstruction to an independent world and Stevens’ identity with the Fentress body carrier are not formalized.
- **Axiom 1** — performed: Goodwin observes physiological data and receives messages, but does not compare understanding. The message at the end becomes a trail, not a `U`. transfer.
- **Axiom 2 (load)** — restarting the reconstruction does not roll back Stevens' understanding. The final branch does not restore the dead occupants of the original `W` or reverse the death of Stevens' body.
- **Axiom 3** — is executed: Stevens' understanding changes through repeated interactions and traces. Fentress's body and memory set the contour conditions, but do not transmit the finished `U`.
- **Axiom 4** — satisfied: natural and digital contours interact through subjects, objects, and traces; this does not imply interaction between every pair of worlds.

## Gods

— none. Rutledge creates and explains the program, but remains the man inside. `W`Not the ultimate foundation of the world.

## Superbeings

`C(H[stevens])` — Through Source Code, Stevens acts within the reconstructed past and creates the conditions for the continuation of the alternative branch. The ability depends on `D/O` and does not make it available to operators.

## Civilizations

- `Civ[earth]` uses the Source Code program to prevent a terrorist attack, while a stable alternative branch may develop its own `Civ[source_branch]`. The repeatable train reconstructions are not a civilization in themselves; preserving Stevens's experience does not roll back the original world.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is the original environment of humans and the laboratory, so `planet_earth` is assigned. Humans justify `biological`, while Rutledge's laboratory, Stevens's life support, and the memory-reconstruction program justify `technological`.
- **`Civ[source_branch]`.** The alternative branch reproduces the earthly environment and has `planet_earth`. Biological passengers justify `biological`, while the train's and communications' technical means justify `technological`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`
- `Civ[source_branch]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** digital circuit connects the laboratory, train reconstruction and alternative branch `W`; The message becomes a trail between the states of the world.

**→ Key question 2:** Repeated interactions change Stevens through experienced events, while transferring a body or memory is not a transfer of `U`.

**→ Key question 3:** Preventing a second explosion requires preserving the host and giving it the right to complete the suffering. Using Stevens as a resource without consent creates a separate conflict.

**→ Key question 4:** Stevens in Fentress's body does not prove identity between the two carriers; the new branch contains its own Goodwin and passengers, not restored copies of their `U` from the original world.

**→ Key question 5:** Resetting the session, preserving memory, and the emergence of a branch distinguish reversible reconstruction from irreversible base time.

**→ Key question 6:** `Civ[earth]` uses the program to prevent a terrorist attack, while a stable alternative branch may develop `Civ[source_branch]`; the repeatable train reconstructions are not a civilization in themselves.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; `Civ[source_branch]/Basis[planet_earth,biological,technological]`; technically repeating the scenario expands the possibility of rescue but undoes neither the original world's irreversibility nor Stevens's experienced history.

## Open questions

The session loop, the `~H[stevens].U` saving and the final extension of the independent branch refer to [Question 3 "Basic Time Loops"](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the 'Open questions' section. Using Fentress's body and memory without transferring it `U` — to [Question 13 "Change of Understanding When a Body Changes"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes) in the 'Open questions' section. A new separate question is not required.
