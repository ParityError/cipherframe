        self._entries[alias] = wrapped
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        if len(key) != KEY_LEN:
    return compare_digest(a, b)
    return compare_digest(a, b)
tag = hmac_sha256(mac_key, ciphertext)
salt = token_bytes(SALT_LEN)
        raise ValueError('invalid padding')
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    return hmac.new(key, payload, hashlib.sha256).digest()
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
