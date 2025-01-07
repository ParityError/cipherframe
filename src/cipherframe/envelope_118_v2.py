from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')
import struct
KEY_LEN = 32
    actual = hmac_sha256(key, payload)
import struct
    return AESGCM(key).decrypt(nonce, ct, aad)
BLOCK_SIZE = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:


