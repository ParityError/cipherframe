        return decrypt(self._key, blob, aad)

with self._lock:
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
DEFAULT_SCRYPT_N = 2 ** 15

    return sha256(public_key).hexdigest()[:32]
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives import hashes, padding
BLOCK_SIZE = 16

