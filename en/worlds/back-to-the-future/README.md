# Back to the Future (trilogy) — The Changing History and Memory of Travelers

**Ontology version:** UWI v1.19

Three films about Marty McFly and Doc Brown show a world where the transfer of media and traces over time changes entire biographies and branches of history, and travelers retain their own understanding of past events.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Back to the Future | Robert Zemeckis Bob Gale | [`back-to-the-future.md`](works/back-to-the-future.md) | UWI v1.19 | Interference with parental acquaintance and the changed 1985 |
| Back to the Future Part II | Robert Zemeckis Bob Gale | [`back-to-the-future-part-ii.md`](works/back-to-the-future-part-ii.md) | UWI v1.19 | Biff's Almanac, Alternative 1985 and revisit 1955 |
| Back to the Future Part III | Robert Zemeckis Bob Gale | [`back-to-the-future-part-iii.md`](works/back-to-the-future-part-iii.md) | UWI v1.19 | Letter from 1885 Doc's rescue and an uncertain future |

## Main part

**Natural language.**

In the first film, DeLorean transports Marty from 1985 to 1955. Marty interferes with the acquaintance of George and Lorraine, causing his future family to disappear from the photo, and then his own hand disappears. Restoring the relationship of his parents, he changes the understanding of George: he confronts Biff and becomes a confident person. Returning, Marty finds a family with a different biography, but retains the memory of his former life. Marty's letter saves Doc from death, although the warning itself refers to an already changed contour of events.

In the second film, the journey to 2015 must prevent the destruction of the Marty family. The sports almanac becomes a trace of the future, which the elderly Biff transmits to his young version in 1955. An alternate year emerges in 1985 with the Biff dictatorship, the death of George and the suffering of Lorraine. Marty and Doc re-enter 1955 and act alongside their previous visits. The destruction of the almanac restores the previous branch in newspapers and photographs, but does not turn the incident into a reversible simulation. Lightning sends Doc to 1885, and his letter from the past reaches Marty in 1955.

In the third film, Doc's tombstone — Trace of the branch in which Buford Tannen killed him. Marty arrives in 1885 and helps undo this death. Doc also rescues Clara Clayton and stays with her in the past. Returning Marty gives up the race with Needles and changes the terms of his own future. The dismissal fax is cleared, the destroyed DeLorean replaces the new Doc time machine, and the final "future is not yet written" refers to the availability of new branches, not the reversibility of the experience.

Photos, newspapers, tombstone and fax — changing traces of the state of the world. They do not measure `U` and do not prove the disappearance or identity of carriers. Nor does the trilogy provide a uniform rate of change: the gradual disappearance of the family. Biff's return to 2015 and the subsequent alternate 1985 remain different manifestations of an uncertain time model.

**UWI contour.**

```
H[marty]@t[1985] -> H[marty]@t[1955]
H[marty] <> H[george] -> ~H[george].U
H[marty] <> H[lorraine] -> ~H[lorraine].U
W@t[1985][original] -> W@t[1985][changed]
REVERSIBLE?(W@t[1985][changed],W@t[1985][original]) = FALSE
H[biff][old]@t[2015] -> H[biff][old]@t[1955]
W/O[almanac]@t[2015] -> W/O[almanac]@t[1955]
H[biff][old] <> H[biff][young] -> ~H[biff][young].U
W/O[almanac]@t[1955] -> W@t[1985][alternate]
!H[george]@t[1973][alternate]
H[marty] -> !W/O[almanac]
W@t[1985][alternate] -> W@t[1985][restored]
H[marty]@t[1955][visit_1]
H[marty]@t[1955][visit_2]
H[doc]@t[1955] -> H[doc]@t[1885]
W/O[letter]@t[1885] -> W/O[letter]@t[1955]
W/O[letter] -> H[marty]@t[1885]
H[marty] <> H[doc] -> MAY?(!H[doc]@t[1885][saved]) = FALSE
H[doc] <> H[clara] -> MAY?(!H[clara]@t[1885][saved]) = FALSE
H[marty]@t[1885] -> H[marty]@t[1985]
!W/O[delorean]
H[marty] <> H[needles] -> ~H[marty].U
~W/O[fax]
```

## Ontology applicability check

- **Sufficiency** — `W@t`, traces `O`, Changes `~` and destruction `!` express the branching of history and its observable features. There is a lack of a rule that determines the speed of rewriting tracks and the world, as well as a criterion for the coexistence of personal sequences of one carrier in one `W@t`.
- **Axiom 1** — is performed: changes in someone else's life are known through actions and traces, but not through external comparison `U`; The vanishing photograph is not a measurement of understanding or media.
- **Axiom 2 (load)** — base `W@t` receives new branches after transferring carriers and objects back. It's not `S(W)`: Marty's experiences persist in his understanding, and George's death remains a real alternate branch event.
- **Axiom 3** — is performed for media: the understanding of George, Biff, Marty and Doc changes through interactions and tracks. Saving the memory of travelers when changing a branch does not require transferring or copying someone else's `U`, but loads the base time model.

## Gods

— none. Doc's ability to change history through a time machine does not make him the ultimate foundation of the world or `G`.

## Superbeings

`C(H[doc])` — Dock via DeLorean and locomotive moves media and objects along `W@t`, changing the development of the whole world. The ability depends on `W/O`; It does not reveal someone else's `U` and does not make the consequences reversible.

## Answers to key questions

**→ Key question 1:** The transfer of carriers and traces connects different states `W@t`; Local interaction can change the subsequent state of the whole world.

**→ Key question 2:** Marty and Doc's collaboration continues through different ages and personal sequences. Trust arises from actions, letters and warnings, not access to `U`.

**→ Key question 3:** alternative 1985 shows the price of changing history for dissenting media: Biff's power rests on `!H[george]` and Lorraine's coercion. Rescuing Doc and Clara requires preventing `!H`, not reversing their previous experiences.

**→ Key question 4:** George's action, Doc's warnings and Marty's refusal to race change understanding through interaction. The future changes with the new behavior of the host.

**→ Key question 5:** Different 1955 visits distinguish between the personal fortunes of one Marty and Doc. Alternative family biographies do not provide an external criterion for their identity. `U`.

**→ Key question 6:** almanacs, writing and tombstones create loops and branches of base time, and updating tracks is not equivalent to reversible rollback `S(W)`.

## Open questions

Marty's transfer, Doca, Biffa, DeLorean and the almanac back at `W@t` preservation of the memory of travelers when changing their biographies, The repeated visit of one year and the uncertain rate of renewal of the world load the base time model. Refers to [Question 3 "Hinges of base time"](../../ontology/questions.md#question-3-base-time-loops-wt) section "Open questions"; A new separate question is not required.
