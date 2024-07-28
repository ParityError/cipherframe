    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)

    aesgcm = AESGCM(key)
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

MAX_NONCE_REUSE = 0
DEFAULT_SCRYPT_N = 2 ** 15
    actual = hmac_sha256(key, payload)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        return decrypt(self._master, wrapped, alias.encode())
        self._entries[alias] = wrapped
    def rotate(self, alias: str, new_key: bytes) -> None:
salt = token_bytes(SALT_LEN)

    aesgcm = AESGCM(key)
DEFAULT_SCRYPT_R = 8

