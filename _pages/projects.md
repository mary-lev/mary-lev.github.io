---
layout: page
title: Research
meta_description: "Research projects by Mariia Levchenko: Leggo Manzoni, translation alignment, historical OCR, St Petersburg literary networks, stylometry and Propp."
permalink: /projects/
nav: true
nav_order: 1
---

<div class="projects">
{% assign sorted_projects = site.projects | where_exp: "project", "project.hidden != true" | sort: "importance" %}
  <div class="grid">
    {% for project in sorted_projects %}
      {% include projects.liquid %}
    {% endfor %}
  </div>
</div>
