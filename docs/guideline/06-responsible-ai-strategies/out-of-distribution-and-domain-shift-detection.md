---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Out-of-Distribution and Domain-Shift Detection

This strategy covers how to detect inputs that fall outside the conditions under which a model was trained and validated. It supports the principle of uncertainty and reliability and addresses overfitting. It describes score-based detectors (softmax and energy scores), distance-based detectors (Mahalanobis and k-nearest-neighbour distance in embedding space), comparison of embeddings from application data with pretraining data, and temporal and metadata-based signals for time series, and it distinguishes methods that need access to embeddings from those that work with input and output access only. Detectors have to be calibrated on spatially blocked data and are used to complement uncertainty estimates, not to replace them. Minimum reporting: the detector and the signal it uses, the access it needs, detection performance on a held-out shift, and known limitations. Each component defines the rule that flags inputs outside its validity domain and names the fallback that applies when the flag fires, such as abstaining, deferring to a person or switching to a physics-based run (MD-03). The flag is passed on with the output (RD-04).
