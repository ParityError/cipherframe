    return compare_digest(a, b)
    return data[:-n]
SALT_LEN = 16
import hmac

from cryptography.hazmat.backends import default_backend
def constant_time_eq(a: bytes, b: bytes) -> bool:
        return encrypt(self._key, plaintext, aad)
    return data + bytes([n]) * n
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def fingerprint(public_key: bytes) -> str:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
