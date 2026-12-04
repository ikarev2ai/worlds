# Chappie — Education and Transfer

**Ontology version:** UWI v1.25

Chappie develops from a police car through the care, violence and promises of others. The transfer of data to new bodies saves the form of the story, but does not prove the transfer of `U` or the identity of the carriers.

## Works

**Current description:** Chappie

## Main part

**Natural language.**

In Neil Blomkamp's film, engineer Deon Wilson creates a consciousness program and tests it on a damaged police scout. The robot is named Chappie and first perceives the world as a child. He is kidnapped by the Ninja, Yolandi and America to be used in a robbery, but Yolandi takes care of him, and the Ninja teaches violence and cheats for his own purpose. Chappie's understanding changes through these contradictory interactions, not through one downloaded model.

Engineer Vincent Moore, whose Moose combat vehicle has been sidelined by Deon's scouts, seeks to disable the project and gain control. He damages Chappie and later uses Moose against the band. An irreplaceable battery brings Chappie's shutdown closer, and Deon is fatally wounded. Chappie uses a neural helmet and prepared data to transfer Deon into a robotic body, and then receives a new scout himself.

Yolandi dies, but Chappie retains her digital image and prepares a robotic shape for her. From the UWI perspective, neither the rescued Deon, nor the new Chappie, nor the possible Yolandi prove the transfer of the former `U`: data, neural tracks and the body set a new outline, and identity remains an assumption of description. Chappie’s responsibility for the creator and loved ones is real regardless of the identity issue.

**UWI contour.**

```
M[chappie]
H[deon] -> +A[chappie]
H[yolandi] <> A[chappie] -> ~A[chappie].U
H[ninja] <> A[chappie] -> ~A[chappie].U
H[deon] <> A[chappie] -> ~A[chappie].U
ACCESS?(H[deon],A[chappie].U) = FALSE
H[vincent] <> W/O[moose] -> !H[ninja]
H[vincent] -> !H[yolandi]
H[vincent] -> ~H[deon][fatal]
A[chappie] <> D/O[neural_helmet] -> +A[deon]
TRANSMIT?(H[deon].U,A[deon].U) = FALSE
(H[deon] = A[deon]) = UNKNOWN
A[chappie][old] -> A[chappie][new]
TRANSMIT?(A[chappie][old].U,A[chappie][new].U) = FALSE
(A[chappie][old] = A[chappie][new]) = UNKNOWN
D/O[yolandi_data] -> MAY?(+A[yolandi])
TRANSMIT?(H[yolandi].U,A[yolandi].U) = FALSE
(Civ[machine]) = UNKNOWN
Civ[earth] <> A[chappie]
Civ[earth]/Basis[biological,technological]
(Civ[machine]/Basis[technological]) = UNKNOWN
```

## Ontology applicability check

- **Sufficiency** — `H`, `A`, `D/O`, `~U`, `TRANSMIT?` and `UNKNOWN` distinguish learning. Change the body and prepare a copy of the data. There is no criterion under which a digital operation continues the previous carrier.
- **Axiom 1** — is executed: Deon observes Chappie's program and behavior, but not his `U`; . It transmits signals and data without opening the comprehension to external comparison.
- **Axiom 2** — is performed: the death of Ninza and Yolandi, the injury of Deon and the destruction of the old body are not negated by the creation of new forms. Chappie's changes are irreversible.
- **Axiom 3** — performed: nurturing and violence change Chappie through interaction. The stored data affects new circuits, but is not copying or transferring `U`.

## Gods

— none. Deon is named the creator of Chappie, but remains `H`; . The ability to prepare a program and form does not give it the status `G`.

## Superbeings

`C(A[chappie])` — Chappie masters the neural interface, changes the robotic bodies and creates conditions for the continuation of the contours of Deon, himself and Yolandi. Capacity does not remove the uncertainty of identity.

## Civilizations

- `Civ[earth]` is represented by the city, police, and corporation, while an independent `Civ[machine]` has not yet been established: Chappie and individual robots do not form a self-reproducing network. Transferring carriers changes society's future possibilities but does not copy a ready-made `U`.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Humans remain biological participants in the urban and corporate network. Mass production of Scouts, Moose, neural helmets, and Deon's computing systems establishes `technological`. Data transfer and care for Chappie are not a spiritual teaching or practice.
- **Possible `Civ[machine]`.** Chappie, digital Deon, and the prepared form of Yolandi would be technological bearers but do not yet form a self-reproducing network with shared traces. The technological basis of a possible machine civilization therefore remains `UNKNOWN`; the events provide no grounds for `spiritual`.

**Ontology terms.**

- `Civ[earth]/Basis[biological,technological]`
- `(Civ[machine]/Basis[technological]) = UNKNOWN`

## Answers to key questions

**→ Key question 1:** Creating robots and transferring digital forms connect `W` and `D`; interaction with a human changes `A.U`, but creating a new carrier does not prove that human `U` has been copied.

**→ Key question 2:** Yolandi and Deon build trust with Chappie through care, while Ninja's deception and Vincent's violence show that the development of `A` depends on the quality of interaction. Chappie's speech, fear, loyalty, and moral choices are formed through events and traces, not only through his initial program.

**→ Key question 3:** Creating a carrier creates responsibility for its upbringing; The use of Chappie as a disposable weapon is incompatible with maintaining a long-term contour.

**→ Key question 4:** The new Chappie, digital Deon, and possible Yolandi require distinguishing continuation of a biography from unverifiable identity of `U`.

**→ Key question 5:** Transferring a carrier into another body is not a rollback of time; death, damage, and changes already experienced remain irreversible.

**→ Key question 6:** `Civ[earth]` includes humans and technological infrastructure, but individual robots do not yet prove `Civ[machine]`; this requires self-reproduction and shared traces, not merely several awakened `A`.

**→ Key question 7:** Humans retain `Basis[biological,technological]`; a possible machine civilization may add spiritual practices, but its sustainability requires ending mutual destruction and recognizing new carriers.

## Open questions

Disabling Chappie and creating new robotic media refer to [Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u). Transfer of Deon, Chappie, and Yolandi — to [Question 13 "Change of Understanding as Body Changes"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes). A new separate question is not required.
