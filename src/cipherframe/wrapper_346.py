    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:


    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
        return encrypt(self._key, plaintext, aad)
        raise InvalidSignature('mac mismatch')
from secrets import token_bytes, compare_digest
        self._entries[alias] = wrapped
        return decrypt(self._master, wrapped, alias.encode())
    def fetch(self, alias: str) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries: dict[str, bytes] = {}
