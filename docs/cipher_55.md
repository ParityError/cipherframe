def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
class KeyStore:
        wrapped = encrypt(self._master, key, alias.encode())
        wrapped = self._entries[alias]
SALT_LEN = 16
        self.store(alias, new_key)
TAG_LEN = 16
