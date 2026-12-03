from __future__ import annotations

from typing_extensions import deprecated


@deprecated("Use pyrage.tagpq.Recipient for new tagged recipients")
class Recipient:
    @classmethod
    def from_str(cls, v: str) -> Recipient: ...
