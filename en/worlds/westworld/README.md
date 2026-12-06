# Westworld — Synthetic media in cycles of violence and copying

**Ontology version:** UWI v1.26

Created to entertain people androids emerge from imposed plots, and attempts to reproduce people from records show the difference between prepared data, a new carrier and human understanding.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Westworld, season 1 | Jonathan Nolan and Lisa Joy | [`season-1.md`](works/season-1.md) | UWI v1.26 | Awakening hosts and story cycles |
| Westworld, season 2 | Jonathan Nolan and Lisa Joy | [`season-2.md`](works/season-2.md) | UWI v1.26 | Delos, Bernard and virtual testing |
| Westworld, season 3 | Jonathan Nolan and Lisa Joy | [`season-3.md`](works/season-3.md) | UWI v1.26 | Multiple media according to Dolores |

## Main part

**Natural language.**

Delos Corporation creates parks where human guests interact with android hosts. The hosts perform repetitive plots, after which their bodies are repaired and their memories erased. Guests can rape and kill their hosts as the company treats them as property. In the description, Dolores, Maeve, Bernard and Akecheta are synthetic creatures `A[synth]`: their bodies and digital contours are created by humans, and local `A.U` are attributed to each carrier separately. Self-awareness manifests itself through deviations from the plot, memories, choices and new interactions, but does not become an externally measurable property.

Basic host topology — `1 → 1`: one form is correlated to one carrier. Transplanting the control module, replacing the body, or activating multiple instances from a single record changes shape and contour, but does not prove transfer or copying `U`. If as a result there are several independent carriers, each has its own local `U`; The coincidence of the original data does not make them one understanding.

Bernard was created in the image of Arnold using memories and testimonies about him. It is a new synthetic carrier, not a proven extension of the Arnold Man. Another Delos experiment attempts to recreate James Delos: recordings of his speech, behavior, and observations are transferred to an artificial body. Created copies are repeated tests, degraded and destroyed. These attempts create media on prepared tracks, but do not give access to `H[delos].U` and do not cancel the death of a person.

The park’s virtual environments, including story testing and human models, are described as `S(W)`. The physical park itself is not a simulation: the death of guests, violence and events experienced by people occur in `W@t`. Therefore, restarting a plot, repairing a body, or restoring a host from a backup does not roll back the events of the natural world.

**UWI contour.**

```
M[westworld]
H -> +D/O[code,plots,records] + W/O[bodies] -> +A[synth][1 → 1]
H[guest] <> A[host][dialogue,violence,joint_actions] -> ~H[guest].U + ~A[host].U
H[ford] -> ~D/O[plots,updates] -> ~A[dolores].U + ~A[maeve].U
H[delos] -> +D/O[records,model] + W/O -> +A[delos][n]
A[delos][n].U
TRANSMIT?(H[delos].U,A[delos][n].U) = FALSE
D/O[arnold] + W/O -> +A[bernard]
A[bernard].U
REVERSIBLE?(S(W)[test]@t[1],S(W)[test]@t[0])
W[park]@t -> !H + ~H.U + ~A.U
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
A[host][1..n] <> O[memories] -> +Civ[host]
Civ[host] <> Civ[delos] -> ~Civ[delos]
Civ[delos]/Basis[planet_earth,biological,technological]
Civ[host]/Basis[planet_earth,technological]
```

## Ontology applicability check

- **Sufficiency** — synthetic creatures shapes and contours, `S(W)`, `D/O`, `W/O` and `<>` allow you to distinguish the creation of the host. body change, Data recovery and loss of life. The price `!A` and multiple destruction of created instances relative to `!V`. are not closed.
- **Axiom 1** — is fulfilled: neither the awareness of the hosts, nor the identity of Bernard Arnold, nor the identity of the James Delos instance to a person is established by the external dimension `U`. Inconsistencies manifest themselves to the carriers themselves and are communicated through words, choices, and actions.
- **Axiom 2** — is performed when distinguishing the environment: test `S(W)` allow rollback, While the deaths of guests and `~H.U` in the park are irreversible. It is technically possible to erase the host's memory and restore its data, but these are operations on the carrier in `W@t`, and not the cancellation of events and their consequences for other creatures.
- **Axiom 3** — is performed: each synthetic host has its own understanding. The outline and traces are prepared in advance, but not `A.U`. Further changes occur through interactions and traces of — stories, updates, recordings and memories of experiences. The data of James Delos and Arnold create conditions for new local understandings, rather than copying `H.U`.
- **Axiom 4** — satisfied: natural and digital contours interact through subjects, objects, and traces; this does not imply interaction between every pair of worlds.

## Gods

Arnold and Ford may appear in descriptions of the hosts as the creators and limit of the available explanation of their world. At the event level, both remain `H`; . The creation of synthetic media and fleet management do not prove the presence of `G` or availability of `G.U`.

## Superbeings

`C(H[ford])` — Ford through the infrastructure of the park massively changes the plots and behavior of the owners, organizes operations `~A` and `!H` on the scale of the park. `C(A[dolores])` — Dolores affects multiple hosts, their backups and infrastructure, changing the conditions of synthetic media and people. Both abilities are realized through `O` and do not give special status to their `U`.

## Civilizations

- `Civ[delos]` maintains the parks and the exploitation of hosts, while `Civ[host]` gradually emerges through memory, messages, and resistance. Restarting narratives does not roll back experienced `~A.U`; the parks' disintegration distinguishes `!Civ[delos]`, the deaths of bearers, and the formation of new digital societies.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[delos]`.** Delos and its parks exist on Earth and therefore have `planet_earth`. Humans justify `biological`, while the parks, laboratories, virtual tests, and body production justify `technological`.
- **`Civ[host]`.** The hosts were created in Earth's technical environment and have `planet_earth`. Their technological bodies and digital contours justify `technological`; their biological appearance does not create `biological`, and self-determination and the search for meaning do not create `field`.

**Ontology terms.**

- `Civ[delos]/Basis[planet_earth,biological,technological]`
- `Civ[host]/Basis[planet_earth,technological]`

## Answers to key questions

**→ Key question 1:** Digital footprints control the natural world through the owners' bodies and the park's infrastructure. Embedded `S(W)` allows you to simulate people and plots, but does not turn real deaths and actions into reversible.

**→ Key question 2:** `H <> A` contact changes both parties regardless of whether the human recognizes the host's understanding. Sustainable interaction cannot be built solely through assigned roles: deviation from the narrative and a bearer's direct communication of mismatch require a new response circuit. Hosts form understanding through lived experience, narratives, and interactions.

**→ Key question 3:** Forced cycles of violence and memory erasure destroy conditions of long-term trust, even when the hosts' bodies are restored. Minimum direction of sustainability — Ending Unpunished Violence, Recognizing Local Possibilities `A.U` and allowing the carriers to change the rules through `<>`Not just through rebellion.

**→ Key question 4:** the copies of Delos and the bearers derived from Arnold's traces are independent; identical data is not identical to `H.U`.

**→ Key question 5:** the test rollback `S(W)` differs from the parks' irreversible events and experienced `~H.U`.

**→ Key question 6:** `Civ[delos]` maintains exploitation, while `Civ[host]` emerges through memory and resistance; restarts do not roll back `~A.U`, and the parks' disintegration distinguishes the deaths of bearers from the formation of new societies.

**→ Key question 7:** `Civ[delos]/Basis[planet_earth,biological,technological]`; `Civ[host]/Basis[planet_earth,technological]`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

For the masters and experimental instances of James Delos, it is not defined how to compare the price `!A` with `!V` and how to account for the re-creation of the carrier after the destruction of its shape. The presence of backup data does not prove the preservation of the previous `U`. Attached to [Question 1 "Status A relative to destruction and U"](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) in the 'Open questions' section of the "Open questions" section; No new question is required.
