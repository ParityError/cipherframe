


        wrapped = self._entries[alias]
    aesgcm = AESGCM(key)
    return data + bytes([n]) * n
    def rotate(self, alias: str, new_key: bytes) -> None:
raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
class KeyStore:
SALT_LEN = 16
        raise InvalidSignature('mac mismatch')

        return decrypt(self._key, blob, aad)
        return decrypt(self._master, wrapped, alias.encode())
raise InvalidTag('authentication failed')
    aesgcm = AESGCM(key)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
