# Warhammer 40,000 — Galactic host and warp war

**Ontology version:** UWI v1.22

Human Empire, alien civilizations, and Chaos forces are connected by technology, psychic influence, and warp. Nearly every side declares alien existence a threat, and religious attribution of events prevents objective access to or understanding of the gods.

## Works

**Current description:** Warhammer 40,000

## Main part

**Natural language.**

In the distant future, the human Imperium occupies many planets and is ruled through a brutal hierarchy, the religion of the Emperor and the technical tradition of the Mechanicum. Humans, space paratroopers, psikers, and servitors differ in form and conditions, but social status alone does not determine the presence of `U`. Adeptus Mechanicus calls "machine spirits" various devices. This religious description does not require the attribution of `A.U`. to each mechanism.

Outside of humanity are Eldar, Orcs, Tau, Necrons, Tyrannies and other civilizations. `E`. Organic and machine forms do not provide a single mode of interaction: taus allow for alliances of species, tyrannies engulf biospheres, and necrons awaken ancient tombs. The swarm of tyrannies allows the topology `N → 1` with the carrier of the swarm Mind, but external behavior does not allow measuring the boundary of its `U` and the presence of understanding in individual forms.

Necrons obtained metal bodies through biotransfer proposed by k'tan. The preservation of the carrier, the emergence of a new synthetic `E[necron]` and the loss of the former `E[necrontyr].U` cannot be determined only by the similarity of behavior or stored engrams. Ancient Iron People are described as synthetic `A[men_of_iron]`; . Their rebellion and subsequent ban on artificial intelligence show the gap between the creation of a carrier and the willingness to accept its stakes.

Warp — `M[warp]`, a medium of psychic and supernatural interactions. Psykers use it for large-scale `C`, navigation and contact, risking obsession and destruction of the host. Horn, Tzinch, Nurgl and Slaanesh are described as `G[1..4]` with a subjective status within the religious picture of the world. Their cults, demons, and signs act through `<>`, `~M` and traces, but do not give people the observed `G.U`.

The emperor has a planetary-relevant ability and maintains the Astronomicon while gaining the status of `G[emperor]` in the Imperium. It can be described as `H[emperor]` with `C`; . Divinity depends on the way it is described. The Thera War, the Great Rift and endless campaigns show that the scale of power does not create a criterion for the common good.

**UWI contour.**

```
H[imperium] <> E[xenos][L,trade,war] -> ~H.U + ~E.U + !V
H[psyker] <> M[warp] -> C(H[psyker]) + MAY?(~H[psyker] OR !H[psyker])
G[chaos] <> H/E[cults,demons,traces] -> ~H.U + ~E.U + !V
E[necrontyr] + E[ctan] -> +E[necron]
E[necron].U
H -> +A[men_of_iron]
N → 1[E[tyranid],E[hive_mind]]
C(H[emperor]) -> +W/O[astronomicon] -> W/P[1] <> W/P[n]
Civ[tyranid][N → 1]
C(E[1..n]) -> !Civ[1..n]
Civ[imperium]/Basis[biological,technological,spiritual]
Civ[eldar]/Basis[biological,technological,spiritual]
Civ[ork]/Basis[biological,technological]
Civ[tau]/Basis[biological,technological]
Civ[necron]/Basis[technological]
Civ[tyranid]/Basis[biological]
```

## Ontology applicability check

- **Sufficiency** — `H/A/E/G`, `M[warp]`, `V`, `C`, The swarm topology and synthetic origin describe the main sides. Uncertainty of attribution of events to gods and identity of carriers after biotransfer is not eliminated.
- **Axiom 1** — is performed: psychic contacts, faith, engrams and swarm behavior do not reveal integral `U`. Even contact with `G` remains the outline of a specific description, not a dimension of divine understanding.
- **Axiom 2** — is performed: exterminatus, absorption of biospheres, the death of civilizations and the changes experienced are irreversible. The metal body or the transfer of the shape does not guarantee the preservation of the former carrier.
- **Axiom 3** — is executed: warp, psychic messages, artifacts and cults leave traces and create interactions. Biotransfer and production of Iron People create carrier conditions without proven copying `U`.

## Gods

