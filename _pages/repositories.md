---
layout: page
title: Resources
meta_description: "Digital editions, visualizations, datasets and research software by Mariia Levchenko, with links to code repositories and project notes."
permalink: /repositories/
nav: true
nav_order: 4
---

## Editions and interactive resources

{% assign projects = site.projects | sort: 'importance' %}
{% for project in projects %}{% if project.live_url %}

- [{{ project.title }}]({{ project.live_url }}) · {{ project.description }} [Project notes]({{ project.url | relative_url }})
  {% endif %}{% endfor %}

## Datasets

{% for project in projects %}{% if project.data_url %}

- [{{ project.title }} — data and citation]({{ project.data_url }})
  {% endif %}{% endfor %}

## Software

{% for repo in site.data.repositories.github_repos %}

- [{{ repo }}](https://github.com/{{ repo }}){% if site.data.repositories.repo_descriptions[repo] %} · {{ site.data.repositories.repo_descriptions[repo] }}{% endif %}
  {% endfor %}
