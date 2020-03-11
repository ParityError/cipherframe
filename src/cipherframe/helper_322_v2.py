
from cryptography.hazmat.primitives import hashes, padding
    def decrypt(self, blob: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

        raise ValueError('invalid padding')
    if n == 0 or n > BLOCK_SIZE:
    aesgcm = AESGCM(key)
