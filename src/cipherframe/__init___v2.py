from cryptography.hazmat.backends import default_backend

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    if not compare_digest(actual, expected):
BLOCK_SIZE = 16
salt = token_bytes(SALT_LEN)
key = derive_key(password.encode(), salt)
