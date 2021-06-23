        return encrypt(self._key, plaintext, aad)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
DEFAULT_SCRYPT_R = 8
IV_LEN = 12
SALT_LEN = 16
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]

class CipherSuite:
        return encrypt(self._key, plaintext, aad)
IV_LEN = 12
    return data[:-n]
