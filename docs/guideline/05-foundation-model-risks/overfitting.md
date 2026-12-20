---
# Generated from the docx in source/ by scripts/build_from_docx.py.
# Do not edit: change the Google Doc and re-export instead.
generated: true
hide:
  - toc
---

# Overfitting

Overfitting occurs when a model fits its training distribution so closely that performance drops on new regions, seasons, sensors or events. FMs pretrained on large archives can still overfit to dominant geographies, land cover classes or acquisition conditions, which makes benchmark results optimistic for under-represented regions and conditions. This subsection covers the causes (data imbalance, spatial autocorrelation, leakage between training and test areas), the evidence expected from developers (spatially blocked validation, out-of-distribution and domain-shift tests), and the link to out-of-distribution detection by comparing embeddings.
