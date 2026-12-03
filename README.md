<p align="center">
  <a href="https://www.anypayx.com"><img src="docs/assets/banner.svg" alt="Anypay for Python: Python client for the Anypay API and CloudEvents." width="100%" /></a>
</p>

<p align="center">
  <a href="https://www.anypayx.com"><img src="https://img.shields.io/badge/Anypay-Bitcoin%20%26%20Stablecoin%20Payments-0077C0?style=for-the-badge&labelColor=161616" alt="Anypay" /></a>
  <img src="https://img.shields.io/badge/Python-SDK-F5C867?style=for-the-badge&logo=python&logoColor=white&labelColor=161616" alt="Python SDK" />
  <img src="https://img.shields.io/badge/status-pre--release%20skeleton-F5C867?style=for-the-badge&labelColor=161616" alt="Status: pre-release skeleton" />
  <a href="https://github.com/anypay/anypay-python/actions/workflows/ci.yml"><img src="https://img.shields.io/github/actions/workflow/status/anypay/anypay-python/ci.yml?branch=main&style=for-the-badge&label=CI&labelColor=161616" alt="CI" /></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-069354?style=for-the-badge&labelColor=161616" alt="MIT License" /></a>
</p>

<p align="center">
  <a href="https://www.anypayx.com">Website</a> ·
  <a href="https://www.anypayx.com/docs">Docs</a> ·
  <a href="https://github.com/anypay/anypay-spec">Spec</a> ·
  <a href="docs/STATUS.md">Status</a> ·
  <a href="AGENTS.md">Agents</a> ·
  <a href="https://github.com/anypay">GitHub</a>
</p>

<p align="center">
  <b>Take Bitcoin and stablecoin payments from Python code.</b><br>
  The official Python client for the Anypay API and its <code>com.anypayx</code> CloudEvents.<br>
  Same contract, same shapes as every other Anypay SDK: one spec, every language.
</p>

