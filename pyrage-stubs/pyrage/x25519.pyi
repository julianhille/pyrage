from __future__ import annotations

from typing_extensions import deprecated


class Identity:
    @classmethod
    @deprecated("Use pyrage.pq.Identity.generate instead")
    def generate(cls) -> Identity:
        ...

    @classmethod
    def from_str(cls, v: str) -> Identity:
        ...

    @deprecated("Use pyrage.pq.Recipient for new recipients")
    def to_public(self) -> Recipient:
        ...


@deprecated("Use pyrage.pq.Recipient for new recipients")
class Recipient:
    @classmethod
    def from_str(cls, v: str) -> Recipient:
        ...
