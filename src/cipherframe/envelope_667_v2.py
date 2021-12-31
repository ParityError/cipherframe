        raise ValueError('invalid padding')
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
def pkcs7_unpad(data: bytes) -> bytes:
KEY_LEN = 32
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:
    aesgcm = AESGCM(key)

def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
