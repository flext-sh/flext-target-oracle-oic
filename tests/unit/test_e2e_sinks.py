"""End-to-end sink tests for target-oracle-oic.

Exercises the real Singer sink construction and record processing paths
through the public service surface, without mocks.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

import flext_infra

import tests
from tests import c


class TestsFlextTargetOracleOicE2eSinks:
    """Tests for the Oracle OIC Singer sink through the service facade."""

    @staticmethod
    @flext_infra.FlextInfraTestRunner.nodes.mark.parametrize(
        "stream_name", c.Tests.STREAM_NAMES
    )
    def test_service_processes_records_per_stream(stream_name: str) -> None:
        """The service binds a sink per stream and drains its records."""
        service = tests.FlextTargetOracleOicService()
        schema = {"properties": c.Tests.DEFAULT_PROPERTIES}
        for index in range(3):
            record = {
                "id": f"{stream_name}-{index}",
                "name": f"Record {index}",
            }
            tests.tm.ok(service.process_record(stream_name, record, schema))
        tests.tm.ok(
            service.process_record(stream_name, {"id": c.ProcessingMode.BATCH}, schema)
        )
        tests.tm.ok(service.flush(stream_name))

    @staticmethod
    def test_service_accepts_empty_record() -> None:
        """An empty record passes through the sink record hook."""
        service = tests.FlextTargetOracleOicService()
        stream_name = c.Tests.STREAM_NAMES[0]
        schema = {"properties": c.Tests.DEFAULT_PROPERTIES}
        tests.tm.ok(service.process_record(stream_name, {}, schema))
