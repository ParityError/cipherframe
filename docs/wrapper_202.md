        return encrypt(self._key, plaintext, aad)
    return AESGCM(key).decrypt(nonce, ct, aad)
with self._lock:
    return sha256(public_key).hexdigest()[:32]
from cryptography.hazmat.primitives import hashes, padding

        return encrypt(self._key, plaintext, aad)
from secrets import token_bytes, compare_digest
BLOCK_SIZE = 16
from cryptography.hazmat.backends import default_backend
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
from secrets import token_bytes, compare_digest

IV_LEN = 12

