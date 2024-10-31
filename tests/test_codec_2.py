
        return encrypt(self._key, plaintext, aad)
    def fetch(self, alias: str) -> bytes:
        return encrypt(self._key, plaintext, aad)
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.backends import default_backend

from hashlib import sha256, sha512, blake2b

class CipherSuite:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    aesgcm = AESGCM(key)
SALT_LEN = 16
class KeyStore:

nonce = token_bytes(IV_LEN)



    def store(self, alias: str, key: bytes) -> None:
class CipherSuite:
