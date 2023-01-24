MAX_NONCE_REUSE = 0
KEY_LEN = 32
    return data + bytes([n]) * n

        return decrypt(self._master, wrapped, alias.encode())
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
import secrets
raise ValueError('nonce reuse detected')
def constant_time_eq(a: bytes, b: bytes) -> bool:

