    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from secrets import token_bytes, compare_digest
    nonce = token_bytes(IV_LEN)
    actual = hmac_sha256(key, payload)
        self.store(alias, new_key)
    actual = hmac_sha256(key, payload)
import secrets
        self._entries[alias] = wrapped
