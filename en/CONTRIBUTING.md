# Participation in the project

The project is developed collaboratively. Any participant may add worlds, works, and theory descriptions, correct documentation, and propose and prepare changes to the ontology. The `H_author` role is not required to prepare a contribution.

The `H`, `H_author` and `A` roles describe the dialog side rather than the level of access to the content work. The only role limitation is that any change to the manifesto requires a new version and is carried out only at the explicit direction of the author (`H_author`).

## Basic rules

- Source of truth on ontology — `ontology/manifest.md` Do not duplicate its definitions in other documents.
- Open and closed questions are kept separately in `ontology/questions.md`.
- Any meaningful reasoning is tested by the three axioms of section 3 of the manifesto.
- Changes are assessed on the content and undergo general review regardless of the role of the participant.
- Amendments outside the manifesto do not require the author's decision. The merger is performed according to the access rules of the repository.
- Any change to the manifesto is accompanied by a new version and a retest of all worlds. Without an explicit indication of the author, the manifesto does not change the version.
- The contribution prepared by the AI agent is checked by a person before acceptance. The agents follow `AGENTS.md` and `ontology/system-prompt.md`.

## Working arrangements

1. Read `ontology/manifest.md` and related documents.
2. Create a separate branch. If you do not have permission to write to the repository, use a fork.
3. Limit one change to one clear task: the new world, the refinement of ontology, the correction of documentation.
4. Perform checks from the section below.
5. Create a pull request by template: describe the motive, the essence of the change and its relationship with axioms and ontology issues.
6. Participate in peer review: discuss specific formulations, contours, and implications, not the identity of the participant.

## Adding peace

1. Create `worlds/<slug>/README.md` by `worlds/template.md`. Use a unique slug Latin alphabet in the lower case through a hyphen.
2. Make the description self-contained: do not rely on comparisons with other worlds and do not require reading them.
3. Describe the events, UWI circuit, and applicability check. In the 'Civilizations' section, identify specific `Civ`, their role in the plot, and their continuity; explicitly record a negative or undetermined case. Put relations to key questions and open questions in separate sections.
4. For several works of one continuous history, add cards to `works/` by `worlds/template-work.md`. Reset and alternate continuity as separate worlds.
5. Add the world to the `worlds/README.md` index with the current version of ontology.
6. Create an English translation using the same logical path in `en/worlds/`, update `en/worlds/README.md` and write down the hashes of Russian sources in `en/source-hashes.json`.
7. New gaps in ontology are recorded in section 5 `ontology/questions.md` with reference to the world source. Adding and clarifying open questions does not change the version of the manifesto.

## Adding a theory

1. Create `theories/<slug>/README.md` using `theories/template.md`. Do not add a theory to the catalog without a self-contained description and sources.
2. Describe the original propositions in natural language separately from their UWI interpretation. Do not attribute the comparison to the theory's authors.
3. Complete the correspondence table, UWI circuit, sufficiency and axiom checks, answers to key questions, and translation assumptions. Record anything inexpressible as a partial or absent correspondence.
4. Add the theory to the `theories/README.md` index with the current description version.
5. Record new ontology gaps in section 5 of `ontology/questions.md` with a link to the source theory. Adding a theory does not itself change the manifest version.
6. When synchronizing translations, create an English counterpart in `en/theories/` and update the hashes after review.

## Changing ontology

- Any change to `ontology/manifest.md` requires a new version, an explicit indication of `H_author` and a re-check of all worlds. There are no exceptions for small or editorial edits.
- A participant without the role of the author can prepare a proposal. Until the author is explicitly instructed to change the version of the manifesto and its version, do not change it.
- After receiving the instruction, synchronize `ontology/system-prompt.md`, `README.md`, `AGENTS.md`, templates, index, and world descriptions.
- Check each of the three axioms and indicate which worlds confirm the change or reveal the need for it.
- Introduce new concepts through the alphabet of the manifesto. Do not substitute metaphors for ontology.
- Perform consistency checks from `docs/export-requirements.md`, including rechecking all worlds. Do not export PDF without an explicit user request.

## Documentation and processing

- Canonical language — Russian; UWI formulas are written in Latin on the notation of the manifesto and are not translated.
- English translations are placed in `en/` with the same logical paths and slug. The Russian source remains normative; Translation should not add or change meaningful statements.
- If you change the published Russian Markdown review the English counterpart and update it to SHA-256 `en/source-hashes.json`. Do not update the hash without checking the translation.
- Keep the existing structure of files and templates.
- Check relative links, paths, section numbers, and version mentions.
- Do not include generated files from `dist/`.

## Check before pull request

- [ ] The change is consistent with the three UWI axioms.
- [ ] The new world follows the template and is added to `worlds/README.md`; the 'Civilizations' section is complete.
- [ ] The new theory follows the template, is added to `theories/README.md`, and has sources; its original propositions are separated from the UWI interpretation.
- [ ] New open questions are reflected in `ontology/questions.md` with references to sources, without changing the version of the manifesto.
- [ ] Related documents are updated, the old wording does not contradict the new rules.
- [ ] English translations and `en/source-hashes.json` are synchronized with Russian sources. UWI contours unchanged.
- [ ] The `python3 web/build.py` command successfully assembles both language versions. For isolated work on the original, a `python3 web/build.py --languages ru`, check is permissible, but a full assembly is required before acceptance.
- [ ] Any change to the manifesto is accompanied by a new version, an explicit indication of the author and a re-check of all worlds.
- [ ] The `git diff --check` command ends without error.
- [ ] There are no extraneous or generated files in `git status --short`.
- [ ] PDF is created only if there is an explicit user request.

If the item does not apply to the change, mark this in the pull request description.

## Reviewing

All participants can review. Check the self-sufficiency of the description, the correctness of the notation, compliance with the axioms and the completeness of the related edits. Comments should be specific and reproducible.

No author’s approval is required for contributions outside the manifesto. Any change to the manifesto is accepted only with a new version, at the express direction of the author and after re-checking all worlds.
