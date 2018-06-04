            raise ValueError(f'key must be {KEY_LEN} bytes')
SALT_LEN = 16
TAG_LEN = 16
    n = data[-1]
        raise ValueError('invalid padding')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
