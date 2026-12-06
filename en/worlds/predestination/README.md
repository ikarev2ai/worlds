# Predestination — closed biography of one carrier

**Ontology version:** UWI v1.26

The Temporary Bureau closes the birth, recruitment and crimes of one person: Jane, John, the agent and the Bomber are states of the same carrier, coexisting in different parts of his personal sequence.

## Works

**Current description:** Predestination

## Main part

**Natural language.**

Michael and Peter Spearig's 2014 film, based on Robert Heinlein's short story "You're All Zombies," is described as a self-continuity. An agent of the Provisional Bureau hunts for a bomber who commits terrorist attacks in different eras. In 1975, an agent suffered burns while trying to defuse a bomb. The unknown helps him activate the field kit and escape in time. The reconstructive surgery changes his face and voice. He later worked as a bartender in 1970 and listened to the story of writer John.

John reveals that he began life as Jane: she was left as an infant at an orphanage in 1945. She grew up, was selected by Robertson for a program that concealed the search for candidates for the Provisional Bureau, but did not complete training. In 1963, Jane met an unknown man and gave birth to a daughter. Complications during childbirth revealed her intersexuality; After being unable to preserve the female reproductive organs, she underwent surgery and went on to live as John. The newborn was abducted from the hospital.

The bartender asks John to kill the man who ruined his life and takes him to 1963. There, John realizes that he is the unknown man himself, and enters into a relationship with Jane. At this point, two states of one carrier coexist in one `W@t[1963]`; Their relationships and physical contact are acceptable and not destructive. A bartender abducts Jane and John's child and takes him back to 1945. He then takes John to 1985 and recruits him to the Interim Bureau. The same carrier becomes an agent, and after burns and surgery — A bartender who organizes his own past.

The loop is not just about birth. Back in 1975, a bartender helps his burnt condition evacuate. After his retirement, his field kit does not turn off, and Robertson's information leads him to the Bomber, who turns out to be his future state. The bomber claims that the explosions prevented even greater disasters, and suggests not killing him to break the cycle. The agent's still shooting. Killing a future state does not show a way out of the loop and does not prove that a younger agent will not become a new Bomber.

The film sets the identity of Jane, John, agent, bartender, and bomber in a plot rather than an external dimension. `U`. Changes in body, age, name, and social role do not create separate copies of understanding. The interaction of the carrier’s states with itself changes his future life through events and traces, but does not open direct access to his own past or future. `U`.

**UWI contour.**

```
M[predestination]
H[doe][baby] = H[doe][jane]
H[doe][jane] = H[doe][john]
H[doe][john] = H[doe][agent]
H[doe][agent] = H[doe][barkeep]
H[doe][barkeep] = H[doe][bomber]
H[doe][baby]@t[1945] -> H[doe][jane]@t[1963]
H[doe][john]@t[1970] -> H[doe][john]@t[1963]
H[doe][barkeep]@t[1970] -> H[doe][barkeep]@t[1963]
H[doe][jane]@t[1963]
H[doe][john]@t[1963]
(H[doe][jane] <> H[doe][john])@t[1963] -> +H[doe][baby]@t[1964]
H[doe][barkeep] <> H[doe][baby]@t[1964]
H[doe][baby]@t[1964] -> H[doe][baby]@t[1945]
H[doe][barkeep] <> H[doe][john] -> H[doe][john]@t[1985]
H[doe][john]@t[1985] -> H[doe][agent]
H[doe][agent][burned]@t[1975]
H[doe][barkeep][helper]@t[1975]
(H[doe][barkeep][helper] <> H[doe][agent][burned])@t[1975]
(H[doe][agent] <> H[doe][bomber])@t[1975] -> !H[doe][bomber]
(H[doe][agent]@t[1975] -> H[doe][bomber]) = UNKNOWN
ACCESS?(H[doe][agent],H[doe][jane].U) = FALSE
TRANSMIT?(H[doe][jane].U,H[doe][john].U) = FALSE
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
REVERSIBLE?(W/H[doe].U@t[1],W/H[doe].U@t[0]) = FALSE
W/O[time_agency] -> ~Civ[earth]
Civ[earth]@t[0] -> Civ[earth]@t[1]
Civ[earth]/Basis[planet_earth,biological,technological]
```

## Ontology applicability check

- **Sufficiency** — refinements `H[doe]`, `@t`, `<>`, `+`, `!`, `ACCESS?`, `TRANSMIT?` and `REVERSIBLE?` express the identity of states. birth loop and local destruction of the future state. The separate coordinate of the personal sequence, the causal origin of the circuit without an external first event and the condition under which the murder of a future state breaks or maintains the loop are not formalized.
- **Axiom 1** — is executed: Robertson and the Temporary Bureau manage the circumstances of the medium, but do not observe it `U`. Jane's encounter with John and the agent's encounter with the Bomber do not provide direct access to an understanding of the other state.
- **Axiom 2 (load)** — backward transitions on `W@t` create a closed causal sequence, but not a rollback of the world. Jane and John's experiences are irreversible. Destroying the bomber's condition does not restore the victims of the explosions and does not cancel the agent's biography.
- **Axiom 3** — is performed: the understanding of the host changes through relationships, loss, recruitment and encounters with one's own states. Operations and time travel do not copy or transmit `U`, but the loop leaves open the question of the external origin of its contour.
- **Axiom 4** — no individual case is shown: the description does not assert interaction between every pair of worlds; the axiom states the existence of such a contour within `Uni`.

## Gods

— none. Robertson organizes the events of the agent's biography, but remains `H[robertson]` inside `W`; His premonition and influence do not make him `G`.

## Superbeings

- `C(H[doe])` — through the field kit, the agent moves his own states and the child along `W@t`, participates in the creation and destruction of the events of his biography. The ability depends on `W/O[field_kit]` and does not open `U`.
- `C(H[robertson])` — Robertson directs the recruitment and closes the outline of the agent's birth through the Interim Bureau. The organization of someone else’s history is not an access to someone else’s understanding.

## Civilizations

- `Civ[earth]` persists through institutions and the Temporal Bureau, whose interventions reproduce its own history. One carrier's closed life cycle does not form a separate civilization; the Bureau influences `~Civ` through selection and traces.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[earth]`.** Earth is the original environment of humans and the Temporal Bureau, so `planet_earth` is assigned. Humans, including the single Jane–John–agent bearer, justify `biological`, while field kits, hospitals, and urban infrastructure justify `technological`.

**Ontology terms.**

- `Civ[earth]/Basis[planet_earth,biological,technological]`

## Answers to key questions

**→ Key question 1:** The field kit connects the states `W@t` by carrier transfer; One and the same subject causes events in several epochs without the transition to `D` or `M`.

**→ Key question 2:** Jane becomes John and then the Agent through interactions, bodily changes, loss, and traces of her own history. Meetings between states change subsequent understanding without transferring ready-made `U`.

**→ Key question 3:** Rescuing people from disasters does not cancel the `!H` and `!V` rates in terrorist attacks. The Bureau and the Bomber treat the suffering of the host as a means of maintaining the loop or preventing more harm, but the film does not provide a criterion justifying such a choice.

**→ Key question 4:** The child, Jane, John, the Agent, the Bartender, and the Fizzle Bomber are one carrier in different personal states, not a chain of copies. Changing bodies and names is not an external measurement of `U` identity; the simultaneous presence of these states does not require multiple independent understandings.

**→ Key question 5:** The loop of birth, recruitment, and transformation into the Fizzle Bomber is neither a reversible simulation nor branching. The possibility of not killing the future state marks a permissible choice, but whether the cycle is actually broken remains `UNKNOWN`.

**→ Key question 6:** `Civ[earth]` reproduces itself through institutions and the Temporal Bureau, which maintains its own history through interventions; one carrier's closed cycle does not form a separate civilization.

**→ Key question 7:** `Civ[earth]/Basis[planet_earth,biological,technological]`; controlling time can reproduce institutions at the cost of bearer autonomy, so sustainability cannot be equated with preserving a contour at any cost.

## Open questions

The film loads the criterion of coexistence of personal sequences of the same medium: Jane and John interact and have physical contact. The burned agent gets help from his future condition. (a) the agent kills the Subversive without his earlier condition disappearing. The personal coordinate of the carrier is not separately expressed, causal origin of the body and biography in a loop without an external first event and the status of choice, proposed as a break in the cycle, but does not receive the continuation shown. Refers to [Question 3 "Hinges of base time"](../../ontology/questions.md#question-3-base-time-loops-uniwt) in the 'Open questions' section section "Open questions"; A new separate question is not required.
