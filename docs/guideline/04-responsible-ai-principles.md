---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
---

# Responsible AI Principles

This section defines the eight principles that this guideline applies throughout the AI lifecycle. Each principle has a page with its definition, why it matters in EO, a short example, what it expects, the evidence that shows it is met and questions for the self-assessment. Methods for meeting the principles are in the strategies section, and the specific risks of foundation models are in the risk section. The principles are transparency, fairness, privacy, robustness and security, uncertainty and reliability, energy efficiency, human oversight and agency, and social impact. Each principle is worded so that it can be turned into an evaluation criterion and an item in the self-assessment.

## Transparency

**Definition.** Transparency means that the data, models, assumptions and outputs of an EO AI system can be inspected and understood. This applies to everyone who builds, uses, reviews or is affected by the system. It rests on documentation of how the system was made, traceability from each output to its data and model, and communication suited to each audience.

**Why it matters in EO.** EO products pass through long chains, from acquisition and labelling to pretraining, fine-tuning and final maps. Each step adds assumptions, such as cloud masks, atmospheric correction or class definitions, that the end product does not show. Without this information, users either distrust an output or trust it too much, for example by taking gap-filled imagery for an observation.

**Example.** A drought service publishes a weekly vegetation-condition map. Where clouds hide the ground, a model fills the gaps, but the filled areas look the same as the observed ones. A water authority then sets irrigation limits without knowing which areas are estimates. Under this principle, filled-in pixels are labelled, the metadata names the model version and input scenes, and the known limitations travel with the map.

**What this principle expects**

- Every released dataset and model is documented: provenance, licence, intended use, known limitations and conditions of validity (regions, seasons, sensors, resolution).

- The documentation is machine-readable, using the responsible AI metadata (Section 8). Model cards and datasheets complement it but do not replace it.

- Each output carries identifiers that link it to the model version and input data that produced it.

- Generated, reconstructed or AI-derived content is labelled as such, in the metadata and wherever users see it.

- Known limitations travel with the output, not only in technical reports.

- People using an agent or chatbot are told that they are interacting with an AI system.

- Explanations shown to users are tested for faithfulness and pitched at their level of expertise.

- Data, code and model weights are released openly where the release conditions in Section 6 allow, and the reasons are stated where they are not.

**Evidence.** Metadata records for each dataset and model; a model card with intended use and limitations; lineage identifiers in output products; labels on generated content; the explainability report (Section 5.2).

**Self-assessment questions**

- Could a reviewer who was not involved trace an output back to its input data and model version?

- Are the intended use, limitations and conditions of validity visible where users look?

- Is every generated or reconstructed product clearly marked?

**Related**

- Risks: hallucination (4.1), model opacity (4.3).

- Requirements: release and documentation (7.4); data and intellectual property (Section 6).

- Strategies: explainability (5.2), hallucination and factual reliability (5.7).

- Frameworks: EU AI Act and IEEE 7001 (provisions listed in Annex C).

## Fairness

**Definition.** Fairness means that EO models and services do not systematically disadvantage regions, communities or user groups, and that no group is stigmatised by their outputs. It covers fair representation in data, comparable performance across the places and conditions a model is meant to serve, and fair access to outputs. The benefits and burdens of a service should fall equitably on those it affects.

**Why it matters in EO.** In EO, unfairness appears mostly as geographic and environmental bias rather than as bias about individuals. Training data and benchmarks cluster in a few regions, and labels are better where mapping agencies are well funded. Cloud cover, revisit frequency and sensor availability also differ by climate zone, and class schemes made for one region may not fit another.

A model that performs well on average can therefore fail where there are the fewest resources to check it. Maps of poverty, informal settlements or displacement can also stigmatise the people they describe.

**Example.** A building-detection model scores well overall, but most of its training labels come from European and North American cities. In dense informal settlements it misses many buildings, so the population estimates used for aid planning are too low where needs are greatest. Under this principle, accuracy is reported per region and settlement type, the worst-performing group is named, and the gap is closed with better data or those areas are excluded from the intended use.

