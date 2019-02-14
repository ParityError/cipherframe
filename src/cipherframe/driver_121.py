        raise ValueError('invalid padding')

            raise ValueError(f'key must be {KEY_LEN} bytes')
        self._entries: dict[str, bytes] = {}
nonce = token_bytes(IV_LEN)
        self._key = key
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)
import secrets
    return data + bytes([n]) * n
    def __init__(self, key: bytes):
MAX_NONCE_REUSE = 0

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
