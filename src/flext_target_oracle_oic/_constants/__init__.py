# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Target Oracle Oic. Constants package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_target_oracle_oic._constants.base import (
        FlextTargetOracleOicConstantsBase,
    )


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTargetOracleOicConstantsBase": ".base",
}
__all__ = ("FlextTargetOracleOicConstantsBase",)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
