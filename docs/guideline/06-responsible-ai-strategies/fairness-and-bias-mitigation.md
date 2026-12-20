---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Fairness and Bias Mitigation

This strategy covers how to measure and reduce geographic and other bias in data and models, and it supports the fairness principle. It describes auditing the coverage of training data across regions, climate zones, land cover types and sensors, reporting performance per region and group together with the gaps between them, reweighting, resampling and augmentation to balance data, representation-level and loss-level methods, and post-hoc adjustment, with guidance on when each suits pretraining, fine-tuning and downstream tasks. It also gives guidance on choosing fairness metrics for the task. Minimum reporting: the groups or regions considered and why, the metrics, the gaps found, the mitigation applied, and known limitations. Results are reported per region and per data condition, such as cloud cover, data gaps or sensor type, following one common protocol, and the worst-performing group is named (EV-02).
