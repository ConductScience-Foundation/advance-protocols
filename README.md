# Advance Program Open Protocols

Version: `0.1.0`

Open, reproducible classroom research protocols, zero-dependency analysis templates, and an anonymized public award ledger for the **ConductScience Foundation Advance Program** (https://conductsciencefoundation.org/advance).

## What the Advance Program does

The Advance Program provides US secondary schools with behavioral research apparatus (such as Drosophila and Planaria Y-mazes) and no-cost research software licenses so high school students in research courses, AP Research, and science fairs can run original experiments instead of textbook demonstrations.

Apply for equipment or a research software grant at https://conductsciencefoundation.org/advance.

## Attribution and separation of entities

- **ConductScience Foundation** (https://conductsciencefoundation.org) operates the Advance Program and maintains these open classroom protocols.
- **ConductCognition** (https://conductcognition.com) and the Y-maze hardware catalog (https://conductscience.com) are built and operated by **ConductScience, Inc.** Academic Research software licenses awarded through Advance are provided at no cost by ConductScience, Inc. as in-kind grants; ConductCognition is a ConductScience, Inc. product, not a Foundation asset.

## Repository contents

- `protocols/ap-research-stroop/` — Reproducible high school / AP Research Stroop Color-Word Test study protocol, ethics/consent checklist, synthetic sample CSV, and zero-dependency Python analysis script (`analysis_template.py`).
- `protocols/invertebrate-y-maze/` — Reproducible classroom protocol for Drosophila and Planaria two-choice Y-maze behavioral assays aligned with published ISEF invertebrate rules.
- `ledger/awards.json` — Anonymized, schema-verified Advance Program award ledger distinguishing completed awards from offered/pending awards.
- `tests/test_advance_protocols.py` — Deterministic unit tests verifying the analysis script, ledger schema, privacy/consent guardrails, and zero-leakage hygiene.

## Quick start (Stroop analysis template)

Requires Python 3.10+ with zero external dependencies:

```bash
python protocols/ap-research-stroop/analysis_template.py protocols/ap-research-stroop/sample_trials.csv
```

Run the full verification suite:

```bash
python -m unittest discover -s tests -v
```

## Scope and limitations

- These protocols are educational templates for high school research courses. They do not replace school district, teacher, or Institutional Review Board (IRB) / Scientific Review Committee (SRC) oversight.
- No student personally identifiable information (PII) is stored in this repository. School names remain anonymized in `ledger/awards.json` unless written school consent is recorded.
- Sample CSV files in this repository are synthetic test fixtures generated for verifying analysis code, not real participant data.

## License

Code and scripts are licensed under the MIT License (`LICENSE`). Classroom protocol markdown documents may also be reused and adapted with attribution under CC-BY-4.0.
