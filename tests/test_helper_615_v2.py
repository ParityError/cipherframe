with self._lock:
class CipherSuite:
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
