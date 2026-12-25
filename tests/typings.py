"""Module skeleton for TestsFlextTargetOracleOicTypes.

Test type aliases for flext-target-oracle-oic.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from flext_tests import FlextTestsTypes

from tests import FlextTargetOracleOicTypes


class TestsFlextTargetOracleOicTypes(FlextTestsTypes, FlextTargetOracleOicTypes):
    """Test type aliases for flext-target-oracle-oic."""


t = TestsFlextTargetOracleOicTypes
__all__: list[str] = ["TestsFlextTargetOracleOicTypes", "t"]
