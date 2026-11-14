# Project Architecture & Production Logging Guide

This document defines the structural conventions, dependency rules, state management patterns, and logging standards for this codebase.

---

## 1. Repository Layout (`src/` Architecture)

This project follows the standard Python `src/` layout combined with a layered architecture to ensure strict separation of concerns, prevent circular imports, and guarantee reliable test isolation.

```text
project_root/
├── .venv/                    # Isolated virtual environment (gitignored)
├── .env                      # Local environment secrets (gitignored)
├── .env.example              # Committed template of required environment variables
├── .gitignore                # Ignores .venv, .env, __pycache__, logs/
├── pyproject.toml            # Single source of truth (dependencies, Ruff, pytest)
├── README.md                 # Setup instructions & project overview
├── Dockerfile                # Production container definition
├── src/
│   └── app_package/          # Main importable application package
│       ├── __init__.py
│       ├── main.py           # Entrypoint: startup wiring, lifecycle & dependency injection
│       ├── core/             # Cross-cutting infrastructure & global configuration
│       │   ├── __init__.py
│       │   ├── config.py     # Validated environment settings
│       │   ├── logging.py    # Global logging setup & formatters
│       │   └── exceptions.py # Custom domain exception hierarchy
│       ├── api/              # Delivery / Transport layer (HTTP routes, CLI, webhooks)
│       │   ├── __init__.py
│       │   └── routes.py
│       ├── services/         # Business logic layer (pure domain rules & orchestration)
│       │   ├── __init__.py
│       │   └── processor.py
│       ├── repositories/     # Data access layer (SQL, ORM queries, external gateways)
│       │   ├── __init__.py
│       │   └── records.py
│       └── models/           # Domain entities, DTOs, and validation schemas
│           ├── __init__.py
│           └── schemas.py
└── tests/                    # Automated test suite mirroring src/
    ├── __init__.py
    ├── conftest.py           # Shared pytest fixtures
    ├── unit/
    └── integration/
```

### Why `src/` Layout?
Placing the package inside `src/` prevents Python from implicitly adding the repository root to `sys.path` during test runs. This forces test runners (`pytest`) to execute against the installed package inside `.venv`, catching packaging or import errors before deployment.

---

## 2. Dependency Rules & Boundaries

To prevent tight coupling and circular `ImportError` crashes, dependencies flow strictly downward in a **Directed Acyclic Graph (DAG)**:

```text
api/ (Transport: HTTP, CLI, Webhooks)
  │
  ▼
services/ (Domain & Business Logic)
  │
  ▼
repositories/ (Persistence & External I/O)
```

* **`api/`**: Handles parsing incoming requests, validating payloads via `models/`, calling `services/`, and formatting responses. Contains **zero** business rules or raw database queries.
* **`services/`**: Contains core business logic. Accepts and returns clean domain objects (`models/`). **Never** imports transport-specific objects (e.g., HTTP request/response objects).
* **`repositories/`**: Handles database queries, file storage, and third-party API calls. **Never** imports from `api/` or `services/`.
* **`core/` & `models/`**: Shared foundational layers that may be imported by any upper layer.

---

## 3. Global State & Configuration Management

Uncontrolled mutable global variables break concurrency and make unit testing impossible. Manage state using two strict patterns:

1. **Immutable Configuration (`core/config.py`):**
   * Parse and validate environment variables once at startup using a typed settings object (e.g., `pydantic-settings` or frozen `@dataclass`).
   * Treat configuration as read-only throughout the application lifecycle.
2. **Explicit Lifespan & Dependency Injection (`main.py`):**
   * Initialize stateful resources (database connection pools, HTTP clients, caches) explicitly inside `main.py` at startup.
   * Pass instances into repositories and services via constructors rather than instantiating connections at module import time.

---

## 4. Production Logging Standards

Standard `print()` statements are prohibited in application code. All runtime diagnostics must use Python's standard `logging` module.

### Severity Levels

| Level | Value | Usage Criteria |
| :--- | :--- | :--- |
| **`DEBUG`** | `10` | Detailed diagnostic variables, raw payloads, and execution traces. Disabled in production. |
| **`INFO`** | `20` | Normal operational milestones (service startup, completed transactions, background job runs). |
| **`WARNING`** | `30` | Unexpected conditions handled gracefully (transient retries, fallback triggers, threshold alerts). |
| **`ERROR`** | `40` | Operation failures that prevented a specific task from completing while the service remains healthy. |
| **`CRITICAL`** | `50` | Fatal failures requiring immediate operator intervention (unrecoverable DB loss, corrupted state). |

### Setup & Usage Rules

1. **Configure Once at Entrypoint (`core/logging.py`):**
   Configure the root logger once during startup in `main.py` using `StreamHandler(sys.stdout)` (for container/systemd capture) and `RotatingFileHandler` (when writing to disk). Never call `logging.basicConfig()` inside library or service modules.
2. **Module-Scoped Loggers:**
   Instantiate a dedicated logger at the top of every module using `__name__`:
   ```python
   import logging

   logger = logging.getLogger(__name__)
   ```
3. **Use Lazy `%s` Formatting:**
   Pass arguments to logger methods rather than using f-strings so string interpolation is skipped when the log level is suppressed:
   ```python
   # Correct
   logger.debug("Processing payload for record_id=%s", record_id)

   # Avoid (evaluates unconditionally)
   logger.debug(f"Processing payload for record_id={record_id}")
   ```
4. **Preserve Stack Traces on Exceptions:**
   Always use `logger.exception()` inside `except` blocks instead of `logger.error()` to capture the full traceback:
   ```python
   try:
       repository.save(item)
   except DatabaseError:
       logger.exception("Failed to persist item_id=%s", item.id)
       raise
   ```
5. **Zero Sensitive Data:**
   Never log passwords, API keys, authentication tokens, or full connection strings.