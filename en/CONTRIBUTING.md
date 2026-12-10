# Participation in the project

The project is developed collaboratively. Any participant may add worlds, works, theory descriptions, and studies of world origins, correct documentation, and propose and prepare changes to the ontology. The `H_author` role is not required to prepare a contribution.

The `H`, `H_author`, and `A` roles describe the dialogue party rather than the level of access to substantive work. The only role limitation is that changes to the manifest are made only at the explicit instruction of the author (`H_author`); the version number increases once when the working cycle is finalized.

## Basic rules

- The source of truth for the ontology is `ontology/manifest.md`; do not duplicate its definitions in other documents.
- Open and closed questions are maintained separately in `ontology/questions.md`.
- Every substantive argument is checked against the four axioms in section 3 of the manifest.
- Changes are assessed by content and undergo shared review regardless of the participant's role.
- Changes outside the manifest do not require the author's decision. Merging follows the repository's access rules.
- During a working cycle, the manifest changes without increasing the version number; all worlds are checked before finalization. The manifest is not changed without the author's explicit instruction.
- A contribution prepared by an AI agent is checked by a human before acceptance. Agents follow `AGENTS.md` and `ontology/system-prompt.md`.
- Work is conducted only in Russian sources. English translations and `en/source-hashes.json` are synchronized as a separate change only upon an explicit user request; until then, `en/` remains unchanged.

## Working arrangements

1. Read `ontology/manifest.md` and documents related to the task.
2. Create a separate branch. If you do not have permission to write to the repository, use a fork.
3. Limit one change to one clear task: a new world, an ontology refinement, or a documentation correction.
4. Perform the checks from the section below.
5. Create a pull request using the template: describe the motivation, substance of the change, and its relationship with the axioms and ontology questions.
6. Participate in peer review: discuss specific formulations, contours, and implications, not the participant's identity.

## Adding a world

1. Create `worlds/<slug>/README.md` using `worlds/template.md`. Use a unique lowercase Latin slug with hyphens.
2. Make the description self-contained: do not rely on comparisons with other worlds and do not require reading them.
3. Describe the events, UWI contour, and ontology applicability check. In the 'Civilizations' section, identify specific `Civ`, their role in the plot, and their continuity; explicitly record a negative or undetermined case. Put relations to key questions and open questions in separate sections.
4. For several works of one continuous history, add cards to `works/` using `worlds/template-work.md`. Treat reboots and alternative continuities as separate worlds.
5. Add the world to the `worlds/README.md` index with the current ontology version.
6. Do not create or update an English translation without an explicit request. Upon such a request, synchronize `en/worlds/`, `en/worlds/README.md`, and the Russian source hashes in `en/source-hashes.json` as a separate change.
7. Record new ontology gaps in section 5 of `ontology/questions.md` with a link to the source world. Adding and refining open questions does not change the manifest version.

## Adding a theory

1. Create `theories/<slug>/README.md` using `theories/template.md`. Do not add a theory to the catalog without a self-contained description and sources.
2. Describe the original propositions in natural language separately from their UWI interpretation. Do not attribute the mapping to the theory's authors.
3. Complete the correspondence table, UWI contour, sufficiency and axiom checks, answers to key questions, and translation assumptions. Record anything inexpressible as a partial or absent correspondence.
4. Add the theory to the `theories/README.md` index with the current description version.
5. Record new ontology gaps in section 5 of `ontology/questions.md` with a link to the source theory. Adding a theory does not itself change the manifest version.
6. The English counterpart in `en/theories/` and the hashes are updated after review only upon an explicit translation synchronization request.

## Adding a world-origin study

1. Create `origins/<slug>/README.md` using the universal `origins/template.md`; do not add specific creators or worlds to the template itself.
2. Collect sources on chronology, participants, their roles, and material traces of creation. Do not reconstruct intent solely from the work's content; distinguish recollections, facts, inferences, and UWI interpretation, and mark unknowns as `UNKNOWN`.
3. Use the contour variant for individual, collaborative, or mixed creation. Do not attribute a collaboratively created world to one person and do not introduce `Civ.U`.
4. If the subject is already described in `worlds/`, add a relative link and distinguish continuities. The link does not replace a self-contained creation history.
5. Add the case to the `origins/README.md` index. This section exists only in documents: do not change `web/`, `dist/`, or `en/` without a separate explicit request.

