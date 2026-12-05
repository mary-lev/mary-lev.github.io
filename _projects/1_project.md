---
layout: research
title: Leggo Manzoni
description: Reading the Quarantana through forty commentaries and its translations.
img: assets/img/13.jpg
importance: 1
category: work
slug: leggomanzoni
area: editions
question: How does a reader compare what several commentators say about the same words in I promessi sposi?
status: Public digital edition
live_url: https://projects.dharc.unibo.it/leggomanzoni/
live_label: Read the edition
github: https://github.com/LeggoManzoni/leggomanzoni
papers:
  - levchenko2026tei
  - levchenko2026manzoni
  - levchenko2024commentare
  - levchenko2025tei
  - levchenko2024chr
---

Ersilia Russo, Beatrice Nava, Maria Levchenko and Giulia Menna developed the edition at the University of Bologna. Readers can move from a passage of Manzoni’s novel to its illustrations and compare the readings offered by different commentators.

{% include figure.liquid path="assets/img/13.jpg" alt="Leggo Manzoni digital edition homepage" class="img-fluid rounded" %}

## Encoding the commentary

Each word in the edition has an XML identifier. A note can point to the words it discusses even when it also contains quotations, illustrations or bibliographic references. The reading interface uses those links to display the commentary alongside the text.

{% include figure.liquid path="assets/img/14.jpg" alt="Text of the novel aligned with its commentary in the reading view" class="img-fluid rounded" %}

{% raw %}

```xml
<note xml:id="BadConf_intro-image1" type="comm" target="quarantana/intro.xml#intro_10000">
    <figure rend="bold">
        <figDesc>[intestazione]</figDesc>
    </figure>: l’intestazione dell’introduzione, inizialmente non prevista
        (cfr. <bibl corresp="#letteremanzoni">
        <hi rend="italic">Lettere</hi>, to. 11 p. 161</bibl>), è quella
        del «genietto», che apre anche i <rs>capp. VI, XVII, XXIII e
        XXXVIII</rs>. «Il genietto regge due fiaccole. Una dà fiamme,
        l’altra dà fumo: a indicare accensione di passione, da una parte; e
        spegnimento e ritrosia, dall’altra. L’intestazione è da favola
        boschereccia. E prende a modello, dall'<bibl corresp="#aminta">
        <hi rend="italic">Aminta</hi> del Tasso</bibl>, la disarmonia
        antiidillica introdotta dal Satiro con il suo attentato violento
        contro la vergine Silvia. L’intestazione compendia la violenza che è
        il presupposto del romanzo. E che sulla narrazione tutta incombe come
        minaccia, e come memento antiidillico» (<bibl corresp="#nigrops">Nigro</bibl>).
</note>
```

{% endraw %}
