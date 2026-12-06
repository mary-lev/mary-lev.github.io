---
layout: research
title: Historical OCR Analysis
redirect_from: /projects/4_project/
description: How faithfully do language models transcribe eighteenth-century Russian books?
img: assets/img/ocr.png
importance: 4
category: work
github: https://github.com/mary-lev/historical-ocr-analysis
slug: historical-ocr
featured_research: true
live_url: https://mary-lev.github.io/historical-ocr-analysis/
live_label: Compare page images and transcriptions
featured_label: Open the viewer
papers:
  - levchenko2025corpora
  - levchenko2025ocr
llms_summary: "how faithfully language models transcribe eighteenth-century Russian books; models both lose historical letters and insert archaic ones, so the character error rate alone tells only part of the story."
---

Russian books printed in civil type preserve spellings that differ from both modern Russian and older Slavonic writing. A transcription can lose that evidence even when a reader would recognize every word.

## Comparing the page with the model

The viewer puts page images, reference transcriptions and model outputs side by side. The evaluation counts lost historical letters and archaic characters inserted where the printed page has none. Both types of error occur, so an overall character error rate tells only part of the story.
