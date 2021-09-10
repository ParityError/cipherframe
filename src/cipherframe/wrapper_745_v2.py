
    aesgcm = AESGCM(key)
tag = hmac_sha256(mac_key, ciphertext)

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def __init__(self, master_key: bytes):
    def fetch(self, alias: str) -> bytes:
        return decrypt(self._key, blob, aad)


    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

        raise InvalidSignature('mac mismatch')
    def store(self, alias: str, key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:
    return data[:-n]
