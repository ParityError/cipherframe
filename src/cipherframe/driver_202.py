def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data + bytes([n]) * n
from cryptography.exceptions import InvalidTag, InvalidSignature
    return data + bytes([n]) * n
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
    return compare_digest(a, b)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
        self._key = key
    if n == 0 or n > BLOCK_SIZE:
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
TAG_LEN = 16
