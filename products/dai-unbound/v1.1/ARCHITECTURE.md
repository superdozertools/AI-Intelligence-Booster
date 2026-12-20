# DAI UNBOUND — Architecture and Extension Guide
Version 1.1 • Community development

## 1. Design objective

DAI (DOZER Applied Intelligence) treats intelligence as more than a particular model. A useful system combines a model's flexible interpretation and synthesis with reusable procedures, existing software, reliable data and independently checkable operations. Stable decisions and exact computations can often be expressed as deterministic software rather than repeatedly generated as text. The portable edition packages the part that can be applied directly within a compatible conversation.

The distinction is significant: a prompt containing a slogan about reasoning supplies an objective; a procedure defines how to transform inputs into a result, when it applies, what to check and how to recognize a stopping condition. DAI UNBOUND uses a catalog of such procedures, a selector, shared working state, a correction controller, and a way to consolidate reusable knowledge. The operating file contains the actual procedures, not just their names.

## 2. Logical architecture

```text
User objective + existing conversation + actual artifacts
                     |
              Entry resolver
   START / CONTINUE / AMPLIFY / BUILD / RESEARCH
                     |
        Working state and task contract
                     |
     Claim-level router / procedure selection
          |                          |
    Direct path                 Procedure catalog
                           P01–P34 + relevant inputs
          |                          |
          +----------- Perform -----+
                     |
     Evidence and verification kernel <--> available host tools
                     |
        Monitor --> correction controller
          ACCEPT / PATCH / REBUILD / DEFER
                     |
        Deliver result + continuity where useful
                     |
        Distill reusable lesson when justified
```

These are organizational and behavioral modules of an instruction document. In this edition, the receiving AI interprets them. They are not separately executing agents or software processes. A native implementation could instantiate them as distinct services with structured data and verified tool interfaces.

### 2.1 Entry resolver and working state

The entry mode is inferred from task context rather than an interface setting. START creates a task contract. CONTINUE restores accepted decisions and dependencies. AMPLIFY treats the previous answer as a candidate, not as established truth or disposable work. BUILD prioritizes real artifacts and execution. RESEARCH retrieves and evaluates information relevant to the task.

The state record comprises goal, requirements, inputs and authority, current work state, acceptance criteria, and capability/resource budget. It serves as the common interface between methods. For example, the retrieval procedure supplies evidence to a quantitative method; the result of the quantitative method becomes a conditional claim in the verification kernel. This avoids duplicate work and accidental loss of assumptions.

### 2.2 Method selection

The selector uses the expected deliverable and the main unresolved uncertainty, supplemented by each card's trigger, mandatory inputs, scope, cost and exit. It is hierarchical in use:

1. Resolve task and dependencies.
2. Select the minimal relevant primary procedure.
3. Add procedures only when they provide a distinct result or verification.
4. Route individual consequential claims within mixed tasks.
5. Stop when remaining work cannot materially improve the requested result.

The simple path is intentionally separate. Formal verification is not appropriate for every greeting, rewrite or brainstorm. Conversely, a creative project can contain a calculation or real technical requirement that merits a rigorous check.

The in-document selector uses semantic interpretation from the host. It has no external vector search or exact ranking algorithm. A native adapter can replace that interpretation with explicit structured routing, lexical or embedding retrieval, metadata filters, configurable budget and a fallback selector. It should measure retrieval relevance and negative cases, not simply return the nearest text regardless of applicability.

### 2.3 Procedure map

| Group | Procedure IDs | Concrete work |
|---|---|---|
| Task framing and coordination | P01–P04 | Task contract; dependency graph; backward planning; grounded transformation |
| Evidence and knowledge | P05–P07 | Provenance propagation; primary source retrieval; implementation identity and reachability |
| Quantitative and logical rigor | P08–P15 | Derivation; invariants; metric alignment; index/range coverage; counterexample; uncertainty; score/threshold design; specification trace |
| Discovery, diagnosis and controlled change | P16–P18 | Forward-model discrimination; minimal reproduction; regression-preserving patch |
| Decision and workflow | P19–P22 | Constraint-first choice; exact-target verification; existing-technology route; full resource model |
| Evaluation and delivery | P23–P24 | Controlled comparison; criterion-to-evidence acceptance |
| Creative and communication | P25–P26 | Distinct alternatives; faithful, usable transfer |
| Reconciliation, continuity and improvement | P27–P31 | Independent discrepancy resolution; context pack; amplify; bounded correction; validated lesson |
| Advanced reusable problem-solving | P32–P34 | Constraint propagation and search; scenario estimation; stock/flow and feedback analysis |

