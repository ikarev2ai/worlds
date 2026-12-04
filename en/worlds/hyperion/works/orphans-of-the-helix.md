# Orphans of the Helix

**World:** [Hyperion](../README.md)

**Author:** Dan Simmons

**Type:** Novella

**Ontology version:** UWI v1.25

## Events used

**Natural language.**

The story takes place more than 481 years after The Rise of Endymion. The Pax was defeated long ago, and Aenea's followers help various communities colonize unknown space. About six hundred thousand members of the Amoiete Spectrum Helix travel in cryogenic sleep aboard the Helix, governed by five digital agents. After receiving a distress signal from a binary star system, the agents awaken part of the crew to reach a joint decision.

The crew meets many Ousters whose bodies are adapted to open space. Electromagnetic wings, the use of stellar energy, and other inherited changes allow them to exist without depending on ordinary shipboard life support. An ancient harvester—an automated ship that gathers resources and mistakes the settlers for an infection in the orbital forest—periodically destroys their orbital settlements.

The harvester would be easy to destroy, but the Helix crew does not know whether doing so would doom its creators to starvation. Instead of destroying it immediately, the humans risk their ship and the sleeping colonists to find the signal's source. Inside the red giant, they discover an ancient inhabited planet whose inhabitants use gravitational waves as a language and therefore had not understood previous attempts at contact.

Ces Ambre, preserved by Aenea's nanotechnology but not considering herself Aenea's follower, enters empathic contact with billions of local carriers. They learn about the harm caused, reprogram the harvester, and offer collective self-destruction as atonement; the humans reject this payment. Ces gives the inhabitants of the orbital forest the opportunity to accept Aenea's legacy by their own choice without imposing it. At the end, Petyr, the son of Aenea and Raul, interacts with the ship's agents and changes the agent Basso's inner conflict without copying ready-made understanding.

## UWI contour

```
M[hyperion]
A[ai][1..5] <> H[helix_crew]
H[ouster] -> ~V[space_adaptation,electromagnetic_wings,stellar_energy]
W/O[harvester] -> !H[ouster] + ~W/O[orbital_forest]
H[helix_crew] -> MAY?(!W/O[harvester]) = FALSE
H[ces_ambre] <> E[cinder][1..n][L[gravity]]
(H[ces_ambre] <> E[cinder][1..n]) -> ~E[cinder][1..n].U
TRANSMIT?(H[ces_ambre].U,E[cinder][1..n].U) = FALSE
E[cinder][1..n] -> ~W/O[harvester]
H[ces_ambre] -> +W/O[aenean_blood]
MAY?(H[tree_ring] <> W/O[aenean_blood])
H[petyr] <> A[basho] -> ~A[basho].U
```

## Contribution to the overall stress test

The novella combines three directions of development without reducing them to one. The Ousters change their biological contour and the body's energy capabilities; the Helix maintains technological development through agents, cryogenic sleep, and a modified engine; Aenea's followers spread not ready-made `U`, but the possibility of new interactions and voluntary changes in understanding.

The harvester episode adds a criterion for sustainable contact: the technically simple `!W/O` is rejected until the unknown civilization's stake has been investigated. The gravitational language shows that an absence of response may follow from incompatible `L`, rather than hostility or an absence of `U`. Ces's offering of blood distinguishes transmitting an opportunity for choice from forcibly transforming carriers.

## Differences from other sources

— none. The novella continues the shared continuity after the victory over the Pax and does not replace the events of the four novels.
