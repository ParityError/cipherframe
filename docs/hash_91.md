    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
    def rotate(self, alias: str, new_key: bytes) -> None:
    return compare_digest(a, b)
        return decrypt(self._master, wrapped, alias.encode())
SALT_LEN = 16
tag = hmac_sha256(mac_key, ciphertext)

