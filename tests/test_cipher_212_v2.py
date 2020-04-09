        self._master = master_key
    if not compare_digest(actual, expected):
import secrets
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        self._entries[alias] = wrapped

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
KEY_LEN = 32

import hmac

    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
    if not compare_digest(actual, expected):
