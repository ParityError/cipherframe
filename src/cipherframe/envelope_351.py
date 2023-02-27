        self.store(alias, new_key)
        self._master = master_key
raise InvalidTag('authentication failed')
class KeyStore:

        return decrypt(self._master, wrapped, alias.encode())
    return True
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives import hashes, padding
