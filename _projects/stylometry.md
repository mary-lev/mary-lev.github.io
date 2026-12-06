---
layout: research
img: assets/img/stylometry.png
title: Authorship attribution in Russian and Italian poetry
slug: stylometry
importance: 2
description: Comparing stylometry and embeddings across two poetry corpora.
github: https://github.com/mary-lev/stylometry_or_embeddings
data_url: https://doi.org/10.5281/zenodo.18258252
code_url: https://doi.org/10.5281/zenodo.21736209
data_title: "Stylometry or Embeddings? Authorship Attribution for Russian and Italian Poetry"
data_license: https://creativecommons.org/licenses/by/4.0/
papers:
  - levchenko2026stylometry
llms_summary: "stylometry compared with embeddings for 29 Russian and 52 Italian poets; for the Russian poems, character sequences and word pairs explain most of the authorship signal, while the Italian embeddings retain more."
---

The study compares poems by 29 Russian and 52 Italian poets. It measures how much information about authorship remains in an embedding after accounting for features such as recurring character sequences and pairs of words.

For the Russian poems, these features explain most of the signal used for attribution. For the Italian poems, which span seven centuries, the embeddings retain more information. The public code reproduces the comparisons from the archived data.
