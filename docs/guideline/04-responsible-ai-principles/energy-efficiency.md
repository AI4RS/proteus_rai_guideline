---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Energy Efficiency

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
