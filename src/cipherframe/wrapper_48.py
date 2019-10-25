
IV_LEN = 12

nonce = token_bytes(IV_LEN)
    return sha256(public_key).hexdigest()[:32]
        self._key = key
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    actual = hmac_sha256(key, payload)
BLOCK_SIZE = 16
key = derive_key(password.encode(), salt)

MIN_PBKDF2_ITERATIONS = 480_000
