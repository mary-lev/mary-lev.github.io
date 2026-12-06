---
layout: research
title: ALTO-to-TEI Converter
redirect_from: /projects/3_project/
description: Converting eScriptorium ALTO XML to TEI with Segmonto structure.
img: assets/img/alto_to_tei.png
importance: 3
category: work
github: https://github.com/mary-lev/alto2tei
slug: alto-to-tei
llms_summary: "converts eScriptorium ALTO XML to TEI, with Segmonto document structure."
---

`alto2tei` converts ALTO XML files exported from eScriptorium into TEI XML, using the Segmonto ontology to classify page zones and line types.

## Page and book conversion

The repository provides two scripts for different workflows:

- **Page-level (`alto2tei.py`)** converts individual ALTO files into separate TEI documents, preserving layout structure and line breaks.
- **Book-level (`alto2teibook.py`)** reads `METS.xml` to order pages across a whole volume, merges paragraphs and hyphenated words across page breaks, and writes a single TEI document with optional facsimile zones.

## Configuration and mapping

Mapping rules are stored in YAML rather than hard-coded in Python, so new zone or line types can be added for a specific corpus without editing the scripts. Out of the box, the converter handles standard Segmonto regions (`MainZone`, `MarginTextZone:note`, `MarginTextZone:outer`, `NumberingZone`, `RunningTitleZone`, `QuireMarksZone`) and line types (`HeadingLine`, `CustomLine:paragraph_start`, `CustomLine:verse`, `CustomLine:speaker`, `CustomLine:catchword`, `CustomLine:signature`), mapping them to TEI elements such as `<p>`, `<lg>`/`<l>`, `<head>`, `<pb>`, `<fw>` and `<note type="footnote">`.
