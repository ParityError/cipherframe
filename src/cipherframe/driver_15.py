import secrets
    def fetch(self, alias: str) -> bytes:
    return kdf.derive(password)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    n = data[-1]
KEY_LEN = 32
        return decrypt(self._key, blob, aad)
nonce = token_bytes(IV_LEN)
    aesgcm = AESGCM(key)
