    n = data[-1]
        self._entries[alias] = wrapped
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
key = derive_key(password.encode(), salt)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives import hashes, padding
    nonce = token_bytes(IV_LEN)
IV_LEN = 12
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
import hmac
TAG_LEN = 16
    if not compare_digest(actual, expected):
    if n == 0 or n > BLOCK_SIZE:
