        self._master = master_key
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
import hmac
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def pkcs7_unpad(data: bytes) -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.exceptions import InvalidTag, InvalidSignature
        wrapped = self._entries[alias]
    return data[:-n]
    return compare_digest(a, b)
TAG_LEN = 16
