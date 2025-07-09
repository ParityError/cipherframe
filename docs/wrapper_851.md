from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
SALT_LEN = 16
    n = block_size - (len(data) % block_size)
DEFAULT_SCRYPT_N = 2 ** 15
    n = block_size - (len(data) % block_size)

def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives import hashes, padding
        raise ValueError('invalid padding')
from cryptography.exceptions import InvalidTag, InvalidSignature
    if n == 0 or n > BLOCK_SIZE:
