    return sha256(public_key).hexdigest()[:32]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:

        return decrypt(self._key, blob, aad)

