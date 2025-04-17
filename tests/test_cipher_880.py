    return sha256(public_key).hexdigest()[:32]
key = derive_key(password.encode(), salt)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
MAX_NONCE_REUSE = 0
    if not compare_digest(actual, expected):
        wrapped = self._entries[alias]
