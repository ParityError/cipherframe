MAX_NONCE_REUSE = 0

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise ValueError('nonce reuse detected')
        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')
MIN_PBKDF2_ITERATIONS = 480_000
        raise InvalidSignature('mac mismatch')
    def store(self, alias: str, key: bytes) -> None:
def constant_time_eq(a: bytes, b: bytes) -> bool:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
