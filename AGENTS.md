# AGENTS.md — flext-target-oracle-oic

Law: `~/.agents/rules/law.md`. Workspace contract: the branch-matched
[FLEXT root](https://github.com/flext-sh/flext/blob/0.12.0-dev/AGENTS.md)
(`../AGENTS.md` inside the workspace). This file holds only this package's facts.

**Package:** `flext_target_oracle_oic` · deps: `flext-api`, `flext-cli`, `flext-core`,
`flext-db-oracle`, `flext-meltano`, `flext-observability`, `flext-oracle-oic`

## Overview

Singer **target** (loader) for Oracle Integration Cloud. Thin driver over
`flext-meltano` (ADR-006), delegating OIC operations to `flext-oracle-oic`. Widest
dependency fan-in of the connectors.

## Structure

```text
src/flext_target_oracle_oic/
├── api.py            # FlextTargetOracleOicService(FlextMeltanoTargetServiceBase)
├── target.py         # FlextTargetOracleOic(FlextMeltanoTargetAbstractions)
│                     # — declares the sink class
├── cli.py            # FlextTargetOracleOicCli + main entry point
├── constants.py typings.py protocols.py models.py utilities.py   # AUTO-GENERATED facets
├── _config.py _settings.py   # private config/settings
├── config/           # execution parametrization (YAML)
└── _utilities/
```

## Code Map

| Symbol                        | Kind  | Location    | Role                                                      |
| ----------------------------- | ----- | ----------- | --------------------------------------------------------- |
| `FlextTargetOracleOicService` | class | `api.py`    | `FlextMeltanoTargetServiceBase`                           |
| `FlextTargetOracleOic`        | class | `target.py` | `FlextMeltanoTargetAbstractions`; declares the sink class |

## Conventions (specific to this package)

- **This target has no store yet.** One sink class serves every stream and refuses each
  record, so the command exits 1 and returns no position (ADR-006). It succeeds only on
  a stream without records. Add the store in `_utilities/sink.py` when a consumer exists.
- Config/settings canonical pattern: ADR-005 (SSOT) and ADR-024 (DI config contract).
- Codemod governance (ast-grep + make mod): ADR-014.

## Commands

```bash
make setup
make check
make tests
```
