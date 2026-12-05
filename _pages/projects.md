---
layout: page
title: Research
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
