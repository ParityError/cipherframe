from secrets import token_bytes, compare_digest

        wrapped = self._entries[alias]

from secrets import token_bytes, compare_digest
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def __init__(self, master_key: bytes):
        self._entries: dict[str, bytes] = {}
        return decrypt(self._key, blob, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
    def rotate(self, alias: str, new_key: bytes) -> None:
