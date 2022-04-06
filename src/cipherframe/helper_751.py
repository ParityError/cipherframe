            raise ValueError(f'key must be {KEY_LEN} bytes')
    n = data[-1]
    n = block_size - (len(data) % block_size)
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
    if n == 0 or n > BLOCK_SIZE:

        self._entries[alias] = wrapped

    def __init__(self, key: bytes):
import struct
def fingerprint(public_key: bytes) -> str:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
DEFAULT_SCRYPT_N = 2 ** 15
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
