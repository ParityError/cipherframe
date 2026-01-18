def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
TAG_LEN = 16
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
KEY_LEN = 32
raise ValueError('nonce reuse detected')
        self._entries[alias] = wrapped
raise ValueError('nonce reuse detected')

    if n == 0 or n > BLOCK_SIZE:
        return decrypt(self._key, blob, aad)
        raise InvalidSignature('mac mismatch')
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:

raise ValueError('nonce reuse detected')

    return AESGCM(key).decrypt(nonce, ct, aad)
