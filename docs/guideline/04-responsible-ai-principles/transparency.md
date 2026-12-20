---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Transparency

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
