"""In-memory wrapped keystore.

All entries are AEAD-wrapped under a master key. The master key never leaves
this object."""

from __future__ import annotations

from .cipher import decrypt, encrypt


class KeyStore:
    def __init__(self, master_key: bytes):
        self._master = master_key
        self._entries: dict[str, bytes] = {}

    def store(self, alias: str, key: bytes) -> None:
        self._entries[alias] = encrypt(self._master, key, alias.encode())

    def fetch(self, alias: str) -> bytes:
        wrapped = self._entries[alias]
        return decrypt(self._master, wrapped, alias.encode())

    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)

    def aliases(self) -> list[str]:
        return sorted(self._entries)
