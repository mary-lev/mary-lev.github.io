---
layout: research
title: NER Models Evaluation
description: Comparing traditional NER models and LLMs on Russian cultural announcements.
img: assets/img/ner_performance_heatmap.png
importance: 5
category: work
github: https://github.com/mary-lev/NER
slug: ner
redirect_from:
  - /projects/5_project/
  - /blog/2020/deeppavlov-ner/
  - /blog/2020/deeppvalov-ner/
papers:
  - levchenko2025ner
llms_summary: "traditional named entity recognition models compared with LLM-based methods on Russian cultural news texts; GPT-4o prompted for JSON output reached the highest F1 score for person names (0.93)."
---

Extracting person names from Russian cultural announcements is a practical problem in building the SPbLitGuide dataset (15,012 newsletters from 1999–2019). This project compares traditional NER models—spaCy, DeepPavlov BERT and RoBERTa Large—with language models (GPT-3.5-turbo, GPT-4, GPT-4o, GPT-4.1 and Mistral) on 1,000 manually annotated records prepared in Doccano.

## Results

Among the models compared in the paper, GPT-4o prompted for JSON output reached the highest F1 score (0.93) and GPT-4 the highest precision (0.99). A follow-up evaluation with GPT-4.1 reached an F1 score of 0.94, roughly ten points above the strongest traditional model (RoBERTa Large, 0.84).

| Model                     | Precision | Recall |   F1 |
| ------------------------- | --------: | -----: | ---: |
| `gpt-4.1-2025-04-14`      |      0.94 |   0.93 | 0.94 |
| `gpt-4o` (JSON)           |      0.96 |   0.90 | 0.93 |
| `gpt-4o`                  |      0.96 |   0.86 | 0.91 |
| `roberta_large`           |      0.92 |   0.77 | 0.84 |
| `spacy`                   |      0.84 |   0.81 | 0.83 |
| `mult_model` (DeepPavlov) |      0.94 |   0.71 | 0.81 |
| `gpt-3.5`                 |      0.95 |   0.71 | 0.81 |
| `rus_ner_model`           |      0.96 |   0.65 | 0.78 |

Most of the gain from language models comes from higher recall on less frequent or inconsistently formatted names; traditional models remain much cheaper to run at scale. In the paired significance test between GPT-4o and GPT-4.1, GPT-4.1 improved recall (+0.070, _p_ < 0.001) and F1 (+0.029, _p_ < 0.001) with a small drop in precision (−0.018, _p_ < 0.001). Because models tokenize Russian names differently, the evaluation normalizes span boundaries before computing scores.