**What this principle expects**

- The coverage of training and evaluation data across regions, climate zones, land-cover types, seasons and sensors is documented, with gaps stated.

- Performance is reported per region or group, with the gaps between them and the worst-performing group, not only as an average.

- The groups, regions and fairness metrics used are chosen for the task and justified.

- Where a gap is found, it is mitigated, or the affected region is excluded from the intended use and stated as a limitation.

- Label definitions and class schemes are checked for regional fit, with local experts involved where possible.

- Outputs are available on equitable terms to public bodies, smaller organisations and civil society, within the release conditions in Section 6.

**Evidence.** The minimum reporting of the fairness strategy (5.4), plus a coverage audit of the training and evaluation data and the access conditions for outputs.

**Self-assessment questions**

- Where does the model perform worst, and is that stated in its limitations?

- Were labels and class definitions checked for the least-represented regions?

- Could the outputs be used to stigmatise or disadvantage a group?

**Related**

- Risks: overfitting (4.2), dual-use (4.6).

- Requirements: data collection and curation (7.1), evaluation and validation (7.3).

- Strategies: fairness and bias mitigation (5.4).

- Frameworks: EU AI Act, ISO/IEC TR 24027 and IEEE 7003 (provisions listed in Annex C).

## Privacy

**Definition.** Privacy means protecting personal and sensitive information throughout data collection, training, deployment and reporting. It covers data protection under the GDPR and geoprivacy, which is the protection of people, groups and sensitive sites from harm caused by location information, including what can be identified or inferred from imagery. It also covers models themselves, which can memorise training data or reveal information about it.

**Why it matters in EO.** Coarse imagery rarely shows individuals, but the risk rises with very-high-resolution, aerial and drone imagery, frequent revisits and linkage to other data. In-situ and citizen-science data often carry precise positions of homes, fields or routes.

Even without personal data in the legal sense, outputs can expose vulnerable communities, protected species or critical sites. Metadata can leak too, since published footprints reveal where sensitive data were collected.

**Example.** A citizen-science project collects geotagged photos of crop damage to train a model and plans to publish the points with the training data. Each point marks a farmer's field and, combined with cadastral records, can identify the owner. Under this principle, the dataset is screened before release, the points are aggregated to a coarse grid, and the published metadata no longer shows where individual contributors farm.

**What this principle expects**

- Personal data are avoided where possible. Where they are needed, the lawful basis, purpose and retention are documented, and the data are minimised or anonymised.

- A data protection impact assessment is carried out where processing is likely to pose a high risk to individuals.

- Every dataset is screened for personal data and sensitive locations before use, and the result is recorded in its metadata.

- Re-identification risk is assessed in light of resolution, revisit frequency and possible linkage to other data.

- Protective measures (5.5) are applied where the risk calls for them, including to the metadata itself.

- Models trained on sensitive data are audited for memorisation and membership inference before release.

- Outputs about sensitive places or groups are reviewed before publication.

**Evidence.** The minimum reporting of the privacy strategy (5.5), plus the screening results in the dataset metadata, the documented lawful basis where personal data are processed, the impact assessment where one was needed, and review records for sensitive outputs.

**Self-assessment questions**

- Could a person, household or sensitive site be identified from the data, the outputs, or their combination with other sources?

- Is the location metadata itself safe to publish?

- Has the model been tested for leaking information about its training data?

**Related**

- Risks: geoprivacy (4.5), adversarial attacks, including model inversion (4.4).

- Requirements: data collection and curation (7.1), evaluation and validation (7.3).

- Strategies: privacy-preserving methods and geoprivacy (5.5).

- Frameworks: GDPR and IEEE 7002 (provisions listed in Annex C).

## Robustness and Security

**Definition.** Robustness is the ability of a model to keep performing reliably under noise, missing data and shifts in region, season, time or sensor. Security is its resistance to deliberate manipulation, together with the protection of the data, pipelines and model artefacts it depends on. Together they mean that a system behaves predictably within its stated conditions, fails safely outside them and is hard to break on purpose.

**Why it matters in EO.** EO inputs are noisy by nature: clouds, haze, shadows, snow, sensor degradation, misregistration and acquisition gaps are normal. Models are reused far beyond their training conditions, and foundation models are fine-tuned by many downstream users. On the security side, crowdsourced labels can be poisoned, shared weights can carry backdoors or unsafe code, and services can receive tampered or spoofed inputs.

Because EO services increasingly inform emergency response and infrastructure management, these failures have real consequences.

**Example.** A wildfire detection model is validated on clear summer scenes. In operation, smoke from a large fire lowers the contrast and the model misses new fire fronts nearby. Its retraining also draws on crowdsourced labels, which an attacker could poison with false entries. Under this principle, the model is tested on smoke, haze and missing bands before release, scenes outside the tested conditions are flagged, and new labels are checked before they enter training.

**What this principle expects**

- Models are tested against realistic natural perturbations, such as cloud, noise, missing bands and misregistration, and against shifts in region, season and sensor.

- Inputs outside the validated conditions are flagged rather than silently degraded, as set out in 3.5.

- A threat model is written for the pipeline and service, and the model is tested against the relevant attacks (5.6).

- Training data sources are verified, and crowdsourced or third-party labels are checked for poisoning.

- Model artefacts are protected from tampering and can be verified, and access to them is controlled.

- Incidents and unexpected failures are logged and reported, and they trigger re-validation.

**Evidence.** The minimum reporting of the adversarial robustness strategy (5.6), plus robustness results under natural perturbations and shifts, artefact hashes and access controls, and the incident log.

**Self-assessment questions**

- How does performance change under heavy cloud, missing bands or a new sensor?

- What could an attacker gain by manipulating the inputs, labels or weights, and has that been tested?

- Can the deployed artefact be verified as the one that was validated?

**Related**

- Risks: adversarial attacks (4.4), overfitting (4.2).

- Requirements: model design and training (7.2), evaluation and validation (7.3), deployment and monitoring (7.5).

- Strategies: adversarial robustness and security (5.6), out-of-distribution and domain-shift detection (5.3).

- Frameworks: EU AI Act and ISO/IEC TR 24029-1 (provisions listed in Annex C).

## Uncertainty and Reliability

**Definition.** This principle requires that every model output comes with a trustworthy indication of how far it can be relied upon. It separates aleatoric uncertainty, the irreducible noise in data and labels, from epistemic uncertainty, the model's lack of knowledge outside its training conditions. Stated confidence must match observed accuracy, and the conditions under which the model was validated must be clear.

**Why it matters in EO.** EO outputs are often used as if they were measurements: a flood extent or a burnt-area map feeds a decision directly. Yet labels are uncertain, inputs vary with atmosphere and illumination, and models are applied to new regions and years. Spatial autocorrelation makes validation optimistic when test areas sit close to training areas, so a model can look calibrated when it is not.

When outputs pass to other models or to agents, any uncertainty that is not carried along is lost.

**Example.** A crop-yield model gives one figure per district. In a season unlike any in its training data, it still returns confident-looking figures, and a food-security agency plans imports on them. Under this principle, each figure comes with an interval whose calibration was checked on held-out regions, the unusual season falls outside the stated validity domain and is flagged, and the agency knows to look for other evidence before acting.

**What this principle expects**

- Every model reports an uncertainty estimate suited to its task, with the method and the type of uncertainty it captures.

- Calibration is checked on spatially blocked data, and on temporally blocked data where time matters, and the metric and result are reported.

- Outputs carry their uncertainty in a machine-readable form that downstream services and agents can use and propagate.

- The validity domain (regions, seasons, sensors, resolutions) is stated, and inputs outside it are detected and flagged.

- Where uncertainty is high, the system abstains, defers to a person or flags the output instead of presenting it as certain.

