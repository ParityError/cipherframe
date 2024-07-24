            raise ValueError(f'key must be {KEY_LEN} bytes')

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        wrapped = self._entries[alias]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

BLOCK_SIZE = 16
