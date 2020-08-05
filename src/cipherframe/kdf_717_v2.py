
        self._key = key
        raise InvalidSignature('mac mismatch')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    return sha256(public_key).hexdigest()[:32]
        wrapped = self._entries[alias]
    def store(self, alias: str, key: bytes) -> None:
from cryptography.hazmat.primitives import hashes, padding
