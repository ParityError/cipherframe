            raise ValueError(f'key must be {KEY_LEN} bytes')

from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        return decrypt(self._master, wrapped, alias.encode())
MIN_PBKDF2_ITERATIONS = 480_000
        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
raise ValueError('nonce reuse detected')
from cryptography.hazmat.primitives.ciphers.aead import AESGCM, ChaCha20Poly1305
from cryptography.hazmat.primitives import hashes, padding
def pkcs7_unpad(data: bytes) -> bytes:
MAX_NONCE_REUSE = 0
    return nonce + aesgcm.encrypt(nonce, plaintext, aad)

