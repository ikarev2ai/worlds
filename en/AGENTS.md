# AGENTS.md

The project **Understanding of World's Interaction** — formalism of interworld interactions, evolution of understanding and conjugation with another Life. The core of the project — language **UWI (Understanding of World's Interaction)**, The current version is **UWI v1.24**.

## Sources of truth

- **Ontology UWI** key issues, axioms, protocol) — **`ontology/manifest.md`**. All the work on formalism is done only in it.
- **Register of open and closed questions** — **`ontology/questions.md`** (sections 5-6).
- **Worlds** (examples, stress tests) — **`worlds/`** (each world — a separate directory with `README.md`).
- **Theories** (UWI's own research program, its questions and hypotheses, and comparisons of external theories with UWI) — **`theories/`** (each theory has a separate directory with `README.md`).
- **System prompt for agents** — **`ontology/system-prompt.md`** (see para. Below, mandatory.
- **History of system prompts** — **`prompts/`**; The current image coincides with the mandatory prompt, the previous versions are saved without overwriting.
- **English translations** — **`en/`**; mirror paths correspond to canonical Russian sources, and `en/source-hashes.json` records their synchronization.

## Mandatory protocol of interaction

At the beginning of any work session, the agent **must apply the system prompt from `ontology/system-prompt.md`** (SYSTEM PROTOCOL: UWI v1.24, Interworld Compressed Mode). This includes:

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
- `theories/README.md` — catalog of theories, questions, and hypotheses (index)
- `theories/<slug>/README.md` — self-contained description of an individual theory, its questions, and hypotheses
- `theories/template.md` — theory description template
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

Website development is managed through OpenSpec in `openspec/`; the implementation is in `web/`. The ontology, worlds, and theories remain in Markdown files and are not manually duplicated in HTML. The site is built with `python3 web/build.py` into the ignored `dist/html/`: the Russian version retains the current URLs, while English is placed under `/en/`. To work with the original only, use `python3 web/build.py --languages ru`; local launch and publishing instructions are in `web/README.md`.

## Agreements

- The canonical language of the project and documentation — Russian; English translations are in `en/` and do not create an independent ontology. UWI formulas are written in Latin on the notation of the manifesto and in all translations remain unchanged.
- The description is conducted in two agreed sections: in natural language and in terms of UWI; Metaphorical words should not replace the concepts of ontology. UWI contour uses only the Latin alphabet, numbers and special symbols of ontology. `[]` specifies and lists, `{}` — sets; `_` is allowed only inside `[]` instead of space.
- New concepts are introduced only by expanding the alphabet in `ontology/manifest.md` with a version number (next is v1.25).
- **Adding worlds, works, theory descriptions, and edits outside the manifest does not require the author role.** Participants of any role work through the shared contribution and review process in `CONTRIBUTING.md`.
- **Any change `ontology/manifest.md` requires a new version of the manifesto and a re-check of all worlds.** Such a change is made only at the express direction of the author (`USER_ROLE: H_author`, section 4 of the manifesto). Without this indication, the manifesto and version should not be changed; Participants in other roles can prepare proposals.
- Every new example from a fictional world is documented as a stress test in a separate `worlds/<slug>/README.md` directory using `worlds/template.md`: the description is self-contained (without references to other worlds), the main part contains natural language + a circuit in UWI notation + an ontology check, the 'Civilizations' section explains specific `Civ` and their influence, the 'Bases of development (`Basis`)' section justifies their bases of development, the answers section contains all seven key questions in order, and open questions are separated. The new world is added to the `worlds/README.md` index.
- Several works of the same continuous history are described within the same world in `works/` on the pattern `worlds/template-work.md`; Each work contains the author, if known, type, description version, event, UWI outline and contribution to the overall stress test. The root description remains a self-sufficient synthesis of sources. The restart and alternate continuity are framed as separate worlds.
- Each theory is documented in `theories/<slug>/README.md` using `theories/template.md` and added to `theories/README.md`. For an external theory, its original propositions are separated from the UWI interpretation, with sources, concept correspondences, sufficiency, axioms, answers, and open questions specified. UWI theory contains the current key questions and its own hypotheses; all hypotheses are explicitly separated from canonical axioms. Describing a theory does not change the manifest version unless the ontology itself changes.
- Examples from worlds and theory comparisons are related to the key questions (section 2 of the manifest).
- When changing the version of the ontology, all worlds in `worlds/` are checked again for compliance with the new version.
- Gaps in the ontology discovered in worlds and theories are recorded in section 5, 'Open questions,' of `ontology/questions.md` in natural language and with a UWI circuit, with links to sources. Adding and refining open questions does not change the manifest version; closing them by changing the ontology requires a new version.
- When changing the version of the system prompt, a new shot `prompts/v<version>.md` and an entry in `prompts/README.md`; are added; The previous pictures are not overrecorded. The current image should coincide with `ontology/system-prompt.md`. English history in `en/prompts/` follows the same rules.
- When you add or change the published Russian Markdown, the English analogue and SHA-256 are updated in `en/source-hashes.json`. in the same change. Mechanical updating of the hash without revision of the translation is prohibited. Translation of the manifesto does not change its version. Substantive edits are made only in the canonical Russian manifesto according to the rules above.
- Ontology in AGENTS.md does not duplicate — only links to `ontology/manifest.md`.
