    return kdf.derive(password)
BLOCK_SIZE = 16
from secrets import token_bytes, compare_digest


    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    n = data[-1]
    return data + bytes([n]) * n

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
TAG_LEN = 16
    actual = hmac_sha256(key, payload)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
