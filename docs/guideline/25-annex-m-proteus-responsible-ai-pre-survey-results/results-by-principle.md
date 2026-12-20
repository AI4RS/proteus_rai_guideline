---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Results by principle

The table gives the answers to the rating questions for each principle. Likelihood and severity are counted over the questionnaires that said the principle applies.

| **Principle** | **Applies (of 9)** | **Likelihood low / medium / high** | **Severity low / medium / high** | **Support requested** |
|-----------------------|----------|--------------|--------------|-----------|
| 3.1 Transparency | 8 | 2 / 6 / 0 | 0 / 5 / 3 | 6 |
| 3.2 Fairness | 6 | 0 / 4 / 2 | 0 / 3 / 3 | 5 |
| 3.3 Privacy | 4 | 4 / 0 / 0 | 0 / 4 / 0 | 3 |
| 3.4 Robustness and Security | 9 | 0 / 8 / 1 | 0 / 2 / 7 | 6 |
| 3.5 Uncertainty and Reliability | 9 | 1 / 7 / 1 | 1 / 1 / 7 | 6 |
| 3.6 Energy Efficiency | 3 | 1 / 1 / 1 | 2 / 1 / 0 | 3 |
| 3.7 Human Oversight and Agency | 7 | 3 / 4 / 0 | 0 / 1 / 6 | 5 |
| 3.8 Social Impact | 7 | 4 / 2 / 1 | 0 / 4 / 3 | 4 |
| **All principles** | **53 of 72** | **15 / 32 / 6** | **3 / 21 / 29** | **38** |

Robustness and security, and uncertainty and reliability, were the only principles that every questionnaire marked as applying, and each had seven risks rated high in severity. Transparency followed with eight questionnaires, then human oversight and agency and social impact with seven each, fairness with six, privacy with four and energy efficiency with three. Human oversight and agency had the highest share of high-severity ratings, six of seven. The findings for each principle follow.

**Transparency.** The main concern was that users cannot tell what kind of output they see: a simulated, bias-corrected or AI-generated product can be read as an observation, a conditional scenario as a prediction, or a coarse indicator can be applied at a finer scale than it supports. Several questionnaires noted that explanations written by an agent may not reflect the data and steps actually used, and that the internals, training data and assumptions of foundation models are hard for downstream users to understand. Where AI changes an established product, its producers must be able to explain why a value changed. Mitigations centred on documentation and versioning, labels that separate observed, simulated and AI-generated outputs, provenance passed on with outputs, and logs of the data, tools and steps behind agent answers.

**Fairness.** All six questionnaires that marked this principle rated severity medium or high, and two rated the risk likely. All six expected lower reliability where data are sparse: areas with little monitoring, older or coarser surveys or few past events, and regions unlike the training data. The consequence named most often was unequal treatment, with less reliable warnings or less accurate products in areas that are already less well served. Some noted that models trained on historical data may not hold under future conditions. Mitigations included validation per region and per data condition, maps of input data quality published with the products, and showing missing coverage separately from low risk.

**Privacy.** All four questionnaires that marked this principle rated likelihood low and severity medium. The risks concern re-identification rather than personal data in the models: citizen reports, photographs, camera images or sensor locations linked to precise coordinates and times, fine-scale exposure or vulnerability maps, and precise event locations combined with their causes, any of which could point to a household, property or landowner. All four rely on data from third parties, and their answers depend on data-sharing terms that were still to be agreed. Mitigations included anonymisation before data are shared, aggregation to coarse grids, removing identifying content from images, and restricted access to raw data.

**Robustness and security.** Every questionnaire described degraded or faulty inputs, such as cloud-contaminated retrievals, sensor faults, stale readings, data gaps or unannounced changes in external services, and six said that the resulting errors would show no visible warning. The concern was less about deliberate attack than about plausible but wrong outputs, such as spurious hotspots, suppressed warnings or wrong parameter choices, that pass downstream unnoticed. Four questionnaires also raised deliberate manipulation or the security of published and shared data. Mitigations included input quality checks with a visible flag on outputs made from degraded inputs, stress tests with missing and corrupted data, validation on held-out extreme events, and a fallback to established model chains.

**Uncertainty and reliability.** The shared concern was outputs that look more certain than they are: a single deterministic result, a seemingly precise forecast that hides large uncertainty during an extreme event, or uncertainty that is lost when an agent summarises the output. Five questionnaires expected overconfidence on extremes and on conditions that are rare in the training data, and noted that average skill can hide poor performance on rare events. Others noted that the uncertainty of a foundation model passes into every model built on it. Mitigations included ensembles, calibrated probabilities and calibration checks, uncertainty bands, forecast ranges by lead time, and showing when uncertainty is not available.

**Energy efficiency.** The three questionnaires that marked this principle rated severity low or medium. All three described compute spent on marginal gains: repeated retraining, large hyperparameter searches, resolution beyond what users need, or large language models used for simple queries. Mitigations included reusing and fine-tuning pretrained models, parameter-efficient and region-specific adaptation, lighter models where they perform as well, and logging compute hours.

**Human oversight and agency.** The concern was over-reliance: under time pressure, an output or an agent report is acted on before an expert has checked it, or an error in an intermediate step passes through the chain and reaches users as an apparently authoritative result. One questionnaire noted that fast AI forecasts may be used in place of physics-based runs outside the conditions for which they were validated. Mitigations included expert review of agent reports and critical recommendations before they are used, labelling outputs as decision support, showing assumptions and data age, audit logs, and testing in pilots alongside existing official services.

**Social impact.** The risks named were stigma for areas shown as high risk, effects on property values, insurance premiums or tourism, outputs read as blaming a group or an organisation, and the reuse of outputs as evidence in regulatory, legal or insurance decisions for which they were not validated. Where outputs feed formal planning, changes that cannot be justified could lead to legal appeals and a loss of public trust. Mitigations included statements of intended use and limitations, review before outputs are shared externally or published, comparison with field evidence, and introducing AI-derived results only after comparison with current products.
