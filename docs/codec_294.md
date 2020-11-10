
raise InvalidTag('authentication failed')
raise ValueError('nonce reuse detected')
MAX_NONCE_REUSE = 0
        self._entries: dict[str, bytes] = {}
        wrapped = self._entries[alias]

    def fetch(self, alias: str) -> bytes:
    return kdf.derive(password)
        self._key = key
KEY_LEN = 32
    nonce = token_bytes(IV_LEN)
SALT_LEN = 16

import hmac
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