The cards intentionally overlap at interfaces, not as repeated instructions. For instance, P08 computes a target; P09 checks that a formula actually represents that target; P10 prevents using a computed statistic as proof of a different property; P20 connects the property to a specific historical claim or measurement. P24 tests the deliverable against acceptance conditions. These are different failure mechanisms.

### 2.4 Verification kernel

The kernel maps the structure of a claim to an appropriate verification operation:

- **Mathematics:** independent derivation, tools if available, units and numerical-domain checks.
- **Implementation:** identify an exact artifact, trace the reachable path, inspect or execute relevant tests.
- **Empirical claims:** measurement or source evidence under defined conditions.
- **Causal claims:** competing mechanisms and discriminating controls.
- **Universal claims:** logical argument or admissible counterexample; sampled tests do not establish a universal theorem.
- **Historical claims:** exact original conditions, not a substitute test.
- **Completion:** the actual output and all explicit requirements.

A key interface is the verification tuple: artifact identity, input, configuration/environment, method, output, unit and criterion. It prevents testing the wrong thing. The provenance distinction prevents a successful calculation from being misrepresented as a measured physical result.

### 2.5 Bounded correction

P30 separates candidate production, condition monitoring and choice of action. The monitor should identify a concrete mismatch, not simply demand an alternative answer. The controller selects ACCEPT, PATCH, REBUILD or DEFER. A patch is admitted only after the actual failed condition and affected regressions are addressed. This avoids treating modification as improvement by default.

This is a behavioral adaptation of staged verification, reflective refinement, metacognitive consolidation and evidence-constrained revision. It is not a claim of independent model sampling inside one chat turn. Native adapters may separately evaluate candidates, use deterministic predicates, cache evaluations, and implement hard iteration/time/cost limits. Those operations must be tied to actual tools.

### 2.6 Reusable learning and context economy

P28 stores only context necessary for the current work: authoritative identities, constraints, decisions, definitions and unresolved obligations. P31 distills transferable methods after evidence-backed successes/failures, with trigger, failure mode, steps, check, cost and scope. It compares meaning and applicability before adding a new card. This prevents the catalog from becoming a pile of redundant rules or a database of benchmark answers.

The document does not persist new knowledge automatically. Export a lesson card, update an authorized artifact, or use a native store when available. Curation should preserve provenance, deduplicate exact and near-equivalent records, distinguish candidate lessons from validated methods, and admit entries only under explicit quality rules.

### 2.7 Workflow selection and intelligence generation

P21 makes existing work an active part of reasoning. It distinguishes direct completion, reuse, configure, integrate/adapt, diagnose, research and invent. A new algorithm is not inherently preferable to a suitable library or existing capability. Required interfaces, licensing, performance, mathematical behavior and compatibility determine when reuse is beneficial.

Section 5 of the operating file is a portable package specification: a task-specific document includes the objective, authoritative context, selected detailed procedures, execution route, acceptance and handoff. It is an instruction-level adaptation of a compiler: the task is resolved into an appropriate bounded context and selected methods. A separate compiler implementation can materialize it reproducibly. Do not require the recipient to possess unavailable references. Embedding necessary method content in a task package is preferable to sending a list of identifiers with no definitions.

## 3. End-to-end worked design examples

These are examples of intended execution, not performance measurements of a host model.

### A. Quantitative verification

A user says a job processes 2,400 records in 8 minutes and asks how long 9,000 similar records will take.

- P08 converts the rate to 300 records/minute, derives 30 minutes under constant-rate conditions and checks units.
- P22 asks whether the estimate must include startup/cleanup, data transfer or bottlenecks. If no evidence supports a separate overhead, the result is conditional.
- P05 preserves the distinction between measured 2,400 records, if provided as a report, and predicted 30 minutes.

For a simple estimate this is sufficient. It does not require a full experimental workflow.

### B. Existing software behavior

A user reports that an application became much slower after an update. Previous advice suggested replacing its database.

