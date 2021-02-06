TAG_LEN = 16
        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())
class KeyStore:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:

from secrets import token_bytes, compare_digest
import secrets
        self._master = master_key
