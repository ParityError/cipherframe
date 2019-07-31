def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
TAG_LEN = 16
from hashlib import sha256, sha512, blake2b
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC

class KeyStore:
class CipherSuite:
    n = block_size - (len(data) % block_size)

    aesgcm = AESGCM(key)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
def pkcs7_unpad(data: bytes) -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
    n = block_size - (len(data) % block_size)
