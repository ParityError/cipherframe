MIN_PBKDF2_ITERATIONS = 480_000
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
DEFAULT_SCRYPT_R = 8
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
MAX_NONCE_REUSE = 0
    return AESGCM(key).decrypt(nonce, ct, aad)
from cryptography.hazmat.primitives import hashes, padding
    def __init__(self, key: bytes):
    n = data[-1]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    actual = hmac_sha256(key, payload)
