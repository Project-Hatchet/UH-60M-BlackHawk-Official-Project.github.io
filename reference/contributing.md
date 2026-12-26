---
title: Contributing to the Documentation
lead: How to improve the UH-60M Black Hawk field manual.
keywords: [contributing, documentation, jekyll, markdown, figures, pull request]
---

This repository contains the documentation for the UH-60M Black Hawk Official
Project mod for Arma 3. Documentation changes are welcome, including
corrections, clarifications, new procedures, and improved illustrations.

## Contribution Workflow

1. Fork the [documentation repository]({{ site.links.docs_repo }}).
2. Create a branch for your change.
3. Make the smallest focused change that solves the problem.
4. Build and check the site locally.
5. Open a pull request against `master`.

Use the [issue tracker]({{ site.links.issues }}) for errors, missing
information, or proposed documentation work. Use [Discord]({{ site.links.discord
}}) for questions that need discussion before you begin.

## What to Write

- Describe the current UH-60M mod, not an earlier version or another aircraft.
- Write for players and crew members. Prefer clear instructions and short
  sentences.
- Explain what a control or system does and when the reader should use it.
- Distinguish between implemented, unavailable, and incomplete functionality.
- Verify procedures in the mod where possible. Do not present guesses as facts.
- Use the terminology already used by the aircraft and the surrounding pages.
- Keep unrelated wording, formatting, and site changes out of a focused pull
  request.

## Where Content Belongs

| Content | Location |
| --- | --- |
| Player pages, one folder per menu category | `getting-started/`, `aircraft/`, `flying/`, `displays/`, `targeting/`, `weapons/`, `mission/` |
| Developer and framework documentation | `developer/` |
| Changelogs and stable reference material | `reference/` |
| Navigation entries | `_data/nav.yml` |
| Figure specifications | `_data/figures/` |
| Generated figure SVGs | `_includes/figures/` |
| Site images | `images/` |
| Site styling and behavior | `assets/` |

Pages normally use the directory that matches their navigation section. New
pages must be added to `_data/nav.yml`; creating a Markdown file alone does not
add it to the site menu.

## Writing a Page

Each Markdown page begins with YAML front matter:

```yaml
---
title: Page title
lead: One sentence describing the page.
---
```

Use the existing pages in the same section as examples. Link to other pages
and images with `relative_url` so links work both locally and on GitHub Pages:

```liquid
[Startup]({{ '/flying/startup/' | relative_url }})
<img src="{{ '/images/example.png' | relative_url }}" alt="Description">
```

Use Markdown headings to structure the page. Procedures should use numbered
lists. Keep image alternative text meaningful, and include a caption or
explanation when an image is necessary to understand a procedure.

## Figures

Figures use a YAML specification and a generated SVG:

```text
_data/figures/<id>.yml
_includes/figures/<id>.svg
```

Insert a figure into a page with:

```liquid
{% raw %}{% include fig.html id="uh60m-example" %}{% endraw %}
```

The example above renders as follows:

{% include fig.html id="uh60m-example" %}

The YAML specification defines the SVG `viewBox`, drawing elements, and
optional numbered callouts. Callout numbers must match the generated markers
and the legend shown with the figure.

Install the Python dependency listed in `requirements.txt`, then rebuild
figures with:

```bash
python -m pip install -r requirements.txt
python _tools/figures/build_figures.py
```

You can rebuild only selected figures:

```bash
python _tools/figures/build_figures.py mpd-eng
```

Review the generated SVG when changing a figure. Confirm that the figure
renders, callout lines point to the intended controls, and the marker numbers
match the legend.

## Building the Site Locally

The project uses Ruby, Bundler, and Jekyll. Install the Ruby version supported
by the `Gemfile`, then run:

```bash
bundle install
bundle exec jekyll serve
```

Open <http://localhost:4000>. To perform a production-style build instead:

```bash
bundle exec jekyll build
```

Docker is also supported:

```bash
docker compose up --build
```

The Docker server is available at <http://localhost:4000>. Stop it with:

```bash
docker compose down
```

## Checks Before Opening a Pull Request

Run the site build:

```bash
bundle exec jekyll build
```

Run the link and HTML check:

```bash
bundle exec htmlproofer ./_site --allow-hash-href --empty-alt-ignore --assume-extension
```

Then verify that:

- the changed page appears in the navigation;
- internal links use the correct generated URLs;
- images load and have useful alternative text;
- figures and callout legends match;
- procedures and terminology are consistent with nearby pages;
- no unrelated generated, local, or temporary files are included.

GitHub Actions runs the Jekyll build for pushes and pull requests targeting
`master`. A pull request should pass that build before it is considered ready
for review.

## Pull Requests

Describe the user-facing result in the pull-request summary. Include the
affected pages, explain any behavior or terminology decision, and report the
local checks you ran. Include screenshots when changing layout, styling,
figures, or other visual content.

Reviewers may ask for corrections to technical accuracy, terminology,
navigation, accessibility, or generated assets before merging.
