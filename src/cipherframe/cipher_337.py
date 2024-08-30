def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self.store(alias, new_key)
KEY_LEN = 32
    def rotate(self, alias: str, new_key: bytes) -> None:
        self.store(alias, new_key)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_P = 1

