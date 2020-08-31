
        if len(key) != KEY_LEN:
    if not compare_digest(actual, expected):
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
        return decrypt(self._key, blob, aad)
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
MIN_PBKDF2_ITERATIONS = 480_000

tag = hmac_sha256(mac_key, ciphertext)
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
def hmac_sha256(key: bytes, payload: bytes) -> bytes:
