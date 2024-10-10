    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
DEFAULT_SCRYPT_N = 2 ** 15

DEFAULT_SCRYPT_P = 1
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
