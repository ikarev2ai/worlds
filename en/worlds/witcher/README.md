# The Witcher (books) — Spheres conjugation and independence of carriers

**Ontology version:** UWI v1.26

Humans, older races, witches and monsters share a world shaped by the convergence of different spheres. The Elder Blood of Ciri opens the way between the worlds, but purpose, magic and alien origin do not reveal understanding and do not justify mutual destruction.

## Works

| Work | Author | File | Description version | Contribution to the stress test |
|--------------|-------|------|-----------------|---------------------|
| The Last Wish | Andrzej Sapkowski | [`the-last-wish.md`](works/the-last-wish.md) | UWI v1.26 | Geralt, Yennifer and the Moral Ambiguity of Monsters |
| Sword of Destiny | Andrzej Sapkowski | [`sword-of-destiny.md`](works/sword-of-destiny.md) | UWI v1.26 | Ciri, Broquilon and Purpose |
| Blood of Elves | Andrzej Sapkowski | [`blood-of-elves.md`](works/blood-of-elves.md) | UWI v1.26 | Teaching and hunting Ciri |
| Time of Contempt | Andrzej Sapkowski | [`time-of-contempt.md`](works/time-of-contempt.md) | UWI v1.26 | Transverse on Tanedda and separation of media |
| Baptism of Fire | Andrzej Sapkowski | [`baptism-of-fire.md`](works/baptism-of-fire.md) | UWI v1.26 | Geralt and Ciri's squad among the Rats |
| The Tower of the Swallow | Andrzej Sapkowski | [`the-tower-of-swallows.md`](works/the-tower-of-swallows.md) | UWI v1.26 | Bonart, Highness and Swallow Tower |
| The Lady of the Lake | Andrzej Sapkowski | [`the-lady-of-the-lake.md`](works/the-lady-of-the-lake.md) | UWI v1.26 | World Aen Elle, War and Rivia |
| Season of Storms | Andrzej Sapkowski | [`season-of-storms.md`](works/season-of-storms.md) | UWI v1.26 | Young Geralt and Magical Experiments |
| Crossroads of Ravens | Andrzej Sapkowski | [`crossroads-of-ravens.md`](works/crossroads-of-ravens.md) | UWI v1.26 | The Formation of Geralt and Preston Holt |

It covers nine books of major literary history, including both standalone prequels. Games, series and adaptations are not used as sources.

## Main part

**Natural language.**

The conjugation of the Spheres connected previously separated worlds and left creatures of different origins on the Continent. People are denoted `H`, elves, red people, lowlings, higher vampires, dragons and other intelligent carriers — `E`. External form and origin do not determine the presence of `U`: a dangerous monster can be `V` without understanding, and a dragon, Doppler or vampire can be an independent participant `H <> E`.

Witches — modified by mutations and learning people `H[witcher]`, not a separate species and not automatically synthetic carriers. Creating body conditions does not mimic mentors' understanding or make a witcher an object. Geralt constantly faces a gap between the social image of the “mutant” and his own decisions, and his contacts with Yennifer, Ciri, Buttercup, Regis and other carriers are built through actions.

Ciri possesses Senior Blood and the ability to move between spaces and times. Its `C(H[ciri])` connects `W` and other worlds, but does not guarantee control over the outcome or turn visions into reversible simulations. The purpose acts as a description of the communication of carriers and probable events; It does not negate the choices of Geralt, Yennifer and Ciri herself.

The political struggles of the Northern Kingdoms, Nilfgaard, the Lodge and other groups make Ciri the object of the plans because of his background and ability. On Tanedda, the magical and political order disintegrates, after which Geralt assembles a squad of carriers with different goals. Ciri goes through violence, life among the Rats, captivity by Bonart and the world of Aen Elle. Neither common blood, nor telepathy, nor magical observation make understanding mutually accessible.

The prequels show the formation of Geralt before the main saga. Preston Holt communicates experience through collaborative action, not just speech. Early mistakes and violence have irreversible consequences. Thunderstorm season further links the witching profession with political and magical experiments where creatures and humans are used as a resource.

**UWI contour.**

```
M[witcher]
M[1..n] <> W[conjunction_of_spheres] -> +V + +H/E
H <> E[L,trade,war] -> ~H.U + ~E.U + !V
H[witcher] <> V/E -> ((!V) = FALSE OR !V)
C(H[ciri]) -> W <> M[1..n]
REVERSIBLE?(W@t[1],W@t[0]) = FALSE
C(H[vilgefortz]) + H[lodge] <> H[ciri] -> ~H[ciri]
H[geralt] + H[yennefer] + H[companion] <> H[ciri] -> ~H.U + ~E.U
Civ[nilfgaard] <> Civ[northern_kingdoms] -> ~Civ[1..n]
Civ[northern_kingdoms] <> E[elder][1..n]
Civ[northern_kingdoms]/Basis[planet,biological_witcher,technological]
Civ[nilfgaard]/Basis[planet,biological_witcher,technological]
Civ[elder_races]/Basis[planet,biological_witcher,technological]
(Civ[elder_races]/Basis[planet,field]) = UNKNOWN
```

