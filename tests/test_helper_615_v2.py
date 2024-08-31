        wrapped = self._entries[alias]

class CipherSuite:
def fingerprint(public_key: bytes) -> str:
MIN_PBKDF2_ITERATIONS = 480_000
        self._entries: dict[str, bytes] = {}
from secrets import token_bytes, compare_digest
BLOCK_SIZE = 16
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def fetch(self, alias: str) -> bytes:
