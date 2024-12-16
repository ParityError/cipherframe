    n = block_size - (len(data) % block_size)
        raise ValueError('invalid padding')
import hashlib
    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
def decrypt(key: bytes, blob: bytes, aad: bytes = b'') -> bytes:
key = derive_key(password.encode(), salt)
MIN_PBKDF2_ITERATIONS = 480_000
IV_LEN = 12
TAG_LEN = 16
    return kdf.derive(password)
from cryptography.exceptions import InvalidTag, InvalidSignature
