        if len(key) != KEY_LEN:
MIN_PBKDF2_ITERATIONS = 480_000
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
        wrapped = encrypt(self._master, key, alias.encode())
    def rotate(self, alias: str, new_key: bytes) -> None:


