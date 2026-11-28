# AGENTS.md

The project **Understanding of World's Interaction** — formalism of interworld interactions, evolution of understanding and conjugation with another Life. The core of the project — language **UWI (Understanding of World's Interaction)**, The current version is **UWI v1.19**.

## Sources of truth

- **Ontology UWI** key issues, axioms, protocol) — **`ontology/manifest.md`**. All the work on formalism is done only in it.
- **Register of open and closed questions** — **`ontology/questions.md`** (sections 5-6).
- **Worlds** (examples, stress tests) — **`worlds/`** (each world — a separate directory with `README.md`).
- **System prompt for agents** — **`ontology/system-prompt.md`** (see para. Below, mandatory.
- **History of system prompts** — **`prompts/`**; The current image coincides with the mandatory prompt, the previous versions are saved without overwriting.
- **English translations** — **`en/`**; mirror paths correspond to canonical Russian sources, and `en/source-hashes.json` records their synchronization.

## Mandatory protocol of interaction

At the beginning of any work session, the agent **must apply the system prompt from `ontology/system-prompt.md`** (SYSTEM PROTOCOL: UWI v1.19, Interworld Compressed Mode). This includes:

- **Clarification of the user role at the start** (`USER_ROLE: H | H_author | A?`, ), by default, H — is simply a person by preset from `ontology/manifest.md` (Section 4); The role describes the side of the dialogue and does not limit the right to make changes;
- role model: user — preset from section 4 of the manifesto, agent — interaction participant (`A ∈ D`, `<>`);
- output format **in agent-to-human responses (A →H)**: first line[CHK: MATCH? = TRUE | MATCH? = FALSE: <essence> | MATCH? = UNKNOWN: <what is missing>]>, then 3-5 short bullites (up to 120 words); `MATCH? = TRUE' — only local report, not proof of mutual understanding violation of an explicit protocol rule, including Axiom 1, is denoted `[CHK: PROTOCOL VIOLATION: <violated rule>]`;
- Prohibition of speculation about the internal structure of H.U. (understanding man — indivisible "black box").

The agent takes the full definitions of ontology from `ontology/manifest.md`, and the statuses of the questions — from `ontology/questions.md`, without retelling them from memory.

## The role of the agent in the project

The agent helps develop UWI notation, check examples for axioms, disassemble ontology stress tests and maintain documentation. Validation of any reasoning — on the three axioms of `ontology/manifest.md` (Section 3).

## Structure of the repository

- `AGENTS.md` — This file (contract for agents)
- `README.md` — A brief description of the project
- `CONTRIBUTING.md` — Collaboration process and change requirements n
- `.github/pull_request_template.md` — Checklist pull request
- `ontology/manifest.md` — Working Source of Truth for UWI Ontology
- `ontology/questions.md` — Register of open and closed questions
- `worlds/README.md` — catalogue of worlds (index)
- `worlds/<slug>/README.md` — description of the world (self-sufficient)
- `worlds/<slug>/works/<work-slug>.md` — description of the individual work-source of the world
- `worlds/template.md` — A new world description template
- `worlds/template-work.md` — template for the description of the work `works/`
- `ontology/system-prompt.md` — mandatory system prompt for sessions with agents
- `prompts/README.md` — Published History Index
- `prompts/v<version>.md` — an immutable snapshot of the corresponding version of the prompt
- `en/` — English translations with the same logical paths
- `en/source-hashes.json` — SHA-256 Russian sources on which translations are based
- `docs/export-requirements.md` — Export specifications in PDF
- `scripts/export_pdf.py` — export markdown → PDF
- `openspec/` — Development specifications and changes in OpenSpec
- `web/` — Generator, templates and resources of a static HTML site
- `.github/workflows/html-pages.yml` — Build and publish a site on GitHub Pages
- `dist/` — export results (in .gitignore)

## Exports

PDF is exported **only upon explicit user request**. Changing the manifesto or its version does not in itself trigger exports. Technical Requirements and Consistency Checklist of — in `docs/export-requirements.md`

## HTML

The site is developed through OpenSpec in `openspec/`; The implementation is in `web/`. Ontology and worlds remain in Markdown files and are not duplicated manually in HTML. The site is collected by the `python3 web/build.py` command in the ignored `dist/html/`: the Russian version is saved on the current URL, the English version is placed under `/en/`. To work only with the original, `python3 web/build.py --languages ru`; is used; instructions for local launch and publication — in `web/README.md`.

## Agreements

- The canonical language of the project and documentation — Russian; English translations are in `en/` and do not create an independent ontology. UWI formulas are written in Latin on the notation of the manifesto and in all translations remain unchanged.
- The description is conducted in two agreed sections: in natural language and in terms of UWI; Metaphorical words should not replace the concepts of ontology. UWI contour uses only the Latin alphabet, numbers and special symbols of ontology. `[]` specifies and lists, `{}` — sets; `_` is allowed only inside `[]` instead of space.
- New concepts are introduced only through the extension of the alphabet to `ontology/manifest.md` indicating the version (the next — v1.20).
- **Adding worlds, works and edits outside the manifesto does not require the role of author.** Participants in any role work through an overall contribution and review process from `CONTRIBUTING.md`.
- **Any change `ontology/manifest.md` requires a new version of the manifesto and a re-check of all worlds.** Such a change is made only at the express direction of the author (`USER_ROLE: H_author`, section 4 of the manifesto). Without this indication, the manifesto and version should not be changed; Participants in other roles can prepare proposals.
- Any new example from the art worlds is designed as a stress test in a separate directory `worlds/<slug>/README.md` according to the `worlds/template.md`: template: the description is self-sufficient (without reference to other worlds), the main part — natural language + contour in the UWI notation + ontology test, communication with key issues and open questions — in separate sections. The new world is added to the `worlds/README.md`. index.
- Several works of the same continuous history are described within the same world in `works/` on the pattern `worlds/template-work.md`; Each work contains the author, if known, type, description version, event, UWI outline and contribution to the overall stress test. The root description remains a self-sufficient synthesis of sources. The restart and alternate continuity are framed as separate worlds.
- Examples from the worlds relate to key issues (section 2 of the manifesto).
- When changing the version of the ontology, all worlds in `worlds/` are checked again for compliance with the new version.
- Ontology gaps found in the worlds are recorded in section 5 "Open questions" `ontology/questions.md` in natural language and with the UWI contour, with references to source worlds. Adding and clarifying open questions does not change the version of the manifesto. Closing by changing the ontology requires a new version.
- When changing the version of the system prompt, a new shot `prompts/v<version>.md` and an entry in `prompts/README.md`; are added; The previous pictures are not overrecorded. The current image should coincide with `ontology/system-prompt.md`. English history in `en/prompts/` follows the same rules.
- When you add or change the published Russian Markdown, the English analogue and SHA-256 are updated in `en/source-hashes.json`. in the same change. Mechanical updating of the hash without revision of the translation is prohibited. Translation of the manifesto does not change its version. Substantive edits are made only in the canonical Russian manifesto according to the rules above.
- Ontology in AGENTS.md does not duplicate — only links to `ontology/manifest.md`.
