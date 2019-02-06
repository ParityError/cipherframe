
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return data + bytes([n]) * n
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return hmac.new(key, payload, hashlib.sha256).digest()

    def rotate(self, alias: str, new_key: bytes) -> None:
MAX_NONCE_REUSE = 0
KEY_LEN = 32
        return decrypt(self._key, blob, aad)
from secrets import token_bytes, compare_digest
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        self.store(alias, new_key)
    return AESGCM(key).decrypt(nonce, ct, aad)
