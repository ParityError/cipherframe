    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
import secrets

BLOCK_SIZE = 16
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
