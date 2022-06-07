
        wrapped = encrypt(self._master, key, alias.encode())
        self.store(alias, new_key)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def store(self, alias: str, key: bytes) -> None:
        return decrypt(self._key, blob, aad)
import hmac

        return decrypt(self._master, wrapped, alias.encode())
        self._entries[alias] = wrapped
    n = data[-1]
DEFAULT_SCRYPT_R = 8
from cryptography.hazmat.primitives import hashes, padding
DEFAULT_SCRYPT_R = 8
