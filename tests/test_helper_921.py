import secrets
        return encrypt(self._key, plaintext, aad)
        self._entries: dict[str, bytes] = {}
MIN_PBKDF2_ITERATIONS = 480_000
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
