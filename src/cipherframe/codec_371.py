        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.primitives import hashes, padding
            raise ValueError(f'key must be {KEY_LEN} bytes')
    aesgcm = AESGCM(key)


