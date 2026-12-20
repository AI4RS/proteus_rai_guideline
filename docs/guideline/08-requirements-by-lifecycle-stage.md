---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
---

# Requirements by Lifecycle Stage

This section turns the principles and risks into requirements that a team can follow in the order of its own work. It has five stages: data collection and curation, model design and training, evaluation and validation, release and documentation, and deployment and monitoring. The stages map onto the three parts of the compliance card (Section 9): 7.1 ends at the data part, 7.2 and 7.3 at the model part, and 7.4 and 7.5 at the release and deployment part.

Each requirement has an identifier, a level, the principles, risks or strategies it addresses, the role responsible and the evidence to submit. Roles follow 1.3. The levels are:

- **must:** required to pass the stage. A must that is not met needs an exception approved under Section 11.

- **should:** expected. If it is not met, the compliance card records why.

- **should (must in v2):** depends on tools that are still being developed, and becomes a must in version 2.

Where the level depends on the risk tier (Section 4), the Level column says so. Requirements can be checked from inputs, outputs and documentation, so they also apply to proprietary and third-party models.

Four requirements form the **hand-over rule**. Every output passed to another component carries its provenance, output type, quality flags, uncertainty and known limitations (RD-04). The receiving component checks them on intake (DC-05) and keeps them in every display and answer (DM-03), and the whole chain is tested (EV-08). Section 8 defines the fields.

## Data Collection and Curation

This stage covers the data used to train, adapt and test a model, including data received from other components. Where a third party trained the model, record what is known about its training data and apply this stage to the data used to adapt and test it. The stage ends at the data part of the compliance card.

| **ID** | **Requirement** | **Level** | **Addresses** | **Role** | **Evidence** |
|-------|------------------------|---------|----------|----------|------------|
| DC-01 | Record the intended uses and the uses that are out of scope. The deployer adds the risk tier and an EU AI Act Annex III screening, with reasons. | must | 2.1, 3.8, Section 4 | Developer, deployer | Intended-use and screening record |
| DC-02 | Record provenance, licence, collection dates and permitted uses in the metadata of every dataset. | must | 3.1, Section 6 | Data provider | Dataset metadata (Section 8) |
| DC-03 | Have written terms or a licence in place before any external data are used. | must | 3.3, Section 6 | Data provider | Agreement or licence reference |
| DC-04 | Screen every dataset for personal data and sensitive locations, assess the re-identification risk, and record the result in its metadata. Where personal data are needed, document the lawful basis, purpose and retention, minimise or anonymise them, and carry out a DPIA where the processing is high risk. | must | 2.5, 3.3, 4.5, 5.5 | Data provider | Screening result in the metadata; DPIA where needed |
| DC-05 | Check data received from other components on intake: provenance, output type, quality flags, uncertainty, valid time, grid and units. Flag or reject inputs that fail. | must | 3.4, 3.5 | Developer | Intake check log |
| DC-06 | Document the coverage of training and evaluation data by region, climate zone, land cover, season, sensor and data condition (such as cloud, gaps and sensor faults), and state the gaps. | must | 3.2, 3.4, 5.4 | Data provider, developer | Coverage report |
| DC-07 | Split data by space and time so that test data are independent of training data. Hold-out sets include data-sparse regions and extreme events. | must | 3.2, 3.5, 4.2 | Developer | Split description; hold-out list |
| DC-08 | Verify training data sources, and check third-party and crowdsourced labels for errors and poisoning. | must | 3.4, 4.4, 5.6 | Data provider | Verification record |
| DC-09 | Check that label definitions and class schemes fit each region, involving local experts where possible. | must | 3.2 | Data provider, developer | Label review note |

## Model Design and Training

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

## Evaluation and Validation

This stage tests the claims made in 7.1 and 7.2 on data the model has not seen. Results are reported against the targets agreed in MD-01, and per region and data condition rather than only as averages. The stage ends, together with 7.2, at the model part of the compliance card.

| **ID** | **Requirement** | **Level** | **Addresses** | **Role** | **Evidence** |
|-------|------------------------|---------|----------|----------|------------|
| EV-01 | Report performance on spatially and temporally blocked test data and on unseen conditions, against the MD-01 targets. | must | 3.4, 4.2 | Developer | Evaluation report |
| EV-02 | Report results per region and per data condition, with the gaps and the worst-performing group, following 5.4. Justify the groups and metrics chosen. Mitigate each gap, or exclude the region from the intended use. | must | 3.2, 5.4 | Developer | Per-region performance report |
| EV-03 | Check calibration on spatially blocked data, and on temporally blocked data where time matters. Report extremes separately, with missed-event and false-alarm rates, following 5.1. | must | 3.5, 5.1 | Developer | Uncertainty report |
| EV-04 | Test the detection of out-of-distribution inputs and domain shift, and show that out-of-domain outputs are flagged. | must | 3.4, 3.5, 5.3 | Developer | Detection test results |
| EV-05 | Test robustness to natural perturbations, such as cloud, noise, missing bands and misregistration, and to the attacks that the MD-04 threat model rates relevant, following 5.6. | must | 3.4, 4.4, 5.6 | Developer | Robustness test report |
| EV-06 | Check that explanations shown to users are faithful to the model and suited to their expertise, and that agent text matches the underlying numbers and confidence. | should (must in v2) | 3.1, 4.1, 4.3, 5.2, 5.7 | Developer | Fidelity check results |
| EV-07 | Audit models trained on personal or sensitive data for memorisation and membership inference. | must where such data were used | 3.3, 5.5 | Developer | Audit result |
| EV-08 | Test the whole chain end to end, and check that flags, labels and uncertainty reach the user intact. | must in the medium and high tiers; should otherwise | 3.4, 3.5, 3.7 | Developer, platform provider | Chain test report |

## Release and Documentation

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

## Deployment and Monitoring

This stage covers use in operation, pilots included, and lasts as long as the release is in use. Monitoring results and incidents are added to the compliance card and, where they show a problem, start a new evaluation under 7.3.

| **ID** | **Requirement** | **Level** | **Addresses** | **Role** | **Evidence** |
|-------|------------------------|---------|----------|----------|------------|
| DM-01 | Put the MD-05 review points in place, each with a named approver. In the high risk tier, no output is acted on before review. Reviewers see the uncertainty, limitations and provenance, and are trained to read them. | must | 3.7, 5.9 | Deployer | Review log |
| DM-02 | Let users override, reject or contest an output, switch to the fallback, and pause or stop the system. Log overrides with their reasons. | must | 3.7, 5.9 | Deployer, platform provider | Interface description; override log |
| DM-03 | Keep upstream uncertainty, flags, labels and limitations in every display, export and agent answer, so that no output looks more certain than it is. | must | 3.5, 3.7 | Platform provider, deployer | Sample outputs |
| DM-04 | Monitor input quality, out-of-distribution rates and drift, and flag outputs or route them to the fallback. | should (must in v2) | 3.4, 3.5, 5.3 | Platform provider | Monitoring log |
| DM-05 | Agents disclose that they are AI, log the data, tools and steps behind each answer, hold only the permissions they need, and ask for confirmation before consequential actions. | must | 3.1, 3.7, 4.1, 5.7 | Developer, platform provider | Agent configuration; logs |
| DM-06 | Log and report incidents and unexpected failures. Each one triggers re-validation. | must | 3.4, Section 11 | Deployer, developer | Incident log |
| DM-07 | Re-validate after model updates and after changes to upstream data or external services. | must | 3.4, 3.5 | Developer | Re-validation record |
| DM-08 | Monitor use, feedback and effects on people and places. Let users raise concerns, and act on them, including reuse outside the intended purpose. | must | 3.8, 4.6 | Deployer | Monitoring and feedback record |
| DM-09 | Keep a maintenance and dependency record that names who maintains the release and what happens if a dependency fails. | should | 3.4 | Developer, platform provider | Maintenance record |
