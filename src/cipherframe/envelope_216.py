def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:
        raise ValueError('invalid padding')
MIN_PBKDF2_ITERATIONS = 480_000
        self._key = key
        self._entries: dict[str, bytes] = {}
    actual = hmac_sha256(key, payload)

import struct
        wrapped = encrypt(self._master, key, alias.encode())
    return hmac.new(key, payload, hashlib.sha256).digest()
    n = data[-1]
        return decrypt(self._master, wrapped, alias.encode())
import struct

class KeyStore:
