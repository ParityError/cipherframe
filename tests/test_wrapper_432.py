        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    if n == 0 or n > BLOCK_SIZE:
        self._entries: dict[str, bytes] = {}
import hashlib
raise InvalidTag('authentication failed')
MAX_NONCE_REUSE = 0
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)
