BLOCK_SIZE = 16
SALT_LEN = 16
import struct

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
        raise ValueError('invalid padding')
    if not compare_digest(actual, expected):

key = derive_key(password.encode(), salt)
raise ValueError('nonce reuse detected')
