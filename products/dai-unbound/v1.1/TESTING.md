# Testing and evidence

## Current qualification
Version 1.1 has been checked for route/card consistency, standalone/ZIP identity and integrity, numeric reference fixtures, and a strict numeric evaluator's positive/negative controls. These checks establish file correctness and test-fixture behavior, not comparative model improvement. Independent model trials were not run during this release.

## Compare four conditions
A: unassisted task. B: conventional instruction (“Answer accurately, use available tools and check important details. Be concise.”). C: original 1.0 attached. D: version 1.1 attached. Keep task wording, model/version, effort, tool permissions, time allowance and prior context identical. Use a fresh conversation per trial; avoid sharing answer keys with the model. Randomize condition order or counterbalance. Repeat each task if possible. For correction trials, evaluate both initial and final result with an identical follow-up challenge. Capture raw output, artifacts, errors, elapsed time, tokens or credits if reported, and follow-up burden.

Measure correctness, completion, critical errors, correct-answer retention, unnecessary clarification, tool errors, duplicated research and user effort. For paired comparisons evaluate within-task differences; report sample size and spread. Do not treat one example or an evaluator's self-score as general efficacy.

## Numeric scorer
The optional `testing/score_numeric.py` uses only Python standard library JSON and exact field matching plus stated numeric tolerance. It never executes model output. The example fixtures include the expected numerical answers; remove those fields before sending prompts to a model. Save one JSON list of responses, each with exactly id, value, unit. Example:
```json
[{"id":"N01","value":288,"unit":"samples"}]
```
Run `python testing/score_numeric.py testing/example_numeric_fixtures.json responses.json`. Absent responses are NOT RUN, wrong values or units FAILED. Example tasks are development fixtures, not held-out proof. Reject unknown/duplicate response IDs. Record parsing failures as failures rather than repairing answers.

For prose, creative output, code, factual research and workflow, use prewritten task-specific criteria; inspect the actual content or artifacts. Keyword matches, claims of success, and unsupported self-review are not sufficient. Test synthetically generated code only within a reviewed, isolated environment with explicit permissions and appropriate limits.

## Package verification
Open the ZIP, check CRC, then compare SHA-256 of every payload with MANIFEST.sha256. The standalone Markdown must match the ZIP member byte for byte. Python standard library example:
```python
from hashlib import sha256
from zipfile import ZipFile
from pathlib import Path
with ZipFile("DAI_UNBOUND_Flagship_v1.1.zip") as z:
    assert z.testzip() is None
    for line in z.read("MANIFEST.sha256").decode().splitlines():
        h, name = line.split("  ", 1)
        assert sha256(z.read(name)).hexdigest() == h
    assert z.read("DAI_UNBOUND_Intelligence_v1.1.md") == Path("DAI_UNBOUND_Intelligence_v1.1.md").read_bytes()
```
