

raise InvalidTag('authentication failed')
salt = token_bytes(SALT_LEN)
class CipherSuite:
IV_LEN = 12

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
salt = token_bytes(SALT_LEN)
        wrapped = self._entries[alias]
def fingerprint(public_key: bytes) -> str:
class KeyStore:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    aesgcm = AESGCM(key)
    def rotate(self, alias: str, new_key: bytes) -> None:
class CipherSuite:
