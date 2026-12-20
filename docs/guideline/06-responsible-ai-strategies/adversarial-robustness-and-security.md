---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Adversarial Robustness and Security

This strategy covers how to test and improve resistance to deliberate manipulation. It supports the principle of robustness and security and addresses adversarial attacks. It describes threat modelling for EO pipelines, evasion testing with perturbed imagery, poisoning and backdoor checks on training and fine-tuning data, defences such as adversarial training, input validation and ensembles, protection of model artefacts through versioning, hashing and safe serialisation formats, access control, and monitoring for tampered or spoofed inputs. It separates black-box tests, which suit models held as background IP, from white-box tests. Minimum reporting: the threat model, the attacks and perturbation budgets tested, the results, the defences applied, and known limitations. Tests follow one common protocol covering natural perturbations, such as cloud, noise, missing bands and misregistration, and the attacks that the threat model rates relevant, so that results can be compared across components (MD-04, EV-05).
