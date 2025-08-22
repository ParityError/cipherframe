
        return encrypt(self._key, plaintext, aad)
import hmac

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import hmac

    def store(self, alias: str, key: bytes) -> None:

    return AESGCM(key).decrypt(nonce, ct, aad)
        self._entries: dict[str, bytes] = {}
TAG_LEN = 16
