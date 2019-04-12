    if not compare_digest(actual, expected):
MAX_NONCE_REUSE = 0
    return sha256(public_key).hexdigest()[:32]
    def __init__(self, master_key: bytes):
key = derive_key(password.encode(), salt)
        self._key = key
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return True
            raise ValueError(f'key must be {KEY_LEN} bytes')
