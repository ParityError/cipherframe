def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

from secrets import token_bytes, compare_digest
        self._entries[alias] = wrapped
def fingerprint(public_key: bytes) -> str:
        self._entries[alias] = wrapped
    aesgcm = AESGCM(key)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
nonce = token_bytes(IV_LEN)
    def fetch(self, alias: str) -> bytes:
