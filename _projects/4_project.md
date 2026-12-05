---
layout: research
title: Historical OCR Analysis
description: How faithfully do language models transcribe eighteenth-century Russian books?
img: assets/img/ocr.png
importance: 4
category: work
github: https://github.com/mary-lev/historical-ocr-analysis
slug: historical-ocr
area: ai
question: When a transcription looks plausible, has the model preserved the spelling on the page?
status: Public benchmark and published evaluations
featured_research: true
live_url: https://mary-lev.github.io/historical-ocr-analysis/
live_label: Compare page images and transcriptions
papers:
  - levchenko2025corpora
  - levchenko2025ocr
---

Russian books printed in civil type preserve spellings that differ from both modern Russian and older Slavonic writing. A transcription can lose that evidence even when a reader would recognize every word.

## Comparing the page with the model

The viewer puts page images, reference transcriptions and model outputs side by side. The evaluation counts lost historical letters and archaic characters inserted where the printed page has none. Both types of error occur, so an overall character error rate tells only part of the story.