- Uncertainty is shown to users in a form they can act on, such as intervals, confidence classes or uncertainty maps.

**Evidence.** The minimum reporting of the uncertainty quantification and out-of-distribution strategies (5.1, 5.3), plus the stated validity domain and the uncertainty format in the outputs.

**Self-assessment questions**

- On held-out regions, are outputs given at 90% confidence correct about 90% of the time?

- What does the system do with an input from a region, season or sensor it has never seen?

- Can a downstream user or agent read the uncertainty and pass it on?

**Related**

- Risks: overfitting (4.2), hallucination (4.1).

- Requirements: evaluation and validation (7.3), deployment and monitoring (7.5).

- Strategies: uncertainty quantification (5.1), out-of-distribution and domain-shift detection (5.3).

- Frameworks: EU AI Act and ISO/IEC 25059 (provisions listed in Annex C).

## Energy Efficiency

**Definition.** Energy efficiency, or green AI, addresses the environmental footprint of developing and operating AI. It means that the energy and emissions of data processing, training and inference are measured, reported and weighed against the value of the result. It applies the do no significant harm principle to AI itself: systems built to monitor the environment should not add needlessly to the pressures they measure.

**Why it matters in EO.** Pretraining on large EO archives takes substantial high-performance computing, and the pipelines that download, pre-process and tile imagery add their own cost. Operational services then run inference over large areas and long time series, often continuously. The footprint depends strongly on hardware, utilisation and the carbon intensity of the electricity used.

A widely reused foundation model can lower the total cost across many tasks, so efficiency is judged over the model's whole life.

**Example.** A team needs a land-cover classifier for one country. Pretraining a new foundation model would take weeks of GPU time, while fine-tuning an existing open model reaches similar accuracy for a small fraction of the energy. Under this principle, the team measures the energy of training and of a reference inference run, records why it chose to fine-tune and, where it has the choice, runs the jobs on hardware powered by lower-carbon electricity.

**What this principle expects**

- Energy use is measured for training and for a reference inference workload, with the hardware, runtime and measurement method stated.

- Emissions are estimated from the carbon intensity of the electricity actually used.

- Data preparation is included in the reported cost where it is significant.

- Reusing a pretrained model, or fine-tuning it efficiently, is considered before training from scratch, and the choice is justified.

- Efficiency measures (5.8) are applied where they do not weaken the other principles.

- Results are reported as energy to solution, so that models can be compared on the same task.

- Where there is a choice, compute runs on efficient hardware and on low-carbon or renewable-powered facilities.

**Evidence.** The minimum reporting of the energy-efficiency strategy (5.8), plus the measurement method and, where a model was trained from scratch, the reason.

**Self-assessment questions**

- How much energy did training and a reference inference run use, and how was it measured?

- Could an existing model have been reused or fine-tuned instead?

- Is any efficiency gain worth a loss in accuracy, robustness or fairness, if there is one?

**Related**

- Requirements: model design and training (7.2), release and documentation (7.4).

- Strategies: energy-efficient and green AI methods (5.8).

- Frameworks: EU AI Act and ITU-T (provisions listed in Annex C).

## Human Oversight and Agency

**Definition.** Human oversight means that people can understand, supervise and, where needed, override or stop an AI system, and that responsibility for decisions stays with people. Human agency means that users and affected people can make informed decisions of their own, are not misled by the system, and can contest its results. The level of oversight scales with the severity and reversibility of the possible harm.

**Why it matters in EO.** EO outputs increasingly feed time-critical decisions, such as where to send teams during a flood or wildfire. They are also produced more and more by agents that chain models, tools and data sources with little direct supervision. Users under time pressure tend to over-trust authoritative-looking maps, so an upstream error can reach a decision before anyone has checked it.

**Example.** An agent combines flood forecasts with population data to draft an evacuation-priority map, and could send it straight to field teams. One input layer is two years old, so a new housing district is missing. Under this principle, the map is not sent until a duty officer approves it, the officer sees each input with its age and uncertainty, and the officer can correct or reject the map or stop the agent.