- CONTINUE or AMPLIFY recovers the previous observations and retains valid findings.
- P07 identifies the actual version and reachable execution path; P17 captures the original workload, expected/observed behavior and baseline.
- P16 compares predictions of query, cache, I/O, memory, configuration and other plausible causes.
- P20 uses the smallest sufficient matching measurement to determine which cause is supported.
- P18 patches the localized defect if authorized; P24 checks the original slow path and unrelated preserved behavior. P21 favors an existing suitable fix over replacement.

The important change is from confident speculative replacement to evidence-directed intervention.

### C. Creative task with hard constraints

A user wants three original ways to organize a small workshop under a fixed budget, with no permanent alterations. P25 creates distinct concepts, P01 treats budget and permanence as hard constraints, P19 compares feasible options, and P08 checks any cost arithmetic. The output remains a practical creative design rather than a formal scientific report.

### D. Complex allocation or puzzle

P32 represents legal states, propagates constraints, branches only at unresolved choices, evaluates feasible alternatives and replays the final solution. A text-only host may explore a few branches or derive a proof; an available code environment can implement exhaustive enumeration for a small finite problem. The method distinguishes a bounded search that found no solution from a proof of infeasibility.

### E. Existing result improvement

The previous answer includes a strong design but an invalid metric formula. P29 preserves the design, selects P09 to verify the definition, P10 to realign the metric, P15 to trace dependent thresholds, and P30 to patch and verify the affected sections. The complete revised result replaces only what needed changing.

## 4. Add a procedure

Procedures should be self-contained enough to perform their job. Do not add a restatement of “be accurate” or duplicate an existing card.

Use this format:

```markdown
### P35 — Descriptive procedure name
**Trigger:** the job, uncertainty, failure pattern and when to invoke it.
**Inputs:** required context, artifacts, data, tools or assumptions.
1. A concrete transformation, test or decision step.
2. A concrete subsequent operation with defined semantics.
3. A boundary check, negative control or observable verification.
**Exit:** the usable output and stop condition.
```

For a native library, retain additional metadata separately:

```json
{
  "id": "P35",
  "revision": 1,
  "title": "Example method",
  "triggers": ["specific target capability"],
  "exclusions": ["conditions where method does not apply"],
  "requires": ["typed input or capability"],
  "depends_on": ["P05"],
  "procedure": ["ordered operation"],
  "check": ["observable condition"],
  "exit": "result type and stop condition",
  "cost_class": "small",
  "provenance": ["source or original derivation"],
  "verification_cases": ["positive", "negative", "boundary"]
}
```

The JSON illustrates an extension interface; an integration must implement and validate the actual schema before calling it executable. The Markdown release uses readable cards instead of requiring the receiving AI to parse JSON.

### Extension rules

- Preserve stable IDs; add new IDs for distinct methods. If splitting a card, keep its old ID mapped to the compatible replacement.
- Add a selector entry only when the routing conditions are distinct and discriminative.
- Define an actual operation with explicit inputs and checks. If the method depends on a search engine, code interpreter, database, or other external tool, supply a conditional path for hosts without it.
- Define exclusion/stop conditions so the method does not interfere with routine or creative work.
- Compare against adjacent existing cards: merge if they solve the same problem, compose when they solve distinct problems, or state the difference.
- Keep small examples original and distinct from held-out test cases. Do not include benchmark answers in operating files.
- Document source attribution and dependencies outside operational guidance.
- Update the version, release manifest and extension guide when distributing modifications.

### Example extension: cache invalidation eligibility

A specialized software edition might add a method: identify the full semantic cache key (source identity, method version, parameters, environment and relevant dependency state); validate freshness; invalidate on required changes; test both reuse and invalidation. A generic caching instruction is not enough because it may reuse stale results. This method would route after P07/P21 and check P18/P24.

## 5. Native and executable extension paths

The following are distinct implementation targets, not requirements for using the Markdown.

| Capability | Portable file | Native/runtime implementation |
|---|---|---|
| Task routing | Host interprets selectors and cards | Structured classifier/rules with measured positive/negative routes |
| Procedure selection | Relevant cards within supplied context | Indexed records, retrieval ranking, filters, context budget, fallback |
| Exact arithmetic | Use existing permitted calculator/code or checkable derivation | Typed functions, dimensional checks, regression tests |
| Evidence | Track sources actually present | Artifact manifests, reproducible logs, file/hash verification |
| Correction | Interpret monitor/controller steps | Explicit status machine, candidate snapshots, acceptance predicates and resource limits |
| Consolidation | Export a reusable lesson on request | Persistent knowledge store, provenance, deduplication and guarded admission |
| Package generation | Produce self-contained task document | Deterministic template/compiler with input schemas and output validation |
| Workflow | Select a route and execute available actions | Tool adapter, dependency graph, permissions, checkpoints and execution receipts |
| Comparison and optimization | Design the test and interpret evidence | Isolation, scorer, frozen tasks, recorded raw outputs, bounded search over variants |

