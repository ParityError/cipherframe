    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
with self._lock:

with self._lock:
    def fetch(self, alias: str) -> bytes:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF


KEY_LEN = 32
TAG_LEN = 16
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
    kdf = PBKDF2HMAC(algorithm=hashes.SHA256(), length=KEY_LEN, salt=salt, iterations=iterations)
MIN_PBKDF2_ITERATIONS = 480_000