**What this principle expects**

- The autonomy of each model or agent is stated, including which decisions it may and may not take on its own.

- Review points, where a person must approve or reject an output, are defined before deployment and are required for outputs in the high risk tier (Section 4).

- Reviewers get what they need to judge an output: uncertainty, limitations, provenance, conditions of validity and the training to interpret them.

- Outputs can be overridden or rejected, and systems can be paused or stopped.

- Agents need explicit confirmation for consequential actions, and their tool permissions are limited to what the task needs.

- Interfaces counter automation bias, for example by showing uncertainty and alternatives instead of a single confident answer.

- Affected users can contest a result and have it reviewed, and overrides are logged with their reasons.

**Evidence.** The minimum reporting of the human oversight strategy (5.9), plus the autonomy statement, the information shown to reviewers, the stop mechanisms, agent permissions and action logs, and records of overrides and contested results.

**Self-assessment questions**

- Which outputs or actions can reach a decision without a person seeing them, and is that acceptable for their risk?

- Can the reviewer realistically judge the output in the time available?

- Can an affected user find out how to contest a result?

**Related**

- Risks: hallucination (4.1), dual-use (4.6).

- Requirements: deployment and monitoring (7.5); decision rights at release (Section 11).

- Strategies: human oversight and dual-use safeguards (5.9).

- Frameworks: EU AI Act (provisions listed in Annex C).

## Social Impact

**Definition.** Social impact concerns the effects of EO AI services on people, institutions and society, including people beyond the intended users. It covers the benefits a service is meant to deliver, the harms it could cause, and who gains and who bears the risks. It also covers inclusiveness, accessibility, public acceptance and the involvement of stakeholders in design, evaluation and review.

**Why it matters in EO.** EO services serve public goods such as disaster response, food security, air quality and climate adaptation, and their benefits can be large. But maps carry authority: they shape where aid goes, which land counts as degraded or informal, and which communities are visible to decision-makers. Outputs on sensitive topics such as displacement can lead to harmful action if they are misread or misused; stigmatisation of groups is covered under fairness (3.2).

Skills and resources for using EO tools are also uneven, so a service can widen the gap between well-resourced and less-resourced users.

**Example.** A drought early-warning service is meant to help farmers plan planting, but its forecasts appear only as probability maps in an expert web portal, in one language. The ministry uses them; the smallholders most exposed to drought do not, and some read a 30% chance of crop failure as a safe season. Under this principle, farmers help design the outputs, forecasts reach them in forms and channels they use, and uptake and effects are monitored after launch.

**What this principle expects**

- Before deployment, the intended benefits, the affected people and institutions, and the potential harms are identified, and they are revisited when the use changes.

- Affected stakeholders and domain experts are involved in design and evaluation, especially for sensitive uses.

- Sensitive uses are reviewed before release, as set out in Section 11.

- Outputs are accessible and understandable to their intended users, including non-experts, and limitations are explained in plain language.

- Actual use and effects are monitored after deployment, and concerns can be raised and acted on.

- Methods from the social sciences and humanities are used where they help to understand adoption and impact.

**Evidence.** An impact statement covering benefits, affected groups and potential harms; records of stakeholder involvement; review records for sensitive uses, as in the minimum reporting of strategy 5.9; user feedback and post-deployment monitoring results.

**Self-assessment questions**

- Who could be harmed if the output were wrong, misread or misused, and were they consulted?

- Do the intended users have the skills to use the output well?

- How will the actual use and effects of the service be followed after release?

**Related**

- Risks: dual-use (4.6), geoprivacy (4.5).

- Requirements: deployment and monitoring (7.5).

- Strategies: human oversight and dual-use safeguards (5.9).

- Frameworks: EU AI Act, IEEE 7010 and ISO/IEC TR 24368 (provisions listed in Annex C).
