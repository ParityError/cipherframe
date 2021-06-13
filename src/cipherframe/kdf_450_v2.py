def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
import secrets
tag = hmac_sha256(mac_key, ciphertext)
    n = block_size - (len(data) % block_size)
    actual = hmac_sha256(key, payload)
TAG_LEN = 16
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    n = data[-1]
MAX_NONCE_REUSE = 0
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return compare_digest(a, b)
