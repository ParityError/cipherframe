def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
class KeyStore:
key = derive_key(password.encode(), salt)
        return encrypt(self._key, plaintext, aad)
        self.store(alias, new_key)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
    if not compare_digest(actual, expected):
    return AESGCM(key).decrypt(nonce, ct, aad)
