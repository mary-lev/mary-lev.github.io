---
layout: post
lang: ru
excerpt: Эксперименты с прямой речью в романе Достоевского.
title: Talks and Sounds in "Crime and Punishment"
redirect_from: /blog/2019/crime_and_punsihment/
date: 2019-10-19 17:39:00
tags: ipynb NLP charts Dostoevsky
featured: true
description: Exploring speech and sound in Dostoevsky’s novel with Python.
---

{::nomarkdown}
{% assign jupyter_path = "assets/jupyter/dostoevsky.ipynb" | relative_url %}
{% capture notebook_exists %}{% file_exists assets/jupyter/dostoevsky.ipynb %}{% endcapture %}
{% if notebook_exists == "true" %}
{% jupyter_notebook jupyter_path %}
{% else %}

<p>Sorry, the notebook you are looking for does not exist.</p>
{% endif %}
{:/nomarkdown}
