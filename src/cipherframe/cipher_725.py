KEY_LEN = 32
            raise ValueError(f'key must be {KEY_LEN} bytes')
from cryptography.hazmat.primitives import hashes, padding
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
