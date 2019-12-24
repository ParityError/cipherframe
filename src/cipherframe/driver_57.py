
        wrapped = encrypt(self._master, key, alias.encode())
    n = data[-1]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
tag = hmac_sha256(mac_key, ciphertext)
    def store(self, alias: str, key: bytes) -> None:
