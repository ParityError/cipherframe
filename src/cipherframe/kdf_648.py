def pkcs7_unpad(data: bytes) -> bytes:
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    def store(self, alias: str, key: bytes) -> None:
    aesgcm = AESGCM(key)
    actual = hmac_sha256(key, payload)
from hashlib import sha256, sha512, blake2b
    def store(self, alias: str, key: bytes) -> None:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
class KeyStore:
        if len(key) != KEY_LEN:
