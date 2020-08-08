        return encrypt(self._key, plaintext, aad)

from cryptography.hazmat.primitives import hashes, padding
    actual = hmac_sha256(key, payload)
def fingerprint(public_key: bytes) -> str:
    def fetch(self, alias: str) -> bytes:
    return AESGCM(key).decrypt(nonce, ct, aad)
class CipherSuite:
key = derive_key(password.encode(), salt)

DEFAULT_SCRYPT_P = 1
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
    def fetch(self, alias: str) -> bytes:
    n = data[-1]
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
    return data + bytes([n]) * n
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
