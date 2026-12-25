"""Internal runtime adapters for the target-oracle-oic service facade.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from flext_meltano import FlextMeltanoSingerSdk

from flext_target_oracle_oic import c


class FlextTargetOracleOicSinger:
    """Native target classes loaded by the sink factory."""

    class Target(FlextMeltanoSingerSdk.SingerTargetBase):
        """Minimal Singer target used by the service facade."""

        name = c.TargetOracleOic.TARGET_NAME


__all__: list[str] = ["FlextTargetOracleOicSinger"]
