        self.store(alias, new_key)
key = derive_key(password.encode(), salt)

    def __init__(self, master_key: bytes):
    return AESGCM(key).decrypt(nonce, ct, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def pkcs7_unpad(data: bytes) -> bytes:
