# Catalogue Verification Log

Last updated: 2026-12-09

This log records the first source-backed audit pass for the seed catalogue. A project is marked **verified** only when the cited official sources support the relevant identity, licence, pricing, platform, and deployment notes. **Needs review** means an important maintenance or product-status question remains unresolved. **Pending** means the entry has not yet been reviewed; it is not a negative quality judgement.

## Progress

| Status | Entries |
| --- | ---: |
| Verified | 20 |
| Needs review | 1 |
| Pending | 73 |
| **Total** | **94** |

The machine-readable status and source URLs are stored on each entry in [`data/catalog.json`](../data/catalog.json). The validator enforces that reviewed entries include a date and at least one HTTPS source.

## First-pass findings

| Entry | Status | Finding and official sources |
| --- | --- | --- |
| Visual Studio Code | Verified | The `microsoft/vscode` source repository is MIT-licensed Code - OSS, while the Microsoft-branded VS Code distribution is under Microsoft's product licence. [Licence](https://code.visualstudio.com/License/) · [FAQ](https://code.visualstudio.com/docs/supporting/faq) |
| JetBrains IDEs | Verified | JetBrains offers a non-commercial licence for CLion, Rider, RubyMine, RustRover, WebStorm, and DataGrip; commercial licensing and other IDEs have separate terms. [Non-commercial use](https://www.jetbrains.com/non-commercial/) · [Licensing FAQ](https://sales.jetbrains.com/hc/en-gb/articles/18950890312210-The-free-non-commercial-licensing-FAQ) |
| OpenAI Codex CLI | Verified | The CLI runs locally; current installation documentation covers macOS, Linux, and Windows 11 via WSL2. Model access and billing are separate from the Apache-2.0 CLI source. [Repository](https://github.com/openai/codex) · [Install guide](https://github.com/openai/codex/blob/main/docs/install.md) |
| Aider | Verified | Aider itself is free and open source. Model costs depend on the selected provider; free endpoints and local models are also supported. [Install guide](https://aider.chat/docs/install.html) · [Model providers](https://aider.chat/docs/llms) |
| Continue | Needs review | The linked repository states it is read-only and no longer actively maintained after the final 2.0.0 release. Current official installation documentation remains available, so the project's current maintenance status needs follow-up. [Repository](https://github.com/continuedev/continue) · [Install docs](https://docs.continue.dev/ide-extensions/install) |
| Docker Engine | Verified | Docker Engine is the Linux daemon. On Windows and macOS, Docker Desktop provides the managed Linux environment; Docker Desktop has separate licensing terms. The Moby source is Apache-2.0. [Engine installation](https://docs.docker.com/engine/install/) · [Moby licence](https://github.com/moby/moby/blob/master/LICENSE) |
| GitHub CLI | Verified | `gh` is a local terminal client, available on Windows, macOS, and Linux; its source is MIT-licensed. [Manual](https://cli.github.com/manual/) · [Repository licence](https://github.com/cli/cli/blob/trunk/LICENSE) |
| Nix | Verified | The Nix repository's licence is LGPL v2.1 or later, represented as `LGPL-2.1-or-later`. [Repository](https://github.com/NixOS/nix) · [COPYING](https://github.com/NixOS/nix/blob/master/COPYING) |
| Grafana k6 | Verified | The open-source k6 CLI is AGPL-3.0. Grafana Cloud k6 is a separate hosted service with its own commercial terms. [Repository](https://github.com/grafana/k6) · [Documentation](https://grafana.com/docs/k6/latest/) |
| Testcontainers | Verified | Testcontainers is a family of language-specific libraries rather than one repository. For example, the Java implementation is MIT and the Python implementation is Apache-2.0; a Docker-API-compatible runtime is required. [Language support](https://testcontainers.com/getting-started/) · [Java licence](https://github.com/testcontainers/testcontainers-java/blob/main/LICENSE) · [Python licence](https://github.com/testcontainers/testcontainers-python/blob/main/LICENSE.txt) |
| OpenTelemetry | Verified | OpenTelemetry is a multi-repository ecosystem. The catalogue now links to the specification repository rather than implying that the Collector repository represents the entire project. [Documentation](https://opentelemetry.io/docs/) · [Specification repository](https://github.com/open-telemetry/opentelemetry-specification) |
| The Odin Project | Verified | The curriculum repository is CC BY-NC-SA 4.0; the main website source code is MIT. The curriculum cannot be reused commercially without permission. [FAQ](https://www.theodinproject.com/faq) · [Curriculum licence](https://github.com/TheOdinProject/curriculum/blob/main/license.md) |
| Rust | Verified | The Rust project is dual-licensed under MIT or Apache-2.0. [COPYRIGHT](https://github.com/rust-lang/rust/blob/main/COPYRIGHT) · [Project](https://www.rust-lang.org/) |
| Go | Verified | The Go source tree uses a BSD-style licence, confirmed by its official LICENSE file. [LICENSE](https://github.com/golang/go/blob/master/LICENSE) · [Go](https://go.dev/) |
| Python | Verified | CPython is distributed under the Python Software Foundation License, version 2. [LICENSE](https://github.com/python/cpython/blob/main/LICENSE) · [Python](https://www.python.org/) |
| Bun | Verified | Bun itself is MIT-licensed; bundled components such as JavaScriptCore/WebKit and other dependencies have their own licences. [Licence notes](https://github.com/oven-sh/bun/blob/main/LICENSE.md) · [Docs](https://bun.sh/docs) |
| Deno | Verified | The Deno runtime is MIT-licensed. [LICENSE](https://github.com/denoland/deno/blob/main/LICENSE.md) · [Documentation](https://docs.deno.com/) |
| uv | Verified | uv is dual-licensed under MIT or Apache-2.0; the catalogue now uses the SPDX expression `MIT OR Apache-2.0`. [Licence policy](https://github.com/astral-sh/uv/blob/main/docs/reference/policies/license.md) · [Docs](https://docs.astral.sh/uv/) |
| Poetry | Verified | The Poetry project repository carries an MIT licence. [LICENSE](https://github.com/python-poetry/poetry/blob/main/LICENSE) · [Docs](https://python-poetry.org/docs/) |
| pnpm | Verified | The pnpm package manager is MIT-licensed. The separate `pnpr` subproject in the monorepo has distinct PolyForm Shield terms. [Main licence](https://github.com/pnpm/pnpm/blob/main/LICENSE) · [pnpr terms](https://github.com/pnpm/pnpm/blob/main/pnpr/docs/license.md) |
| mise | Verified | The current CLI package metadata and repository licence both identify MIT. [LICENSE](https://github.com/jdx/mise/blob/main/LICENSE) · [Package metadata](https://github.com/jdx/mise/blob/main/Cargo.toml) |

## Audit rules

- Prefer official project documentation, source repositories, and licence files.
- Distinguish a product's source-code licence from the terms of its branded distribution, hosted service, or content.
- Record provider/API costs separately from the price of an open-source client.
- Use `null` for a repository when a multi-project ecosystem has no single canonical source repository.
- Do not infer maintenance health from stars or commit frequency alone.
- Do not mark a link or licence as verified merely because it appears in a search snippet; inspect the cited official source.

## Remaining work

The 73 pending entries still need source checks. The Continue entry needs a product-status decision. The next audit batch should also review the remaining build tools and JavaScript tooling, including Node.js, Vite, esbuild, Turborepo, Nx, and Bazel. Do not close [Issue #1](https://github.com/Onmaynec/awesome-dev-workbench/issues/1) until all entries have been reviewed and the full acceptance checklist is satisfied.
