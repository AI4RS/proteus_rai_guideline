---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Uncertainty Quantification

This strategy covers how to quantify and communicate uncertainty and how to verify that it is calibrated, and it supports the principle of uncertainty and reliability. It separates aleatoric from epistemic uncertainty and presents the main method families: approximate Bayesian methods (MC Dropout, Bayesian neural networks, Laplace approximation, SWAG), ensembles (deep, snapshot and batch ensembles), single-pass evidential methods (evidential deep learning and deep evidential regression, which can be overconfident on out-of-distribution inputs and must be tested), post-hoc calibration (temperature scaling, Platt and isotonic scaling), and conformal prediction (split conformal, conformalised quantile regression, and adaptive or online variants for drift over the forecast horizon). Out-of-distribution and novelty detection complement these methods but do not replace them. Because EO samples are spatially autocorrelated, calibration and test sets should be spatially blocked; otherwise the exchangeability assumption of conformal prediction is violated. Minimum reporting: the method family and the uncertainty type addressed, a calibration metric (ECE for classification, CRPS or PICP for regression), the coverage level where conformal prediction is used, and known limitations. Calibration on extremes and rare events is reported separately, with missed-event and false-alarm rates, because average calibration can hide overconfidence where errors matter most (EV-03). An output without an uncertainty estimate is marked as such, so that it is not read as certain (RD-05).
