---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Privacy

**Definition.** Privacy means protecting personal and sensitive information throughout data collection, training, deployment and reporting. It covers data protection under the GDPR and geoprivacy, which is the protection of people, groups and sensitive sites from harm caused by location information, including what can be identified or inferred from imagery. It also covers models themselves, which can memorise training data or reveal information about it.

**Why it matters in EO.** Coarse imagery rarely shows individuals, but the risk rises with very-high-resolution, aerial and drone imagery, frequent revisits and linkage to other data. In-situ and citizen-science data often carry precise positions of homes, fields or routes.

Even without personal data in the legal sense, outputs can expose vulnerable communities, protected species or critical sites. Metadata can leak too, since published footprints reveal where sensitive data were collected.

**Example.** A citizen-science project collects geotagged photos of crop damage to train a model and plans to publish the points with the training data. Each point marks a farmer's field and, combined with cadastral records, can identify the owner. Under this principle, the dataset is screened before release, the points are aggregated to a coarse grid, and the published metadata no longer shows where individual contributors farm.

**What this principle expects**

- Personal data are avoided where possible. Where they are needed, the lawful basis, purpose and retention are documented, and the data are minimised or anonymised.

- A data protection impact assessment is carried out where processing is likely to pose a high risk to individuals.

- Every dataset is screened for personal data and sensitive locations before use, and the result is recorded in its metadata.

- Re-identification risk is assessed in light of resolution, revisit frequency and possible linkage to other data.

- Protective measures (5.5) are applied where the risk calls for them, including to the metadata itself.

- Models trained on sensitive data are audited for memorisation and membership inference before release.

- Outputs about sensitive places or groups are reviewed before publication.

**Evidence.** The minimum reporting of the privacy strategy (5.5), plus the screening results in the dataset metadata, the documented lawful basis where personal data are processed, the impact assessment where one was needed, and review records for sensitive outputs.

**Self-assessment questions**

- Could a person, household or sensitive site be identified from the data, the outputs, or their combination with other sources?

- Is the location metadata itself safe to publish?

- Has the model been tested for leaking information about its training data?

**Related**

- Risks: geoprivacy (4.5), adversarial attacks, including model inversion (4.4).

- Requirements: data collection and curation (7.1), evaluation and validation (7.3).

- Strategies: privacy-preserving methods and geoprivacy (5.5).

- Frameworks: GDPR and IEEE 7002 (provisions listed in Annex C).
