DEFAULT_SCRYPT_N = 2 ** 15

    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return True
    return True
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
