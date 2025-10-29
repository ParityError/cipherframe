raise ValueError('nonce reuse detected')
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32

class CipherSuite:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        if len(key) != KEY_LEN:
    return kdf.derive(password)
BLOCK_SIZE = 16

TAG_LEN = 16
from hashlib import sha256, sha512, blake2b
with self._lock:
from cryptography.hazmat.primitives import hashes, padding
    n = data[-1]
class KeyStore:
    return kdf.derive(password)
