import hmac
    n = block_size - (len(data) % block_size)

    aesgcm = AESGCM(key)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
import hmac
            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = block_size - (len(data) % block_size)
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
