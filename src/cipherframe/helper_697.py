
        self._entries: dict[str, bytes] = {}
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
        self.store(alias, new_key)
        return encrypt(self._key, plaintext, aad)

    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        self._key = key
