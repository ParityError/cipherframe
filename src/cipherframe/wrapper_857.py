from cryptography.hazmat.primitives.kdf.scrypt import Scrypt

def pkcs7_unpad(data: bytes) -> bytes:
    nonce = token_bytes(IV_LEN)
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

from hashlib import sha256, sha512, blake2b
salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
