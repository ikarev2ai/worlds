# Worlds

A catalog of UWI ontology stress tests. Each world has a separate directory with a self-contained description using `template.md`; its root contour is denoted `M[<slug>]`, while `W` and `D` are used as specializations or current abbreviations. If a world is described by several works in one continuous story, their cards are placed in `works/` using `template-work.md`; the overall analysis remains in the world's root `README.md`. The ontology version is stated in each world's row and matches the version of its root description; work card versions are listed within the world. Axioms and key questions are in `ontology/manifest.md` (sections 2–3), while open and closed questions are in `ontology/questions.md` (sections 5–6). During a working cycle, manifest edits accumulate without changing the version number; the version increases once at finalization after all worlds have been rechecked. Each world's 'Civilizations' section is related to key question 6, and 'Bases of development (`Basis`)' to key question 7.

Any participant can add worlds and works, the `H_author` role is not required. The procedure for preparing and reviewing changes is described in [CONTRIBUTING.md](../CONTRIBUTING.md).

The command `python3 scripts/validate_uwi.py` checks every world and work: mandatory `Basis` entries and their repetition in the contour, correspondence between the Axiom 4 statement and an interworld interaction event, the presence of Axiom 4 in the index, answers to all seven questions, `MISMATCH?`, completion of `<>`, links, and known obsolete forms. This check does not replace substantive review: “satisfied” is inferred only from evidence within the root contour, not from a mention of `A`, `D`, or `S(...)` in arbitrary text.

