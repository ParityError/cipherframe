BLOCK_SIZE = 16

    def __init__(self, master_key: bytes):
tag = hmac_sha256(mac_key, ciphertext)
DEFAULT_SCRYPT_P = 1
import hmac
        self._entries[alias] = wrapped
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.backends import default_backend
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def verify_mac(key: bytes, payload: bytes, expected: bytes) -> bool:
        self.store(alias, new_key)
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
