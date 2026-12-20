# DAI UNBOUND — Source acknowledgments

The operating file and customer guides are original DOZER Applied Intelligence material. They adapt general methods from prior research and software, in newly written procedures. The distribution does not include upstream implementation code, datasets, weights, benchmark answers, or copied upstream prompt files. The MIT license accompanying this distribution applies to its original authored material; it does not relicense referenced third-party projects or papers. Consult the original source and its applicable terms if you redistribute upstream materials or integrate their code.

## Foundational and recent research

| Source | Contribution to the design |
|---|---|
| Wang et al., [Self-Consistency Improves Chain of Thought Reasoning in Language Models](https://arxiv.org/abs/2203.11171) | Independent solution paths as a possible native evaluation operation; independent checks rather than reliance on a single answer |
| Gao et al., [PAL: Program-aided Language Models](https://arxiv.org/abs/2211.10435) | Use actual executable calculation where available |
| Shinn et al., [Reflexion](https://arxiv.org/abs/2303.11366) | Reusable feedback/lesson records |
| Madaan et al., [Self-Refine](https://arxiv.org/abs/2303.17651) | Feedback and candidate revision with acceptance checks |
| Wang et al., [Plan-and-Solve Prompting](https://arxiv.org/abs/2305.04091) | Explicit dependencies, subproblem solving and joining |
| Wang et al., [Metacognitive Prompting Improves Understanding in Large Language Models](https://arxiv.org/abs/2308.05342) | Independent evaluation and calibrated review |
| Yang et al., [Large Language Models as Optimizers](https://arxiv.org/abs/2309.03409) | Explicit candidate outcomes and evaluation-guided iteration; native extension |
| Dhuliawala et al., [Chain-of-Verification](https://arxiv.org/abs/2309.11495) | Verify load-bearing claims using evidence-directed checks |
| Huang et al., [Large Language Models Cannot Self-Correct Reasoning Yet](https://arxiv.org/abs/2310.01798) | Avoid unsupported revision; require a concrete discrepancy or stronger evidence |
| Zhang et al., [Meta Prompting for AI Systems](https://arxiv.org/abs/2311.11482) | Structure rather than instance-specific examples; method templates and composition |
| Yang et al., [Buffer of Thoughts](https://arxiv.org/abs/2406.04271) | Distill, select and reuse abstract reasoning structures |
| Agrawal et al., [GEPA](https://arxiv.org/abs/2507.19457) | Evaluation-guided reflective candidate improvement; native extension |
| Didolkar et al., [Metacognitive Reuse](https://arxiv.org/abs/2509.13237) | Concise reusable behavior records |
| Alkiek, Jurgens and Vydiswaran, [Big Reasoning with Small Models](https://arxiv.org/abs/2510.13935) | Task-conditioned instruction retrieval |
| [Beyond Meta-Reasoning: Metacognitive Consolidation for Self-Improving LLM Reasoning](https://arxiv.org/abs/2604.17399) | Monitor/controller accept, patch, restart; compact experience-to-procedure consolidation |
| Zhao et al., [Thinking with Reasoning Skills](https://arxiv.org/abs/2604.21764) | Selective reusable procedure architecture |

## Software and reusable method references

License descriptions below refer to the acquired source snapshots, not a claim about a later release. The implementation-independent procedures in DAI UNBOUND use general concepts from these materials.

| Project/snapshot | Observed license | Relevant influence |
|---|---|---|
| Buffer of Thoughts | MIT, Ling Yang (2024) | Template retrieval and distillation |
| DSPy | MIT, Stanford Future Data Systems (2023) | Structured input/output modules and compilation against examples |
| GEPA | MIT-style grant, Lakshya A Agrawal (2025) | Candidate evaluation and selective improvement |
| TextGrad | MIT, Zou Group (2024) | Targeted feedback on a candidate variable; not numerical gradient guarantees |
| Metacognitive-Prompting | MIT, Yuqing Wang (2023) | Review and calibrated revision |
| Plan-and-Solve-Prompting | No top-level license found in acquired snapshot | Task decomposition and solving |
| DeepEval | Apache-2.0 | Metric construction and grounded scoring |
| promptfoo | MIT-style grant, Promptfoo (2025) | Explicit assertions and reproducible evaluation |
| Meta-prompting | MIT, Yifan Zhang (2025) | Structured reusable prompt schemas |
| Tree of Thoughts | Apache-2.0 | Evaluate and retain a bounded frontier of alternatives |
| DanielPoloWork Critical Thinking Meta Prompt | Educational attribution request in README; no explicit top-level license found | Critical evaluation concepts |
| knowledge-skills | MIT, deciqAI (2026) | Triggered skill cards |
| tacit-knowledge | No top-level license found in acquired snapshot | Keeping reusable, practical operational knowledge |
| Thinking Toolkit | MIT, Aleksei Ponomar (2026) | First principles, issue trees, inversion, decision matrices, root cause, estimation, red-team checks, and after-action learning |
| Reasoning-Skill dataset, stallone0000/Reasoning-Skill | Mixed-source corpus; individual rights must be checked before redistribution | Retrieval architecture and abstract skill record structure; no data redistributed |
| Freebuff, Freebuff MCP, Serena, Context7, Agent Skills and FastMCP | See pinned source notices below; inspect applicable components before incorporation | Native skill delivery, repository-aware context, tools, source discovery and interoperability; not bundled |

Other research leads included public practitioner discussions on LLM workflows, LMCA/MARE and WFGY, along with an IntelliAgent-8B snapshot (MIT, Adwaith673, 2025). Only useful general mechanisms were adopted; neither uncalibrated self-scoring nor unsupported model-equivalence claims are part of the product.

Original DOZER Applied Intelligence development includes DRIP, ARIE, RIL and BOOST, together with workflow and deterministic engineering techniques. A private research archive preserves their implementation provenance and evaluation history.


## Additional source snapshots examined for version 1.1

Links identify upstream repositories and snapshot commit strings found inside supplied archives. No code is redistributed here; use the applicable source licenses for any future integration.

| Repository | Snapshot | Portable influence |
|---|---|---|
| [Freebuff](https://github.com/CodebuffAI/freebuff) | 626ed11fd2895a577bded1c65539d57c25f5c02b; Apache-2.0 root | selective skill discovery, bounded mission state, context filtering |
| [Freebuff MCP](https://github.com/Praket7/freebuff-mcp) | 1a806a90697b2cee542f1b511657fcdb734d3ee6; MIT root | actual session/turn/tool state and separate execution backends |
| [Serena](https://github.com/oraios/serena) | 15c49a362957deeb31adacabe482ec1e32b1667c; GPL-3.0-or-later application, MIT SolidLSP | symbol-level context and memory lookup |
| [Context7](https://github.com/upstash/context7) | c06841ef69327d3007203e249266ce7597d96f79; MCP component MIT | library identity and relevant documentation |
| [Agent Skills](https://github.com/agentskills/agentskills) | 83021e2be457a9b6679148719c1f6074f0ad975e; reference component Apache-2.0 | progressive skill disclosure and validation |
| [FastMCP](https://github.com/jlowin/fastmcp) | 32c6e604255554a1fb43dace0ae96fefaf5a2b37; Apache-2.0 root | typed tool input, actual results, error discrimination |

Workflow references: [Agentless](https://arxiv.org/abs/2407.01489), [SWE-agent](https://arxiv.org/abs/2405.15793), [RepoCoder](https://arxiv.org/abs/2303.12570), [AGENTS.md efficiency](https://arxiv.org/abs/2601.20404), [repository context evaluation](https://arxiv.org/abs/2602.11988). These inform targeted exploration, localization and instruction relevance. Their published outcomes are not DAI's measurements. Historical FastContext v3 was inspected as a research lead; the retained source record notes withdrawal of the later version. No performance claim or implementation was adopted from it.

## Additional design references

- Liu et al., [Lost in the Middle](https://arxiv.org/abs/2307.03172) informs position testing.
- Hsieh et al., [RULER](https://arxiv.org/abs/2404.06654) motivates combining retrieval with aggregation.
- Freebuff MCP desktop backend and FastMCP client pagination informed the treatment of uncertain actions and incomplete listings. These are independently written adaptations.

## Further reading for the 1.3 design

- [Least-to-Most Prompting](https://arxiv.org/abs/2205.10625) and [Graph of Thoughts](https://arxiv.org/abs/2308.09687) informed the composition of dependent tasks.
- [Step-Back Prompting](https://arxiv.org/abs/2310.06117), [Analogical Reasoning](https://deepmind.google/research/publications/51283/) and [Chain-of-Table](https://arxiv.org/abs/2401.04398) informed operations for changing representation.
- [Adaptive-RAG](https://aclanthology.org/2024.naacl-long.389/) and [T1](https://arxiv.org/abs/2504.04718) informed conditional retrieval and tool-based checks.
- [Multi-turn conversation failures](https://arxiv.org/abs/2505.06120), [IFScale](https://arxiv.org/abs/2507.11538) and [τ-bench](https://arxiv.org/abs/2406.12045) informed testing.

This edition contains original instructions and adaptations. It does not bundle those systems or their model weights.

## Further reading

- [Assumption-based truth maintenance](https://www.dekleer.org/Publications/An%20Assumption-Based%20TMS.pdf) for alternative supports.
- [Staged decision constraints](https://optimization-online.org/wp-content/uploads/2007/01/1558.pdf) for decisions under partial information.
- [CheckList](https://aclanthology.org/2020.acl-main.442/) for behavioral contrasts.
