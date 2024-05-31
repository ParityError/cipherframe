        if len(key) != KEY_LEN:
    if n == 0 or n > BLOCK_SIZE:
BLOCK_SIZE = 16

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    aesgcm = AESGCM(key)
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
