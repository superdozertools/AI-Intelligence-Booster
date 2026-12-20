# Developer and extension guide

## Modify the portable runtime
Use the architecture table as the public interface. The stable procedure IDs P01–P34 are useful for documentation, tests and future adapters. Prefer a narrow addition to an existing method when it addresses the same obstacle.

Propose a method as: trigger; prerequisites; transformation; output and observable stop; failure modes; evidence required; resource use. Test it on a positive, negative and non-intervention task. Preserve earlier useful behaviors and direct-answer handling. Avoid duplication, artificial confidence scores, excessive fields and hidden external prerequisites.

## Native adaptations (optional future development)
A compatible host can provide actual tools and persistence. Separate these from the consumer file:

- Skills: use short trigger descriptions, resolve the appropriate method, load its actual content and associated resources only on demand. Record discovered identity and permission.
- Repository navigation: use symbol and reference lookup where supported, with targeted reads and dependency-aware tests.
- Documentation: resolve the actual library and version before fetching relevant API sections; do not trust a similarly named library.
- MCP: declare tool input/output schemas, handle argument and runtime errors distinctly, scope access and validate returned results. Do not install or invoke arbitrary upstream servers automatically.
- Context compiler: select relevant methods by the goal and constraints, retain the governing kernel and required checks, record the exact selected methods and hashes. Test selection independently, especially omissions and ambiguity. Token claims must use the target tokenizer.
- Native continuation: store compact task/acceptance state with actual artifact IDs; resume only when version and authority are valid. Validate saved/reloaded state, isolate sessions and cancel stale or unauthorized actions.
- Model evaluation: use matched tasks across conditions, protect unseen tasks, record true cost/accuracy and strengthen a candidate only on evidence.

These are design interfaces for future implementations; no native servers or third-party code are bundled. Reference [SOURCE_NOTICES.md](SOURCE_NOTICES.md). Do not treat source inspection as proof of host compatibility.

## Contributor acceptance
The single consumer file remains self-contained. Keep tools and development experiments optional. Re-run structural checks, formula fixtures, prompt adherence trials and no-regression tasks whenever a release changes. Use separate releases and a manifest; never silently overwrite a previous release.