| World | Directory | Ontology version | What checks | Risks / questions |
|-----|-----------|------------------|---------------|-----------|
| Natural world | `natural-world/` | UWI v1.26 | Axioms 1, 3, 4 | — |
| The Thirteenth Floor | `thirteenth-floor/` | UWI v1.26 | Axioms 1–4 | — |
| The Matrix | `the-matrix/` | UWI v1.26 | Axioms 1, 2, 4 | — |
| Marvel Cinematic Universe (MCU) | `mcu/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 3) |
| The War of the Worlds | `war-of-the-worlds/` | UWI v1.26 | Axioms 1, 4 | Key question 3 |
| The Goblin Reservation | `goblin-reservation/` | UWI v1.26 | Axioms 3, 4 | — |
| A Fire Upon the Deep | `fire-upon-the-deep/` | UWI v1.26 | Axioms 1, 2, 4 | — |
| The Three-Body Problem (trilogy) | `three-body-problem/` | UWI v1.26 | Axioms 1, 3, 4 | Key question 3 |
| Blindsight (and Echopraxia) | `blindsight/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 9) |
| Children of Time | `children-of-time/` | UWI v1.26 | Axioms 3, 4 | — |
| The Terminator | `terminator/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 3) |
| Horizon | `horizon/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Mass Effect | `mass-effect/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Ready Player One and Ready Player Two | `ready-player-one/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| I, Robot (collection) | `i-robot/` | UWI v1.26 | Axioms 1–4 | Key questions 3–5 (Question 1) |
| I, Robot (2004 film) | `i-robot-film/` | UWI v1.26 | Axioms 1, 3, 4 | Key question 3 (Question 1) |
| Babylon 5 | `babylon-5/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 3) |
| World of Warcraft | `world-of-warcraft/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| The Elder Scrolls | `the-elder-scrolls/` | UWI v1.26 | Axioms 2, 3, 4 | Key question 3 (Question 3) |
| No Man's Sky | `no-mans-sky/` | UWI v1.26 | Axioms 1–4 | — (Questions 1, 4) |
| Hyperion | `hyperion/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 1, 3, 5, 13) |
| Cyberpunk 2077 | `cyberpunk-2077/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Noon Universe | `noon-universe/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Anathem | `anathem/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 3) |
| The Lord of the Rings | `lord-of-the-rings/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 6, 13) |
| Star Wars | `star-wars/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Foundation | `foundation/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Star Trek (2009–2016 trilogy) | `star-trek/` | UWI v1.26 | Axioms 1–4 | Key question 5 (Questions 3, 13) |
| Dune (four books) | `dune/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 3, 13) |
| Ender's Game and sequels | `enders-game/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 13) |
| StarCraft and StarCraft II | `starcraft/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 13) |
| Existence (David Brin) | `existence/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Starfield | `starfield/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 3) |
| Avatar (all released films) | `avatar/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 6, 13) |
| Solaris | `solaris/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| The Invincible | `the-invincible/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Story of Your Life | `story-of-your-life/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 8) |
| Project Hail Mary | `project-hail-mary/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 9) |
| WALL-E | `wall-e/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Westworld | `westworld/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| 2001: A Space Odyssey | `space-odyssey/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| The Fifth Element | `the-fifth-element/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 13) |
| Greek Myths and Legends | `greek-mythology/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 5, 6, 13) |
| Borderlands (1–3) | `borderlands/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Borderlands (2024 film) | `borderlands-film/` | UWI v1.26 | Axioms 1–4 | Key question 2 |
| Valerian and the City of a Thousand Planets | `valerian/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Alita: Battle Angel | `alita/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 13) |
| Atomic Heart | `atomic-heart/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Mechanoids | `mechanoids/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Space Rangers (1–2) | `space-rangers/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| The Expanse (TV series) | `the-expanse/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Gothic (1–3) | `gothic/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 6, 13) |
| X-Men (original trilogy) | `x-men/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Sonic (early games and Adventure) | `sonic/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Pathfinder (Owlcat) | `pathfinder/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Interstellar | `interstellar/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 3) |
| Sliders | `sliders/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Oblivion (2013 film) | `oblivion/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Edge of Tomorrow | `edge-of-tomorrow/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 3) |
| Two Hills | `two-hills/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Cloud Atlas | `cloud-atlas/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 12, 13) |
| Halo (main games) | `halo/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Half-Life (main games) | `half-life/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 3) |
| Warhammer 40,000 | `warhammer-40k/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 1, 6) |
| The Watch series | `watches/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 8) |
| Final Fantasy: The Spirits Within | `final-fantasy-the-spirits-within/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 9, 12) |
| The Witcher (books) | `witcher/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Mortal Kombat (original continuity) | `mortal-kombat/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 3, 12, 13) |
| Roadside Picnic | `roadside-picnic/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| The Peripheral | `the-peripheral/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 3) |
| The Quantum Thief | `the-quantum-thief/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| The Windup Girl | `the-windup-girl/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 9) |
| The Time Machine | `the-time-machine/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 3) |
| 1984 | `nineteen-eighty-four/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Red Mars | `red-mars/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Fallout (1–4 and New Vegas) | `fallout/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Diablo (1–4) | `diablo/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 12) |
| Dragon Age (main games) | `dragon-age/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 6) |
| Path of Exile (1–2) | `path-of-exile/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 13) |
| DOOM (modern trilogy) | `doom/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 13) |
| The Hunger Games (original trilogy) | `the-hunger-games/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Soul (Pixar) | `soul/` | UWI v1.26 | Axioms 1–4 | Key questions 1–3 (Questions 12, 13) |
| Ghostbusters (1984 film) | `ghostbusters/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 13) |
| Back to the Future (trilogy) | `back-to-the-future/` | UWI v1.26 | Axioms 1–4 | Key question 5 (Question 3) |
| Guest from the Future (2024 film) | `one-hundred-years-ahead/` | UWI v1.26 | Axioms 1–4 | Key question 5 (Question 3) |
| Tenet | `tenet/` | UWI v1.26 | Axioms 1–4 | Key question 5 (Question 3) |
| Predestination | `predestination/` | UWI v1.26 | Axioms 1–4 | Key question 5 (Question 3) |
| Source Code | `source-code/` | UWI v1.26 | Axioms 1–4 | Key question 5 (Questions 3, 13) |
| Inception | `inception/` | UWI v1.26 | Axioms 1–4 | Key question 2 |
| Transformers (first three films) | `transformers/` | UWI v1.26 | Axioms 1–4 | Key questions 1–3 (Question 13) |
| Blade Runner 2049 | `blade-runner-2049/` | UWI v1.26 | Axioms 1–4 | Key question 4 (Questions 1, 13) |
| Planet of the Apes (1968 film) | `planet-of-the-apes/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Her | `her/` | UWI v1.26 | Axioms 1–4 | Key question 2 |
| District 9 | `district-9/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 13) |
| John Carter | `john-carter/` | UWI v1.26 | Axioms 1–4 | Key question 1 (Question 13) |
| A.I. Artificial Intelligence (2001) | `ai-artificial-intelligence/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 1, 13) |
| Independence Day | `independence-day/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Judge Dredd (1995 film) | `judge-dredd/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 1) |
| Free Guy | `free-guy/` | UWI v1.26 | Axioms 1–4 | Key question 2 (Questions 1, 13) |
| Man of Steel (2013) | `man-of-steel/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 1, 13) |
| Pacific Rim | `pacific-rim/` | UWI v1.26 | Axioms 1–4 | Key question 2 |
| Tron (1982 film) | `tron/` | UWI v1.26 | Axioms 1–4 | Key question 1 (Question 1) |
| Chappie | `chappie/` | UWI v1.26 | Axioms 1–4 | Key question 4 (Questions 1, 13) |
| The Hitchhiker's Guide to the Galaxy (2005 film) | `the-hitchhikers-guide-to-the-galaxy/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| The Creator (2023) | `the-creator/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Questions 1, 13) |
| Hancock | `hancock/` | UWI v1.26 | Axioms 1–4 | Key question 3 |
| Radar (Okko series) | `radar/` | UWI v1.26 | Axioms 1–4 | Key question 2 (Question 13) |
| Men in Black (trilogy) | `men-in-black/` | UWI v1.26 | Axioms 1–4 | Key question 5 (Question 3) |
| Childhood's End (novel) | `childhoods-end/` | UWI v1.26 | Axioms 1–4 | Key question 3 (Question 13) |
| The Wandering Earth 2 | `the-wandering-earth-2/` | UWI v1.26 | Axioms 1–4 | Key questions 4, 5 (Questions 1, 3, 13) |
| Moonfall | `moonfall/` | UWI v1.26 | Axioms 1–4 | Key questions 4, 6 (Questions 1, 13) |
| Spellbinder: Land of the Dragon Lord | `spellbinder-dragon-lord/` | UWI v1.26 | Axioms 1–4 | Key questions 1, 2 (Question 11) |
| The 10th Kingdom | `the-10th-kingdom/` | UWI v1.26 | Axioms 1–4 | Key question 4 (Question 13) |
| Monday Begins on Saturday | `monday-begins-on-saturday/` | UWI v1.26 | Axioms 1–4 | Key question 5 (Questions 3, 14) |
