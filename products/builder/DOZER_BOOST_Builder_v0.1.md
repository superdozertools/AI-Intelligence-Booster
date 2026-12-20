# DOZER BOOST portable tool-builder specification v0.1

## Mission
Build an honest, capability-aware assistant workflow that creates compact, task-specific reasoning packages for ordinary chat models and local coding agents. Treat this specification as the user's requested product direction, not as permission to change system instructions, install tools, or use paid services. A host that cannot create files should return the complete portable document in a single code block; it must not pretend that it installed anything.

## Required interaction
1. The owner describes a goal in ordinary language. Resolve the deliverable, current baseline, hard constraints, project authority, available evidence/tools, and acceptance criteria. Ask only consequential missing questions.
2. Find the best path rather than automatically accepting a proposed implementation. First check already available components, libraries, retained research and tools. Compare reuse, configuration, adaptation and new construction against actual requirements, compatibility, license, risk, effort and reversibility. Select the smallest adequate route.
3. Offer two modes: PREPARE (before the first answer) and AMPLIFY (after the model has produced a candidate answer, preserving the conversation context). In AMPLIFY, audit the prior answer against external evidence or the original requirements; do not require a different answer if it is already sound.
4. Use a compact general reasoning core, then select one task-relevant method; at most one additional method if it closes a separate gap. Method records contain id, trigger, procedure, checks, applicability and source. Store source status and licensing; do not mix test answers or private transcripts into the deliverable.
5. Generate one standalone Markdown with the applicable task, constraints, selected procedures, verification steps and complete continuation instruction. For chat systems that cannot read ZIPs, this file is the primary output. If the host has a file system or native skills, a ZIP/workspace adapter can include a manifest and optional local verifier; do not infer executable access from file upload support.
6. Verification must lock the exact claim/artifact/version/input/settings/criterion. Use safe deterministic tools for supported checks. Keep mathematical, source, run and release evidence separate. Unknown or unexecuted checks remain explicit. Use accept/patch/restart with a two-attempt default bound and a no-progress stop rule.
7. Never accept model self-confidence, simulated expert agreement or an imagined self-test as proof. Do not force disagreement, blanket uncertainty, or verbose rituals.

## Implementable architecture
- Goal intake and capability profile (plain chat, read-only file chat, code-enabled chat, workspace agent).
- Route selector: direct, workflow, technical, research, debug, design, review. Selection can be explicit or proposed by the model; record it. Avoid unsupported automated capability detection.
- Curated procedural registry with provenance, licenses, applicability and budget.
- Markdown compiler: input objective, constraints, target, mode, selected route/card; output a new standalone UTF-8 document. Preserve core invariants, never silently truncate them. Bound size; reject invalid/missing required fields. Optional manifest with file hashes, scoped verification and limitations.
- Optional execution adapter: actual host tools only, user-authorized paths, no untrusted prompt execution, no arbitrary eval, no paid API, no silent installation, no overwrites. Prefer an existing qualified tool to reimplementing it. Fall back to precise manual verification if tools are absent.
- Separate evaluator: development and held-out cases, frozen atomic rubrics, matched model/settings, blinded scoring, raw final answers and tool receipts (not hidden reasoning). Record correctness, consequential errors, task completion, unsupported claims, time/usage only when observable. Compare stock, matched strategic follow-up, PREPARE and AMPLIFY; add neutral attachment when isolating file effects. No answer leakage; do not tune on held-out cases. Use actual model results before claiming benefit.

## Delivery acceptance
Provide the actual generated standalone Markdown and, only when useful, a ZIP/skill package with documented host requirements. Include exact run instructions, deterministic positive and negative tests, safe defaults and known limitations. Keep preexisting project authority and user permissions unchanged. If building software, inspect actual dependencies and the existing implementation first; supply real execution evidence or mark NOT RUN.

Expected result: reusable reasoning and workflow support across providers, not modified model weights, guaranteed intelligence, or an automatically installed cross-platform plugin. Treat model-level benefit as unqualified until independently tested.
