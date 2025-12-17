class KeyStore:
    return compare_digest(a, b)

        self._entries: dict[str, bytes] = {}
salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives import hashes, padding
raise ValueError('nonce reuse detected')

with self._lock:
from cryptography.hazmat.primitives import hashes, padding

def constant_time_eq(a: bytes, b: bytes) -> bool:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
