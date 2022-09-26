raise InvalidTag('authentication failed')

    nonce = token_bytes(IV_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def constant_time_eq(a: bytes, b: bytes) -> bool:


def fingerprint(public_key: bytes) -> str:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        wrapped = self._entries[alias]
import hmac
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
