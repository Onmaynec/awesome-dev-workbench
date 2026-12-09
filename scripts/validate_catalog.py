#!/usr/bin/env python3
"""Validate the Awesome Dev Workbench catalogue using only the Python standard library."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "data" / "catalog.json"
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\\d{4}-\\d{2}-\\d{2}$")
KINDS = {"app", "cli", "library", "framework", "platform", "service", "documentation", "learning-resource", "language", "runtime"}
PLATFORMS = {"windows", "linux", "macos", "web", "android", "ios", "any"}
PRICING = {"free", "freemium", "paid", "open-core", "usage-based", "varies", "unknown"}
DEPLOYMENT = {"local", "self-hosted", "cloud", "hybrid", "n/a"}
VERIFICATION_STATUSES = {"pending", "verified", "needs-review"}
REQUIRED_ENTRY_FIELDS = {"id", "name", "category", "description", "website", "repository", "kind", "platforms", "pricing", "license", "deployment", "tags", "verification"}


def load_catalog(path: Path = CATALOG_PATH) -> dict:
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def is_https_url(value: object) -> bool:
    if not isinstance(value, str):
        return False
    parsed = urlparse(value)
    return parsed.scheme == "https" and bool(parsed.netloc)


def validate_verification(value: object, prefix: str) -> list[str]:
    errors: list[str] = []
    if not isinstance(value, dict):
        return [f"{prefix} must be an object"]
    status = value.get("status")
    if status not in VERIFICATION_STATUSES:
        errors.append(f"{prefix}.status is not supported: {status}")
    checked_on = value.get("checked_on")
    sources = value.get("sources")
    if not isinstance(sources, list) or any(not is_https_url(source) for source in sources):
        errors.append(f"{prefix}.sources must be an array of HTTPS URLs")
        sources = []
    if status == "pending":
        if checked_on is not None or sources:
            errors.append(f"{prefix}: pending entries must have null checked_on and no sources")
    elif status in {"verified", "needs-review"}:
        if not isinstance(checked_on, str) or not DATE_RE.fullmatch(checked_on):
            errors.append(f"{prefix}.checked_on must use YYYY-MM-DD for reviewed entries")
        if not sources:
            errors.append(f"{prefix}.sources must contain at least one official source for reviewed entries")
    return errors


def validate_catalog(data: dict) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["catalogue root must be an object"]
    if data.get("schema_version") != 1:
        errors.append("schema_version must be 1")
    if not re.fullmatch(r"\\d+\\.\\d+\\.\\d+", str(data.get("catalog_version", ""))):
        errors.append("catalog_version must use semantic versioning")
    categories, entries = data.get("categories"), data.get("entries")
    if not isinstance(categories, list) or not categories:
        return errors + ["categories must be a non-empty array"]
    if not isinstance(entries, list) or not entries:
        return errors + ["entries must be a non-empty array"]

    category_ids: set[str] = set()
    for index, category in enumerate(categories):
        prefix = f"categories[{index}]"
        if not isinstance(category, dict):
            errors.append(f"{prefix} must be an object")
            continue
        cid = category.get("id")
        if not isinstance(cid, str) or not SLUG_RE.fullmatch(cid):
            errors.append(f"{prefix}.id must be a lowercase kebab-case slug")
        elif cid in category_ids:
            errors.append(f"duplicate category id: {cid}")
        else:
            category_ids.add(cid)
        for field in ("name", "description"):
            localized = category.get(field)
            if not isinstance(localized, dict) or not all(isinstance(localized.get(lang), str) and localized[lang].strip() for lang in ("en", "ru")):
                errors.append(f"{prefix}.{field} must contain non-empty en and ru values")

    seen_ids: set[str] = set()
    seen_websites: set[str] = set()
    seen_repositories: set[str] = set()
    category_counts = {cid: 0 for cid in category_ids}
    for index, entry in enumerate(entries):
        prefix = f"entries[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{prefix} must be an object")
            continue
        missing = REQUIRED_ENTRY_FIELDS - set(entry)
        if missing:
            errors.append(f"{prefix} missing fields: {', '.join(sorted(missing))}")
            continue
        eid = entry.get("id")
        if not isinstance(eid, str) or not SLUG_RE.fullmatch(eid):
            errors.append(f"{prefix}.id must be a lowercase kebab-case slug")
        elif eid in seen_ids:
            errors.append(f"duplicate entry id: {eid}")
        else:
            seen_ids.add(eid)
        category = entry.get("category")
        if category not in category_ids:
            errors.append(f"{prefix}.category references unknown category: {category}")
        else:
            category_counts[category] += 1
        description = entry.get("description")
        if not isinstance(description, dict) or not all(isinstance(description.get(lang), str) and description[lang].strip() for lang in ("en", "ru")):
            errors.append(f"{prefix}.description must contain non-empty en and ru values")
        if not isinstance(entry.get("name"), str) or not entry["name"].strip():
            errors.append(f"{prefix}.name must be a non-empty string")
        if not is_https_url(entry.get("website")):
            errors.append(f"{prefix}.website must be an HTTPS URL")
        elif entry["website"] in seen_websites:
            errors.append(f"duplicate website URL: {entry['website']}")
        else:
            seen_websites.add(entry["website"])
        repository = entry.get("repository")
        if repository is not None:
            if not is_https_url(repository):
                errors.append(f"{prefix}.repository must be null or an HTTPS URL")
            elif repository in seen_repositories:
                errors.append(f"duplicate repository URL: {repository}")
            else:
                seen_repositories.add(repository)
        if entry.get("kind") not in KINDS:
            errors.append(f"{prefix}.kind is not supported: {entry.get('kind')}")
        if entry.get("pricing") not in PRICING:
            errors.append(f"{prefix}.pricing is not supported: {entry.get('pricing')}")
        if entry.get("deployment") not in DEPLOYMENT:
            errors.append(f"{prefix}.deployment is not supported: {entry.get('deployment')}")
        if not isinstance(entry.get("license"), str) or not entry["license"].strip():
            errors.append(f"{prefix}.license must be a non-empty string")
        platforms = entry.get("platforms")
        if not isinstance(platforms, list) or not platforms:
            errors.append(f"{prefix}.platforms must be a non-empty array")
        elif any(platform not in PLATFORMS for platform in platforms):
            errors.append(f"{prefix}.platforms contains unsupported values")
        tags = entry.get("tags")
        if not isinstance(tags, list) or not tags or any(not isinstance(tag, str) or not tag.strip() for tag in tags):
            errors.append(f"{prefix}.tags must be a non-empty array of strings")
        elif len(tags) != len(set(tags)):
            errors.append(f"{prefix}.tags contains duplicates")
        documentation = entry.get("documentation")
        if documentation is not None and not is_https_url(documentation):
            errors.append(f"{prefix}.documentation must be null or an HTTPS URL")
        notes = entry.get("notes")
        if notes is not None and (not isinstance(notes, str) or not notes.strip()):
            errors.append(f"{prefix}.notes must be a non-empty string when provided")
        errors.extend(validate_verification(entry.get("verification"), f"{prefix}.verification"))

    empty_categories = [cid for cid, count in category_counts.items() if count == 0]
    if empty_categories:
        errors.append("categories without entries: " + ", ".join(empty_categories))
    if len(entries) < 20:
        errors.append("catalogue must contain at least 20 entries")
    return errors


def main() -> int:
    try:
        data = load_catalog()
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Unable to load catalogue: {exc}", file=sys.stderr)
        return 2
    errors = validate_catalog(data)
    if errors:
        print("Catalogue validation failed:")
        for error in errors:
            print(f" - {error}")
        return 1
    counts = {status: sum(item["verification"]["status"] == status for item in data["entries"]) for status in sorted(VERIFICATION_STATUSES)}
    print(f"Catalogue is valid: {len(data['entries'])} entries across {len(data['categories'])} categories.")
    print(f"Audit status: {counts['verified']} verified, {counts['needs-review']} needs review, {counts['pending']} pending.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
