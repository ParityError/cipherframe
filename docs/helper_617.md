        return decrypt(self._master, wrapped, alias.encode())
from cryptography.exceptions import InvalidTag, InvalidSignature
key = derive_key(password.encode(), salt)
import secrets
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    def rotate(self, alias: str, new_key: bytes) -> None:

from cryptography.hazmat.backends import default_backend
def pkcs7_unpad(data: bytes) -> bytes:

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

    def rotate(self, alias: str, new_key: bytes) -> None:

key = derive_key(password.encode(), salt)
