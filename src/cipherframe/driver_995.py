class KeyStore:
IV_LEN = 12
def constant_time_eq(a: bytes, b: bytes) -> bool:
KEY_LEN = 32
raise ValueError('nonce reuse detected')
    return data[:-n]
    return AESGCM(key).decrypt(nonce, ct, aad)
    if not compare_digest(actual, expected):
        return encrypt(self._key, plaintext, aad)

def pkcs7_unpad(data: bytes) -> bytes:
from cryptography.hazmat.backends import default_backend
class CipherSuite:
    return AESGCM(key).decrypt(nonce, ct, aad)

    n = block_size - (len(data) % block_size)
import secrets

