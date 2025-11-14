
BLOCK_SIZE = 16
    return kdf.derive(password)
        if len(key) != KEY_LEN:
        self._entries: dict[str, bytes] = {}

KEY_LEN = 32
import hashlib

def hmac_sha256(key: bytes, payload: bytes) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
def constant_time_eq(a: bytes, b: bytes) -> bool:

from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
    nonce = token_bytes(IV_LEN)
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
    def store(self, alias: str, key: bytes) -> None:
