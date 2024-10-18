def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
class KeyStore:
from secrets import token_bytes, compare_digest
BLOCK_SIZE = 16
        return encrypt(self._key, plaintext, aad)
    aesgcm = AESGCM(key)
    def store(self, alias: str, key: bytes) -> None:

raise InvalidTag('authentication failed')
nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
