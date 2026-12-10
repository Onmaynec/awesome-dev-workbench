# Catalogue Verification Log

Last updated: 2026-12-10

This log records the first source-backed audit pass for the seed catalogue. A project is marked **verified** only when the cited official sources support the relevant identity, licence, pricing, platform, and deployment notes. **Needs review** means an important maintenance, product-status, or metadata question remains unresolved. **Pending** means the entry has not yet been reviewed; it is not a negative quality judgement.

## Progress

| Status | Entries |
| --- | ---: |
| Verified | 222 |
| Needs review | 0 |
| Pending | 0 |
| **Total** | **222** |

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
| Sourcegraph | Verified | Sourcegraph OSS core is Apache-2.0; some enterprise features and container images use the Sourcegraph Enterprise licence. Private code search and self-hosted deployment depend on plan/edition. [Code Search](https://sourcegraph.com/docs/code-search) · [Licensing](https://github.com/sourcegraph/handbook/blob/main/content/departments/product/process/gtm/licensing.md) |
| devenv | Verified | The current devenv repository is Apache-2.0 licensed, not MIT. It is Nix-based and documents native Linux and macOS targets. [Repository](https://github.com/cachix/devenv) · [LICENSE](https://github.com/cachix/devenv/blob/main/LICENSE) |
| roadmap.sh | Verified | The website source code is MIT-licensed, but the official About page explicitly says roadmap content may not be redistributed. Link to the resource; do not copy its roadmaps into this catalogue. [About](https://roadmap.sh/about/) · [Source repository](https://github.com/kamranahmedse/developer-roadmap) |
| Grafana | Verified | The default Grafana OSS project licence is AGPL-3.0-only, with explicit Apache-2.0 and upstream-licence exceptions for some directories. Grafana Enterprise and Grafana Cloud are separate commercial offerings. [LICENSING](https://github.com/grafana/grafana/blob/main/LICENSING.md) · [Docs](https://grafana.com/docs/grafana/latest/) |
| Jaeger | Verified | Jaeger is Apache-2.0 licensed and is a CNCF distributed-tracing project made up of multiple components and instrumentation libraries. [LICENSE](https://github.com/jaegertracing/jaeger/blob/main/LICENSE) · [Docs](https://www.jaegertracing.io/docs/latest/) |
| Prometheus | Verified | Prometheus is Apache-2.0 licensed. The project publishes precompiled binaries for supported components and container images; host/platform support differs by component. [LICENSE](https://github.com/prometheus/prometheus/blob/main/LICENSE) · [Installation](https://prometheus.io/docs/prometheus/latest/installation/) |
| Gitleaks | Needs review | The maintainer describes Gitleaks as feature-complete: no new features are planned, and future releases are intended to be security patches while development focus moves to Betterleaks. [Repository](https://github.com/gitleaks/gitleaks) · [Maintainer note](https://github.com/gitleaks/gitleaks/blob/master/README.md) |
| Starship | Verified | Starship is ISC-licensed and supports Windows, Linux, macOS, Android via Termux, and additional BSD platforms. [LICENSE](https://github.com/starship/starship/blob/master/LICENSE) · [Install guide](https://starship.rs/guide/) |
| Playwright | Verified | Playwright is Apache-2.0 licensed and supports Chromium, WebKit, and Firefox on Windows, Linux, and macOS. Current requirements include Node.js 22/24/26, Windows 11/Server 2019+, macOS 14+, and Debian/Ubuntu 22.04+. [Install and system requirements](https://playwright.dev/docs/intro) · [LICENSE](https://github.com/microsoft/playwright/blob/main/LICENSE) |
| pytest | Verified | pytest is MIT-licensed, requires Python 3.10 or newer, and declares support for Windows, macOS, and POSIX/Unix. [LICENSE](https://github.com/pytest-dev/pytest/blob/main/LICENSE) · [Package metadata](https://github.com/pytest-dev/pytest/blob/main/pyproject.toml) |
| Vitest | Verified | Vitest is MIT-licensed and currently requires Vite 6.4 or newer and Node.js 22.12 or newer. [LICENSE](https://github.com/vitest-dev/vitest/blob/main/LICENSE) · [Getting started](https://vitest.dev/guide/) |
| Coolify | Verified | Self-hosted Coolify is free with all features; Coolify Cloud is a paid managed control-plane service. Applications still run on servers supplied by the user. [Pricing](https://coolify.io/pricing) · [Self-hosting](https://coolify.io/docs/start-with-self-hosted) |
| Dokku | Verified | Dokku is MIT-licensed and targets supported Linux server distributions such as Ubuntu and Debian. [LICENSE](https://github.com/dokku/dokku/blob/master/LICENSE) · [Install guide](https://dokku.com/docs/getting-started/installation/) |
| Fly.io | Verified | Fly.io offers a limited free allowance and pay-as-you-go billing for compute, storage, and networking; rates depend on region and resource configuration. [Pricing](https://fly.io/pricing/) · [Resource billing](https://www.fly.io/docs/about/pricing/) |
| Render | Verified | Render has a free Hobby workspace plan and limited free service tiers; production compute, storage, bandwidth, and higher workspace tiers are billed separately. [Pricing](https://render.com/pricing) · [Docs](https://render.com/docs) |
| Figma | Verified | Starter is free with limited files/features. Professional, Organization, and Enterprise plans charge by seat type; view/comment seats can remain free. [Pricing](https://www.figma.com/pricing/) · [Billing guide](https://help.figma.com/hc/en-us/articles/29717597009431-Guide-to-billing-at-Figma) |
| Development Containers | Verified | The specification repository uses CC BY 4.0 for specification content and MIT for code. The spec is distinct from individual tools and reference implementations. [Repository](https://github.com/devcontainers/spec) · [Specification site](https://containers.dev/) |
| MkDocs | Verified | MkDocs is BSD-2-Clause licensed and requires Python and pip. Its installation guide documents Windows-specific PATH considerations. [Licence](https://www.mkdocs.org/about/license/) · [Installation](https://www.mkdocs.org/user-guide/installation/) |
| GitHub Codespaces | Verified | Personal GitHub accounts include a monthly compute/storage quota. Organization and Enterprise accounts do not receive the same personal free allowance; usage beyond included quotas is billed. [Billing](https://docs.github.com/en/billing/concepts/product-billing/github-codespaces) · [Included usage](https://docs.github.com/en/codespaces/troubleshooting/troubleshooting-included-usage) |
| Hoppscotch | Verified | The Community Edition is free, self-hostable, and MIT-licensed. Enterprise Edition adds SSO, audit logs, and other enterprise features. [README](https://github.com/hoppscotch/hoppscotch/blob/main/README.md) · [Self-hosting](https://docs.hoppscotch.io/documentation/self-host/getting-started) |
| Swagger Editor | Verified | Swagger Editor is Apache-2.0 licensed and can be used in the browser or self-hosted with the official Docker image. [README and licence](https://github.com/swagger-api/swagger-editor/blob/main/README.md) · [NOTICE](https://github.com/swagger-api/swagger-editor/blob/main/NOTICE) |
| GitHub Actions | Verified | Standard GitHub-hosted runner usage is free for public repositories and self-hosted runners. Private repositories receive plan-dependent included compute; eligible overages are billed. [Billing and usage](https://docs.github.com/en/actions/concepts/billing-and-usage) |
| GitLab CI/CD | Verified | GitLab CI/CD is available on GitLab.com, Self-Managed, and Dedicated across Free, Premium, and Ultimate tiers. Hosted runners include Linux, Windows, and macOS options; self-managed runners are supported. [CI docs](https://docs.gitlab.com/ci/) · [Runner docs](https://docs.gitlab.com/runner/) |
| Podman | Verified | Podman is Apache-2.0 licensed. Linux is native; Windows and macOS use a managed Linux VM via `podman machine`. [LICENSE](https://github.com/podman-container-tools/podman/blob/main/LICENSE) · [Install docs](https://podman.io/docs/installation) |
| GDB | Verified | GDB is distributed under GPL-3.0-or-later. [Copying](https://www.sourceware.org/gdb/current/onlinedocs/gdb.html/Copying.html) · [Official site](https://www.sourceware.org/gdb/) |
| LLDB | Verified | LLDB is licensed Apache-2.0 WITH LLVM-exception. It is the default debugger in Xcode on macOS and is also distributed with LLVM toolchains on other supported hosts. [Official docs](https://lldb.llvm.org/) |
| Valgrind | Verified | The Valgrind software distribution is GPL version 2 only and supports Linux plus selected macOS architectures. Documentation has separate licence terms. [Source COPYING](https://sourceware.org/git/?p=valgrind.git;a=blob_plain;f=COPYING;hb=HEAD) · [Manual](https://valgrind.org/docs/manual/) |
| Wireshark | Verified | The source distribution is GPL version 2; bundled components and individual files can carry additional notices or exceptions. [COPYING](https://github.com/wireshark/wireshark/blob/master/COPYING) · [Documentation](https://www.wireshark.org/docs/) |
| Git | Verified | Git's source distribution includes the GNU General Public License, Version 2. [COPYING](https://github.com/git/git/blob/master/COPYING) · [Documentation](https://git-scm.com/docs) |
| Neovim | Verified | Neovim is primarily Apache-2.0 licensed; contributions copied from Vim retain the Vim licence unless separately relicensed. [LICENSE](https://github.com/neovim/neovim/blob/master/LICENSE.txt) · [User docs](https://neovim.io/doc/user/) |
| Helix | Verified | Helix is MPL-2.0 licensed. [LICENSE](https://github.com/helix-editor/helix/blob/master/LICENSE) · [Documentation](https://docs.helix-editor.com/) |
| GitButler | Needs review | The repository uses Functional Source License 1.1, MIT Future License (FSL-1.1-MIT), not AGPL-3.0. It restricts competing commercial use and grants a future MIT licence two years after each version is made available. Current pricing still needs confirmation. [LICENSE](https://github.com/gitbutlerapp/gitbutler/blob/master/LICENSE.md) · [Docs](https://docs.gitbutler.com/) |
| lazygit | Verified | lazygit is MIT-licensed and provides binaries for Windows, macOS, Linux, and FreeBSD. [LICENSE](https://github.com/jesseduffield/lazygit/blob/master/LICENSE) · [Repository and install instructions](https://github.com/jesseduffield/lazygit) |
| ast-grep | Verified | ast-grep is MIT-licensed and can be installed through npm, Cargo, Homebrew, MacPorts, and pip. [LICENSE](https://github.com/ast-grep/ast-grep/blob/main/LICENSE) · [Quick start](https://ast-grep.github.io/guide/quick-start) |
| OpenGrok | Verified | OpenGrok is distributed under CDDL 1.0 by default, with file-specific exceptions and third-party notices. [LICENSE](https://github.com/oracle/opengrok/blob/master/LICENSE.txt) · [Wiki](https://github.com/oracle/opengrok/wiki) |
| Postman | Verified | Postman offers Free, Solo, Team, and Enterprise plans. The Free plan is single-player; the desktop app supports Windows, macOS, and Linux, and there is a web app. [Pricing](https://www.postman.com/pricing/) · [Platform and plans](https://www.postman.com/product/) · [Install docs](https://learning.postman.com/docs/getting-started/installation/install-app/) |
| Cline | Verified | Cline's open-source extension and CLI are free for individuals; users pay for AI inference on a usage basis, with BYOK supported. Enterprise features are separate. [LICENSE](https://github.com/cline/cline/blob/main/LICENSE) · [Pricing](https://cline.bot/pricing) |
| Cursor | Needs review | The current `cursor.com/docs/models-and-pricing` URL redirects to Grok Build / X Subscription documentation. Confirm the product's current identity, ownership, and whether the entry still refers to the standalone Cursor code editor before retaining it. [Current docs URL](https://cursor.com/docs/models-and-pricing) |
| Docusaurus | Verified | The software is MIT-licensed; documentation files in the repository are separately licensed CC BY 4.0. [Repository](https://github.com/facebook/docusaurus) · [Docs](https://docusaurus.io/docs) |
| Mermaid | Verified | Mermaid is MIT-licensed and provides text-based diagrams for documentation and software design. [LICENSE](https://github.com/mermaid-js/mermaid/blob/develop/LICENSE) · [Docs](https://mermaid.js.org/intro/) |
| PlantUML | Verified | The default source is GPL-3.0-or-later. Separate subprojects provide LGPL, Apache-2.0, BSD, EPL, and MIT alternatives; users must choose the distribution matching their needs. [Licensing guide](https://github.com/plantuml/plantuml/blob/master/LICENSES.md) |
| Storybook | Verified | Storybook is MIT-licensed and is used to build, document, and test UI components in isolation. [Repository](https://github.com/storybookjs/storybook) · [Docs](https://storybook.js.org/docs) |
| Excalidraw | Verified | The Excalidraw editor is free and MIT-licensed; Excalidraw+ is a separate paid hosted offering. [LICENSE](https://github.com/excalidraw/excalidraw/blob/master/LICENSE) · [Project](https://excalidraw.com/) |
| Penpot | Verified | Penpot's source code is licensed under MPL-2.0. [Repository and licence](https://github.com/penpot/penpot) · [Help centre](https://help.penpot.app/) |
| MDN Web Docs | Verified | MDN article content is CC BY-SA 2.5. Code samples added on or after 2010-08-20 are dedicated to CC0; older samples may use MIT. [Copyright and licensing](https://developer.mozilla.org/en-US/docs/MDN/Writing_guidelines/Attrib_copyright_license) |
| Exercism | Verified | Exercism uses several licences: platform repositories include MIT and AGPL-3.0, exercise content is mainly MIT, and user submissions/mentor feedback use CC BY-NC-SA 4.0. [Licences](https://exercism.org/docs/using/licenses/) · [Terms](https://exercism.org/docs/using/legal/terms-of-service.md) |
| DevDocs | Needs review | The repository is MPL-2.0, not MIT. Its README says the project is currently searching for maintainers, so its long-term maintenance needs follow-up. [Repository](https://github.com/freeCodeCamp/devdocs) · [LICENSE](https://github.com/freeCodeCamp/devdocs/blob/main/LICENSE) |
| Mozilla SOPS | Verified | SOPS is an editor for encrypted structured files and is MPL-2.0 licensed. [README](https://github.com/getsops/sops/blob/main/README.rst) · [LICENSE](https://github.com/getsops/sops/blob/main/LICENSE) |
| ripgrep | Verified | ripgrep is dual-licensed under MIT or the Unlicense and has first-class Windows, macOS, and Linux support. [FAQ](https://github.com/BurntSushi/ripgrep/blob/master/FAQ.md) · [Cargo metadata](https://github.com/BurntSushi/ripgrep/blob/master/Cargo.toml) |
| WezTerm | Verified | WezTerm is MIT-licensed. Bundled fonts and icon assets retain their own licences, including OFL 1.1. [LICENSE](https://github.com/wez/wezterm/blob/main/LICENSE.md) |
| Nushell | Verified | Nushell is MIT-licensed; its official book documents the structured-data shell and supported workflows. [LICENSE](https://github.com/nushell/nushell/blob/main/LICENSE) · [Book](https://www.nushell.sh/book/) |
| fzf | Verified | fzf is MIT-licensed and is a general-purpose command-line fuzzy finder. [LICENSE](https://github.com/junegunn/fzf/blob/master/LICENSE) · [Project](https://github.com/junegunn/fzf) |
| Windows Terminal | Verified | Windows Terminal is MIT-licensed and is a Windows-specific terminal host. [LICENSE](https://github.com/microsoft/terminal/blob/main/LICENSE) · [Docs](https://learn.microsoft.com/en-us/windows/terminal/) |
| OWASP ZAP | Verified | ZAP is Apache-2.0 licensed; its legal notice lists separate licences for bundled third-party components. [Legal notice](https://github.com/zaproxy/zaproxy/blob/main/LEGALNOTICE.md) · [Docs](https://www.zaproxy.org/docs/) |
| Trivy | Verified | Trivy is Apache-2.0 licensed and scans vulnerabilities, misconfigurations, secrets, and SBOMs across containers, repositories, and cloud environments. [Repository](https://github.com/aquasecurity/trivy) · [Docs](https://trivy.dev/latest/) |
| Jenkins | Verified | Jenkins is MIT-licensed and is an automation server that can be self-hosted. [LICENSE](https://github.com/jenkinsci/jenkins/blob/master/LICENSE.txt) · [Documentation](https://www.jenkins.io/doc/) |
| Woodpecker CI | Verified | The server/agent software is Apache-2.0; project documentation is separately licensed CC BY-SA 4.0. [Software licence](https://github.com/woodpecker-ci/woodpecker/blob/main/LICENSE) · [Docs licence](https://github.com/woodpecker-ci/woodpecker/blob/main/docs/LICENSE) |
| DBeaver Community | Verified | DBeaver Community is Apache-2.0 licensed and described by its maintainers as a free multi-platform database tool. [Repository](https://github.com/dbeaver/dbeaver) · [Documentation](https://dbeaver.com/docs/dbeaver/) |
| pgAdmin | Verified | pgAdmin 4 uses the PostgreSQL licence and is an open-source administration client for PostgreSQL. [LICENSE](https://github.com/pgadmin-org/pgadmin4/blob/master/LICENSE/) · [Docs](https://www.pgadmin.org/docs/pgadmin4/latest/) |
| Beekeeper Studio | Verified | The public Community Edition is GPL-3.0; Ultimate Edition contains extra features under a separate commercial EULA. [Repository and edition terms](https://github.com/beekeeper-studio/beekeeper-studio) · [Docs](https://docs.beekeeperstudio.io/) |
| Bruno | Verified | The Open Source edition is free and MIT-licensed; Pro and Ultimate are paid plans with additional collaboration, automation, and enterprise features. [LICENSE](https://github.com/usebruno/bruno/blob/main/license.md) · [Pricing](https://www.usebruno.com/pricing) |
| Semgrep | Verified | The Community Edition is LGPL-2.1-or-later and runs locally on macOS, Windows, and Linux. Hosted Free, Teams, and Enterprise plans add managed scanning and proprietary capabilities. [Community Edition](https://semgrep.dev/products/community-edition/) · [Licence](https://github.com/semgrep/semgrep/blob/develop/LICENSE) · [Pricing](https://semgrep.dev/pricing/) |
| Kubernetes | Verified | Kubernetes is Apache-2.0 licensed. The control plane requires Linux; Windows is supported for worker nodes. [LICENSE](https://github.com/kubernetes/kubernetes/blob/master/LICENSE) · [Installation guide](https://kubernetes.io/docs/setup/production-environment/tools/kubeadm/install-kubeadm/) |
| Node.js | Verified | The Node.js core is MIT-licensed; its distribution also includes third-party dependencies with separate licence notices. [LICENSE](https://github.com/nodejs/node/blob/main/LICENSE) · [Downloads](https://nodejs.org/en/download) |
| esbuild | Verified | esbuild is MIT-licensed and publishes platform-specific native binaries, so dependencies should be installed on the target OS. [Repository](https://github.com/evanw/esbuild) · [Getting started](https://esbuild.github.io/getting-started/) |
| ESLint | Verified | ESLint is MIT-licensed and requires a supported Node.js runtime. [LICENSE](https://github.com/eslint/eslint/blob/main/LICENSE) · [Getting started](https://eslint.org/docs/latest/use/getting-started) |
| Prettier | Verified | Prettier is MIT-licensed and distributed as a Node.js tool; the CLI requires Node.js. [LICENSE](https://github.com/prettier/prettier/blob/main/LICENSE) · [Install](https://prettier.io/docs/install/) |
| Bazel | Verified | Bazel is Apache-2.0 licensed and officially supports Ubuntu Linux, macOS, and Windows. [LICENSE](https://github.com/bazelbuild/bazel/blob/master/LICENSE) · [Install](https://bazel.build/install) |
| Nx | Verified | The Nx build system is MIT-licensed. Nx Cloud is a separate hosted service with a free Hobby tier and paid Team and Enterprise plans; the catalogue now records this as freemium. [LICENSE](https://github.com/nrwl/nx/blob/master/LICENSE) · [Nx Cloud pricing](https://nx.dev/pricing) |
| Vite | Verified | Vite is MIT-licensed and is a frontend build tool/dev server with a production build command. [LICENSE](https://github.com/vitejs/vite/blob/main/LICENSE) · [Guide](https://vite.dev/guide/) |
| Ruff | Verified | Ruff is MIT-licensed and provides Python linting and formatting. [LICENSE](https://github.com/astral-sh/ruff/blob/main/LICENSE) · [Docs](https://docs.astral.sh/ruff/) |
| Biome | Verified | Biome's toolchain is dual-licensed under MIT or Apache-2.0. Standalone binaries are available for Windows, macOS, Linux, and Android Termux; Node.js is not required for standalone use. [Licence](https://github.com/biomejs/biome/blob/main/LICENSE-MIT) · [Install and platforms](https://biomejs.dev/installation/install-biome/) |
| Turborepo | Verified | Turborepo is MIT-licensed. Its current project home is turborepo.dev; the catalogue link was updated from the older turbo.build path. [LICENSE](https://github.com/vercel/turborepo/blob/main/LICENSE) · [Docs](https://turborepo.dev/docs) |
| Rust | Verified | The Rust project is dual-licensed under MIT or Apache-2.0. [COPYRIGHT](https://github.com/rust-lang/rust/blob/main/COPYRIGHT) · [Project](https://www.rust-lang.org/) |
| Go | Verified | The Go source tree uses a BSD-style licence, confirmed by its official LICENSE file. [LICENSE](https://github.com/golang/go/blob/master/LICENSE) · [Go](https://go.dev/) |
| Python | Verified | CPython is distributed under the Python Software Foundation License, version 2. [LICENSE](https://github.com/python/cpython/blob/main/LICENSE) · [Python](https://www.python.org/) |
| Bun | Verified | Bun itself is MIT-licensed; bundled components such as JavaScriptCore/WebKit and other dependencies have their own licences. [Licence notes](https://github.com/oven-sh/bun/blob/main/LICENSE.md) · [Docs](https://bun.sh/docs) |
| Deno | Verified | The Deno runtime is MIT-licensed. [LICENSE](https://github.com/denoland/deno/blob/main/LICENSE.md) · [Documentation](https://docs.deno.com/) |
| uv | Verified | uv is dual-licensed under MIT or Apache-2.0; the catalogue now uses the SPDX expression `MIT OR Apache-2.0`. [Licence policy](https://github.com/astral-sh/uv/blob/main/docs/reference/policies/license.md) · [Docs](https://docs.astral.sh/uv/) |
| Poetry | Verified | The Poetry project repository carries an MIT licence. [LICENSE](https://github.com/python-poetry/poetry/blob/main/LICENSE) · [Docs](https://python-poetry.org/docs/) |
| pnpm | Verified | The pnpm package manager is MIT-licensed. The separate `pnpr` subproject in the monorepo has distinct PolyForm Shield terms. [Main licence](https://github.com/pnpm/pnpm/blob/main/LICENSE) · [pnpr terms](https://github.com/pnpm/pnpm/blob/main/pnpr/docs/license.md) |
| mise | Verified | The current CLI package metadata and repository licence both identify MIT. [LICENSE](https://github.com/jdx/mise/blob/main/LICENSE) · [Package metadata](https://github.com/jdx/mise/blob/main/Cargo.toml) |

## Expansion batch — 2026-12-09

Added 21 non-duplicate tools. Five entries have sufficient source evidence for full verification; the other 16 are provisional, not claims of comprehensive verification. Platform lists describe intended common host/client environments, not an exhaustive compatibility matrix.

| Entry | Status | Finding and source |
| --- | --- | --- |
| jq | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/jqlang/jq) |
| bat | Verified | Official repository documents identity, licence and supported desktop installation. [Source](https://github.com/sharkdp/bat) |
| fd | Verified | Official repository documents identity, licence and supported desktop installation. [Source](https://github.com/sharkdp/fd) |
| zoxide | Verified | Official repository documents identity, licence and supported desktop installation. [Source](https://github.com/ajeetdsouza/zoxide) |
| delta | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/dandavison/delta) |
| just | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/casey/just) |
| Task | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/go-task/task) |
| ty | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/astral-sh/ty) |
| Hurl | Verified | Official repository documents identity, licence and supported desktop installation. [Source](https://github.com/Orange-OpenSource/hurl) |
| HTTPie CLI | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/httpie/cli) |
| goose | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/pressly/goose) |
| DuckDB | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/duckdb/duckdb) |
| DB Browser for SQLite | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/sqlitebrowser/sqlitebrowser) |
| lazydocker | Verified | Official repository documents identity, licence and supported desktop installation. [Source](https://github.com/jesseduffield/lazydocker) |
| GoReleaser | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/goreleaser/goreleaser) |
| Syft | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/anchore/syft) |
| Grype | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/anchore/grype) |
| Uptime Kuma | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/louislam/uptime-kuma) |
| Renovate | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/renovatebot/renovate) |
| OpenTofu | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/opentofu/opentofu) |
| mitmproxy | Needs review | Official project/source reviewed for initial inclusion; finish platform, distribution and pricing checks before marking fully verified. [Source](https://github.com/mitmproxy/mitmproxy) |

## Expansion batch 2 — 2026-12-09

All 20 upstream repositories were checked using the GitHub API: none were archived and each returned licence metadata. Selected upstream README files were inspected as well. GitHub's licence field is an initial signal, not proof of all licence conditions; platform, packaging and pricing claims remain provisional unless independently documented. Mailpit's README confirms desktop binary support and the repository reports MIT.

| Entry | Status | Source |
| --- | --- | --- |
| watchexec | Needs review | [Repository](https://github.com/watchexec/watchexec) · [Metadata](https://api.github.com/repos/watchexec/watchexec) |
| hyperfine | Needs review | [Repository](https://github.com/sharkdp/hyperfine) · [Metadata](https://api.github.com/repos/sharkdp/hyperfine) |
| Difftastic | Needs review | [Repository](https://github.com/Wilfred/difftastic) · [Metadata](https://api.github.com/repos/Wilfred/difftastic) |
| Jujutsu | Needs review | [Repository](https://github.com/jj-vcs/jj) · [Metadata](https://api.github.com/repos/jj-vcs/jj) |
| git-cliff | Needs review | [Repository](https://github.com/orhun/git-cliff) · [Metadata](https://api.github.com/repos/orhun/git-cliff) |
| Schemathesis | Needs review | [Repository](https://github.com/schemathesis/schemathesis) · [Metadata](https://api.github.com/repos/schemathesis/schemathesis) |
| Mockoon | Needs review | [Repository](https://github.com/mockoon/mockoon) · [Metadata](https://api.github.com/repos/mockoon/mockoon) |
| Mailpit | Verified | [Repository](https://github.com/axllent/mailpit) · [Metadata](https://api.github.com/repos/axllent/mailpit) |
| Toxiproxy | Needs review | [Repository](https://github.com/Shopify/toxiproxy) · [Metadata](https://api.github.com/repos/Shopify/toxiproxy) |
| SQLFluff | Needs review | [Repository](https://github.com/sqlfluff/sqlfluff) · [Metadata](https://api.github.com/repos/sqlfluff/sqlfluff) |
| sqlc | Needs review | [Repository](https://github.com/sqlc-dev/sqlc) · [Metadata](https://api.github.com/repos/sqlc-dev/sqlc) |
| actionlint | Needs review | [Repository](https://github.com/rhysd/actionlint) · [Metadata](https://api.github.com/repos/rhysd/actionlint) |
| act | Needs review | [Repository](https://github.com/nektos/act) · [Metadata](https://api.github.com/repos/nektos/act) |
| pre-commit | Needs review | [Repository](https://github.com/pre-commit/pre-commit) · [Metadata](https://api.github.com/repos/pre-commit/pre-commit) |
| ShellCheck | Needs review | [Repository](https://github.com/koalaman/shellcheck) · [Metadata](https://api.github.com/repos/koalaman/shellcheck) |
| Hadolint | Needs review | [Repository](https://github.com/hadolint/hadolint) · [Metadata](https://api.github.com/repos/hadolint/hadolint) |
| Lapce | Needs review | [Repository](https://github.com/lapce/lapce) · [Metadata](https://api.github.com/repos/lapce/lapce) |
| bottom | Needs review | [Repository](https://github.com/ClementTsang/bottom) · [Metadata](https://api.github.com/repos/ClementTsang/bottom) |
| Gum | Needs review | [Repository](https://github.com/charmbracelet/gum) · [Metadata](https://api.github.com/repos/charmbracelet/gum) |
| Taplo | Needs review | [Repository](https://github.com/tamasfe/taplo) · [Metadata](https://api.github.com/repos/tamasfe/taplo) |

## Expansion batch 3 — 2026-12-09

Added 17 tools after checking upstream repository identity and archive status. GitHub licence metadata is not exhaustive: the upstream README establishes Bevy's dual licence and RabbitMQ's MPL-2.0 core licence. Flutter, Godot, raylib and k3d have primary README evidence for the main scope and platforms. The other entries retain provisional status until platform, edition, pricing and licence details have been fully reviewed. Mobile and game entries list target platforms where indicated; infrastructure and data entries list common host environments, not exhaustive compatibility.

| Entry | Status | Source |
| --- | --- | --- |
| Flutter | Verified | [Repository](https://github.com/flutter/flutter) · [Metadata](https://api.github.com/repos/flutter/flutter) · [README](https://github.com/flutter/flutter/blob/master/README.md) |
| Expo | Needs review | [Repository](https://github.com/expo/expo) · [Metadata](https://api.github.com/repos/expo/expo) |
| React Native Community CLI | Needs review | [Repository](https://github.com/react-native-community/cli) · [Metadata](https://api.github.com/repos/react-native-community/cli) |
| fastlane | Needs review | [Repository](https://github.com/fastlane/fastlane) · [Metadata](https://api.github.com/repos/fastlane/fastlane) |
| Maestro | Needs review | [Repository](https://github.com/mobile-dev-inc/Maestro) · [Metadata](https://api.github.com/repos/mobile-dev-inc/Maestro) |
| Godot Engine | Verified | [Repository](https://github.com/godotengine/godot) · [Metadata](https://api.github.com/repos/godotengine/godot) · [README](https://github.com/godotengine/godot/blob/master/README.md) |
| Bevy | Needs review | [Repository](https://github.com/bevyengine/bevy) · [Metadata](https://api.github.com/repos/bevyengine/bevy) · [README](https://github.com/bevyengine/bevy/blob/main/README.md) |
| libGDX | Needs review | [Repository](https://github.com/libgdx/libgdx) · [Metadata](https://api.github.com/repos/libgdx/libgdx) |
| raylib | Verified | [Repository](https://github.com/raysan5/raylib) · [Metadata](https://api.github.com/repos/raysan5/raylib) · [README](https://github.com/raysan5/raylib/blob/master/README.md) |
| Apache Kafka | Needs review | [Repository](https://github.com/apache/kafka) · [Metadata](https://api.github.com/repos/apache/kafka) · [README](https://github.com/apache/kafka/blob/trunk/README.md) |
| NATS | Needs review | [Repository](https://github.com/nats-io/nats-server) · [Metadata](https://api.github.com/repos/nats-io/nats-server) · [README](https://github.com/nats-io/nats-server/blob/main/README.md) |
| RabbitMQ | Needs review | [Repository](https://github.com/rabbitmq/rabbitmq-server) · [Metadata](https://api.github.com/repos/rabbitmq/rabbitmq-server) · [README](https://github.com/rabbitmq/rabbitmq-server/blob/main/README.md) |
| Apache Airflow | Needs review | [Repository](https://github.com/apache/airflow) · [Metadata](https://api.github.com/repos/apache/airflow) |
| Dagster | Needs review | [Repository](https://github.com/dagster-io/dagster) · [Metadata](https://api.github.com/repos/dagster-io/dagster) |
| Ansible | Needs review | [Repository](https://github.com/ansible/ansible) · [Metadata](https://api.github.com/repos/ansible/ansible) |
| Pulumi | Needs review | [Repository](https://github.com/pulumi/pulumi) · [Metadata](https://api.github.com/repos/pulumi/pulumi) |
| k3d | Verified | [Repository](https://github.com/k3d-io/k3d) · [Metadata](https://api.github.com/repos/k3d-io/k3d) · [README](https://github.com/k3d-io/k3d/blob/main/README.md) |

## Expansion batch 4 — 2026-12-10

Added 48 non-duplicate projects to reach 200 entries. All 48 official upstream repositories returned metadata and were not archived. Some selected README files were also inspected. PowerToys and restic have sufficient source evidence for the stated main scope and platform support; other additions remain needs-review. Reported SPDX identifiers are initial evidence rather than a complete licence analysis. Archived candidates Rye, PocketBase and MinIO were not included. Hosted pricing and detailed platform support are not fully verified. Platform entries are common targets or host environments rather than exhaustive compatibility lists.

| Entry | Status | Source |
| --- | --- | --- |
| Unleash | Needs review | [Repository](https://github.com/Unleash/unleash) · [Metadata](https://api.github.com/repos/Unleash/unleash) |
| Flagsmith | Needs review | [Repository](https://github.com/Flagsmith/flagsmith) · [Metadata](https://api.github.com/repos/Flagsmith/flagsmith) |
| flagd | Needs review | [Repository](https://github.com/open-feature/flagd) · [Metadata](https://api.github.com/repos/open-feature/flagd) |
| GO Feature Flag | Needs review | [Repository](https://github.com/thomaspoignant/go-feature-flag) · [Metadata](https://api.github.com/repos/thomaspoignant/go-feature-flag) |
| Umami | Needs review | [Repository](https://github.com/umami-software/umami) · [Metadata](https://api.github.com/repos/umami-software/umami) |
| Plausible Analytics | Needs review | [Repository](https://github.com/plausible/analytics) · [Metadata](https://api.github.com/repos/plausible/analytics) |
| axe-core | Needs review | [Repository](https://github.com/dequelabs/axe-core) · [Metadata](https://api.github.com/repos/dequelabs/axe-core) |
| Pa11y | Needs review | [Repository](https://github.com/pa11y/pa11y) · [Metadata](https://api.github.com/repos/pa11y/pa11y) |
| FastAPI | Needs review | [Repository](https://github.com/fastapi/fastapi) · [Metadata](https://api.github.com/repos/fastapi/fastapi) |
| axum | Needs review | [Repository](https://github.com/tokio-rs/axum) · [Metadata](https://api.github.com/repos/tokio-rs/axum) |
| Hono | Needs review | [Repository](https://github.com/honojs/hono) · [Metadata](https://api.github.com/repos/honojs/hono) |
| NestJS | Needs review | [Repository](https://github.com/nestjs/nest) · [Metadata](https://api.github.com/repos/nestjs/nest) |
| Django | Needs review | [Repository](https://github.com/django/django) · [Metadata](https://api.github.com/repos/django/django) |
| Express | Needs review | [Repository](https://github.com/expressjs/express) · [Metadata](https://api.github.com/repos/expressjs/express) |
| Gin | Needs review | [Repository](https://github.com/gin-gonic/gin) · [Metadata](https://api.github.com/repos/gin-gonic/gin) |
| Actix Web | Needs review | [Repository](https://github.com/actix/actix-web) · [Metadata](https://api.github.com/repos/actix/actix-web) |
| SvelteKit | Needs review | [Repository](https://github.com/sveltejs/kit) · [Metadata](https://api.github.com/repos/sveltejs/kit) |
| Ollama | Needs review | [Repository](https://github.com/ollama/ollama) · [Metadata](https://api.github.com/repos/ollama/ollama) |
| llama.cpp | Needs review | [Repository](https://github.com/ggml-org/llama.cpp) · [Metadata](https://api.github.com/repos/ggml-org/llama.cpp) · [README](https://github.com/ggml-org/llama.cpp/blob/master/README.md) |
| vLLM | Needs review | [Repository](https://github.com/vllm-project/vllm) · [Metadata](https://api.github.com/repos/vllm-project/vllm) |
| LocalAI | Needs review | [Repository](https://github.com/mudler/LocalAI) · [Metadata](https://api.github.com/repos/mudler/LocalAI) |
| Pydantic AI | Needs review | [Repository](https://github.com/pydantic/pydantic-ai) · [Metadata](https://api.github.com/repos/pydantic/pydantic-ai) |
| promptfoo | Needs review | [Repository](https://github.com/promptfoo/promptfoo) · [Metadata](https://api.github.com/repos/promptfoo/promptfoo) |
| Microsoft PowerToys | Verified | [Repository](https://github.com/microsoft/PowerToys) · [Metadata](https://api.github.com/repos/microsoft/PowerToys) · [README](https://github.com/microsoft/PowerToys/blob/main/README.md) |
| WinGet | Needs review | [Repository](https://github.com/microsoft/winget-cli) · [Metadata](https://api.github.com/repos/microsoft/winget-cli) |
| DevToys | Needs review | [Repository](https://github.com/DevToys-app/DevToys) · [Metadata](https://api.github.com/repos/DevToys-app/DevToys) |
| AutoHotkey | Needs review | [Repository](https://github.com/AutoHotkey/AutoHotkey) · [Metadata](https://api.github.com/repos/AutoHotkey/AutoHotkey) |
| navi | Needs review | [Repository](https://github.com/denisidoro/navi) · [Metadata](https://api.github.com/repos/denisidoro/navi) · [README](https://github.com/denisidoro/navi/blob/master/README.md) |
| procs | Needs review | [Repository](https://github.com/dalance/procs) · [Metadata](https://api.github.com/repos/dalance/procs) · [README](https://github.com/dalance/procs/blob/master/README.md) |
| Supabase | Needs review | [Repository](https://github.com/supabase/supabase) · [Metadata](https://api.github.com/repos/supabase/supabase) |
| Appwrite | Needs review | [Repository](https://github.com/appwrite/appwrite) · [Metadata](https://api.github.com/repos/appwrite/appwrite) |
| Valkey | Needs review | [Repository](https://github.com/valkey-io/valkey) · [Metadata](https://api.github.com/repos/valkey-io/valkey) |
| libSQL | Needs review | [Repository](https://github.com/tursodatabase/libsql) · [Metadata](https://api.github.com/repos/tursodatabase/libsql) |
| Qdrant | Needs review | [Repository](https://github.com/qdrant/qdrant) · [Metadata](https://api.github.com/repos/qdrant/qdrant) |
| Typesense | Needs review | [Repository](https://github.com/typesense/typesense) · [Metadata](https://api.github.com/repos/typesense/typesense) |
| SeaweedFS | Needs review | [Repository](https://github.com/seaweedfs/seaweedfs) · [Metadata](https://api.github.com/repos/seaweedfs/seaweedfs) |
| rclone | Needs review | [Repository](https://github.com/rclone/rclone) · [Metadata](https://api.github.com/repos/rclone/rclone) · [README](https://github.com/rclone/rclone/blob/master/README.md) |
| restic | Verified | [Repository](https://github.com/restic/restic) · [Metadata](https://api.github.com/repos/restic/restic) · [README](https://github.com/restic/restic/blob/master/README.md) |
| Caddy | Needs review | [Repository](https://github.com/caddyserver/caddy) · [Metadata](https://api.github.com/repos/caddyserver/caddy) |
| Traefik Proxy | Needs review | [Repository](https://github.com/traefik/traefik) · [Metadata](https://api.github.com/repos/traefik/traefik) |
| Alertmanager | Needs review | [Repository](https://github.com/prometheus/alertmanager) · [Metadata](https://api.github.com/repos/prometheus/alertmanager) |
| Grafana Loki | Needs review | [Repository](https://github.com/grafana/loki) · [Metadata](https://api.github.com/repos/grafana/loki) |
| Grafana Tempo | Needs review | [Repository](https://github.com/grafana/tempo) · [Metadata](https://api.github.com/repos/grafana/tempo) |
| OpenTelemetry Collector | Needs review | [Repository](https://github.com/open-telemetry/opentelemetry-collector) · [Metadata](https://api.github.com/repos/open-telemetry/opentelemetry-collector) |
| Bubble Tea | Needs review | [Repository](https://github.com/charmbracelet/bubbletea) · [Metadata](https://api.github.com/repos/charmbracelet/bubbletea) · [README](https://github.com/charmbracelet/bubbletea/blob/main/README.md) |
| Textual | Needs review | [Repository](https://github.com/Textualize/textual) · [Metadata](https://api.github.com/repos/Textualize/textual) |
| Click | Needs review | [Repository](https://github.com/pallets/click) · [Metadata](https://api.github.com/repos/pallets/click) · [README](https://github.com/pallets/click/blob/main/README.md) |
| Flask | Needs review | [Repository](https://github.com/pallets/flask) · [Metadata](https://api.github.com/repos/pallets/flask) |

## Expansion batch 5 and focused audit — 2026-12-10

Added nine Rust and WebAssembly developer tools. All upstream repositories were found and not archived. All nine upstream READMEs were inspected; Wasmtime's licence file confirms the LLVM exception. Three new entries meet the initial verification scope; six remain provisional. Reviewed eight existing web frameworks against upstream READMEs and available licence texts. For the framework entries, platform metadata records common development hosts, not all deployment targets. Corrected ripgrep's dual licence based on its README. Earlier batch tables are historical snapshots, not the current state.

| New entry | Status | Source |
| --- | --- | --- |
| rust-analyzer | Needs review | [Repository](https://github.com/rust-lang/rust-analyzer) · [README](https://github.com/rust-lang/rust-analyzer/blob/master/README.md) |
| Cargo | Verified | [Repository](https://github.com/rust-lang/cargo) · [README](https://github.com/rust-lang/cargo/blob/master/README.md) |
| Clippy | Needs review | [Repository](https://github.com/rust-lang/rust-clippy) · [README](https://github.com/rust-lang/rust-clippy/blob/main/README.md) |
| Tauri | Verified | [Repository](https://github.com/tauri-apps/tauri) · [README](https://github.com/tauri-apps/tauri/blob/dev/README.md) |
| Wasmtime | Verified | [Repository](https://github.com/bytecodealliance/wasmtime) · [README](https://github.com/bytecodealliance/wasmtime/blob/main/README.md) |
| wasm-tools | Needs review | [Repository](https://github.com/bytecodealliance/wasm-tools) · [README](https://github.com/bytecodealliance/wasm-tools/blob/main/README.md) |
| mdBook | Needs review | [Repository](https://github.com/rust-lang/mdBook) · [README](https://github.com/rust-lang/mdBook/blob/main/README.md) |
| cargo-binstall | Needs review | [Repository](https://github.com/cargo-bins/cargo-binstall) · [README](https://github.com/cargo-bins/cargo-binstall/blob/main/README.md) |
| cargo-llvm-cov | Needs review | [Repository](https://github.com/taiki-e/cargo-llvm-cov) · [README](https://github.com/taiki-e/cargo-llvm-cov/blob/main/README.md) |

| Reviewed entry | Result | Source |
| --- | --- | --- |
| Actix Web | Verified core framework, MIT OR Apache-2.0 | [Source 1](https://github.com/actix/actix-web/blob/main/README.md) |
| axum | Verified core framework, MIT | [Source 1](https://github.com/tokio-rs/axum/blob/main/README.md) |
| FastAPI | Verified core framework, MIT | [Source 1](https://github.com/fastapi/fastapi/blob/master/README.md) · [Source 2](https://github.com/fastapi/fastapi/blob/master/LICENSE) |
| Flask | Verified core framework, BSD-3-Clause | [Source 1](https://github.com/pallets/flask/blob/main/README.md) · [Source 2](https://github.com/pallets/flask/blob/main/LICENSE.txt) |
| Gin | Verified core framework, MIT | [Source 1](https://github.com/gin-gonic/gin/blob/master/README.md) · [Source 2](https://github.com/gin-gonic/gin/blob/master/LICENSE) |
| Hono | Verified core framework, MIT | [Source 1](https://github.com/honojs/hono/blob/main/README.md) |
| Express | Verified core framework, MIT | [Source 1](https://github.com/expressjs/express/blob/master/Readme.md) |
| SvelteKit | Verified core framework, MIT | [Source 1](https://github.com/sveltejs/kit/blob/main/README.md) |
| ripgrep | Corrected MIT OR Unlicense | [README](https://github.com/BurntSushi/ripgrep/blob/master/README.md) |

## Full flagged-entry follow-up — 2026-12-10

Reviewed all 97 previously flagged entries; 78 resolved in the first pass and the other 19 after targeted source checks. All 209 catalogue entries now have verified metadata within the audit scope. See the [individual audit report](audits/2026-12-10.md) for all results and sources. The earlier tables are historical snapshots; the current status is shown at the top and in the JSON catalogue. A verified maintenance warning is not a claim of active maintenance.

## Verified expansion batch 6 — 2026-12-10

Added 13 tools without creating verification debt. See [source evidence for each addition](audits/2026-12-10-expansion-6.md). The prior 97-entry follow-up report is a historical snapshot; the current catalogue has 222 verified entries.

## Audit rules

- Prefer official project documentation, source repositories, and licence files.
- Distinguish a product's source-code licence from the terms of its branded distribution, hosted service, or content.
- Record provider/API costs separately from the price of an open-source client.
- Use `null` for a repository when a multi-project ecosystem has no single canonical source repository.
- Do not infer maintenance health from stars or commit frequency alone.
- Do not mark a link or licence as verified merely because it appears in a search snippet; inspect the cited official source.

## Remaining work

- No outstanding flagged metadata questions remain as of 2026-12-10. See the [completed follow-up audit](audits/2026-12-10.md).
- The maintenance/product-identity decisions are recorded in the audit report and tracked in [Issue #6](https://github.com/Onmaynec/awesome-dev-workbench/issues/6).
- The expansion acceptance criteria are tracked in [Issue #2](https://github.com/Onmaynec/awesome-dev-workbench/issues/2). Catalogue size is now 222 after verified expansion batch 6.
- Re-review changed upstream terms, release targets and maintenance signals in future passes. Verified is a source-backed metadata status, not a security or execution guarantee.
