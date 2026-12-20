---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Hallucination

Hallucination is the generation of content that is plausible but not supported by data or fact. In EO it concerns generative components, such as gap-filling and super-resolution, that can invent spatial detail, and language-based agents in the agentic reasoning layer that can produce unsupported statements. In decision support, for example during a flood or wildfire, a fabricated feature or statement can be mistaken for an observation. This subsection describes the forms hallucination takes and how it can be detected (consistency checks, uncertainty estimates, grounding in source data and knowledge graphs). The labelling of generated content is covered by the transparency principle (3.1) and strategy 5.7.

| **Risk tier** | **Example of FM hallucination** |
|-----------------|------------------------------------------|
| **Low** | An incorrect land-cover description in an exploratory application with no operational consequences. |
| **Medium** | An incorrect vegetation-change assessment influencing environmental monitoring results. |
| **High** | Incorrectly identifying flood-exposed infrastructure during emergency response, potentially misleading operational decisions. |

![](../../assets/guideline-media/media/image1.webp)
