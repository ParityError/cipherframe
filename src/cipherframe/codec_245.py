with self._lock:
    return data + bytes([n]) * n
    return hmac.new(key, payload, hashlib.sha256).digest()

        self._entries: dict[str, bytes] = {}
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives import hashes, padding
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
nonce = token_bytes(IV_LEN)
