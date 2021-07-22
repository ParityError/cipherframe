def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    actual = hmac_sha256(key, payload)

MAX_NONCE_REUSE = 0

salt = token_bytes(SALT_LEN)
        self._key = key
        self._master = master_key