> [!NOTE]
> **Status, 2026-12-03: pre-release skeleton.** This repository has the project layout, build, CI and docs, plus a small
> placeholder client with passing tests. The real client (invoices, payment requests, accounts, webhooks, events) will be
> generated from [anypay-spec](https://github.com/anypay/anypay-spec) once the Go, TypeScript and PHP clients settle the
> API shape. Nothing is published to a package registry and there are no tags or releases yet.

<p align="center"><img src="docs/assets/h-01.svg" alt="// 01 Get it" width="100%" /></p>

**Prerequisites:** Python 3.10 or newer.

The new client is **not published yet**. The PyPI name will be `anypayx` (`anypay` on PyPI belongs to an
unrelated project). Version 0.0.1 of `anypayx` on PyPI is an older Anypay CLI and library, not this code.

Until the first release, install from git:

```sh
pip install "anypayx @ git+https://github.com/anypay/anypay-python@main"
```

<p align="center"><img src="docs/assets/h-02.svg" alt="// 02 Use it" width="100%" /></p>

What works today is deliberately small: configuration, a string form that redacts the access token, and the CloudEvents type check that every
Anypay SDK shares.

```python
import os

from anypayx import AnypayClient, is_event_type

client = AnypayClient(access_token=os.environ.get("ANYPAY_ACCESS_TOKEN"))

print(client.config.base_url)    # https://api.anypayx.com
print(client.config.user_agent)  # anypay-python/0.0.0
print(client.config)             # the token is redacted: access_token=<redacted>

is_event_type("com.anypayx.invoice.paid.v1")  # True
is_event_type("com.anypay.invoice.paid.v1")   # False: the namespace is com.anypayx
```

### The planned surface

The generated client will follow the same shape as [anypay-go](https://github.com/anypay/anypay-go), so code reads the
same in every language. None of this exists in this repository yet.

| Area | What it will do | Contract |
|---|---|---|
| Invoices | Create, get, list, cancel; payment URIs | OpenAPI `invoices` |
| Payment requests | `POST /r` templates | OpenAPI `payment-requests` |
| Account and tokens | Login, access tokens, addresses | OpenAPI `account` |
| Money | Exact decimals, never floats; requests send decimal strings | Spec money vectors |
| Credentials | Access token, app token, email and password, JWT, each used only where the spec names it | OpenAPI security schemes |
| Errors | Typed API errors with status, message and raw body | Spec HTTP vectors |
| Events | Parse and validate `com.anypayx.<resource>.<action>.v<N>` CloudEvents | `events/schemas/` |
| Webhooks | Helpers to re-read the invoice before trusting a webhook (webhooks are not signed) | Spec webhooks notes |

<p align="center"><img src="docs/assets/h-03.svg" alt="// 03 How it works" width="100%" /></p>

<p align="center">
  <img src="docs/assets/architecture.svg" alt="anypay-spec feeds a planned code generator, which produces anypay-python; the client talks to api.anypayx.com and parses com.anypayx CloudEvents" width="100%" />
</p>

```mermaid
flowchart LR
  spec["anypay-spec<br/>OpenAPI 3.1 · JSON Schema · vectors"] --> gen["codegen<br/>(planned)"]
  gen --> sdk["anypay-python"]
  sdk -- "HTTPS + auth" --> api[("api.anypayx.com")]
  hooks["webhooks / event streams"] -- "CloudEvents" --> sdk
  classDef spec fill:#161616,stroke:#0077C0,color:#fff
  classDef gen fill:#161616,stroke:#F5C867,color:#fff
  classDef sdk fill:#161616,stroke:#F5C867,color:#fff,stroke-width:3px
  classDef ext fill:#161616,stroke:#8D5CA7,color:#fff
  class spec spec
  class gen gen
  class sdk sdk
  class api,hooks ext
```

[anypay-spec](https://github.com/anypay/anypay-spec) is the single source of truth: the OpenAPI document for the REST
API, a JSON Schema for every CloudEvent type, and language-neutral test vectors. Each SDK copies a pinned snapshot of
those files, generates its types from them, and runs every vector in its own test suite, so a behaviour change shows up
as a failing test in every language at once.

Today the client in this repository is written by hand and covers only configuration and the event-type check. See
[docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the layout the generated client will slot into.

### The SDK family

| Repository | Language | Status (2026-12-03) |
|---|---|---|
| [anypay-spec](https://github.com/anypay/anypay-spec) | The contract | OpenAPI 3.1, CloudEvents JSON Schemas, test vectors |
| [anypay-go](https://github.com/anypay/anypay-go) | Go | In progress (spec-based client, PR #11) |
| [anypay-ts](https://github.com/anypay/anypay-ts) | TypeScript | In progress (spec-based client, PR #23) |
| anypay-php | PHP | Planned |
| **anypay-python** (you are here) | Python | Skeleton |
| [anypay-swift](https://github.com/anypay/anypay-swift) | Swift | Skeleton |
| [anypay-kotlin](https://github.com/anypay/anypay-kotlin) | Kotlin / JVM | Skeleton |
| [anypay-dotnet](https://github.com/anypay/anypay-dotnet) | C# / .NET | Skeleton |
| [anypay-cpp](https://github.com/anypay/anypay-cpp) | C++ | Skeleton |

<p align="center"><img src="docs/assets/h-04.svg" alt="// 04 Develop" width="100%" /></p>

| Task | Command | Expected |
|---|---|---|
| Install (dev) | `python -m pip install -e ".[dev]"` | `Successfully installed anypayx-0.0.0 ...` |
| Test | `pytest` | every test passes |
| Lint | `ruff check .` | `All checks passed!` |
| Format check | `ruff format --check .` | `... files already formatted` |
| Type check | `mypy` | `Success: no issues found` |
| Build (dry run, nothing is uploaded) | `python -m build` | `dist/anypayx-0.0.0.tar.gz` and the wheel |

Run every check before you push; CI runs the same ones. Ubuntu, Python 3.10 to 3.13: ruff lint and format check, mypy (strict), pytest, and a `python -m build` dry run.

| Path | What it is |
|---|---|
| `pyproject.toml` | Package metadata (hatchling), ruff, mypy and pytest settings |
| `src/anypayx/` | The client. `_events.py` holds the event-type check, `_client.py` the placeholder client, `py.typed` marks it typed |
| `tests/` | pytest suite |
| `Makefile` | `make check` runs what CI runs |

**Configuration.** The SDK reads no environment variables and stores nothing. The examples read
`ANYPAY_ACCESS_TOKEN` (a secret: keep it in your secret store, never in code or logs). Secrets never go in this repository;
see [SECURITY.md](SECURITY.md).

<p align="center"><img src="docs/assets/h-05.svg" alt="// 05 Events" width="100%" /></p>

Every Anypay event is a [CloudEvent 1.0](https://cloudevents.io) whose `type` is
`com.anypayx.<resource>.<action>.v<N>`, for example `com.anypayx.invoice.paid.v1`, with a JSON Schema in anypay-spec.
The type check in this SDK uses the same pattern as the spec's linter. Typed event payloads and the generated
`events/CATALOG.md` arrive with the generated client; until then see [events/README.md](events/README.md).

> [!TIP]
> **B-sides (ideas, not commitments):** `asyncio` support with `httpx`; Django and FastAPI webhook helpers; a `python -m anypayx` command for quick invoice checks.

> [!IMPORTANT]
> **Honest caveats.** This is a skeleton: there is no HTTP client yet, so it cannot create or read invoices. The API
> contract in anypay-spec is itself a draft (event schemas are `status: draft`). Package names and coordinates in this
> README are planned, not reserved. Anypay webhooks are not signed; when the client lands, re-read the invoice before
> acting on a webhook.

[STATUS](docs/STATUS.md) · [ARCHITECTURE](docs/ARCHITECTURE.md) · [RELEASING](docs/RELEASING.md) · [AGENTS](AGENTS.md) ·
[CONTRIBUTING](CONTRIBUTING.md) · [SECURITY](SECURITY.md) · [CHANGELOG](CHANGELOG.md) · [LICENSE](LICENSE)

License: MIT. Owner: [Anypay](https://github.com/anypay).

<p align="center">
  <a href="https://www.anypayx.com"><img src="docs/assets/footer.svg" alt="anypay-python · pre-release skeleton · MIT · anypayx.com" width="100%" /></a>
</p>
