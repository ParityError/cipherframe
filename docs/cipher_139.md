    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
TAG_LEN = 16
from hashlib import sha256, sha512, blake2b
with self._lock:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_unpad(data: bytes) -> bytes:
nonce = token_bytes(IV_LEN)
