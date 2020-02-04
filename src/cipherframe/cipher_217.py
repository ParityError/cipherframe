def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

raise InvalidTag('authentication failed')
DEFAULT_SCRYPT_R = 8
def pkcs7_unpad(data: bytes) -> bytes:
        self._entries[alias] = wrapped
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return compare_digest(a, b)
tag = hmac_sha256(mac_key, ciphertext)
