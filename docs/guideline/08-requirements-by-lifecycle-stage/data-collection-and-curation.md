---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Data Collection and Curation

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
