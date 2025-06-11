key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
with self._lock:
        self.store(alias, new_key)

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
TAG_LEN = 16
