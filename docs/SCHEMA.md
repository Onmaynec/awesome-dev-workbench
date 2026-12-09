# Catalogue Schema

The canonical data source is `data/catalog.json`. README catalogue sections are generated from it.

## Root object

| Field | Type | Meaning |
| --- | --- | --- |
| `schema_version` | integer | Data format version; currently `1`. |
| `catalog_version` | string | Catalogue release in semantic-version format. |
| `title` | string | Project title. |
| `description` | string | Short project description. |
| `categories` | array | Bilingual category definitions. |
| `entries` | array | Curated tools and resources. |

## Category object

- `id`: unique lowercase kebab-case identifier.
- `name.en`, `name.ru`: English and Russian category names.
- `description.en`, `description.ru`: concise bilingual scope descriptions.

## Entry object

| Field | Required | Meaning |
| --- | --- | --- |
| `id` | Yes | Unique lowercase kebab-case identifier. |
| `name` | Yes | Official product or project name. |
| `category` | Yes | Existing category ID. |
| `description.en`, `description.ru` | Yes | Accurate, concise bilingual descriptions. |
| `website` | Yes | Canonical HTTPS website or project page. |
| `repository` | Yes | Canonical source repository URL, or `null`. |
| `documentation` | No | Official documentation URL, or `null`. |
| `kind` | Yes | One of the supported tool types. |
| `platforms` | Yes | Supported platforms from the controlled vocabulary. |
| `pricing` | Yes | Pricing model, not an exact price. |
| `license` | Yes | SPDX identifier, named licence, or a careful edition-specific note. |
| `deployment` | Yes | Where/how the tool is typically run. |
| `tags` | Yes | Short, lowercase discovery tags. |
| `notes` | No | Important caveat, edition distinction, or usage-cost note. |
| `verification` | Yes | Per-entry audit state, check date, and official source URLs. |

## Verification object

Each entry must include a `verification` object:

| Field | Type | Meaning |
| --- | --- | --- |
| `status` | string | `pending`, `verified`, or `needs-review`. |
| `checked_on` | string or null | ISO date (`YYYY-MM-DD`) for reviewed entries; null while pending. |
| `sources` | array | Official HTTPS URLs consulted during the review. |

A `pending` entry must have a null date and an empty source list. A `verified` entry has been checked against its cited official sources. A `needs-review` entry has been inspected but has an unresolved maintenance, licensing, platform, distribution, pricing, or product-status question. A source URL alone does not imply that every metadata field has been verified.

## Controlled values

- `kind`: `app`, `cli`, `library`, `framework`, `platform`, `service`, `documentation`, `learning-resource`, `language`, `runtime`.
- `platforms`: `windows`, `linux`, `macos`, `web`, `android`, `ios`, `any`.
- `pricing`: `free`, `freemium`, `paid`, `open-core`, `usage-based`, `varies`, `unknown`.
- `deployment`: `local`, `self-hosted`, `cloud`, `hybrid`, `n/a`.

## Important distinctions

- `free` does not mean open source.
- A free tier is `freemium`, not `free`.
- `open-core` means an open-source core with commercial additions or services.
- `usage-based` means cost depends on consumption; do not invent a fixed price.
- A repository licence may not cover hosted services, content, trademarks, or commercial editions.
- Use `any` for libraries and language-agnostic resources only when platform restrictions genuinely do not apply.
