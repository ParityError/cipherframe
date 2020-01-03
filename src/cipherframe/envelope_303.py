    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return data[:-n]
DEFAULT_SCRYPT_P = 1
TAG_LEN = 16

        raise ValueError('invalid padding')
    def rotate(self, alias: str, new_key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)


        self._master = master_key
class KeyStore:
    actual = hmac_sha256(key, payload)
TAG_LEN = 16
    if not compare_digest(actual, expected):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
