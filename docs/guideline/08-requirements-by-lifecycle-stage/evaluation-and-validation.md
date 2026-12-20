---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Evaluation and Validation

This stage tests the claims made in 7.1 and 7.2 on data the model has not seen. Results are reported against the targets agreed in MD-01, and per region and data condition rather than only as averages. The stage ends, together with 7.2, at the model part of the compliance card.

| **ID** | **Requirement** | **Level** | **Addresses** | **Role** | **Evidence** |
|-------|------------------------|---------|----------|----------|------------|
| EV-01 | Report performance on spatially and temporally blocked test data and on unseen conditions, against the MD-01 targets. | must | 3.4, 4.2 | Developer | Evaluation report |
| EV-02 | Report results per region and per data condition, with the gaps and the worst-performing group, following 5.4. Justify the groups and metrics chosen. Mitigate each gap, or exclude the region from the intended use. | must | 3.2, 5.4 | Developer | Per-region performance report |
| EV-03 | Check calibration on spatially blocked data, and on temporally blocked data where time matters. Report extremes separately, with missed-event and false-alarm rates, following 5.1. | must | 3.5, 5.1 | Developer | Uncertainty report |
| EV-04 | Test the detection of out-of-distribution inputs and domain shift, and show that out-of-domain outputs are flagged. | must | 3.4, 3.5, 5.3 | Developer | Detection test results |
| EV-05 | Test robustness to natural perturbations, such as cloud, noise, missing bands and misregistration, and to the attacks that the MD-04 threat model rates relevant, following 5.6. | must | 3.4, 4.4, 5.6 | Developer | Robustness test report |
| EV-06 | Check that explanations shown to users are faithful to the model and suited to their expertise, and that agent text matches the underlying numbers and confidence. | should (must in v2) | 3.1, 4.1, 4.3, 5.2, 5.7 | Developer | Fidelity check results |
| EV-07 | Audit models trained on personal or sensitive data for memorisation and membership inference. | must where such data were used | 3.3, 5.5 | Developer | Audit result |
| EV-08 | Test the whole chain end to end, and check that flags, labels and uncertainty reach the user intact. | must in the medium and high tiers; should otherwise | 3.4, 3.5, 3.7 | Developer, platform provider | Chain test report |
