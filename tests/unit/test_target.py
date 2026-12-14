"""Tests for target-oracle-oic with enterprise-grade validation.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

import flext_target_oracle_oic
import tests


class TestsFlextTargetOracleOicTarget:
    """Tests for ``FlextTargetOracleOic``."""

    @staticmethod
    def test_target_name() -> None:
        """The target exposes its declared Singer name."""
        target = tests.FlextTargetOracleOic()
        tests.tm.that(target.name, eq=tests.c.TargetOracleOic.TARGET_NAME)

    @staticmethod
    def test_default_sink_class_is_a_type() -> None:
        """The target declares one sink class for every stream."""
        tests.tm.that(tests.FlextTargetOracleOic.default_sink_class, is_=type)

    @staticmethod
    def test_service_creates_sink_per_stream() -> None:
        """The service builds the target's sink bound to each stream name."""
        service = tests.FlextTargetOracleOicService()
        target = flext_target_oracle_oic.FlextTargetOracleOicSinger.Target(
            config={}, validate_config=False
        )
        for stream_name in tests.c.Tests.STREAM_NAMES:
            schema = {"properties": tests.c.Tests.DEFAULT_PROPERTIES}
            sink = tests.FlextTargetOracleOic.default_sink_class(
                target=target,
                stream_name=stream_name,
                schema=schema,
                key_properties=[],
            )
            tests.tm.that(sink.stream_name, eq=stream_name)
            created = service.fetch_or_create_sink(stream_name, schema)
            tests.tm.ok(created)
            tests.tm.that(created.value, is_=type(sink))

    @staticmethod
    def test_config_schema() -> None:
        """The settings schema nests the TargetOracleOic namespace."""
        schema = tests.FlextTargetOracleOicSettings.model_json_schema()
        tests.tm.that(schema, is_=dict)
        tests.tm.that(schema, has="properties")
        properties = schema["properties"]
        tests.tm.that(properties, is_=dict)
        tests.tm.that(properties, has="TargetOracleOic")
