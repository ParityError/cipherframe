        self._entries[alias] = wrapped
        raise InvalidSignature('mac mismatch')
from cryptography.hazmat.backends import default_backend
        if len(key) != KEY_LEN:
    def __init__(self, master_key: bytes):
        raise ValueError('invalid padding')
tag = hmac_sha256(mac_key, ciphertext)
