"""FlextTargetOracleOicConfig — frozen config singleton for flext-target-oracle-oic.

See ADR-005 §7.

Model-less: business rules live in ``config/*.yaml`` under the ``TargetOracleOic:``
key, exposed through the open ``config.TargetOracleOic`` namespace (``extra="allow"``)
with no per-domain model. Access is ``config.TargetOracleOic.<domain>[<key>...]``.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import Annotated

from flext_meltano import FlextMeltanoConfig, m


class FlextTargetOracleOicConfig(FlextMeltanoConfig):
    """TargetOracleOic config auto-loaded model-less from ``config/*.yaml``.

    MRO carries ``FlextSettings`` FIRST (ENFORCE-042); the class stays a frozen,
    YAML-validated config singleton.
    """

    TargetOracleOic: Annotated[
        m.Meltano.MeltanoNamespace,
        m.Field(
            description=(
                "Open namespace exposing ``config/*.yaml`` under ``TargetOracleOic``."
            ),
        ),
    ] = m.Meltano.MeltanoNamespace()


config: FlextTargetOracleOicConfig
"""The process-wide frozen config singleton; resolved on first read."""


def __getattr__(name: str) -> FlextTargetOracleOicConfig:
    """Resolve the config singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "config":
        return FlextTargetOracleOicConfig.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextTargetOracleOicConfig", "config"]
