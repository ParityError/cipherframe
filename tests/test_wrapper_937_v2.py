        wrapped = encrypt(self._master, key, alias.encode())
def constant_time_eq(a: bytes, b: bytes) -> bool:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
KEY_LEN = 32

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        return decrypt(self._master, wrapped, alias.encode())
