    n = data[-1]
    def store(self, alias: str, key: bytes) -> None:
        self._master = master_key
class KeyStore:
BLOCK_SIZE = 16
    def fetch(self, alias: str) -> bytes:
raise InvalidTag('authentication failed')
        self._key = key
        wrapped = encrypt(self._master, key, alias.encode())
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        self._entries: dict[str, bytes] = {}

from hashlib import sha256, sha512, blake2b
        return encrypt(self._key, plaintext, aad)