## Ontology applicability check

- **Sufficiency** — `H/E`, `V` without the obligatory `U`, `M`, `C`, traces and `@t` describe the conjugation, Senior Blood and Political Conflicts. The purpose does not require a new element of the alphabet.
- **Axiom 1** — performed: magical observation, prophecies, kinship and telepathic contacts do not create an objective comparison `U`. Characters discover the inconsistency of plans through their own decisions and messages.
- **Axiom 2** — is performed: the movement of Qiri between worlds and times does not make war, death and changes experienced reversible simulation. The return of the carrier does not cancel the events that occurred.
- **Axiom 3** — Executed: Learning, Purpose, Magic and Political Plans work through interactions, artifacts and footprints. Witches’ mutations and Ciri’s abilities do not replicate the ready-made understanding of ancestors or creators.
- **Axiom 4** — satisfied: the description contains interaction between distinct cosmological or nested contours; this does not imply interaction between every pair of worlds.

## Gods

The cults of Melitele, Eternal Fire, the Great Sun and other religions offer different descriptions. `G`including personal goddesses and impersonal powers. Texts, priests, and miracles are traces and interactions within these descriptions. They do not reveal `G.U` or establish an objective hierarchy of gods.

## Superbeings

- `C(H[ciri])` — Older Blood allows you to cross worlds and times, affecting the conditions of existence of many carriers.
- `C(H[vilgefortz])` — Through magic, covert operations and war, he tries to subordinate the media and the political order to his own purposes.
- `C(H[lodge])` — Members of the Lodge, through combined magic and power, change the course of war and the fate of states. The network does not prove a collective `U`.

## Civilizations

- `Civ[northern_kingdoms]`, `Civ[nilfgaard]`, and the societies of elves and dwarves are connected by war, trade, magic, and written traces. Conquests and persecution cause `~Civ` and `!Civ`, but a bearer's origin or craft does not automatically determine civilization membership.

## Foundations of development (`Basis`)

**Natural language.**

- **`Civ[northern_kingdoms]`.** The Northern Kingdoms exist on a planet without an established name, so `planet` is used. Humans and the Elder Races justify `biological_witcher`, while forges, castles, weapons, and laboratories justify `technological`; temples and rites do not prove `field`.
- **`Civ[nilfgaard]`.** Nilfgaard has the shared planetary environment `planet`. Its peoples justify `biological_witcher`, while technical infrastructure justifies `technological`; the cult of the Great Sun does not create `field`.
- **`Civ[elder_races]`.** Elves, dwarves, and gnomes have the original environment `planet`. Their biology justifies `biological_witcher`, while cities, weapons, and crafts justify `technological`. No necessary immaterial connection is revealed, so an additional formula with `field` remains `UNKNOWN`.

**Ontology terms.**

- `Civ[northern_kingdoms]/Basis[planet,biological_witcher,technological]`
- `Civ[nilfgaard]/Basis[planet,biological_witcher,technological]`
- `Civ[elder_races]/Basis[planet,biological_witcher,technological]`
- `(Civ[elder_races]/Basis[planet,field]) = UNKNOWN`

## Answers to key questions

**→ Key question 1:** The conjugation of the spheres and the Elder Blood connect the worlds through irreversible consequences and carriers. Access to the transition does not equal understanding the worlds or the ability to cancel contact.

**→ Key question 2:** the difference between a human, an Other, and a monster is not a sufficient criterion of understanding. Contact requires examining actions and refusing to attribute one intention to an entire group. Training and joint actions change Geralt, Ciri, and their allies through interaction.

**→ Key question 3:** Owning a carrier of rare ability reproduces war. Sustainability requires recognition of Ciri’s autonomy, joint actions of different kinds, and the prohibition of justifying destruction by destiny or descent.

**→ Key question 4:** the form of a monster or a human does not determine the presence of `U`; the Conjunction of the Spheres does not create a shared bearer.

**→ Key question 5:** the Conjunction of the Spheres and destiny do not make history reversible; wars, persecution, and the deaths of bearers retain irreversible consequences.

**→ Key question 6:** `Civ[northern_kingdoms]`, `Civ[nilfgaard]`, and the societies of the Elder Races persist through war, trade, and written traces; a bearer's origin or craft does not automatically determine membership.

**→ Key question 7:** `Civ[northern_kingdoms]/Basis[planet,biological_witcher,technological]`; `Civ[nilfgaard]/Basis[planet,biological_witcher,technological]`; `Civ[elder_races]/Basis[planet,biological_witcher,technological]`; `(Civ[elder_races]/Basis[planet,field]) = UNKNOWN`; sustainable development depends on preserving bearers, Life, and conditions of interaction.

## Open questions

— none
