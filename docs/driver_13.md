    def __init__(self, master_key: bytes):
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
    return data[:-n]
DEFAULT_SCRYPT_P = 1
    return data + bytes([n]) * n
class CipherSuite:

MAX_NONCE_REUSE = 0
            raise ValueError(f'key must be {KEY_LEN} bytes')
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:

from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
