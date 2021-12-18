    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        wrapped = encrypt(self._master, key, alias.encode())
