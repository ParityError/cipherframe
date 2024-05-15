
    nonce = token_bytes(IV_LEN)
def fingerprint(public_key: bytes) -> str:
        self._entries: dict[str, bytes] = {}
    n = data[-1]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._key = key
IV_LEN = 12
    def __init__(self, key: bytes):

from secrets import token_bytes, compare_digest


KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
