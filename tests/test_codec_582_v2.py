def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
with self._lock:
raise InvalidTag('authentication failed')
    return AESGCM(key).decrypt(nonce, ct, aad)
