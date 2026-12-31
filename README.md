# PoracleNG Documentation

Documentation for [PoracleNG](https://github.com/jfberry/PoracleNG). View the docs at [jfberry.github.io/PoracleNG-docs](https://jfberry.github.io/PoracleNG-docs/). Built with [MkDocs Material](https://squidfunk.github.io/mkdocs-material/).

## Local Development

```sh
pip install -r requirements.txt
mkdocs serve
```

Then open http://localhost:8000 to preview.

## Building

```sh
mkdocs build
```

Output is in the `site/` directory.

## Translations

The user guide (`docs/userguide/`) is available in French, German and Spanish. A translation of `page.md` is `page.fr.md`, `page.de.md` or `page.es.md`. Pages without one are shown in English, with a notice. The language menu comes from [mkdocs-static-i18n](https://ultrabug.github.io/mkdocs-static-i18n/), configured in `mkdocs.yml`.

After editing an English page in the user guide, update its translations and run:

```sh
python scripts/check_translations.py                # headings, commands, links and tables must match English
python scripts/check_translations.py --fix-anchors  # copy the English heading IDs to new or changed headings
```

Commands and `inline code` stay in English in every language, because English command words work on every server. The check can't see changes to plain wording, so use `git log` for those.

To add a language: add it to the `languages` list in `mkdocs.yml`, to `notices` in `overrides/main.html` and to `LOCALES` in the script, then add the pages.

## Deployment

Pushes to `main` automatically build and deploy to GitHub Pages via GitHub Actions.
