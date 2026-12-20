---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
---

# Foundation Model Risks

This section is a risk register for foundation models in EO. FMs support generalisation across EO applications, and they bring risks that differ from those of task-specific models. The points needing particular attention are hallucination, overfitting to training distributions, opacity in large models, security vulnerabilities such as adversarial attacks or model inversion, and geoprivacy and potential geopolitical sensitivities in satellite-based inferences. For each risk, the subsections below describe what it is, how it appears in EO, and which principles and strategies address it. Advanced AI systems also have dual-use potential, which is handled through governance and access conditions. The register is reviewed and extended in each version of the guideline.

The guideline uses three risk tiers for outputs and uses. The tier sets the review needed before release, as defined in Section 11. Examples are given in the table in 4.1 and in Annex H. The deployer assigns the tier for each intended use and records it with the EU AI Act screening (DC-01).

- **Low:** limited consequences, with errors readily detectable and correctable.

- **Medium:** errors may affect analytical reliability, interpretation or planning, but can be identified and corrected through validation.

- **High:** errors could substantially affect safety, critical infrastructure, sensitive information or consequential decisions.

## Hallucination

Hallucination is the generation of content that is plausible but not supported by data or fact. In EO it concerns generative components, such as gap-filling and super-resolution, that can invent spatial detail, and language-based agents in the agentic reasoning layer that can produce unsupported statements. In decision support, for example during a flood or wildfire, a fabricated feature or statement can be mistaken for an observation. This subsection describes the forms hallucination takes and how it can be detected (consistency checks, uncertainty estimates, grounding in source data and knowledge graphs). The labelling of generated content is covered by the transparency principle (3.1) and strategy 5.7.

| **Risk tier** | **Example of FM hallucination** |
|-----------------|------------------------------------------|
| **Low** | An incorrect land-cover description in an exploratory application with no operational consequences. |
| **Medium** | An incorrect vegetation-change assessment influencing environmental monitoring results. |
| **High** | Incorrectly identifying flood-exposed infrastructure during emergency response, potentially misleading operational decisions. |

![](../assets/guideline-media/media/image1.webp)

## Overfitting

Overfitting occurs when a model fits its training distribution so closely that performance drops on new regions, seasons, sensors or events. FMs pretrained on large archives can still overfit to dominant geographies, land cover classes or acquisition conditions, which makes benchmark results optimistic for under-represented regions and conditions. This subsection covers the causes (data imbalance, spatial autocorrelation, leakage between training and test areas), the evidence expected from developers (spatially blocked validation, out-of-distribution and domain-shift tests), and the link to out-of-distribution detection by comparing embeddings.

## Model Opacity

Model opacity is the difficulty of understanding why a large model produces a given output. Large FMs with many parameters and multimodal inputs are hard to inspect, which limits trust, debugging, auditing and the ability of users to challenge results. This subsection describes the dimensions of the problem (opacity of the model, of its training data and of its development process) and the limits of explanation methods, which can themselves be misleading. The response is set out in the transparency principle (3.1) and the explainability strategy (5.2).

## Adversarial Attacks

Adversarial attacks are deliberate manipulations that make a model fail or reveal protected information. They include evasion attacks (perturbed inputs that change predictions), data poisoning, model inversion and membership or attribute inference (recovering information about training data), and model extraction. For EO, the concerns include tampered imagery or spoofed sensor data feeding operational services, and attacks on shared FMs. This subsection describes these threats and the assets at risk (models, data, pipelines, services). The expected testing and protection, including tests that work with limited access to model internals, are set out in the robustness and security principle (3.4) and strategy 5.6.

## Geoprivacy

Geoprivacy is the protection of people, groups and sensitive sites from harm caused by location information, including what can be identified or inferred from imagery. High-resolution imagery and derived products can reveal the movement of individuals or groups, the location of vulnerable communities or critical infrastructure, and sensitive activities, even when no personal data in the GDPR sense is present. Satellite-based inferences can also carry geopolitical sensitivities, which matters for use cases such as displacement monitoring. This subsection describes the risk and the cases where it applies. The expected controls are set out in the privacy principle (3.3) and strategy 5.5.

## Dual-Use

Dual-use risk is the possibility that models and outputs built for civil EO services are used to cause harm, for example for surveillance, targeting or the profiling of vulnerable groups, or that capabilities developed for one purpose are repurposed for another. Developers should recognise this potential and develop models under strict governance and access conditions aligned with EU values. This subsection describes the forms of dual-use that are relevant to EO (high-resolution monitoring of people and sites, inference of sensitive activities, model misuse) and the factors that raise the risk (resolution, revisit time, linkage to other data, openness of model weights). The safeguards are set out in the human oversight and social impact principles (3.7, 3.8), strategy 5.9 and the release review in Section 11.
