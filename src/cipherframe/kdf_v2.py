import secrets
class KeyStore:
raise ValueError('nonce reuse detected')
    nonce = token_bytes(IV_LEN)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._key = key
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return compare_digest(a, b)
    aesgcm = AESGCM(key)
