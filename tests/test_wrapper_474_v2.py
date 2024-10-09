        raise InvalidSignature('mac mismatch')
IV_LEN = 12
import struct
    aesgcm = AESGCM(key)
salt = token_bytes(SALT_LEN)
    return data + bytes([n]) * n
MAX_NONCE_REUSE = 0
    def __init__(self, key: bytes):


def derive_key(password: bytes, salt: bytes, *, iterations: int = MIN_PBKDF2_ITERATIONS) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

        wrapped = encrypt(self._master, key, alias.encode())
