
    return data[:-n]

def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
def fingerprint(public_key: bytes) -> str:
salt = token_bytes(SALT_LEN)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
