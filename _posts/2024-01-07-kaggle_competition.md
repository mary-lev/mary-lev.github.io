---
layout: post
title: My first Kaggle competition
date: 2024-01-07 09:56:00-0400
description: News classification for Russian
tags: kaggle classification news Russian
categories: competitions awards
related_posts: true
toc:
  sidebar: left
---

It was [my first Kaggle competition](https://www.kaggle.com/competitions/news-scraping-competition/overview), and I won!

The task was a straightforward news classification competition run by the Faculty of Computer Science (FCS) at the Higher School of Economics (HSE) as part of their bootcamp. What made the win interesting was how simple the final solution turned out to be.

<div class="row">
    <div class="col-sm mt-3 mt-md-0">
        {% include figure.liquid path="assets/img/19.jpg" title="example image" class="img-fluid rounded z-depth-1" %}
    </div>
</div>
<div class="caption">
    The Leaderboard.
</div>

## The challenge

The goal was to predict topic labels for Russian news articles (_Society/Russia_, _Science and Technology_, and several other categories). Rather than relying only on the provided training split, I inspected the test data carefully to see which sources and time periods it drew from, then scraped additional training articles—three years of archives from Lenta.ru and four years from Fontanka.ru.

## Complexity or simplicity?

At first, I tried gradient boosting (CatBoost and XGBoost) and even tested transformer models, but none of them gave the results I was hoping for. I stepped back and tried a much simpler setup: `CountVectorizer` and `TfidfVectorizer` paired with Logistic Regression. That pipeline was not only faster to iterate on, it also outperformed the heavier models.

## Results

Cross-validation accuracy reached 0.92 with `CountVectorizer` and 0.93 with `TfidfVectorizer`. On the competition leaderboard, the final model scored 0.98548 public accuracy and 0.98756 private accuracy—a good reminder that well-chosen training data and a simple baseline can beat more complex architectures.

I uploaded [both datasets used in this competition to Kaggle](https://www.kaggle.com/marialevchenko/datasets) so others can reuse them.

## Exploring further: topic modeling in Russian news

Working on this competition also pushed me to start a follow-up experiment on topic modeling in Russian news, looking at how topics and vocabulary shifted over those three years.

{::nomarkdown}
{% assign jupyter_path = "assets/jupyter/news-classification.ipynb" | relative_url %}
{% capture notebook_exists %}{% file_exists assets/jupyter/dostoevsky.ipynb %}{% endcapture %}
{% if notebook_exists == "true" %}
{% jupyter_notebook jupyter_path %}
{% else %}

<p>Sorry, the notebook you are looking for does not exist.</p>
{% endif %}
{:/nomarkdown}
