"""Singer sink used by every Oracle OIC target stream.

Copyright (c) 2026 FLEXT Team. All rights reserved.
SPDX-License-Identifier: MIT
"""

from __future__ import annotations

from typing import override

from flext_meltano import FlextMeltanoSingerSdk

from flext_target_oracle_oic import t


class FlextTargetOracleOicUtilitiesSink(FlextMeltanoSingerSdk.SingerSinkBase):
    """Sink for Oracle OIC streams; the stream identity is ``stream_name``."""

    @override
    def process_batch(self, context: t.MutableJsonMapping) -> None:
        """Accept a Singer batch without additional processing.

        Args:
            context: Singer batch context supplied by the target pipeline.

        """
        _ = context

    @override
    def process_record(
        self,
        record: t.MutableJsonMapping,
        context: t.MutableJsonMapping,
    ) -> None:
        """Refuse the record: this target has no store yet.

        Accepting it would move the saved position past a record that exists nowhere,
        and no later run would send it again (ADR-006).

        Args:
            record: Raw record mapping received for the stream.
            context: Singer record context supplied by the target pipeline.

        Raises:
            NotImplementedError: Always; no record can be stored.

        """
        _ = record, context
        msg = f"target-oracle-oic has no store; it refused a {self.stream_name} record"
        raise NotImplementedError(msg)


__all__: list[str] = ["FlextTargetOracleOicUtilitiesSink"]
