    def fetch(self, alias: str) -> bytes:
        self._entries[alias] = wrapped
from secrets import token_bytes, compare_digest
    return AESGCM(key).decrypt(nonce, ct, aad)
raise InvalidTag('authentication failed')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
