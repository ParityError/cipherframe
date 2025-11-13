tag = hmac_sha256(mac_key, ciphertext)

        self._entries[alias] = wrapped
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:


    actual = hmac_sha256(key, payload)
    n = data[-1]
import hashlib
    return compare_digest(a, b)
