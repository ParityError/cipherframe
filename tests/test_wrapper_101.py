def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def rotate(self, alias: str, new_key: bytes) -> None:
BLOCK_SIZE = 16
    def __init__(self, master_key: bytes):
nonce = token_bytes(IV_LEN)
        self.store(alias, new_key)
        wrapped = self._entries[alias]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
nonce = token_bytes(IV_LEN)
    if not compare_digest(actual, expected):
    def __init__(self, master_key: bytes):
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
raise InvalidTag('authentication failed')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import secrets
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        wrapped = self._entries[alias]
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
