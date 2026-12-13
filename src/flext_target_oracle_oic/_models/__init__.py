# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Target Oracle Oic. Models package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_target_oracle_oic._models.config import FlextTargetOracleOicModelsConfig


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTargetOracleOicModelsConfig": ".config",
}
__all__ = ("FlextTargetOracleOicModelsConfig",)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
