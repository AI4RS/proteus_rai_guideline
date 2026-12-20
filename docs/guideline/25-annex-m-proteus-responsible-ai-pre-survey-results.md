---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
---

# Annex M: PROTEUS Responsible AI Pre-Survey Results

This annex reports the results of the responsible AI pre-survey that informed this version of the guideline. The results are given in aggregate: no answer is attributed to a partner, work package or use case, and free-text answers are summarised rather than quoted. How the results shaped the guideline is set out at the end of the annex.

## Method

The pre-survey was a design-stage questionnaire on the responsible AI risks of the planned work. It was sent in November 2026 as ten questionnaires, one for each of four pairs of technical work packages and one for each of six use cases, and answers received up to 14 December 2026 are included. Nine of the ten questionnaires were returned (90%).

For each of the eight principles in Section 3, the questionnaire asked whether a risk applies to the work. Where it does, respondents explained why, described what could go wrong and who would be affected, gave the planned mitigation, rated the likelihood and the severity of the risk as low, medium or high, and could say what support they would need. A final section asked about risks that cross components and about anything else. The ratings are the respondents' own judgements at the design stage and are not calibrated across questionnaires.

## Overall results

Respondents judged that a risk applies in 53 of the 72 possible cases (nine questionnaires times eight principles, 74%). Each questionnaire marked between three and eight principles, with a mean of 5.9. Severity was rated high for 29 of the 53 risks (55%), medium for 21 (40%) and low for 3 (6%). Likelihood was mostly rated medium: 32 risks (60%) medium, 15 (28%) low and 6 (11%) high. Eight of the nine questionnaires rated at least one risk high in severity. The table below combines the two ratings.

| **Likelihood** | **Severity low** | **Severity medium** | **Severity high** | **Total** |
|-----------------|--------------|--------------|--------------|--------------|
| High | 1 | 1 | 4 | 6 |
| Medium | 1 | 11 | 20 | 32 |
| Low | 1 | 9 | 5 | 15 |
| **Total** | **3** | **21** | **29** | **53** |

The most common combination is medium likelihood with high severity (20 risks). Few risks were rated likely (6 of 53), but more than half would have serious consequences if they occurred.

All 53 risks were described in full, with the reason, what could go wrong, who would be affected and the planned mitigation. Of the 35 answers that gave the status of their mitigation, 33 included planned measures, 8 proposed measures and 6 measures already in place; the other 18 did not say. Support was requested for 38 of the 53 risks (72%), from seven of the nine questionnaires. The requests asked mainly for common templates, such as model and dataset cards and a compute and energy log; shared test and reporting protocols for robustness and for performance per region; guidance on communicating uncertainty to non-expert users and on where human review is needed; and help with anonymisation, data-sharing agreements and the EU AI Act. Five questionnaires answered the question on risks that cross components, and three added further comments.

The answers on who would be affected named the groups below, counted from the free text. An answer can name several groups.

| **Group named as affected** | **Answers (of 53)** |
|--------------------------------------------------|-------------------|
| Residents, communities and citizens | 35 |
| Public authorities, agencies and decision-makers | 26 |
| Emergency and civil protection services | 20 |
| Downstream users of models and services, including researchers | 20 |
| Farmers, landowners and property owners | 14 |
| The organisation that produces the output, or the consortium | 12 |
| Planners, designers and engineers | 9 |
| Businesses, such as shipping, insurance and tourism | 8 |

## Results by principle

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

## Findings across principles

Several findings recur across principles and in the answers on risks that cross components. The table counts the questionnaires that raised each one, under any principle.

| **Finding** | **Questionnaires (of 9)** | **What respondents described** |
|--------------------|-------------|-------------------------------------|
| Degraded inputs | 9 | Cloud, gaps, sensor faults, stale readings or changed external services lead to wrong outputs; six said there would be no visible warning. |
| Errors and uncertainty passing between components | 8 | Errors, biases and uncertainty from upstream models, data assimilation or agents carry into later steps, compound along the chain and are hard to trace. |
| Over-reliance on outputs | 8 | Outputs or agent reports are acted on before expert review, especially under time pressure. |
| Lower reliability in data-sparse areas | 6 | Products are less accurate where monitoring, surveys or past events are sparse, so areas that are already less well served get less reliable results. |
| Overconfidence on extremes | 5 | Forecasts are most overconfident on rare or record-breaking events, where errors matter most, and average skill hides this. |
| Stigma or reuse beyond the intended purpose | 5 | Areas or groups are stigmatised or blamed, property values or insurance are affected, or outputs are reused as evidence for decisions they were not validated for. |
| Deliberate manipulation and data security | 4 | Manipulated or corrupted inputs, and the security of published or shared datasets. |
| Output types mixed up | 3 | Simulations, AI forecasts or scenarios are read as observations or predictions. |
| Data-sharing terms not yet agreed | 3 | Answers, especially on privacy, depend on data and data-sharing agreements that were still to be confirmed. |
| EU AI Act Annex III questions | 3 | Whether some intended uses, such as outputs that inform emergency response or concern critical infrastructure, fall under the high-risk uses of the Act. |
| Compute spent on marginal accuracy | 3 | Retraining, searches or resolution that cost more energy than the gain justifies. |
| Agent text misstating results | 2 | Agent summaries that misreport numbers or uncertainty, or give a rationale that is not based on the data used. |
| Products with legal or regulatory weight | 2 | Outputs that feed permits, plans or regulation must be documented, reproducible and verifiable by third parties. |
| Dependence on external services and upkeep after the project | 2 | Chains that rely on external providers, and the need to run, verify and maintain them after the project ends. |

## How the results shaped this guideline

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

## Limitations

The results are a design-stage self-assessment by the teams that do the work, made before most methods and data were in place. The ratings were not calibrated across questionnaires, so the same rating can mean different things to different respondents, and the groups named as affected were counted from keywords in the free text. One questionnaire was not returned, so the risks of that part of the work may be under-represented. The counts are of questionnaires, not of people. The ratings will be revisited with the first self-assessments for the next version of the guideline.
