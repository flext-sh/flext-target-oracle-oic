# AUTO-GENERATED FILE — Regenerate with: make check
"""Flext Target Oracle Oic. Utilities package.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_core.lazy import install_lazy_exports

if TYPE_CHECKING:
    from flext_target_oracle_oic._utilities.service_runtime import (
        FlextTargetOracleOicUtilitiesServiceRuntime,
    )
    from flext_target_oracle_oic._utilities.sink import (
        FlextTargetOracleOicUtilitiesSink,
    )


_LAZY_IMPORTS: dict[str, str | tuple[str, str]] = {
    "FlextTargetOracleOicUtilitiesServiceRuntime": ".service_runtime",
    "FlextTargetOracleOicUtilitiesSink": ".sink",
}
__all__ = (
    "FlextTargetOracleOicUtilitiesServiceRuntime",
    "FlextTargetOracleOicUtilitiesSink",
)

install_lazy_exports(__name__, globals(), _LAZY_IMPORTS)
