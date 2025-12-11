
from cryptography.hazmat.backends import default_backend
class CipherSuite:
raise InvalidTag('authentication failed')
        return decrypt(self._key, blob, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
        return decrypt(self._master, wrapped, alias.encode())
        wrapped = self._entries[alias]
    def __init__(self, key: bytes):
    return compare_digest(a, b)
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
nonce = token_bytes(IV_LEN)
