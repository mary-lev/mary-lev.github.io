---
layout: post
research: leggomanzoni
selected_writing: true
title: "TEI Encoding as a Unified Structure for Multilingual Digital Editions"
meta_description: "AIUCD 2025 talk: TEI encoding as one structure for the LeggoManzoni multilingual edition of I Promessi Sposi, its translations and commentaries."
date: 2025-06-11 09:00:00 +0000
categories: conferences digital-editions
description: AIUCD-2025, Verona, Italy
tags: TEI digital-editions multilingual-texts XML encoding LeggoManzoni
---

At AIUCD 2025 (14th Annual Conference of the Association of Digital Humanities and Digital Culture) in Verona, I presented a paper co-authored with Beatrice Nava and Ersilia Russo on using TEI XML as a unified architecture for multilingual digital editions, taking [Leggo Manzoni](/projects/leggomanzoni/) as our case study.

The central encoding problem in a multilingual edition is keeping heterogeneous layers—a base text, multiple commentaries and translations in different languages—aligned without duplicating text or breaking validation. In Leggo Manzoni, the 1840–42 _Quarantana_ edition of _I Promessi Sposi_ is anchored at the word level with XML identifiers. Commentary notes point directly to the exact words they discuss, even when a note itself contains quotations, illustrations or bibliographic references. Translations in ten languages are aligned to the same base text at the sentence and segment level, with alignments generated automatically and reviewed by editors.

Separating the base transcription from the commentary and alignment links keeps each layer maintainable and reusable: the same TEI files drive the web reading interface and can be queried directly for translation studies and comparative analysis.

For an example of the XML markup and links to the edition, code and related papers, see the [Leggo Manzoni project page](/projects/leggomanzoni/).
