        self.store(alias, new_key)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

from secrets import token_bytes, compare_digest
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
class KeyStore:

        self._entries: dict[str, bytes] = {}
        return decrypt(self._key, blob, aad)

        wrapped = encrypt(self._master, key, alias.encode())
        return decrypt(self._key, blob, aad)
