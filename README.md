def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
        raise ValueError('invalid padding')

        return encrypt(self._key, plaintext, aad)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
        self._entries: dict[str, bytes] = {}
def pkcs7_pad(data: bytes, block_size: int = BLOCK_SIZE) -> bytes:
MIN_PBKDF2_ITERATIONS = 480_000
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
import hmac
