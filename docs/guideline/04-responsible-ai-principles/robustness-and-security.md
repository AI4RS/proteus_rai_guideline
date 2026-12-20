---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Robustness and Security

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
