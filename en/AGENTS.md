# AGENTS.md

The project **Understanding of World's Interaction** is a formalism of interworld interactions, the evolution of understanding, and engagement with other Life. The core of the project is the **UWI (Understanding of World's Interaction)** language; the current version is **UWI v1.26**.

## Sources of truth

- **UWI ontology** (alphabet, key questions, axioms, protocol) — **`ontology/manifest.md`**. All work on the formalism is done only there.
- **Registry of open and closed questions** — **`ontology/questions.md`** (sections 5–6).
- **Worlds** (examples, stress tests) — **`worlds/`** (each world is a separate directory with `README.md`).
- **World origins** (creation histories, creators, traces, and reconstructions in UWI terms) — **`origins/`** (each case is a separate directory with `README.md`; documents only, not published on the site).
- **Theories** (the separate Theory of World Interaction, its questions and hypotheses, and comparisons of external theories with UWI) — **`theories/`** (each theory is a separate directory with `README.md`).
- **System prompt for agents** — **`ontology/system-prompt.md`** (see below, mandatory).
- **History of system prompts** — **`prompts/`**; the current snapshot matches the mandatory prompt, and previous versions are preserved without overwriting.
- **English translations** — **`en/`**; mirror paths correspond to canonical Russian sources, and `en/source-hashes.json` records their synchronization.

## Mandatory interaction protocol

At the beginning of any work session, the agent **must apply the system prompt from `ontology/system-prompt.md`** (SYSTEM_PROTOCOL: UWI v1.26, Interworld Compressed Mode). This includes:

- **clarifying the user's role at the start** (`USER_ROLE: H | H_author | A?`, default `H` — an ordinary human) using the presets in `ontology/manifest.md` (section 4); the role describes the dialogue party and does not limit the right to make changes;
- the role model: the user follows a preset from section 4 of the manifest, and the agent is an interaction participant (`A ∈ D`, `<>`);
- **textual interaction protocol** — mandatory according to `ontology/manifest.md` (section 1.7) and `ontology/system-prompt.md`;
- no speculation about the internal structure of `H.U` (human understanding is an indivisible “black box”).

The agent takes complete ontology definitions from `ontology/manifest.md` and question statuses from `ontology/questions.md`, without retelling them from memory.

## The agent's role in the project

The agent helps develop UWI notation, check examples against axioms, analyze ontology stress tests, and maintain documentation. Every argument is validated against the four axioms in `ontology/manifest.md` (section 3).

## Repository structure

- `AGENTS.md` — this file (the contract for agents)
- `README.md` — a brief project description
- `CONTRIBUTING.md` — the collaboration process and change requirements
- `.github/pull_request_template.md` — the pull request checklist
- `ontology/manifest.md` — the working source of truth for the UWI ontology
- `ontology/questions.md` — the registry of open and closed questions
- `worlds/README.md` — the world catalog (index)
- `worlds/<slug>/README.md` — a self-contained world description
- `worlds/<slug>/works/<work-slug>.md` — a description of an individual source work
- `worlds/template.md` — the new-world template
- `worlds/template-work.md` — the work template for `works/`
- `origins/README.md` — the catalog of world-origin studies
- `origins/<slug>/README.md` — a self-contained study of a specific world's creation
- `origins/template.md` — the universal template for studying world origins
- `theories/README.md` — the catalog of theories, questions, and hypotheses (index)
- `theories/<slug>/README.md` — a self-contained description of a theory, its questions, and hypotheses
- `theories/template.md` — the theory description template
- `ontology/system-prompt.md` — the mandatory system prompt for agent sessions
- `prompts/README.md` — the published prompt history index
- `prompts/v<version>.md` — the immutable snapshot of the corresponding prompt version
- `en/` — English translations with the same logical paths and slugs
- `en/source-hashes.json` — SHA-256 hashes of the Russian sources on which translations are based
- `docs/export-requirements.md` — technical PDF export requirements
- `scripts/export_pdf.py` — Markdown → PDF export
- `scripts/validate_uwi.py` — validation of mandatory `Basis`, Axiom 4 contours, the index, links, and world notation
- `openspec/` — OpenSpec development specifications and changes
- `web/` — the generator, templates, and resources for the static HTML site
- `.github/workflows/html-pages.yml` — build and publication of the site on GitHub Pages
- `dist/` — export results (ignored by git)

## Export

PDF is exported **only upon an explicit user request**. Changing the manifest or its version does not itself trigger export. Technical requirements and the version-consistency checklist are in `docs/export-requirements.md`.

## HTML site

Site development is managed through OpenSpec in `openspec/`; implementation is in `web/`. Ontology, worlds, and theories remain in Markdown and are not manually duplicated in HTML. The site is built with `python3 web/build.py` into the ignored `dist/html/`: the Russian version retains current URLs, and English is placed under `/en/`. To work only with the original, use `python3 web/build.py --languages ru`; local launch and publication instructions are in `web/README.md`. Run `python3 scripts/validate_uwi.py` before building and committing changes to worlds.

## Conventions

- The canonical language of the project and documentation is Russian; English translations are in `en/` and do not create an independent ontology. UWI formulas are written in Latin according to the manifest notation and remain unchanged in every translation.
- Descriptions are maintained in two consistent parts: natural language and UWI terms; metaphorical words must not replace ontology concepts. UWI contours use only Latin letters, digits, and ontology special characters; `[]` denotes qualifiers and lists, `{}` sets; `_` is allowed only inside `[]` in place of a space.
- New concepts are introduced only by expanding the alphabet in `ontology/manifest.md`; historical version notes are not added to term definitions or headings.
- **Adding worlds, works, theory descriptions, world-origin studies, and edits outside the manifest does not require the author role.** Participants of any role work through the shared contribution and review process in `CONTRIBUTING.md`.
- **Changes to `ontology/manifest.md` are made only at the explicit instruction of the author (`USER_ROLE: H_author`, section 4 of the manifest).** The version number does not change during a working cycle and increases once at finalization after checking the ontology, questions, theories, and all worlds. Without the author's instruction, the manifest must not be changed; other participants may prepare proposals.
- Every new example from a fictional world is documented as a stress test in a separate `worlds/<slug>/README.md` directory using `worlds/template.md`: the description is self-contained (without references to other worlds), the main part contains natural language + a UWI contour + an ontology check, the 'Civilizations' section explains specific `Civ` and their influence, the 'Bases of development (`Basis`)' section justifies their development bases, the answers section contains all seven key questions in order, and open questions are separated. The new world is added to `worlds/README.md`.
- Several works of one continuous history are described within one world in `works/` using `worlds/template-work.md`; each work includes the author when known, type, description version, events, UWI contour, and contribution to the shared stress test. The root description remains a self-contained synthesis of sources. Reboots and alternative continuities are separate worlds.
- Each world-origin study is documented in `origins/<slug>/README.md` using the universal `origins/template.md` and added to `origins/README.md`. The template contains no specific worlds or creators and supports individual and collaborative creation. Each case documents chronology, roles, and traces, separates sources from UWI interpretation, marks unknowns as `UNKNOWN`, and links to an existing description in `worlds/` without identifying different continuities. This section exists only in documents; the site is not changed without a separate decision.
- Each theory is documented in `theories/<slug>/README.md` using `theories/template.md` and added to `theories/README.md`. For every theory, original propositions are separated from UWI interpretation, with sources, concept correspondences, sufficiency, axioms, answers, and open questions. The Theory of World Interaction contains its own hypotheses and answers to the UWI key questions; all hypotheses are explicitly separated from canonical axioms. Describing a theory does not change the manifest version unless the ontology itself changes.
- Examples from worlds and theory comparisons are related to the key questions (section 2 of the manifest).
- During a working cycle, all worlds are checked without edits first. After the ontology stabilizes, all world and work descriptions are updated; the version is not finalized until this check is complete.
- Ontology gaps discovered in worlds and theories are recorded in section 5 'Open questions' of `ontology/questions.md` in natural language and with a UWI contour, with links to sources. Adding, refining, and closing questions during a working cycle does not change the version number.
- The current snapshot `prompts/v<version>.md` is updated alongside `ontology/system-prompt.md` during a working cycle and must match it byte for byte; its entry in `prompts/README.md` is preserved. Finalized and previous snapshots are not overwritten. English prompt history in `en/prompts/` is updated upon an explicitly requested translation synchronization.
- Work is conducted only in canonical Russian Markdown. English translations and SHA-256 hashes in `en/source-hashes.json` are synchronized as a separate change **only upon an explicit user request**; until then, `en/` is not changed. Mechanically updating a hash without reviewing the translation is prohibited. Translating the manifest does not change its version; substantive edits are made only in the canonical Russian manifest under the rules above.
- Russian-language work uses `python3 web/build.py --languages ru`. The full bilingual build is mandatory after an explicitly requested synchronization of English translations.
- Ontology is not duplicated in AGENTS.md — only links to `ontology/manifest.md` are used.
