with self._lock:
    return hmac.new(key, payload, hashlib.sha256).digest()

        wrapped = encrypt(self._master, key, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
        self._entries[alias] = wrapped
MAX_NONCE_REUSE = 0
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    n = block_size - (len(data) % block_size)
    return kdf.derive(password)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

    aesgcm = AESGCM(key)
