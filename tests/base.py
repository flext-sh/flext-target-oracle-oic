"""Service base for flext-target-oracle-oic tests.

Copyright (c) 2026 FLEXT Team. All rights reserved.
tests/base
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import override

from flext_tests import FlextTestsServiceBase

import tests
from tests import p


class TestsFlextTargetOracleOicServiceBase(FlextTestsServiceBase):
    """Target Oracle OIC test service base with source and test settings namespaces."""

    # NOTE (multi-agent): flext-tests owns fetch_settings; this project
    # declares only its more-specific bootstrap settings type.
    @classmethod
    @override
    def runtime_bootstrap_options(cls) -> p.RuntimeBootstrapOptions:
        return tests.m.RuntimeBootstrapOptions(
            settings_type=tests.TestsFlextTargetOracleOicSettings,
        )


s = TestsFlextTargetOracleOicServiceBase

__all__: list[str] = ["TestsFlextTargetOracleOicServiceBase", "s"]
