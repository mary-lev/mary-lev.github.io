---
layout: research
img: assets/img/intertextuality.png
title: Intertextuality in Russian poetry
slug: intertextuality
data_url: https://doi.org/10.5281/zenodo.24309021
data_title: "Attested, Not Exhaustive: Constructing and Evaluating Benchmarks for Literary Intertextuality Detection"
data_license: https://creativecommons.org/licenses/by/4.0/
data_description: "Data, code and results for the paper Attested, Not Exhaustive (Computational Humanities Research 2027): three commentary-derived golds of scholar-attested intertextual relations, retrieval probes and experiments."
importance: 3
description: Following motifs and quotations across poems.
llms_summary: "benchmarks for intertextuality detection built from scholarly commentaries (286 attested relations in Russian poetry, 158 evaluable against 45,452 poems), treated as attested rather than exhaustive."
---

Scholarly commentaries document intertextual relations, but never exhaust them. _Attested, Not Exhaustive: Constructing and Evaluating Benchmarks for Literary Intertextuality Detection_ (CHR 2027) treats commentary-derived gold as a versioned pool of scholarly attestations: evaluation measures recovery of documented relations, while new candidates require separate philological assessment. The cases are Russian poetry (286 attested relations, 158 evaluable against 45,452 poems), biblical references in Dostoevsky’s _Crime and Punishment_ and Dante–Duecento citations.

{% include figure.liquid path="assets/img/intertextuality.png" alt="Grid showing which attested relations each retrieval method finds, grouped into verbatim, close and loose relations" class="img-fluid rounded" caption="Which relations each probe retrieves: the 100 relations with a span on both sides, grouped by closeness band. A cell is filled when the probe ranks the attested referent among its first ten candidates; the bottom row is the rank fusion." %}
