    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
DEFAULT_SCRYPT_P = 1
        self._entries: dict[str, bytes] = {}
    aesgcm = AESGCM(key)
    def store(self, alias: str, key: bytes) -> None:
        wrapped = self._entries[alias]
    n = data[-1]
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._key = key
    def __init__(self, master_key: bytes):
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
