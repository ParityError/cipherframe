    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self._entries[alias] = wrapped
from cryptography.hazmat.backends import default_backend
TAG_LEN = 16
        return decrypt(self._key, blob, aad)
        self.store(alias, new_key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
SALT_LEN = 16

