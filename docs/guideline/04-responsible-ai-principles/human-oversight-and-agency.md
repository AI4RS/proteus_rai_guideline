---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Human Oversight and Agency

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
