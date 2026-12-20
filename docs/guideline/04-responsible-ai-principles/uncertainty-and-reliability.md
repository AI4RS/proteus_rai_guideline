---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Uncertainty and Reliability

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
