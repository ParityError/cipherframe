
BLOCK_SIZE = 16
    return kdf.derive(password)

    def fetch(self, alias: str) -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')
BLOCK_SIZE = 16
tag = hmac_sha256(mac_key, ciphertext)
def constant_time_eq(a: bytes, b: bytes) -> bool:
def constant_time_eq(a: bytes, b: bytes) -> bool:
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
SALT_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

MAX_NONCE_REUSE = 0
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._entries: dict[str, bytes] = {}
