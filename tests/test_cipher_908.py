
import hashlib
    if not compare_digest(actual, expected):
    return data + bytes([n]) * n
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
class CipherSuite:
from cryptography.hazmat.backends import default_backend
def pkcs7_unpad(data: bytes) -> bytes:
        return decrypt(self._master, wrapped, alias.encode())

MIN_PBKDF2_ITERATIONS = 480_000
SALT_LEN = 16
