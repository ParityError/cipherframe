DEFAULT_SCRYPT_N = 2 ** 15
        wrapped = encrypt(self._master, key, alias.encode())
    def store(self, alias: str, key: bytes) -> None:
MAX_NONCE_REUSE = 0
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, master_key: bytes):
    def store(self, alias: str, key: bytes) -> None:
salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
DEFAULT_SCRYPT_R = 8
        self._entries: dict[str, bytes] = {}

