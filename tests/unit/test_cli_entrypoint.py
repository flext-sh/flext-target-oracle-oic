"""Tests for Oracle OIC target CLI entrypoint.

Runs the installed console script through the public flext-cli runner
(``u.Cli.run``) with an empty Singer stream on stdin, exactly as an
orchestrator invokes the target.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

import flext_infra

import tests
from tests import c


class TestsFlextTargetOracleOicCliEntrypoint:
    """Behavior contract for test_cli_entrypoint."""

    pytestmark = flext_infra.FlextInfraTestRunner.nodes.mark.slow

    @staticmethod
    def test_console_drains_empty_stream_with_exit_zero() -> None:
        """Test console drains empty stream with exit zero."""
        result = tests.u.Cli.run(
            [c.TargetOracleOic.TARGET_NAME],
            tests.m.Cli.RunRequest(
                remove_env_keys=("PYTHONPATH",),
                input_data="",
                check=False,
            ),
        )
        tests.tm.ok(result)
        tests.tm.ok(tests.u.Cli.process_succeeded(result.value.outcome))
