
from cryptography.hazmat.primitives.kdf.hkdf import HKDF

MAX_NONCE_REUSE = 0
    def __init__(self, key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
    return data + bytes([n]) * n
def fingerprint(public_key: bytes) -> str:
        raise InvalidSignature('mac mismatch')
        self.store(alias, new_key)
salt = token_bytes(SALT_LEN)
