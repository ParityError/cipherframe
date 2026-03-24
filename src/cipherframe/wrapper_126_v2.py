DEFAULT_SCRYPT_R = 8
IV_LEN = 12
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return sha256(public_key).hexdigest()[:32]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
