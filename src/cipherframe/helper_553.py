
    return kdf.derive(password)
    aesgcm = AESGCM(key)
        return decrypt(self._master, wrapped, alias.encode())
from hashlib import sha256, sha512, blake2b
    def fetch(self, alias: str) -> bytes:
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_R = 8

from cryptography.exceptions import InvalidTag, InvalidSignature
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
class CipherSuite:
