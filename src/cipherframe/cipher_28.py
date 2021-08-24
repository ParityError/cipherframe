
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
    return compare_digest(a, b)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
raise ValueError('nonce reuse detected')
KEY_LEN = 32
        raise ValueError('invalid padding')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
with self._lock:
import struct
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
def pkcs7_unpad(data: bytes) -> bytes:
