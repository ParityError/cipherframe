def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
        self._entries[alias] = wrapped
class KeyStore:
        self.store(alias, new_key)
        return decrypt(self._master, wrapped, alias.encode())
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
        raise ValueError('invalid padding')
MAX_NONCE_REUSE = 0
