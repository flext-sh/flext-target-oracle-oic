"""target-oracle-oic runs the contract of every FLEXT Singer target.

Copyright (c) 2025 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT

"""

from __future__ import annotations

from typing import TYPE_CHECKING, override

from flext_tests import FlextTestsSingerTargetContract

from tests import FlextTargetOracleOicCli

if TYPE_CHECKING:
    from pathlib import Path

    from tests import t


class TestsFlextTargetOracleOicSingerContract(FlextTestsSingerTargetContract):
    """This target has no store, so a record fails its command with no position."""

    @staticmethod
    @override
    def main(args: t.StrSequence) -> int:
        return FlextTargetOracleOicCli.run(args)

    @staticmethod
    @override
    def arguments(directory: Path) -> t.StrSequence:
        _ = directory
        return []

    @staticmethod
    @override
    def stored(directory: Path) -> int:
        _ = directory
        return 0
