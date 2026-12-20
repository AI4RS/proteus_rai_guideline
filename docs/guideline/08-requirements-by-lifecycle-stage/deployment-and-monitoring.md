---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Deployment and Monitoring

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
