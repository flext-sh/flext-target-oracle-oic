"""Settings for flext-target-oracle-oic — namespaced under ``settings.TargetOracleOic``.

Universal fields via MRO; project fields in the ``TargetOracleOic`` group with
simple scalar types (env-settable). OIC connection and OAuth credentials are
owned by ``settings.OracleOic`` (flext-oracle-oic) and never re-declared here.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Annotated

from flext_core import FlextSettingsConfig
from flext_meltano import FlextMeltanoSettings, m


class FlextTargetOracleOicSettings(FlextMeltanoSettings):
    """Oracle OIC target settings; fields under ``settings.TargetOracleOic.*``."""

    model_config = FlextSettingsConfig.SettingsConfigDict(
        env_prefix="FLEXT_TARGET_ORACLE_OIC_",
        env_nested_delimiter="__",
        extra="ignore",
    )

    class _TargetOracleOic(m.StrictModel):
        """Namespaced Oracle OIC target settings."""

        timeout: Annotated[
            int, m.Field(ge=1, description="HTTP timeout in seconds")
        ] = 30

    # Why: mro-4p0t — nested namespace uses default_factory only; no build_* wrapper.

    if TYPE_CHECKING:
        TargetOracleOic: _TargetOracleOic
    else:
        TargetOracleOic: _TargetOracleOic = m.Field(
            default_factory=_TargetOracleOic,
            description="Namespaced Oracle OIC target settings.",
        )


settings: FlextTargetOracleOicSettings
"""The process-wide validated settings singleton; resolved on first read."""


def __getattr__(name: str) -> FlextTargetOracleOicSettings:
    """Resolve the settings singleton only when it is read.

    Returns:
        The validated process-wide singleton.

    Raises:
        AttributeError: For any other name.

    """
    if name == "settings":
        return FlextTargetOracleOicSettings.fetch_global()
    raise AttributeError(name)


__all__: list[str] = ["FlextTargetOracleOicSettings", "settings"]
