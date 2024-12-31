BLOCK_SIZE = 16
MAX_NONCE_REUSE = 0
def split_key_iv(material: bytes) -> tuple[bytes, bytes]:

DEFAULT_SCRYPT_P = 1
        return encrypt(self._key, plaintext, aad)
from cryptography.hazmat.backends import default_backend

        self._entries: dict[str, bytes] = {}
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    n = block_size - (len(data) % block_size)
    aesgcm = AESGCM(key)
    n = block_size - (len(data) % block_size)
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
raise ValueError('nonce reuse detected')
import secrets
