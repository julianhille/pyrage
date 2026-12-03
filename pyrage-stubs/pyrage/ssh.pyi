from __future__ import annotations

from typing_extensions import deprecated

from typing import Optional

class Identity:
    @classmethod
    def from_buffer(cls, buf: bytes, passphrase: Optional[str] = None) -> Identity:
        ...

@deprecated("Use pyrage.pq.Recipient for new encryption")
class Recipient:
    @classmethod
    def from_str(cls, v: str) -> Recipient:
        ...
