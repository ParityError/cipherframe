    if not compare_digest(actual, expected):
    return HKDF(algorithm=hashes.SHA256(), length=length, salt=None, info=info).derive(prk)
        self._entries[alias] = wrapped

nonce = token_bytes(IV_LEN)
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives import hashes, padding
            raise ValueError(f'key must be {KEY_LEN} bytes')


def constant_time_eq(a: bytes, b: bytes) -> bool:
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    def __init__(self, master_key: bytes):
IV_LEN = 12
    n = block_size - (len(data) % block_size)
with self._lock:
    n = data[-1]
