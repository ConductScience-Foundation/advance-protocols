# Advance Protocols Initial Release Plan (0.1.0)

**Date:** 2026-12-14
**Owner:** Shuhan He
**Repository:** `ConductScience-Foundation/advance-protocols`

## Goal

Publish open, reproducible classroom research protocols, zero-dependency analysis templates, and an anonymized Advance Program award ledger under the ConductScience Foundation GitHub organization.

## Deliverables

1. `protocols/ap-research-stroop/`: AP Research Stroop Color-Word Test protocol, ethics/consent checklist, synthetic fixture (`sample_trials.csv`), and zero-dependency Python analyzer (`analysis_template.py`).
2. `protocols/invertebrate-y-maze/`: Open classroom protocol for Drosophila and Planaria two-choice Y-maze assays.
3. `ledger/awards.json`: Anonymized schema-verified ledger distinguishing completed apparatus awards (`ADV-2026-001`) from offered software grants-in-kind (`ADV-2027-001`).
4. `tests/test_advance_protocols.py` + `.github/workflows/ci.yml`: Automated deterministic test suite and zero-leakage hygiene checks.
5. Update `ConductScience-Foundation/.github/profile/README.md` to surface the Advance Program and link to `advance-protocols`.
