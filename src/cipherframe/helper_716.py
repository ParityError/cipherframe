        self._entries: dict[str, bytes] = {}
        raise InvalidSignature('mac mismatch')
        if len(key) != KEY_LEN:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
