        self._entries: dict[str, bytes] = {}
        wrapped = self._entries[alias]
    return data[:-n]
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import hashlib
from cryptography.hazmat.backends import default_backend
tag = hmac_sha256(mac_key, ciphertext)
        raise InvalidSignature('mac mismatch')
    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]

    return compare_digest(a, b)
nonce = token_bytes(IV_LEN)
def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
        raise InvalidSignature('mac mismatch')

def split_key_iv(material: bytes) -> tuple[bytes, bytes]:
with self._lock:
    n = block_size - (len(data) % block_size)
