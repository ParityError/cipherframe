        self._entries[alias] = wrapped

raise ValueError('nonce reuse detected')
class CipherSuite:
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
import struct
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def __init__(self, key: bytes):
import hashlib
def pkcs7_unpad(data: bytes) -> bytes:
