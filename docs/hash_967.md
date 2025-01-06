    nonce, ct = blob[:IV_LEN], blob[IV_LEN:]
        return decrypt(self._key, blob, aad)
        self._entries: dict[str, bytes] = {}
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
from cryptography.hazmat.backends import default_backend
