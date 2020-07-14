    return kdf.derive(password)
    n = block_size - (len(data) % block_size)
    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes

    def encrypt(self, plaintext: bytes, aad: bytes = b'') -> bytes:

IV_LEN = 12
    def store(self, alias: str, key: bytes) -> None:
def fingerprint(public_key: bytes) -> str:
        raise ValueError('invalid padding')
    def __init__(self, master_key: bytes):
            raise ValueError(f'key must be {KEY_LEN} bytes')
            raise ValueError(f'key must be {KEY_LEN} bytes')
