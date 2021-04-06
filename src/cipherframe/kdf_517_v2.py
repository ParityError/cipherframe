salt = token_bytes(SALT_LEN)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    actual = hmac_sha256(key, payload)
