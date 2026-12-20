---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Requirements by Lifecycle Stage

This section turns the principles and risks into requirements that a team can follow in the order of its own work. It has five stages: data collection and curation, model design and training, evaluation and validation, release and documentation, and deployment and monitoring. The stages map onto the three parts of the compliance card (Section 9): 7.1 ends at the data part, 7.2 and 7.3 at the model part, and 7.4 and 7.5 at the release and deployment part.

Each requirement has an identifier, a level, the principles, risks or strategies it addresses, the role responsible and the evidence to submit. Roles follow 1.3. The levels are:

- **must:** required to pass the stage. A must that is not met needs an exception approved under Section 11.

- **should:** expected. If it is not met, the compliance card records why.

- **should (must in v2):** depends on tools that are still being developed, and becomes a must in version 2.

Where the level depends on the risk tier (Section 4), the Level column says so. Requirements can be checked from inputs, outputs and documentation, so they also apply to proprietary and third-party models.

Four requirements form the **hand-over rule**. Every output passed to another component carries its provenance, output type, quality flags, uncertainty and known limitations (RD-04). The receiving component checks them on intake (DC-05) and keeps them in every display and answer (DM-03), and the whole chain is tested (EV-08). Section 8 defines the fields.

<!-- BEGIN subpage-links (generated: not in the docx) -->

<nav class="px-subpages" aria-label="Subsections" markdown>

<p class="px-subpages__title">In this section</p>

- [Data Collection and Curation](data-collection-and-curation.md){ data-px-anchor="data-collection-and-curation" }
- [Model Design and Training](model-design-and-training.md){ data-px-anchor="model-design-and-training" }
- [Evaluation and Validation](evaluation-and-validation.md){ data-px-anchor="evaluation-and-validation" }
- [Release and Documentation](release-and-documentation.md){ data-px-anchor="release-and-documentation" }
- [Deployment and Monitoring](deployment-and-monitoring.md){ data-px-anchor="deployment-and-monitoring" }

</nav>

<!-- END subpage-links -->
