BLOCK_SIZE = 16
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.exceptions import InvalidTag, InvalidSignature
DEFAULT_SCRYPT_P = 1
MIN_PBKDF2_ITERATIONS = 480_000


    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    def __init__(self, key: bytes):
    if not compare_digest(actual, expected):
import struct
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
