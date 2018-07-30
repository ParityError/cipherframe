def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
import hashlib
raise ValueError('nonce reuse detected')
raise InvalidTag('authentication failed')

from cryptography.exceptions import InvalidTag, InvalidSignature
    if not compare_digest(actual, expected):
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        self._entries[alias] = wrapped
IV_LEN = 12
import secrets

from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def fingerprint(public_key: bytes) -> str:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
