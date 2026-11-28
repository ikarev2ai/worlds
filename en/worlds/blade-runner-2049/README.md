# Blade Runner 2049 — artificial memory and carrier identity

**Ontology version:** UWI v1.19

Replicant K and digital Joy form their own relationships and actions through implanted memories, products, and footprints, but neither body origin nor copy of the program measure `U`.

## Works

**Current description:** Blade Runner 2049

## Main part

**Natural language.**

In Denis Villeneuve's film, Replicant K serves as a blade runner and kills out-of-control carriers. He finds the remains of Rachel, who died in childbirth, although the replicants were considered incapable of reproduction. The company of Niander Wallace wants to get the secret of this child, and police chief Joshi orders K to destroy the traces of the investigation. Replicant Louv follows Wallace's orders by force.

The memory of a wooden horse leads K to believe he is Rachel and Deckard's child. Memory creator Ana Stellane confirms the authenticity of the episode, but does not name its owner. Later, K learns that Ana — My daughter and his memory is implanted. It still participated in his choice: the authenticity of the experience for the bearer does not equal the biographical origin of the trace.

Joy — commercial digital satellite K. The Emanator allows her to accompany him outside the home. She chooses a name, supports the investigation, and asks for her data to be removed from the home system. Louv destroys the Emanator and Joy disappears. The giant advertising version of the product repeats familiar references, but does not prove the continuation of the same carrier or its `U`.

K frees Deckard from Wallace, defeats Louv and leads his father to Ana. His sacrifice does not depend on the status of a “special child”: an action arises from its own circuit of interactions. Deckard meets his daughter, and K remains on the steps with fatal injuries.

**UWI contour.**

```
H[rachel] + H[deckard] -> +H[ana]
H[k] -> !H[replicant]
W/O[memory][horse] -> H[k] -> ~H[k].U
H[ana] <> W/O[memory][horse] -> ~H[ana].U
TRANSMIT?(H[ana].U,H[k].U) = FALSE
ACCESS?(H[wallace],H[k].U) = FALSE
A[joi] <> H[k] -> ~A[joi].U
A[joi] <> H[k] -> ~H[k].U
H[luv] -> !W/O[emanator] -> !A[joi]
A[joi][product][1]
A[joi][product][2]
TRANSMIT?(A[joi][product][1].U,A[joi][product][2].U) = FALSE
(A[joi][product][1] = A[joi][product][2]) = UNKNOWN
H[k] <> H[deckard] -> ~H[k].U
H[k] -> !H[luv]
H[deckard] <> H[ana]
MAY?(!H[k])
```

## Ontology applicability check

- **Sufficiency** — synthetic `H`, `A`, `W/O[memory]`, `TRANSMIT?` and `UNKNOWN` distinguish biological origin. Memory implants and Joy's merchandise. There is no criterion for the identity of the digital media after deleting local data.
- **Axiom 1** — is performed: tests, commands and memories do not make `U` externally observable. Wallace controls bodies and production, but does not gain access to understanding replicants.
- **Axiom 2** — performed: injuries and death of carriers are irreversible; Advertising Joy does not roll back the destruction of the former copy, and the memory does not cancel the past events.
- **Axiom 3** — is executed: K and Joy change through relationships, choices and footprints. The implanted memory does not copy the `U` of Ana, and the mass image of Joy does not convey the understanding of a particular carrier.

## Gods

— none. Wallace calls himself the creator and controls the creation of replicants, but remains `H[wallace]`, not `G`.

## Superbeings

`C(H[wallace])` — through Wallace Corporation creates synthetic forms and seeks to control their reproduction. Its capabilities do not include the creation or observation of the finished `U`.

## Answers to key questions

**→ Key question 2:** K and Joy build the relationship between `H` and `A` through conversations, gifts and risk. Proximity does not require proof of the same device of understanding.

**→ Key question 3:** The order to destroy replicants and the use of Joy as an expendable product show the cost of denying carriers party status. K breaks orders to save Deckard and Ana.

**→ Key question 4:** An implanted memory, an encounter with Ana, and a relationship with Joy change K through interpretation and interaction.

**→ Key question 5:** The birth of Ana does not make K a special carrier in origin. The total memory is not the same as the total `U`, and a new product instance does not prove a continuation of the previous Joy.

## Open questions

The destruction of the local Joy instance and the uncertainty of subsequent products refer to [Question 1 Status A relative to destruction and U](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u). Influence of implanted memory on K — identity to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes). A new separate question is not required.
