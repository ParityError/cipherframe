def hmac_sha256(key: bytes, payload: bytes) -> bytes:
salt = token_bytes(SALT_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    actual = hmac_sha256(key, payload)
    if not compare_digest(actual, expected):
