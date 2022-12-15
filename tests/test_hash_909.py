
        self._entries: dict[str, bytes] = {}
    return data + bytes([n]) * n
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