A suitable native stack may reuse a lightweight text index (such as SQLite FTS5) for a curated procedure library, a deterministic verifier, the host's file/command tools, and optional existing agent skill formats. A retrieval system needs actual indexing, actual retrieval calls and versioned content. A correction state machine needs actual transition guards and recorded state. An optimizer needs a development set, evaluation functions, candidates and a protected evaluation set. Do not label prose descriptions as implementing these systems.

For a host-specific skill, keep the route and selected procedure interface compatible with the host. Separate the always-active small entry file from on-demand references, if the host supports that. Provide skill metadata, dependencies and explicit invocation; test discovery and activation in the real host. Use the complete portable file for ordinary chats without an external skill loader.

## 6. Evaluate improvements

A contributor should be able to demonstrate the difference made by a specific change.

1. Write down the hypothesis: which procedure or failure pattern is improved, for which types of task, with what potential downside?
2. Choose held-out tasks representing both the intended target and ordinary cases where the method should not interfere. Freeze outcome-based scoring before generating answers. Include positive, negative and ambiguity/boundary cases.
3. Validate the scorer with known correct and incorrect answers. Check meanings rather than requiring the product's vocabulary.
4. Compare baseline and candidate on identical prompts, model/settings, available tools and fresh equivalent context. Include a neutral attachment control when assessing prompt-file effects; for post-response enhancement, give the same follow-up to comparison arms.
5. Archive raw outputs, configuration, attachment versions/hashes and observed time/token/tool usage where available. Blind judge to condition where feasible; score correctness, material critical errors and completion first, verbosity/effort/cost second.
6. Repeat across tasks and runs before drawing general conclusions. Analyze paired differences at the task level, accounting for repeated runs. Report shortfalls and uncertainty. Keep development examples separate from held-out tasks.
7. Promote a change only after it satisfies predeclared criteria; retain a prior version when the evidence does not support replacement.

A useful report contains model and host identity (as observable), exact product revision, task set and evaluation version, matched conditions, per-task results, effect sizes, uncertainty, negative cases, and a link to reproducible evidence. Do not conflate authoring checks with model behavior, or a successful run on one host with compatibility across all hosts.

## 7. Directions for community extensions

- Specialized procedure libraries for education, science, software, accessible decision support, research or creative workflows.
- Task-specific package compilation that reduces unnecessary context while preserving definitions and controls.
- Verified local tool and skill adapters; native discovery and safe execution.
- Stronger deterministic verification units for arithmetic, formats, domain-specific invariants and tests.
- Improved method indexing, retrieval relevance and contamination prevention.
- Controlled comparisons of entry modes, procedure selection, context size and the effect of corrections.
- Evidence-based procedure consolidation and optimization with explicit regression protection.

No model family or paid service is required by the document architecture. Contributors can explore which contexts and hosts benefit from which procedures. Preserve useful baseline behavior and share reproducible outcomes.

See `SOURCE_NOTICES.md` for research influences. The original operating file and its customer documentation are designed for modification and redistribution under the accompanying license.


## Version 1.1 additions

The primary release retains the five implicit entry paths and all 34 detailed procedures. No user mode selection is required. The expanded file adds scoped skill/tool discovery, exact-version documentation and symbol-level exploration, clear tool-failure discrimination, explicit evidence states, correction attempt limits, and a conditional signal/engineering reference.

A compact architectural alternative was developed, but it is not the primary consumer file: reducing the document is not known to improve effectiveness, and weaker models may need the explicit detailed procedures. The framework instead selects relevant procedures at task time. An actual host-native compiler could later reduce input context selectively, but it must be qualified for omissions and performance before deployment. The target model's tokenizer and comparative trials remain separate experimental work.

See [WORKFLOW.md](WORKFLOW.md), [DEVELOPER.md](DEVELOPER.md) and [TESTING.md](TESTING.md) for practical guidance.
