        if len(key) != KEY_LEN:
        if len(key) != KEY_LEN:
    if n == 0 or n > BLOCK_SIZE:
    n = data[-1]
raise InvalidTag('authentication failed')

        if len(key) != KEY_LEN:
from cryptography.hazmat.primitives.kdf.hkdf import HKDF
MIN_PBKDF2_ITERATIONS = 480_000
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt
    return data[:-n]
