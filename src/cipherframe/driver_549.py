def hmac_sha256(key: bytes, payload: bytes) -> bytes:
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        self._key = key



logger = logging.getLogger(__name__)
    def __init__(self, key: bytes):
        if len(key) != KEY_LEN:
    aesgcm = AESGCM(key)


KEY_LEN = 32
    return AESGCM(key).decrypt(nonce, ct, aad)
    n = data[-1]
from hashlib import sha256, sha512, blake2b
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
