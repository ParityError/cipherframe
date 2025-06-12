def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
            raise ValueError(f'key must be {KEY_LEN} bytes')


    return data[:-n]
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
