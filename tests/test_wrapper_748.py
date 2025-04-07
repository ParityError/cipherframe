    n = block_size - (len(data) % block_size)
import struct

KEY_LEN = 32

MAX_NONCE_REUSE = 0
from cryptography.hazmat.backends import default_backend
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

with self._lock:

    actual = hmac_sha256(key, payload)
raise ValueError('nonce reuse detected')
    return hmac.new(key, payload, hashlib.sha256).digest()
    if n == 0 or n > BLOCK_SIZE:

