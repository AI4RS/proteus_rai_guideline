---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# How the results shaped this guideline

The results set the depth of the guideline, not which principles apply: all eight principles apply to every team, and the survey shows where the requirements need to be most specific. Robustness and security, and uncertainty and reliability, were raised most often and are given equal depth. The table maps the main findings to the response in this version.

| **Finding** | **Response in this guideline** | **Where** |
|--------------------|----------------------------------|----------------|
| Errors and uncertainty pass between components (8 of 9) | The hand-over rule: every output carries its provenance, output type, quality flags, uncertainty and known limitations, which are checked on intake, kept in every display and tested end to end. | RD-04, DC-05, DM-03, EV-08; Section 8 |
| Degraded inputs without a visible warning (9 of 9) | Checks on intake, a validity domain with a flag and a named fallback, and monitoring of input quality in operation. | DC-05, MD-03, DM-04; 5.3 |
| Robustness and security rated high in severity (7 of 9) | A threat model and one common test protocol for natural perturbations and the attacks the threat model rates relevant. | MD-04, EV-05; 5.6 |
| Overconfidence on extremes (5 of 9) | Calibration checked on blocked data, with extremes reported separately together with missed-event and false-alarm rates. | MD-02, EV-03; 5.1 |
| Uncertainty lost or missing in outputs | Uncertainty shown in a form users can act on, and marked as missing where it is not available. | RD-05, DM-03 |
| Lower reliability in data-sparse areas (6 of 9) | Coverage reports, hold-out sets that include data-sparse regions, and results per region and data condition with the worst group named. | DC-06, DC-07, EV-02; 5.4 |
| Over-reliance and review under time pressure (8 of 9) | Review points set by risk tier, each with a named owner, and the ability to override, contest or stop. | MD-05, DM-01, DM-02; 5.9 |
| Output types mixed up (3 of 9) and agent text misstating results (2 of 9) | A label for every output type, and checks that agent text matches the underlying numbers and confidence. | RD-03, EV-06, DM-05 |
| Data-sharing terms not yet agreed (3 of 9) | Written terms or a licence before any external data are used, and privacy screening of every dataset. | DC-03, DC-04; Section 6 |
| EU AI Act Annex III questions (3 of 9) | An intended-use record with the risk tier and an Annex III screening, made by the deployer. | DC-01; 2.1, Section 4, Annex H |
| Stigma and reuse beyond the intended purpose (5 of 9) | Impact statements, terms of use that state the uses that have not been validated, and monitoring of reuse in operation. | MD-09, RD-07, DM-08 |
| Products with legal weight, and dependence on external services (2 of 9 each) | Reproducibility records and run logs, versioned and hashed releases, and a maintenance and dependency record. | MD-07, RD-06, DM-09 |
| Compute spent on marginal accuracy (3 of 9) | One compute and energy log, and minimum performance agreed with users. | MD-08, MD-01; 5.8 |
| Requests for support (38 of 53 risks) | Seven templates, and shared protocols for robustness testing and for reporting per region. | Annex B; 5.4, 5.6 |
