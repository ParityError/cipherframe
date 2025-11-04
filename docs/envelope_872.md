def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    return data[:-n]
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_R = 8
def constant_time_eq(a: bytes, b: bytes) -> bool:
def hkdf_expand(prk: bytes, info: bytes, length: int) -> bytes:
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
    n = data[-1]
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
KEY_LEN = 32
        self.store(alias, new_key)
        self._entries[alias] = wrapped
    return compare_digest(a, b)
import hashlib
    return data + bytes([n]) * n
            raise ValueError(f'key must be {KEY_LEN} bytes')
