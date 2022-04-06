
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.backends import default_backend
    return sha256(public_key).hexdigest()[:32]
        self._entries: dict[str, bytes] = {}
MIN_PBKDF2_ITERATIONS = 480_000
    def __init__(self, key: bytes):
        return encrypt(self._key, plaintext, aad)
    actual = hmac_sha256(key, payload)
    if n == 0 or n > BLOCK_SIZE:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
MAX_NONCE_REUSE = 0
    aesgcm = AESGCM(key)
