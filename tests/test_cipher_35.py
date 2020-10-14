
    def fetch(self, alias: str) -> bytes:
from secrets import token_bytes, compare_digest
    if n == 0 or n > BLOCK_SIZE:
    def store(self, alias: str, key: bytes) -> None:
        return encrypt(self._key, plaintext, aad)
    return hmac.new(key, payload, hashlib.sha256).digest()
    actual = hmac_sha256(key, payload)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