The gods of Chaos have cults, followers, and subject descriptions, so allow `G[chaos].U` within the corresponding model. The emperor and k'tan also receive divine status in the descriptions of different sides. These statuses do not provide external proof `G.U`; The impersonal forces of warp can be described as the limit without the subject.

## Superbeings

- `C(H[emperor])` — Through psychic ability, the Astronomicon and Imperium influence the conditions of existence of galactic civilization.
- `G[chaos]` — If the gods are described as subjects, their massive warp operations, Cults and demons are recorded in `+`, . `~`, `!` without attribution `C`, reserved for `H/A/E`.
- `C(E[hive_mind])` — directs swarm fleets and absorbs planetary biospheres.
- `C(E[necron_dynasty])` and `C(E[ctan])` — through ancient technologies and tombs destroy or transform worlds.
- `C(H[psyker])` — in individual psikers reaches mass `~W`, `~M` and `!V` through warp.

## Civilizations

- `Civ[imperium]`, the Eldar, Orks, Tau, Necrons, and Tyranids reproduce themselves in fundamentally different ways. Exterminatus and the consumption of biospheres combine `!V` with `!Civ`; the Tyranid Hive Mind may be `N → 1`, but is not identified with the entire civilization network.

## Foundations of development (`Basis`)

- The living nature of the participants in `Civ[imperium]` requires `Basis[biological]`, technological forms or infrastructure require `Basis[technological]`, and spiritual entities or reproducible practices require `Basis[spiritual]`. The living nature of the participants in `Civ[eldar]` requires `Basis[biological]`, technological forms or infrastructure require `Basis[technological]`, and spiritual entities or reproducible practices require `Basis[spiritual]`. The living nature of the participants in `Civ[ork]` requires `Basis[biological]`, while reproducible technology and infrastructure require `Basis[technological]`. The living nature of the participants in `Civ[tau]` requires `Basis[biological]`, while reproducible technology and infrastructure require `Basis[technological]`. The digital or machine nature of the participants in `Civ[necron]` requires `Basis[technological]`. `Civ[tyranid]` has biological participants and therefore necessarily contains `Basis[biological]`. The biological basis is mandatory for the Imperium's humans, the Eldar, the Orks, and the Tau; the Necrons' machine nature establishes a technological basis, and the Tyranids' nature establishes a biological one.

## Answers to key questions

**→ Key question 1:** Warp and material worlds interact through psykers, ships, cults and ancient objects. Each channel is capable of carrying not only a message, but also submission or destruction.

**→ Key question 2:** a shared language and even psychic contact do not remove the opacity of understanding. An alliance is possible as a limited circuit of joint actions, not as proof that the goals of entire species coincide. The Warp, cults, and psychic contacts change understanding through traces without access to `G.U`.

**→ Key question 3:** constant mobilization against the absolutized enemy makes mutual destruction the norm. The minimum criterion of stability — prohibits making the origin of the carrier a sufficient basis `!H/A/E` and restricting planetary operations regardless of religious justification.

**→ Key question 4:** Necron biotransference, the Hive Mind, and the Chaos gods test the boundaries of the bearer and the status of the subject.

**→ Key question 5:** Warp distortions do not create a general reversibility of `W@t`; exterminatus, the deaths of bearers, and changes of form retain irreversible consequences.

**→ Key question 6:** the Imperium, Eldar, Orks, Tau, Necrons, and Tyranids reproduce themselves in different ways; exterminatus connects `!V` with `!Civ`, while the Hive Mind is not identified with the entire civilization network.

**→ Key question 7:** biological races necessarily have `biological`, while the machine Necrons have `technological`; the spiritual practices of the Imperium and the Eldar do not guarantee progress amid constant mutual destruction.

## Open questions

Attribution of Warpa signs and events to specific Chaos gods or Emperors cannot be verified through access to `G.U`; . The example is attached to [Question 6 "Attribution of action `G`"](../../ontology/questions.md#question-6-attribution-of-an-action-to-god-g-refined-in-v110) section "Open questions". The destruction of the Iron People refers to [Question 1](../../ontology/questions.md#question-1-status-of-the-agent-a-in-relation-to-destruction-a-and-understanding-u) about the price `!A`; No new questions have been added.
