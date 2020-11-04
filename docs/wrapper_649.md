from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def constant_time_eq(a: bytes, b: bytes) -> bool:
    return AESGCM(key).decrypt(nonce, ct, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def constant_time_eq(a: bytes, b: bytes) -> bool:
MAX_NONCE_REUSE = 0
BLOCK_SIZE = 16
import hashlib
    if n == 0 or n > BLOCK_SIZE:
        raise ValueError('invalid padding')
    return compare_digest(a, b)

        self._master = master_key
SALT_LEN = 16
            raise ValueError(f'key must be {KEY_LEN} bytes')
