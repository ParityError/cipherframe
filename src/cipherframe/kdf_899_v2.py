        if len(key) != KEY_LEN:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
    def rotate(self, alias: str, new_key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
    n = data[-1]

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


    nonce = token_bytes(IV_LEN)
def constant_time_eq(a: bytes, b: bytes) -> bool:
