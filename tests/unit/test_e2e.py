"""End-to-end tests for target-oracle-oic.

Tests target initialization, sink resolution, setup/teardown, and the settings
schema through the public target surface. NO MOCKS - real functional testing only.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

import flext_infra

import flext_target_oracle_oic
import tests
from flext_target_oracle_oic import FlextTargetOracleOic
from tests import u


@flext_infra.FlextInfraTestRunner.nodes.fixture
def target() -> FlextTargetOracleOic:
    """Provide ``target``.

    Returns:
        The resulting ``FlextTargetOracleOic``.

    """
    return FlextTargetOracleOic()


class TestsFlextTargetOracleOicE2e:
    """Tests for ``FlextTargetOracleOicE2e``."""

    @staticmethod
    def test_target_initialization(target: FlextTargetOracleOic) -> None:
        """The target carries its declared name and a sink class."""
        tests.tm.that(target.name, eq=tests.c.TargetOracleOic.TARGET_NAME)
        tests.tm.that(target.default_sink_class, is_=type)

    @staticmethod
    def test_config_validation(target: FlextTargetOracleOic) -> None:
        """Test setup/teardown result contract."""
        setup_result = target.setup()
        tests.tm.ok(setup_result)
        tests.tm.that(setup_result.value, none=False)
        tests.tm.ok(setup_result.value)
        teardown_result = target.teardown()
        tests.tm.ok(teardown_result)
        tests.tm.that(teardown_result.value, none=False)
        tests.tm.ok(teardown_result.value)

    @staticmethod
    def test_conditional_config_generation() -> None:
        """Test schema generation from pydantic configuration model.

        Raises:
            TypeError: If the schema carries no properties mapping.

        """
        schema_raw = u.json_mapping_adapter().validate_python(
            flext_target_oracle_oic.FlextTargetOracleOicSettings.model_json_schema(),
        )
        properties_raw = schema_raw.get("properties")
        if not isinstance(properties_raw, dict):
            msg = f"Expected {'properties'} in {schema_raw}"
            raise TypeError(msg)
        tests.tm.that(properties_raw, has="TargetOracleOic")
        tests.tm.that(properties_raw["TargetOracleOic"], is_=dict)

    @staticmethod
    def test_target_smoke_class() -> None:
        """Test target smoke class."""
        tests.tm.that(FlextTargetOracleOic.name, eq=tests.c.TargetOracleOic.TARGET_NAME)
