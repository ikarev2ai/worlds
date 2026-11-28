# Transformers (first three films) — Autonomous media and the war for resources

**Ontology version:** UWI v1.19

Autobots and Decepticons bring Cybertron’s war to Earth, and humans become allies and targets. Allspark, Matrix, and Body Reconstruction provide no external proof of creation or identity. `U`.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| Transformers | Michael Bay | [`transformers.md`](works/transformers.md) | UWI v1.19 | Contact with Autobots, Allspark and Megatron Destruction |
| Transformers: Revenge of the Fallen | Michael Bay | [`revenge-of-the-fallen.md`](works/revenge-of-the-fallen.md) | UWI v1.19 | Resurrection of Optimus, Matrix and Fallen |
| Transformers: Dark of the Moon | Michael Bay | [`dark-of-the-moon.md`](works/dark-of-the-moon.md) | UWI v1.19 | Space Bridge, Sentinel's betrayal and the death of Cybertron |

## Main part

**Natural language.**

Cybertrons — are independent mechanical carriers `E`, not human machines or objects without understanding. Their civil war destroys their home planet and continues on Earth. The Autobots, led by Optimus Prime, seek to protect local Life, while Megatron and Decepticons view humans as a resource or obstacle. The transformation of the body between the vehicle and the robot changes the shape of the vehicle, but does not create a new `U`.

In the first film, Sam Whitwicky and Michaela Baines help Bumblebee and the Autobots find Allspark before the Decepticons. Sam's great-grandfather's glasses contain coordinates, while Sector 7 hides Megatron and a cube under the Hoover Dam. Allspark is capable of creating mechanical forms, but his energy does not prove the transfer of ready-made understanding. Sam inserts the cube into Megatron's body, destroying it and leaving only fragments.

In the second film, the shard gives Sam symbols that become traces of ancient knowledge. The Decepticons restore Megatron, and Fallen looks for the Matrix to launch a device capable of destroying the Sun. Optimus dies defending Sam and is later restored by the Matrix. Sam and his allies destroy the device, Optimus defeats Fallen. The return of Optimus' body remains an event within a continuous history, but is not an external dimension of his identity. `U`.

The third film reveals that the Ark and Sentinel Prime have been on the moon since the Civil War. Sentinel made a deal with Megatron and after recovering kills Ironhide. Through the pillars of the Space Bridge, the Decepticons occupy Chicago and attempt to bring Cybertron to Earth to use humans to restore it. Autobots and humans destroy the contour of the bridge. Cybertron dies and Optimus destroys Megatron and Sentinel.

The trilogy continually juxtaposes form restoration and carrier preservation. The resource war is not justified by the possibility of resurrection: the death of individual cybertrons, people and planets remains irreversible in the shown circuit.

**UWI contour.**

```
E[autobot][1..n]@W/P[earth]
E[decepticon][1..n]@W/P[earth]
W/O[allspark] -> +E[transformer][1..n]
H[sam] <> E[bumblebee] -> ~H[sam].U
H[sam] <> E[optimus] -> ~E[optimus].U
ACCESS?(H[simmons],E[bumblebee].U) = FALSE
H[sam] -> !W/O[allspark] + !E[megatron]
W/O[allspark_shard] -> ~H[sam].U
E[megatron] -> !E[optimus]
H[sam] <> W/O[matrix] -> +E[optimus][restored]
(E[optimus][original] = E[optimus][restored]) = UNKNOWN
TRANSMIT?(E[optimus][original].U,E[optimus][restored].U) = FALSE
E[optimus][restored] -> !E[fallen]
E[sentinel] -> !E[ironhide]
E[sentinel] + E[megatron] <> W/O[space_bridge] -> W/P[cybertron]@W/P[earth]
H[sam] + E[autobot][1..n] -> !W/O[space_bridge] + !W/P[cybertron]
E[optimus] -> !E[megatron] + !E[sentinel]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
```

## Ontology applicability check

- **Sufficiency** — `E`, `W/P`, `W/O`, `C`, `+`, `!`, `TRANSMIT?` and `UNKNOWN` describe the change of forms. Recovery and planetary transport. There is no criterion for the identity of the carrier after complete destruction and re-activation.
- **Axiom 1** — is performed: people and cyberthrones learn each other's goals through speech and actions. Allspark, scanning and body control do not reveal `U` for external comparison.
- **Axiom 2** — is performed: the restoration of Optimus does not cancel his death and the events experienced by the allies; The destruction of the Fallen and Cybertron device is irreversible.
- **Axiom 3** — is executed: Sam, Michaela and the Autobots change through trust and collaborative action. Symbols and the Matrix are traces and conditions of the circuit, not copies of `U`.

## Gods

Allspark serves as the source of forms and ultimate myth of cybertrons, but in events it is used as `W/O[allspark]`, rather than as a proven subject `G`. Fallen and prime remain `E`, despite the antiquity and scale of abilities.

## Superbeings

- `C(E[optimus])` — Through the Matrix and Autobots Optimus restores hosts and protects entire planets from destructive contours.
- `C(E[fallen])` — Through the energy harvesting device, the Fallen One is capable of destroying the star and terrestrial Life.
- `C(E[sentinel])` — Space bridge transports the planet and changes the conditions of existence of two worlds, not giving power over `U`.

## Answers to key questions

**→ Key question 1:** Allspark, ships and space bridge link Cybertron and Earth The war of one world rearranges the conditions of life of another.

**→ Key question 2:** Sam and the Autobots build trust through protection and shared risk. The difference between the biological and mechanical body does not negate the status of the party.

**→ Key question 3:** Decepticons offer to save civilization by enslaving people and destroying the Earth. Autobots choose to preserve dissenting hosts, even at the cost of the ultimate death of Cybertron.

**→ Key question 4:** Optimus coordinates, symbols and speech change Sam's understanding through footprints. The mechanical form does not copy the creator's understanding.

**→ Key question 5:** The transformation does not change the carrier, and the Optimus restoration by the Matrix leaves identity as an assumption of description. Allspark's new cars don't get someone else's finished `U`.

**→ Key question 6:** Re-recovery of bodies is not a setback of baseline time and does not restore destroyed planets.

## Open questions

The restoration of Optimus and Megatron after the destruction of the body refers to [Question 13 "Change of understanding when changing the body"](../../ontology/questions.md#question-13-change-in-understanding-u-when-the-body-changes). A new separate question is not required.
