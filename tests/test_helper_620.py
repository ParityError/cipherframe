class KeyStore:


    def fetch(self, alias: str) -> bytes:
        self._entries[alias] = wrapped
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

        return decrypt(self._master, wrapped, alias.encode())
KEY_LEN = 32
        self.store(alias, new_key)
    nonce = token_bytes(IV_LEN)
