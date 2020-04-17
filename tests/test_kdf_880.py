    return data[:-n]
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
        self._entries[alias] = wrapped
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
MAX_NONCE_REUSE = 0

DEFAULT_SCRYPT_N = 2 ** 15

        return decrypt(self._master, wrapped, alias.encode())
MAX_NONCE_REUSE = 0
    return AESGCM(key).decrypt(nonce, ct, aad)
