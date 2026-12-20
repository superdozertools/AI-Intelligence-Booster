# Testing

This candidate has document and software checks. Comparative model effectiveness remains unmeasured.

Use fresh conversations with the same model, settings, evidence and tools. Compare an ordinary request without a guide, the previous guides and this candidate. Repeat with randomized or balanced order. Use the same delivery method and check that the guide fits. Preserve raw answers and effects. Judge outcomes against predefined criteria without showing the grader which guide was used. Check routine tasks for unnecessary work and difficult tasks for missed conditions.

## Optional numeric checker

Python 3.11 or later can run the inherited example checker from this folder.

```sh
python testing/score_numeric.py testing/example_numeric_fixtures.json responses.json
```

Keep the trusted example fixtures and answers away from a tested model. Supply responses as a JSON list, with exactly id, numeric value and unit in each object. For example, one entry can be {"id":"N01","value":288,"unit":"samples"}. The checker compares parsed decimal values against an absolute tolerance. Missing responses are unrun. Extra, duplicate or invalid IDs can invalidate the batch. Inspect the returned statuses. This utility covers only typed numeric fields.

## Integrity

Check the ZIP for duplicate or unsafe names and CRC errors. Compare the whole file inventory with MANIFEST.sha256 excluding the manifest itself. Verify each digest and compare any separate intelligence file with the ZIP member byte for byte.
