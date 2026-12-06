---
layout: research
title: DiScEPT translation alignment
redirect_from: /projects/7_project/
description: Aligning multilingual texts for digital scholarly editions.
img: assets/img/discept.png
importance: 7
category: work
github: https://github.com/mary-lev/bertalign-api
slug: discept
llms_summary: "BertAlign service that proposes passage alignments between a text and its translation, from plain text or TEI XML, stored as stand-off annotations."
---

DiScEPT develops tools for multilingual scholarly editions at the Istituto Italiano di Studi Germanici. Its BertAlign service proposes correspondences between passages in a source text and a translation.

## Method and output

The service compares multilingual sentence embeddings and allows several sentences on one side to match a single sentence on the other. It accepts plain text or TEI XML. Editors can store the proposed links as stand-off annotations, keeping the transcription and the alignment separate.
