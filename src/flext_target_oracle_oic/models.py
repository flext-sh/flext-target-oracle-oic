# AUTO-GENERATED FILE — Regenerate with: make check
"""Domain models for target Oracle OIC.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from flext_meltano import FlextMeltanoModels
from flext_oracle_oic import FlextOracleOicModels

from flext_target_oracle_oic._models import FlextTargetOracleOicModelsConfig


class FlextTargetOracleOicModels(
    FlextMeltanoModels,
    FlextOracleOicModels,
):
    """Models composed from Meltano and Oracle OIC via MRO."""

    class TargetOracleOic(FlextTargetOracleOicModelsConfig):
        """Domain namespace of the package parts."""


m = FlextTargetOracleOicModels
__all__: list[str] = ["FlextTargetOracleOicModels", "m"]
