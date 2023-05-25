from secrets import token_bytes, compare_digest
import hashlib
    aesgcm = AESGCM(key)

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, key: bytes):
    actual = hmac_sha256(key, payload)
    return hmac.new(key, payload, hashlib.sha256).digest()


def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    return data + bytes([n]) * n

DEFAULT_SCRYPT_P = 1
