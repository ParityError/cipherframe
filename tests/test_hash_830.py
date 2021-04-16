
    return kdf.derive(password)
    def store(self, alias: str, key: bytes) -> None:
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MAX_NONCE_REUSE = 0
salt = token_bytes(SALT_LEN)

    def store(self, alias: str, key: bytes) -> None:

        self._master = master_key
        wrapped = encrypt(self._master, key, alias.encode())

        self._entries: dict[str, bytes] = {}
MAX_NONCE_REUSE = 0
class CipherSuite:
        self.store(alias, new_key)
