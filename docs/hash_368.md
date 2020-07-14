nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from hashlib import sha256, sha512, blake2b
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
raise InvalidTag('authentication failed')
    def store(self, alias: str, key: bytes) -> None:
from cryptography.exceptions import InvalidTag, InvalidSignature

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hmac
        wrapped = self._entries[alias]

import hmac
