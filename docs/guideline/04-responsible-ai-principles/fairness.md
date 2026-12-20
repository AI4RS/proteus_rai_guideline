---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Fairness

**Definition.** Fairness means that EO models and services do not systematically disadvantage regions, communities or user groups, and that no group is stigmatised by their outputs. It covers fair representation in data, comparable performance across the places and conditions a model is meant to serve, and fair access to outputs. The benefits and burdens of a service should fall equitably on those it affects.

**Why it matters in EO.** In EO, unfairness appears mostly as geographic and environmental bias rather than as bias about individuals. Training data and benchmarks cluster in a few regions, and labels are better where mapping agencies are well funded. Cloud cover, revisit frequency and sensor availability also differ by climate zone, and class schemes made for one region may not fit another.

A model that performs well on average can therefore fail where there are the fewest resources to check it. Maps of poverty, informal settlements or displacement can also stigmatise the people they describe.

**Example.** A building-detection model scores well overall, but most of its training labels come from European and North American cities. In dense informal settlements it misses many buildings, so the population estimates used for aid planning are too low where needs are greatest. Under this principle, accuracy is reported per region and settlement type, the worst-performing group is named, and the gap is closed with better data or those areas are excluded from the intended use.

**What this principle expects**

- The coverage of training and evaluation data across regions, climate zones, land-cover types, seasons and sensors is documented, with gaps stated.

- Performance is reported per region or group, with the gaps between them and the worst-performing group, not only as an average.

- The groups, regions and fairness metrics used are chosen for the task and justified.

- Where a gap is found, it is mitigated, or the affected region is excluded from the intended use and stated as a limitation.

- Label definitions and class schemes are checked for regional fit, with local experts involved where possible.

- Outputs are available on equitable terms to public bodies, smaller organisations and civil society, within the release conditions in Section 6.

**Evidence.** The minimum reporting of the fairness strategy (5.4), plus a coverage audit of the training and evaluation data and the access conditions for outputs.

**Self-assessment questions**

- Where does the model perform worst, and is that stated in its limitations?

- Were labels and class definitions checked for the least-represented regions?

- Could the outputs be used to stigmatise or disadvantage a group?

**Related**

- Risks: overfitting (4.2), dual-use (4.6).

- Requirements: data collection and curation (7.1), evaluation and validation (7.3).

- Strategies: fairness and bias mitigation (5.4).

- Frameworks: EU AI Act, ISO/IEC TR 24027 and IEEE 7003 (provisions listed in Annex C).
