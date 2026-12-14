"""Singer target definition for Oracle OIC.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING, ClassVar

from flext_meltano import FlextMeltanoTargetAbstractions

import flext_target_oracle_oic
from flext_target_oracle_oic import c
from flext_target_oracle_oic._utilities import FlextTargetOracleOicUtilitiesSink

if TYPE_CHECKING:
    from flext_target_oracle_oic import p


class FlextTargetOracleOic(FlextMeltanoTargetAbstractions):
    """Singer target entry point for Oracle OIC."""

    name: ClassVar[str] = c.TargetOracleOic.TARGET_NAME
    default_sink_class: ClassVar[type[FlextTargetOracleOicUtilitiesSink]] = (
        FlextTargetOracleOicUtilitiesSink
    )

    @staticmethod
    def setup() -> p.Result[bool]:
        """Set up target resources.

        Returns:
            Successful result confirming the target is ready.

        """
        return flext_target_oracle_oic.r[bool].ok(value=True)

    @staticmethod
    def teardown() -> p.Result[bool]:
        """Teardown target resources.

        Returns:
            Successful result confirming the target is released.

        """
        return flext_target_oracle_oic.r[bool].ok(value=True)


__all__: list[str] = ["FlextTargetOracleOic"]
