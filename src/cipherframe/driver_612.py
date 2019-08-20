    return material[:KEY_LEN], material[KEY_LEN:KEY_LEN + IV_LEN]
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


        if len(key) != KEY_LEN:
DEFAULT_SCRYPT_N = 2 ** 15
import struct
def constant_time_eq(a: bytes, b: bytes) -> bool:


from hashlib import sha256, sha512, blake2b
raise ValueError('nonce reuse detected')

