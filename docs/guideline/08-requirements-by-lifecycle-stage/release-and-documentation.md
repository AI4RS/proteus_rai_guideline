---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Release and Documentation

This stage turns the evidence from 7.1 to 7.3 into what others need to use the release safely. It ends at the release and deployment part of the compliance card, where the release decision is taken under Section 11.

| **ID** | **Requirement** | **Level** | **Addresses** | **Role** | **Evidence** |
|-------|------------------------|---------|----------|----------|------------|
| RD-01 | Complete the compliance card. Every must is met, or an exception is approved under Section 11. | must | Sections 9 and 11 | Developer | Compliance card |
| RD-02 | Publish metadata and a model or dataset card with the intended and out-of-scope uses, the validity domain, the targets met, and the limitations in plain language. | must | 3.1, 3.8, Section 8 | Developer, data provider | Card and metadata |
| RD-03 | Label every output by type (observation, simulation, AI forecast, scenario or generated content) and give it a lineage identifier. | must | 3.1, 4.1 | Developer, platform provider | Output labels in the metadata |
| RD-04 | Issue a machine-readable hand-over record with every output passed to another component, carrying its provenance, output type, quality flags, uncertainty and known limitations. | must | 3.1, 3.5, Section 8 | Developer | Hand-over record |
| RD-05 | Show uncertainty in a form users can act on, such as intervals, confidence classes or uncertainty maps. Where uncertainty is not available, say so, and never present the output as certain. | must | 3.5, 5.1 | Developer, platform provider | Sample outputs |
| RD-06 | Version and hash released artefacts so that the deployed artefact can be verified as the one validated, and control access to them. | must | 3.4, 5.6 | Platform provider | Release manifest |
| RD-07 | Publish terms of use that state the intended purpose and the uses that have not been validated. Make outputs available on equitable terms, and where data or models are not open, give the reason. | must | 3.2, 3.8, Section 6 | Developer | Terms of use |
| RD-08 | Record the release decision. The ethics body reviews uses in the high risk tier; the reviewer checks all other uses and can escalate them. Review sensitive outputs before publication. | must | 3.3, 3.7, Section 11 | Reviewer, ethics body | Release decision record |
