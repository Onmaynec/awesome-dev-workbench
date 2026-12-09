# Contributing

Thanks for helping improve Awesome Dev Workbench. The goal is a useful, trustworthy catalogue rather than the largest possible list.

## Before proposing a tool

1. Search `data/catalog.json` and the README to avoid duplicates.
2. Read the [Curation Policy](docs/CURATION.md).
3. Confirm the official website and canonical repository, if one exists.
4. Check licence, pricing model, platforms, and deployment claims.
5. Write a short description of what the tool does, not marketing copy.

## Add or update an entry

Edit `data/catalog.json`. Keep entries alphabetically ordered within their category when practical; the renderer sorts display names automatically.

Every entry requires a unique kebab-case `id`, a valid category ID, concise English and Russian descriptions, an official HTTPS website, a repository URL or `null`, a tool kind, platform list, pricing model, licence, deployment model, and tags.

Do not guess a licence or imply that a free tier is the same as a free product. Use `unknown` or a careful note when information cannot be established.

## Validate locally

Python 3.10 or newer is sufficient; the project has no third-party runtime dependencies.

    python scripts/validate_catalog.py
    python scripts/render_catalog.py
    python scripts/render_catalog.py --check
    python -m unittest discover -s tests -v

Commit the updated generated README files together with the catalogue data.

## Pull requests

Keep pull requests focused. Explain why the tool is useful, cite official sources in the PR description, and mention any uncertain or edition-specific metadata. One well-researched entry is more valuable than a large unverified batch.

By contributing, you agree that your catalogue contributions are distributed under the repository's MIT licence.