## Changing the ontology

Changes are made only at the explicit instruction of `H_author`; a participant without this role may prepare a proposal. The version number does not change during a working cycle, and historical notes are not added to term definitions.

1. **Check the ontology file.** Check completeness of definitions, syntax and absence of undefined terms, consistency of natural language and contours, the four axioms, seven key questions, links, and Markdown. Correct all discovered contradictions before proceeding.
2. **Check connections with questions and theories.** Compare open and closed questions, sources, and `UNKNOWN` statuses; verify that hypotheses are separated from axioms and theory descriptions use current terms and all seven questions. Register new gaps in `ontology/questions.md`.
3. **Check all worlds without edits.** For each world and its works, record whether it is compatible, requires updating, or loads the ontology. Check contours, bases, bearers, reversibility, and connections with questions. Do not update descriptions at this stage.
4. **Refine the ontology.** Resolve contradictions revealed by the worlds and repeat stages 1–3. If substantive decisions or unregistered gaps remain, continue refinement without finalizing the version.
5. **Decision point.** If the ontology is still changing, return to stage 4. If it is stable, update all descriptions of worlds, works, indexes, templates, questions, and theories to a consistent state. Open questions are permitted only as explicitly registered research limitations, not hidden errors.
6. **Finalization criteria.** After the last ontology change, all worlds have been rechecked; there are no contradictions with axioms, undefined terms, outdated links, or unaccounted descriptions; the Russian build and `git diff --check` pass; the system prompt and current snapshot match. Obtain the author's explicit confirmation and only then increase the version number once, synchronizing Russian version mentions.
7. **After finalization.** New edits begin the next working cycle. English translations are synchronized separately only upon an explicit request. PDF is not exported without an explicit user request.

## Documentation and processing

- The canonical language is Russian; UWI formulas are written in Latin according to the manifest notation and are not translated.
- English translations are placed in `en/` with the same logical paths and slugs. The Russian source remains normative; translation must not add or change substantive assertions.
- Do not change the English counterpart or SHA-256 in `en/source-hashes.json` without an explicit synchronization request. Upon such a request, review the translation and only then update the hash.
- Keep the existing structure of files and templates.
- Check relative links, paths, section numbers, and version mentions.
- Do not include generated files from `dist/`.

## Check before pull request

- [ ] The change is consistent with the four UWI axioms.
- [ ] The new world follows the template and is added to `worlds/README.md`; the 'Civilizations' section is complete.
- [ ] The new theory follows the template, is added to `theories/README.md`, and has sources; its original propositions are separated from the UWI interpretation.
- [ ] The new world-origin study follows the universal template, is added to `origins/README.md`, has sources, and links to an existing description in `worlds/` when available; `web/` and `dist/` are unchanged.
- [ ] New open questions are reflected in `ontology/questions.md` with links to sources, without changing the manifest version.
- [ ] Related documents are updated, and old wording does not contradict the new rules.
- [ ] `en/` and `en/source-hashes.json` are unchanged without an explicit request; upon a requested synchronization, translations are reviewed, hashes updated, and UWI contours preserved.
- [ ] `python3 scripts/validate_uwi.py` passes: mandatory `Basis`, Axiom 4 contours, the index, links, and notation have been checked.
- [ ] For Russian-language work, `python3 web/build.py --languages ru` passes; after an explicitly requested translation synchronization, the full `python3 web/build.py` successfully builds both language versions.
- [ ] The manifest change is made at the author's instruction without changing the number during the working cycle; all worlds and the criteria in 'Changing the ontology' are rechecked before finalization.
- [ ] The `git diff --check` command completes without errors.
- [ ] There are no extraneous or generated files in `git status --short`.
- [ ] PDF is created only upon an explicit user request.

If an item does not apply to the change, note this in the pull request description.

## Reviewing

All participants may review. Check the self-sufficiency of the description, correctness of notation, compliance with axioms, and completeness of related edits. Comments should be specific and reproducible.

Author approval is not required for contributions outside the manifest. Manifest changes are made at the author's explicit instruction; the version is finalized with a new number only after all worlds are rechecked and the working-cycle criteria are met.
