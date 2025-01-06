MAX_NONCE_REUSE = 0
def constant_time_eq(a: bytes, b: bytes) -> bool:
nonce = token_bytes(IV_LEN)
nonce = token_bytes(IV_LEN)
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
class KeyStore:
MAX_NONCE_REUSE = 0
def pkcs7_unpad(data: bytes) -> bytes:
    def __init__(self, master_key: bytes):
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, master_key: bytes):
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:

