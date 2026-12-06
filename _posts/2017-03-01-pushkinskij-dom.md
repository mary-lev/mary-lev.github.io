---
layout: post
title: "Comparative Analysis of the Manuscripts of 'Моление Даниила Заточника' Based on Vector Proximity"
date: 2017-03-01 08:05:37 +0200
categories: NLP experiments talks&projects
description: The Pushkinsky House (Saint-Petersburg), 1st March 2017
tags: word2vec stemmata KMeans
---

At a seminar of the Department of Old Russian Literature at the Institute of Russian Literature (Pushkinskij Dom), Elena Ripinskaya and I presented a vector-based experiment on the _stemma codicum_ of _Моление Даниила Заточника_ (_The Supplication of Daniel the Exile_).

Elena Ripinskaya, then a PhD candidate at the Institute of Russian Literature, formulated the philological problem and compiled a line-by-line collation table recording textual variants across 11 manuscript witnesses.

My part was the computational experiment: I represented the witnesses as vectors using word2vec and grouped them with k-means clustering to see how far purely distributional similarity recovers the manuscript groups established by traditional stemmatology.
