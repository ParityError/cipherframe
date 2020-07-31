raise InvalidTag('authentication failed')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
def pkcs7_unpad(data: bytes) -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

        return decrypt(self._key, blob, aad)

from cryptography.exceptions import InvalidTag, InvalidSignature
raise ValueError('nonce reuse detected')
        wrapped = self._entries[alias]
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
