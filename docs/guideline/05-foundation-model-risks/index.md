---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Foundation Model Risks

This section is a risk register for foundation models in EO. FMs support generalisation across EO applications, and they bring risks that differ from those of task-specific models. The points needing particular attention are hallucination, overfitting to training distributions, opacity in large models, security vulnerabilities such as adversarial attacks or model inversion, and geoprivacy and potential geopolitical sensitivities in satellite-based inferences. For each risk, the subsections below describe what it is, how it appears in EO, and which principles and strategies address it. Advanced AI systems also have dual-use potential, which is handled through governance and access conditions. The register is reviewed and extended in each version of the guideline.

The guideline uses three risk tiers for outputs and uses. The tier sets the review needed before release, as defined in Section 11. Examples are given in the table in 4.1 and in Annex H. The deployer assigns the tier for each intended use and records it with the EU AI Act screening (DC-01).

- **Low:** limited consequences, with errors readily detectable and correctable.

- **Medium:** errors may affect analytical reliability, interpretation or planning, but can be identified and corrected through validation.

- **High:** errors could substantially affect safety, critical infrastructure, sensitive information or consequential decisions.

<!-- BEGIN subpage-links (generated: not in the docx) -->

<nav class="px-subpages" aria-label="Subsections" markdown>

<p class="px-subpages__title">In this section</p>

- [Hallucination](hallucination.md){ data-px-anchor="hallucination" }
- [Overfitting](overfitting.md){ data-px-anchor="overfitting" }
- [Model Opacity](model-opacity.md){ data-px-anchor="model-opacity" }
- [Adversarial Attacks](adversarial-attacks.md){ data-px-anchor="adversarial-attacks" }
- [Geoprivacy](geoprivacy.md){ data-px-anchor="geoprivacy" }
- [Dual-Use](dual-use.md){ data-px-anchor="dual-use" }

</nav>

<!-- END subpage-links -->
