---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
---

# Guideline at a glance

<div class="px-disclaimer" markdown>
**Summary of the full guideline. If they differ, the full guideline applies.**
Every block below is quoted from the guideline and links to its source.
</div>

## What it is and who it is for

This guideline sets out an ethical framework and practical guidance for the responsible and trustworthy development and use of AI in Earth observation (EO), covering the whole lifecycle from data acquisition to model deployment and decision-making. It addresses the developers of foundation models (FMs) and agents, data and platform providers, the teams that apply models in operational or research use cases, and the bodies that review and oversee this work.

Version 0.1 (2026-11-02), the web version of deliverable D1.3.

Source: [Section 1 · Introduction](guideline/02-introduction/index.md)
{: .px-source }

## The 8 principles

- [**Transparency**](guideline/04-responsible-ai-principles/transparency.md): Definition.
- [**Fairness**](guideline/04-responsible-ai-principles/fairness.md): Definition.
- [**Privacy**](guideline/04-responsible-ai-principles/privacy.md): Definition.
- [**Robustness and Security**](guideline/04-responsible-ai-principles/robustness-and-security.md): Definition.
- [**Uncertainty and Reliability**](guideline/04-responsible-ai-principles/uncertainty-and-reliability.md): Definition.
- [**Energy Efficiency**](guideline/04-responsible-ai-principles/energy-efficiency.md): Definition.
- [**Human Oversight and Agency**](guideline/04-responsible-ai-principles/human-oversight-and-agency.md): Definition.
- [**Social Impact**](guideline/04-responsible-ai-principles/social-impact.md): Definition.

Source: [Section 3 · Responsible AI Principles](guideline/04-responsible-ai-principles/index.md)
{: .px-source }

## Main foundation-model risks

- [**Hallucination**](guideline/05-foundation-model-risks/hallucination.md): Hallucination is the generation of content that is plausible but not supported by data or fact.
- [**Overfitting**](guideline/05-foundation-model-risks/overfitting.md): Overfitting occurs when a model fits its training distribution so closely that performance drops on new regions, seasons, sensors or events.
- [**Model Opacity**](guideline/05-foundation-model-risks/model-opacity.md): Model opacity is the difficulty of understanding why a large model produces a given output.
- [**Adversarial Attacks**](guideline/05-foundation-model-risks/adversarial-attacks.md): Adversarial attacks are deliberate manipulations that make a model fail or reveal protected information.
- [**Geoprivacy**](guideline/05-foundation-model-risks/geoprivacy.md): Geoprivacy is the protection of people, groups and sensitive sites from harm caused by location information, including what can be identified or inferred from imagery.
- [**Dual-Use**](guideline/05-foundation-model-risks/dual-use.md): Dual-use risk is the possibility that models and outputs built for civil EO services are used to cause harm, for example for surveillance, targeting or the profiling of vulnerable groups, or that capabilities developed for one purpose are repurposed for another.

Source: [Section 4 · Foundation Model Risks](guideline/05-foundation-model-risks/index.md)
{: .px-source }

## Risk tiers

| **Risk tier** | **Example of FM hallucination** |
|-----------------|------------------------------------------|
| **Low** | An incorrect land-cover description in an exploratory application with no operational consequences. |
| **Medium** | An incorrect vegetation-change assessment influencing environmental monitoring results. |
| **High** | Incorrectly identifying flood-exposed infrastructure during emergency response, potentially misleading operational decisions. |

Examples of tiers for PROTEUS models, datasets and use cases are collected in [Annex H · PROTEUS Risk-Tier Examples](guideline/20-annex-h-proteus-risk-tier-examples.md).

Source: [Section 4 · Foundation Model Risks](guideline/05-foundation-model-risks/index.md) · [Annex H · PROTEUS Risk-Tier Examples](guideline/20-annex-h-proteus-risk-tier-examples.md)
{: .px-source }

## Who does what

- Developers, meaning those who pretrain or fine-tune foundation models or build components on them, such as hybrid AI and physics models or agents, are responsible for meeting the requirements at each lifecycle stage and for submitting the compliance card and metadata.
- Data providers are responsible for data documentation, licences, and privacy and geoprivacy screening.
- Platform providers, meaning those who run the shared infrastructure on which models, agents and services are deployed, are responsible for the metadata infrastructure, the integrity of released artefacts, monitoring in operation, and keeping uncertainty, flags and labels intact in what users see.
- Use case leads and deployers apply the guideline to their application, assign its risk tier, take part in its evaluation and report operational concerns.
- A responsible AI reviewer maintains the guideline, reviews submissions, advises developers and escalates unresolved findings.
- An independent advisory or ethics body reviews responsible AI integration and ethical concerns, including uses in the high risk tier before release.

Source: [Section 1 · Introduction](guideline/02-introduction/roles-and-responsibilities.md) · [Annex F · PROTEUS Roles and Partner Mapping](guideline/18-annex-f-proteus-roles-and-partner-mapping.md)
{: .px-source }

## Must, should, may – and what changes in version 2

<div class="px-soon" markdown>
<span class="px-soon__tag">Coming soon</span> Definitions of must, should and may. This will be filled from [Annex D · Glossary](guideline/16-annex-d-glossary.md).
</div>

- It is the first of two versions: version 1 fixes documentation, data-level checks and minimum reporting, and version 2 adds automated validation once the validation tools have been tested on the first foundation models.
- The section includes a table that separates what is mandatory in this version (documentation, data-level checks and minimum reporting) from what is planned to become mandatory in version 2 once the validation tools have been tested on foundation models.

Source: [Annex D · Glossary](guideline/16-annex-d-glossary.md) · [Executive Summary · Executive Summary](guideline/01-executive-summary.md) · [Section 10 · Automated Validation](guideline/11-automated-validation.md)
{: .px-source }

## Key obligations for builders

- Identify the requirements that apply to your role and lifecycle stage.

- Complete the compliance card at data collection, model training and release, with a justification and evidence for each parameter.

- Attach the machine-readable responsible AI metadata to every dataset and model you deliver.

- Report calibrated uncertainty, robustness test results, spatially blocked validation results and per-region performance with every model.

- Pass provenance, quality flags and uncertainty on with every output you hand to another component, and check them on every input you receive.

- Raise open issues with the responsible AI reviewer, through the escalation path, before release.

[Go to Quick tools :octicons-arrow-right-24:](tools/index.md){ .md-button .md-button--primary }

Source: [Executive Summary · Executive Summary](guideline/01-executive-summary.md)
{: .px-source }

## Where to go next

<div class="grid cards" markdown>

-   :material-book-open-page-variant-outline:{ .lg } **The full guideline**

    ---

    Every section and annex, identical to deliverable D1.3.

    [:octicons-arrow-right-24: Read the guideline](guideline/index.md)

-   :material-hammer-wrench:{ .lg } **Quick tools**

    ---

    Building, training or releasing something? Checklists and forms.

    [:octicons-arrow-right-24: Open Quick tools](tools/index.md)

-   :material-earth:{ .lg } **Use cases**

    ---

    How the guideline applies to each PROTEUS use case.

    [:octicons-arrow-right-24: Browse use cases](tools/use-cases/index.md)

</div>
