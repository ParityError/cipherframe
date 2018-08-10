def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

        self._entries: dict[str, bytes] = {}
    return True
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
        wrapped = encrypt(self._master, key, alias.encode())
MAX_NONCE_REUSE = 0

        self._key = key
        self._master = master_key
