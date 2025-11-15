    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

    def store(self, alias: str, key: bytes) -> None:
    def fetch(self, alias: str) -> bytes:
