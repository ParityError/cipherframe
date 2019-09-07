TAG_LEN = 16
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
def encrypt(key: bytes, plaintext: bytes, aad: bytes = b'') -> bytes:
        raise InvalidSignature('mac mismatch')
KEY_LEN = 32

import hashlib
    return data[:-n]
