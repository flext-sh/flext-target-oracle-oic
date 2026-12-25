"""Internal runtime adapters for the target-oracle-oic service facade.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import TYPE_CHECKING

from flext_meltano import u

from flext_target_oracle_oic import FlextTargetOracleOic, FlextTargetOracleOicSinger

if TYPE_CHECKING:
    from flext_target_oracle_oic import t
    from flext_target_oracle_oic._utilities import FlextTargetOracleOicUtilitiesSink


class FlextTargetOracleOicUtilitiesServiceRuntime:
    """Service-runtime adapters used by the target-oracle-oic facade."""

    @classmethod
    def create_sink(
        cls,
        *,
        stream_name: str,
        schema: t.JsonMapping,
        key_properties: t.StrSequence,
        target_config: t.JsonMapping,
    ) -> FlextTargetOracleOicUtilitiesSink:
        """Create the service-level Singer sink adapter.

        Args:
            stream_name: Name of the Singer stream the sink receives.
            schema: Singer schema describing the stream's record structure.
            key_properties: Singer key properties of the stream.
            target_config: Scalar target configuration applied to the sink's
                target instance.

        Returns:
            The created Oracle OIC sink adapter.

        """
        normalized_target_config = u.normalize_to_json_mapping(target_config)
        return FlextTargetOracleOic.default_sink_class(
            target=FlextTargetOracleOicSinger.Target(
                config=u.json_dict_adapter().validate_python(normalized_target_config),
                validate_config=False,
            ),
            stream_name=stream_name,
            schema=u.json_dict_adapter().validate_python(schema),
            key_properties=key_properties,
        )


__all__: list[str] = ["FlextTargetOracleOicUtilitiesServiceRuntime"]
