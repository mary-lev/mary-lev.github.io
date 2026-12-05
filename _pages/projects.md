---
layout: page
title: Research
permalink: /projects/
description: Research on literary texts, their editions and the communities in which they circulate.
nav: true
nav_order: 1
---

<div class="projects">
{% assign areas = site.research_areas | sort: 'order' %}
{% for area in areas %}
  <h2 class="mt-5"><a href="{{ area.url | relative_url }}" style="color: inherit">{{ area.title }}</a></h2>
  <p>{{ area.description }}</p>
  {% assign sorted_projects = site.projects | where: 'area', area.slug | sort: 'importance' %}
  <div class="grid">
    {% for project in sorted_projects %}
      {% include projects.liquid %}
    {% endfor %}
  </div>
{% endfor %}
</div>
