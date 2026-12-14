"""Internal runtime adapters for the target-oracle-oic service facade.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

import flext_meltano

from flext_target_oracle_oic import c

if TYPE_CHECKING:
    pass


class FlextTargetOracleOicSinger:
    """Native target classes loaded by the sink factory."""

    class Target(flext_meltano.FlextMeltanoSingerSdk.SingerTargetBase):
        """Minimal Singer target used by the service facade."""

        name = c.TargetOracleOic.TARGET_NAME


__all__: list[str] = ["FlextTargetOracleOicSinger"]
