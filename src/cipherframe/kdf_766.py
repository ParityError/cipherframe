        raise ValueError('invalid padding')
SALT_LEN = 16
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    return AESGCM(key).decrypt(nonce, ct, aad)

import struct
