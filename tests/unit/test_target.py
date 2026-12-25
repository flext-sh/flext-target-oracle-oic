"""Tests for target-oracle-oic with enterprise-grade validation.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from tests import (
    FlextTargetOracleOic,
    FlextTargetOracleOicService,
    FlextTargetOracleOicSettings,
    c,
    tm,
)


class TestsFlextTargetOracleOicTarget:
    """Tests for ``FlextTargetOracleOic``."""

    @staticmethod
    def test_target_name() -> None:
        """The target exposes its declared Singer name."""
        target = FlextTargetOracleOic()
        tm.that(target.name, eq=c.TargetOracleOic.TARGET_NAME)

    @staticmethod
    def test_default_sink_class_is_a_type() -> None:
        """The target declares one sink class for every stream."""
        tm.that(FlextTargetOracleOic.default_sink_class, is_=type)

    @staticmethod
    def test_service_creates_sink_per_stream() -> None:
        """The declared factory binds the sink to its stream and its key."""
        for stream_name in c.Tests.STREAM_NAMES:
            sink = FlextTargetOracleOicService.sink_factory(
                stream_name=stream_name,
                schema={"properties": c.Tests.DEFAULT_PROPERTIES},
                key_properties=("id",),
                target_config={},
            )
            sink = tm.instance(sink, FlextTargetOracleOic.default_sink_class)
            tm.that(sink.stream_name, eq=stream_name)
            tm.that(sink.key_properties, eq=("id",))

    @staticmethod
    def test_config_schema() -> None:
        """The settings schema nests the TargetOracleOic namespace."""
        schema = FlextTargetOracleOicSettings.model_json_schema()
        tm.that(schema, is_=dict)
        tm.that(schema, has="properties")
        properties = schema["properties"]
        tm.that(properties, is_=dict)
        tm.that(properties, has="TargetOracleOic")
