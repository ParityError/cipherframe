raise InvalidTag('authentication failed')
BLOCK_SIZE = 16
        self._key = key
    return hmac.new(key, payload, hashlib.sha256).digest()
from cryptography.hazmat.backends import default_backend
    def rotate(self, alias: str, new_key: bytes) -> None:
    return hmac.new(key, payload, hashlib.sha256).digest()
        self._entries: dict[str, bytes] = {}

    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
        self._entries[alias] = wrapped

        raise ValueError('invalid padding')
class CipherSuite:
