        wrapped = encrypt(self._master, key, alias.encode())
    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._key = key
DEFAULT_SCRYPT_P = 1
