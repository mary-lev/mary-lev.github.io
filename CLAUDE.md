# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is a Jekyll-based academic portfolio website built with the al-folio theme. It presents the research of Mariia Levchenko, a literary scholar and software engineer and doctoral researcher at the University of Bologna, with projects, publications, writing and a CV. Page subtitles and agent-written research questions were removed on purpose: do not add descriptive taglines or text in the author's voice without asking. The site is hosted on GitHub Pages and includes features like academic CV, project galleries, blog posts, and bibliography management.

## Architecture

- **Jekyll Static Site Generator**: Uses Jekyll with al-folio theme for academic portfolios
- **Content Organization**:
  - `_pages/`: Main site pages (about, CV, projects, publications, blog)
  - `_posts/`: Writing: talks, research notes and older technical posts
  - `_projects/`: Individual project showcases
  - `_data/`: Structured data (CV info, repositories, venues)
  - `_bibliography/`: Academic papers and citations
- **Styling**: SCSS in `_sass/` with Bootstrap and custom academic theme
- **Assets**: Images, PDFs, Jupyter notebooks, and other media in `assets/`
- **Plugins**: Extensive Jekyll plugin ecosystem for academic features

## Development Commands

### Local Development

```bash
# Install dependencies
bundle install

# Serve locally (development)
bundle exec jekyll serve --watch --port=4000

# Build for production
bundle exec jekyll build
```

### Docker Development

```bash
# Run with Docker Compose
docker-compose up

# Access at http://localhost:8080
# Includes live reload and automatic config file watching
```

### Code Formatting

```bash
# Format Liquid templates and HTML
npx prettier --write "**/*.{html,liquid}" --plugin=@shopify/prettier-plugin-liquid
```

## Key Configuration

- **Main config**: `_config.yml` - Contains all site settings, theme options, plugin configuration
- **Content management**: Collections for news, projects, and posts
- **Academic features**: Jekyll Scholar for bibliography, imagemagick for responsive images
- **Social integration**: Links to GitHub, LinkedIn, Telegram, ORCID, Kaggle
- **Analytics**: Google Analytics enabled

## Content Types

- **Blog posts**: Markdown files in `_posts/` (the "Writing" section); the tag links shown on the Writing page are set by `display_tags` in `_config.yml`
- **Projects**: Individual project pages with images and descriptions. `featured_research: true` puts a project on the homepage; its link there uses `featured_label` (or `live_label`) with `live_url`. `llms_summary` is the project's line in `/llms.txt`
- **llms.txt**: rendered by Jekyll. Projects come from `_projects/` (not hidden, sorted by `importance`) and GitHub repositories from `_data/repositories.yml`; the profile, publications, datasets and Zenodo software are written by hand
- **Publications**: Managed via BibTeX files in `_bibliography/`
- **CV data**: JSON Resume format in `assets/json/resume.json` (sections listed under `jsonresume:` in `_config.yml`). Never add a phone number or private address.
- **Jupyter notebooks**: Integrated display of `.ipynb` files for data science projects

## Automation

- **Monthly site update** (`.github/workflows/site-update.yml`, 1st of each month, or run by hand): `.github/scripts/site_update.py` checks ORCID, OpenAlex and Zenodo (DataCite as fallback) for DOIs missing from the site, fetches their BibTeX, adds GitHub repositories with the `portfolio` topic to `_data/repositories.yml`, and opens or updates a draft pull request from the `site-update` branch. It also reports broken links (404, 410, missing domains), past posts in the future tense, and a homepage without the newest year's publications. DOIs listed in `.github/site-update-ignore.txt` are never suggested.
- **Add a talk** (`.github/ISSUE_TEMPLATE/add-talk.yml` and `.github/workflows/add-talk.yml`): an issue opened by the site owner with this form adds the talk to `presentations` in `assets/json/resume.json` and opens a pull request that closes the issue.

## Theme Customization

The site uses the al-folio academic theme with customizations:

- Custom SCSS variables and overrides in `_sass/`
- Academic-focused layouts in `_layouts/`
- Specialized includes for CV sections, publications, projects
- Dark/light theme support (currently disabled)
- Responsive image optimization with ImageMagick
