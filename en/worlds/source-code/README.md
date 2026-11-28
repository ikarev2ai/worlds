# Source Code — repeatable simulation and new branch

**Ontology version:** UWI v1.19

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
H[stevens] <> D/O[source_code] -> H[stevens][fentress]
S(W)[train]@t[0] -> S(W)[train]@t[1]
H[stevens][fentress] <> S(W)[train] -> ~H[stevens].U
REVERSIBLE?(~H[stevens].U@t[1],H[stevens].U@t[0]) = FALSE
!H[stevens][fentress] -> H[stevens]
ACCESS?(H[goodwin],H[stevens].U) = FALSE
TRANSMIT?(H[fentress].U,H[stevens][fentress].U) = FALSE
H[stevens][fentress] -> +W/O[message]
H[goodwin] -> !H[stevens][life_support]
H[stevens][fentress]@W[alternate]
W/O[message]@W[alternate] -> ~H[goodwin][alternate].U
REVERSIBLE?(W[alternate]@t[1],W@t[0]) = FALSE
```

## Ontology applicability check

- **Sufficiency** — `S(W)`, `W[alternate]`, `D/O`, `~U` and `!H` distinguish between session repetition retention of experience, death of the body and continuation of the branch. The transition from memory reconstruction to an independent world and Stevens’ identity with the Fentress body carrier are not formalized.
- **Axiom 1** — performed: Goodwin observes physiological data and receives messages, but does not compare understanding. The message at the end becomes a trail, not a `U`. transfer.
- **Axiom 2 (load)** — restarting the reconstruction does not roll back Stevens' understanding. The final branch does not restore the dead occupants of the original `W` or reverse the death of Stevens' body.
- **Axiom 3** — is executed: Stevens' understanding changes through repeated interactions and traces. Fentress's body and memory set the contour conditions, but do not transmit the finished `U`.

## Gods

— none. Rutledge creates and explains the program, but remains the man inside. `W`Not the ultimate foundation of the world.

## Superbeings

`C(H[stevens])` — Through Source Code, Stevens acts within the reconstructed past and creates the conditions for the continuation of the alternative branch. The ability depends on `D/O` and does not make it available to operators.

## Answers to key questions

**→ Key question 1:** digital circuit connects the laboratory, train reconstruction and alternative branch `W`; The message becomes a trail between the states of the world.

**→ Key question 3:** Preventing a second explosion requires preserving the host and giving it the right to complete the suffering. Using Stevens as a resource without consent creates a separate conflict.

**→ Key question 4:** Repeated interactions change Stevens through experience, and body or memory transfer is not `U`. transmission.

**→ Key question 5:** Stevens in Fentress' body does not prove the identity of two carriers; The new branch contains its own Goodwin and passengers, not restored copies of them. `U` from the original world.

**→ Key question 6:** session reset, memory retention, and branch appearance distinguish between reversible reconstruction and irreversible baseline time.

## Open questions

The session loop, the `~H[stevens].U` saving and the final extension of the independent branch refer to [Question 3 "Basic Time Loops"](../../ontology/questions.md#question-3-base-time-loops-wt). Using Fentress's body and memory without transferring it `U` — to [Question 13 "Change of Understanding When a Body Changes"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes). A new separate question is not required.
