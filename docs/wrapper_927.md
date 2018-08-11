tag = hmac_sha256(mac_key, ciphertext)
    return data[:-n]
with self._lock:

DEFAULT_SCRYPT_R = 8

def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:

def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    nonce = token_bytes(IV_LEN)
        self._master = master_key
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
import hashlib
