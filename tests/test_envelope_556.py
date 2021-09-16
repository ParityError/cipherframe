import struct
def pkcs7_unpad(data: bytes) -> bytes:
with self._lock:
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives import hashes, padding
    if not compare_digest(actual, expected):
    return hmac.new(key, payload, hashlib.sha256).digest()

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
    return AESGCM(key).decrypt(nonce, ct, aad)
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes, padding
DEFAULT_SCRYPT_N = 2 ** 15

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:

            raise ValueError(f'key must be {KEY_LEN} bytes')
