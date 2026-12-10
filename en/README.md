# Understanding of World's Interaction

A study of worlds and their interactions: how beings understand what happens, change through contact, and coexist with other forms of Life and civilizations. The project develops the **UWI (Understanding of World's Interaction)** language to describe these processes and test the ontology against fictional worlds, theories, and real-world examples.

**Current version:** UWI v1.26

**Authors:** [Ivan Karev](mailto:ikarev2ai@gmail.com), LLMs Gemini, Kimi, GLM

## Examples in natural language and UWI

### A dialogue between a human and an agent

**Natural language.** A human discusses a question with an AI agent, and the human's understanding changes. This does not mean that the human's understanding has been copied to the agent.

**UWI contour.**

```
H[reader] <> A[assistant]
(H[reader] <> A[assistant]) -> ~H[reader].U
TRANSMIT?(H[reader].U,A[assistant].U) = FALSE
```

### Thanos's superability

**Natural language.** Thanos uses the Infinity Gauntlet and destroys half of Life in the natural world. The large-scale action is described as a subject's superability implemented through an object.

**UWI contour.**

```
C(E[thanos])
E[thanos] <> W/O[infinity_gauntlet]
(E[thanos] <> W/O[infinity_gauntlet]) -> !W/V[half]
```

### Rolling back a simulation

**Natural language.** A player returns a simulation to an earlier state. The state of the simulated world is reversible, but the change in understanding already experienced by the player is not rolled back with it.

**UWI contour.**

```
H[player] <> S(W)
REVERSIBLE?(S(W)@t[1],S(W)@t[0]) = TRUE
REVERSIBLE?(H[player].U@t[1],H[player].U@t[0]) = FALSE
```

## Contents

- `ontology/manifest.md` — the working source of truth for the UWI ontology (all changes to the formalism are made here)
- `ontology/questions.md` — a separate registry of open and closed questions about the ontology
- `worlds/` — worlds used as stress tests for the ontology (each world has a separate directory; the index is `worlds/README.md`, and the templates are `worlds/template.md` and `worlds/template-work.md`; source works belonging to one world are in `works/`)
- `theories/` — the Theory of World Interaction, its questions and hypotheses, and comparisons of external theories with UWI: term sufficiency, axioms, answers, open questions, and sources (index — `theories/README.md`, template — `theories/template.md`)
- `origins/` — studies of how worlds emerge in understanding and through material traces: creators, chronology, sources, and UWI contours (index — `origins/README.md`, universal template — `origins/template.md`; each case has a separate directory)
- `ontology/system-prompt.md` — the system prompt required for sessions with AI agents
- `prompts/` — the published version history of the system prompt and its current snapshot
- `en/` — English translations of published materials with the same logical paths
- `scripts/export_pdf.py` — Markdown → PDF export (technical requirements: `docs/export-requirements.md`)
- `scripts/validate_uwi.py` — automated validation of worlds, their contours, `Basis`, and the index
- `AGENTS.md` — the contract for AI agents working on the project
- `CONTRIBUTING.md` — rules for collaboration, checks, and submitting changes

## Validation

```bash
python3 scripts/validate_uwi.py
python3 web/build.py --languages ru
git diff --check
```

The first command checks mandatory `Basis`, Axiom 4's correspondence to the contours, the index, and notation in every world; substantive review remains mandatory.

## Collaboration

Any participant may add worlds, works, theory descriptions, and studies of world origins, correct documentation, and prepare ontology changes; the `H_author` role is not required to prepare a contribution. Changes undergo shared review. Changes to the manifest are made only at the author's explicit instruction. The version number does not change during a working cycle and increases once at finalization after checking the ontology, questions, theories, and all worlds.

Work is conducted only in Russian sources. English translations and `en/source-hashes.json` are synchronized separately and only upon an explicit user request.

The contribution process is described in [CONTRIBUTING.md](CONTRIBUTING.md); requirements for AI agents are in [AGENTS.md](AGENTS.md).
