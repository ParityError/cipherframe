from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from secrets import token_bytes, compare_digest
from cryptography.hazmat.backends import default_backend
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
