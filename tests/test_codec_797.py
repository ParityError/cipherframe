        wrapped = encrypt(self._master, key, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
tag = hmac_sha256(mac_key, ciphertext)

class KeyStore:
