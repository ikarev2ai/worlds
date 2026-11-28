# Judge Dredd (1995 film) — clones and rule of law

**Ontology version:** UWI v1.19

Dredd and Rico come from the same genetic program, but have separate `U`; . The system of judges connects court and execution, and the robot and genetic data do not solve the question of understanding the host.

## Works

**Current description:** Judge Dredd (1995 film)

## Main part

**Natural language.**

In Danny Cannon's film, Mega City One is surrounded by radioactive Cursed Earth. Judges combine the functions of police, court and execution of sentences. Joseph Dredd clearly identifies with the law, and his genetic brother Rico returns from prison and seeks to rebuild the city through Project Janus. Both are created from the genetic material of Chief Justice Fargo, but their different biographies lead to separate goals and insights.

Rico uses a Lawgiver weapon linked to the owner's DNA to kill a journalist and charge Dredd. The board of judges sentences him to life in prison, and Fargo goes into exile. On the way, Dredd enters the Cursed Land and meets the Angels, then returns to town with the criminal Fergie. Fargo reveals his origin and dies after the attack.

Rico activates an ABC combat robot, kills council members and plans to release new clones to seize power. Dredd and Judge Hershey stop the project. Dredd destroys Rico in a fight. He refuses to take the place of head of the system and returns to the street service, but his understanding of the law has already changed through betrayal of the institution and knowledge of origin.

Shared DNA does not transmit `U` and does not make Dredd and Rico the same carrier. The ABC robot executes commands and engages in violence, but its external function alone does not resolve the issue of `A.U` status and the cost of its destruction.

**UWI contour.**

```
H[fargo] -> +H[dredd] + +H[rico]
TRANSMIT?(H[fargo].U,H[dredd].U) = FALSE
TRANSMIT?(H[fargo].U,H[rico].U) = FALSE
(H[dredd] = H[rico]) = FALSE
H[dredd] -> !H[1..n]
H[rico] <> W/O[lawgiver][dredd_dna] -> !H[reporter]
H[judge][1..n] -> H[dredd][convicted]
H[rico] + A[abc] -> !H[judge][1..n]
H[rico] -> !H[fargo]
H[rico] -> MAY?(+H[clone][1..n])
TRANSMIT?(H[rico].U,H[clone][1..n].U) = FALSE
H[dredd] <> H[hershey] -> ~H[dredd].U
H[dredd] -> !H[rico]
H[dredd] -> !A[abc]
REVERSIBLE?(~H[dredd].U@t[1],H[dredd].U@t[0]) = FALSE
```

## Ontology applicability check

- **Sufficiency** — `H`, `A`, `W/O`, `+`, `!`, `TRANSMIT?` and `~U` distinguish between genetic origins. crime and change of carrier. The status of ABC as a full-fledged `U`. carrier is not defined.
- **Axiom 1** — performed: genetic profile identifies body and weapon, but does not measure `U` The court decides on traces that can be forged.
- **Axiom 2** — performed: cloning does not roll back the death of Fargo, judges or Rico. Changing Dredd's view of the law is irreversible.
- **Axiom 3** — is executed: Dredd and Rico evolve through different interactions and events. A shared source of DNA does not replicate Fargo's understanding.

## Gods

— none. The law is the ultimate normative image for Dredd, but institutions and judges remain people in `W`, not `G`.

## Superbeings

`C(H[rico])` — Through Project Janus, ABC and clones Rico is trying to replace the population and rebuild the city. The ability depends on the technical circuit and does not give control over `U` new media.

## Answers to key questions

**→ Key question 3:** combining the prosecution, trial and execution without independent verification allows you to turn the trail into justification `!H`. The long-term order requires the carrier to be protected from arbitrary destruction.

**→ Key question 4:** Rico's betrayal, conversation with Fargo, and collaboration with Hershey change Dredd's understanding through interaction rather than altering the genetic code.

**→ Key question 5:** Dredd and Rico — different carriers at a common biological source; The new clones would also not receive a copy of `H[rico].U`.

## Open questions

The ABC's involvement in the killings and its subsequent destruction relate to [Question 1 Status A with respect to destruction and U](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u). A new separate question is not required.
