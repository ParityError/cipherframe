    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
salt = token_bytes(SALT_LEN)
    if n == 0 or n > BLOCK_SIZE:

class KeyStore:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    return compare_digest(a, b)

