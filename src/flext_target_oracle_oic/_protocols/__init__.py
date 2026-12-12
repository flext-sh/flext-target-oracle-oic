# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Target Oracle Oic. Protocols package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_target_oracle_oic._protocols.config import (
        FlextTargetOracleOicProtocolsConfig,
    )


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTargetOracleOicProtocolsConfig": ".config",
}
__all__ = ("FlextTargetOracleOicProtocolsConfig",)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
