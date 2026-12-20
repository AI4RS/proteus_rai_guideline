---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Model Design and Training

This stage covers design choices and training or fine-tuning, including hybrid AI and physics models and agent components. Most requirements here are decisions written down before training, so that 7.3 can test them. The stage ends, together with 7.3, at the model part of the compliance card.

| **ID** | **Requirement** | **Level** | **Addresses** | **Role** | **Evidence** |
|-------|------------------------|---------|----------|----------|------------|
| MD-01 | Agree target and minimum performance with the intended users, including the level below which an output must not be used. | should | 3.5, 3.6 | Developer, deployer | Agreed targets |
| MD-02 | Choose an uncertainty method suited to the task, state the type of uncertainty it captures, and define the machine-readable format in which each output carries it. | must | 3.5, 5.1 | Developer | Uncertainty section of the model card |
| MD-03 | Define the validity domain, the rule that flags inputs outside it or outputs with high uncertainty, and what happens when the flag fires: abstain, defer to a person, or switch to a fallback such as a physics-based run. | must | 3.4, 3.5, 5.3 | Developer | Validity domain and fallback statement |
| MD-04 | Write a threat model covering the data pipeline, model artefacts, external services and the user interface, with the controls chosen. | must | 3.4, 4.4, 5.6 | Developer, platform provider | Threat model |
| MD-05 | State the level of autonomy, including the decisions the model or agent may not take on its own. Define the review points and the owner of each before deployment; uses in the high risk tier must have them. | must | 3.7, 5.9 | Developer, deployer | Autonomy statement |
| MD-06 | Where DC-04 finds a risk, apply protective measures from 5.5, such as aggregation, coarsening or differential privacy, to training data, outputs and metadata. | must where DC-04 finds a risk | 3.3, 4.5, 5.5 | Developer | Measures applied |
| MD-07 | Make training and inference reproducible: data versions, code, configuration, random seeds and environment. Keep run logs for outputs with legal effect. | must | 3.1, 3.4 | Developer | Reproducibility record; run logs |
| MD-08 | Measure energy and estimate emissions for training and for a reference inference workload, as set out in 3.6. Justify training from scratch over reuse or efficient fine-tuning. | must | 3.6, 5.8 | Developer | Compute and energy log |
| MD-09 | Write an impact statement covering the intended benefits, the affected people and institutions, and potential harms, including stigmatisation and reuse outside the intended purpose. In the medium and high tiers, involve affected stakeholders. | must | 3.8, 4.6 | Developer, deployer | Impact statement; stakeholder record |
